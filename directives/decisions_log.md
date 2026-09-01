# Decisions Log — spandesign-site

> Intent-locks and Q&A answers, newest first, under dated headings. Batch-specific interviews live in `directives/DDMMYYYY_<feature>/decisions_log_<batch>.md` — for the website that is [`01092026_spandesign_site/decisions_log_b2_website.md`](01092026_spandesign_site/decisions_log_b2_website.md) (the 16 questions behind L1–L16). This file holds session intent-locks and cross-cutting decisions. When it crosses 300 lines, move the older tranche to `decisions_log_part_2.md` and link it from this header.

<!-- Newest entries go directly below this line -->

## 01-09-2026 — S-0 shipped, and a speed post-mortem

- **S-0 is ✅.** Commit `20514c8` on `main`, pushed to the private repo `kaushiks27/spandesign-site`. Live at https://spandesign-site.fly.dev, Fly `ams`, org `aura-442`. `spandesign-site-db` attached. `pnpm verify` green.
- **Postgres kind: unmanaged (`fly pg`), not managed (`fly mpg`).** Decided by precedent at Kaushik's instruction ("check what company brain repo did"): every DB across the personal, `aura-442` and `unlimited_design` orgs is unmanaged, and company_brain/Hippo went further still. Hippo's pgvector workaround does not apply here — a `leads` table needs no extension. Trade accepted: Fly does not support unmanaged Postgres and we own disaster recovery. Fly's daily volume snapshots (5-day retention) are the DR story until S-4 makes the table real.
- **Kaushik asked, mid-slice, for the execution to be at least 2x faster next slice**, excluding his own approval time. Post-mortem run against the actual call log, not from memory: ~30 of 55 tool calls produced no information. Root causes and their fixes are now a numbered **Execution Speed** section in CLAUDE.md, referenced from Gate 2, Step 0, Step 2 and the enforcement self-check, and logged as lesson L13. The concrete changes: one batched session-start read, absolute paths only, one question round per slice, run the fix an error names before theorising, never delete state to debug, verify config by behaviour, resolve installs from the registry, and a single `pnpm verify` script replacing three calls.

## 01-09-2026 — S-0 intent lock (bootstrap)

**Locked slice (S-0, whole).** Install the Gate 2 tools, scaffold `app/` as Next.js + TypeScript + Tailwind + `next-intl` with NL at `/` and EN at `/en/` and a header toggle that keeps the page, get lint + tsc + build green, provision Fly Postgres and deploy a hello page to Fly `ams` in the Aura org, then `git init` and push to a private GitHub remote. NOT in this slice: design tokens, real copy, hero video, quiz, grid.

**Answers given by Kaushik this session:**

- **Q A | S-0 stays whole, not split.** The Fly deploy and Postgres stay in this session rather than moving to an S-0b. Accepted cost: the slice pauses mid-build for `fly auth login` and for the Aura org slug.
- **Q B | `git init` plus a private GitHub remote.** A private repo is accepted as sufficient protection for `directives/01092026_spandesign_site/context/` (Michael's revenue, margin, targets, raw transcript). **This closes known issue #1** with that reasoning on the record. `data/` and secrets stay gitignored regardless — the private-repo decision covers `context/` only, not PII or keys. `gh` is authenticated as `kaushiks27`.
- **Q C | open-design is installed now, in S-0**, not deferred to S-1, following the plan text literally.
- **Q D | Fly org slug is read, never guessed.** Kaushik completes `fly auth login` in the browser when prompted; the exact slug is confirmed from `fly orgs list` before any app is created.
- **Q E | open-design installs from the signed DMG.** Download `open-design-0.21.1-mac-arm64.dmg`, verify it against the published `.sha256`, mount, copy to `/Applications`. Kaushik launches it once and hands over the Settings → MCP server snippet. Homebrew is NOT installed (rejected as a larger machine footprint than the slice needs).

**Gate 2 preflight, verified on disk rather than from a README (lesson L6):**

- All 10 emilkowalski skills already exist locally at `26_ Xyvorine_Engine/.claude/skills/` — `apple-design`, `animate`, `emil-design-eng`, `review-animations`, `find-animation-opportunities`, `improve-animations`, `animation-vocabulary`, `prototype`, `pick-ui-library`, `ask-sonner`. Copied in, no network needed.
- Present: `humanizer`, Node 24.18.0, pnpm 11.9.0, `uv`, `gh`, `git`.
- Missing: `flyctl`, `brew`, open-design. `od` resolves to `/usr/bin/od` (known issue #4 confirmed by running it).
- **The bundle's open-design install command is wrong.** `od mcp install claude-code` and `curl -fsSL https://open-design.ai/install.sh | sh` do not install the CLI — the hosted script is a 75-line wrapper that exits if `od` is not already on PATH, and `@open-design/cli` returns 404 on npm. The real macOS route is the DMG desktop app. Logged as lesson L8 and known issue #6.

## 01-09-2026 — workspace scaffolded

- Workspace bootstrapped with the `workspace_bootstrap` skill: CLAUDE.md, directives pointer files, Gate 1 planning templates, `.gitignore`, `data/`.
- **App name: `spandesign-site`** (Kaushik, this session). Matches the name S-0 uses in the locked slicing plan, so plan and repo refer to the same thing.
- **The task-bundle-2 folder was MOVED, not copied**, from `resources/to_other_repo/` to `directives/01092026_spandesign_site/` (Kaushik, this session). One copy on disk: two copies of the same plan is the duplicated state principle 15 calls a bug. `resources/` is gone.
- **Nothing is `[PENDING BRIEF]`.** Unlike a cold bootstrap, the brief, the plan and the 16 locked defaults arrived with the bundle. Every domain claim in CLAUDE.md traces to `spandesign_brief.md`, `slicing_plan.md` or `README.md` in the feature folder.
- **Three deviations from the stock `workspace_bootstrap` template, taken deliberately:**
  1. **Gate 1 is marked already done.** The website's slicing plan was locked 01-09-2026 under Q16. A fresh Gate 1 would re-plan settled work. The gate still fires for genuinely new work; X-1 (ops) is named as the known example.
  2. **Gate 3 names emilkowalski/skills + open-design, not `impeccable_fe`.** Locked default L7 binds this repo's design to those. `impeccable_fe`, `superpower_planning` and `find_skills` are also not installed on this machine, so naming them would have written three broken pointers into CLAUDE.md on day one.
  3. **Operating principle 9 says SPANdesign's voice, not Kaushik's.** Locked default L3: this is a client site. The em-dash ban and the banned-buzzword list carry over unchanged; the premium-word rules from growth plan D5 are added.
- **Next decision owed:** the S-0 intent lock. Then known issue #1 (whether Michael's revenue, margin and transcript can be committed) before this repo gets a git remote.
