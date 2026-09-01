# Project State — spandesign-site

> Single source of truth for CURRENT state. Read at every session start. Keep the "Current" block honest, short, and token-lean: ONLY the latest slice entry + live pointers + one Next action live here. Every superseded entry moves to `project_state_part_2.md` in the same session that supersedes it (CLAUDE.md principle 15) — if this file can't be read in one Read call, it has failed.

## Current

- **Version:** v0.1 — workspace scaffolded 01-09-2026. No app code yet.
- **App name:** spandesign-site
- **Phase (one line):** bundle landed and plan locked; S-0 (bootstrap) not started.
- **Active slicing plan:** [`01092026_spandesign_site/slicing_plan.md`](01092026_spandesign_site/slicing_plan.md) — LOCKED 01-09-2026. B-0 🟡 (awaiting Kaushik's verify), S-0 → S-6 all ⏳.
- **Active checkpoint:** [`checkpoints/workspace_setup_in_progress.md`](checkpoints/workspace_setup_in_progress.md)
- **Stack:** Next.js route handlers + typed `lib/` (TS) · Next.js + Tailwind + `next-intl` · Fly Postgres `ams` · deploy Fly.io `ams`, Aura org
- **Git:** not a git repo yet. `git init` not run, no remote. Ask before adding one, and settle known issue #1 first.
- **App server:** not scaffolded yet.
- **Blocking installs:** emilkowalski/skills, open-design, `flyctl` — all missing, all S-0 work (L8).

## Next action

Run **S-0 (bootstrap)** from the locked slicing plan: install the missing tools, scaffold Next.js + TypeScript + Tailwind + `next-intl` with NL at `/` and EN at `/en/`, deploy a hello page to Fly `ams` in the Aura org. Lock the slice at Step 0 first. Kaushik's B-0 verify (5 random assets against the live site, the research sources, the photo picks) can run in parallel.

## Backlog

Carried from the slicing plan, not re-litigated here:

- **X-1** Ops track: quotes within 24 h, invoices, the monthly admin task. Own Gate 1.
- **X-2** Grid-wide AI upscale of the 281 photos.
- **X-3** "Upload your room, see it with a ceiling" (meeting 52:04).
- **X-4** CRM sync of quiz leads, after a CRM exists.

## History

Per-slice version history moves to `project_state_part_2.md` once this file's Current block is superseded. Slice detail also lives in `directives/checkpoints/` and the decisions log.
