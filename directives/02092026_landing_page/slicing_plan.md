# Slicing plan, batch 3: SEO/AEO proof + home page motion (`02092026_landing_page`)

> **LOCKED 02-09-2026 by Kaushik ("slicing plan locked").** Sits between S-5 ✅ and S-6 ⏳ of the website plan
> [`../01092026_spandesign_site/slicing_plan.md`](../01092026_spandesign_site/slicing_plan.md); S-6 go-live still follows.
> Directive: [`02092026_landing_page.md`](02092026_landing_page.md) · Decisions: [`decisions_log_landing_page.md`](decisions_log_landing_page.md) · Format: [`../templates/slicing_plan_example.md`](../templates/slicing_plan_example.md).
> Rule: one slice per session. Kaushik verifies every slice on the Fly link. No code before Step 0 of that slice.
> **Legend:** ⏳ PENDING · 🟡 IN PROGRESS · ✅ DONE · ❌ BLOCKED · 🗄️ BACKLOG
> Slice count: **7 closed** (P-0, P-1, P-2, P-3a, P-3b, P-5, and P-4 closed as not-triggered). Batch 3 is complete; S-6 go-live is next.

## What this is, in plain words

Michael's whole site is live on the preview link. Two things are still owed. First, proof: we say the site is built
for Google and for AI assistants, and today no number backs that (known issue #14). Batch 3 measures it, fixes what
the measurement finds, and measures again with the same script, so the before and after are comparable. Second, the
home page should move the way an expensive site moves. GetLayers builds that motion. The Apple review (emilkowalski
skills) is the gate that keeps it from turning into clutter, which is what Kaushik asked for.

## Roadmap tracker

| # | Slice | Source | Status | Gate / Evidence |
|---|---|---|---|---|
| P-0 | Close S-5: verify approval, commit, push, pointer sync | Q4 | ✅ DONE 02-09-2026 (`0d39b3c`) | Kaushik approved the Fly site as served; `pnpm verify` exit 0; pointer files, tracker, checkpoint, lesson L26, issue #14 written |
| P-1 | SEO/AEO audit with measured proof, no site changes | Goal 1, Q3 | ✅ DONE 02-09-2026 | Approved by Kaushik. `seo_audit_before.md` + `.json`, 7 ranked gaps each with a number. Lighthouse SEO **100** on 7 page types x 2 widths; schema complete 14/14; AI answers **29/30 cited 6/6** against spandesign.nl's **16/20 cited 2/4**; old site mobile perf **59** vs our **97**. Zero app changes, as scoped |
| P-2 | SEO/AEO gap fixes, answer-first pages, price band, deploy | Goal 1, B3-L5 | ✅ DONE 02-09-2026 | Approved by Kaushik. All 4 fixable gaps closed: FAQ markup 0/6 → 6/6, answer-first 2/6 → 6/6, `heading-order` fixed, LCP over budget 1/7 → 0/7. Extractability **38/48 → 48/48**, AI answers **29/30 → 30/30 cited 6/6**. Price band published to the preview with a build-time gate that blocks a public host. Deployed, still noindex. [`p2_before_after.md`](p2_before_after.md) |
| P-3a | GetLayers Gate 2 + library audit, three picks, one recommendation | B3-L9, B3-L10 | ✅ DONE 02-09-2026 | **Gate 2 PASSED** (`getlayers_start` answered). Audit delivered: [`getlayers_library_audit.md`](getlayers_library_audit.md), 21 Sections + 42 Templates read individually, other three catalogues searched. Picks: `cards-almanac` (recommended), `carousel-spotlight`, `shoal`. **Kaushik chose `cards-almanac`** (B3-L12). Zero app changes, as scoped |
| P-3b | Home page motion with GetLayers, Apple-reviewed | Goal 2, Q1, Q2, B3-L12 | ✅ DONE 02-09-2026 (`03fba27`) | Approved by Kaushik. `cards-almanac` built over six real rooms, one per branch, replacing the 26-name list. Contract honoured: all 10 CONFIG constants verbatim, skin ours. Measured: contrast 0 failures, `scrollWidth == clientWidth`, 14/14 images, pins step a flat 34px, buried scale 1 → 0.825, reduced motion strips every transform — 8 probe combinations, no failures. `pnpm verify` exit 0. Deployed at P-5. **`/review-animations` ran 02-09-2026 (`37eab4c`)**: of its 4 blocking findings, 2 were in this slice — the per-frame `filter: brightness()` on six card-sized layers (now an opacity overlay, `dimStep` untouched) and a constant z-index rewritten every rAF. `stack_probe.py` now reads the overlay and fails if the dim goes missing |
| P-5 | Hero: the GetLayers Scene `lens-refraction` over our own two rooms | B3-L14, B3-L15 | ✅ DONE 02-09-2026 (`057b555`+) | Approved by Kaushik, deployed. Library audit first ([`getlayers_hero_audit.md`](getlayers_hero_audit.md)). Reduced motion, touch and vendoring all added, none shipped with the asset. Hero contrast over the rendered scene **6.72:1 to 10.48:1** under every glyph at 1280 and 1440. Gates proven in bytes: 648 KB desktop, under 1 KB gated |
| P-4 | Motion tuning, conditional | Q2 | ✅ NOT TRIGGERED 02-09-2026 | Its condition was home performance <90 at 375. Deployed and warm: **mobile 94, accessibility 100**, TBT 10 ms — the scene is gated off touch entirely, so a phone never loads it. Desktop, with the scene running, is **88** (TBT 290 → 150 ms after deferring the import to the first pointer move). Host is noisy: mobile read 98 / 86 / 94 across three runs, so TBT is the trustworthy figure |
| S-6 | Go-live (website plan, unchanged) | | ⏳ | after P-2 and P-3 |
| X-5 | GA4 via Michael's GTM, consent banner, Search Console | S5-4 | 🗄️ | needs Michael's GTM id + Search Console access |

## Order logic (three axes)

- **User impact.** Kaushik listed proof first, and finding the site is what it is for, so P-1 and P-2 lead. P-3 is visible polish and comes third.
- **Structural surprise.** Two new tools. Lighthouse and Scrapegraph-ai are low risk (install routes checked against the npm registry and PyPI on 02-09-2026). GetLayers is v0.1.0, one star, a remote MCP behind a paid login, so it gets its own slice with Gate 2 as the first action and a stop rule if it does not answer.
- **Hard dependencies.** P-0 clean tree → P-1 gap list → P-2 fixes. P-3 reuses P-1's measuring script for its own before and after. P-4 needs P-3's number. S-6 after all.

## Slice details

### P-0 — Close S-5 ✅

Done this session. Kaushik approved the live Fly site, which is S-5's Step 4. Committed `0d39b3c`, pushed,
pointer files synced. See the checkpoint entry and lesson L26 for why the close-out was owed.

---

### P-1 — SEO/AEO audit with measured proof

Measure the site as built. Nothing on the site changes.

**Goals:**
- Gate 2: Lighthouse 13.4.1 via `pnpm dlx`; Scrapegraph-ai 2.2.2 in a `uv` venv on Python 3.12, under `directives/checkpoints/p1_tools/`, Kaushik's Anthropic key in that folder's gitignored `.env`, never in `app/`.
- One script, `seo_audit.py`, per page type × NL/EN: Lighthouse SEO, performance, accessibility at mobile and desktop (SEO against a local `SITE_INDEXABLE=true` build, performance on Fly); JSON-LD parsed and required fields checked; hreflang reciprocity over all 104 urls; robots fetched as GPTBot and ClaudeBot; `llms.txt`; the 49 legacy url chains.
- AEO probe: Scrapegraph-ai asks Claude the six target queries ("spanplafond zwembad", "akoestisch plafond kantoor", English forms, two more from the research) against our pages and the old spandesign.nl pages, and scores whether the answer names SPANdesign, Tilburg, the product and a real project.
- Output `seo_audit_before.md`: ranked gap list, each row with its number.

**Verify:** Kaushik reads the report and runs Google's Rich Results Test on three urls (click-only). No app diff.
**Depends on:** P-0. Kaushik's Anthropic key.

---

### P-2 — SEO/AEO gap fixes, answer-first pages, deploy

Fix what P-1 found, then measure again with the same script.

**Goals:**
- The 4 fixable rows from `seo_audit_before.md`, named rather than described: LCP over 2.5 s on 7 of 7 page types; `heading-order` on `/referenties/`; no FAQPage schema on the 6 query pages; 4 of 6 query pages not answering in their first 120 words. Rows 5 to 7 (price, lead time, specification) are blocked on Michael and stay blocked; they are not invented (L5).
- Research technique T4: the 4 product and 6 branch pages open with the question a buyer types and a two-sentence answer, then a five-question FAQ block with FAQPage schema. Copy from `site_text/*.md` and the meeting only, humanizer pass, Dutch first, added to Michael's sign-off doc. No invented facts (L5).
- Technique T5: hub links both ways, branch ↔ product ↔ project pages.
- OG image per page and performance fixes only where P-1 measured a gap.
- Re-run `seo_audit.py` → `seo_audit_after.md`. Deploy to Fly (still noindex).

**Verify:** before/after table, every red row improved, none regressed; both languages at 375 and 1280; Rich Results Test on three page types.
**Depends on:** P-1.

---

### P-3 — Home page motion with GetLayers, Apple-reviewed

Keep the S-1 design. Add the motion of a 20,000 euro site, without clutter.

**Goals:**
- Gate 2 first: Kaushik runs the two `/plugin` commands from `image.png` in an interactive session and signs in. Verified by `getlayers_start` returning its guide. If it does not, the slice stops and reports (the S-1 open-design rule).
- **Library audit before any build (added 02-09-2026, Kaushik).** Walk all five GetLayers catalogues, Templates, 3D Scenes, Sections, Backgrounds and Gradients (`image copy.png`), wearing the `apple-design` hat. Judge every candidate against one question: does it make a room photograph read better, or does it decorate? Then propose **the top three picks with the reason each survived**, and recommend one. Kaushik picks before a line is built.
- GetLayers mode 5, "add motion to an existing project": reads the seven home components, proposes motion per section.
- Every proposal passes `apple-design`, `emil-design-eng` and `review-animations` before it is built; anything that reads as clutter is cut.
- Unchanged: tokens, the two-blue rule, the 0.65 scrim, type, and every word of copy. Static under `prefers-reduced-motion`. Both languages.
- Lighthouse measured with P-1's script before and after; the numbers go in the audit table. Deploy to Fly.

**Verify:** Kaushik reads the three picks and chooses one, then sees it built at 375 and 1280, NL and EN, reduced motion on and off. Michael sees it on the Fly link.
**Depends on:** P-1 tooling. Kaushik's GetLayers account.

---

### P-4 — Motion tuning (conditional)

Only if P-3's home performance at 375 measured below 90.

**Goals:**
- Load the motion runtime after first paint; defer everything below the fold; cut the one item that costs the most.
- Remeasure until ≥90 at 375 and 1280 with the motion still visible. Hero video slot unchanged.

**Verify:** the after number, both widths, both languages.
**Depends on:** P-3's number.

---

## Locked defaults (interview 02-09-2026, rationale in the decisions log)

1. **B3-L1 — Q4 — S-5 closed on Kaushik's approval of the Fly site as served on 02-09-2026.** That approval is its Step 4.
2. **B3-L2 — Q1 — GetLayers is admitted for the home page motion.** Amends L7: `apple-design`, `emil-design-eng` and `review-animations` stay the review gate for every proposal; open-design's three-variant step is skipped for this redesign because the layout is not changing.
3. **B3-L3 — Q2 — Motion budget: whatever GetLayers gives.** No JS cap in P-3. Lighthouse is measured before and after, and P-4 brings the number back if it dropped. Flagged as a conflict with principle 4 before asking; Kaushik reaffirmed. Accessibility, contrast and reduced motion are not relaxed.
4. **B3-L4 — Q3 — Proof is a measured before/after audit, no paid calls.** Lighthouse + Scrapegraph-ai with Kaushik's Anthropic key. Apify not used. No SEO skill exists on disk or in the official marketplace (checked 02-09-2026), so the audit script is ours.
5. **B3-L5 — defaults taken, override any line and it changes:** FAQ and answer-first copy comes from sources only and goes into Michael's sign-off doc; Fly stays the deploy target and noindex until DNS; GA4, GTM, consent and Search Console stay in X-5; the hero stays real footage (Kaushik's Higgsfield cut), no stock GetLayers video background.
6. **B3-L6 — the GetLayers remote MCP receives public site code only.** Never `.env.local`, lead data, or `directives/01092026_spandesign_site/context/`.
7. **B3-L7 — the core design is frozen in P-3.** Tokens, two-blue rule, scrim, type, section order and all copy unchanged. Motion is the only variable.
8. **B3-L9 — P-3 audits the GetLayers library before it builds anything** (Kaushik, 02-09-2026). All five catalogues, `apple-design` hat, three picks with reasons, one recommendation, his choice before code. The test each candidate must pass: does it make a photograph of a real room read better, or does it only decorate?
9. **B3-L10 — P-3 splits into P-3a (audit) and P-3b (build), 02-09-2026.** The audit ends where the plan already said Kaushik chooses, so the build gets its own session and its own verify.
10. **B3-L12 — P-3b builds `cards-almanac` and nothing else from the audit, 02-09-2026 (Kaushik).** It replaces `ProofStrip`'s three-column list of 15 building names with the real project photographs, pinned and piling on scroll. `carousel-spotlight` and `shoal` are not built.
12. **B3-L13 — P-3b's three answers, 02-09-2026 (Kaushik).** Six cards, one per branch in taxonomy order; the card face is `ProjectCard`'s (photo full-bleed, name + city + tagline over the scrim, whole card a link); the pile runs at every width, phone included. Plus, asked mid-slice: **HD where it is also new** — only 2 of the 8 `data/4k` masters were unused, so De Schelp and Endemol ship at 2400px and the other four take a frame their project owns that is not already a branch tile, because no photograph may appear twice on the home page.
11. **B3-L11 — audit breadth is stated, not implied, 02-09-2026.** All 10 Sections and all 42 Templates read individually; Scenes (114), Backgrounds (78) and Gradients (1088) reached by `getlayers_search` in our own words plus a spread sample. The report names what was looked at and what was not.
11. **B3-L8 — one script produces both numbers.** `seo_audit_before.md` and `seo_audit_after.md` come from the same `seo_audit.py`, so the comparison is honest.

