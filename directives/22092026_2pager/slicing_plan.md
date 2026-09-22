# Slicing plan, batch 4: the SEO proof document for Michael (`22092026_2pager`)

> **Gate 1 output, 22-09-2026. LOCKED by Kaushik 22-09-2026** ("Lock the slicing plan, then run B4-0").
> Directive: [`22092026_2pager.md`](22092026_2pager.md) · Source: [`meeting_notes_1.md`](meeting_notes_1.md)
> Decisions: [`decisions_log_b4_2pager.md`](decisions_log_b4_2pager.md) + [`part 2`](decisions_log_b4_2pager_part_2.md)
> Sits alongside S-6 go-live, which stays ⏳ and is still blocked on Michael.
> Rule: one slice per session. Kaushik verifies every slice. No code before Step 0 of that slice.
> **Legend:** ⏳ PENDING · 🟡 IN PROGRESS · ✅ DONE · ❌ BLOCKED · 🗄️ BACKLOG

## What this is, in plain words

Michael turned down the big proposal on 21-09-2026. He did not turn down Kaushik. He turned down a black box: he
will not commit to something he cannot take apart and check. He agreed to one small job instead, and he made it
conditional on SEO results he can define up front and verify with his own hands afterwards.

This batch produces the document that decision hangs on. It is not a pitch. It contains no money at all. It is a
verification and validation report: here is the strategy, here is the research behind it, here are the numbers,
here is how the site compares to the three sites Google says are winning, and here is exactly how you check every
one of those claims yourself.

It opens by listing everything wrong with what we have built, before it says one good thing.

## Roadmap tracker

| # | Slice | Source | Status | Gate / Evidence |
|---|---|---|---|---|
| B4-0 | Gate 2: DataForSEO client, key verification, spend ledger, the house skill | B4-L24, B4-L25 | ✅ | `prove_dataforseo.py` exit 0, one run: Keywords Data (`spanplafond` 6600/mo) · Labs · On-Page instant · On-Page crawl (10 pages, onpage_score 92.98) · Backlinks (38 referring domains). OpenAI `gpt-5.5` + Gemini `gemini-3.1-pro-preview` real completions. Ledger USD 0.2675 of USD 2.00. Skill `dataforseo-seo` symlinked and invocable. [checkpoint](../checkpoints/b4_0_gate2_checkpoint.md) |
| B4-1 | Keyword research, sector validation, re-derived query set | B4-L5, B4-L12, B4-L18 | ✅ | [`keyword_research.md`](keyword_research.md) + [`.json`](keyword_research.json), 240 lines, every volume with endpoint and pull date. **4 of the 6 P-1 queries have no measurable volume.** Sectors: offices 840/mo and hotels 250/mo real; pools 70, schools 20, museums 20, care 20 thin. `akoestische panelen` 22,200/mo is the missed product. USD 1.3458 of the USD 6.00 cap, 72 calls. [checkpoint](../checkpoints/b4_1_keyword_research_checkpoint.md) |
| B4-2 | Competitor benchmark: who wins, and on what | B4-L4, B4-L24 | ✅ | [`competitor_benchmark.md`](competitor_benchmark.md) + [`.json`](competitor_benchmark.json), 136 lines. `serp_competitors` over the 22 Dutch terms picked **akoestiekwinkel.nl, easy-noisecontrol.nl, mvkantoor.nl**, all acoustic, no stretch-ceiling company. **Neither of our domains appears in the 50 returned.** Authority gap 38 referring domains against 371 to 910. USD 0.2704 of the USD 8.00 cap, reconciled to the account balance. Commit `997ef40`. [checkpoint](../checkpoints/b4_2_competitor_benchmark_checkpoint.md) |
| B4-3 | Re-measure our site on the new queries, across 3 AI assistants | B4-L12, B4-L16 | 🟡 | [`seo_audit_b4.md`](seo_audit_b4.md), 224 lines, + [`probe_b4.json`](probe_b4.json) and [`rank_b4.json`](rank_b4.json). **150 of 150 cells, zero unreached**, three columns, never averaged. **spandesign.nl ranks for 72 keywords and none of the 36.** Exactly one fact fails on our side, the company name, on four pages. USD 1.3817 of the USD 6.00 cap, reconciled to the account with zero variance. Screenshots (B4-L19) moved to B4-5. **Verify pending, not committed.** [checkpoint](../checkpoints/b4_3_seo_audit_checkpoint.md) |
| B4-4 | Remediation, then redeploy so the live preview matches the document | B4-L17 | 🟡 | Both gaps that were ours are closed in code. **Issue #21:** all ten product and branch pages in both languages now name SPANdesign in prose, `SPANdesign BV` heads the ContactBlock address inside `<main>` on every page, and `attribution.test.ts` makes it a build failure. **Issue #20:** home page **2 → 6** schema types, past the old WordPress's 5 and the best competitor's 4, with **no one-item BreadcrumbList** because a one-stop trail states nothing true. Price, lead time and the acoustic value stay named losses. `pnpm verify` exit 0, 72 tests, sweep clean over 208 page/width combos. **Deployed, and the re-run on the live host bought all 108 new-site cells: 32 up, 0 down, all 32 on the four pages.** Every assistant now 36/36 at 5 of 5. **Would-cite fell by one on Claude and it is the instrument, measured: 1 of 3 on a re-ask against an unchanged page. Now issue #22, and B4-5 owes the disclosure.** USD 1.0450 of the USD 3.00 cap. Verify pending. [checkpoint](../checkpoints/b4_4_checkpoint.md) |
| B4-5 | The SEO proof document, confession first | B4-L6 … B4-L23 | ⏳ | PDF. Measured reading level. Zero money. Opens on its own faults. Acceptance table Michael can challenge |
| B4-6 | The ownership one-pager, confession first | B4-A8, B4-A29 | ⏳ | PDF. Names the bus factor, the one-person risk, who owns the code today, who holds the keys |
| S-6 | Go-live (website plan, unchanged) | | ⏳ | still blocked on Michael: price confirmation, copy sign-off |
| X-7 | spandesign.pro: does his second domain compete with his first | B4-A19 | 🗄️ | out of scope for batch 4, answer before go-live |

