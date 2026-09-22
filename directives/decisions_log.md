# Decisions Log — spandesign-site

> Intent-locks and Q&A answers, newest first, under dated headings. Batch-specific interviews live in `directives/DDMMYYYY_<feature>/decisions_log_<batch>.md` — for the website that is [`01092026_spandesign_site/decisions_log_b2_website.md`](01092026_spandesign_site/decisions_log_b2_website.md) (the 16 questions behind L1–L16). This file holds session intent-locks and cross-cutting decisions. When it crosses 300 lines, move the older tranche to `decisions_log_part_2.md` and link it from this header. **Split done 22-09-2026:** the 01-09-2026 website tranche (S-0 through S-5) now lives in [`decisions_log_part_2.md`](decisions_log_part_2.md).

<!-- Newest entries go directly below this line -->

## 22-09-2026 — B4-2 intent lock (competitor benchmark, the SERP picks)

**Slice.** Let DataForSEO Labs `serp_competitors` name the domains that actually rank for B4-1's
re-derived Dutch query set, take the top three exactly as returned, then measure those three plus
both of our sites on one head-to-head table: technical crawl, Lighthouse, schema, content depth,
backlinks and domain authority. Output `competitor_benchmark.md` + `.json`.
**Not in this slice.** No remediation (B4-4). No AI-assistant re-measure (B4-3). No copy changes.

**Four questions, one round. All four defaults taken.**

| # | Question | Answer | Why |
|---|---|---|---|
| B4-Q40 | Which queries feed the competitor pick | **All 22 Dutch terms** in `target_query_set` (`nl_head` 10 + `nl_sector` 12), unfiltered | B4-L4: the SERP picks, not us. Dropping the consumer and price terms would be our judgment overriding the data. English is excluded because Labs holds no English keyword database for NL (L38), not because we chose to drop it |
| B4-Q41 | Which of our sites goes in the table | **Both.** `spandesign.nl` live and crawlable, plus the Fly preview via `custom_robots_txt` | Michael's decision is about the new site, so the new site has to be in the table. Backlinks on a `fly.dev` subdomain is meaningless and the row says "not comparable" rather than printing a number |
| B4-Q42 | Crawl depth per domain | **50 pages** | Enough to reach a real competitor's template variety. Every cell is labelled "first 50 pages crawled", never "the site" (L1) |
| B4-Q43 | B4-2 slice cap | **USD 8.00**, added to `SLICE_CAPS_USD` | Estimated real spend is under USD 3. The gap is headroom so a pessimistic reservation refuses a runaway loop without refusing honest work. USD 48.39 of the USD 50 batch cap remained at lock |

**Standing constraint carried in.** The four P-1 queries with no measurable volume are dead for this
purpose and are not used to pick anyone. B4-1 predicts an acoustic-panel competitor rather than a
stretch-ceiling one, and predicts Plameco. Neither prediction may influence the selection: whatever
`serp_competitors` returns is what the table lists, including a consumer player we would rather not name.

## 22-09-2026 — B4-1 intent lock (keyword research and sector validation)

**Slice.** Measure real Dutch and English search demand across the 4 products and 6 sectors using Labs
`keyword_suggestions` and `related_keywords` plus a Google Ads volume pass, then write `keyword_research.md`
and `keyword_research.json` where every number names its endpoint and its pull date. Give each of the six
sectors a demand verdict against a stated threshold. Re-derive the target query set and state the delta from
the six queries locked at P-1, including the case where the data confirms them.

**Not in scope:** competitor discovery or the head-to-head (B4-2), re-measuring our own pages or the three
assistants (B4-3), any remediation (B4-4), any document prose (B4-5), any change to `app/`.

**Visible end-state:** a markdown table per sector with a summed volume and a verdict, a target query set with
the P-1 delta marked, and a ledger total for the slice.

**Four questions, one round, every default taken.**

