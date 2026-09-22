# B4-4 checkpoint: the two gaps that were ours to close

**Date:** 22-09-2026 · **Slice:** B4-4 · **Status:** ✅ built, deployed, re-measured on the live host,
verified and committed as `cf281b0`, pushed to `main`.

## What B4-3 handed this slice, and what happened to each

| # | Gap | Owner | Status |
|---|---|---|---|
| 1 | Four pages never name the company in `<main>` (issue #21) | ours | **fixed, and the class closed** |
| 2 | The home page publishes 2 schema types against 4 and 5 (issue #20) | ours | **fixed: 2 → 6** |
| 3 | Price, lead time, a measured acoustic value | Michael | **named as losses, not invented** |
| 4 | Re-run the probe so before and after are like for like | ours | **done on the live host: 32 up, 0 down** |

## Built

| File | What it is |
|---|---|
| `app/src/lib/jsonld.ts` | The org node is typed `["Organization","LocalBusiness"]`: one entity, both names, no duplicate node. New `webPageLd` and `itemListLd` |
| `app/src/components/PageLd.tsx` | The `WebPage` node, wired from the same `{href, title, description}` the page already hands `pageSeo`, so the `<title>`, the canonical and the node cannot describe different pages |
| 10 page routes | Each renders `<PageLd>`. The home page also emits an `ItemList` built from the same `PRODUCTS` array `<ProductTiles>` renders |
| `app/src/components/ContactBlock.tsx` | `SPANdesign BV` is the first line of the address. It is inside `<main>` on every page |
| `app/messages/{nl,en}.json` | Ten pages in two languages now name the company in their own prose, plus `contact.company` |
| `app/src/lib/attribution.test.ts` | Three tests that make the defect a build failure instead of a finding costing 150 model answers |
| `b4_4_tools/measure_b4_4.py` | The after numbers, taken with B4-3's and B4-2's own parsers, never a second implementation |
| `b4_4_tools/rerun_b4_4.py` | Parks the 108 B4-3 answers and re-buys them. Prints regressions and exits non-zero on any |

## Measured on the LIVE Fly host, with the instrument that produced the before numbers

| Page | name in prose, before | after | schema types, before | after |
|---|---|---|---|---|
| `/akoestische-oplossingen/` | 0 | **2** | 9 | 9 |
| `/en/acoustic-solutions/` | 0 | **2** | 9 | 9 |
| `/branches/zwembad/` | 0 | **2** | 9 | 9 |
| `/en/sectors/swimming-pool/` | 0 | **2** | 9 | 9 |
| `/spanplafond/` (control, untouched fix) | 3 | 5 | 9 | 9 |
| `/branches/kantoor/` (control) | 3 | 5 | 9 | 9 |
| `/` and `/en/` | 0 | **1** | **2** | **6** |

"Name in prose" strips every email address first, because the local part of `info@spandesign.nl` is
exactly what those four pages were counting as a mention. Home page types after: `ItemList`,
`ListItem`, `LocalBusiness`, `Organization`, `WebPage`, `WebSite`. The old WordPress publishes 5 and
the best competitor 4.

## The re-run, on the deployed site

108 new-site cells bought again, **USD 0.9630** of the USD 3.00 slice cap, zero unreached.

- **32 cells up, 0 down, 76 unchanged on the five-fact score.** Every one of the 32 is on one of the
  four pages issue #21 named. No other page moved, which is the fix landing where the defect was and
  nowhere else.
- **Every assistant now scores 5 of 5 on all 36 queries**, 36/36 each. Before: Claude 30 fives and 6
  fours, ChatGPT 23 and 13, Gemini 23 and 13. Never averaged (B4-L16).

**And one number went the wrong way, which is the point of measuring.** Would-cite: ChatGPT 28 → 31,
Gemini 30 → 31, **Claude 34 → 33**. The two losses are the same query, `fabric-ceiling` against
`/en/stretch-ceiling/`, on Claude and ChatGPT, with the models' written reasons almost word for word
unchanged and the score 5 of 5 both times.

Rather than report it as a regression or wave it away, `recheck_flip.py` asked the identical question
three more times per model against a page nobody had touched: **cite=true 1 of 3 on Claude, 1 of 3 on
ChatGPT, score 5 of 5 on all six asks.** The flip is the instrument. That is now **known issue #22**,
and it matters beyond this slice: B4-3's headline "Claude 28 of 30, ChatGPT 23, Gemini 24" is one draw
from a distribution, so B4-5 must lead with the score and say plainly that would-cite carries
run-to-run noise. My own re-run script compared score and never looked at would-cite, and exited 0
while both cells flipped. That is lesson L48.

## Two things the slice refused to do

- **No one-item `BreadcrumbList` on the home page.** Issue #20 names it, and `easy-noisecontrol.nl`
  publishes one. A trail with one stop states nothing true, and the schema graph is the highest-risk
  place on the site for an invented claim because nobody proof-reads it. The count was made honestly
  instead, and beats the target without it.
- **No second `Organization` node.** `LocalBusiness` is already a subtype. Two nodes would publish two
  entities where one company exists. The type array says both words about one node.

## The scope this slice expanded, and why

The locked intent was four sentences. The guard test then failed on **six more pages**: they had
passed B4-3 only because a shared FAQ answer, or a project row that happens to be SPANdesign's own
office, carried the name. Nothing made it true. So all ten pages in both languages now name the
company in their own prose, **sixteen more edited lines**. Every one renames the subject of a sentence
already on the page; not one adds a fact, a project, a year or a number. Kaushik sees all of them at
verify and can veto any line.

## Green

- `pnpm verify` **exit 0**: lint, typecheck, **72 tests** (3 new), build. 104 static pages.
- **`s2_tools/sweep_all.py` over 208 page/width combinations (104 urls x 375 and 1280): contrast 0
  failures on every text node, `scrollWidth == clientWidth` everywhere measured with no pixel
  tolerance, every `<img>` complete with a non-zero naturalWidth.** The change adds a line to an
  address block on every page, so the whole set was swept rather than the four.
- Copy lint on the 22 changed lines: **0 em dashes, 0 banned words.**
- The home page's three JSON-LD blocks parse, and every `@id` cross-reference resolves.
- Both languages rendered and read at 375 and 1280.
- No new dependency, no new token, no change to render mode: all pages still SSG.

## Spend

**B4-4: USD 1.0450 of the USD 3.00 slice cap**, 114 model calls (108 re-run + 6 flip check), all
`estimated` from token counts and kept in their own column, never summed with measured money as one
figure (L35). No DataForSEO call was made, so no balance reconciliation is owed this slice.
**Batch total USD 4.31 of USD 50. USD 45.69 remains.**

## Closed

Verified against the live host in both languages, committed as `cf281b0` and pushed. B4-3 shipped
alongside it as `9928302`. **The 22 changed copy lines are not yet signed off by Michael**; they join
the S-2 copy sign-off he still owes, and any of them can be reverted on his word.

### Continuation prompt

```
B4-4 spandesign-site is done and measured: 32 cells up, 0 down, deployed.
Verify it, then commit B4-3 and B4-4 together. Read
directives/checkpoints/b4_4_checkpoint.md first.
```
