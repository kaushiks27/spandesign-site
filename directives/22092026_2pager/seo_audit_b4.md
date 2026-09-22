# B4-3: our site re-measured, on the queries that have demand

> Generated 2026-09-22T13:40:19+00:00 from `checkpoints/b4_3_tools/`. Queries and volumes read from
> `directives/22092026_2pager/keyword_research.json`, pulled 2026-09-22.
> Pages read from the live host https://spandesign-site.fly.dev and from
> https://spandesign.nl. Rank data pulled 2026-09-22.

Three assistants were given one page each and the query a buyer would type, and asked whether
they could answer from it. They are reported in three separate columns and they are never
averaged. An assistant that could not be reached is named as unreached, not scored as a zero.

| Assistant | Model id | Why this model |
|---|---|---|
| Claude | `claude-sonnet-5` | The model P-1 and P-2 used, kept so the continuity block is a real comparison |
| ChatGPT | `gpt-5.5` | Stable release, verified with a real completion at B4-0 |
| Gemini | `gemini-3.1-pro-preview` | `gemini-2.5-pro` is closed to new keys and returns 404. A preview by necessity, and the id is recorded so a rerun on a different model is visibly a different measurement |

## What this measurement says against us

**1. The live site ranks for 72 keywords in Google's top 100, and not one of them is a
query in this set.** All 36 were checked against the complete list of everything spandesign.nl
ranks for in the Netherlands, so this is a count over the whole list and not a sample.

**2. What it does rank for is other people's building names.** Its three best positions are 3, 4
and 10, for a butcher in Tilburg whose ceiling SPANdesign built. Four of the 72 keywords contain
a product word at all, and those four sit at positions 43, 48, 70 and 70, where nobody looks.
Twenty five years of work has earned rankings for the buildings and none for the product.

**3. The preview ranks for nothing, and that is the switch working.** It is `noindex`, its
robots.txt disallows everything and its sitemap is empty, all on purpose until go-live. It is
recorded here as a measured zero so the number after go-live has a real before to be read
against, and it is not a fault.

**4. The old site has no page at all for 20 of the 30 target queries.** It publishes four
product pages, no sector pages and no English, so for those queries there was nothing to give
an assistant to read.

## The 30 queries that have demand, per assistant

Five facts an answer needs before an assistant will cite it: the company's name, the place, the
product, a named real project, and how to get in touch. Counted, not judged. The scoring is
imported unchanged from the P-1 probe.

| | Claude | ChatGPT | Gemini |
|---|---|---|---|
| our pages, would cite | 28 of 30 | 23 of 30 | 24 of 30 |
| our pages, all five facts | 25 of 30 | 19 of 30 | 19 of 30 |
| our pages, could answer the query | 28 of 30 | 23 of 30 | 23 of 30 |
| spandesign.nl, would cite | 6 of 10 | 6 of 10 | 5 of 10 |
| spandesign.nl, all five facts | 0 of 10 | 0 of 10 | 0 of 10 |
| unreached cells | 0 | 0 | 0 |

Which of the five facts each assistant found on our pages:

| Fact | Claude | ChatGPT | Gemini |
|---|---|---|---|
| company | 25 of 30 | 19 of 30 | 19 of 30 |
| place | 30 of 30 | 30 of 30 | 30 of 30 |
| product | 30 of 30 | 30 of 30 | 30 of 30 |
| proof | 30 of 30 | 30 of 30 | 30 of 30 |
| contact | 30 of 30 | 30 of 30 | 30 of 30 |

### The one fact that fails, and the three pages it fails on

Across 90 answers about our pages, four of the five facts were found every single
time. One was not. All three assistants missed **the company** on the same pages, and the reason is
the same on each: those pages never write the company's name in their text. It appears only
inside the email address, and the assistants were told not to infer a name the page does not
state. A page that names the company in a sentence scores five of five.

| Page | Answers that could not name the company |
|---|---:|
| `/akoestische-oplossingen/` | 16 |
| `/en/acoustic-solutions/` | 7 |
| `/branches/zwembad/` | 4 |

This is ours to fix and it is a sentence of copy per page. The same table for spandesign.nl
reads differently: it missed **the proof** on 30 of 30 answers, because its product
pages name no building they have worked in. That is not a sentence of copy, it is the whole
reference grid the new site was built around.

### Every query, every assistant

`4/5 cite` reads: four of the five facts found, and the assistant would cite the page. Volumes are
monthly Dutch searches unless the row is English.