| # | Question | Answer | Why it matters |
|---|---|---|---|
| B4-A40 | B4-1's share of the USD 50 | **USD 6.00, enforced in `ledger.py` `SLICE_CAPS_USD`** | Room for 10 seeds across two Labs endpoints in two languages plus a volume pass on the shortlist, with headroom for one re-run. Leaves roughly USD 43.70 for B4-2 to B4-4 and the go-live re-measure that B4-L24 reserves credit for |
| B4-A41 | Which markets do we measure English volumes in | **Netherlands and Belgium, English. Not UK, not Germany, not US** | It matches who actually buys: Dutch and Flemish companies, some of whom search in English. Measuring UK or US demand would produce larger numbers that describe buyers a Tilburg installer does not serve, and B4-L20 will not carry a flattering number that is not about this market |
| B4-A42 | What threshold makes a sector's demand "real" | **Three named bands: ≥100/mo real, 10–99 thin, <10 none.** The band and the number both print in the verdict table | B4-L18 asks for a verdict, not raw data. A forgiving threshold would let every sector pass, which would defeat the one thing sector validation exists to do — the plan's own risk list says the validation may embarrass the build, and that is the point |
| B4-A43 | How wide is the seed set | **10 seeds: the 4 products and the 6 sectors, each its own seed, both Labs endpoints, NL and EN** | L1: a sector's demand number must be a count over the exact terms that describe it, never a sample generalised upward. Seeding only the four products and inferring sectors from them is exactly that banned move |

**Carried from B4-0, not re-decided:** `keyword_ideas` is banned for this slice and `keyword_suggestions` plus
`related_keywords` replace it; the first ten rows of any set are eyeballed before a query set is built on them;
`spanplafond zwembad`'s null volume is confirmed or refuted early, and if it holds it is disclosed first, not last.

## 22-09-2026 — Batch 4 slicing plan LOCKED; B4-0 intent lock (Gate 2)

**Gate 1 signed off.** Kaushik: "Lock the slicing plan, then run B4-0." [`22092026_2pager/slicing_plan.md`](22092026_2pager/slicing_plan.md)
is locked as written: slices B4-0 to B4-6, locked defaults B4-L1 to B4-L27, `spandesign.pro` deferred to backlog
X-7. S-6 stays ⏳ and still blocked on Michael. No re-planning of batch 4 without a new Gate 1.

**B4-0 slice.** Gate 2 only: make the four DataForSEO API families, the OpenAI key and the Gemini key provably
work from this repo, under a spend ledger, and leave behind a skill that does not have to be rebuilt for the next
client. **Not in scope:** any keyword research, any competitor list, any audit number, any document text, any
change to `app/`. Those are B4-1 onward. **Visible end-state:** one printed real result per API family, a real
completion from each of the two models, and a ledger file with a per-call cost row and a running total.

**Four questions, one round, every default taken.**

| # | Question | Answer | Why it matters |
|---|---|---|---|
| B4-A36 | Where does the DataForSEO skill live, given B4-L25 says reuse across clients | **Global, symlinked into the repo.** Built at `~/.claude/skills/dataforseo-seo/`, symlinked into `.claude/skills/`, indexed in `file_map.md` | A repo-local skill is not reusable across clients, which is the whole of B4-L25. The symlink is the cost, and a fresh clone not resolving it is a known, accepted limit |
| B4-A37 | B4-0's share of the USD 50 | **USD 2.00, enforced in code.** The ledger refuses a call that would cross it | B4-L24 caps the batch, not the slice. An uncapped proving slice is exactly how a per-request API eats a budget before the research starts |
| B4-A38 | On-Page depth | **Instant pages AND one real task-based crawl**, polled to completion | B4-0 is the structural-surprise slice by the plan's own order logic. The async task-and-poll path is what B4-2 depends on, so proving only the easy live call would leave the risk sitting exactly where the plan says not to leave it |
| B4-A39 | Ledger scope | **Every paid API, one ledger.** DataForSEO cost read from the response as measured; OpenAI, Gemini and Anthropic derived from token counts against published rates and labelled estimated | B4-3 runs three assistants over a full query set. That is real money, and a ledger blind to it would report a false total. Measured and estimated are never mixed in one column (L1 honesty) |

**Carried from the plan, not re-decided:** the typo rename `DATAFORSRO_API_PASS` to `DATAFORSEO_API_PASS`; the venv
under `directives/checkpoints/b4_tools/`; the stop rule (a family that will not answer stops the batch for a
re-plan, and Apify is never substituted silently).

