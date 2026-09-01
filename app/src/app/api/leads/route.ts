import { NextResponse } from "next/server";
import { sendEmailAlert, sendPhoneAlert } from "@/lib/alerts";
import { hashIp, insertLead, recordAlertResult } from "@/lib/leads";
import { checkRateLimit } from "@/lib/rate-limit";
import { validateSubmission } from "@/lib/quiz";

/**
 * `POST /api/leads` — the only runtime write path on the whole site.
 *
 * ORDER OF OPERATIONS, AND WHY IT IS THIS ORDER.
 *   1. Cheap rejections first (honeypot, elapsed time, rate limit) so an abusive
 *      request never reaches the database.
 *   2. Validate, then score, then STORE. The row is committed before any vendor
 *      is called.
 *   3. Alert, and record what each channel actually did on the row.
 *
 * Step 2 preceding step 3 is the load-bearing part. A lead that is stored but
 * un-alerted is recoverable from the admin page; a lead that was alerted but not
 * stored is gone. So the visitor gets a success the moment the row exists, and
 * every alert outcome, including a failure, is written back afterwards.
 */

// The route touches a database and two vendors. Nothing about it is static.
export const dynamic = "force-dynamic";

/** Bots fill in every field they find, including the one no human can see. */
const HONEYPOT_FIELD = "website";

/**
 * A human cannot answer six questions and type their details in under three
 * seconds. This is a cost-raiser, not a wall: the value is client-supplied and
 * therefore forgeable, which is exactly why it sits alongside the rate limit
 * rather than instead of it.
 */
const MIN_ELAPSED_MS = 3000;

function clientIp(request: Request): string | null {
  // Fly sets `fly-client-ip`. The x-forwarded-for fallback covers local dev.
  return (
    request.headers.get("fly-client-ip") ??
    request.headers.get("x-forwarded-for")?.split(",")[0]?.trim() ??
    null
  );
}

export async function POST(request: Request) {
  let body: unknown;
  try {
    body = await request.json();
  } catch {
    return NextResponse.json({ ok: false, error: "invalid_json" }, { status: 400 });
  }

  const payload = (typeof body === "object" && body !== null ? body : {}) as Record<string, unknown>;

  // --- 1. Cheap rejections -------------------------------------------------

  // A filled honeypot gets a 200 with a stored:false flag. Telling a bot it was
  // detected only teaches whoever wrote it to fix it.
  if (typeof payload[HONEYPOT_FIELD] === "string" && payload[HONEYPOT_FIELD].trim() !== "") {
    return NextResponse.json({ ok: true, stored: false });
  }

  const startedAt = Number(payload.startedAt);
  if (Number.isFinite(startedAt) && Date.now() - startedAt < MIN_ELAPSED_MS) {
    return NextResponse.json({ ok: true, stored: false });
  }

  const ip = clientIp(request);
  const limit = checkRateLimit(hashIp(ip) ?? ip ?? "unknown");
  if (!limit.allowed) {
    return NextResponse.json(
      { ok: false, error: "rate_limited" },
      { status: 429, headers: { "Retry-After": String(limit.retryAfterSeconds) } },
    );
  }

  // --- 2. Validate, score, store ------------------------------------------

  const validation = validateSubmission(payload);
  if (!validation.ok) {
    return NextResponse.json({ ok: false, error: "invalid", fields: validation.errors }, { status: 422 });
  }

  const { scoreLead } = await import("@/lib/quiz");
  const scored = scoreLead(validation.answers);

  let lead;
  try {
    lead = await insertLead({
      answers: validation.answers,
      scored,
      sourcePage: typeof payload.sourcePage === "string" ? payload.sourcePage.slice(0, 300) : "/contact",
      locale: payload.locale === "en" ? "en" : "nl",
      ip,
    });
  } catch (error) {
    // The visitor spent two minutes on this. Say plainly that it did not save,
    // rather than showing a success for a lead that does not exist.
    console.error("[leads] insert failed:", (error as Error).message);
    return NextResponse.json({ ok: false, error: "storage_failed" }, { status: 503 });
  }

  // --- 3. Alert, and record what happened ---------------------------------

  const adminUrl = process.env.ADMIN_BASE_URL ? `${process.env.ADMIN_BASE_URL}/admin/leads` : null;

  const [email, phone] = await Promise.all([sendEmailAlert(lead, adminUrl), sendPhoneAlert(lead)]);

  await Promise.all([
    recordAlertResult(lead.id, "email", email.status).catch(() => undefined),
    recordAlertResult(lead.id, "sms", phone.status).catch(() => undefined),
  ]);

  if (!email.ok) console.error(`[leads] lead ${lead.id} email alert: ${email.status}`);
  if (!phone.ok) console.warn(`[leads] lead ${lead.id} phone alert: ${phone.status}`);

  return NextResponse.json({ ok: true, stored: true, id: lead.id });
}
