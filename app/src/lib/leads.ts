import { createHash } from "node:crypto";
import { getPool } from "./db";
import type { LeadScore, QuizAnswers, ScoreResult, Signal } from "./quiz";

/**
 * The lead store.
 *
 * WHAT IS STORED, AND WHY IT IS THIS SHORT. Locked default L13: the quiz stores
 * the minimum. Name, email and phone are the point of the exercise, so they are
 * here. Everything else is either an answer the visitor knowingly gave, or a
 * value derived from those answers. Three things are deliberately NOT stored:
 * the raw IP address (only a salted one-way hash, see below), any browser
 * fingerprint, and any analytics identifier. There is no tracker on this page at
 * all until the S-5 consent banner exists.
 *
 * WHY `ip_hash` EXISTS AT ALL. Michael's last campaign produced a batch of leads
 * he researched and found to be fake (meeting line 184). A salted hash cannot
 * identify a person and cannot be reversed, but it does let two submissions from
 * the same source be recognised as such, which is the one thing he actually
 * needed and could not do. The salt is per-deployment, so hashes are not
 * linkable across environments or back to a raw address.
 *
 * WHY THE SCORE IS STORED ALONGSIDE ITS REASON AND ITS SIGNALS. CLAUDE.md
 * principle 7: the judgement the app makes is shown with its reason and is
 * correctable. Storing only "hot" would make the override untraceable. Storing
 * the signals means a later change to the weights can be replayed against old
 * leads without guessing what the old score was made of.
 */

export type LeadRow = {
  id: number;
  created_at: Date;
  answers: QuizAnswers;
  name: string;
  company: string;
  email: string;
  phone: string;
  note: string;
  score: LeadScore;
  points: number;
  max_points: number;
  reason: string;
  signals: Signal[];
  score_override: LeadScore | null;
  override_note: string | null;
  override_at: Date | null;
  consent: boolean;
  source_page: string;
  locale: string;
  alert_email_status: string | null;
  alert_email_at: Date | null;
  alert_sms_status: string | null;
  alert_sms_at: Date | null;
};

/**
 * The schema, applied on demand.
 *
 * `CREATE TABLE IF NOT EXISTS` rather than a migration tool: there is one table,
 * it is additive, and a migration framework would be more machinery than the
 * thing it manages. When a second table arrives this gets replaced by real
 * migrations rather than grown.
 */
const SCHEMA = `
  CREATE TABLE IF NOT EXISTS leads (
    id                  bigserial PRIMARY KEY,
    created_at          timestamptz NOT NULL DEFAULT now(),

    -- What they told us. The full answer set is kept as given, so a later change
    -- to the questions cannot retroactively reinterpret an old lead.
    answers             jsonb       NOT NULL,
    name                text        NOT NULL,
    company             text        NOT NULL DEFAULT '',
    email               text        NOT NULL,
    phone               text        NOT NULL,
    note                text        NOT NULL DEFAULT '',

    -- What we derived, and what it was derived from.
    score               text        NOT NULL CHECK (score IN ('hot','warm','cold')),
    points              integer     NOT NULL,
    max_points          integer     NOT NULL,
    reason              text        NOT NULL,
    signals             jsonb       NOT NULL,

    -- Michael's correction. Null means he has not disagreed with the score.
    score_override      text        CHECK (score_override IN ('hot','warm','cold')),
    override_note       text,
    override_at         timestamptz,

    -- Provenance and privacy.
    consent             boolean     NOT NULL,
    source_page         text        NOT NULL,
    locale              text        NOT NULL,
    ip_hash             text,

    -- Delivery log, so a missing alert is diagnosable without guessing.
    alert_email_status  text,
    alert_email_at      timestamptz,
    alert_sms_status    text,
    alert_sms_at        timestamptz
  );

  CREATE INDEX IF NOT EXISTS leads_created_at_idx ON leads (created_at DESC);
`;

let schemaReady: Promise<void> | null = null;