**B4-0 CLOSED the same day.** Kaushik verified the DataForSEO account; `prove_dataforseo.py` then passed
all five families in one run, exit 0. Spend USD 0.2675 of the USD 2.00 slice cap. Four traps were hit and all
four are now in the `dataforseo-seo` skill and in lessons L34 (amended), L36 and L37: 40104 keeps firing
intermittently for minutes after verification because the flag propagates node by node; `dataforseo-client`
2.1.7 types `onpage_score` as `int` while the API returns a float, so it cannot parse a real `on_page/summary`;
`pages_crawled` is an always-null decoy at the top level with the real value under `crawl_status`; and Labs
`keyword_ideas` returns ad-group neighbours rather than seed variants, which on a `spanplafond` seed produced a
DIY chain's catalogue.

**Two findings that change B4-1 rather than the tooling.** `spanplafond` is 6600/mo and `akoestisch plafond`
1600/mo, both real demand. But **`spanplafond zwembad`, one of the six queries locked at P-1, returned a null
volume** - B4-1 confirms or refutes it first, and if it holds, B4-L20 puts it in the document early rather than
late. Separately, spandesign.nl already carries 38 referring domains and domain rank 100 from 2023, which is an
asset on the OLD site and an argument for the 301 map.

**Housekeeping done in this slice, unprompted (principle 15).** `decisions_log.md` had reached 344 lines, over the
300-line hard cap. The contiguous 01-09-2026 tranche (S-0 through S-5) moved whole and unedited to
[`decisions_log_part_2.md`](decisions_log_part_2.md). Part 1 is now 197 lines plus this entry.

## 02-09-2026 — P-2 intent lock (the four fixable gaps, plus the pricing answers)

**Slice.** Fix what P-1 measured, give the six query pages a question-led opening and a real FAQ block with FAQPage schema, and produce the pricing and lead-time answers as a sheet Michael signs. **Not in scope:** publishing any price before he signs it, the GetLayers motion (P-3), the DNS switch.

**P-1's headline finding was corrected before this lock, and it shrank the slice.** "LCP over 2.5 s on 7 of 7 page types" was a localhost artefact; on the fly.dev host every page type is 2041 to 2511 ms and only the project page is over, by 11 ms. See lesson L28. So P-2's technical half is two small fixes, not a performance project.

| Q | Question | Answer |
|---|---|---|
| P2-1 | With the technical half now small, what does the slice hold? | **Fold the pricing work in.** The FAQ blocks and the answers that belong in them are the same work, so splitting them would write the copy twice |
| P2-2 | How far does the research go, when nothing unvetted is published? | **Reuse ours, scrape for context, sheet for Michael.** The meeting bands and `spandesign_facts.md` from `25_AI_company/01_AI_company_01` are the base; Dutch competitors are read for context only; the Hormozi hat turns it into a question sheet with a recommended answer per question |
| P2-3 | Does Michael's own 20k floor go on the site? | **A band, after he confirms the wording.** Traceable to the meeting, published only once he approves the sentence. So P-2 writes the sentence and the sheet; it does not ship the number |

**What the other repo already holds, found during this lock rather than assumed.** `25_AI_company/01_AI_company_01/directives/roles/` has all 8 role dossiers researched and cited, Hormozi included. `directives/01092026_span_design_prio1_2/offer/` holds a finished grand slam offer batch built from `spandesign_facts.md`, with a EUR 20.000 floor locked for the flyer and Michael's own bands quoted from the meeting at 12:33: good orders 100k to 250k, a large part 20k to 50k, a few under 10k. So the price is not an unknown, it is an unconfirmed-for-web known. Lead time, quote turnaround and slots per month are listed there as genuinely not known.

**Defaults taken without asking:**
- **The FAQ blocks are built from the 11 existing source-backed FAQ items**, selected per page, not newly invented. New questions are only added where a source supports the answer.
- **The price band is written into the copy as a gated string** that renders nothing until Michael's answer arrives, so shipping it later is a content change and not a code change.
- **Competitor pages are read for context only** and never quoted, never priced into our copy. A scraped number is a competitor's number.
- **`seo_audit.py --label after` is the gate**, and no row may regress.

