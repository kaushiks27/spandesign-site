# Decisions log, batch 3: SEO/AEO proof + landing page redesign (02-09-2026)

> Gate 1 interview log for [`02092026_landing_page.md`](02092026_landing_page.md). Opened BEFORE the first question. Output: `slicing_plan.md` in this folder. No code this session.

## What the probe found (02-09-2026, before any question)

**S-5 is built, deployed, unverified, uncommitted, and unrecorded.**
- Intent locked 01-09-2026 (`directives/decisions_log.md`, S-5 block): SEO/AEO layer + Fly deploy + header nav fix; GA4/GTM/consent/Search Console moved to backlog X-5.
- Working tree: 28 files modified, 15 new (`robots.ts`, `sitemap.ts`, `llms.txt/`, `privacy/`, `JsonLd.tsx`, `NavMenus.tsx`, `lib/seo.ts`, `lib/jsonld.ts`, `lib/site-urls.ts`, `lib/locale-switch.ts`, 5 test files, `checkpoints/s5_tools/`). Nothing committed since `3dd87a6` (S-4 pointer sync).
- https://spandesign-site.fly.dev serves the FULL site (home title, robots 200, sitemap 200, llms.txt 200, `/producten/` 308 to `/spanplafond/`, `/privacy/` 307 to `/privacyverklaring/`, 2 JSON-LD blocks on home, `noindex` on the fly host by design).
- No S-5 entry in the rolling checkpoint; `project_state.md` still says "S-5 unstarted, nothing deployed since S-0"; tracker row still PENDING; X-5 missing from the backlog list. Doc rot, principle 15.

**Goal 1 tooling, as installed on this machine.**
- Scrapegraph-ai: NOT importable in system python. It ran in B-0 via `01092026_spandesign_site/tools/seo_research.py` with `APIFY_KEY` + `ANTHROPIC_KEY`; those keys are not in `app/.env.local` (trimmed at S4-6). `uv` 0.11.21 is present.
- Apify CLI: not installed. Lighthouse: not installed (Google Chrome is). No `/find_skills` command exists; no SEO skill on disk; the official marketplace index has no SEO plugin.
- Research techniques already coded in S-5: T1 JSON-LD (LocalBusiness, WebSite, Service, FAQPage, CreativeWork, BreadcrumbList), T3 hreflang. Not yet built: T4 answer-first pages + FAQ block per product/branch page (needs 5 real questions per page, Michael), T5 hub and cluster linking. T2 (Lighthouse >=90) never measured, five slices old.

**Goal 2: "get layer" is GetLayers** (`textura-agency/getlayers-plugin`, pushed 22-07-2026, 1 star, v0.1.0). It registers a remote MCP at `mcp.getlayers.ai` plus one skill. Needs a paid "Full Stack Lifetime" account. Not installed here (`~/.claude/plugins` holds only the official marketplace). Its modes: template sites, custom 3D/WebGL scenes, stock video backgrounds, "add motion and 3D to an existing project" (mode 5, the fit). Its default flow wants a fresh `next16-claude-starter` with yarn; we stay on our pnpm repo.

**Conflicts with locked rules, flagged before encoding any answer.**
- L7: design strictly via emilkowalski skills, open-design mandatory for exploration. GetLayers is a new design tool, so L7 needs an amendment, not a quiet exception.
- Performance principle 4: WebGL/3D on the home page threatens Lighthouse >=90 and "server components by default".
- Principle 6 / L6: a stock GetLayers video background is not a real SPANdesign room. Hero footage stays Higgsfield from real photos.
- Privacy principle 8: a remote MCP receives our prompts and code. Acceptable for public site code; never the lead data or `.env.local`.
- Gate 2 / L8: install from the marketplace command, verified by running `getlayers_start`, before the slice that needs it.

## Q&A

(appended verbatim as answered)

One round, 02-09-2026, Kaushik's answers verbatim.

| # | Question | Answer (verbatim) | Encoded as |
|---|---|---|---|
| Q1 | GetLayers needs a paid account and conflicts with L7. How do we treat it? | "i have a lifetime account. I like your idea of havign an apple revieew just to not end up with clutter." | B3-L2: GetLayers adds the home motion; `apple-design` + `review-animations` + `emil-design-eng` review every proposal; open-design's 3-variant step skipped for this redesign. |
| Q2 | Motion budget for the redesigned home? | "Whatever GetLayers gives" | B3-L3: no JS cap in P-3. Lighthouse measured before and after, tuning reserved for P-4. Conflict with principle 4 flagged before asking; Kaushik reaffirmed, so it is his decision. |
| Q3 | What counts as valid SEO/AEO proof, and may I spend on Apify? | "Measured audit, no paid calls (Recommended)" | B3-L4: Lighthouse + Scrapegraph-ai (uv) before/after audit. No Apify. |
| Q4 | Defaults to keep? | "Close S-5 first, I approve what we have on fly today so you may close S-5, don't want on me to continue further" | B3-L1: the Fly site as served on 02-09-2026 is S-5's Step 4 approval. Closed this session (commit, push, pointer sync). Read as "do not wait on me", not as a rejection of the other three defaults, which are encoded as B3-L5 with an override line. |

**Conflict resolution on Q2.** Principle 4 (Lighthouse >=90 with the video) stays the site's standard; Q2 lets P-3 ship the GetLayers result first and measure, with P-4 as the slice that brings the number back if it dropped. Accessibility, `prefers-reduced-motion` and contrast are NOT relaxed by Q2.

## Locked

**Locked by Kaushik 02-09-2026** ("slicing plan locked"), against [`slicing_plan.md`](slicing_plan.md) as written this session: P-0 ✅, P-1 audit, P-2 fixes, P-3 GetLayers motion, P-4 conditional tuning, S-6 after. Defaults B3-L1 to B3-L8 stand as written, including the three in B3-L5 he did not tick but did not reject (FAQ slice, Fly noindex deploy, GA4 in X-5) and the real-footage hero. No code shipped this session, by his instruction.

## Scope addition to P-3, 02-09-2026 (mid-session, Kaushik)

**What he asked.** "not to execute now but add to the scope of the correct slice. see `image copy.png` sections. wear an apple hat and pick the section we can adopt. I hope you will do an audit with apple design skill to pick the right 3D scenes, sections, backgrounds, gradients. I'll let you do that first before you propose your top 3 picks and recommend one."

**Where it lands.** P-3, as the step before any code, not P-1 and not this session. Nothing was executed.

**What the screenshot shows.** The GetLayers library browser, five catalogues: Templates, 3D Scenes, **Sections**, Backgrounds, Gradients. The Sections tab filters by tone (Dark 4, Light 6) and type (Features 1, Cards 2, Carousel 5, Showcase 1, Process/Roadmap 1), so roughly ten sections. Named on screen: Mirror Hall, Slider Slipstream, Cards Cascade, Carousel Under The Radar, Carousel Spotlight, Colonnade, Cards Almanac. Kaushik's account shows Full Stack Lifetime, which settles Gate 2's licence question.

**The bar the audit applies, stated now so it is not invented later.** Every candidate is judged on whether it makes a photograph of a real room read better. The library's own samples are abstract art and fluid renders, which is the opposite of this site's material: SPANdesign sells a ceiling in a pool, an office, a school. A section that needs abstract art to look good is a section that will look wrong here. Under `apple-design`, that is the same test as always, the content is the interface and the motion serves the content.

**Deliverable.** Three picks with the reason each survived, one recommendation, and Kaushik chooses before anything is built. Recorded as B3-L9.
