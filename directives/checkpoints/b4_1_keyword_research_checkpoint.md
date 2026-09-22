# B4-1 checkpoint: keyword research and sector validation

**Date:** 22-09-2026 · **Slice:** B4-1 · **Status:** done, pending Kaushik's verify.

## Built

| File | What it is |
|---|---|
| `b4_tools/seeds.py` | The 32 Dutch seeds, the sector/product/consumer/noise vocabularies, the verdict bands. Data you can argue with, no network calls |
| `b4_tools/en_terms.py` | The 57 English terms, supplied by us, with why each group is there |
| `b4_tools/harvest.py` | Labs `keyword_suggestions` + `related_keywords`. Caches every response, resumable, never re-buys |
| `b4_tools/measure_ads.py` | Google Ads volume for every harvested term. Prices only what is not already priced |
| `b4_tools/analyse.py` | Grouping, sector attribution, totals. Buys nothing |
| `b4_tools/report.py` | Writes both deliverables. Free and deterministic |
| `b4_tools/raw/`, `raw_ads/` | 64 cached responses. The evidence, kept |
| `22092026_2pager/keyword_research.md` | The read, 240 lines |
| `22092026_2pager/keyword_research.json` | The full record, every term with source and date |

Extended in `dfs_client.py` (and the skill copy): `paid_call` now takes `slice_id` so a
caller bills its own cap, plus `unwrap_dict` and `paid_raw` for the JSON path.

## Green

- **Spend: USD 1.3458 measured, USD 0.0000 estimated, 72 calls, of the USD 6.00 cap.**
  Cap enforcement tested by behaviour: a USD 5.00 reservation is refused, a USD 1.00 one allowed.
- **Determinism:** regenerating the report from cache produces a byte-identical file, free.
- **Secrets:** all 9 `.env.local` values checked against all 82 files to be committed. No leaks.
  `.env.local` and `.venv` both confirmed ignored.
- **Copy:** 0 em dashes, 0 banned words, 0 "not just X but Y". 240 lines, under the 300 cap.

## The findings

1. **Four of the six queries locked at P-1 have no measurable volume.** `spanplafond zwembad`
   (B4-0's null, now confirmed), `akoestisch plafond kantoor`, `akoestisch plafond school`,
   `spanplafond hotel`. The two English ones measure 10 and 0. Dutch buyers do not type the
   product and the building together. This is ours to disclose first (B4-L20, B4-L22).
2. **Two of six sectors carry real demand.** Offices 840/mo, hotels and restaurants 250/mo.
   Swimming pools 70, schools 20, museums 20, healthcare 20, all thin. Thin demand is not no
   market; it means search is not the channel that reaches those four.
3. **The biggest Dutch demand is acoustic panels, not stretch ceilings.** `akoestische panelen`
   and `akoestische wandpanelen` each 22,200/mo against `spanplafond` 6,600. SPANdesign makes
   this product and the site barely names it. The one real gap, and it is content, not code.
4. **Only 2% of Dutch ceiling demand carries a sector word.** The branch grid is built for a way
   of searching most people do not use. It still earns its place as proof; it is not the traffic route.
5. **Consumer demand is visible and unsellable to Michael.** 3,530/mo marked consumer. Ranking
   for `spanplafond` brings homeowners, not directors.
6. **English is small.** 4,310/mo NL, 1,310/mo BE across 57 terms; `acoustic panels` is 3,600 of it.
   Keep `/en` for international buyers and AI answers, do not justify it on volume.

## Two traps hit, both now lessons and both folded into the skill

- **L38:** 40 English calls were rejected with `40501 Invalid Field: 'language_code'` and the
  harvester cached each as "no data". That would have printed "the Netherlands has no English
  demand" when the request was malformed. Labs holds no English keyword database for NL or BE.
  A rejected request and an empty result are different facts; only the second may be cached.
- **L39:** seeding sectors as `plafond <sector>` returned zero for schools and museums. Re-seeding
  in buyer vocabulary (`akoestiek klaslokaal`, `akoestiek theater`) moved four of six sectors.
  Never report an absence measured through one phrasing.

## Next step

B4-2: competitor benchmark. The SERP picks the top three off the re-derived query set, not us.
Budget remaining: **USD 48.39** of the USD 50 batch cap.