**Locked by Kaushik 02-09-2026.**


## 02-09-2026 — P-1 intent lock (SEO/AEO audit, measured proof, no site changes)

**Slice.** Measure the site as built and publish a ranked gap list with a number on every row, plus the same measurements on the live spandesign.nl so Michael has a real before and after. **Not in scope:** any change to the site, any fix, any copy. Those are P-2.

| Q | Question | Answer |
|---|---|---|
| P1-1 | No Anthropic key on the machine, and B-0's Scrapegraph script imports a `dream100` folder that was never copied into this repo, so it cannot run | **The key is in the repo-root `.env.local`** (`ANTHROPIC_KEY`, gitignored by `.gitignore:18`, untracked, confirmed). So both halves ship: the extractability probe that needs no key, and a real Claude read of our pages and the old site's |
| P1-2 | The old spandesign.nl is live and serving 200. Measure it too? | **Yes**, the six pages our six queries target. Without it the report compares us to a standard rather than to what Michael has today, and the go-live decision has no number |
| P1-3 | Which six queries define success | **Pool, office, school, hotel.** `spanplafond zwembad`, `akoestisch plafond kantoor`, `akoestisch plafond school`, `spanplafond hotel`, `stretch ceiling swimming pool`, `acoustic ceiling office`. Both languages, four branches, and every one has real projects behind it in the grid |
| P1-4 | S-5's two probes already pass. Re-run or rebuild? | **Re-run as is.** Their output becomes rows in the report. New code is only what is missing: Lighthouse, schema required-field checks, the AI-crawler fetch, and the AEO probe |

**Deviation from B3-L4, flagged rather than taken quietly.** The locked default named Scrapegraph-ai as the AEO tool. P-1 calls the Anthropic API directly over stdlib `urllib` instead. Scrapegraph-ai 2.2.2 needs Python 3.12 and pulls the whole LangChain tree to do what one HTTPS POST does here, and the thing being measured is our own HTML, which we already fetch. The mechanism B3-L4 bought (a real model reading a real page and being scored) is unchanged. Apify stays unused, as locked.

**Defaults taken without asking:**
- **Performance is measured on production builds only.** A `next dev` server is slow by construction, so a Lighthouse performance score from it would be a fiction. Local production build with `SITE_INDEXABLE=true` for the SEO and accessibility audits (the fly.dev preview is `noindex` by design and would fail the SEO audit on purpose), plus the live Fly host and the live old site for performance over a real network.
- **Seven page types, not a sample** (L1): home, product, branch, project detail, references grid, FAQ, contact. Both languages where the check is language-sensitive.
- **The audit reports what it measures, including our own failures.** A red row against our own S-5 work is the point of the slice.

**Locked by Kaushik 02-09-2026.**


## 02-09-2026 — S-5 closed on Kaushik's approval; batch 3 Gate 1 interview

**S-5.** Kaushik approved the site as served on https://spandesign-site.fly.dev ("I approve what we have on fly today so you may close S-5"). `pnpm verify` exit 0, committed `0d39b3c`, pushed. That approval is S-5's Step 4.

**Batch 3.** New directive [`02092026_landing_page/02092026_landing_page.md`](02092026_landing_page/02092026_landing_page.md): (1) SEO/AEO audit with measured proof, fix the gaps, deploy; (2) home page motion built with GetLayers. One-round interview and the locked defaults B3-L1 to B3-L8 live in [`02092026_landing_page/decisions_log_landing_page.md`](02092026_landing_page/decisions_log_landing_page.md); the plan is [`02092026_landing_page/slicing_plan.md`](02092026_landing_page/slicing_plan.md), **locked by Kaushik the same day** (P-0 ✅, P-1 to P-3 active, P-4 conditional). Headline decisions: GetLayers admitted with the Apple review as the anti-clutter gate (amends L7); motion budget "whatever GetLayers gives", Lighthouse measured after with a conditional tuning slice; proof is a measured before/after with no paid calls.

## 02-09-2026 — P-3a intent lock (GetLayers Gate 2 + library audit)

