# Project State — spandesign-site

> Single source of truth for CURRENT state. Read at every session start. Keep the "Current" block honest, short, and token-lean: ONLY the latest slice entry + live pointers + one Next action live here. Every superseded entry moves to `project_state_part_2.md` in the same session that supersedes it (CLAUDE.md principle 15) — if this file can't be read in one Read call, it has failed.

## Current

- **Version:** v0.9 — batch 3 P-2 shipped 02-09-2026 and deployed. Every gap P-1 measured that was ours to fix is closed, and the price band is on the preview for Michael to read.
- **App name:** spandesign-site
- **Phase (one line):** P-0, P-1, P-2 ✅. **P-3a (GetLayers Gate 2 + library audit) is 🟡 IN PROGRESS: the plugin is installed and authenticated, the audit needs one restart to reach the tools.** P-3b (the motion build) follows, then S-6 go-live.
- **Live:** https://spandesign-site.fly.dev, deployed 02-09-2026 with the FAQ blocks and the price. Still `noindex` + `Disallow: /` by design.
- **Measured, both runs from one script** (`checkpoints/p1_tools/seo_audit.py`): Lighthouse SEO **100** on 7 page types x 2 widths; accessibility **100** everywhere after the references fix; performance **97** on all 7 page types on Fly with every LCP under 2500 ms; structured data complete **14/14**; extractability **48/48**; AI answers **30/30, cited 6 of 6** against spandesign.nl's 16/20 cited 2 of 4. Reports: [`02092026_landing_page/p2_before_after.md`](02092026_landing_page/p2_before_after.md).
- **The price is published, and gated.** `app/content/pricing.json` carries Michael's own band from the meeting at 12:33, switched on by Kaushik for the preview. `michael_confirmed` is **false**, and a test in `app/src/lib/faq.test.ts` fails the build if the site targets anything but a preview host while it stays false. **This blocks S-6.**
- **Published URLs:** 104 public + privacy + `/admin/leads`. Product and branch pages now carry a five-question FAQ block plus the price, marked up as `FAQPage`.
- **Waiting on Michael:** the three questions in [`02092026_landing_page/vragen_voor_michael_prijs.md`](02092026_landing_page/vragen_voor_michael_prijs.md) (confirm the price, the lead time, an acoustic absorption value), plus the S-2 copy sign-off, the tag CSV, known issue #11 and his mobile number.
- **GetLayers is installed and authenticated** (`getlayers@getlayers` v0.1.0 enabled; `plugin:getlayers:getlayers` ✔ Connected). **Waiting on Kaushik:** one restart of Claude Code, because a plugin's MCP registers at session start and this session predates the plugin. Gate 2 is not stamped passed until `getlayers_start` answers (L14).
- **Active slicing plan:** [`02092026_landing_page/slicing_plan.md`](02092026_landing_page/slicing_plan.md) — LOCKED. P-0, P-1, P-2 ✅, P-3a 🟡, P-3b next, P-4 conditional. Website plan: S-0 to S-5 ✅, S-6 ⏳.
- **Active checkpoint:** [`checkpoints/spandesign_site_in_progress.md`](checkpoints/spandesign_site_in_progress.md)
- **Verification tooling:** [`checkpoints/p1_tools/`](checkpoints/p1_tools/) + `s5_tools/` + `s4_tools/` + `s3_tools/` + `s2_tools/` + `s1_tools/`.
- **Stack (as built):** Next.js 16.3.3 · React 19.2.8 · TypeScript 5.9.3 · Tailwind 4.3.3 · `next-intl` 4.14.1 · `pg` 8.23 · Inter via `next/font` · Node 24.18 · pnpm 11.9
- **Git:** `main` pushed to https://github.com/kaushiks27/spandesign-site.
- **App server:** `cd app && pnpm dev` → http://localhost:3000. Prod: `flyctl deploy --remote-only --ha=false` from `app/`.

## Next action

Restart Claude Code so the `getlayers_*` tools register, call `getlayers_start` to close Gate 2 on behaviour rather than on a file listing (L14), then run the B3-L11 audit: all 10 Sections and all 42 Templates read individually, Scenes (114) / Backgrounds (78) / Gradients (1088) searched in our own words, ending in three picks and one recommendation. Kaushik picks before any code; the build is P-3b.

Carried: hero video still not generated; `ALERT_PHONE_TO` is Kaushik's number; Twilio auth token not rotated (known issue #12); `flyctl postgres connect` broken (known issue #13); project texts still missing from Michael's copy sign-off doc.
## Backlog

Carried from the slicing plans, not re-litigated here:

- **X-1** Ops track: quotes within 24 h, invoices, the monthly admin task. Own Gate 1.
- **X-2** Grid-wide AI upscale of the 281 photos.
- **X-3** "Upload your room, see it with a ceiling" (meeting 52:04).
- **X-4** CRM sync of quiz leads, after a CRM exists.
- **X-5** GA4 via Michael's GTM behind a consent banner, Search Console verification (moved out of S-5 by Kaushik, 01-09-2026). Needs his GTM id and Search Console access.
## History

Superseded "Current" blocks live in [`project_state_part_2.md`](project_state_part_2.md). Slice detail also lives in `directives/checkpoints/` and the decisions log.
