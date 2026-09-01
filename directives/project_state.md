# Project State — spandesign-site

> Single source of truth for CURRENT state. Read at every session start. Keep the "Current" block honest, short, and token-lean: ONLY the latest slice entry + live pointers + one Next action live here. Every superseded entry moves to `project_state_part_2.md` in the same session that supersedes it (CLAUDE.md principle 15) — if this file can't be read in one Read call, it has failed.

## Current

- **Version:** v0.2 — S-0 shipped 01-09-2026. Bilingual scaffold live.
- **App name:** spandesign-site
- **Phase (one line):** S-0 ✅ done; S-1 (design system + home page) is next and unstarted.
- **Live:** https://spandesign-site.fly.dev — `/` Dutch (`lang="nl"`), `/en` English (`lang="en"`). Fly region `ams`, org `aura-442`.
- **Active slicing plan:** [`01092026_spandesign_site/slicing_plan.md`](01092026_spandesign_site/slicing_plan.md) — LOCKED. B-0 🟡 (still awaiting Kaushik's verify), S-0 ✅, S-1 → S-6 ⏳.
- **Active checkpoint:** [`checkpoints/spandesign_site_in_progress.md`](checkpoints/spandesign_site_in_progress.md)
- **Stack (as built):** Next.js 16.3.3 · React 19.2.8 · TypeScript 5.9.3 · Tailwind 4.3.3 · `next-intl` 4.14.1 · Node 24.18 · pnpm 11.9
- **Git:** `main` at `20514c8`, pushed to **private** repo https://github.com/kaushiks27/spandesign-site (`isPrivate=true` verified). This is what closed known issue #1; making the repo public reopens it.
- **App server:** `cd app && pnpm dev` → http://localhost:3000. Prod: `flyctl deploy --remote-only --ha=false` from `app/`.
- **Database:** `spandesign-site-db` (unmanaged Fly Postgres, `ams`, org `aura-442`), attached to the app; `DATABASE_URL` is a deployed Fly secret. Empty — only S-4 writes to it.
- **Tooling installed:** 10 emilkowalski skills in `.claude/skills/` · `flyctl` at `~/.fly/bin` (in `~/.zshrc`) · open-design 0.21.1 in `/Applications`, shim at `~/.local/bin/opendesign`, MCP wired in `.mcp.json` · `humanizer` · `uv` · `gh`.

## Next action

Run **S-1 (design system + home page)**. Start the open-design daemon (`opendesign`, then check `.mcp.json` connects) and derive colour tokens from `01092026_spandesign_site/assets/2019/10/Span-Design-Logo-RGB-v2.png` through `apple-design`; generate 3 home variants with open-design and pick one. Lock the slice at Step 0 first. Note the hero video from `hero_video_walkthrough.md` is Kaushik's to generate — the poster ships first if it is late.

## Backlog

Carried from the slicing plan, not re-litigated here:

- **X-1** Ops track: quotes within 24 h, invoices, the monthly admin task. Own Gate 1.
- **X-2** Grid-wide AI upscale of the 281 photos.
- **X-3** "Upload your room, see it with a ceiling" (meeting 52:04).
- **X-4** CRM sync of quiz leads, after a CRM exists.

## History

Superseded "Current" blocks live in [`project_state_part_2.md`](project_state_part_2.md). Slice detail also lives in `directives/checkpoints/` and the decisions log.
