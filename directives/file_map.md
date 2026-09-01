# File Map — spandesign-site

> Index of non-trivial files: what each one is for, so a session can find the right file without re-reading the tree. Updated at Step 6 of every slice. Trivial files (configs, barrels, one-liners) stay out.

## Directives (Layer 1)

| File | Purpose |
|---|---|
| `../CLAUDE.md` | Agent instructions. Protocol, gates, operating principles. |
| `project_state.md` | CURRENT state SSOT. Session-start read. |
| `decisions_log.md` | Intent-locks + cross-cutting decisions, newest first. |
| `known_issues.md` | Open product bugs. |
| `engineering_lessons.md` | Self-annealing anti-repeat log (how we build). |
| `templates/plan_change_request_template.md` | Gate 1 planning procedure. |
| `templates/slicing_plan_example.md` | Gate 1 output format. |
| `project_state_part_2.md` | Superseded "Current" blocks, newest first. |
| `checkpoints/spandesign_site_in_progress.md` | Rolling checkpoint. Current: S-0 done. |
| `checkpoints/workspace_setup_in_progress.md` | Bootstrap checkpoint (B-0). Superseded by the above. |

## Active feature bundle — `01092026_spandesign_site/` (120 MB)

Read in this order: `README.md` → `slicing_plan.md` → `spandesign_brief.md`.

| Path | Purpose | Used by |
|---|---|---|
| `README.md` | What is in the bundle, the read order, the per-slice install list, and the "things nobody should have to rediscover" list | every slice |
| `slicing_plan.md` | **The locked plan.** Roadmap tracker B-0 → S-6 + X-1..X-4, the 16 locked defaults L1–L16, decision→slice coverage | session start |
| `spandesign_brief.md` | One page on the company, Michael's words about the site, the 36 references, the copy rules. Every fact carries its source | S-1, S-2, S-3 |
| `decisions_log_b2_website.md` | The 16 interview questions and answers behind L1–L16 | when a default is questioned |
| `seo_aeo_research.md` | The 3–5 techniques, each with a before/after number and a `[read]` source | S-5 |
| `hero_video_walkthrough.md` | The 8 photos, the upscale prompt, the video prompt per shot, the cut, the export spec | S-1, Kaushik's Higgsfield run |
| `assets/` + `assets/manifest.json` | All 298 files spandesign.nl serves today (281 jpg, 15 pdf, 2 png), 120 MB, each with source url, sha256, and referencing pages | S-1, S-2, S-3, S-6 |
| `site_text/<slug>.md` + `.json` | The 49 scraped pages: raw text (url, fetched_at, sha256 in the header) and structured extraction | S-2 copy, S-3 tags, S-5 redirect map |
| `context/meeting_notes.md` | The 72-minute raw transcript, 511 lines, kept whole. **Read in slices; the ≤300-line rule's sanctioned exception** | provenance for every claim |
| `context/spandesign_research.md` · `persona_top100.md` · `avatar.md` · `growth_plan_michael_31082026.md` · `grading_factors.md` · `task_bundle_2.md` | Company research, segment titles, the approved avatar, the growth plan (premium-word rules D5), grading factors, the original ask | S-2, S-4 |
| `ai_img_vid_lessons/` | Kaushik's prompt-writing course + API docs; its own `README.md` says which 20 files matter | hero walkthrough |
| `research_raw/` | `serp.json` (77 urls from 10 queries), `summary.json`, `pages/*.json` (62 per-page extractions with cost) | provenance for the SEO research |
| `tools/download_assets.py` | Re-downloads the assets from the site text. Idempotent, no LLM | S-0 if assets need refreshing |
| `tools/seo_research.py` | The Apify + Scrapegraph-ai run that produced the research. Needs `APIFY_KEY`, `ANTHROPIC_KEY` | reference only |

## House skills

| Skill | Purpose |
|---|---|
| _none yet_ | Per CLAUDE.md principle 14, repeatable procedures get built once as `.claude/skills/<name>/SKILL.md` and indexed here. The design skills for this repo are third-party (emilkowalski/skills), installed at S-0 under L8. |

## App (Layer 3)

Not scaffolded yet. Populate at S-0.

## App (Layer 3) — `app/`, scaffolded at S-0

Next.js 16 App Router, TypeScript, Tailwind 4, `next-intl` 4. Dutch at `/`, English at `/en/`.

| File | Purpose |
|---|---|
| `src/i18n/routing.ts` | The locale contract. `localePrefix: "as-needed"` keeps Dutch on `/`; `localeDetection: false` is what forbids a browser-language redirect (L15). Also holds `LOCALE_LABELS`, the language endonyms — config, not translatable copy. |
| `src/i18n/navigation.ts` | Locale-aware `Link`, `usePathname`, `getPathname`. Components import navigation from here, never from `next/link` or `next/navigation`, or a language switch loses the current page. |
| `src/i18n/request.ts` | Loads `messages/<locale>.json` per request. |
| `src/proxy.ts` | Locale routing at the edge. Next 16's rename of `middleware.ts` (L10). |
| `src/app/[locale]/layout.tsx` | Root shell. Derives `<html lang>` from the route, which is the permanent fix for known issue #3. Emits hreflang; the absolute URLs land at S-5. |
| `src/app/[locale]/page.tsx` | S-0 hello page. **S-1 replaces this** with the real home page. |
| `src/components/LanguageToggle.tsx` | Header language switch. Uses plain `<a>` with `getPathname` on purpose — `next-intl`'s `<Link locale=...>` forces a locale prefix and renders Dutch as `/nl` (L11). |
| `messages/nl.json`, `messages/en.json` | All user-facing copy. Key parity between the two is a release gate. |
| `.env.example` | The keys, by slice. `.env.local` is gitignored; prod values are Fly secrets. |
| `Dockerfile`, `fly.toml` | Fly deploy. `output: "standalone"`, region `ams`, org `aura-442`. |
| `pnpm-workspace.yaml` | `allowBuilds` for Next's native deps. The pnpm 10 key name is silently ignored by pnpm 11 (L9). |
| `../.mcp.json` | open-design MCP server, pointed at the `opendesign` shim's absolute path (never `od`, which is `/usr/bin/od`). |

## House skills

`.claude/skills/` holds the 10 emilkowalski skills that Gate 3 binds this repo's design to: `apple-design` (base), `animate`, `emil-design-eng`, `review-animations`, `find-animation-opportunities`, `improve-animations`, `animation-vocabulary`, `prototype`, `pick-ui-library`, `ask-sonner`.
