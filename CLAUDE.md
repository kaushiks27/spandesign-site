# Agent Instructions — spandesign-site

> Persistent memory for the spandesign-site app. Loads at session start. Read it first, always.
> Single source of truth for agent instructions in this repo.

**spandesign-site** is a Buloop app. **Buloop** is a done-for-you **automation agency** — we build automations, AI agents, and workflow integrations for clients.

**What it is:** the website for SPANdesign BV, Tilburg. Stretch ceilings, acoustic ceilings, stretched walls and light objects, sold to Dutch companies that own or build big public rooms. Dutch at `/`, English at `/en/`. It replaces a 25-year-old WordPress that Google cannot find and AI assistants never cite. Live by week six.

**Client, not customer.** SPANdesign is Michael Nijenhuis's company; Kaushik is the builder. Michael approves copy and go-live only. Full context: [`directives/01092026_spandesign_site/spandesign_brief.md`](directives/01092026_spandesign_site/spandesign_brief.md).

**Foundational framing (holds regardless of brief):** Everything you change must preserve (a) **accuracy and traceability** — anything the app derives or displays traces back to its real source; a wrong or invented value is the cardinal sin, and on this project that means never inventing a project, a client, a founding year or a percentage; (b) **human-in-the-loop where the app makes judgment calls** — the quiz's hot/warm/cold score shows Michael its reason and is correctable; (c) **data security and privacy** — EU hosting, consent before any tracker, the quiz stores the minimum; never commit company data, never leak it; (d) **performance** — no blocking the UI on heavy work; the hero video must not cost the Lighthouse score; (e) **accessibility + responsiveness** — semantic, keyboard-navigable, ≥4.5:1 contrast, works 375px → wide desktop; (f) **adaptability under uncertainty** — content is versioned data, not code. Adding a project is a JSON row, not a deploy of new components.

## Layers

**Layer 1 — Directives (What):** SOPs and specs in `directives/*.md`. Goals, data rules, design intent. Phase-specific work lives in dated subfolders: `directives/DDMMYYYY_<feature>/`. The active one is [`directives/01092026_spandesign_site/`](directives/01092026_spandesign_site/).

**Layer 2 — Orchestration (Decide):** You. Read directives, make design/build decisions, ask for clarification, keep pointer files current.

**Layer 3 — Execution (Do):** The app codebase in `app/`. Stack: Next.js route handlers + typed `lib/` modules (TypeScript) backend + Next.js + TypeScript + Tailwind + `next-intl` frontend. Backend: typed modules + tests on real samples. Frontend: reusable typed components, `tsc --noEmit` clean, build green.

## New-Work Kickoff Gates (mandatory preflight — run BEFORE Step 0)

**Trigger:** any *new work* — kicking off a new app (native or web), adding a feature or page, changing a feature's accessibility, or resolving a bug. In short: anything multi-step or hard to reverse. Skip only for a trivial, single, reversible edit (rename, typo, one-liner) — then go straight to the build.

On a trigger, run these gates **in order, before Step 0**, then flow into the standard Prompting Protocol below.

**Gate 1 — Plan first, and emit a slicing plan.** Before anything else, plan (brainstorm → plan → verify → sign-off before any code). The procedure is [`directives/templates/plan_change_request_template.md`](directives/templates/plan_change_request_template.md); the output format is [`directives/templates/slicing_plan_example.md`](directives/templates/slicing_plan_example.md).