## Decision → slice coverage

| Decision | P-0 | P-1 | P-2 | P-3 | P-4 |
|---|---|---|---|---|---|
| Goal 1 "critically review the stack, valid proof" | — | ✅ audit + report | — | — | — |
| Goal 1 "Scrapegraph-ai, Apify, /find_skills" | — | ✅ Scrapegraph yes; Apify no (Q3); no skill exists | — | — | — |
| Goal 1 "make those changes and deploy" | — | — | ✅ fixes + after numbers + deploy | — | — |
| Goal 2 "GetLayers, core design, reliable animations" | — | — | — | ✅ | ✅ if needed |
| Goal 2 `image.png` install steps | — | — | — | ✅ Gate 2 | — |
| `image copy.png` library audit, top 3, one recommendation | — | — | — | ✅ before any build | — |
| Q1 GetLayers + Apple review | — | — | — | ✅ | — |
| Q2 motion budget | — | — | — | ✅ measured | ✅ conditional |
| Q3 proof, no paid calls | — | ✅ | ✅ reuse | ✅ reuse | ✅ reuse |
| Q4 close S-5 first | ✅ | — | — | — | — |

## Per-slice session loop (reference)

Per CLAUDE.md: Kickoff Gates → Step 0 intent lock → Step 1 design brief → Step 2 build → Step 3 audit table → Step 4
Kaushik verifies on the Fly link, both languages, 375 and 1280 → Step 5 commit + push → Step 6 pointer sync → Step 7
checkpoint + continuation prompt. A deploy is never the last action of a session; the pointer sync is (L26).

```
### Continuation prompt
Batch 3, SEO/AEO proof, plan locked. Run Step 0 intent lock for P-1, the measured audit. Read directives/project_state.md first.
```