| Query | Volume | Page | Claude | ChatGPT | Gemini | old site |
|---|---:|---|---|---|---|---|
| akoestische panelen | 22200 | `/akoestische-oplossingen/` | 5/5 cite | 4/5 no | 4/5 cite | 4/5 cite, 4/5 cite, 4/5 no |
| akoestische wandpanelen | 22200 | `/akoestische-oplossingen/` | 4/5 cite | 4/5 cite | 4/5 cite | 4/5 cite, 4/5 cite, 4/5 cite |
| spanplafond | 6600 | `/spanplafond/` | 5/5 cite | 5/5 cite | 5/5 cite | 4/5 cite, 4/5 cite, 4/5 cite |
| akoestisch plafond | 1600 | `/akoestische-oplossingen/` | 4/5 cite | 4/5 cite | 4/5 cite | 4/5 cite, 4/5 cite, 4/5 cite |
| spanplafond kosten | 1600 | `/spanplafond/` | 5/5 cite | 5/5 no | 5/5 cite | 4/5 no, 4/5 no, 4/5 no |
| akoestisch plafond panelen | 1300 | `/akoestische-oplossingen/` | 5/5 cite | 4/5 no | 4/5 no | 4/5 no, 4/5 no, 4/5 no |
| plafondpanelen akoestiek | 1300 | `/akoestische-oplossingen/` | 4/5 cite | 4/5 cite | 4/5 cite | 4/5 cite, 4/5 cite, 4/5 cite |
| akoestische wanden | 590 | `/akoestische-oplossingen/` | 4/5 cite | 4/5 cite | 4/5 cite | 4/5 cite, 4/5 cite, 4/5 cite |
| spanplafond nadelen | 480 | `/spanplafond/` | 5/5 no | 5/5 no | 5/5 no | 4/5 no, 4/5 no, 4/5 no |
| wat kost spanplafond | 480 | `/spanplafond/` | 5/5 cite | 5/5 cite | 5/5 cite | 4/5 no, 4/5 no, 4/5 no |
| akoestiek kantoor | 210 | `/branches/kantoor/` | 5/5 cite | 5/5 cite | 5/5 cite | no page |
| akoestische panelen kantoor | 170 | `/branches/kantoor/` | 5/5 cite | 5/5 cite | 5/5 no | no page |
| akoestiek verbeteren kantoor | 140 | `/branches/kantoor/` | 5/5 cite | 5/5 cite | 5/5 cite | no page |
| akoestische scheidingswand kantoor | 110 | `/branches/kantoor/` | 5/5 no | 5/5 no | 5/5 no | no page |
| akoestiek oplossingen kantoor | 90 | `/branches/kantoor/` | 5/5 cite | 5/5 cite | 5/5 cite | no page |
| kantoor plafond | 70 | `/branches/kantoor/` | 5/5 cite | 5/5 cite | 5/5 cite | no page |
| akoestiek restaurant verbeteren | 70 | `/branches/hotel-horeca/` | 5/5 cite | 5/5 cite | 5/5 cite | no page |
| akoestiek horeca | 50 | `/branches/hotel-horeca/` | 5/5 cite | 5/5 cite | 5/5 cite | no page |
| akoestiek restaurant | 40 | `/branches/hotel-horeca/` | 5/5 cite | 5/5 cite | 5/5 cite | no page |
| plafond zwembad | 30 | `/branches/zwembad/` | 5/5 cite | 4/5 cite | 4/5 cite | no page |
| akoestiek zwembad | 30 | `/branches/zwembad/` | 5/5 cite | 4/5 cite | 4/5 cite | no page |
| akoestiek verbeteren horeca | 30 | `/branches/hotel-horeca/` | 5/5 cite | 5/5 cite | 5/5 cite | no page |
| acoustic panels | 3600 | `/en/acoustic-solutions/` | 5/5 cite | 4/5 no | 4/5 cite | no page |
| stretch ceiling | 110 | `/en/stretch-ceiling/` | 5/5 cite | 5/5 cite | 5/5 cite | no page |
| stretch ceilings | 110 | `/en/stretch-ceiling/` | 5/5 cite | 5/5 cite | 5/5 cite | no page |
| acoustic ceiling | 40 | `/en/acoustic-solutions/` | 4/5 cite | 4/5 cite | 4/5 cite | no page |
| acoustic ceilings | 40 | `/en/acoustic-solutions/` | 5/5 cite | 4/5 no | 4/5 no | no page |
| museum ceiling | 40 | `/en/sectors/museum-culture/` | 5/5 cite | 5/5 cite | 5/5 cite | no page |
| office ceiling | 30 | `/en/sectors/office/` | 5/5 cite | 5/5 cite | 5/5 cite | no page |
| fabric ceiling | 20 | `/en/stretch-ceiling/` | 5/5 cite | 5/5 cite | 5/5 no | no page |

## The six queries locked in September, and why they are no longer the set

These are the queries every before and after number in `p2_before_after.md` was measured
against. B4-1 bought the volumes and four of the six have no row in Google's keyword database
at all, which is a stronger statement than a zero: the term was never searched enough to be
recorded. They are re-measured here so the delta is visible rather than only admitted.