## Order logic (three axes)

- **User impact.** The document is the deliverable and everything else exists to make it true. But it cannot be
  written before the research it reports, so the research leads and the writing closes. B4-5 is last on purpose.
- **Structural surprise.** B4-0 is by far the riskiest slice: a paid API we have never called, four families of
  it, a Python client we have never installed, and two model keys never used in this repo. It goes first, alone,
  with a stop rule. If DataForSEO does not answer, the batch re-plans rather than improvises around it.
- **Hard dependencies.** B4-0 → B4-1 (queries) → B4-2 (needs the queries to find competitors) → B4-3 (needs both,
  to compare like with like) → B4-4 (needs to know what we lost) → B4-5 (needs final numbers). B4-6 depends on
  nothing and ships in the same email, so it can run any time after B4-0.

## Slice details

### B4-0 — Gate 2: DataForSEO, the keys, the ledger, the skill

**Goals:** Rename `DATAFORSRO_API_PASS` to `DATAFORSEO_API_PASS` and tell Kaushik. Install `dataforseo-client`
in a `uv` venv under `directives/checkpoints/b4_tools/`. Prove **each** of Keywords Data, Labs, On-Page and
Backlinks with a real call returning real data, never a 200. Verify `OPENAI_KEY` and `GEMINI_KEY` by a real
completion each. Write a spend ledger that records cost per call against the USD 50 cap. Build the reusable skill
at `.claude/skills/dataforseo-seo/`.
**Verify:** One printed real result per family, plus the ledger's running total. L14: the tool doing its job.
**Depends on:** nothing. **Stop rule:** if a family will not answer, stop and re-plan; do not substitute Apify silently.

---

### B4-1 — Keyword research and sector validation

