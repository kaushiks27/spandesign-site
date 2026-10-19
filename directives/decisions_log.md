# Decisions Log — spandesign-site

> Intent-locks and Q&A answers, newest first, under dated headings. Batch-specific interviews live in `directives/DDMMYYYY_<feature>/decisions_log_<batch>.md` — for the website that is [`01092026_spandesign_site/decisions_log_b2_website.md`](01092026_spandesign_site/decisions_log_b2_website.md) (the 16 questions behind L1–L16). This file holds session intent-locks and cross-cutting decisions. When it crosses 300 lines, move the older tranche to `decisions_log_part_2.md` and link it from this header. **Splits done 22-09-2026:** the 01-09-2026 website tranche (S-0 to S-5) and the 02-09-2026 batch 3 tranche (P-2 to P-5) both live in [`decisions_log_part_2.md`](decisions_log_part_2.md). This file is batch 4 only.

<!-- Newest entries go directly below this line -->

## 22-09-2026 — B4-4 intent lock: remediation, then redeploy

**Slice.** Fix the two gaps on our own side of the B4-3 and B4-2 tables, redeploy to Fly still
`noindex`, re-run the assistant probe off the cache and post one before/after table.
**Not in scope:** price, lead time and the acoustic absorption value, which are Michael's and are
carried as named losses (L5); issue #18's acoustic-panel information architecture, which needs his
input before a word is written; and any prose for the B4-5 document.

**End state.** Four pages that named the company only inside an email address now name it in a
sentence. The home page publishes six schema types instead of two. The live Fly host serves both,
and the probe re-run says whether the five-fact score moved and whether anything regressed.

**Two things the probe corrected before the questions were asked.** First, the defect is narrower
than the checkpoint's wording: the four pages carry "SPANdesign" in the `<title>` and the footer
as well, and what they lack is a mention in a sentence inside `<main>`, which is the only text the
extractor feeds an assistant. Second, the pages that pass do so by luck — a shared FAQ answer or a
project row happens to carry the name — so four sentences alone would leave the class open.

**Four questions, one round, all four defaults taken:**

| # | Question | Locked |
|---|---|---|
| B4-4-Q1 | Which schema shape closes issue #20 | **Six types, no fake breadcrumb.** The org node is typed `["Organization","LocalBusiness"]` (one entity, both names, no duplicate node); `WebPage` is emitted by the layout so every page gains it; the home page adds an `ItemList` of the four real products. A one-item `BreadcrumbList` was refused: a trail with one stop states nothing true, and inventing structure is the cardinal sin wearing a schema hat |
| B4-4-Q2 | How far the company-name fix goes | **Four sentences, plus the shared fix, plus a test.** One prose sentence per page in that page's language; `SPANdesign BV` becomes the first line of the ContactBlock address, which is inside `<main>` on every page; a unit test fails the build if any product or branch page's copy omits the name outside an email address. L33's second half: a cross-cutting fix belongs in the shared thing, never in four copies |
| B4-4-Q3 | Which probe cells to buy again | **All 30 new-site cells, 90 calls, about USD 0.90.** ContactBlock changes every page, so re-running only the four would mix changed pages with stale ones. It is also the no-regressions check B4-4's own verify bar asks for. The 14 old-site cells stay cached and cost nothing |
| B4-4-Q4 | Two different issues are both numbered #19 | **The company-name gap becomes #21.** #19 and #20 were written together by B4-2 and cross-reference each other, so B4-3's entry is the later duplicate. Renumber it, repair the four pointers that name it, and log the lesson |

**Copy provenance for the four sentences.** The Dutch acoustic line restores the old site's own
phrasing from `site_text/akoestische-oplossingen.md` ("De akoestische plafonds en wanden van
Spandesign"). `SPANdesign BV` in the address traces to `site_text/contact.md` line 80. Nothing new
is claimed: no year, no price, no project that is not already on the page.

## 22-09-2026 — B4-3 intent lock: re-measure our site across three assistants

**Slice:** re-measure spandesign-site on B4-1's re-derived query set and probe it with Claude,
ChatGPT and Gemini on the same questions, the same pages and the same scoring, reported per
assistant and never averaged (B4-L16). **Not in scope:** fixing anything found (B4-4), and any
prose written for Michael (B4-5).

**End state:** `22092026_2pager/seo_audit_b4.md` + `.json`. Every number ties to a query with a
measured volume. Three named assistant columns. Any assistant that could not be reached is named
as unreached, never dropped and never scored zero.

**Four questions, one round, all defaults taken:**

| # | Question | Locked |
|---|---|---|
| B4-3-Q1 | How much of B4-1's 30-term set goes into the probe | **All 30, against both our site and spandesign.nl.** ~180 model calls. A sample would make the document report a sample, and L1 says a sample is not a count |
| B4-3-Q2 | Keep the six dead P-1 queries as a continuity block | **Yes**, +36 calls. B4-5 has to disclose that every P-2 before/after number was measured on four queries with no demand, and without this block it can confess the fault but cannot show the replacement |
| B4-3-Q3 | Buy DataForSEO rank data for spandesign.nl on the new terms | **Yes**, ~USD 0.30 to 1.00 of the USD 48.09 left. It gives Michael an organic before he can confirm by typing the words into Google himself |
| B4-3-Q4 | Which host our pages are read from | **The live Fly host.** Real host, real network, what he clicks. noindex, robots Disallow and the empty sitemap are recorded as by-design facts, never scored as faults (L28) |

**Carried into the build:** P-1's `aeo_probe.py` is reused for its system prompt, its question
template and its five-fact score, unchanged, because a continuity block scored differently is not
a continuity block. The new work goes in `checkpoints/b4_3_tools/` rather than editing P-1's
instrument, so B3-L8 comparability survives.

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


## 19-10-2026 — Launch batch, L-0 pre-flight: intent locked

Plan [`19102026_launch/slicing_plan.md`](19102026_launch/slicing_plan.md) LOCKED by Kaushik ("Kaushik locks the plan, then run Step 0 on L-0").

**Slice:** restore the operator route into the production database (#13, and with it the leaked first password from #7
stops being the cluster's operator password), measure the deploy image (#10), save the spandesign.pro DNS rollback.
**Not built:** Twilio rotation, no app code, no DNS change, nothing a visitor sees.
**Visible end-state:** `flyctl postgres connect` answers `select current_user` with `postgres`; image size printed;
`19102026_launch/rollback_spandesign_pro_dns.md` on disk.

Probe that shaped the round (19-10-2026): the leaked Twilio auth token is shared, digest `fd18ac7f264904c1`, by **four
live Fly apps** (spandesign-site, dental-voice-ops-api, ud-dialer, aura-hq) and **five local env files**. A first
recursive grep reported zero files and was wrong (it missed `app/.env.local`, the control); the per-file search found
them. Twilio's own spec (`twilio-oai`, accounts v1) has `POST /AuthTokens/Secondary` + `POST /AuthTokens/Promote`, so a
zero-downtime rotation exists.

- **L0-Q1. Twilio key scope?** `Default: rotate everywhere with secondary-then-promote.` **L0-A1. OVERRIDDEN: skip for now.**
  Logged as a BuLoop-wide backlog item (it touches three other clients' apps). Launch carries the risk that caused the
  September suspension, accepted by Kaushik.
- **L0-Q2. Verify the other apps before retiring the old key?** **L0-A2. Moot** (answered "health check is enough", no rotation).
- **L0-Q3. Restart the database now (~1 min offline, site not public)?** `Default: yes.` **L0-A3. Default taken.**
