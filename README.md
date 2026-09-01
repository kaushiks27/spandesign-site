# spandesign-site

The website for SPANdesign BV, Tilburg. Stretch ceilings, acoustic ceilings, stretched walls and
light objects, sold to Dutch companies that own or build big public rooms. Dutch at `/`, English at
`/en/`. It replaces a 25-year-old WordPress that Google cannot find and AI assistants never cite.

## Status

Workspace scaffolded 01-09-2026. No app code yet. The plan is locked and the source bundle has
landed, so nothing about the product is `[PENDING BRIEF]` — read
[`directives/01092026_spandesign_site/slicing_plan.md`](directives/01092026_spandesign_site/slicing_plan.md)
for the 16 locked defaults and the S-0 → S-6 slices. Next slice: **S-0, bootstrap**.

## Stack

| Layer | Tool |
|---|---|
| Backend | Next.js route handlers + typed `lib/` modules (TypeScript) |
| Frontend | Next.js + TypeScript + Tailwind + `next-intl` (NL at `/`, EN at `/en/`) |
| Data store | Fly Postgres (`ams`) for quiz leads; site content as committed JSON + Markdown |
| Deploy | Fly.io, region `ams`, Aura org |

## Setup

The app is scaffolded at S-0. Until then, setup is the S-0 preflight:

| Need | State on this machine (checked 01-09-2026) |
|---|---|
| Node 24, pnpm 11, `uv` | present |
| Python 3.12 | system `python3` is 3.9.6; use `uv` to pin 3.12 |
| `humanizer` skill | present |
| emilkowalski/skills (10 skills) | **missing** — copy verbatim into `.claude/skills/` |
| nexu-io/open-design | **missing** — note `od` resolves to `/usr/bin/od`, not open-design |
| `flyctl` | **missing** |
| `.env.local` keys | `APIFY_KEY`, `ANTHROPIC_KEY` present; Postgres URL, Resend/Postmark, Twilio, GTM id, Search Console still owed |

## Working on this repo

Read [`CLAUDE.md`](CLAUDE.md) first. It is the protocol: kickoff gates, one slice per session,
intent lock before any code. Current state lives in
[`directives/project_state.md`](directives/project_state.md).

**Never commit `data/`** or secrets. `directives/01092026_spandesign_site/context/` holds Michael's
revenue and margin figures and the raw meeting transcript. Settle known issue #1 before this repo
gets a remote.
