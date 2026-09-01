# Project State — spandesign-site

> Single source of truth for CURRENT state. Read at every session start. Keep the "Current" block honest, short, and token-lean: ONLY the latest slice entry + live pointers + one Next action live here. Every superseded entry moves to `project_state_part_2.md` in the same session that supersedes it (CLAUDE.md principle 15) — if this file can't be read in one Read call, it has failed.

## Current

- **Version:** v0.5 — S-3 shipped 01-09-2026. References grid + 36 project pages live in both languages.
- **App name:** spandesign-site
- **Phase (one line):** S-3 ✅ done and verified by Kaushik; S-4 (quiz + lead store + alerts) is next and unstarted.
- **Live:** https://spandesign-site.fly.dev — **still serving the S-0 hello page.** S-1, S-2 and S-3 are on `main` and local only; nothing has been deployed since S-0. Deploying is a one-command job whenever Michael needs to see it.
- **Published URLs:** 104 (30 from S-2 + `/referenties`, `/en/references`, 36 Dutch project URLs byte-identical to WordPress at the root, 36 English under `/en/references/`). The map is `app/src/i18n/routing.ts` `pathnames`.
- **Active slicing plan:** [`01092026_spandesign_site/slicing_plan.md`](01092026_spandesign_site/slicing_plan.md) — LOCKED. B-0 🟡 (awaiting verify), S-0 ✅, S-1 ✅, S-2 ✅, S-3 ✅, S-4 → S-6 ⏳.
- **Design system:** [`design_system.md`](design_system.md). S-3 added `--scrim-strong` and the `.photo-scrim` gradient (lengths, not percentages; §1's 0.65 floor holds under every text line).
- **Waiting on Michael:** copy sign-off docs (regenerated at S-3, project text is NOT yet in them; see Next action), `project_tags_for_michael.csv` (regenerated: three display names and two cities changed), and known issue #11 (Wenteltrap: Utrecht or Veghel?).
- **Active checkpoint:** [`checkpoints/spandesign_site_in_progress.md`](checkpoints/spandesign_site_in_progress.md)
- **Verification tooling:** [`checkpoints/s3_tools/`](checkpoints/s3_tools/) (image build, filter probe, card contrast) + [`s2_tools/sweep_all.py`](checkpoints/s2_tools/sweep_all.py) (now sweeps all 104 urls) + [`s1_tools/`](checkpoints/s1_tools/) (CDP drivers, `.venv`).
- **Stack (as built):** Next.js 16.3.3 · React 19.2.8 · TypeScript 5.9.3 · Tailwind 4.3.3 · `next-intl` 4.14.1 · Inter via `next/font` · Node 24.18 (`node --test` for unit tests) · pnpm 11.9
- **Git:** `main` at `a5828f6`, pushed to private repo https://github.com/kaushiks27/spandesign-site.
- **App server:** `cd app && pnpm dev` → http://localhost:3000. Prod: `flyctl deploy --remote-only --ha=false` from `app/`.
- **Database:** `spandesign-site-db` (unmanaged Fly Postgres, `ams`, org `aura-442`), attached; `DATABASE_URL` a deployed secret. Empty until S-4.
- **Tooling installed:** 10 emilkowalski skills + 13 taste-skill skills · `flyctl` · open-design 0.21.1 (`opendesign --no-open`; project `spandesign-references-s3` holds the three S-3 variants) · `humanizer` · `uv` · `gh`.

## Next action

Run **S-4 (quiz + lead store + alerts)**: Step 0 intent lock first (L4 questions, hot/warm/cold score with a shown reason, Postgres `leads`, email + one WhatsApp/SMS, honeypot + rate limit). Before or alongside: add the 36 project texts to Michael's copy sign-off doc (`build_signoff_docs.py` reads `nl.json` only today; extend it to read `project-text.json`), then pull **S-4 (quiz + lead store + alerts)**. Still carried: hero video (Kaushik), Lighthouse ≥90 not measured (three slices old), nothing deployed since S-0.

## Backlog

Carried from the slicing plan, not re-litigated here:

- **X-1** Ops track: quotes within 24 h, invoices, the monthly admin task. Own Gate 1.
- **X-2** Grid-wide AI upscale of the 281 photos.
- **X-3** "Upload your room, see it with a ceiling" (meeting 52:04).
- **X-4** CRM sync of quiz leads, after a CRM exists.

## History

Superseded "Current" blocks live in [`project_state_part_2.md`](project_state_part_2.md). Slice detail also lives in `directives/checkpoints/` and the decisions log.
