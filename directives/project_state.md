# Project State — spandesign-site

> Single source of truth for CURRENT state. Read at every session start. Keep the "Current" block honest, short, and token-lean: ONLY the latest slice entry + live pointers + one Next action live here. Every superseded entry moves to `project_state_part_2.md` in the same session that supersedes it (CLAUDE.md principle 15) — if this file can't be read in one Read call, it has failed.

## Current

- **Version:** v0.4 — S-2 shipped 01-09-2026. 13 content pages live in both languages.
- **App name:** spandesign-site
- **Phase (one line):** S-2 ✅ done and verified by Kaushik; S-3 (references grid) is next and unstarted.
- **Live:** https://spandesign-site.fly.dev — **still serving the S-0 hello page.** S-1 and S-2 are on `main` and local only; nothing has been deployed since S-0. Deploying is a one-command job whenever Michael needs to see it.
- **Published URLs:** 30. Dutch slugs are byte-identical to the WordPress ones, so those pages need no 301 at S-5. The full map is `app/src/i18n/routing.ts` `pathnames`.
- **Active slicing plan:** [`01092026_spandesign_site/slicing_plan.md`](01092026_spandesign_site/slicing_plan.md) — LOCKED. B-0 🟡 (still awaiting Kaushik's verify), S-0 ✅, S-1 ✅, S-2 ✅, S-3 → S-6 ⏳.
- **Design system:** [`design_system.md`](design_system.md) — colour measured from the logo, the two-blue rule, the 0.65 scrim, and the no-painted-gap-grid rule added at S-2. Read before any UI work.
- **Waiting on Michael:** [`01092026_spandesign_site/copy_signoff_s2.md`](01092026_spandesign_site/copy_signoff_s2.md) + [part 2](01092026_spandesign_site/copy_signoff_s2_part_2.md) (all Dutch copy, 5 open questions) and [`project_tags_for_michael.csv`](01092026_spandesign_site/project_tags_for_michael.csv) (36 projects, 16 rows need him). Both are generated from what ships, so re-run the script rather than editing them.
- **Active checkpoint:** [`checkpoints/spandesign_site_in_progress.md`](checkpoints/spandesign_site_in_progress.md)
- **Verification tooling:** [`checkpoints/s2_tools/`](checkpoints/s2_tools/) — the batched contrast/overflow/image sweep over every url at both widths, the copy lint, and the three generators. [`checkpoints/s1_tools/`](checkpoints/s1_tools/) holds the CDP drivers and the `.venv` they need.
- **Stack (as built):** Next.js 16.3.3 · React 19.2.8 · TypeScript 5.9.3 · Tailwind 4.3.3 · `next-intl` 4.14.1 · Inter via `next/font` · Node 24.18 · pnpm 11.9
- **Git:** `main` at `d937b61`, pushed to **private** repo https://github.com/kaushiks27/spandesign-site (`isPrivate=true` re-verified at S-2).
- **App server:** `cd app && pnpm dev` → http://localhost:3000. Prod: `flyctl deploy --remote-only --ha=false` from `app/`.
- **Database:** `spandesign-site-db` (unmanaged Fly Postgres, `ams`, org `aura-442`), attached; `DATABASE_URL` a deployed secret. Empty — only S-4 writes to it.
- **Tooling installed:** 10 emilkowalski skills + 13 taste-skill skills in `.claude/skills/` · `flyctl` · **open-design 0.21.1, repaired and working** (start it with `opendesign --no-open`; see known issue #8 before touching it) · `humanizer` · `uv` · `gh`.

## Next action

Run **S-3 (references grid)**: a `/referenties` page with branch × product filters, URL-addressable (`?branche=zwembad&product=akoestisch`), project detail pages, and related projects. **The tagging S-3 was supposed to do is already done** — `app/content/projects.json` holds all 36 projects tagged with per-tag evidence, so S-3 inherits the data and builds the grid and the detail pages on top of it. The S-2 project tables list buildings by name and city but do not link anywhere yet; S-3 is what makes those rows clickable. Three items carried forward: the hero video is still Kaushik's to generate, Lighthouse ≥90 has still not been measured, and nothing since S-0 has been deployed to Fly.

## Backlog

Carried from the slicing plan, not re-litigated here:

- **X-1** Ops track: quotes within 24 h, invoices, the monthly admin task. Own Gate 1.
- **X-2** Grid-wide AI upscale of the 281 photos.
- **X-3** "Upload your room, see it with a ceiling" (meeting 52:04).
- **X-4** CRM sync of quiz leads, after a CRM exists.

## History

Superseded "Current" blocks live in [`project_state_part_2.md`](project_state_part_2.md). Slice detail also lives in `directives/checkpoints/` and the decisions log.
