# Project State — spandesign-site

> Single source of truth for CURRENT state. Read at every session start. Keep the "Current" block honest, short, and token-lean: ONLY the latest slice entry + live pointers + one Next action live here. Every superseded entry moves to `project_state_part_2.md` in the same session that supersedes it (CLAUDE.md principle 15) — if this file can't be read in one Read call, it has failed.

## Current

- **Version:** v0.6 — S-4 shipped 01-09-2026 (`4b73c3f`). The quiz, the lead store and both alerts work end to end.
- **App name:** spandesign-site
- **Phase (one line):** S-4 ✅ done and verified by Kaushik; S-5 (SEO/AEO layer, redirects, Search Console, GA4 behind consent) is next and unstarted.
- **Live:** https://spandesign-site.fly.dev — **still serving the S-0 hello page.** S-1 to S-4 are local only. Nothing has been deployed since S-0.
- **Published URLs:** 104 public + `/admin/leads` (noindex, password, outside the locale tree, so it publishes no second URL).
- **Active slicing plan:** [`01092026_spandesign_site/slicing_plan.md`](01092026_spandesign_site/slicing_plan.md) — LOCKED. B-0 🟡, S-0 to S-3 ✅, S-4 ✅, S-5 → S-6 ⏳.
- **Quiz:** 7 steps on `/contact` and `/en/contact`. Scoring is `app/src/lib/quiz.ts`, pure and covered by 34 `node --test` cases. Weights come from the meeting (stage and timeline carry the most, because low intent and long timelines are what wasted Michael's last 60 leads).
- **Leads:** Postgres `leads`, one row per submission with answers, score, reason, the signals behind it, consent, source page and a salted IP hash. Michael corrects a score at `/admin/leads`; the computed score is never overwritten.
- **Alerts:** email live via Resend from `info@buloop.com` (verified domain) to `ALERT_EMAIL_TO`; SMS live via Twilio `+13313203372`, **delivered** in test (`SM020070e789d3597805132f527f203aa1`). `ALERT_CHANNEL` switches sms / whatsapp / off with no code change.
- **Images:** hero poster and 5 of 6 branch photographs replaced with 4K upscales of the same photographs (Kaushik authorised 01-09-2026). `hotel-horeca` keeps its original because no 4K version of that photograph exists. Provenance recorded in `content/branch-images.json`; masters stay gitignored in `data/4k/`.
- **Design system:** [`design_system.md`](design_system.md). S-4 added `.step-enter` (direction-aware step transitions), `.progress-fill` and `.honeypot`.
- **Local database:** Postgres 18 in Docker (`docker start spandesign-pg`). The Fly cluster is private-ingress only and `flyctl postgres connect` is currently broken, see known issue #13.
- **Waiting on Michael:** copy sign-off docs (project text still not in them), `project_tags_for_michael.csv`, known issue #11 (Wenteltrap city), **and his mobile number** — `MICHAEL_ALERT_NUMBER` is currently Kaushik's.
- **Active checkpoint:** [`checkpoints/spandesign_site_in_progress.md`](checkpoints/spandesign_site_in_progress.md)
- **Verification tooling:** [`checkpoints/s4_tools/`](checkpoints/s4_tools/) (`quiz_probe.py` walks all 7 steps in both languages at both widths and drives the admin override; `build_4k_images.py`) + `s3_tools/` + `s2_tools/sweep_all.py` (now takes an explicit url list) + `s1_tools/`.
- **Stack (as built):** Next.js 16.3.3 · React 19.2.8 · TypeScript 5.9.3 · Tailwind 4.3.3 · `next-intl` 4.14.1 · `pg` 8.23 · Inter via `next/font` · Node 24.18 · pnpm 11.9
- **Git:** `main` at `4b73c3f`, pushed to private repo https://github.com/kaushiks27/spandesign-site.
- **App server:** `cd app && pnpm dev` → http://localhost:3000. Prod: `flyctl deploy --remote-only --ha=false` from `app/`.

## Next action

Pull **S-5 (SEO/AEO layer, redirects, Search Console, GA4 behind consent)**: Step 0 intent lock first. It needs every URL to exist, which is now true (104 public + the quiz). Scope per the plan: JSON-LD, hreflang, sitemap, robots allowing the AI crawlers, `llms.txt`, OG images, the 301 map from the 49 old WordPress URLs, GA4 via Michael's GTM behind a consent banner, privacy page.

Carried, none of it blocking S-5: hero video still not generated; Lighthouse >=90 never measured, now four slices old; nothing deployed to Fly since S-0; `MICHAEL_ALERT_NUMBER` is Kaushik's number, not Michael's; the Twilio auth token flagged as leaked is still not rotated (known issue #12); `flyctl postgres connect` is broken (known issue #13); project texts still missing from Michael's copy sign-off doc.

## Backlog

Carried from the slicing plan, not re-litigated here:

- **X-1** Ops track: quotes within 24 h, invoices, the monthly admin task. Own Gate 1.
- **X-2** Grid-wide AI upscale of the 281 photos.
- **X-3** "Upload your room, see it with a ceiling" (meeting 52:04).
- **X-4** CRM sync of quiz leads, after a CRM exists.

## History

Superseded "Current" blocks live in [`project_state_part_2.md`](project_state_part_2.md). Slice detail also lives in `directives/checkpoints/` and the decisions log.