**Slice.** Gate 2 (Kaushik installs the GetLayers plugin and signs in; verified by `getlayers_start` answering), then the B3-L9 library audit under the `apple-design` hat, ending in **three picks with the reason each survived and one recommendation**. **Not in scope:** any motion code, any change to `app/`, any deploy. The build is P-3b, a separate session with its own verify.

**Probe findings that changed the slice, all measured before the questions.**

- GetLayers is **not installed**; `~/.claude/plugins` holds only the official marketplace. Install route resolved from the registry, not from `image.png`: `textura-agency/getlayers-plugin` returns 200, its `.claude-plugin/marketplace.json` names the plugin `getlayers@getlayers`, and `plugin.json` registers a **remote** MCP at `https://mcp.getlayers.ai/mcp`. The sign-in is a browser flow, so Gate 2 is Kaushik's action and nothing else in the slice can start without it (L8, L14).
- **The library is 5 to 100x bigger than the screenshot implied.** Read off each catalogue's own `ItemList` on getlayers.ai: Templates **42**, 3D Scenes **114**, Sections **10**, Backgrounds **78**, Gradients **1088**. The plan's phrase "walk all five catalogues" is only literally possible for Sections and Templates. Every catalogue's public page lists just its first 24, so the counts came from `numberOfItems`, not from counting cards (L1).
- The public pages carry names, tags and thumbnails but **not the judgement material** (descriptions, compositions, `recomposeOptions`, previews), which is why the audit needs the MCP rather than a scrape.
- Preliminary read from public data, explicitly not the deliverable: **Sections is the only catalogue whose items hold photographs** (Mirror Hall, Slider Slipstream, Carousel Spotlight, Showcase Equator are slider / draggable / scroll-driven card walls). The other three are abstract art and fluid renders, which is the material this site does not sell.

| Q | Question | Answer (verbatim option) | Encoded as |
|---|---|---|---|
| P3-1 | GetLayers needs two `/plugin` commands and a browser sign-in only Kaushik can run | "You run them now (Recommended)" | Gate 2 stands as the first action. No fallback scrape, no hand-built substitute. Slice waits on `getlayers_start` answering |
| P3-2 | P-3 as locked is audit + pick + build + review + Lighthouse + deploy, more than one session | "Split: P-3a audit, P-3b build (Recommended)" | **B3-L10**: P-3 splits into P-3a (this session, ends at the three picks) and P-3b (the build). Tracker gains one row. Everything else in P-3's detail block is unchanged and carries to P-3b |
| P3-3 | 1088 gradients and 114 scenes cannot honestly be walked one by one | "Exhaustive on Sections + Templates, searched elsewhere (Recommended)" | **B3-L11**: all 10 Sections and all 42 Templates read individually; Scenes, Backgrounds and Gradients reached with `getlayers_search` in our own words plus a spread sample. The report states exactly what was looked at and what was not (L1, L17) |