| Query | Measured volume | Claude | ChatGPT | Gemini |
|---|---|---|---|---|
| spanplafond zwembad | no row in the database | 5/5 cite | 4/5 cite | 4/5 cite |
| akoestisch plafond kantoor | no row in the database | 5/5 cite | 5/5 cite | 5/5 cite |
| akoestisch plafond school | no row in the database | 5/5 cite | 5/5 cite | 5/5 cite |
| spanplafond hotel | no row in the database | 5/5 cite | 5/5 cite | 5/5 cite |
| stretch ceiling swimming pool | 10/mo | 4/5 cite | 4/5 no | 4/5 cite |
| acoustic ceiling office | 0/mo | 5/5 cite | 5/5 cite | 5/5 cite |

| | Claude | ChatGPT | Gemini |
|---|---|---|---|
| would cite, on the six | 6 of 6 | 5 of 6 | 6 of 6 |

Read this block carefully, because it scores better than the real one and it should not be read
as a win. The site was built against these six queries, so it answers them well. Four of them
are searched too rarely to appear in the database at all, which means a page that answers them
perfectly is answering a question almost nobody asks. A high score on a query with no demand is
the thing this batch exists to stop reporting.

## What is on the pages, measured without a model

| Page | Words | Schema types | Question headings |
|---|---:|---:|---:|
| `ours/akoestische-oplossingen/` | 644 | 5 | 3 |
| `ours/branches/hotel-horeca/` | 595 | 5 | 2 |
| `ours/branches/kantoor/` | 609 | 5 | 2 |
| `ours/branches/school/` | 553 | 5 | 3 |
| `ours/branches/zwembad/` | 557 | 5 | 2 |
| `ours/en/acoustic-solutions/` | 679 | 5 | 3 |
| `ours/en/sectors/museum-culture/` | 649 | 5 | 2 |
| `ours/en/sectors/office/` | 651 | 5 | 2 |
| `ours/en/sectors/swimming-pool/` | 579 | 5 | 2 |
| `ours/en/stretch-ceiling/` | 776 | 5 | 3 |
| `ours/spanplafond/` | 728 | 5 | 3 |
| `old/akoestische-oplossingen/` | 317 | 4 | 1 |
| `old/spanplafond/` | 329 | 4 | 2 |

AI crawler access, tested by fetching a real page under each crawler's own token rather than by
reading robots.txt, because a site can allow a bot in robots and block it at the edge:

| Crawler | our preview | spandesign.nl |
|---|---|---|
| GPTBot | HTTP 200, 644 words | HTTP 200, 329 words |
| ClaudeBot | HTTP 200, 644 words | HTTP 200, 329 words |
| PerplexityBot | HTTP 200, 644 words | HTTP 200, 329 words |

Our robots.txt disallows everything and our sitemap lists 0 urls. Both are the
preview switch and both flip at go-live. The old site's sitemap lists 3 urls.

## What the assistants said a buyer would still not know

Bucketed by the item, counted across all three assistants and all 30 target queries. A high
count is a gap that every model saw independently, which is the useful kind.

This table and the five-fact score measure two different things and their numbers do not line
up. The score is a structured check of whether a fact is on the page. This is the assistants'
own free-text answer to what a buyer would still not know, which is why the company name
appears high in one table and low in this one. Neither number corrects the other.

| Missing from our pages | Answers that named it |
|---|---:|
| a price or a price range | 65 |
| technical specification | 57 |
| how long the work takes | 40 |
| a measured acoustic value | 25 |
| proof in this kind of room | 20 |
| a guarantee or a lifespan | 10 |
| certification or fire class | 9 |
| where they work | 4 |
| maintenance and cleaning | 3 |
| the company's own name | 3 |

311 gaps were named across the three assistants. 98 of them matched none of the
themes above and are counted here rather than dropped, so the table can be checked against
the raw answers.

## Where each domain ranks today

| Domain | Keywords in Google's top 100 | Of our 36 queries |
|---|---:|---:|
| spandesign.nl | 72 | 0 |
| spandesign-site.fly.dev | 0 | 0 |

Pulled from the DataForSEO Labs `ranked_keywords` endpoint, which returns every keyword a domain
ranks in the top 100 for. A query absent from that list does not rank in the top 100, which is a
measured absence and not an unchecked one.

## How to check this yourself

1. Open any page in the table above and read it. The score is a count of five facts on that page.
2. Paste the page into any of the three assistants with the question in the query column.
3. Type any query from the table into Google and look for spandesign.nl in the first ten pages.
4. Every raw response is kept in `directives/checkpoints/b4_3_tools/raw_b4_3/`, one file per cell.

Spend on this slice: USD 0.0450 measured plus USD 1.3367 derived from token
counts against published rates. The two are kept apart because one is what an API charged and the
other is arithmetic over a rate we have not yet confirmed against the vendor's pricing page.

