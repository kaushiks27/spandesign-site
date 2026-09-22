# Checkpoint — spandesign-site (rolling)

> Supersedes `workspace_setup_in_progress.md`, which covered B-0 only.

## S-0 to S-5, the original website build

Moved to [`spandesign_site_in_progress_part_2.md`](spandesign_site_in_progress_part_2.md) on 22-09-2026 when
this file passed 300 lines (principle 13). That part holds the bootstrap, the design system and home page,
the content pages, the references grid, the quiz and lead store, and the SEO/AEO layer with the first full
deploy. All six are ✅ and none of them is re-litigated here.

## 22-09-2026 — B4-2 competitor benchmark ✅ (approved by Kaushik, commit `997ef40`)

**Built.** `checkpoints/b4_tools/`: `bench_targets.py` (the 22 Dutch terms read from B4-1's json, never
retyped), `bench_select.py` (`serp_competitors`, the endpoint's own order, nothing sorted or filtered but
our own domains), `bench_measure.py` (backlinks, organic footprint, 50-page crawl, page metrics, home page
audit, Lighthouse), `bench_probe.py` (free: AI-crawler access and JSON-LD, `html.parser` not regex),
`bench_report.py`, and `raw_bench/` with 69 cached responses plus 5 extracted home page screenshots.
Output: `22092026_2pager/competitor_benchmark.md` (136 lines) + `.json`. Detail:
[`b4_2_competitor_benchmark_checkpoint.md`](b4_2_competitor_benchmark_checkpoint.md).

**Green.** USD 0.2704 of the USD 8.00 slice cap, reconciled to the DataForSEO account balance to the cent.
Report regenerates byte-identical (sha `3189e60a…`) for free. 0 em dashes, 0 banned words.

**The finding.** The SERP returned 50 domains for the 22 Dutch terms with real demand and neither of ours
is among them. The three it picked are all acoustic companies: `akoestiekwinkel.nl`, `easy-noisecontrol.nl`,
`mvkantoor.nl`. Plameco placed 8th. spandesign.nl has 38 referring domains against 371 to 910, and 72
organic keywords against 778 to 993. That is issue #19 and it is mostly not closable by building. Issue #20
is: our new home page publishes 2 schema types against 4 and 5 elsewhere, and B4-4 owns it.

**What nearly shipped and did not.** Three measurement artefacts about to be printed as facts about other
people's sites: Lighthouse scoring a Cloudflare 403 challenge page as "SEO 40", a crawl refused with 403
reported as "onpage_score 0", and a regex that missed an unquoted `type=application/ld+json` and called a
competitor's four schema types zero. Lessons L40 to L43, all four folded into the `dataforseo-seo` skill.

**Next step.** B4-3, next session: extend `p1_tools/seo_audit.py` to the re-derived query set and
`aeo_probe.py` to Claude, ChatGPT and Gemini, reported per assistant and never averaged.

## 02-09-2026 — Batch 3 Gate 1: SEO/AEO proof + home page motion ✅ (plan LOCKED by Kaushik)