**Goals:** Real Dutch and English search volumes, intent and keyword ideas across the six sectors and four
products. Answer the question the whole batch turns on: does each of the six sectors have real search demand, and
is there a sector we are missing. Re-derive the target query set from the data. State the delta from the six
queries locked at P-1, including the case where the data confirms them.
**Verify:** Every number names its endpoint and its date. Sector demand is a count over the exact terms it
describes, not a sample (L1). Kaushik reads the sector verdict before B4-2 starts.
**Depends on:** B4-0.

---

### B4-2 — Competitor benchmark

**Goals:** Labs finds the domains that actually rank for the new query set; the top three become the benchmark,
chosen by the SERP and not by us, including any consumer player we would rather not list. On-Page runs the
technical audit and Lighthouse against those three plus spandesign.nl. Backlinks measures domain authority and
referring domains for all of them. One head-to-head table, every cell a number.
**Verify:** The three are reproducible from the SERP data. Every competitor metric is measured the same way ours
is, or the row says it is not comparable.
**Depends on:** B4-1.

---

### B4-3 — Re-measure us, across three assistants

**Goals:** Extend `p1_tools/seo_audit.py` to the re-derived query set so every number in the document describes
the queries the document claims matter. Extend `aeo_probe.py` from Claude alone to Claude, ChatGPT and Gemini,
same questions, same pages, same scoring, so the AI claim is not us marking our own homework. Capture the
screenshots the document will use, from real runs.
**Verify:** Per-assistant results reported separately, never averaged into one flattering number. Any assistant
that could not be reached is named as unreached, not omitted.
**Depends on:** B4-1, B4-2.

---

### B4-4 — Remediation, then redeploy

**Goals:** Fix every metric where any of the three competitors beat us. That is the hard bar and it is what earns
the phrase "best in class". Where a gap is genuinely blocked on Michael (lead time, acoustic value, his
photographs, the Wenteltrap building), it is named as a loss and as his to close, never quietly dropped and never
invented (L5). Re-run the audit. Deploy to Fly, still noindex, so the numbers in the document match the site he
clicks into.
**Verify:** Before and after on one table, no regressions. Live Fly numbers, not localhost (L28).
**Depends on:** B4-2, B4-3.

---

### B4-5 — The SEO proof document

**Goals:** Four to five pages, English, no money anywhere in it. It opens with Michael's objections and with our
own eight substantive gaps, then makes its case; no positive claim is the first half of a sentence that concedes
in the second. Strategy, research, the head-to-head, the numbered acceptance table with thresholds he can
challenge, the two-stage verification instructions, screenshots of real runs, every tool named with a link. It
closes by asking him to run the checks and to challenge the table.
**Verify:** Flesch-Kincaid measured, not asserted. Copy lint: zero em dashes, zero banned words. `humanizer` pass.
Zero money references. PDF opens and reads on a phone.
**Depends on:** B4-4.

---

### B4-6 — The ownership one-pager

**Goals:** The other half of his objection, answered the same way. It names four real negatives first: Kaushik is
one person plus freelancers, the bus factor if he disappears, Michael does not own the code today, and Kaushik
holds the keys to his data right now. Then the mitigations: the 45-day handover clause, full repository access on
request, a standard Next.js stack any competent developer can pick up, EU hosting in Amsterdam. No fee, no scope
list, no numbers.
**Verify:** Same lint and reading-level checks. Zero money references. Ships with B4-5 as a second PDF.
**Depends on:** B4-0 only by convention; can run any time.

## Locked defaults

