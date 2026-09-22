# B4-3 checkpoint: our site re-measured, across three assistants

**Date:** 22-09-2026 · **Slice:** B4-3 · **Status:** ✅ built, self-audited, verified and committed as `9928302`.

## Built

| File | What it is |
|---|---|
| `b4_3_tools/queries_b4.py` | The 36 queries: B4-1's 30 derived terms plus the 6 locked at P-1 as a continuity block. Volumes READ from `keyword_research.json`, never retyped. Every row carries the page we say should win it and a sentence saying why. No network |
| `b4_3_tools/pages_b4.py` | Fetches the 13 distinct pages off the live Fly host and spandesign.nl. Schema read with `html.parser`, never a regex (L43). Crawler access tested by a real fetch under each bot's own token |
| `b4_3_tools/assistants.py` | Claude, ChatGPT and Gemini behind one call. System prompt, question template and the five-fact score IMPORTED from `p1_tools/aeo_probe.py`, so the continuity block is a real comparison. Unreached is a third state, never a zero |
| `b4_3_tools/probe_b4.py` | The 150-cell matrix. Every response cached before it is scored |
| `b4_3_tools/rank_shape.py` | One cheap call to LOOK at `ranked_keywords` before writing code against it (L37, L41) |
| `b4_3_tools/rank_b4.py` | Where both domains actually rank, one call instead of thirty |
| `b4_3_tools/report_b4.py` | Writes the read. Free and byte-deterministic. No mean anywhere in it |
| `b4_3_tools/dryrun_render.py` | Scaffolding that renders the report off the partial cache while the paid matrix is still running. It caught two report defects 40 minutes before the run finished (L45) |
| `b4_3_tools/raw_b4_3/` | 156 files, 1.1 MB: 150 cells, the rank envelopes, the page cache and the run log |
| `22092026_2pager/seo_audit_b4.md` | The read, 224 lines |
| `22092026_2pager/probe_b4.json` + `rank_b4.json` | Every measured cell, with endpoint, model id and pull date |

## Green

- **150 of 150 cells bought. Zero unreached**, across all three vendors.
- **Spend: USD 0.0450 measured plus USD 1.3367 derived, USD 1.3817 of the USD 6.00 slice cap.**
  Reconciled against the DataForSEO balance with **zero variance**: 49.122984 to 49.077984 is
  exactly USD 0.045000, and the ledger says 0.045000.
- **Determinism:** two renders, identical sha256 `0da290fb…`, zero new calls.
- **Copy:** 0 em dashes, 0 banned words, 224 lines under the 300 cap.
- **Both languages:** 6 Dutch pages and 5 English pages of ours, plus 2 Dutch pages of the old site.

## The findings

1. **The live site ranks for 72 keywords in Google's top 100 and not one is a query in this set.**
   Checked against the complete list, so it is a count and not a sample.
2. **What it ranks for is other people's buildings.** Its three best positions, 3, 4 and 10, are for
   a butcher in Tilburg. Four of the 72 contain a product word, at positions 43, 48, 70 and 70.
3. **On our pages exactly one of the five facts fails, and it fails on four pages.** All three
   assistants missed the company name on `/akoestische-oplossingen/`, `/en/acoustic-solutions/`,
   `/branches/zwembad/` and `/en/sectors/swimming-pool/`. On each, "SPANdesign" appears once, inside
   `info@spandesign.nl`, and nowhere in the text. Pages that name it in a sentence score 5 of 5.
   **This is B4-4's cheapest win: one sentence of copy per page.** Logged as issue #21
   (filed as #19 and renumbered by B4-4: B4-2 had already used #19).
4. **On the old site the failing fact is proof, on 30 of 30 answers.** Its product pages name no
   building they have ever worked in. That is the reference grid the new site was built around.
5. **The continuity block scores better than the real set and it is not a win.** The six P-1 queries
   get 6 of 6 would-cite from Claude because the site was built for them, and four of them are
   searched too rarely to appear in Google's database at all.
6. **The three assistants disagree, which is why averaging was forbidden.** Would-cite on our pages:
   Claude 28 of 30, ChatGPT 23, Gemini 24. One mean would have hidden a 5-point spread.
7. **The gap every model named independently is price**, 65 answers, then technical specification 57,
   lead time 40, and a measured acoustic value 25. Three of those four are blocked on Michael.

## Deferred, named rather than dropped

**B4-L19 screenshots.** Text logs are kept, images are not. Kaushik moved them to B4-5 so they can be
framed against the finished document layout.

## Next step

**Done: B4-4 closed both of the gaps that were ours, commit `cf281b0`.** The four pages now name the
company and the home page publishes 6 schema types. The re-run moved 32 cells up and 0 down.
**One correction to this checkpoint's finding 6:** the per-assistant would-cite totals above carry
run-to-run noise. B4-4 measured the same question three times against an unchanged page and got
cite=true 1 of 3 on Claude and 1 of 3 on ChatGPT, with the score 5 of 5 every time. See known issue
 #22; B4-5 must lead with the score.

Original next step:

B4-4: remediation. The company-name sentence on four pages is ours and cheap. The schema gap B4-2
found on the home page is ours. Price, lead time and the acoustic value are Michael's and are named
as losses, never invented. Budget remaining: **USD 46.73** of the USD 50 batch cap.
