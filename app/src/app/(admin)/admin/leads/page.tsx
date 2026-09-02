import { isAdmin, isAdminConfigured } from "@/lib/admin-auth";
import { isDatabaseConfigured } from "@/lib/db";
import { effectiveScore, listLeads, type LeadRow } from "@/lib/leads";
import type { LeadScore } from "@/lib/quiz";
import { overrideAction, signOutAction } from "./actions";
import { LoginForm } from "./LoginForm";

/**
 * Michael's lead list, and the place he disagrees with a score.
 *
 * THIS PAGE EXISTS BECAUSE OF CLAUDE.md PRINCIPLE 7. The quiz makes a judgement
 * call about a stranger, and a judgement call the app makes must show its reason
 * and be correctable. So every row prints the reason the scorer actually
 * recorded, not a sentence rebuilt here, and every row can be overridden. The
 * computed score is never overwritten: the override sits beside it, which is
 * what turns a correction into labeled data instead of a lost disagreement.
 *
 * IT IS DUTCH ONLY, DELIBERATELY. Locked default L15 gives the public site full
 * NL/EN parity. This is not the public site: it is one internal page with one
 * reader, it is excluded from the locale routing in `proxy.ts`, and it is marked
 * noindex. An English translation would be a second thing to keep correct for
 * nobody.
 */

export const dynamic = "force-dynamic";

const SCORE_STYLE: Record<LeadScore, string> = {
  hot: "bg-brand-text text-white",
  warm: "bg-brand-wash text-ink border border-brand",
  cold: "bg-ink-08 text-ink-70",
};

const SCORE_LABEL: Record<LeadScore, string> = { hot: "Heet", warm: "Warm", cold: "Koud" };

export default async function AdminLeadsPage() {
  if (!isAdminConfigured()) {
    return (
      <Notice
        title="Nog niet ingesteld"
        body="ADMIN_PASSWORD is niet gezet, dus deze pagina blijft dicht. Zet de secret en start de app opnieuw."
      />
    );
  }

  if (!(await isAdmin())) return <LoginForm />;

  if (!isDatabaseConfigured()) {
    return (
      <Notice
        title="Geen database"
        body="DATABASE_URL is niet gezet. Op Fly is dit een secret; lokaal draait er een proxy naar de database."
      />
    );
  }

  let leads: LeadRow[] = [];
  let error: string | null = null;
  try {
    leads = await listLeads();
  } catch (caught) {
    // Say what went wrong rather than showing an empty table, which would read
    // as "no leads yet" and is the most expensive lie this page could tell.
    error = (caught as Error).message;
  }

  return (
    <main className="mx-auto w-full max-w-[68rem] px-6 py-12 sm:px-8">
      <header className="flex flex-wrap items-baseline justify-between gap-4">
        <div>
          <h1
            className="text-3xl font-semibold text-ink"
            style={{ lineHeight: "var(--leading-title)", letterSpacing: "var(--tracking-title)" }}
          >
            Leads
          </h1>
          <p className="mt-2 text-base text-ink-70">
            <span data-numeric>{leads.length}</span> aanvragen, nieuwste bovenaan.
          </p>
        </div>
        <form action={signOutAction}>
          <button
            type="submit"
            className="press rounded-full border border-ink-15 bg-paper px-5 py-2.5 text-sm font-medium text-ink transition-colors duration-[var(--dur-fast)] hover:bg-ink-08"
          >
            Uitloggen
          </button>
        </form>
      </header>

      {error && (
        <p className="mt-8 rounded-[var(--radius-md)] border border-ink-15 bg-paper px-5 py-4 text-base text-ink">
          De leads konden niet worden geladen. {error}
        </p>
      )}

      {!error && leads.length === 0 && (
        <p className="mt-8 rounded-[var(--radius-md)] border border-ink-15 bg-paper px-5 py-4 text-base text-ink-70">
          Nog geen aanvragen.
        </p>
      )}

      <div className="mt-8 grid gap-4">
        {leads.map((lead) => (
          <LeadCard key={lead.id} lead={lead} />
        ))}
      </div>
    </main>
  );
}

/**
 * One lead, as a card rather than a table row.
 *
 * A table would need eleven columns and would be unreadable on the phone
 * Michael actually checks this on. Lesson L18 also applies: a card carries its
 * own border, so a short list cannot leave an empty cell painting a grey block.
 */