- **Gate 1 is already DONE for the website.** The plan is locked at [`directives/01092026_spandesign_site/slicing_plan.md`](directives/01092026_spandesign_site/slicing_plan.md) (16 locked defaults, slices S-0 → S-6, signed off 01-09-2026 under Q16). Do not re-plan it. Pull the next ⏳ slice and run Step 0 on that. A new Gate 1 is owed only for genuinely new work — the ops track (X-1) is the known example, and it gets its own. **Batch 3 (SEO/AEO proof + home page motion) ran its Gate 1 on 02-09-2026 and is LOCKED**: [`directives/02092026_landing_page/slicing_plan.md`](directives/02092026_landing_page/slicing_plan.md), slices P-0 → P-4, inserted before S-6. **Batch 4 (the SEO proof document for Michael) ran its Gate 1 on 22-09-2026**: [`directives/22092026_2pager/slicing_plan.md`](directives/22092026_2pager/slicing_plan.md), slices B4-0 → B4-6. **Batch 5 (launch on spandesign.pro) ran its Gate 1 on 19-10-2026 and is LOCKED**: [`directives/19102026_launch/slicing_plan.md`](directives/19102026_launch/slicing_plan.md), slices L-0 → L-3; it supersedes S-6.
- **For any multi-slice / multi-session work**, the plan is NOT prose in chat — it is written to `directives/DDMMYYYY_<feature>/slicing_plan.md`. That means: map each ask to real files; open a `decisions_log_<batch>.md` in the feature folder BEFORE the first question; interview one question at a time (Step 0 caps govern); flag conflicts with CLAUDE.md invariants before encoding an answer; **order slices on three axes — user-impact priority · structural-surprise risk · hard dependencies**; lock sign-off; then emit a **Roadmap Tracker** + per-slice ≤80-word details (Goals / Verify / Depends-on) + Locked Defaults + a Decision→Slice coverage table.
- **Roadmap Tracker legend** (pin at the top of every slicing plan): ⏳ PENDING · 🟡 IN PROGRESS · ✅ DONE · ❌ BLOCKED · 🗄️ BACKLOG. Flip to 🟡 before starting a slice; to ✅ only with concrete evidence (commit hash, screenshot, file).
- **One slice per session.** Each session, Step 0 pulls the *next* slice from the active slicing plan and locks it. No approved slicing plan = no build.

**Gate 2 — Install the slice's tools before the slice (locked default L8).** Every authorized skill or tool is installed before the slice that needs it, and the install is verified by running it, not by reading a README. The per-slice list is in the bundle's [`README.md`](directives/01092026_spandesign_site/README.md) under "Tools and skills the new repo must install". Before hand-rolling anything, check `~/.claude/skills/` for an existing skill, and check the other repos under `Local_Stuff/` — S-0 found all 10 emilkowalski skills already on disk. **Resolve every install route from the artifact registry (GitHub releases API, npm registry), never from a README**: the bundle's own install line was wrong in three separate ways. Report what you searched and found; Kaushik confirms any install.

**Gate 3 — UI / front-end work (locked default L7).** Design on this repo goes strictly through **emilkowalski/skills** — `apple-design` as the base, plus `animate`, `emil-design-eng`, `review-animations`, `find-animation-opportunities`, `improve-animations`, `animation-vocabulary`, `prototype`, `pick-ui-library`, `ask-sonner` — copied verbatim into `.claude/skills/`. **nexu-io/open-design is mandatory for design exploration** (3 variants generated, one chosen). Reference: apple.com product pages. Anti-references: today's spandesign.nl and consumer competitors like Plameco. Colour comes from the SPANdesign logo. The bar is a world-class 20,000 euro site.

> **Not installed on this machine yet (checked 01-09-2026):** every emilkowalski skill, open-design, and `flyctl`. `humanizer` IS installed. Beware: `od` on macOS resolves to `/usr/bin/od` (octal dump), not open-design — verify which binary you are calling. Installing these is S-0 work; see [`directives/known_issues.md`](directives/known_issues.md).

## Prompting Protocol (mandatory sequence, lean)

**Kickoff Gates (above) → Smallest Slice + Intent Lock → Design Brief (approval) → Implementation → Intent-vs-Delivered Audit → Verification (approval) → Commit + Push → Pointer/State Sync → Rolling Checkpoint.** Never skip or reorder.

Autonomous-approval mode is **ON** for everything except **Step 0 (Intent Lock)** and **Step 4 (Verification)** — those two are the only user-gated steps. All other steps are self-approved to keep momentum, but every artefact (design brief, audit table) is still produced and posted in chat.

