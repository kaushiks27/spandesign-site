# Project State — spandesign-site

> Single source of truth for CURRENT state. Read at every session start. Keep the "Current" block honest, short, and token-lean: ONLY the latest slice entry + live pointers + one Next action live here. Every superseded entry moves to `project_state_part_2.md` in the same session that supersedes it (CLAUDE.md principle 15) — if this file can't be read in one Read call, it has failed.

## Current

- **Version:** v0.3 — S-1 shipped 01-09-2026. Design system + home page live in both languages.
- **App name:** spandesign-site
- **Phase (one line):** S-1 ✅ done and verified by Kaushik; S-2 (content pages) is next and unstarted.
- **Live:** https://spandesign-site.fly.dev — `/` Dutch, `/en` English. **Not yet redeployed with S-1**; the home page is on `main` and local, Fly still serves the S-0 hello page.
- **Active slicing plan:** [`01092026_spandesign_site/slicing_plan.md`](01092026_spandesign_site/slicing_plan.md) — LOCKED. B-0 🟡 (still awaiting Kaushik's verify), S-0 ✅, S-1 ✅, S-2 → S-6 ⏳.
- **Design system:** [`design_system.md`](design_system.md) — colour measured from the logo, the two-blue rule, the 0.65 scrim, type and motion tokens. Read before any UI work.
- **Active checkpoint:** [`checkpoints/spandesign_site_in_progress.md`](checkpoints/spandesign_site_in_progress.md)
- **Verification tooling:** [`checkpoints/s1_tools/`](checkpoints/s1_tools/) — the measured contrast sweep and overflow probe that lessons L15 and L16 now require on every user-facing slice.
- **Stack (as built):** Next.js 16.3.3 · React 19.2.8 · TypeScript 5.9.3 · Tailwind 4.3.3 · `next-intl` 4.14.1 · Inter via `next/font` · Node 24.18 · pnpm 11.9
- **Git:** `main` at `bb64591`, pushed to **private** repo https://github.com/kaushiks27/spandesign-site (`isPrivate=true` re-verified at S-1).
- **App server:** `cd app && pnpm dev` → http://localhost:3000. Prod: `flyctl deploy --remote-only --ha=false` from `app/`.
- **Database:** `spandesign-site-db` (unmanaged Fly Postgres, `ams`, org `aura-442`), attached; `DATABASE_URL` a deployed secret. Empty — only S-4 writes to it.
- **Tooling installed:** 10 emilkowalski skills + 13 taste-skill skills in `.claude/skills/` · `flyctl` · **open-design 0.21.1, repaired and working** (start it with `opendesign --no-open`; see known issue #8 before touching it) · `humanizer` · `uv` · `gh`.

## Next action

Run **S-2 (content pages)**: 4 product pages, 6 branch pages, about, FAQ, downloads. The home page's product and branch tiles currently have no destinations, so S-2 is what makes them real links. Copy is Dutch first from `site_text/*.md` and the meeting, then a `humanizer` pass, then English, then one doc to Michael for sign-off. Reuse the S-1 components and tokens; do not fork them. Two open items carried from S-1: the hero video is still Kaushik's to generate (poster ships until then), and Lighthouse ≥90 has not been measured.

## Backlog

Carried from the slicing plan, not re-litigated here:

- **X-1** Ops track: quotes within 24 h, invoices, the monthly admin task. Own Gate 1.
- **X-2** Grid-wide AI upscale of the 281 photos.
- **X-3** "Upload your room, see it with a ceiling" (meeting 52:04).
- **X-4** CRM sync of quiz leads, after a CRM exists.

## History

Superseded "Current" blocks live in [`project_state_part_2.md`](project_state_part_2.md). Slice detail also lives in `directives/checkpoints/` and the decisions log.
