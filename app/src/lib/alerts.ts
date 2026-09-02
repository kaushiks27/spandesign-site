import type { LeadRow } from "./leads";

/**
 * Getting the lead into Michael's hands within a minute.
 *
 * WHY THIS IS ONE ADAPTER AND NOT TWO CALL SITES. The channel is a deployment
 * decision, not a product one. WhatsApp Business needs Meta verification that
 * takes days, and the Twilio account is currently suspended (known issue #12),
 * so S-4 ships with email live and the phone leg behind `ALERT_CHANNEL`. When a
 * working number exists, that is an env change and a redeploy. Nothing here is a
 * stub: the SMS path builds a real request against Twilio's real API and reports
 * what actually came back.
 *
 * WHY NO SDK. Both vendors are one authenticated POST. `twilio` alone is several
 * megabytes, and every one of those bytes lands in the Fly image, which known
 * issue #10 already flags as large. `fetch` is in the runtime.
 *
 * WHY A FAILED ALERT NEVER FAILS THE SUBMISSION. The lead is already in Postgres
 * by the time this runs. A visitor who filled in a two-minute quiz must not see
 * an error because a vendor is down, and Michael must not lose a lead because an
 * SMS bounced. Every outcome is written back to the row instead, so a missing
 * alert is diagnosable rather than invisible.
 */

export type AlertOutcome = {
  channel: "email" | "sms";
  ok: boolean;
  /** Short, human-readable, and written to the row. Never carries a credential. */
  status: string;
};

/* -------------------------------------------------------------------------- */
/* Message bodies                                                             */
/* -------------------------------------------------------------------------- */

const SCORE_LABEL_NL: Record<string, string> = {
  hot: "HEET",
  warm: "WARM",
  cold: "KOUD",
};

const ANSWER_LABEL_NL: Record<string, string> = {
  zwembad: "Zwembad",
  kantoor: "Kantoor",
  school: "School",
  "hotel-horeca": "Hotel of horeca",
  "museum-cultuur": "Museum of cultuur",
  zorg: "Zorg",
  woning: "Particuliere woning",
  anders: "Ander gebouw",
  echo: "galm",
  vocht: "vocht",
  uitstraling: "uitstraling",
  "oud-plafond": "oud plafond",
  licht: "licht",
  "tot-200": "tot 200 m2",
  "200-1000": "200 tot 1000 m2",
  "1000-plus": "meer dan 1000 m2",
  onbekend: "onbekend",
  idee: "orienteert zich",
  budget: "budget wordt gemaakt",
  aanbesteding: "aanbesteding",
  klaar: "klaar om te bouwen",
  "binnen-3-maanden": "binnen 3 maanden",
  "3-6-maanden": "3 tot 6 maanden",
  "6-12-maanden": "6 tot 12 maanden",
  later: "later dan een jaar",
  ja: "ja",
  nee: "nee",
};

const nl = (value: string) => ANSWER_LABEL_NL[value] ?? value;

/**
 * The SMS. Deliberately short: it exists to make his phone buzz with enough to
 * decide whether to call now, not to carry the whole lead. The detail is in the
 * email and on the admin page.
 */
export function buildSmsBody(lead: LeadRow): string {
  const who = lead.company.trim() ? `${lead.name} (${lead.company})` : lead.name;
  return [
    `SPANdesign lead: ${SCORE_LABEL_NL[lead.score] ?? lead.score}`,
    who,
    lead.phone,
    `${nl(lead.answers.buildingType)}, ${nl(lead.answers.roomSize)}, ${nl(lead.answers.timeline)}`,
  ].join("\n");
}