function LeadCard({ lead }: { lead: LeadRow }) {
  const shown = effectiveScore(lead);
  const overridden = lead.score_override !== null;

  const facts: Array<[string, string]> = [
    ["Gebouw", lead.answers.buildingType],
    ["Oppervlakte", lead.answers.roomSize],
    ["Fase", lead.answers.stage],
    ["Tijdlijn", lead.answers.timeline],
    ["Budget bekend", lead.answers.budgetKnown],
    ["Speelt", lead.answers.roomNeed.join(", ") || "niet ingevuld"],
  ];

  return (
    <article className="rounded-[var(--radius-lg)] border border-ink-15 bg-paper p-6">
      <div className="flex flex-wrap items-start justify-between gap-4">
        <div>
          <h2 className="text-xl font-semibold text-ink">{lead.company || lead.name}</h2>
          <p className="mt-1 text-base text-ink-70">
            {lead.company ? `${lead.name}, ` : ""}
            <a href={`tel:${lead.phone.replace(/[^\d+]/g, "")}`} className="text-brand-text underline">
              {lead.phone}
            </a>
            {" · "}
            <a href={`mailto:${lead.email}`} className="text-brand-text underline">
              {lead.email}
            </a>
          </p>
        </div>
        <div className="text-right">
          <span className={`inline-block rounded-full px-4 py-1.5 text-sm font-medium ${SCORE_STYLE[shown]}`}>
            {SCORE_LABEL[shown]}
          </span>
          <p className="mt-2 text-xs text-ink-50">
            <time dateTime={lead.created_at.toISOString()} data-numeric>
              {lead.created_at.toLocaleString("nl-NL", { timeZone: "Europe/Amsterdam" })}
            </time>
          </p>
        </div>
      </div>

      {/* The reason the scorer recorded, verbatim. */}
      <p className="mt-4 rounded-[var(--radius-md)] bg-brand-wash px-4 py-3 text-base text-ink">{lead.reason}</p>

      {overridden && (
        <p className="mt-3 text-sm text-ink-70">
          Aangepast door u. Het systeem zei <strong>{SCORE_LABEL[lead.score]}</strong>
          {lead.override_note ? `, uw notitie: ${lead.override_note}` : ""}.
        </p>
      )}

      <dl className="mt-5 grid grid-cols-2 gap-x-6 gap-y-2 text-sm sm:grid-cols-3">
        {facts.map(([key, value]) => (
          <div key={key}>
            <dt className="text-ink-50">{key}</dt>
            <dd className="text-ink">{value}</dd>
          </div>
        ))}
      </dl>

      {lead.note.trim() && <p className="mt-4 text-base text-ink-70">{lead.note}</p>}

      {/* The correction. Three buttons and a note, in one form per score so a
          single press is the whole action. */}
      <div className="mt-6 border-t border-ink-15 pt-5">
        <p className="text-sm text-ink-50">Klopt de score niet?</p>
        <div className="mt-3 flex flex-wrap items-center gap-2">
          {(["hot", "warm", "cold"] as LeadScore[]).map((option) => (
            <form action={overrideAction} key={option}>
              <input type="hidden" name="id" value={lead.id} />
              <input type="hidden" name="score" value={option} />
              <button
                type="submit"
                disabled={shown === option}
                className="press rounded-full border border-ink-15 bg-paper px-4 py-2 text-sm font-medium text-ink transition-colors duration-[var(--dur-fast)] hover:bg-ink-08 disabled:opacity-40"
              >
                {SCORE_LABEL[option]}
              </button>
            </form>
          ))}
          {overridden && (
            <form action={overrideAction}>
              <input type="hidden" name="id" value={lead.id} />
              <input type="hidden" name="score" value="" />
              <button
                type="submit"
                className="press rounded-full px-4 py-2 text-sm font-medium text-brand-text underline transition-colors duration-[var(--dur-fast)] hover:text-brand-deep"
              >
                Herstel de systeemscore
              </button>
            </form>
          )}
        </div>
      </div>

      {/* Delivery, so a missing alert is visible rather than assumed. */}
      <p className="mt-5 text-xs text-ink-50">
        E-mail: {lead.alert_email_status ?? "niet verstuurd"} · Telefoon: {lead.alert_sms_status ?? "niet verstuurd"}
      </p>
    </article>
  );
}

function Notice({ title, body }: { title: string; body: string }) {
  return (
    <main className="mx-auto mt-[12vh] w-full max-w-[var(--panel)] px-6">
      <h1 className="text-2xl font-semibold text-ink">{title}</h1>
      <p className="mt-3 text-base text-ink-70">{body}</p>
    </main>
  );
}
