# Competitor benchmark, chosen by the SERP (22-09-2026)

> Every number here names the endpoint that produced it and the date it was pulled.
> Raw responses: [`checkpoints/b4_tools/raw_bench/`](../checkpoints/b4_tools/raw_bench/). Regenerating this file costs nothing and produces the same bytes.
> Slice spend: USD 0.2704, reconciled to the DataForSEO account balance to the cent, of the USD 8.00 cap.

## What we lost, first

**We are not on this list at all.** The SERP returned 50 domains for the 22 Dutch terms that carry real demand. Neither spandesign.nl nor the new site appears anywhere in those 50. The three below were not chosen by us and we did not rank against them; we were absent.

**The gap is authority and coverage, and both are large.**

| domain | backlink rank | referring domains | backlinks | first backlink seen | organic keywords | monthly traffic estimate |
|---|---|---|---|---|---|---|
| `akoestiekwinkel.nl` | 285 | 761 | 4,550 | 2019-01-16 | 993 | 8,281 |
| `easy-noisecontrol.nl` | 338 | 910 | 28,314 | 2019-01-23 | 778 | 2,934 |
| `mvkantoor.nl` | 201 | 371 | 794 | 2019-03-20 | 845 | 1,687 |
| `spandesign.nl` **(ours)** | 100 | 38 | 65 | 2023-11-14 | 72 | 350 |

Backlink rank runs 0 to 1000 and higher is better, so our 100 is the weakest column entry, not the strongest. `first backlink seen` is the date DataForSEO first recorded a link to the domain. It is not the domain's age.

spandesign.nl has 38 referring domains. The weakest of the three has 371, which is 9.8 times more. It ranks for 72 Dutch keywords against 993 for the strongest of the three. The old site has been online for years and has not accumulated a link profile, and no amount of code fixes that this quarter.

**Structured data on the home page.** The new site publishes two schema types. Two of the three competitors publish four, and the old site publishes five. This one is ours to close and it is cheap. Details in the table further down.

## Who the SERP picked, and how to check it

Endpoint `dataforseo_labs/google/serp_competitors/live`, Netherlands / nl, pulled 22-09-2026, 22 Dutch keywords sent.
The ordering is the endpoint's own `rating`. We did not sort, weight or filter it. The only domains removed were ours, because a site cannot be its own competitor.

| # | domain | rating | visibility % | avg position | terms ranked | SERP appearances |
|---|---|---|---|---|---|---|
| 1 | `www.akoestiekwinkel.nl` | 936 | 6.9 | 6.4 | 8 | 10 |
| 2 | `www.easy-noisecontrol.nl` | 839 | 3.8 | 6.8 | 7 | 9 |
| 3 | `www.mvkantoor.nl` | 642 | 2.2 | 8.3 | 7 | 7 |
| 4 | `www.youtube.com` | 632 | 0.2 | 29.8 | 9 | 9 |
| 5 | `www.akoestiekpartner.nl` | 583 | 0.5 | 35.2 | 7 | 9 |
| 6 | `akoestiekopwerk.nl` | 531 | 3.1 | 11.5 | 4 | 6 |
| 7 | `www.spanplafondtotaal.nl` | 489 | 1.9 | 18.5 | 5 | 6 |
| 8 | `www.plameco.nl` | 488 | 4.3 | 2.4 | 4 | 5 |
| 9 | `www.tacito.nl` | 475 | 3 | 5 | 5 | 5 |
| 10 | `www.outletkantoormeubels.nl` | 419 | 1.1 | 16.2 | 5 | 5 |

The top three become the benchmark. The full 50 are in [`competitor_benchmark.json`](competitor_benchmark.json) so the cut can be checked against what sat below it.

**Two predictions were written down before the call was made.**

1. An acoustic-panel supplier would outrank a stretch-ceiling one. **Correct.** All three are acoustic companies. The first stretch-ceiling domain is `www.spanplafondtotaal.nl` at rank 7 of 50.
2. Plameco would appear. **Correct, and it placed 8th**, not in the top three. Its average position is 2.4 across 5 SERPs, the second best in the list behind `www.spanplafond-info.nl` at 2.3. It is a consumer brand, and it is in the data whether we like it or not.

