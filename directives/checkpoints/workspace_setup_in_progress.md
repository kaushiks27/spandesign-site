# Checkpoint — Workspace Setup

## 01-09-2026

**Built:** Workspace scaffolded via the `workspace_bootstrap` skill. `CLAUDE.md` written for spandesign-site — 184 lines, **no `[PENDING BRIEF]` markers**, because the task-bundle-2 brief and the locked slicing plan arrived with the bundle rather than being owed. `directives/` created: project_state, decisions_log, known_issues, file_map, engineering_lessons, templates/ (Gate 1 procedure + format), checkpoints/. `data/` created and gitignored. `.gitignore` + README written.

**Bundle moved, not copied:** `resources/to_other_repo/` (120 MB, 298 assets, 49 scraped pages, plan, brief, SEO research, hero walkthrough) → `directives/01092026_spandesign_site/`. `resources/` removed. One copy on disk.

**Deviations from the stock template**, all logged in `decisions_log.md` with reasons: Gate 1 marked already-done for the website; Gate 3 bound to emilkowalski/skills + open-design instead of the uninstalled `impeccable_fe`; principle 9 rewritten to SPANdesign's voice per L3.

**Green checks:** all 15 internal markdown links in CLAUDE.md resolve to files that exist, and so does the logo path it cites for the colour tokens (`assets/2019/10/Span-Design-Logo-RGB-v2.png`, 73 KB). No unfilled template slot survives in any generated file. CLAUDE.md 184 lines, under the 300 cap. `data/` matched by `.gitignore` line 2 (no git repo yet, so `git check-ignore` is n/a — pattern verified by reading). No code to lint or build yet.

**Found and fixed:** the bundle's asset count contradicted itself (298 in README, 293 in the brief). Counted the manifest and the disk: 298 is true. Corrected `spandesign_brief.md` line 48; left the sign-off-locked slicing plan alone and flagged it for the B-0 verify. Logged as known issue #5 (resolved) and lesson L4.

**Found, still open:** 5 known issues, #1 being the real one — `directives/` is committable and `context/` holds Michael's revenue, margin and raw transcript. Settle before this repo gets a remote.

**Next step:** S-0 (bootstrap) from the locked slicing plan. Step 0 intent-lock first, then install the missing tools (emilkowalski/skills, open-design, `flyctl`), scaffold Next.js + TypeScript + Tailwind + `next-intl` with NL at `/` and EN at `/en/`, and deploy a hello page to Fly `ams` in the Aura org.