**Unchanged and not re-litigated:** B3-L7 (core design frozen, motion is the only variable), B3-L6 (the remote MCP receives public site code only, never `.env.local`, lead data or `context/`), B3-L5 (hero stays Kaushik's real footage, no stock GetLayers video background), and the B3-L9 test every candidate must pass: **does it make a photograph of a real room read better, or does it only decorate?**

**Locked by Kaushik 02-09-2026.**

## 02-09-2026 — P-3a closed: the GetLayers pick

**Gate 2 passed on behaviour**, not on a status line: `getlayers_start` returned its guide, its five modes and its `revealChoreography` document. The route is mode 5, "add motion to an existing project", whose own first rule (read their code first) was already satisfied.

**Audit delivered** to the B3-L11 breadth: all 21 Sections and all 42 Templates read individually via `getlayers_explore`; Scenes, Backgrounds and Gradients reached by `getlayers_search` in our own words. Written up in [`02092026_landing_page/getlayers_library_audit.md`](02092026_landing_page/getlayers_library_audit.md).

**Two catalogue numbers I had reported were wrong** and the MCP corrected them: Sections is **21** not 10, Gradients is **98** not 1088. Lesson L30.

**Three of five catalogues fell to GetLayers' own hard rule rather than to taste.** `tone` never mixes for Scenes and Backgrounds because their contrast is baked into shader constants and video; our site is light. Compositions are out of scope under B3-L7.

| Q | Question | Answer (verbatim option) | Encoded as |
|---|---|---|---|
| P3-4 | Which of the three picks do we build in P-3b? | "cards-almanac (Recommended)" | **B3-L12**: P-3b builds `cards-almanac` and nothing else from the audit. It replaces `ProofStrip`'s three-column list of 15 building names with the real project photographs, pinned and piling on scroll, each settling flat over the last. `carousel-spotlight` and `shoal` are not built |

**Why this pick, in one line, so P-3b does not drift from it:** it is the only candidate that fixes something measurably weak — the home page's trust argument is currently typed out as text while 241 real project photographs sit unused in `public/projects/`.

**Still binding on P-3b:** B3-L7 (tokens, two-blue rule, 0.65 scrim, type, section order and every word of copy unchanged), the `apple-design` + `emil-design-eng` + `review-animations` gate which can still cut the proposal, `prefers-reduced-motion` static, both languages at 375 and 1280, and Lighthouse before and after because this adds the first JS animation dependency the site has carried.

**Locked by Kaushik 02-09-2026.**

## 02-09-2026 — P-3b intent lock (batch 3, home page motion)

**Slice:** `ProofStrip` stops being a three-column list of 26 building names and becomes a pinned, piling
column of real project photographs, built from the GetLayers Section `cards-almanac` (chosen at P-3a, B3-L12).

**Not in this slice:** tokens, type, copy, section order, every other home section, the references page,
`carousel-spotlight`, `shoal`. B3-L7 holds: motion is the only variable.

**Gate 2 (this slice):** passed. `getlayers_start` returned its guide and `catalogHealth`; `getlayers_browse`
returned the `cards-almanac` card (light tone, luxe/calm, `role: cards`, tags sticky-stack/scroll/editorial).

**Questions asked in one round, all three answered with the recommendation:**

1. **Q P-3b.1 — How many projects pile, and which?** → **6, one per branch.** One project each for zwembad,
   kantoor, school, zorg, hotel-horeca, museum-cultuur, picked by photo count inside each branch. Reason: six
   screens shows the whole range, which is the home page's second job ("find work like theirs in two clicks"),
   and every card gets a cover from a project that actually has photographs. Rejected: 8 photo-richest (four of
   eight land in one branch), all 26 (26 screens of scroll stops reading as a gesture).
2. **Q P-3b.2 — What does the card carry, is it clickable?** → **the same face as `ProjectCard`.** Photograph
   full-bleed, name + city + "Branch · Product" over the existing `.photo-scrim`, whole card links to the
   project page. Reason: the home page and the references grid then speak one language, and it reuses S-3's
   card rather than forking a second one (principle 1).
3. **Q P-3b.3 — Does it pile at 375px?** → **yes, on every width**, with shorter cards on mobile. Reason:
   Michael approves go-live on his phone, so the phone gets the design, not a fallback.

**Locked as B3-L13** in the batch 3 slicing plan.

## 02-09-2026 — P-5 intent lock (hero scrim)

**Raised by Kaushik** with a screenshot at `02092026_landing_page/bugs/image.png`, asking what the P-3a lens says
about the landing page. Known issue #15.

**The finding, measured on that real browser rendering rather than a headless capture (L32):** `hero-poster.jpg` is
a bright photograph (mean luminance 180/255, its ceiling 189). The page shows it at **105**. The left third, where
every word of copy sits, measures 110; the right third, which carries no text at all, measures **102.5**. The scrim
holds a flat 0.65 across the full width, so two thirds of the frame are dimmed to protect text that occupies one.
The 0.65 value is not wrong — S-1 measured it as what white text needs over a blown-out white ceiling — applying it
where there is no text is.

**Ruled out before proposing, wearing the same lens:** no GetLayers asset belongs in the hero. `hero-mirror-hall`
was already rejected at P-3a for putting a ripple over a photograph, and `shoal` was picked precisely because it
works where there is no photograph to compete with. Adding either decorates around the actual problem.

**Q P-5.1 — how should the hero stop dimming the room?** → **Directional scrim.** Keep full strength under the copy,
fade horizontally across the frame. No new dependency, no layout change, and the existing contrast sweep re-measures
it. Rejected: a vibrancy panel behind the copy (strongest guarantee, but a visible panel and a real composition
change on the one screen S-1 settled); reframing the crop (cheapest, but treats the symptom and leaves the ceiling dim).

**Q P-5.2 — sequencing?** → **Hero slice now, deploy P-3b and P-5 together.** Accepted consequence, stated before
the choice: P-4's Lighthouse number then covers two changes at once and cannot attribute a regression to one of them.

**The breakpoint is measured, not chosen.** Glyph extent (a Range over the text nodes, because the eyebrow and the
caption are block `<p>`s whose boxes span the container while their sentences do not): 375px **93.6%**, 390px 93.8%,
768px 71.7%, 1024px **53.8%**, 1280px 44.3%, 1440px 44.9%, 1280 /en 42.8%. So the horizontal clear applies at
**≥1024px only**. Below that the hero renders exactly as it does today, because there is no dark column to clear
toward.

**Locked as B3-L14.**

## 02-09-2026 — P-5 built: `lens-refraction` is the hero (B3-L15)

**Kaushik chose "lens-refraction straight away"** over the gated prototype, after being told the three costs up
front. That is his call and it was reaffirmed, so the full thing is built rather than a trial.

**Why the asset is usable at all.** Its contract: "the scene is two photographic interior planes seen through a
glass lens ... re-skinning means replacing the two images, not tinting." So it carries SPANdesign rooms, not stock
ones. It is the only Scene of 114 that can.

**The two rooms.** Back plane: Ooghduyne, the room the hero already showed, so the Dutch subline about a swimming
pool still matches the picture. Floating card: RMR Moergestel, a high-gloss stretch ceiling over an upholstered
stretched wall (`products: ["spanplafond"]`). Interpolis was built first and rejected on sight: all three of its
frames are the same "Zeehuis" signage wall, and in the lens the lettering reads as another company's sign.
Kaushik reviewed RMR and kept it.

**Three things the scene shipped without, all added:**
1. `prefers-reduced-motion` — zero handling in the source. The scene now never starts, and the poster is the hero,
   the same choice L6 made for the hero video.
2. A touch fallback — `pointermove` only, and "the lens follows the pointer, and that IS the interaction". Rather
   than invent an ambient drift in a layer the contract preserves, the scene does not mount without a fine pointer.
3. Vendoring — the source pulls three.js from unpkg and its `.glb` from raw.githubusercontent.com. Both are now
   ours: `three@0.170.0` as a dependency, the mesh de-DRACO'd at build time (dropping a 279 KB wasm decoder plus a
   57 KB wrapper for 143 KB of geometry that gzips to 57).