**Who they are.** `akoestiekwinkel.nl` and `easy-noisecontrol.nl` sell acoustic panels. `mvkantoor.nl` sells complete office interiors and reaches the same buyer through the office-acoustics terms. None of the three is a stretch-ceiling company. B4-1 said the demand had moved to acoustics; this is what that looks like on the SERP.

### Which of the 22 terms each one holds

| domain | terms of 22 | best five, with position |
|---|---|---|
| `www.akoestiekwinkel.nl` | 8 | akoestiek verbeteren kantoor (2), akoestiek kantoor (2), plafondpanelen akoestiek (2), akoestische panelen (2), kantoor plafond (3) |
| `www.easy-noisecontrol.nl` | 7 | plafondpanelen akoestiek (1), akoestisch plafond (5), akoestische scheidingswand kantoor (7), akoestische wandpanelen (8), akoestiek verbeteren kantoor (9) |
| `www.mvkantoor.nl` | 7 | akoestische scheidingswand kantoor (5), plafondpanelen akoestiek (6), akoestisch plafond (6), kantoor plafond (7), akoestiek verbeteren kantoor (10) |

## Technical, and what could not be measured

**Two of the five domains refuse automated clients, so two cells are blank on purpose.** A site that blocks a crawler is not a site with a defect, and it is not scored as one. Every blank below names what happened instead of printing a zero.

| domain | onpage score, 50-page crawl | onpage score, home page | Lighthouse perf | accessibility | SEO |
|---|---|---|---|---|---|
| `www.akoestiekwinkel.nl` | 98.66 over 50 pages | 95.24 | not measurable | not measurable | not measurable |
| `www.easy-noisecontrol.nl` | 98.41 over 50 pages | 100 | 41 | 97 | 100 |
| `www.mvkantoor.nl` | not measurable | not measurable | 51 | 85 | 100 |
| `spandesign.nl` **(ours)** | 91.99 over 50 pages | 100 | 68 | 94 | 100 |
| `spandesign-site.fly.dev` **(ours)** | not measurable | 100 | 98 | 100 | 69 |

Lighthouse is DataForSEO's mobile run, the same instrument on all five. Our own local Chrome numbers from earlier slices are deliberately not reused here: a competitor cannot be measured on our laptop, so neither are we.

**The three blanks, each with its reason.**

| domain | what is blank | why |
|---|---|---|
| `www.akoestiekwinkel.nl` | Lighthouse | Cloudflare served a `Just a moment...` challenge with HTTP 403 to the Lighthouse client. Its scores were 81, 93 and 40, and all three describe the challenge page. Its 50-page crawl succeeded from a different address, so the site itself is fine. |
| `www.mvkantoor.nl` | 50-page crawl and home page audit | Answered the crawler with HTTP 403 on the only page it reached. Its Lighthouse run got through and scored 51, 85 and 100, so again the site is fine and our instrument was refused. |
| `spandesign-site.fly.dev` | 50-page crawl | The preview serves `noindex, nofollow` on purpose. A first crawl stopped at `forbidden_robots`, because a custom robots.txt is merged with the live one by default; with `robots_txt_merge_mode: override` it stopped at `forbidden_meta_tag` instead. Both attempts are recorded. The home page audit reached it and scored 100. |

## Content, over the pages that were crawled

Word counts are the median over pages that returned 200 in the crawl, capped at 50 pages per site. This is a sample of each site and not the site.

| domain | pages measured | median words per page | pages with a title | pages with a description | words on the home page |
|---|---|---|---|---|---|
| `www.akoestiekwinkel.nl` | 48 | 705 | 48/48 | 48/48 | 723 |
| `www.easy-noisecontrol.nl` | 50 | 957 | 50/50 | 50/50 | 489 |
| `www.mvkantoor.nl` | not measurable | not measurable | not measurable | not measurable | not measurable |
| `spandesign.nl` **(ours)** | 50 | 94 | 50/50 | 43/50 | 210 |
| `spandesign-site.fly.dev` **(ours)** | not measurable | not measurable | not measurable | not measurable | 392 |