**Done.** Probe, batch decisions log, one-round interview, S-5 closed (commit, push, pointer sync, lesson L26, issue #14), `02092026_landing_page/slicing_plan.md` written and locked. No code this session, by Kaushik's instruction.

**Next step.** P-1, next session: Step 0 intent lock, Gate 2 installs (Lighthouse 13.4.1, Scrapegraph-ai 2.2.2), `seo_audit.py`, `seo_audit_before.md`. Needs Kaushik's Anthropic key for the AEO probe.

## 02-09-2026 — P-1 SEO/AEO audit ✅ (approved by Kaushik, commit `08008e8`)

**Built.** `directives/checkpoints/p1_tools/`: `targets.py` (the one shared target set, so before and after cannot drift), `page_text.py` (the crawler's view of a page, main landmark only), `measure.py` (access, schema required fields, the eight extractability checks), `lighthouse_run.py`, `aeo_probe.py` (Claude given one page and told it knows nothing else), `legacy_facts.py`, `report.py`, `seo_audit.py`, `finish.py`. Output: `02092026_landing_page/seo_audit_before.md` + `.json`.

**Measured.** Lighthouse SEO **100 on all 7 page types, both widths** (14 runs). Performance 95 to 97 mobile locally, 96 to 97 on Fly. Accessibility 99 to 100. Both S-5 probes still PASS. Structured data complete on **14/14** page-and-language combinations. AI answers: **29/30, cited on 6 of 6** queries against **16/20, cited on 2 of 4** for spandesign.nl today. Old site mobile performance **59** on its home page against our 97.

**The gap list, ranked, all ours unless stated.** (1) **CORRECTED 02-09-2026, see L28.** First reported as LCP failing on 7 of 7 page types with the hero photograph blamed. Re-measured on the fly.dev host, where real people are served: 2041 to 2511 ms, and only the project page is over, by 11 ms. The original number came from localhost, where Lighthouse's simulated 4G replaces a near-zero time to first byte with its own latency. On `/contact/` the LCP element is a paragraph of text, not an image. (2) `heading-order` fails on `/referenties/`, which is why accessibility reads 99 there. (3) No FAQPage schema on any of the 6 query pages. (4) 4 of 6 query pages do not answer the query in their first 120 words. (5, 6, 7) No page states a price, a lead time or a technical specification, raised on 6, 5 and 4 of the 6 AI answers; **blocked on Michael**, since L5 forbids inventing any of them.

**Not our defects, and the report says so.** `link-name`, `image-size-responsive` and `errors-in-console` appear only on old-site runs. `is-crawlable` fails only on the fly.dev host, which is the deliberate preview `noindex` from `lib/seo.ts`.

**Deviation from B3-L4.** Scrapegraph-ai was not installed; the AEO probe calls the Anthropic API directly. Reason and reasoning in the P-1 intent lock. Apify unused, as locked.

**Two defects in my own work, caught by measurement.** A Lighthouse SEO of 92 that was my own canonical/origin mismatch, not the site (rebuilt with a matched origin, now 100). A generated gap list with broken grammar and a count of 7 out of 6 (one answer naming two price items was counted twice). Both fixed; lesson L27.

**Not done.** Rich Results Test not run by either of us; `rich_results_paste.md` holds what to paste, since the preview host blocks Google's fetcher on purpose. No site change was made, by design.

**The verdict this slice produced, and it changes P-2.** Stronger after the L28 correction, not weaker. The premise the directive opened with, that the stack has SEO gaps, is not what the measurement found. The technical layer is done: SEO 100 everywhere, schema complete 14/14, hreflang reciprocal, 49 redirects clean, all three AI crawlers fetching real text. P-2's technical half is therefore small, roughly two fixes. What is actually holding the site back is barely an engineering problem at all (one page type 11 ms over LCP) and one problem that is not ours alone to solve (no page states a price, a lead time or a specification, raised in every single AI answer). The third is not a defect at all: the site is not on spandesign.nl yet, so none of this reaches a buyer.

**Sequencing risk, to settle at P-2's Step 0.** B3-L3 gave P-3 an unbounded motion budget while P-2's headline fix is LCP. Motion added afterwards can undo the fix, so P-2 should decide up front whether its LCP work is re-measured at the end of P-3.

**Next step.** P-2: Step 0 intent lock, then the four fixable rows, then `seo_audit.py --label after` and a Fly deploy.

## 02-09-2026 — P-2 gap fixes, FAQ blocks, the price band ✅ (approved by Kaushik, deployed)

**Built.** Ten product and branch pages gained a five-question FAQ block with `FAQPage` markup. The answers are the eleven SPANdesign already publishes; `faqPage.items` gained stable ids and each page names the five it shows, so an answer exists once and a correction is made once (principle 15c). `FaqList` gained an optional heading so the block has a name and the page keeps every heading level. Three branch leads were rewritten to name the fix as well as the problem, which is what principle 9 always asked for and what P-1 measured from the other side. The references grid gained the `h2` it was missing between its `h1` and the cards' `h3`.

**The price.** Kaushik changed the locked answer mid-slice: publish now, let Michael correct it. Done. `app/content/pricing.json` carries his own band from the meeting at 12:33, live in both languages on the preview. Two flags, not one: `confirmed` says whether a page renders it, `michael_confirmed` says whether the client approved the wording, and the gap between them is what the last test in `faq.test.ts` refuses to let reach a public host. Proven by running the suite with `NEXT_PUBLIC_SITE_URL=https://spandesign.nl`, where it fails. Known issue #15, and S-6's goals now open with it.

**Measured, same script both times (B3-L8).** FAQ markup 0/6 → **6/6**. Answer-first 2/6 → **6/6**. `heading-order` fixed, accessibility **100**. Page types over the LCP budget on Fly 1/7 → **0/7**, 2290 to 2432 ms. Extractability **38/48 → 48/48**. AI answers **29/30 → 30/30, cited 6 of 6**; the school page was the one that scored 4 and now scores 5. Both S-5 probes still PASS. `pnpm verify` exit 0 with 62 tests. Deployed to Fly, still `noindex`.

**What the model asks for now, and why two of the three are not copy problems.** With the band published it stopped asking for a price and started asking for a quote for one specific room, which no supplier publishes and which the quiz answers. What remains genuinely unanswered is a lead time (5 of 6 answers) and a quantified acoustic value such as an alpha-w or NRC (4 of 6). Both are questions for Michael, written as `vragen_voor_michael_prijs.md`.

**Two numbers that moved the wrong way, and why neither is a regression.** Two Fly pages read 99 before and 97 after, and one local run dropped three points. The home page, which P-2 did not touch at all, moved 85 ms between the same two runs, so that is this host's own variation. Every page type is under budget.

**My own defect, for the second time.** The generated gap list produced broken English again. The string-gluing is replaced with a phrase table, which cannot assemble a broken sentence. L27 updated rather than duplicated.

**Not done.** No answer from Michael yet, so the lead time and the acoustic value stay open. GetLayers not installed, which is P-3's Gate 2.

**Next step.** P-3: Step 0 intent lock, Gate 2 (Kaushik runs the two `/plugin` commands and signs in), then B3-L9, the library audit with three picks and one recommendation before any code.

## 02-09-2026 — P-3a GetLayers Gate 2 + library audit 🟡 (blocked on Gate 2, no app change)

**Intent locked** (`directives/decisions_log.md`, P-3a block): Gate 2, then the B3-L9 audit ending in three picks and one recommendation. No motion code, no `app/` change, no deploy. Kaushik split P-3 into P-3a (audit) and P-3b (build) and set the audit breadth. New defaults B3-L10 and B3-L11 written into the batch 3 plan; tracker now carries P-3a 🟡 and P-3b ⏳.

**Probed before asking, not read off the screenshot.** GetLayers is not installed (`~/.claude/plugins` holds only the official marketplace). The install route was resolved from the registry: `textura-agency/getlayers-plugin` returns 200, `.claude-plugin/marketplace.json` names the plugin `getlayers@getlayers`, and `plugin.json` registers a remote MCP at `https://mcp.getlayers.ai/mcp`, so the sign-in is a browser flow only Kaushik can run (L8, L14).

**The library is much bigger than the plan assumed.** Read off each catalogue's own `ItemList` on getlayers.ai: Templates **42**, 3D Scenes **114**, Sections **10**, Backgrounds **78**, Gradients **1088**. Each public page renders only its first 24 cards, so the counts came from `numberOfItems`, never from counting cards (L1). "Walk all five catalogues" is literally possible for two of them, which is what B3-L11 now says out loud.

**Preliminary read, public data only, explicitly not the deliverable.** Sections is the only catalogue whose items hold photographs: Mirror Hall, Slider Slipstream, Carousel Spotlight and Showcase Equator are slider / draggable / scroll-driven card walls. Scenes, Backgrounds and Gradients are abstract art and fluid renders. The public pages carry names, tags and thumbnails but not descriptions, compositions or `recomposeOptions`, which is why the audit needs the MCP rather than a scrape.

**Gate 2 is installed and authenticated, and I ran it myself.** Kaushik authorized the install rather than typing the slash commands, and the CLI does the same job: `claude plugin marketplace add textura-agency/getlayers-plugin` and `claude plugin install getlayers@getlayers` both exit 0, `claude plugin list` shows **getlayers@getlayers v0.1.0, enabled**, and `claude mcp list` shows `plugin:getlayers:getlayers` at `https://mcp.getlayers.ai/mcp` **✔ Connected**.

**The OAuth needed a real terminal, which is a reusable trick.** `claude mcp login <name>` prints the authorize URL and then dies with "stdin isn't a terminal"; `script -q /dev/null` also refuses, because this shell's stdin is a socket. The fix was a small `pty.openpty()` + `subprocess` wrapper that holds the process open, keeps the `127.0.0.1:3118` callback listener alive, and logs the pty output. Kaushik opened the URL, and the wrapper's log recorded "Authenticated with plugin:getlayers:getlayers". Lesson L29.

**Still blocked, and this is the honest half.** A plugin's MCP registers at **session start**, and this session started before the plugin existed, so no `getlayers_*` tool is callable here (`ToolSearch` for "getlayers" returns nothing). The transport is proven; the tool is not. Under L14 that means **Gate 2 is not stamped passed** until `getlayers_start` returns its guide. The login is banked in `~/.claude`, so a restart of Claude Code is the whole remaining step.

**Next step.** Restart Claude Code, call `getlayers_start` to close Gate 2 properly, then run the B3-L11 audit: all 10 Sections and all 42 Templates read individually, Scenes (114) / Backgrounds (78) / Gradients (1088) reached by `getlayers_search` in our own words plus a spread sample, ending in three picks with the reason each survived and one recommendation. Kaushik picks; the build is P-3b.

**02-09-2026, second attempt: the audit still could not run, and the restart is real.** `claude mcp list` reports `plugin:getlayers:getlayers` ✔ Connected and `claude plugin list` reports the plugin enabled, but `ToolSearch` for "getlayers" returns nothing, so no `getlayers_*` tool is callable. Pasting a continuation prompt is not a restart; Claude Code has to be quit and relaunched. A shortcut attempt to call the MCP over raw HTTP with the banked token was **blocked by the permission classifier and not worked around**, which is the right outcome.

**Done instead, because mode 5 needs it either way (the skill's own rule: read their code first).** Home is `src/app/(site)/[locale]/page.tsx`, 55 lines, rendering Hero, PromiseLine, QuizEntry, ProductTiles, BranchTiles, ProofStrip, ContactBlock in that order. **All seven are server components**; the only client components in the repo are `LanguageToggle`, `NavMenus`, `Quiz`, `ReferencesGrid` and the admin `LoginForm`. **There is no animation library in `package.json`** — motion is CSS transitions plus `@starting-style` against the `--ease-*` / `--dur-*` tokens, with `prefers-reduced-motion` handled in three separate blocks plus a JS check in `Quiz.tsx`. The one real gap: **no scroll-triggered entrance motion exists on the home page at all**; the only entrance motion in the codebase is `.card-enter` (references grid) and `.step-enter` (quiz), both interaction-driven.

**What that means for the audit, stated before it runs so it is not rationalised afterwards.** Every GetLayers section is a React component with a runtime. Adopting one converts at least one server component into a client component and adds the first JS animation dependency this site has ever carried. B3-L3 says the motion budget is unbounded and P-4 re-measures, so this is not a veto, but it is the true cost of a pick and it belongs in the three-pick table next to the design reason.

**02-09-2026, third attempt: Gate 2 PASSED and the audit ran.** After Kaushik restarted Claude Code the twelve `getlayers_*` tools registered. `getlayers_start` returned its guide, its five modes and its `revealChoreography` doc, which is the behavioural proof L14 demands. Mode 5 ("add motion to an existing project") is the route, and its own first rule — read their code first — was already done.

**The audit is written up in [`../02092026_landing_page/getlayers_library_audit.md`](../02092026_landing_page/getlayers_library_audit.md).** Breadth as locked in B3-L11: all 21 Sections and all 42 Templates read individually via `getlayers_explore`; Scenes, Backgrounds and Gradients reached by `getlayers_search` in our own words.

**Two of my five catalogue numbers were wrong and the MCP corrected them.** Sections is **21**, not 10 (the public tab hides 10 loaders). Gradients is **98**, not 1088 (that figure counts saved palette rolls; `roscid` alone ships 48). Scenes 114, Backgrounds 78, Templates 42 were right. Also uncounted before: 43 Styles, 109 Compositions, 39 Palettes, 15 Fonts. Lesson **L30**.

**Three of the five catalogues were eliminated by GetLayers' own hard rule, not by taste.** Its combination rules say `tone` never mixes for Scenes and Backgrounds, because their contrast is baked into shader constants and video; only Sections repaint across tone. Our site is light. Searching Scenes in our own words returns abstract objects and no room; searching Backgrounds returns abstract renders and no real interior, and B3-L5 plus principle 6 already forbade a stock room. Compositions are out of scope because B3-L7 freezes layout.

**Three picks, one recommendation, awaiting Kaushik.** PICK 1 `cards-almanac` (quiet scroll-pinned stack, each photograph gets the whole frame and then holds still). PICK 2 `carousel-spotlight` (the only light-toned carousel, and it snaps to rest rather than drifting). PICK 3 `shoal` (a gradient whose subject is caustics — light on water, which is literally what a swimming-pool ceiling lives under; light tone, subtle, one fragment shader). **Recommended: Pick 1**, because it is the only one that fixes something measurably weak: `ProofStrip` renders 15 buildings as text in a three-column list while 241 real project photographs sit unused in `public/projects/`.

**`mirror-hall` was rejected on purpose.** It is the most seductive thing in the library and the first item on Kaushik's screenshot. It is WebGL, near-black, and it lays a water ripple over the artwork. A ceiling read through a ripple is a ceiling a buyer cannot judge.

**Next step.** Kaushik picks one. Then P-3b: `getlayers_materialize` it, translate into our server-component + Tailwind-4 token stack, run the `apple-design` / `emil-design-eng` / `review-animations` gate (which can still cut it), prove reduced motion in both languages at 375 and 1280, and measure Lighthouse before and after because this adds the first JS animation dependency the site has carried.


## 02-09-2026 — P-3b home page motion, `cards-almanac` ✅

**Built.** The home page's proof strip stopped being a three-column list of 26 building names and became six real rooms that pin and pile as you scroll. `getlayers_materialize` on `cards-almanac`, translated into our stack: `ProofStrip` (server) renders the six cards and hands them to `ProofStack` (client) as children, so no project data crosses the boundary and the whole stack is in the HTML a crawler reads. `content/proof-stack.json` carries the six curated rows with per-row provenance and reason; `lib/proof-stack.ts` resolves names and cities from `projects.json`, never from the curated file, and drops a row whose slug no longer exists rather than outliving its project.

**The contract was obeyed, and it is worth naming.** `cards-almanac` marks `motion` and `composition` preserve, `skin` mutable: "the per-card sticky offset and DOM order ARE the mechanic... leave the constants." All ten CONFIG values ship verbatim. Everything we changed is skin, in `globals.css`. The one intentional departure is the card's interior: Kaushik chose `ProjectCard`'s face (photograph full-bleed, text over the scrim) over the asset's two-column dispatch layout, which is also what the P-3a audit promised him — "it gives each photograph the whole frame".

**Photographs, and the constraint Kaushik decided.** He asked mid-slice whether the `data/4k` masters could be used. Only 2 of the 8 turned out to be usable: six were already on the home page (the hero poster and five branch tiles), and `BranchTiles` renders directly above this section. He chose **HD where it is also new**, so De Schelp and Endemol ship as 2400px 3:2 derivatives and the other four take a frame their own project owns that is not already a branch tile. Both masters were identified by a signature over all 283 scraped assets with WordPress size variants collapsed, then read by eye: separation 1.22x and 1.37x over the next distinct photograph. Endemol gains most — its web frame is only 700px wide. Masters stay gitignored. The four soft cards are logged against X-2.

**Green checks.** `pnpm verify` exit 0 (lint, typecheck, 40+ tests, build). New `lib/proof-stack.test.ts`, 7 tests, including the one this section exists to protect: no card's `source_asset` may match a branch tile's. Measured on the rendered DOM: contrast 0 failures on every text node at 375 and 1280 in both languages; `scrollWidth == clientWidth` with no tolerance; 14/14 images complete; pins step a flat 34px; buried scale runs 1 → 0.825 across six cards; under `prefers-reduced-motion` 0 cards carry a transform or filter and every caption sits at opacity 1. `p3b_tools/stack_probe.py`, 8 combinations, no failures.

**Found and fixed beyond the slice.** (1) The pile centred on the full viewport, so at full depth `liftPx` tucked the top card 1px under the 65px sticky header and the earliest rooms lost their peek; it now centres in the space the header leaves, measured at layout time rather than hardcoded. (2) `overflow2.js` reported six false overflow failures on the home page — `getBoundingClientRect` returns the unclipped box of a `scale(1.12)` cover that `.proof-link` crops — and now skips descendants contained by a clipping ancestor (lesson L31). (3) `getProofItems` and `getProofSourceCount` went unreferenced and were deleted rather than left as exports.

**Owed, and not quietly dropped.** `/review-animations` is marked user-invocation-only and cannot be called from a tool; two of Gate 3's three skills ran (`apple-design`, `emil-design-eng`). The Lighthouse number that opens or closes P-4 has not been taken, because it belongs with the deploy and P-3b is pushed but not deployed.

**Raised by Kaushik at the end of the session.** The hero. Screenshot at `02092026_landing_page/bugs/image.png`. Measured on that real rendering: the poster is a bright photograph (L=180, ceiling L=189) and the page shows it at L=105, with the two thirds of the frame carrying no text dimmed exactly as hard as the third that does (102.5 vs 110). The scrim value is not wrong; applying it across the full width is. Known issue #15. New work — needs its own Gate 1.

**Next step.** Kaushik's call between deploying P-3b for the P-4 number, and opening a hero slice.


## 02-09-2026 — P-5 hero: the GetLayers Scene `lens-refraction` ✅ (deployed)

**How this slice started.** Kaushik asked what the P-3a lens said about the landing page, with a screenshot in
`02092026_landing_page/bugs/`. Measured on that real rendering rather than a headless capture: the poster is a bright
photograph (mean luminance 180/255, its ceiling 189) shown at **105**, with the two thirds of the frame carrying no
text dimmed as hard as the third that does. Known issue #15. I proposed a directional scrim, and when he asked
whether that came from GetLayers or from me I said plainly that it came from me. He asked for a proper audit, so
one was run: [`getlayers_hero_audit.md`](../02092026_landing_page/getlayers_hero_audit.md).

**What the audit found.** Three hero compositions from three unrelated projects — `lumora-hero`, `stackside-hero`,
`noema-hero` — independently state the same rule in their own notes: content goes to the edges, the middle of the
image is left alone. Our hero did the opposite. **Kaushik then found what my own sweep had missed**: `lens-refraction`,
the only Scene of 114 whose subject is an interior. I had ruled Scenes out as a category at P-3a because I searched
for "a real architectural room" and that asset's text is about a lens. The audit records the miss.

**Built, at Kaushik's explicit choice of "straight away" over a gated prototype.** Back plane Ooghduyne, so the
Dutch subline about a pool still matches the picture; floating card RMR Moergestel, a high-gloss stretch ceiling over
an upholstered stretched wall. Interpolis was built first and dropped on sight — all three of its frames are the
same "Zeehuis" signage wall and in the lens the lettering reads as another company's sign.

**Everything the asset shipped without was added.** No `prefers-reduced-motion` at all, so the scene now never
starts and the poster is the hero (L6's choice for the video). `pointermove` and no touch handling, so with no fine
pointer it does not mount rather than sitting motionless. three.js from unpkg and the mesh from
raw.githubusercontent.com, both now ours; the mesh was de-DRACO'd at build time, trading a 279 KB wasm decoder plus
a 57 KB wrapper for 143 KB of geometry that gzips to 57.

**Two fixes from Kaushik's own review, both real.** "Empty background and sharp corners" — the scene's back plane is
an island sized for a full-screen canvas, and our hero is a wide short band, so it now covers the frame, oversized
1.12x against its own parallax drift and re-measured on resize. And "the lens on the smaller image is not working,
instead reading from the image beneath" — I had made the card `transparent: true` for rounded corners, and three
builds the transmission target from opaque objects only, so the glass refracted straight past it. Corners are cut
with `discard` now.

**Measured.** Hero contrast over the rendered scene, sampled under the GLYPHS: every run **6.72:1 to 10.48:1** at
1280 and 1440 against 4.5 (3.0 for the display). An earlier reading of 1.77:1 was my probe's fault and not the
page's — the eyebrow and caption are block `<p>`s 1184px wide, and it sampled the bright card on the right where no
text sits. That is L31 for the third time in one day, now also logged as the reason `hero_contrast_lens.py` measures
Range rectangles. Gates proven in **bytes**, not flags: 648 KB on desktop, under 1 KB in every gated case.

**Deployed, and P-4 closed.** Lighthouse on the live host, warm: **mobile 94, desktop 88, accessibility 100 both**.
P-4's condition was <90 at 375, so it is not triggered — the scene is gated off touch entirely. Deferring the import
to the first pointer move (the asset's own "the lens follows the pointer, and that IS the interaction") took desktop
TBT from **290 ms to 150 ms**. The host is noisy: mobile read 98, then 86, then 94 across three runs, and the 86 was
a cold machine straight after a deploy. TBT is the figure to trust.

## Motion review — 02-09-2026 (`37eab4c`), approved by Kaushik

**The owed `/review-animations`, run over every animated surface rather than only the pile and the hero.** 16
findings, 4 of them blocking. All four are fixed, pushed, and measured on the running app.

**What blocked, and why each one was real.** The quiz progress bar animated `width` — the only layout-property
animation in the codebase, costing layout + paint + composite on every frame of its 320ms; it is `scaleX` on a
full-width bar now, and the computed `transitionProperty` reads `transform` alone. The branch tiles' hover zoom was
ungated, so a tap on a phone left the photograph zoomed until the visitor tapped elsewhere — `ProjectCard` already
carried the correct `(hover:hover) and (pointer:fine)` gate and `BranchTiles` simply had not been given it; exactly
one `1.03` scale rule now exists in the built CSS and it sits inside the gate. The nav dropdown opened at 320ms,
over the 300ms UI ceiling and outside the 150-250ms band a dropdown belongs in, so it is `--dur-menu` (220ms) with
the deliberate 180ms exit intact. And the proof pile wrote `filter: brightness()` inline on six card-sized layers
every frame while pinning a standing filter layer through `will-change` — compositing black at the same opacity is
the identical multiplication with nothing to recompute.

**The GetLayers contract held.** `CONFIG` is untouched: `dimStep` is still 0.02, only how it is painted changed.
`stack_probe.py` was updated in the same commit so its reduced-motion assertion keeps its teeth — it reads the
overlay's opacity instead of the card's filter, and now also fails if the dim goes missing under motion rather than
passing vacuously.

**Measured.** `pnpm verify` exit 0. `stack_probe.py` **PASS 8/8** (2 widths x 2 languages x motion/reduced). Quiz bar
`matrix(0.142857,0,0,1,0,0)`, `transitionProperty: transform`, 0.32s. Nav 0.22s open / 0.18s shut, origin top-left.

**Deliberately not applied — 12 findings, logged.** The largest is that the blanket `prefers-reduced-motion` rule in
`globals.css` sets `transition-duration: 0.01ms !important` on `*`, which deletes motion rather than reducing it;
that is why `.proof-stack` and `.nav-panel` each had to write their way back out of it. Also open: symmetric
`.press` timing, the nav hover-swap replaying a full materialize, a stray built-in `ease` on the proof captions
against a custom curve on the same element, a 100ms stagger gap where the band is 30-80ms, `BranchTiles`'
`hover:shadow-lg` repainting the card, `HeroLens` fading up on a half-built scene, `LanguageToggle`'s undefined
`foreground`/`background` tokens making its hover transition a no-op, and the dead `--ease-in-out`.

**Next step.** S-6 go-live, which is blocked on Michael: the price gate and his copy sign-off.

## 22-09-2026 — Batch 4 Gate 1: the SEO proof document for Michael ✅ (plan written, awaiting lock)

**Why this batch exists.** Michael rejected the growth-partner proposal on 21-09-2026. He did not reject Kaushik,
he rejected a black box: he will not commit to something he cannot take apart and check. He agreed instead to one
small job, made conditional on SEO results he defines up front and verifies with his own hands afterwards. The
document batch 4 produces is the prerequisite for that decision.

**Done this session.** Full probe before the first question (Execution Speed rule 3), a nine-round interview,
`decisions_log_b4_2pager.md` + part 2, `slicing_plan.md` with B4-0 to B4-6, 27 locked defaults, a decision-to-slice
coverage table and a stated risk list. Pointer sync: `project_state.md` rewritten and its displaced block archived
to part 2 the same session (principle 15), backlog X-7 added, `CLAUDE.md` pointers updated. No code, by design.

**The two findings that reshaped the plan.**

1. **Two things Kaushik told Michael were done are not on disk.** The Dutch and English keyword study (46:21) and
   the top-three competitor benchmark (31:44). `research_raw/` is the SEO *technique* case-study research, not a
   keyword study, and every comparison we hold is against spandesign.nl, which is Michael's own old site. His
   sharpest question on the call, "what are the best performing websites?", has no answer in this repo. Batch 4
   does that work for real. B4-L21: date everything honestly, never imply it predates the build, do not volunteer
   the overstatement.
2. **DataForSEO is not just a volume source.** Scoped as one, it turns out **Labs** returns SERP competitors,
   their ranked keywords and the keyword gap, which answers "who is winning" far better than the Apify SERP
   scrape originally planned; **On-Page** audits any domain, so the head-to-head needs no crawler of ours; and
   **Backlinks** measures the one dimension this project has never looked at. Apify is demoted to a fallback.

**The governing decision.** Confession first, Kaushik's instruction mid-session. Both documents name every
negative before any positive claim, and every "but" runs negative then positive. And they contain **no money at
all**: no fee, no investment, no deliverable pricing. The self-disclosure list is eight substantive items Michael
has not found yet, led by the fact that the site is invisible to Google today and that he was right that we had
never measured against a competitor.

**New credentials, root `.env.local`, gitignored.** `OPENAI_KEY`, `GEMINI_KEY`, `DATAFORSEO_USER`,
`DATAFORSRO_API_PASS`. **That last name is a typo, missing the E.** Found in the probe, reported to Kaushik, not
silently edited; renaming it is the first action of B4-0 so no tool enshrines the misspelling.

**Not done, honestly.** Nothing is built or measured. The plan is unlocked. `spandesign.pro`, Michael's second
live domain, is out of scope and sits in the backlog as X-7. Known issue #15 is untouched and still blocks S-6.

**Next step.** Kaushik locks the plan, then B4-0: Gate 2 only. Rename the key, install the DataForSEO Python
client under `directives/checkpoints/b4_tools/`, prove all four API families with real calls returning real data
(L14: the tool doing its job, never `--version`), verify the OpenAI and Gemini keys with real completions, write
the spend ledger against the USD 50 cap, build `.claude/skills/dataforseo-seo/`. Stop rule: if a family will not
answer, re-plan rather than substituting Apify silently.

## 22-09-2026 — B4-1 keyword research and sector validation ✅ (approved by Kaushik, commit `6c11b65`)

**Built.** `directives/checkpoints/b4_tools/` gained the research pipeline: `seeds.py` (32 Dutch seeds
over two rounds plus the sector, product, consumer and noise vocabularies and the verdict bands, as data
that makes no network call), `en_terms.py` (57 English terms supplied by us), `harvest.py` (Labs
`keyword_suggestions` + `related_keywords`, caching and resumable), `measure_ads.py` (a dated Google Ads
volume for every harvested term, pricing only what is unpriced), `analyse.py` and `report.py` (both free
and deterministic). 68 cached responses under `raw/` and `raw_ads/` are committed as the evidence.
Output: [`22092026_2pager/keyword_research.md`](../22092026_2pager/keyword_research.md) (240 lines) and
[`.json`](../22092026_2pager/keyword_research.json). Detail in
[`b4_1_keyword_research_checkpoint.md`](b4_1_keyword_research_checkpoint.md).

**Green.** USD 1.3458 measured and USD 0.0000 estimated over 72 calls, of the USD 6.00 slice cap, with the
cap tested by behaviour (USD 5.00 refused, USD 1.00 allowed). Report regenerates byte-identical from cache
for nothing. All 9 `.env.local` values checked against all 88 staged files: no leaks. Copy lint clean:
zero em dashes, zero banned words. Both-languages check is n/a this slice, and the reason is that nothing
in `app/` changed.

**What it found.** Four of the six queries locked at P-1 have no measurable volume, which makes every
before/after number in `p2_before_after.md` a measurement against queries nobody types. Two of six sectors
carry real demand (offices 840/mo, hotels and restaurants 250/mo); the other four are thin. The biggest
Dutch demand is `akoestische panelen` at 22,200/mo, a product SPANdesign makes and the site barely names.
Only 2% of Dutch ceiling demand carries a sector word and 3,530/mo of it is consumer.

**Lessons L38 and L39**, both folded into the `dataforseo-seo` skill the same session: a rejected request
must never be cached as "no demand" (40 malformed English calls nearly published a false market finding),
and an absence measured through one seed vocabulary is a fact about the vocabulary, not the market.

**Next step.** B4-2, competitor benchmark. The SERP picks the top three off the re-derived query set in
`keyword_research.json` under `target_query_set`, not off the dead P-1 six. Expect acoustic-panel
suppliers rather than stretch-ceiling ones, and expect Plameco to appear. Budget left: USD 48.39 of USD 50.
