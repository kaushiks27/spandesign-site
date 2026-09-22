# B4-2 checkpoint: competitor benchmark, chosen by the SERP

**Date:** 22-09-2026 · **Slice:** B4-2 · **Status:** ✅ done, approved by Kaushik, commit `997ef40`.

## Built

| File | What it is |
|---|---|
| `b4_tools/bench_targets.py` | The 22 Dutch terms (read from B4-1's json, never retyped), the five domains, the crawl cap. No network calls |
| `b4_tools/bench_select.py` | `serp_competitors` over the 22 terms. Takes the endpoint's own order, excludes only our own domains |
| `b4_tools/bench_measure.py` | Backlinks, organic footprint, 50-page crawl, page metrics, home page audit, Lighthouse. Caches everything |
| `b4_tools/bench_probe.py` | Free: what each domain serves to GPTBot, ClaudeBot and PerplexityBot, and what schema its home page publishes |
| `b4_tools/bench_report.py` | Writes both deliverables. Free and byte-deterministic |
| `b4_tools/raw_bench/` | 69 cached responses plus 5 extracted home page screenshots. The evidence, kept |
| `22092026_2pager/competitor_benchmark.md` | The read, 136 lines |
| `22092026_2pager/competitor_benchmark.json` | Every measured cell, with endpoint and pull date |

Extended in `dfs_client.py` (and the skill copy): `EmptyResult` and `ShapeRejected` split out of
`NotProven`, cost recorded on the failure path, and an `on_envelope` hook that caches the raw
response before any shape check.

## Green

- **Spend: USD 0.2704 measured, 40 ledger rows, of the USD 8.00 cap.** Reconciled against the
  DataForSEO account balance to the cent (49.393428 to 49.122984).
- **Determinism:** two regenerations of the report, identical sha256 `3189e60a…`, zero new calls.
- **Copy:** 0 em dashes, 0 banned words, 0 "not just X but Y". 136 lines, under the 300 cap.
- **Selection is checkable:** all 50 returned domains stored with per-term positions, so the cut
  can be argued with.

## The findings

1. **We are not in the list at all.** 50 domains came back for the 22 Dutch terms that carry real
   demand. Neither spandesign.nl nor the new site is one of them.
2. **The SERP picked three acoustic companies**: `akoestiekwinkel.nl` (rating 936),
   `easy-noisecontrol.nl` (839), `mvkantoor.nl` (642). Not one stretch-ceiling company in the top
   three. B4-1 predicted exactly this and the prediction was written down before the call.
3. **Plameco placed 8th**, with the second best average position in the whole list at 2.4. The
   first stretch-ceiling domain is `spanplafondtotaal.nl` at 7.
4. **The authority gap is the real loss.** spandesign.nl has 38 referring domains and 72 organic
   keywords. The weakest competitor has 371 and 845. Code does not close this.
5. **The old site is thin**: a median of 94 words per crawled page against 705 and 957.
6. **Our new site publishes the fewest schema types of anyone measured**, two against four and
   five. `Organization`, `WebPage` and `BreadcrumbList` are missing from the home page. Cheap to
   fix, and it goes to B4-4.
7. **Where we win is speed**: Lighthouse mobile 98 / 100 / 100 against 41 and 51. It belongs
   after the losses and it does not outrank 761 referring domains.

## Four traps hit, all four now lessons and all four folded into the skill

- **L40:** a paid call was billed, rejected by our own shape check, and never reached the ledger.
  Cost is now recorded on the failure path, and the raw envelope is cached before the check.
- **L41:** three endpoints nest three different ways, and a broad `except NotProven` would have
  published our wrong field names as "no data for this competitor". `EmptyResult` and
  `ShapeRejected` are now separate types; only the first may ever be cached.
- **L42:** `on_page/task_post` bills the full page reservation and refunds what it does not
  crawl, so the ledger over-reported by 8%. Ledgers are now reconciled against the account.
- **L43:** a regex over HTML attributes reported that a competitor publishes no structured data.
  It publishes four types in an unquoted `<script type=application/ld+json>`.

**And three near-misses of the same family**, each caught before it reached the page: Lighthouse
scoring a Cloudflare 403 challenge as "SEO 40", a crawl blocked by a 403 reported as
"onpage_score 0", and a hand-written sentence giving Plameco a best-in-list position it does not
hold. Every one was our instrument's artefact about to be printed as a fact about someone else.

## Next step

B4-3: re-measure our own site on the re-derived query set, across Claude, ChatGPT and Gemini,
reported per assistant and never averaged. Budget remaining: **USD 48.09** of the USD 50 batch cap.
