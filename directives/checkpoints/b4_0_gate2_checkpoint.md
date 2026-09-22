# B4-0 checkpoint, Gate 2: DataForSEO, the keys, the ledger, the skill

**Date:** 22-09-2026 · **Slice:** B4-0 · **Status:** partially blocked, on one action only Kaushik can take.

## Built

`directives/checkpoints/b4_tools/`, a `uv` venv on Python 3.13.14 with `dataforseo-client==2.1.7`
(version resolved from the PyPI registry, not from a README, per speed rule 7).

| File | What it is |
|---|---|
| `ledger.py` | The spend ledger. `reserve()` refuses a call before it crosses a cap; `record()` writes the row after |
| `model_rates.py` | Per-token rates with a source url, an `as_of` date and a `confirmed` flag |
| `dfs_client.py` | Auth, the lazy API loader, and `unwrap()`, the single definition of "this actually answered" |
| `check_account.py` | The free `appendix/user_data` call. Run it first, always |
| `prove_dataforseo.py` | The four families, each with a real target and a real required field |
| `prove_models.py` | A real completion from OpenAI and from Gemini |
| `spend_ledger.jsonl` | Three rows so far, USD 0.0067 of the USD 2.00 slice cap |

Skill at `~/.claude/skills/dataforseo-seo/` (SKILL.md, README.md and the three modules copied
verbatim), symlinked into `.claude/skills/dataforseo-seo`. It is listed and invocable.

## Green

- **Auth:** `check_account.py` PASS. Login `kaushik@buloop.com`, balance **USD 51.00**, nothing spent.
- **OpenAI:** PASS, real completion from `gpt-5.5`, 58 in / 299 out tokens.
- **Gemini:** PASS, real completion from `gemini-3.1-pro-preview`, 55 in / 67 out tokens.
- **Ledger:** cap enforcement tested against a throwaway file. Allows 0.05 under the cap,
  refuses 0.50 over it without making a call, rejects a `basis` that is neither measured nor estimated.
- **Secrets:** no key-shaped token in any tracked file. `.venv` and `.env.local` both confirmed ignored.
- **Typo fixed:** `DATAFORSRO_API_PASS` renamed to `DATAFORSEO_API_PASS` in the gitignored `.env.local`.

## All five DataForSEO checks pass

`prove_dataforseo.py` exit 0, one run, 22-09-2026, after Kaushik verified the account.

| Family | Result | Cost |
|---|---|---|
| Keywords Data | `spanplafond` **6600/mo**, `akoestisch plafond` **1600/mo** (cpc 3.08 and 3.65). `spanplafond zwembad` returns a row with a null volume, which is itself a finding | USD 0.0900 |
| DataForSEO Labs | 10 keyword ideas returned. **The rows are junk, see below** | USD 0.0132 |
| On-Page instant | spandesign.nl 200, onpage_score 100.0, 20 internal links | USD 0.0001 |
| On-Page crawl | posted, polled, **10 pages crawled**, onpage_score **92.98**, 0 broken links, 21 of 57 checks firing, no http2 | USD 0.0015 |
| Backlinks | rank 100, **65 backlinks, 38 referring domains**, 26 IPs, first seen 2023-11-14 | USD 0.0240 |

**Ledger: USD 0.2608 measured + USD 0.0067 estimated = USD 0.2675 of the USD 2.00 slice cap.**
That covers the failed attempts and three full runs, so B4-1 inherits effectively the whole budget.

## Four things that cost time, all now in the skill

1. **40104 does not clear instantly.** After verification the same request returned 20000 on 2 of 8
   attempts for several minutes; the flag propagates node by node. `dfs_client.raw()` carries a
   bounded retry on that status alone and logs every time it fires.
2. **`dataforseo-client` 2.1.7 cannot parse a real `on_page/summary`.** It types
   `PageMetrics.onpage_score` as `int` and the API returns `92.98`, so pydantic raises on a valid
   HTTP 200. The crawl poll runs on the raw path; the typed client stays everywhere it works.
3. **`pages_crawled` is a decoy at the top level, always null.** The real value is
   `crawl_status.pages_crawled`. My first read of it reported a successful 10-page crawl as
   "zero pages crawled" and pointed at robots.txt, a problem that did not exist. Lesson L37.
4. **Labs `keyword_ideas` is the wrong endpoint for B4-1.** Seeded with `spanplafond` it returned
   `kunststof`, `spotjes`, `gamma verf`, `gamma assortiment`, `schimmel`: a DIY chain's product
   range, not this market. It returns ad-group category neighbours, not seed variants. B4-1 must
   use `keyword_suggestions` (terms containing the seed) and `related_keywords` instead, and
   eyeball the first ten rows before building a query set on them.

## Two findings for the batch, not for the tooling

1. **`spanplafond` 6600/mo and `akoestisch plafond` 1600/mo are real, substantial Dutch demand.**
   But `spanplafond zwembad`, one of the six queries locked at P-1, came back with a **null
   volume**. If that holds under the fuller B4-1 run it means a locked target query has no
   measurable demand, which is exactly the kind of thing B4-L18 exists to catch and B4-L20 says
   we disclose first. Do not soften it.
2. **spandesign.nl already holds 38 referring domains and a domain rank of 100, first seen 2023.**
   That is a real asset and it belongs to the old site. It strengthens the case for keeping every
   old url alive on a 301 (site job 5) and it is a number Michael can verify himself.

## Two findings from the model keys

1. **`gemini-2.5-pro` is closed to new keys.** It 404s naming `gemini-3.1-pro-preview` as the
   replacement, so B4-3's Gemini leg runs on a preview by necessity. The exact model id is
   recorded beside every score, so a rerun on a different model reads as a different measurement
   rather than silent drift.
2. **Asked independently what a supplier page must state to be worth citing for "akoestisch
   plafond kantoor", `gpt-5.5` and `gemini-3.1-pro-preview` named the same single thing: a
   measurable absorption value (alpha-w or NRC).** That value is still unanswered on Michael's
   list. Two assistants independently say it decides whether the page is quotable at all.

## Next step

B4-1: keyword research and sector validation, using `keyword_suggestions` and `related_keywords`
rather than `keyword_ideas`. Budget remaining: USD 49.73 of the batch cap.
