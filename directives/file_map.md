# File Map — spandesign-site

> Index of non-trivial files: what each one is for, so a session can find the right file without re-reading the tree. Updated at Step 6 of every slice. Trivial files (configs, barrels, one-liners) stay out.

## Directives (Layer 1)

| File | Purpose |
|---|---|
| `../CLAUDE.md` | Agent instructions. Protocol, gates, operating principles. |
| `project_state.md` | CURRENT state SSOT. Session-start read. |
| `decisions_log.md` | Intent-locks + cross-cutting decisions, launch batch onward. Older: `_part_2` batch 4, `_part_3` batch 3, `_part_4` website build (split 19-10-2026). |
| `known_issues.md` | Open product bugs. |
| `engineering_lessons.md` | Self-annealing anti-repeat log (how we build). |
| `templates/plan_change_request_template.md` | Gate 1 planning procedure. |
| `templates/slicing_plan_example.md` | Gate 1 output format. |
| `project_state_part_2.md` | Superseded "Current" blocks, newest first. |
| `design_system.md` | **Read before any UI work.** Where every token came from: the logo pixel counts, the two-blue rule and why, the scrim arithmetic, type and motion. |
| `checkpoints/spandesign_site_in_progress.md` | Rolling checkpoint. Current: S-3 done. |
| `checkpoints/s1_tools/` | The CDP drivers (`cdp2.py`, `cdp3.py`), the contrast sweep and photo-contrast sampler, and the `.venv` all of it needs. `README.md` has the setup. |
| `checkpoints/s2_tools/` | **Run these on every user-facing slice.** `sweep_all.py` drives one headless Chrome over every url at 375 and 1280 and asserts contrast, overflow and image decode in one pass; `copy_lint.py` fails the slice on an em dash or a banned word; `build_projects.py`, `build_downloads.py`, `build_page_images.py` and `build_signoff_docs.py` generate every content file and both of Michael's documents from the scraped sources. |
| `checkpoints/s3_tools/` | `build_project_images.py` (241 photos from the old pages' own order, capped 1400px, each with source url + sha256), `filter_probe.py` (clicks the chips in headless Chrome and asserts URL, count and deep link, both languages, 375 and 1280), `card_contrast.py` (samples the real pixels behind the white text on every photo card; the CSS sweep cannot see a photograph). |
| `checkpoints/workspace_setup_in_progress.md` | Bootstrap checkpoint (B-0). Superseded by the above. |

## Active feature bundle — `01092026_spandesign_site/` (120 MB)

Read in this order: `README.md` → `slicing_plan.md` → `spandesign_brief.md`.

| Path | Purpose | Used by |
|---|---|---|
| `README.md` | What is in the bundle, the read order, the per-slice install list, and the "things nobody should have to rediscover" list | every slice |
| `slicing_plan.md` | **The locked plan.** Roadmap tracker B-0 → S-6 + X-1..X-4, the 16 locked defaults L1–L16, decision→slice coverage | session start |
| `spandesign_brief.md` | One page on the company, Michael's words about the site, the 36 references, the copy rules. Every fact carries its source | S-1, S-2, S-3 |
| `decisions_log_b2_website.md` | The 16 interview questions and answers behind L1–L16 | when a default is questioned |
| `copy_signoff_s2.md` + `copy_signoff_s2_part_2.md` | **Every Dutch line on the 13 S-2 pages**, generated from `messages/nl.json` so it cannot drift from the site. Ends with 5 open questions for Michael. Do not hand-edit: re-run `s2_tools/build_signoff_docs.py` | Michael's copy sign-off |
| `project_tags_for_michael.csv` | All 36 projects with the branch and product tags we set, the evidence for each, and a column for his answer. 20 high confidence, 16 need him. Exempted by name in `.gitignore` from the blanket `*.csv` ban | Michael's tag confirmation, then S-3 |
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

## App (Layer 3) — `app/`

Next.js 16 App Router, TypeScript, Tailwind 4, `next-intl` 4. Dutch at `/`, English at `/en/`.

| File | Purpose |
|---|---|
| `src/i18n/routing.ts` | The locale contract **and the published URL map**. `localePrefix: "as-needed"` keeps Dutch on `/`; `localeDetection: false` forbids a browser-language redirect (L15). `pathnames` maps each internal route to its Dutch and English URL: **every Dutch slug is byte-identical to the WordPress one it replaces**, which is why those pages need no 301 at S-5. Do not tidy a slug here. Also holds `LOCALE_LABELS` and `LOCALE_LABELS_SHORT` (endonyms — config, not translatable copy). |
| `src/i18n/navigation.ts` | Locale-aware `Link`, `usePathname`, `getPathname`. Components import navigation from here, never from `next/link` or `next/navigation`, or a language switch loses the current page. |
| `src/i18n/request.ts` | Loads `messages/<locale>.json` per request. |
| `src/proxy.ts` | Locale routing at the edge. Next 16's rename of `middleware.ts` (L10). |
| `src/app/[locale]/layout.tsx` | Root shell. Derives `<html lang>` from the route, which is the permanent fix for known issue #3. Emits hreflang; the absolute URLs land at S-5. |
| `src/app/[locale]/page.tsx` | The home page. Composes the seven S-1 sections in the slicing plan's order; every one is a server component. |
| `src/app/[locale]/product/[product]/page.tsx` | All four product pages from one route, keyed by `PRODUCTS`. Copy comes from `messages.productPages.<key>`. |
| `src/app/[locale]/branch/[branch]/page.tsx` | All six branch pages from one route, keyed by `BRANCHES`. Lists the real projects `projects.json` supports for that branch and nothing more: `zorg` shows one, and that is the data telling the truth. |
| `src/app/[locale]/references/page.tsx` | `/referenties` (WordPress URL, byte for byte) and `/en/references`. Static: all 36 cards are in the HTML; `ReferencesGrid` filters in the browser. |
| `src/app/[locale]/project/[slug]/page.tsx` | The 36 project pages. **Dutch URL is the WordPress root slug** (`/zwembad-aquamar-katwijk`), English is `/en/references/<slug>`. Name, city and tags from `projects.json`, photos from `project-images.json`, text from `project-text.json`; a photo-only page shows photos only. |
| `src/app/[locale]/about|faq|downloads|contact/page.tsx` | The four single pages. `/contact` carries no form on purpose; S-4 replaces it with the quiz. |
| `src/lib/taxonomy.ts` | `BRANCHES`, `PRODUCTS` and their guards, split from `content.ts` at S-3 so pure logic can be tested under plain Node (L21). `content.ts` re-exports them. |
| `src/lib/projects.ts` + `projects.test.ts` | **The grid's logic, pure and tested on the real JSON** (`pnpm test`, part of `verify`): `filterProjects` (AND), `relatedProjects` (same branch 2, shared product 1, filler from branch-tagged), `parseFilters`/`filtersToSearch` (NL `?branche=&product=`, EN `?sector=&product=` with values from `routing.ts`, lenient both ways). |
| `src/lib/project-cards.ts` | Turns a project row into card data in the page's language (tagline, cover, alt). |
| `src/lib/metadata.ts` | Per-page hreflang built from `getPathname`; accepts `{pathname, params}` for project pages. The layout used to hardcode `{nl:"/", en:"/en"}`, which was right only for the home page. |
| `src/app/globals.css` | **The token layer.** Measured colour, the two-blue rule, the 0.65 scrim, type tracking/leading, spacing, motion curves (`--dur-press/fast/menu/base/slow`), and the three accessibility preference blocks. No component may hardcode a hex. Explained in `directives/design_system.md`. |
| `src/lib/content.ts` | Typed access to `content/*.json`. Holds `BRANCHES` and `PRODUCTS` (locked default L5), the project/download/image lookups, and returns `null` rather than a placeholder for a missing photo, so a gap is visible instead of silently shipping. |
| `src/lib/hero.ts` | Checks on disk at build time whether `hero.webm`/`hero.mp4` exist. Dropping the Higgsfield export into `public/hero/` ships the video with no code change. Server-only. |
| `src/components/Hero.tsx` | Poster-first hero with the conditional video and the measured scrim gradient. |
| `src/components/SiteHeader.tsx` | Sticky translucent header and **the whole site navigation**. `data-translucent` makes it solid under reduced-transparency and high contrast. Both menus are native `<details>`, so navigation ships no JavaScript. Before S-2 there was no mobile nav at all: below `md` the site could reach only the home page. |
| `src/components/BranchTiles.tsx` | The six branch tiles on real project photography. Deliberately all normal flow with `mt-auto`: the explored variant absolutely-positioned a label that landed on the CTA, and this structure makes that impossible. |
| `src/components/ProductTiles.tsx` · `PromiseLine.tsx` · `QuizEntry.tsx` · `ProofStrip.tsx` · `ContactBlock.tsx` | The remaining home sections. `QuizEntry` is the front door for S-4; `ProofStrip` renders only rows that exist in the data. |
| `src/components/PageHero.tsx` · `Breadcrumbs.tsx` · `ProseSection.tsx` · `SpecList.tsx` · `ProjectList.tsx` · `FaqList.tsx` · `DownloadList.tsx` · `RelatedLinks.tsx` | The S-2 content-page kit, shared by all 13 pages. `FaqList` is native `<details>`, so no JavaScript ships for it. `ProjectList` scrolls its table inside its own container. **`SpecList`, `DownloadList` and `RelatedLinks` use separated bordered cards, never a `gap-px` grid over a tinted ground** — that construction paints unfilled last-row cells as grey blocks (L18, design_system.md §5). |
| `src/components/ReferencesGrid.tsx` | **The one client component S-3 adds.** Filter chips with live counts, `aria-pressed`, `.press` feedback; state is read from `location.search` (`useSyncExternalStore`) and written with `history.replaceState`, so a deep link, the back button and a click share one path. Sticky translucent bar from `md`. |
| `src/components/ProjectCard.tsx` · `RelatedProjects.tsx` · `ProjectGallery.tsx` | Variant B card (text on the photo over `.photo-scrim`, whose gradient uses lengths so the text always sits on ≥0.65 scrim, measured 5.26:1 worst case); three "other projects" with a link to the grid; the gallery in page order with `items-start` so mixed ratios never paint a grey block (L18). |
| `src/components/SiteFooter.tsx` | Sitemap, address, and the single consumer line pointing at the Wuijts showroom (L9, the dropped `particulieren` page). |
| `content/projects.json` | **All 36 reference projects, tagged branch × product.** Generated by `s2_tools/build_projects.py`; every tag names the source field it was read from and the build fails if that field no longer contains the quoted fragment. `branch: null` on 10 of them is an ANSWER (a house, a shop, a showroom, or a page with no text), not a gap to fill. Superseded `content/proof.json`, which is deleted rather than kept as a second copy. S-3 builds the grid on this. |
| `content/project-images.json` + `public/projects/<slug>/NN.jpg` | 241 photographs, 51.9 MB, generated by `s3_tools/build_project_images.py` from the image order of `site_text/<slug>.md` ∩ `assets/manifest.json`; `01.jpg` is the old page's first photo and the card cover. Each entry carries source url, source sha256 and the page it was published on. Only the two theme logo files are excluded, by exact path (L20). |
| `content/project-text.json` | **Authored, not generated.** Per project: NL body written from the old page, EN translated, the "Folie:" lines as `materials`, `source_url`, and a `note` where something was deliberately left out. Eight projects have an empty body because their page had only a title and photographs. Linted by `copy_lint.py`. |
| `content/downloads.json` | The 17 downloads with group, format, KB and sha256. The YouTube film is a link, never an embed: an embed sets cookies before consent (L13). |
| `content/page-images.json` | The seven product and about photographs, each recording the old page that used it for that subject. |
| `content/branch-images.json` | One photograph per branch, each recording the `assets/` file and project slug it came from. |
| `public/hero/hero-poster.jpg` | Zwembad Ooghduyne, cut from `assets/2019/07/BDF2110.jpg`. Full 3:2 frame at 206 KB; the hero crops responsively in CSS rather than the crop being baked in. |
| `public/branches/*.jpg` · `public/brand/spandesign-logo.png` · `public/pages/*.jpg` | Six branch photos (540 KB), the header logo, and the seven S-2 page photographs (1.8 MB). |
| `public/downloads/` | The 16 documents the old site serves, 22 MB. See known issue #10 before S-6: this is now the bulk of the deploy image. |
| `src/components/LanguageToggle.tsx` | Header language switch. Uses plain `<a>` with `getPathname` on purpose — `next-intl`'s `<Link locale=...>` forces a locale prefix and renders Dutch as `/nl` (L11). |
| `messages/nl.json`, `messages/en.json` | All user-facing copy (S-3 added `referencesPage` and `projectPage`). Key parity is a release gate, and `s2_tools/copy_lint.py` is the mechanical half of principle 9 (em dashes, banned words, banned constructions). The judgement half is the `humanizer` skill, run before Step 4. |
| `.env.example` | The keys, by slice. `.env.local` is gitignored; prod values are Fly secrets. |
| `Dockerfile`, `fly.toml` | Fly deploy. `output: "standalone"`, region `ams`, org `aura-442`. |
| `pnpm-workspace.yaml` | `allowBuilds` for Next's native deps. The pnpm 10 key name is silently ignored by pnpm 11 (L9). |
| `../.mcp.json` | open-design MCP server, pointed at the `opendesign` shim's absolute path (never `od`, which is `/usr/bin/od`). |

## House skills

`.claude/skills/` holds the 10 emilkowalski skills that Gate 3 binds this repo's design to: `apple-design` (base), `animate`, `emil-design-eng`, `review-animations`, `find-animation-opportunities`, `improve-animations`, `animation-vocabulary`, `prototype`, `pick-ui-library`, `ask-sonner`.

Plus 13 **taste-skill** skills installed at S-1 at Kaushik's request (`taste-skill`, `taste-skill-v1`, `brandkit`, `redesign-skill`, `soft-skill`, `minimalist-skill`, `brutalist-skill`, `stitch-skill`, `image-to-code-skill`, `imagegen-frontend-web`, `imagegen-frontend-mobile`, `gpt-tasteskill`, `output-skill`). These are **additive**: L7 still names emilkowalski/skills as this repo's base and `apple-design` as the reference. Provenance in `.claude/skills/TASTE-SKILL-PROVENANCE.md`.

**`dataforseo-seo`** (built B4-0, 22-09-2026) - real SEO and competitor research through the DataForSEO API under a spend ledger that refuses a call before it crosses a cap. Lives at `~/.claude/skills/dataforseo-seo/` and is **symlinked** to `.claude/skills/dataforseo-seo` so every future client repo gets it (B4-A36); a fresh clone will not resolve the symlink, which is the accepted cost. Carries the 40104 unverified-account trap, the three-level 200-is-not-an-answer rule, the async crawl pattern, and `ledger.py` / `dfs_client.py` / `model_rates.py` copied verbatim as a reference implementation.

**`seo-aeo-website`** (built 12-10-2026 from batches 3 and 4) - the whole SEO + AEO method for a new website, end to end: research first with the SERP picking targets and competitors, the technical layer from one origin constant (hreflang, sitemap, robots, llms.txt, redirects, JSON-LD builders), answer-first content with the five facts, the one-instrument before/after audit, the confession-first client document, and every measurement trap hit on this client. Lives at `~/.claude/skills/seo-aeo-website/` (SKILL.md + `reference/01..06` + `tools/` with `targets.py`, `measure.py`, `page_text.py`, `aeo_probe.py`, `assistants.py`, `seo_sweep.py`, `legacy_urls.py`, `lighthouse_run.py`, `copy_lint.py`, `doc_lint.py`, `psi_shot.py` generalised from `checkpoints/*_tools/`), **symlinked** to `.claude/skills/seo-aeo-website`. Pairs with `dataforseo-seo` for volumes, competitors and backlinks.

Per CLAUDE.md principle 14, any further repeatable procedure gets built once as `.claude/skills/<name>/SKILL.md` and indexed here.

## S-4 (quiz, leads, alerts) — added 01-09-2026

| File | What it is |
|---|---|
| `app/src/lib/quiz.ts` | The questions and the scoring. Pure, imports nothing, so `node --test` can run it (L21). Weights argued from the meeting, not chosen. |
| `app/src/lib/quiz.test.ts` | 34 cases. Signals varied one at a time, thresholds landed on exactly, so a constant-returning bug cannot pass (L1). |
| `app/src/lib/leads.ts` | The `leads` table, its schema, insert/list/override, and the salted IP hash. Normalises `bigserial` to a real number. |
| `app/src/lib/db.ts` | The Postgres pool, cached on `globalThis` so dev reloads do not leak connections. No in-memory fallback, on purpose. |
| `app/src/lib/alerts.ts` | One adapter for both alerts, built on `fetch` with no vendor SDKs. `ALERT_CHANNEL` picks sms / whatsapp / off. |
| `app/src/lib/rate-limit.ts` | In-memory sliding window, 5 per hour. Stores no personal data, which is why it is not a table. |
| `app/src/lib/admin-auth.ts` | The shared-password gate. HMAC in the cookie, constant-time compare, fails shut when unset. |
| `app/src/app/api/leads/route.ts` | The only runtime write path on the site. Cheap rejections, then store, then alert, then record what each alert did. |
| `app/src/components/Quiz.tsx` | The 7-step quiz. Real radios and checkboxes inside labels, so keyboard and screen-reader behaviour come from the platform. |
| `app/src/app/(admin)/admin/leads/` | Michael's lead list, his score override, and the login form. Dutch only, noindex, outside the locale tree. |
| `app/src/app/(site)/` and `app/src/app/(admin)/` | Route groups. Two root layouts need two groups; the documented Next 16 shape, and it changes no URL. |
| `directives/checkpoints/s4_tools/quiz_probe.py` | Walks all 7 steps in both languages at 375 and 1280, measures contrast and overflow per step, submits, drives the admin override. 88 assertions. |
| `directives/checkpoints/s4_tools/build_4k_images.py` | Builds the web-sized hero poster and branch photographs from the 4K masters and records the upscale provenance. |

## S-5 (SEO/AEO layer, redirects, deploy) — added 02-09-2026

| File | What it is |
|---|---|
| `app/src/lib/seo.ts` | `SITE_URL` from `NEXT_PUBLIC_SITE_URL`; `IS_INDEXABLE` derived from it, so a `.fly.dev` host is always a noindex preview. `SITE_INDEXABLE=true` forces it on for Lighthouse SEO runs. |
| `app/src/lib/jsonld.ts` + `jsonld.test.ts` | The eight JSON-LD builders. A field with no confirmed source is omitted, never guessed (L5). **B4-4 added `webPageLd` and `itemListLd`, and typed the org node `["Organization","LocalBusiness"]`** - one entity carrying both names, never a second node for the same company. An `ItemList` is only emitted by a page that really renders the list, and is built from that page's own array. |
| `app/src/components/PageLd.tsx` | The `WebPage` node, one per page, wired from the same `{href, title, description}` the page hands `pageSeo`, so the `<title>`, the canonical and the node cannot disagree. **It is a component and not a line in the layout because a layout cannot know its own pathname without a `headers()` read, which would make all 104 static pages dynamic.** `attribution.test.ts` is what stops a new page shipping without it. |
| `app/src/lib/attribution.test.ts` | **The guard behind known issue #21.** Every product and branch page must name SPANdesign in its OWN prose, with email addresses stripped first, in both languages; `contact.company` must carry the name; every page route must render `<PageLd>`. Written before the four known pages were fixed, which is how it found six more that had been passing by luck (L46). |
| `app/src/lib/site-urls.ts` | Every published url in both languages from one routing table; feeds sitemap, hreflang and the audits. |
| `app/src/lib/locale-switch.ts` + test | The toggle's target url for dynamic pages, so `/en/references/<slug>` maps back to the Dutch root url. |
| `app/src/lib/metadata.ts` | `pageSeo()`: title, description, canonical, hreflang, OG, and the robots meta that follows `IS_INDEXABLE`. |
| `app/src/app/robots.ts`, `sitemap.ts`, `llms.txt/route.ts` | The crawler surfaces. Robots names GPTBot, ClaudeBot, PerplexityBot, Google-Extended. |
| `app/src/components/JsonLd.tsx`, `NavMenus.tsx` | Script tag for the schema; header menus with one open at a time. |
| `app/src/app/(site)/[locale]/privacy/` | Privacy statement, `/privacyverklaring/` and `/en/privacy/`. |
| `app/next.config.ts` | `trailingSlash: true` (matches WordPress) and the three 308s. The comments explain the two-hop trap that was measured. |
| `directives/checkpoints/s5_tools/legacy_urls.py`, `seo_sweep.py`, `nav_probe.py` | Redirect chain per old url; per-page SEO sweep; header menu probe. |

## Batch 3 — `02092026_landing_page/` (added 02-09-2026)

| File | What it is |
|---|---|
| `02092026_landing_page.md` | Kaushik's directive: SEO/AEO proof + fixes + deploy; home page motion with GetLayers. |
| `image.png` | The GetLayers install page (plugin marketplace commands, needs a Full Stack Lifetime account). |
| `decisions_log_landing_page.md` | Probe findings, the one-round interview verbatim, locked defaults B3-L1 to B3-L8. |
| `slicing_plan.md` | P-0 → P-4, inserted before S-6. |

## P-1 (the measured audit) — added 02-09-2026

| File | What it is |
|---|---|
| `directives/checkpoints/p1_tools/targets.py` | The one target set: 7 page types, the 6 locked queries with the page each should win, the 3 AI crawler tokens, and the required schema fields per page type. Before and after read the same file so they cannot drift (B3-L8). |
| `p1_tools/page_text.py` | A page as a crawler sees it: `<main>` only, headings preserved, script/style/nav/footer dropped. |
| `p1_tools/measure.py` | Access (robots + a real fetch under each crawler's own token), structure (required fields, not just blocks), shape (8 extractability checks). |
| `p1_tools/lighthouse_run.py` | Lighthouse, and the comment explaining which host each category is honest on. |
| `p1_tools/aeo_probe.py` | Claude given one page and told it knows nothing else. Scores 5 facts an answer needs. Key read from the gitignored root `.env.local`, never printed. |
| `directives/checkpoints/b4_tools/ledger.py` | **The batch 4 spend ledger, and every paid call goes through it.** `reserve()` raises and makes no call if it would cross a cap; `record()` writes the row afterwards from the cost the API reported. Measured (DataForSEO, which returns its own cost) is never summed with estimated (model APIs, derived from token counts) into one unqualified figure. Caps: USD 50 batch, USD 2.00 for B4-0, USD 6.00 for B4-1, USD 8.00 for B4-2, USD 6.00 for B4-3, USD 3.00 for B4-4. **L42: reconcile it against `appendix/user_data` at the end of every slice** - `on_page/task_post` bills its full page reservation and refunds what it never crawls, so envelope costs alone over-report. |
| `directives/checkpoints/b4_3_tools/queries_b4.py` | **B4-3's query set, and the only place it is defined.** B4-1's 30 derived terms plus the 6 locked at P-1 as a separate continuity block. Volumes are READ from `keyword_research.json` at import, never retyped, and the build raises if B4-1 derived a term this file has no page mapping for. Every row carries the page we claim should win it plus a sentence saying why, because which page should win a query is our judgement and is labelled as one. No network. |
| `directives/checkpoints/b4_3_tools/pages_b4.py` | Fetches the 13 distinct pages off the live Fly host and spandesign.nl, plus crawler access under each bot's own token and the sitemap count. **Reads JSON-LD with `html.parser`, never a regex (L43)** - P-1's `measure.py` still uses the regex and is only right by luck. Labels the preview's `noindex`, `Disallow: /` and empty sitemap as `by_design` so no table can print a deliberate setting as a defect. |
| `directives/checkpoints/b4_3_tools/assistants.py` | Claude, ChatGPT and Gemini behind one `ask()`. **The system prompt, the question template and the five-fact score are IMPORTED from `p1_tools/aeo_probe.py`, not copied**, so the continuity block is a real comparison and any drift shows in one diff. Gemini alone gets `responseMimeType: application/json`, disclosed in the docstring. Unreached is a third state with its reason, never a zero (B4-L16). Model money is derived from token counts and written to the ledger as `estimated`. |
| `directives/checkpoints/b4_3_tools/probe_b4.py` | The 150-cell matrix: 36 queries x 3 assistants x our page and the old one, where one exists. Caches every response before scoring it, so a rerun is free and a scoring bug cannot destroy an answer we paid for (L40). |
| `directives/checkpoints/b4_3_tools/rank_shape.py` | One cheap call whose only job is to PRINT the keys of a `ranked_keywords` response before any code is written against it. L37 and L41 each cost a slice a debug cycle for a guessed field path; this is the twenty-second version of not doing that. |
| `directives/checkpoints/b4_3_tools/rank_b4.py` | Where both domains actually rank. **One `ranked_keywords` call returns every keyword a domain holds in the top 100, so 36 queries are checked against a complete list instead of bought as 36 SERP samples** (L1, and it costs one call instead of thirty). Handles the `total_count: null` beside `items_count: 0` decoy, which is L37 recurring on a new endpoint. |
| `directives/checkpoints/b4_3_tools/report_b4.py` | Writes `seo_audit_b4.md`. Free and byte-deterministic. **Contains no mean, no average and no division by a count**, because B4-L16 forbids flattening three assistants into one figure and an average always moves in the flattering direction. Buckets the assistants' free-text gaps against a phrase table and prints the unmatched remainder as its own number (L44). Assembles the losses section before any positive number (B4-L20). |
| `directives/checkpoints/b4_3_tools/dryrun_render.py` | Scaffolding, kept because it earned it. Renders the report off whatever cells are already cached and makes no calls, so a reporting bug is found during a 50-minute paid run rather than after it (L45). Never the source of a delivered number. |
| `directives/checkpoints/b4_3_tools/raw_b4_3/` | 156 files, 1.1 MB. One per model cell, plus the rank envelopes, the page cache and the probe's run log. The evidence, kept. |
| `directives/checkpoints/b4_4_tools/measure_b4_4.py` | B4-4's after numbers. **Imports B4-3's extractor and B4-2's JSON-LD parser rather than reimplementing either**, and prints BOTH schema counts side by side because the two parsers genuinely differ: only `bench_probe` descends into `itemListElement`, and it is the one issue #20's before number came from (L45). Host is an argument and is printed with every result; localhost is for seeing a change, Fly is for a number. |
| `directives/checkpoints/b4_4_tools/rerun_b4_4.py` | Re-buys the 108 new-site cells so before and after are like for like, and exits non-zero if any page scored lower than it did in B4-3. **Moves B4-3's answers into `raw_b4_3/before_b4_4/` rather than deleting them** (L5), labels the spend `B4-4` by overriding `assistants.SLICE` so B4-3's reconciliation is not broken, and refuses to run until the site is deployed, because the probe reads the live host (L28). |
| `directives/checkpoints/b4_4_tools/recheck_flip.py` + `flipcheck.json` | **The six calls that stopped a false negative reaching a client.** Two cells flipped would-cite after the fix, on a page B4-4 barely touched and with the models' stated reasons unchanged. This asks the identical question three more times per model: cite=true 1 of 3 on Claude, 1 of 3 on ChatGPT, score 5 of 5 on all six. **Score is a count, would-cite is a judgement that moves on its own** (known issue #22, lesson L48). Run it before calling any would-cite change a result. |
| `directives/22092026_2pager/seo_audit_b4.md` | **B4-3's read, 224 lines.** Three assistant columns, never averaged. Opens on four findings against us. The headline: spandesign.nl ranks for 72 keywords in Google's top 100 and none of the 36 that matter, and its best positions are other people's building names. |
| `directives/checkpoints/b4_tools/model_rates.py` | Per-token rates with a source url, an `as_of` date and a `confirmed` flag. `confirmed: False` means the money is provisional even though the token counts are exact. |
| `directives/checkpoints/b4_tools/dfs_client.py` | Auth from the gitignored `.env.local`, the lazy API-class loader, and `unwrap()` - the one definition of "this actually answered". Checks envelope status, task status and a non-empty result carrying the required field, so no caller can treat a 200 as a pass. **B4-1 added:** `unwrap_dict()` and `paid_raw()` for the plain-JSON path (L36: the generated client mistypes numeric fields), and `paid_call(slice_id=...)` so a caller bills its own cap instead of B4-0's. **B4-2 added:** `EmptyResult` and `ShapeRejected` split out of `NotProven` so a wrong `require` field can never be cached as a fact about a domain (L41); cost recorded on the failure path, because a rejected call was still billed (L40); and an `on_envelope` hook that caches the raw response before the shape check, so re-deriving is free. |
| `directives/checkpoints/b4_tools/check_account.py` | The free `appendix/user_data` call. **Run it first, always**: it separates a credentials or funding problem from a code problem before anything bills. |
| `directives/checkpoints/b4_tools/prove_dataforseo.py` | Gate 2 for the four families. Keywords Data and Labs on the real Dutch terms; On-Page both instant and as a posted-and-polled crawl; Backlinks. Targets `spandesign.nl`, not our Fly preview, because the preview serves `Disallow: /` and a robots-respecting crawler would refuse it. Exits 1 with the stop-rule message if any family fails. |
| `directives/checkpoints/b4_tools/prove_models.py` | A real completion from OpenAI `gpt-5.5` and Gemini `gemini-3.1-pro-preview`, not a `/models` listing. Records exact token counts and an estimated cost. |
| `directives/checkpoints/b4_tools/seeds.py` | **B4-1's rules as data, not logic.** The 32 Dutch seeds over two rounds, the sector/product/consumer/noise vocabularies, and the verdict bands (>=100 real, 10-99 thin, <10 none). Makes no network call, so the sector verdict can be argued with and the report regenerated free. Records the measured fact that DataForSEO Labs holds no English keyword database for NL or BE. |
| `directives/checkpoints/b4_tools/en_terms.py` | The 57 English terms, **supplied by us because they cannot be discovered**. Four traceable groups: the four products, the six sectors crossed with what we sell them, the two P-1 English queries verbatim, and intent variants. A term missing here is one we did not think of. |
| `directives/checkpoints/b4_tools/harvest.py` | Labs `keyword_suggestions` + `related_keywords`, never `keyword_ideas`. Caches one JSON per (endpoint, market, seed) so a re-run buys nothing already on disk. **Stops the run on a rejected request rather than caching it as "no data" (L38).** |
| `directives/checkpoints/b4_tools/measure_ads.py` | A Google Ads volume, dated, for every harvested term. Prices only what is not already priced, so a later seed round costs one task. The endpoint bills a flat USD 0.09 per task, which is why every term goes in and not a shortlist. |
| `directives/checkpoints/b4_tools/analyse.py` | Grouping, sector attribution and totals. Buys nothing. Groups word-order variants so `spanplafond badkamer` and `badkamer spanplafond` count once, and reports each sector twice: with noise and without, banding on the conservative number. |
| `directives/checkpoints/b4_tools/report.py` | Writes both B4-1 deliverables from cache. Free and deterministic: regenerating produces a byte-identical file. |
| `directives/checkpoints/b4_tools/raw/`, `raw_ads/` | 64 cached API responses, each stamped with endpoint, market, seed, pull time and cost. The evidence behind every number, kept so B4-5 can be checked without re-buying. |
| `directives/22092026_2pager/keyword_research.md` | **B4-1's read.** Four of the six P-1 queries have no measurable volume; offices and hotels are the only two sectors with real search demand; `akoestische panelen` at 22,200/mo is the product gap. Opens with what the research cannot tell you. |
| `directives/22092026_2pager/keyword_research.json` | The full record: every Dutch and English term with its volume, source endpoint, pull date, the seeds that found it, and its sector, product, consumer and noise flags. |
| `directives/checkpoints/b4_tools/bench_targets.py` | **B4-2's inputs as data.** The 22 Dutch terms, READ from `keyword_research.json` rather than retyped, plus the five domains and the 50-page crawl cap. Records why the 8 English terms are unaskable here: Labs holds no English keyword database for NL, so they are excluded by the instrument and not by us (L38). |
| `directives/checkpoints/b4_tools/bench_select.py` | **Who the SERP says we compete with.** `serp_competitors` over the 22 terms, ordered by the endpoint's own `rating`, sorted and filtered by nothing except our own domains. Writes all 50 returned domains with their per-term positions, so the top-three cut can be checked against what sat below it. Predictions are stored as predictions, made before the call, and never read by the selector. |
| `directives/checkpoints/b4_tools/bench_measure.py` | Backlinks, organic footprint, a 50-page crawl, per-page metrics, a home page audit and Lighthouse, one instrument per column across all five domains. **`crawl_usability()` is the important part:** a domain that answers the crawler with 403 gets "not measurable" and a reason, never `onpage_score 0`. Same rule in `_derive_lighthouse()`, where a failed `http-status-code` audit invalidates every score in the run. |
| `directives/checkpoints/b4_tools/bench_probe.py` | Free and direct: what each domain serves to GPTBot, ClaudeBot and PerplexityBot, and what JSON-LD its home page publishes. Uses `html.parser`, never a regex over attributes (L43: an unquoted `type=application/ld+json` made a competitor look like it published no schema at all). |
| `directives/checkpoints/b4_tools/bench_report.py` | Writes both B4-2 deliverables from cache. Free and byte-deterministic. Sentences that describe the data are computed here rather than typed, after a hand-written one gave Plameco a best-in-list position it does not hold. |
| `directives/checkpoints/b4_tools/raw_bench/` | 69 cached responses plus `screenshots/`, five real Lighthouse home page captures extracted from the envelopes. The evidence behind every cell in the benchmark. |
| `directives/22092026_2pager/competitor_benchmark.md` | **B4-2's read.** The SERP picked three acoustic companies and no stretch-ceiling one. Neither of our domains appears in the 50 returned. Opens on that loss, and names every cell it could not measure with the reason. |
| `directives/22092026_2pager/competitor_benchmark.json` | Every measured cell for all five domains, plus all 50 returned domains with per-term SERP positions. |
| `directives/checkpoints/b4_tools/spend_ledger.jsonl` | The append-only cost record. Committed: no PII, and it is the audit trail the whole batch's budget rests on. |
| `p1_tools/legacy_facts.py` | The old spandesign.nl measured the same way: no hreflang, no llms.txt, no AI crawler named, `lang="en"` on Dutch pages, no English content. |
| `p1_tools/report.py` | Renders the report and derives the ranked gap list from the run rather than from prose. |
| `p1_tools/seo_audit.py` | The one command. Preflight refuses to score a dev server or a mismatched origin. |
| `directives/02092026_landing_page/seo_audit_before.md` + `.json` | The baseline. P-2 writes `_after` from the same script. |
| `directives/02092026_landing_page/rich_results_paste.md` | What to paste into Google's Rich Results Test, because the preview host blocks its fetcher on purpose. |

## P-2 (gap fixes, FAQ blocks, the price band) — added 02-09-2026

| File | What it is |
|---|---|
| `app/content/pricing.json` | The price answer and two separate flags: `confirmed` (does any page render it) and `michael_confirmed` (has the client approved the wording). Publishing or withdrawing it is an edit to this file, never a code change. |
| `app/src/lib/faq.ts` | Pure. Resolves the five question ids a page names against the one place the answers live, and gates the price answer. Imports nothing, so `node --test` runs it (L21). |
| `app/src/lib/pricing.ts` | The edge that reads `pricing.json` with `fs`. Server-only, so unapproved copy never ships to a browser. |
| `app/src/lib/faq.test.ts` | 6 tests. The last one is the go-live gate: it fails the build if a price Michael has not confirmed would ship to a non-preview host. |
| `app/messages/{nl,en}.json` | `faqPage.items` gained stable ids; each of the 10 product and branch pages names the five it shows; three branch leads rewritten to name the fix, not only the problem. |
| `directives/02092026_landing_page/p2_before_after.md` | The one table: what P-1 measured, what P-2 changed, both columns from the same script. |
| `directives/02092026_landing_page/vragen_voor_michael_prijs.md` | Three questions for Michael in Dutch: confirm the price, the lead time, an acoustic absorption value. |


## P-3b — the home page proof stack (02-09-2026)

| File | What it is |
|---|---|
| `app/content/proof-stack.json` | The six rooms in the home page pile, one per branch, **curated not derived** — the home page's featured rooms are an editorial choice, and a rule keyed on photo count would reshuffle the home page whenever a project row is added. Every row carries `source_asset`, `source_url` and the reason it was picked. Edit a row to change a card; no code change. |
| `app/src/lib/proof-stack.ts` | Resolves those rows against `projects.json` in the page's language. Names and cities come from the project data, never from the curated file, so the stack cannot drift; a row whose slug has gone is dropped rather than rendered. |
| `app/src/lib/proof-stack.test.ts` | The invariants a curated list does not get for free: one card per branch in taxonomy order, every slug real and filed under that branch, every photograph traceable to that project's own page, all six landscape and close to 3:2, and **no photograph shared with a branch tile** — compared by `source_asset`, because the same photograph ships under two different paths. |
| `app/src/components/ProofStack.tsx` | Client, behaviour only. The `cards-almanac` mechanic with all ten CONFIG constants verbatim per the asset's contract. Finds cards by `[data-proof-card]`, so no content crosses the client boundary. Arms the hidden reveal state from JS, so a blocked bundle leaves six readable photographs. Centres the pile in the space the sticky header leaves, measured at layout time. The buried-card dim is an overlay's opacity, not `filter: brightness()` on the card — same arithmetic, no per-frame filter pass (`/review-animations`, 02-09-2026). |
| `app/src/components/ProofStrip.tsx` | Server. Unchanged header and CTA; the six cards are rendered here and passed into `ProofStack` as children. Each card carries an inert `[data-proof-dim]` overlay that `ProofStack` drives. |
| `app/public/proof/*.jpg` | The two 2400px 3:2 derivatives built from the unused `data/4k` masters (Zwembad De Schelp, Endemol). |
| `directives/checkpoints/p3b_tools/build_hd_proof_images.py` | Builds those two. Documents why only two of eight masters were usable, and crops to 3:2 off the **sides** so the stretched ceiling survives. |
| `directives/checkpoints/p3b_tools/stack_probe.py` | Asserts the pile on numbers at 2 widths x 2 languages x motion/reduced: card count, flat 34px pin steps, card never taller than the viewport, no inline transform or dimmed caption under reduced motion, a dim overlay actually present under motion, live region announcing. Run it with `directives/checkpoints/s1_tools/.venv/bin/python`. |


## P-5 — the lens hero (02-09-2026)

| File | What it is |
|---|---|
| `app/src/components/HeroLens.tsx` | The `lens-refraction` scene ported into our stack. Every CONFIG value, the camera, both plane positions and the two dampings are the shipped ones. Adds what the asset lacks: reduced-motion, a fine-pointer gate, a >=1024px gate, and deferral of the three.js import to the first pointer move. Renders nothing anywhere else, so the poster is the hero and three never loads. |
| `app/public/hero/lens/` | `plane-left.jpg` (Ooghduyne), `plane-right.jpg` (RMR Moergestel), `lens.glb` (de-DRACO'd, 143 KB / 57 KB gzipped). |
| `directives/checkpoints/p5_tools/build_lens_planes.py` | Builds the two planes. Derives their aspects from the scene's own camera rather than hardcoding, and documents why RMR replaced Interpolis. |
| `directives/checkpoints/p5_tools/hero_contrast_lens.py` | Hero contrast over the rendered WebGL scene, sampled under the **glyphs** via Range rects. Runs with software GL, because the S-1 tool's `--disable-gpu` means the canvas never draws and it measures the poster instead. |
| `directives/checkpoints/p5_tools/hero_gates.py` | Proves the three mount gates **in bytes** from the transfer list, not from a flag. |
| `directives/checkpoints/p5_tools/lighthouse_home.py` | P-4's number. Desktop runs with software GL so the scene actually loads; mobile runs stock because the gate genuinely keeps it off phones. |
| `directives/02092026_landing_page/getlayers_hero_audit.md` | The hero audit: 28 hero Compositions read individually, the other catalogues ruled out with reasons, four picks, and the record of the Scene ruling that `lens-refraction` disproved. |


## Batch 4 — the SEO proof document for Michael (22-09-2026, Gate 1 only)

| File | What it is |
|---|---|
| `directives/22092026_2pager/22092026_2pager.md` | Kaushik's directive. A 2-page fifth-grade English document so Michael buys into the SEO work already built, plus four things to infer from the meeting: a paste-a-link measurement tool, an Apify/Scrapegraph scrape of the top three performing sites, the strategy behind the build, and remediation if the analysis falls short. |
| `directives/22092026_2pager/meeting_notes_1.md` | The 21-09-2026 call with Michael, full transcript plus summary. The source for every objection the document answers. Read it in slices; it is the reason this batch exists. |
| `directives/22092026_2pager/slicing_plan.md` | **The Gate 1 output.** B4-0 to B4-6, 27 locked defaults, order logic on three axes, a decision-to-slice coverage table, and the four risks the plan carries deliberately. |
| `directives/22092026_2pager/decisions_log_b4_2pager.md` | Part 1: why the batch exists, and interview rounds 6 to 9 — the three-assistant probe, the remediation bar, sector validation, evidence depth, the confession-first architecture, the self-disclosure list, the close, and the DataForSEO scope. |
| `directives/22092026_2pager/decisions_log_b4_2pager_part_2.md` | Part 2, the older tranche: the state-of-disk probe table taken before the first question, and rounds 1 to 5 (deadline, batch scope, two-stage verification, competitor selection, volumes, the acceptance table, no forecast, the ownership page, page budget, query set, tool transparency, language, writing rules). |
| `directives/22092026_2pager/seo_proof_document.md` | **The B4-5 deliverable, and the document Michael's decision hangs on.** Ten sections, confession first: it opens on the authority gap (#19), the invalid query set (#17) and the would-cite noise (#22) before any positive claim. Carries the numbered acceptance table he is invited to strike, the two-stage verification steps, three real screenshots, and one page on capability with the other client unnamed. No money anywhere in it. |
| `directives/22092026_2pager/seo_proof_document.pdf` | The same document, 14 pages, built with `make-pdf --strict`. The `--strict` flag is why the screenshots live in `shots/` beside it rather than under `checkpoints/`. |
| `directives/22092026_2pager/shots/` | The three images the PDF ships: the live Lighthouse panel, the schema.org validator, and one real AI answer. The raw JSON behind each is in `checkpoints/b4_5_tools/shots/`. |
| `directives/checkpoints/b4_5_tools/doc_lint.py` | The three checks B4-5 may not self-stamp: banned words (imported from `s2_tools/copy_lint.py`, never copied), a money scan for B4-L9, and a measured Flesch-Kincaid over prose only, with tables, headings, code spans and URLs stripped first. Prints named exceptions apart from failures. |
| `directives/checkpoints/b4_5_tools/ai_answer_shot.py` | One real prose answer from a live page, captured for the document. Writes the response to disk BEFORE costing it, which is L50 written into the control flow. |
| `directives/checkpoints/b4_5_tools/layout_check.py` | Tables and images measured over CDP against the document's **own** content column, not against an assumed print box (L51). |
| `directives/checkpoints/b4_5_checkpoint.md` | B4-5: what was built, the three errors caught before the PDF, the Rich Results refusal that is not claimed, and the 14-page deviation. |
| `directives/22092026_2pager/growth_report.md` | **The four-page report Michael reads first** (B4-5b, added scope). His business as we understand it, the approach and why it makes the site findable, a short limits block, the measured results, and four checks he runs himself. Fifth-grade language, measured at 3.97. **No business or money figure anywhere.** It never refers to `seo_proof_document.md`, because that one may not be sent. |
| `directives/22092026_2pager/growth_report_appendix.md` | **Generated, never hand written.** Every search term B4-1 measured: 438 Dutch intent groups and 57 English terms, in six sections, with the reason each group is on the list and the reason the excluded ones are not. Rebuild with `b4_5b_tools/build_pdf.sh`. |
| `directives/22092026_2pager/growth_report.pdf` | Report plus appendix, 31 pages. Built at 0.9in margins, which is what keeps the body at the four-page cap; the reasoning is in the B4-5b checkpoint. |
| `directives/22092026_2pager/shots2/` | The two PageSpeed Insights screenshots the growth report ships, both Mobile, both taken 24-09-2026. Captured by `b4_5b_tools/psi_shot.py`, which waits for the run to finish, reads only visible gauges, and refuses to write a file if the report does not confirm the form factor that was asked for. |
| `directives/checkpoints/b4_5b_tools/build_appendix.py` | Builds the appendix from `keyword_research.json`. Drops `cpc` because it is money (B4-L9), and **asserts exhaustiveness**: if any source term is missing from the output, it writes nothing and exits. |
| `directives/checkpoints/b4_5b_tools/build_pdf.sh` | One command to regenerate the appendix and rebuild the PDF. Carries the margin reasoning in its header. |
| `directives/checkpoints/b4_5b_checkpoint.md` | B4-5b: what was asked and where it landed, the margin decision with its measurement, and the two errors caught before the PDF. |
| `directives/checkpoints/spandesign_site_in_progress_part_2.md` | The rolling checkpoint's older tranche, S-0 to S-5, split off on 22-09-2026 at the 300-line cap. Part 1 stays the file to read first. |

**Still to build in this batch:** `22092026_2pager/ownership_onepager.md` and its PDF (B4-6). Everything else the
plan named is on disk: `checkpoints/b4_tools/`, `.claude/skills/dataforseo-seo/`, `keyword_research.md`,
`competitor_benchmark.md`, `seo_audit_b4.md` and `seo_proof_document.md`.

## Launch batch on spandesign.pro (`19102026_launch`, batch 5)

| File | What it is |
|---|---|
| `directives/19102026_launch/19102026_launch.md` | Kaushik's one-line directive: go live on spandesign.pro, open it to Google, with fifth-grade GoDaddy steps. |
| `directives/19102026_launch/slicing_plan.md` | **The Gate 1 output, LOCKED 19-10-2026.** L-0 to L-3, the order logic (DNS before the redirect build, or the site goes down), locked defaults LD1 to LD11, backlog R-1, R-2, X-5, X-8. |
| `directives/19102026_launch/decisions_log_launch.md` | The 13-question interview, the probe table taken before it, and the price-rule conflict flagged before it was encoded. |
| `directives/19102026_launch/rollback_spandesign_pro_dns.md` | Every spandesign.pro record before L-1, split into the 4 that change and the 12 Microsoft 365 records that must never change (2 added at L-1, L58). The undo for L-1. |
| `directives/25092026_span_rebrand_web/image.png` | The WhatsApp screenshot behind the whole batch: Michael splits .nl and .pro. **Not committed** (client chat). |
| `directives/checkpoints/l0_tools/fix_db_operator.sh` | `probe` / `fix`: rotates the DB operator password without printing it, and refuses to touch the role unless an in-machine fingerprint proves the secret changed. |
| `directives/19102026_launch/godaddy_steps.md` | L-1's click-by-click GoDaddy steps (Part A check records, Part B switch), the never-touch list and the undo table. |
| `directives/19102026_launch/backup/spandesign.pro.txt` | GoDaddy's own zone export, taken 19-10-2026 before any L-1 change. The full truth for a rollback. |
| `directives/checkpoints/l1_tools/dns_check.sh` | Read-only. Asks GoDaddy's nameserver; exit 1 if any of the 12 mail/Microsoft rows changed; prints the L-1 rows. |
| `app/src/lib/host-redirects.ts` | L-2: www and *.fly.dev → the site address, 308, one hop (root, files, pages-with-slash shapes). Empty on a preview build. Wired first in `next.config.ts`. |
| `app/public/739a1dab6e09e45ece0e892af3da14ef.txt` | IndexNow key file for spandesign.pro (public by design). The ping is L-3. |
| `directives/checkpoints/l2_tools/` | `psi_run.py` (PSI capture + Agentic badge + run log, normal UA per L59), `psi_batch.sh` (12 runs), `build_png.py` (medians → image), `psi/runs.jsonl` + `medians.json` (every number with its report url). |
| `directives/19102026_launch/pagespeed_19102026.png` | Michael's PageSpeed image, .nl vs .pro, medians of 3, 19-10-2026. |
| `directives/19102026_launch/whatsapp_golive_michael.md` | The go-live WhatsApp texts for Michael (long + 50-word), humanizer-passed. |
| `directives/checkpoints/launch_in_progress.md` | Rolling checkpoint for the launch batch. Read first when resuming it. |

## Michael's website changes (`22102026_web_changes`, batch 6)

| File | What it is |
|---|---|
| `directives/22102026_web_changes/slicing_plan.md` | W-1 company details ✅, W-2 pictures 🗄️. |
| `directives/22102026_web_changes/changes.md` | Kaushik's notes: Michael's new details + "audit the lead alerts before locking". |
| `directives/22102026_web_changes/image.png` | Michael's WhatsApp, 22-10-2026, the source of W-1. **Not committed** (client chat). |
| `directives/checkpoints/web_changes_in_progress.md` | Rolling checkpoint for batch 6. |