**Word budgets are hard caps. Bullets over paragraphs. No preamble.** Write for a non-technical founder: plain language, no jargon.

**0. Smallest Slice + Intent Lock (first thing every session — pull the next slice from the locked slicing plan).** Propose the smallest valuable slice shippable this session — what gets built, what does NOT, the visible end-state — in one line. Then interview until explicit sign-off ("intent locked"). Each question ≤40 words with a `Default:`. Per-turn cap ≤150 words. **Probe the environment fully BEFORE the first question and ask everything in one round** (Execution Speed rule 3). Log the locked slice to [`directives/decisions_log.md`](directives/decisions_log.md) under a dated heading BEFORE proceeding. No sign-off = no build.

**1. Design Brief (before code, self-approved).** ≤200 words. Cover: **GOAL** (1 sentence + the user job it serves); **SECTIONS/COMPONENTS or MODULES** (what renders or runs, top to bottom); **DATA** (what is stored/derived, and how provenance is kept); **DESIGN** (tokens, type scale, motion — reference the design system below); **RESPONSIVE** (mobile → desktop behavior); **FAILURE** (≤6 conditions that mean "not done", e.g. "shows a wrong value", "breaks below 375px", "contrast < 4.5:1"). Post in chat, then build.

**2. Implementation.** Write typed, componentized code. Core logic lives in typed `lib/` modules with unit tests on real sample data. For any non-trivial UI work, use the Gate 3 skills. Run `pnpm verify` in `app/` (lint + typecheck + build in one command); do not deliver red.

**3. Intent-vs-Delivered Audit (before verify handover).** Read the actual rendered components/DOM and run the core logic on a real sample — not your notes. Table: `# | Locked intent | Delivered | Status (pass / deviation / deferred)`. Split rows into **code-presence** (verifiable by reading the file — self-stamp) and **behavior-dependent** (computed values/layout/contrast/overflow — mark `pending verify`, cannot self-stamp from code alone). Post in chat + append to the rolling checkpoint. Every non-pass row gets a one-line cause + proposed fix.

**4. Verification (user-gated, every user-facing or data change).** Boot the dev server yourself (`pnpm dev` in `app/`, background), smoke-check `http://localhost:3000` returns 200, THEN post a click-only walkthrough: concrete URL + what to look at + expected state, at mobile (375px) AND desktop widths. **Check both languages** — `/` Dutch and `/en` English, on every user-facing slice. For data work, show the input sample and the exact output. Do NOT ask Kaushik to run terminal commands. Screenshot the golden path if you can. No phase is complete until he approves what he'd see.

**5. Commit + Push (after verify approval).** Stage the slice, commit (HEREDOC + `Co-Authored-By` trailer), push `main`. One commit per slice. Never stage real company data or any PII (see `.gitignore`). If the repo has no remote yet, ask before adding one. No push without verify approval.

**6. Pointer/State Sync.** Update [`directives/file_map.md`](directives/file_map.md), [`directives/known_issues.md`](directives/known_issues.md), the "Current" block in [`directives/project_state.md`](directives/project_state.md), and the slice's row in the slicing plan's Roadmap Tracker.

**7. Rolling Checkpoint + Continuation Prompt (end of EVERY session, no exceptions).** Update `directives/checkpoints/<feature>_in_progress.md` (built / green checks / next step). Then output — as the LAST block of the turn — a `### Continuation prompt` fenced block, **≤40 words, plain English**: (1) the feature/slice, (2) the single next action, (3) one pointer file to read first.

**Enforcement self-check before reporting done.** Did I: (0) log intent-lock, (1) post design brief, (2) lint+tsc+build green, (3) post audit table BEFORE the walkthrough, (4) boot the app + verify both languages (or state n/a with reason), (5) commit+push after approval (or explicit defer), (6) sync pointer files + tracker, (7) write checkpoint + continuation prompt? Any unchecked applicable step = not done. **Then the speed check:** did I batch the session-start reads into one call, ask my questions in one round, run `pnpm verify` instead of three calls, and avoid deleting state to debug? Each miss is a line in `engineering_lessons.md`, same as any other repeat-able mistake.