/** Applies the schema once per process. Concurrent callers share one promise rather than racing. */
export function ensureSchema(): Promise<void> {
  if (!schemaReady) {
    schemaReady = getPool()
      .query(SCHEMA)
      .then(() => undefined)
      .catch((error) => {
        // Reset so a transient failure at boot does not poison every later call.
        schemaReady = null;
        throw error;
      });
  }
  return schemaReady;
}

/**
 * Salted, one-way. Without `LEAD_IP_SALT` the address is not hashed at all, it
 * is dropped: an unsalted hash of an IPv4 address is trivially reversible by
 * brute force over the whole space, so it would be personal data wearing a
 * disguise. Storing nothing is the honest failure mode.
 */
export function hashIp(ip: string | null): string | null {
  const salt = process.env.LEAD_IP_SALT;
  if (!ip || !salt) return null;
  return createHash("sha256").update(`${salt}:${ip}`).digest("hex").slice(0, 32);
}

export type NewLead = {
  answers: QuizAnswers;
  scored: ScoreResult;
  sourcePage: string;
  locale: string;
  ip: string | null;
};

/**
 * Postgres returns `bigserial` as a STRING, because an int8 can exceed what a
 * JavaScript number represents exactly. The type here says `number`, so without
 * this every id would be a string wearing a number's type: `id === 1` would be
 * false, and the mismatch would surface somewhere far from its cause. The table
 * will never hold 2^53 leads, so narrowing is safe; doing it in one place is
 * what makes it true everywhere.
 */
function normalize(row: LeadRow): LeadRow {
  return { ...row, id: Number(row.id) };
}

export async function insertLead(lead: NewLead): Promise<LeadRow> {
  await ensureSchema();
  const { answers, scored } = lead;

  const result = await getPool().query<LeadRow>(
    `INSERT INTO leads
       (answers, name, company, email, phone, note,
        score, points, max_points, reason, signals,
        consent, source_page, locale, ip_hash)
     VALUES ($1,$2,$3,$4,$5,$6,$7,$8,$9,$10,$11,$12,$13,$14,$15)
     RETURNING *`,
    [
      JSON.stringify(answers),
      answers.name,
      answers.company,
      answers.email,
      answers.phone,
      answers.note,
      scored.score,
      scored.points,
      scored.maxPoints,
      scored.reason,
      JSON.stringify(scored.signals),
      answers.consent,
      lead.sourcePage,
      lead.locale,
      hashIp(lead.ip),
    ],
  );

  return normalize(result.rows[0]);
}

export async function listLeads(limit = 200): Promise<LeadRow[]> {
  await ensureSchema();
  const result = await getPool().query<LeadRow>(
    `SELECT * FROM leads ORDER BY created_at DESC LIMIT $1`,
    [limit],
  );
  return result.rows.map(normalize);
}

/**
 * Michael disagreeing with the score.
 *
 * The original `score` column is never touched. An override is a second opinion
 * recorded next to the first, which is what makes it labeled training data
 * rather than a correction that erases the evidence (CLAUDE.md principle 7).
 * Passing `null` clears the override and restores the computed score.
 */
export async function overrideScore(
  id: number,
  override: LeadScore | null,
  note: string,
): Promise<void> {
  await ensureSchema();
  await getPool().query(
    `UPDATE leads
        SET score_override = $2,
            override_note  = $3,
            override_at    = CASE WHEN $2::text IS NULL THEN NULL ELSE now() END
      WHERE id = $1`,
    [id, override, note.trim().slice(0, 500) || null],
  );
}

/** Records what actually happened to each alert, so a silent failure is visible later. */
export async function recordAlertResult(
  id: number,
  channel: "email" | "sms",
  status: string,
): Promise<void> {
  const column = channel === "email" ? "alert_email" : "alert_sms";
  await getPool().query(
    `UPDATE leads SET ${column}_status = $2, ${column}_at = now() WHERE id = $1`,
    [id, status.slice(0, 300)],
  );
}

/** The score that counts: Michael's if he gave one, the computed one otherwise. */
export function effectiveScore(row: LeadRow): LeadScore {
  return row.score_override ?? row.score;
}