**The old site is thin.** A median of 94 words per page against 705 and 957 for the two competitors whose pages could be counted. The last column is the one instrument that reached all four measurable domains, and on it the new site carries 392 words on its home page against 210 for the old one. The new site's other pages could not be crawled, so there is no median for it here, and B4-3 measures that directly.

## What an AI assistant can read

Measured free and directly from this machine: one request per crawler, then the home page parsed for structured data. A 403 here means this client was refused from this address at this time. It is not proof that OpenAI's own crawler is refused, and nothing below claims that it is.

| domain | served to GPTBot, ClaudeBot, PerplexityBot | robots.txt wildcard | schema types | which types | hreflang values |
|---|---|---|---|---|---|
| `www.akoestiekwinkel.nl` | no, HTTP 403 | robots.txt not readable | not measurable | not measurable | not measurable |
| `www.easy-noisecontrol.nl` | yes | allowed | 4 | BreadcrumbList, ListItem, Organization, WebSite | 8 |
| `www.mvkantoor.nl` | yes | allowed | 4 | Article, Organization, WebPage, WebSite | 0 |
| `spandesign.nl` **(ours)** | yes | allowed | 5 | BreadcrumbList, ListItem, Organization, WebPage, WebSite | 0 |
| `spandesign-site.fly.dev` **(ours)** | yes | blocked from the whole site | 2 | LocalBusiness, WebSite | 3 |

**Three things this says.**

1. **Our new site publishes the fewest schema types of anyone measured.** Two, against four for two competitors and five for our own old site. `Organization`, `WebPage` and `BreadcrumbList` are the three we do not emit on the home page. This is a real gap, it is ours, and it is a content change rather than a rebuild. It goes to B4-4.
2. **The preview blocks every crawler through robots.txt, by design.** That is correct for a site that must not be indexed before go-live, and it is also the reason its Lighthouse SEO score is 69 rather than 100. The single failing audit is `is-crawlable`. It is the only one, and it resolves the day the site goes live.
3. **Only two domains publish hreflang at all.** The new site publishes three values (`nl`, `en`, `x-default`). `easy-noisecontrol.nl` publishes eight, all language-and-country pairs, which is a wider international setup than ours. The other two competitors and our own old site publish none.

## Where we are ahead

**Speed and accessibility, on the new site.** Lighthouse mobile: performance 98, accessibility 100, best practices 100. The two competitors whose Lighthouse could be measured scored 41 and 51 on performance. The old site scores 68.

**Largest contentful paint.** New site 2,277 ms, old site 7,720 ms, and the two measurable competitors 9,279 ms and 9,665 ms.

**This is the smaller half of the picture and it belongs after the losses.** Being faster than a competitor with 761 referring domains does not outrank them. Speed is necessary and it is not sufficient, and no row above should be read as saying otherwise.

## What this benchmark cannot tell you

- **English was never asked.** DataForSEO Labs holds no English keyword database for the Netherlands, so the eight English terms could not drive the competitor pick. That is a property of the instrument, not a finding about English demand.
- **The crawl is a sample.** Fifty pages per site. Two of the competitors are larger than that, so their crawl scores describe their first fifty pages.
- **The new site is a preview.** It is not indexed, so it has no ranking, no backlinks and no organic keywords to compare. Every authority number in this document is about spandesign.nl, the site that is live today.
- **Blocking is client-dependent.** `mvkantoor.nl` refused the DataForSEO crawler and answered our own request. `akoestiekwinkel.nl` did the reverse. One refusal is not a property of a site, it is one measurement of one client.

## How to check any of this yourself

1. Search Google in Dutch for `akoestische panelen` and `akoestiek kantoor`. The three domains above should be on the first page or close to it. Neither of ours will be.
2. Open `https://spandesign.nl/` and one competitor side by side on a phone.
3. Every raw API response is in `directives/checkpoints/b4_tools/raw_bench/`, one file per call, each with the endpoint and the pull date inside it.

Pulled 22-09-2026. Endpoints: `dataforseo_labs/google/serp_competitors/live`, `backlinks/summary/live`, `dataforseo_labs/google/domain_rank_overview/live`, `on_page/task_post`, `on_page/pages`, `on_page/instant_pages`, `on_page/lighthouse/live/json`.