## Execution Speed — hard rules (added 01-09-2026, from the S-0 post-mortem)

S-0 spent roughly 30 of its 55 tool calls on avoidable work. These are the fixes. Treat a violation like a red build, not like style advice. None of them trade correctness for speed: every one removes a call that produced no information.

1. **Batch independent calls.** The five session-start reads are ONE call. Any commands with no dependency between them go in one call, and independent tool uses go in one message.
2. **Absolute paths, always.** The shell's cwd resets between calls. A relative `cd` costs a failed call every time.
3. **One question round per slice.** Finish the entire probe first — what is installed, what the account and org state is, what the real install routes are — then ask every open decision in a single `AskUserQuestion`. A second round means the probe was incomplete. Mid-build questions you could have foreseen are the same bug.
4. **When a tool prints its own fix, run that fix before forming a theory.** pnpm printed `Run "pnpm approve-builds"` and it was ignored for five calls. Read the last line of an error first.
5. **Never delete state to debug.** `rm -rf node_modules`, `rm -rf .next`, dropping a database. These cost minutes and prove nothing. Only after the cheap remediation has actually failed, and say why.
6. **Verify a config change by behaviour, never by reading it back.** A getter that reflects your input proves only that you wrote it. Run the command the setting was meant to fix and check the exit code (L9).
7. **Resolve installs from the registry, not the prose.** Before installing anything, query the GitHub releases API or the npm registry for what artifacts exist for this platform. One API call beats four doc fetches, and READMEs routinely name commands that do not exist (known issue #6, L8).
8. **`pnpm verify` is one command.** `app/package.json` defines `verify` = lint + typecheck + build. Run it, not three calls. Clean-rebuild once at the end, never between edits.
9. **Read the installed framework's own docs before writing routes.** Major versions rename conventions and hide rules that each cost a debug cycle. `node_modules/next/dist/docs/` is the authority for the version actually installed (L10).
10. **Prove the escape hatch before the risky command.** Know how to rotate a credential before running the command that prints one; know the rollback before the deploy.

## Operating Principles

1. **Check for existing code first.** Reuse components in `app/src/components/` and modules in `app/src/lib/` before creating new ones. Extend design tokens and shared taxonomies, don't fork them.
2. **Tokenize everything.** Colors, spacing, radius, type, shadows live in the Tailwind theme / CSS variables. No hardcoded hex or magic px in components.
3. **Responsive, mobile-first.** Build the layout to work from 375px up. Test at 375 / 768 / 1280. Michael approves go-live on his phone, so 375px is not an afterthought.
4. **Performance is a feature.** The hero video is ≤8 MB (webm + mp4), poster first, static under `prefers-reduced-motion`. Lighthouse performance ≥90 *with* the video. Heavy work off the main render path; server components by default; watch bundle size before adding a dep.
5. **Accessibility is not optional.** Semantic landmarks, labeled controls, focus-visible states, ≥4.5:1 text contrast, `alt` on every meaningful image (in the page's language), `prefers-reduced-motion` respected. Status conveyed by more than color alone.
6. **Data integrity and provenance.** Every claim on the site traces to a scraped page url (`site_text/<slug>.md`) or a meeting timestamp (`context/meeting_notes.md`). Ingestion never mutates the source. Processing is idempotent. **Never print a founding year, a price or a project that Michael has not confirmed** — the founding year is disputed across sources (2012, 2013, "20+ years") and the old site carries no price, lead time or process answers at all.
7. **Automated judgment is human-in-the-loop and correctable.** The quiz's hot/warm/cold score shows Michael the reason behind it, he can override it, and overrides are logged as labeled data. Never silently mis-file a lead.
8. **Security and privacy.** EU hosting (Fly `ams`). Consent banner before GA4; GA4 only via Michael's GTM; no other trackers, no chat widgets. Quiz leads are PII: gitignored, never committed, stored minimally, never sent anywhere beyond the services in use. Secrets live in `.env.local` only, never in the repo.
9. **Copy is product, and it is written in SPANdesign's voice, never BuLoop's and never AI's (locked default L3).** Dutch first, English translated from it. Hard rules:
   - **No em dashes, ever.** Use a period, a comma, or "and". Hard ban.
   - **Name the room problem first** (echo, wet, a curved or old ceiling, a look they want), then the fix. Plain, short, concrete. Say "is/are/has", not "serves as/boasts/stands as".
   - **Premium words** (growth plan D5): "investment" not "cost", "customized" not "standard", "upgrade" not "maintenance".
   - **Banned:** "not just X, but Y", and: seamless, robust, elevate, leverage, passionate, compassionate, inspired, vibrant, crucial, pivotal, testament, unlock, delve, underscore, tapestry, empower. No rule-of-three padding, no Title Case headings, no boldface spray, no vague "experts say".
   - **Every page passes the `humanizer` skill before Michael sees it.** Copy goes to him as one doc for sign-off before it ships.
10. **Verification is a protocol step, not a nicety.** See Step 4. Never declare a screen done from a passing typecheck alone — run it on a real sample and check the output, in both languages.
11. **Local app stays running.** At session start (once the app exists), curl `http://localhost:3000`; if down, start `pnpm dev` in `app/` in the background before Step 0. Do NOT ask Kaushik to start it.
12. **Use the strongest model while building.** Cheaper models only for terse, low-risk tasks.
13. **Every `.md` file ≤300 lines AND readable in one Read call (~25k tokens).** Both caps are hard; long lines don't dodge the rule. Split into `<name>_part_N.md` (older tranche, higher N) with cross-pointers the moment either cap breaks. Keep this file ≤300 lines — detail lives in pointer files. The 511-line `context/meeting_notes.md` is the sanctioned exception: it is a raw transcript kept whole as source material, read in slices.
14. **Codify repeatable methodology as house skills.** Any procedure we will repeat across apps gets built ONCE as a skill in `.claude/skills/<name>/SKILL.md` and invoked thereafter, never re-prompted from scratch. Skills are **self-annealing**: when `engineering_lessons.md` logs a mistake in a skill's domain, fold the fix into that skill in the same session. Gate 2 hunts existing skills first. Index house skills in `directives/file_map.md`.
15. **Self-annealing covers the docs too — fix rot autonomously, never wait to be prompted.** (a) `project_state.md` "Current" holds ONLY the latest slice entry + live pointers + one Next action — the superseding session moves the displaced entry to `project_state_part_2.md` and deletes stale next-action blocks, same session, no permission needed; (b) when any session-start file reads partial, contradicts another pointer file, or carries superseded instructions, repairing it IS the current slice's work — do it, log a lesson if a rule would have prevented it, and say what changed; (c) duplicated state is a bug: one fact lives in one file, everything else points. This happens without Kaushik having to ask.

## Core Product Logic

The site does five jobs, in this order (from the brief):

1. Make a serious B2B buyer trust SPANdesign in ten seconds: hero video, proof strip of named buildings, high-end look.
2. Let that buyer find work like theirs in two clicks: a branch × product grid over the 36 reference projects.
3. Sort serious buyers from browsers before Michael drives anywhere: the quiz, with an alert to his phone within a minute.
4. Get found by Google and quoted by AI assistants for "spanplafond zwembad", "akoestisch plafond kantoor" and their English forms.
5. Keep every old URL alive (301) so 25 years of links and Google history are not lost.

**How data moves.** Content is committed data, not a CMS: `site_text/*.md|json` (49 scraped pages) is the copy source, `assets/` (298 files, sha256 + source url in `manifest.json`) is the image source, and `content/projects.json` (36 projects tagged branch × product) drives the grid. Adding a project later is a JSON row, no code. The only runtime write path is the quiz: answers → Postgres `leads` (answers, score, reason, consent, created_at, source page) → email to info@spandesign.nl + one WhatsApp/SMS to Michael, both logged.

## Design System

> **Reference: apple.com product pages. Anti-references: today's spandesign.nl, and consumer competitors like Plameco.** Colour is derived from the SPANdesign logo (`directives/01092026_spandesign_site/assets/2019/10/Span-Design-Logo-RGB-v2.png`). Replicate layout, color and experience — never anyone else's branding, logo, or name.

The visual language is defined and enforced by the **emilkowalski/skills** set per Gate 3, with `apple-design` as the base and open-design for exploration. Where the Buloop house style below conflicts with that reference, **the reference wins** — this is a client site, not a Buloop dashboard, and the bar is a world-class 20,000 euro site.

- **Tone:** high-end, quiet, spacious. Big photography of real rooms. This sells 20k to 250k projects to directors, so it must look expensive before it says anything.
- **Type:** one geometric/grotesk sans for UI + headings (via `next/font`); tabular/lining numerals for any counts.
- **Colour:** from the logo, defined as CSS variables and exposed to the Tailwind theme. Semantic statuses get their own accessible tokens, distinguishable without colour alone.
- **Motion:** per `animate` + `emil-design-eng`, reviewed with `review-animations`. Subtle and purposeful. Always gated behind `prefers-reduced-motion`.
- **Layout:** max-width container, consistent vertical rhythm, generous whitespace, grids and tables that scroll inside their own overflow container.

Promote the tokens into `directives/design_system.md` at S-1 and point to it here.

## Directory Structure

```
01_span_web/
├── CLAUDE.md                   # This file — persistent memory
├── README.md                   # Setup + run instructions
├── .gitignore                  # MUST ignore real company data + PII + secrets
├── directives/                 # Layer 1 — SOPs, specs, state
│   ├── project_state.md        # CURRENT state SSOT (session-start read)
│   ├── decisions_log.md        # Intent-lock + Q&A log
│   ├── known_issues.md         # Open issues
│   ├── file_map.md             # Non-trivial file index
│   ├── engineering_lessons.md  # Self-annealing anti-repeat log
│   ├── design_system.md        # (author at S-1 when tokens stabilize)
│   ├── templates/              # Gate 1 planning procedure + output format
│   ├── checkpoints/            # Rolling + phase checkpoints
│   ├── 01092026_spandesign_site/   # website bundle: plan, brief, assets, scraped text
│   ├── 22092026_2pager/            # batch 4: the SEO proof documents (B4-5/B4-5b at verify)
│   └── 19102026_launch/            # ACTIVE: go live on spandesign.pro (L-0 → L-3)
├── data/                       # GITIGNORED — real company data, quiz exports
└── app/                        # Layer 3 — the app (scaffold at S-0)
    └── src/
        ├── app/                # Routes: NL at /, EN at /en/
        ├── components/         # Reusable, typed UI components
        └── lib/                # Typed core-logic modules (quiz scoring, leads, i18n)
```

## Technology Stack — locked 01-09-2026

| Purpose | Tool | Notes |
|---|---|---|
| Backend | Next.js route handlers + typed `lib/` modules (TypeScript) | Tests on real samples |
| Frontend | Next.js + TypeScript + Tailwind + `next-intl` | NL at `/`, EN at `/en/`, `next/font`, tabular numerals |
| Core intelligence | Claude via one model-gateway module | Prompts versioned as data, not code |
| Data store | Fly Postgres (`ams`) for quiz leads; site content as committed JSON + Markdown | Every row carries provenance |
| Design quality | emilkowalski/skills + open-design | Enforce before shipping UI (L7) |
| Deploy | Fly.io, region `ams`, Aura org | Secrets in env, never in the repo |

> The 16 locked defaults (L1–L16) behind these picks live in the slicing plan.

## Session Protocol

**Session-start:** read [`directives/project_state.md`](directives/project_state.md) → active `checkpoints/<feature>_in_progress.md` → the active slicing plan [`directives/01092026_spandesign_site/slicing_plan.md`](directives/01092026_spandesign_site/slicing_plan.md) → [`directives/engineering_lessons.md`](directives/engineering_lessons.md) → the active directive. Then (once the app exists) curl `http://localhost:3000`; if down, start `pnpm dev` in the background. Gate 1 is already locked for the website: run Step 0 to pull the next ⏳ slice. No code until intent is signed off.

**Session-end:** update any changed pointer file, flip the tracker row, write the rolling checkpoint, output the ≤40-word continuation prompt. Then end the turn.

## Live State Pointers

- **Current phase + backlog** → [`directives/project_state.md`](directives/project_state.md)
- **Active slicing plan (batch 5, launch on spandesign.pro, L-0 → L-3)** → [`directives/19102026_launch/slicing_plan.md`](directives/19102026_launch/slicing_plan.md) · batch 4 (B4-5/B4-5b at verify) → [`directives/22092026_2pager/slicing_plan.md`](directives/22092026_2pager/slicing_plan.md) · batch 3 ✅ → [`directives/02092026_landing_page/slicing_plan.md`](directives/02092026_landing_page/slicing_plan.md) · website plan (S-0 → S-5 ✅, S-6 ⏳) → [`directives/01092026_spandesign_site/slicing_plan.md`](directives/01092026_spandesign_site/slicing_plan.md)
- **Batch 4 decisions (the Michael trust document)** → [`directives/22092026_2pager/decisions_log_b4_2pager.md`](directives/22092026_2pager/decisions_log_b4_2pager.md) + [`part 2`](directives/22092026_2pager/decisions_log_b4_2pager_part_2.md)
- **The client, in one page** → [`directives/01092026_spandesign_site/spandesign_brief.md`](directives/01092026_spandesign_site/spandesign_brief.md)
- **Bundle contents + install list** → [`directives/01092026_spandesign_site/README.md`](directives/01092026_spandesign_site/README.md)
- **The 16 questions behind the defaults** → [`directives/01092026_spandesign_site/decisions_log_b2_website.md`](directives/01092026_spandesign_site/decisions_log_b2_website.md)
- **SEO/AEO techniques with before/after numbers** → [`directives/01092026_spandesign_site/seo_aeo_research.md`](directives/01092026_spandesign_site/seo_aeo_research.md)
- **Hero video walkthrough (photos, prompts, cut, export)** → [`directives/01092026_spandesign_site/hero_video_walkthrough.md`](directives/01092026_spandesign_site/hero_video_walkthrough.md)
- **Planning templates (Gate 1)** → [`directives/templates/plan_change_request_template.md`](directives/templates/plan_change_request_template.md) (procedure) · [`directives/templates/slicing_plan_example.md`](directives/templates/slicing_plan_example.md) (format)
- **Intent-lock + decisions log** → [`directives/decisions_log.md`](directives/decisions_log.md)
- **Known issues** → [`directives/known_issues.md`](directives/known_issues.md)
- **Engineering lessons (self-annealing — READ before Step 2 build + Step 4 verify)** → [`directives/engineering_lessons.md`](directives/engineering_lessons.md)
- **Non-trivial file index** → [`directives/file_map.md`](directives/file_map.md)
- **Active checkpoint** → [`directives/checkpoints/launch_in_progress.md`](directives/checkpoints/launch_in_progress.md) · site history → [`directives/checkpoints/spandesign_site_in_progress.md`](directives/checkpoints/spandesign_site_in_progress.md)

## Project State

**Live state lives ONLY in [`directives/project_state.md`](directives/project_state.md)** — read it at session start. This file NEVER carries a state snapshot; a snapshot here goes stale within days and contradicts the SSOT, which is exactly what an SSOT exists to prevent. Static facts that never rot (stack lock, git remote, app name) live in their own sections above.

> **Never commit `data/`** or secrets. Verify `.gitignore` before the first commit. `directives/01092026_spandesign_site/context/` contains Michael's revenue, margin and transcript — see known issue #1 before the repo gets a remote.

## Summary

You sit between the founder's intent (directives) and spandesign-site. Lock slices one at a time, keep every claim traceable to a page url or a meeting timestamp, guard the data, respect the protocol. Be pragmatic. Be reliable. Use the strongest model while building.
