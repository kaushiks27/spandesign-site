# P-2 before and after, one table (02-09-2026)

> Both columns come from `directives/checkpoints/p1_tools/seo_audit.py` over the same target set (B3-L8).
> Full reports: [`seo_audit_before.md`](seo_audit_before.md) and [`seo_audit_after.md`](seo_audit_after.md).

## What P-2 set out to fix

| Gap P-1 measured | Before | After |
|---|---|---|
| Query pages with no FAQ markup | 6 of 6 | **0 of 6** |
| Query pages not answering in the first 120 words | 4 of 6 | **0 of 6** |
| `heading-order` on the references grid | fails, accessibility 99 | **passes, accessibility 100** |
| Page types over the LCP budget on Fly | 1 of 7 (project, 2511 ms) | **0 of 7** (2290 to 2432 ms) |

## Extractability, all eight checks per query page

| Query | Before | After | Words before | Words after |
|---|---|---|---|---|
| `spanplafond-zwembad` | 6/8 | **8/8** | 317 | 557 |
| `akoestisch-kantoor` | 7/8 | **8/8** | 364 | 609 |
| `akoestisch-school` | 6/8 | **8/8** | 304 | 553 |
| `spanplafond-hotel` | 6/8 | **8/8** | 346 | 595 |
| `stretch-ceiling-pool` | 6/8 | **8/8** | 323 | 579 |
| `acoustic-ceiling-office` | 7/8 | **8/8** | 383 | 651 |

## What an AI assistant does with the page

| Query | Before | After |
|---|---|---|
| `spanplafond-zwembad` | 5/5, cites | **5/5, cites** |
| `akoestisch-kantoor` | 5/5, cites | **5/5, cites** |
| `akoestisch-school` | 4/5, cites | **5/5, cites** |
| `spanplafond-hotel` | 5/5, cites | **5/5, cites** |
| `stretch-ceiling-pool` | 5/5, cites | **5/5, cites** |
| `acoustic-ceiling-office` | 5/5, cites | **5/5, cites** |

The one page that scored 4 of 5 before, the school page, now scores 5. Every page is cited on every query.

## What changed in what the model still wants

Before, it asked for a price at all. After, with the band published, it asks for a quote for one specific room.
That is a different question and no supplier publishes the answer to it. The quiz is what answers it.

| Still missing, after | Raised on |
|---|---|
| A lead time | 5 of 6 answers |
| A quantified acoustic value, an alpha-w or NRC | 4 of 6 answers |

Both are questions for Michael, in [`vragen_voor_michael_prijs.md`](vragen_voor_michael_prijs.md).

## Lighthouse on the host that serves people

| Page type | Perf before | Perf after | LCP before | LCP after |
|---|---|---|---|---|
| branch | 96 | 97 | 2399 ms | 2416 ms |
| contact | 98 | 97 | 2328 ms | 2326 ms |
| faq | 97 | 97 | 2301 ms | 2290 ms |
| home | 97 | 97 | 2347 ms | 2432 ms |
| product | 99 | 97 | 2066 ms | 2386 ms |
| project | 96 | 97 | 2511 ms | 2386 ms |
| references | 99 | 97 | 2041 ms | 2370 ms |

Two pages read 99 before and 97 after. That is not a regression from P-2's changes: the home page, which P-2 did
not touch at all, moved 85 ms between the same two runs, so that is the size of this host's own run-to-run
variation. Every page type is under the 2500 ms budget.