**One deliberate departure from the preserved composition, and why.** The scene's back plane is 4 x 5.266 world
units, an island in a full-screen canvas. In our wide, short hero that left bare ground either side and a hard
vertical edge — Kaushik: "empty background and sharp corners are bugging me". The back plane now covers the frame,
oversized 1.12x to hide its own parallax drift and re-measured on resize. The floating card keeps its shipped 3x3
and gained a corner radius.

**A bug Kaushik caught that I introduced.** Rounding the card's corners with `transparent: true` made it invisible
to the lens: three builds the transmission render target from opaque objects only, so the glass refracted straight
past the card to the plane behind. Corners are now cut with `discard` and the card stays opaque.

**Measured.** Hero contrast over the rendered scene, sampled under the glyphs: every run 6.72:1 to 10.48:1 at 1280
and 1440, against 4.5 (3.0 for the display). Gates proven in bytes: desktop pays 648 KB for the scene, every gated
case under 1 KB. Site sweep still 0 contrast failures, `scrollWidth == clientWidth`, all images complete. The proof
stack is unaffected: 8 probe combinations, no failures. `pnpm verify` exit 0.

**Owed:** Lighthouse on the home page, which now covers the pile AND the hero (B3-L14 accepted that), the deploy,
and `/review-animations`.
