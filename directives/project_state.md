# Project State — spandesign-site

> Single source of truth for CURRENT state. Read at every session start. Keep the "Current" block honest, short, and token-lean: ONLY the latest slice entry + live pointers + one Next action live here. Every superseded entry moves to `project_state_part_2.md` in the same session that supersedes it (CLAUDE.md principle 15) — if this file can't be read in one Read call, it has failed.

## Current

- **Version:** v1.1 deployed on `spandesign-site.fly.dev`, still `noindex` by design.
- **App name:** spandesign-site
- **Phase (one line):** **Launch batch (batch 5) on spandesign.pro: L-0 ✅, L-1 ⏳ next.** Website S-0 to S-5 ✅, S-6 superseded. Batch 3 ✅. Batch 4: B4-0 to B4-4 ✅, **B4-5 and B4-5b 🟡 still at their verify gates, uncommitted**, B4-6 ⏳.
- **Why the target moved.** On 25-09-2026 Michael split the business: spandesign.nl stays exactly as it is, spandesign.pro is big projects. The new site goes live on spandesign.pro and becomes SPANdesign PRO later (R-1). Evidence: `25092026_span_rebrand_web/image.png` (a WhatsApp screenshot, deliberately not committed).
- **L-0 ✅ (commit `73f7474`).** Emergency database access restored (#13, and #7's leaked value retired); image measured at 152.7 MB (#10); every spandesign.pro DNS record saved in [`19102026_launch/rollback_spandesign_pro_dns.md`](19102026_launch/rollback_spandesign_pro_dns.md), including 10 Microsoft 365 records L-1 must never touch.
- **Decisions that bind the next three slices** ([`19102026_launch/decisions_log_launch.md`](19102026_launch/decisions_log_launch.md)): launch as-is, no rebrand first; duplicate text with .nl accepted for now; **price published on Kaushik's dated approval** (#15 test widened, never deleted, at L-2); same company details; no Google accounts yet, but the site opens to crawlers; spandesign.pro is the main address; Michael's 25-09 "Perfect" is the go-live OK.
- **Lead alerts:** Kaushik says production already sends them to Michael (19-10-2026). Not verified by us; the L-2 test lead proves it.
- **Twilio token still leaked, shared by four Fly apps.** Rotation deferred by Kaushik: backlog X-8.
- **Active slicing plan:** [`19102026_launch/slicing_plan.md`](19102026_launch/slicing_plan.md) (LOCKED 19-10-2026). Batch 4: [`22092026_2pager/slicing_plan.md`](22092026_2pager/slicing_plan.md).
- **Active checkpoint:** [`checkpoints/launch_in_progress.md`](checkpoints/launch_in_progress.md).
- **Stack (as built):** Next.js 16.3.3 · React 19.2.8 · TypeScript 5.9.3 · Tailwind 4.3.3 · `next-intl` 4.14.1 · `pg` 8.23 · Inter via `next/font` · Node 24.18 · pnpm 11.9
- **Git:** `main` pushed to https://github.com/kaushiks27/spandesign-site.
- **App server:** `cd app && pnpm dev` -> http://localhost:3000. Prod: `flyctl deploy --remote-only --ha=false` from `app/`.

## Next action

**L-1: point spandesign.pro at the site, still hidden from Google.** Add the Fly certificates for
`spandesign.pro` and `www`, then write Kaushik's click-by-click GoDaddy steps (first step: export the zone file).
Name every production action in the Step 0 round (lesson L56).

Carried: B4-5 and B4-5b wait at their gates (history in `project_state_part_2.md`); hero video not generated;
issue #23 open by design.

## Backlog

Carried from the slicing plans, not re-litigated here:

- **X-1** Ops track: quotes within 24 h, invoices, the monthly admin task. Own Gate 1.
- **X-2** Grid-wide AI upscale of the 281 photos.
- **X-3** "Upload your room, see it with a ceiling" (meeting 52:04).
- **X-4** CRM sync of quiz leads, after a CRM exists.
- **X-5** Search Console, GA4 behind a consent banner, and Bing Webmaster Tools for spandesign.pro. Widened 19-10-2026 (L-A9): launch goes ahead without them.
- **X-7** RESOLVED 19-10-2026 by decision: spandesign.nl stays as it is, the site launches on spandesign.pro.
- **X-8** Rotate the leaked Twilio auth token across all four Fly apps that share it (L0-A1).
- **R-1** SPANdesign PRO rebrand plus a new homepage photo (Michael's ask, 25-09-2026). Own Gate 1.
- **R-2** Rewrite the 36 project texts so spandesign.pro is not a copy of spandesign.nl.

## History

Superseded "Current" blocks live in [`project_state_part_2.md`](project_state_part_2.md), and the oldest tranche in [`project_state_part_3.md`](project_state_part_3.md) (split on 22-09-2026 at the 300-line cap). Slice detail also lives in `directives/checkpoints/` and the decisions log.
