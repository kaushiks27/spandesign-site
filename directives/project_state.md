# Project State — spandesign-site

> Single source of truth for CURRENT state. Read at every session start. Keep the "Current" block honest, short, and token-lean: ONLY the latest slice entry + live pointers + one Next action live here. Every superseded entry moves to `project_state_part_2.md` in the same session that supersedes it (CLAUDE.md principle 15) — if this file can't be read in one Read call, it has failed.

## Current

- **Version:** v1.2 LIVE on https://spandesign.pro (19-10-2026), open to crawlers; fly.dev and www redirect to it.
- **App name:** spandesign-site
- **Phase (one line):** **Launch batch (batch 5) on spandesign.pro: L-0 ✅, L-1 ✅, L-2 ✅ (site live), L-3 ⏳ next.** Website S-0 to S-5 ✅, S-6 superseded. Batch 3 ✅. Batch 4: B4-0 to B4-4 ✅, **B4-5 and B4-5b 🟡 still at their verify gates, uncommitted**, B4-6 ⏳.
- **Why the target moved.** On 25-09-2026 Michael split the business: spandesign.nl stays exactly as it is, spandesign.pro is big projects. The new site goes live on spandesign.pro and becomes SPANdesign PRO later (R-1). Evidence: `25092026_span_rebrand_web/image.png` (a WhatsApp screenshot, deliberately not committed).
- **L-2 ✅ (commit `9101107`, verified by Kaushik 19-10-2026).** spandesign.pro is LIVE and indexable: robots Allow, `index, follow`,
  canonical/hreflang/sitemap on .pro; www and fly.dev 308 to it in one hop; price published on Kaushik's dated approval
  (#15 open for Michael's own word); IndexNow key in place. PSI medians: .pro mobile 94/100/100/100, Agentic 3/3; .nl
  mobile 49/94/69/100, 0/2 ([`19102026_launch/pagespeed_19102026.png`](19102026_launch/pagespeed_19102026.png)).
  Rollback: redeploy image `deployment-01M34S3Z6JXD23C2S18VN9G9NA`. L-1 and L-0 history in `project_state_part_2.md`.
- **Decisions that bind the next three slices** ([`19102026_launch/decisions_log_launch.md`](19102026_launch/decisions_log_launch.md)): launch as-is, no rebrand first; duplicate text with .nl accepted for now; **price published on Kaushik's dated approval** (#15 test widened, never deleted, at L-2); same company details; no Google accounts yet, but the site opens to crawlers; spandesign.pro is the main address; Michael's 25-09 "Perfect" is the go-live OK.
- **Lead alerts:** EMAIL ONLY, to Kaushik and Michael (addresses in the Fly secret `ALERT_EMAIL_TO`; verified by test lead id 3, 19-10-2026).
  SMS off (`ALERT_CHANNEL=off`): Twilio refused every SMS to Michael's +31 number (21408). Backlog X-9.
- **Twilio token still leaked, shared by four Fly apps.** Rotation deferred by Kaushik: backlog X-8.
- **Active slicing plan:** [`19102026_launch/slicing_plan.md`](19102026_launch/slicing_plan.md) (LOCKED 19-10-2026). Batch 4: [`22092026_2pager/slicing_plan.md`](22092026_2pager/slicing_plan.md).
- **Active checkpoint:** [`checkpoints/launch_in_progress.md`](checkpoints/launch_in_progress.md).
- **Stack (as built):** Next.js 16.3.3 · React 19.2.8 · TypeScript 5.9.3 · Tailwind 4.3.3 · `next-intl` 4.14.1 · `pg` 8.23 · Inter via `next/font` · Node 24.18 · pnpm 11.9
- **Git:** `main` pushed to https://github.com/kaushiks27/spandesign-site.
- **App server:** `cd app && pnpm dev` -> http://localhost:3000. Prod: `flyctl deploy --remote-only --ha=false` from `app/`.

## Next action

**L-3, ideally 24 h after go-live (20-10-2026 or later):** IndexNow already SENT (19-10 13:57 UTC, 202; do not resend). Check Search Console (sitemap Success, ~106 pages; `site:spandesign.pro`), re-check
certificates, redirects, robots, uptime; pointer sync per the plan (S-6 superseded, duplicate-content issue for R-2).
#25 looks fixed (www CNAME now `jpp8mzg.spandesign-site.fly.dev`): confirm and close. Kaushik sends Michael the go-live
text + image ([`19102026_launch/whatsapp_golive_michael.md`](19102026_launch/whatsapp_golive_michael.md)).

Carried: B4-5 and B4-5b wait at their gates (history in `project_state_part_2.md`); hero video not generated;
issue #23 open by design.

## Backlog

Carried from the slicing plans, not re-litigated here:

- **X-1** Ops track: quotes within 24 h, invoices, the monthly admin task. Own Gate 1.
- **X-2** Grid-wide AI upscale of the 281 photos.
- **X-3** "Upload your room, see it with a ceiling" (meeting 52:04).
- **X-4** CRM sync of quiz leads, after a CRM exists.
- **X-5** GA4 behind a consent banner, and Bing Webmaster Tools for spandesign.pro. **Search Console part DONE 19-10-2026** (issue #27: verified, sitemap submitted, indexing requested). Bing can import from Search Console.
- **X-7** RESOLVED 19-10-2026 by decision: spandesign.nl stays as it is, the site launches on spandesign.pro.
- **X-8** Rotate the leaked Twilio auth token across all four Fly apps that share it (L0-A1).
- **X-9** SMS lead alerts, switched OFF at L-2 (L2-A3, 19-10-2026). To restore: enable the Netherlands in Twilio's SMS geo permissions (error 21408 on Michael's +31 number), send one test, set `ALERT_CHANNEL=sms`. Pairs with X-8. Email alerts are live.
- **R-1** SPANdesign PRO rebrand plus a new homepage photo (Michael's ask, 25-09-2026). Own Gate 1.
- **R-2** Rewrite the 36 project texts so spandesign.pro is not a copy of spandesign.nl.

## History

Superseded "Current" blocks live in [`project_state_part_2.md`](project_state_part_2.md), and the oldest tranche in [`project_state_part_3.md`](project_state_part_3.md) (split on 22-09-2026 at the 300-line cap). Slice detail also lives in `directives/checkpoints/` and the decisions log.