function escapeHtml(value: string): string {
  return value
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

export function buildEmailSubject(lead: LeadRow): string {
  const who = lead.company.trim() || lead.name;
  return `${SCORE_LABEL_NL[lead.score] ?? lead.score} lead: ${who}, ${nl(lead.answers.buildingType)}`;
}

/**
 * The email Michael reads.
 *
 * Structured so the decision is above the detail: the score and the reason come
 * first, then how to reach them, then what they said. The reason is the row's
 * stored `reason`, not a sentence rebuilt here, so what he reads is exactly what
 * was recorded.
 */
export function buildEmailHtml(lead: LeadRow, adminUrl: string | null): string {
  const rows: Array<[string, string]> = [
    ["Naam", lead.name],
    ["Bedrijf", lead.company || "niet ingevuld"],
    ["Telefoon", lead.phone],
    ["E-mail", lead.email],
    ["Gebouw", nl(lead.answers.buildingType)],
    ["Wat er speelt", lead.answers.roomNeed.map(nl).join(", ") || "niet ingevuld"],
    ["Oppervlakte", nl(lead.answers.roomSize)],
    ["Fase", nl(lead.answers.stage)],
    ["Tijdlijn", nl(lead.answers.timeline)],
    ["Budget bekend", nl(lead.answers.budgetKnown)],
  ];
  if (lead.note.trim()) rows.push(["Toelichting", lead.note]);

  const cells = rows
    .map(
      ([key, value]) =>
        `<tr><td style="padding:6px 16px 6px 0;color:#55554f;vertical-align:top;white-space:nowrap">${escapeHtml(key)}</td>` +
        `<td style="padding:6px 0;color:#1d1d1b">${escapeHtml(value)}</td></tr>`,
    )
    .join("");

  const adminLink = adminUrl
    ? `<p style="margin:24px 0 0"><a href="${escapeHtml(adminUrl)}" style="color:#0072ad">Score klopt niet? Pas hem aan in het overzicht.</a></p>`
    : "";

  return `<!doctype html><html lang="nl"><body style="margin:0;background:#fafafa;font-family:-apple-system,Segoe UI,Roboto,Helvetica,Arial,sans-serif">
  <div style="max-width:560px;margin:0 auto;padding:32px 24px;background:#ffffff">
    <p style="margin:0 0 4px;font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:#74746d">Nieuwe aanvraag via de website</p>
    <h1 style="margin:0 0 8px;font-size:24px;line-height:1.16;color:#1d1d1b">${escapeHtml(SCORE_LABEL_NL[lead.score] ?? lead.score)}: ${escapeHtml(lead.company || lead.name)}</h1>
    <p style="margin:0 0 24px;padding:12px 16px;background:#eef7fc;border-radius:10px;color:#1d1d1b;font-size:15px;line-height:1.6">${escapeHtml(lead.reason)}</p>
    <table style="border-collapse:collapse;font-size:15px;line-height:1.6">${cells}</table>
    <p style="margin:24px 0 0"><a href="tel:${escapeHtml(lead.phone.replace(/[^\d+]/g, ""))}" style="display:inline-block;padding:12px 22px;background:#0072ad;color:#ffffff;border-radius:999px;text-decoration:none">Bel ${escapeHtml(lead.name)}</a></p>
    ${adminLink}
    <p style="margin:28px 0 0;font-size:12px;color:#74746d">Aangevraagd via ${escapeHtml(lead.source_page)} op ${lead.created_at.toLocaleString("nl-NL", { timeZone: "Europe/Amsterdam" })}.</p>
  </div>
</body></html>`;
}

/* -------------------------------------------------------------------------- */
/* Email, via Resend                                                          */
/* -------------------------------------------------------------------------- */

export async function sendEmailAlert(lead: LeadRow, adminUrl: string | null): Promise<AlertOutcome> {
  const apiKey = process.env.RESEND_API_KEY;
  const from = process.env.ALERT_EMAIL_FROM;
  const to = process.env.ALERT_EMAIL_TO;

  if (!apiKey || !from || !to) {
    return { channel: "email", ok: false, status: "not configured (RESEND_API_KEY, ALERT_EMAIL_FROM, ALERT_EMAIL_TO)" };
  }

  try {
    const response = await fetch("https://api.resend.com/emails", {
      method: "POST",
      headers: { Authorization: `Bearer ${apiKey}`, "Content-Type": "application/json" },
      body: JSON.stringify({
        from,
        to: to.split(",").map((address) => address.trim()).filter(Boolean),
        reply_to: lead.email,
        subject: buildEmailSubject(lead),
        html: buildEmailHtml(lead, adminUrl),
      }),
    });

    const payload = (await response.json().catch(() => ({}))) as { id?: string; message?: string };
    if (!response.ok) {
      return { channel: "email", ok: false, status: `resend ${response.status}: ${payload.message ?? "unknown"}` };
    }
    return { channel: "email", ok: true, status: `sent ${payload.id ?? ""}`.trim() };
  } catch (error) {
    return { channel: "email", ok: false, status: `resend request failed: ${(error as Error).message}` };
  }
}

/* -------------------------------------------------------------------------- */
/* Phone, via Twilio                                                          */
/* -------------------------------------------------------------------------- */

/**
 * `ALERT_CHANNEL` picks the phone leg: `sms`, `whatsapp`, or `off`.
 *
 * WhatsApp is the same Twilio endpoint with a `whatsapp:` prefix on both
 * numbers, which is why this is a config change rather than a rewrite once the
 * Business sender is approved.
 */
export type AlertChannel = "sms" | "whatsapp" | "off";

export function alertChannel(): AlertChannel {
  const value = (process.env.ALERT_CHANNEL ?? "off").toLowerCase();
  return value === "sms" || value === "whatsapp" ? value : "off";
}

export async function sendPhoneAlert(lead: LeadRow): Promise<AlertOutcome> {
  const channel = alertChannel();
  if (channel === "off") {
    return { channel: "sms", ok: false, status: "channel off (ALERT_CHANNEL unset)" };
  }

  const sid = process.env.TWILIO_ACCOUNT_SID;
  const token = process.env.TWILIO_AUTH_TOKEN;
  const from = process.env.TWILIO_FROM_NUMBER;
  const recipients = phoneRecipients();

  if (!sid || !token || !from || recipients.length === 0) {
    return { channel: "sms", ok: false, status: "not configured (TWILIO_* or ALERT_PHONE_TO)" };
  }

  const prefix = channel === "whatsapp" ? "whatsapp:" : "";

  // One Twilio request per number: the API takes a single `To`, unlike Resend,
  // which accepts an array. Sent in parallel so a second recipient does not
  // double the time a visitor waits on the submit button.
  const results = await Promise.all(
    recipients.map((to) => sendOne({ sid, token, from, to, prefix, channel, lead })),
  );

  const failed = results.filter((result) => !result.ok);
  // Partial success is a success with a caveat, not a failure. If Michael's
  // phone got the lead and a second number did not, the lead is not lost, and
  // reporting the whole thing as failed would hide that.
  return {
    channel: "sms",
    ok: failed.length < results.length,
    status: results.map((r) => `${r.to}: ${r.status}`).join(" | "),
  };
}

/**
 * Who gets the phone alert. Comma separated, so a second or third number is a
 * config change and never a deploy.
 *
 * `MICHAEL_ALERT_NUMBER` is still read as a fallback because that is the name
 * S-4 deployed under and the Fly secret still exists. It is deprecated: the
 * name stopped being true the moment the list could hold someone other than
 * Michael.
 */
export function phoneRecipients(): string[] {
  const raw = process.env.ALERT_PHONE_TO ?? process.env.MICHAEL_ALERT_NUMBER ?? "";
  return raw
    .split(",")
    .map((number) => number.trim())
    .filter(Boolean);
}

async function sendOne(input: {
  sid: string;
  token: string;
  from: string;
  to: string;
  prefix: string;
  channel: AlertChannel;
  lead: LeadRow;
}): Promise<{ to: string; ok: boolean; status: string }> {
  const { sid, token, from, to, prefix, channel, lead } = input;
  const body = new URLSearchParams({
    From: `${prefix}${from}`,
    To: `${prefix}${to}`,
    Body: buildSmsBody(lead),
  });

  try {
    const response = await fetch(`https://api.twilio.com/2010-04-01/Accounts/${sid}/Messages.json`, {
      method: "POST",
      headers: {
        // Basic auth. `token` never appears in a log line: only the parsed
        // response message below is ever recorded (lesson L12).
        Authorization: `Basic ${Buffer.from(`${sid}:${token}`).toString("base64")}`,
        "Content-Type": "application/x-www-form-urlencoded",
      },
      body,
    });

    const payload = (await response.json().catch(() => ({}))) as {
      sid?: string;
      status?: string;
      message?: string;
      code?: number;
    };

    if (!response.ok) {
      return {
        to,
        ok: false,
        status: `twilio ${response.status}${payload.code ? ` (${payload.code})` : ""}: ${payload.message ?? "unknown"}`,
      };
    }
    return { to, ok: true, status: `${channel} ${payload.status ?? "queued"} ${payload.sid ?? ""}`.trim() };
  } catch (error) {
    return { to, ok: false, status: `twilio request failed: ${(error as Error).message}` };
  }
}