| # | Default | Where argued |
|---|---|---|
| B4-L1 | No hard deadline. The Wednesday meeting moves rather than the document shrinking | A1 |
| B4-L2 | Full V&V: research, benchmark, document, then fix | A2 |
| B4-L3 | Verification is two-stage: paste-a-link checks today, ranking only after his domain switches | A3 |
| B4-L4 | The SERP picks the three competitors. We do not, even if the list is unflattering | A4, A32 |
| B4-L5 | Real search volumes, bought. Every volume names its source and its date | A5 |
| B4-L6 | A numbered acceptance table he can challenge is the spine of the document | A6 |
| B4-L7 | No forecast. Measured-now, plus third-party case studies clearly labelled as other people's | A7 |
| B4-L8 | Two documents, both PDF via `make-pdf`, markdown versioned in the repo | A8, A10 |
| B4-L9 | **No money in either document.** No fee, no investment, no deliverable pricing | A11, A12 |
| B4-L10 | The site's own project price band stays on the preview. Known issue #15 stays open | A13 |
| B4-L11 | Four to five pages, one document, no appendix split | A14 |
| B4-L12 | The query set is re-derived from the research, then re-measured | A15 |
| B4-L13 | Name every tool, and concede his "pimping a website is not intelligence" point before answering it | A17 |
| B4-L14 | English only. Dutch keywords quoted in Dutch | A18 |
| B4-L15 | Mechanical copy bans apply; the voice is Kaushik's; the reading level is measured | A20 |
| B4-L16 | Three assistants: Claude, ChatGPT, Gemini, reported separately | A21 |
| B4-L17 | Hard bar: any metric a competitor beats us on triggers a fix. Blocked-on-Michael gaps become named losses | A22 |
| B4-L18 | The six sectors are validated against real demand, not assumed | A23 |
| B4-L19 | Screenshots of real tool runs, not descriptions of them | A24 |
| B4-L20 | **Confession first.** Every "but" runs negative then positive, never the reverse | D25 |
| B4-L21 | Do not raise the overstatement. Date everything honestly, and never imply the research predates the build | A26 |
| B4-L22 | Every substantive gap is disclosed by us, not discovered by him | A27 |
| B4-L23 | Paraphrase his concerns. No transcript quotes with timestamps | A28 |
| B4-L24 | DataForSEO: all four families, USD 50 cap, a ledger row per call, credit reserved for the go-live re-measure | A33 |
| B4-L25 | The DataForSEO skill is built once and reused across clients | A34 |
| B4-L26 | The document asks two things: run the checks, challenge the table. Preview link given, repository offered | A30, A35 |
| B4-L27 | spandesign.pro is out of scope, and becomes backlog X-7 | A19 |

## Decision to slice coverage

| Decision | Slice |
|---|---|
| A1 deadline, A2 batch scope | shape of the whole plan |
| A5, A9 volumes · A23 sector validation · A15 query set | B4-1 |
| A4, A32 competitor selection and instrument · A33 API families | B4-0, B4-2 |
| A21 three assistants | B4-0 (keys), B4-3 (probe) |
| A22 remediation bar | B4-4 |
| A3 two-stage verification · A6 acceptance table · A7 no forecast · A11, A12 no money · A13 price band · A14 pages · A17 tools · A18 language · A20 writing rules · A24 evidence · D25, A26, A27, A28 confession first · A30, A35 the close | B4-5 |
| A8, A29 ownership | B4-6 |
| A10 PDF | B4-5, B4-6 |
| A34 house skill | B4-0 |
| A19 spandesign.pro | X-7, backlog |

## Risks this plan is carrying on purpose

1. **The sector validation may embarrass the build.** If B4-1 shows two of the six sectors have almost no search
   demand, the document says so. That is the point of doing it, and hiding it would destroy the one thing the
   document is for.
2. **We may lose a row to a competitor we cannot beat.** A 20-year-old domain can outrank us on authority no
   matter how good the code is. B4-L17 forces the fix where a fix exists; where none does, the row is reported
   as a loss with the reason. A table with no losses in it is not credible anyway.
3. **USD 50 goes quickly on a per-request API told to go deep.** Hence the ledger in B4-0 and the reserved credit
   for the go-live re-measure.
4. **Michael may read the confession list and simply decline.** Accepted. He has already declined the version
   with no confession list, and he said plainly that he is willing to buy but needs to know what he is buying.
