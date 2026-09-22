# Decisions log — batch 4, part 2 (older tranche: the probe and rounds 1 to 5)

> Split from [`decisions_log_b4_2pager.md`](decisions_log_b4_2pager.md) on 22-09-2026 under CLAUDE.md
> principle 13 (every `.md` at most 300 lines). Part 1 carries the framing and rounds 6 to 9 and is the
> file to read first. This part holds the pre-interview probe and the first five question rounds.

| Second domain Michael named (28:31) | https://spandesign.pro 200. **Never looked at by us** |
| Measured SEO proof | Real and strong. Lighthouse SEO 100 on 7 page types x 2 widths, accessibility 100, performance 97 on Fly, structured data 14/14, extractability 48/48, AI answers 30/30 cited 6/6 vs spandesign.nl's 16/20 cited 2/4. `02092026_landing_page/seo_audit_before.md`, `seo_audit_after.md`, `p2_before_after.md` |
| The measuring script | `directives/checkpoints/p1_tools/seo_audit.py`, one shared target set, before and after cannot drift |
| The six target groups | Real, and they come from Michael's own meeting: `BRANCHES` in `app/src/lib/taxonomy.ts` = zwembad, kantoor, school, hotel-horeca, museum-cultuur, zorg |
| SEO technique research | `01092026_spandesign_site/seo_aeo_research.md`, 5 techniques, each with a first-party before/after number, 17 sources all read. This is case-study evidence about **other people's sites** |
| **Keyword research for SPANdesign** | **DOES NOT EXIST.** `research_raw/` is the technique case studies, not a keyword study. Kaushik told Michael at 46:21 that Apify had already scraped the Dutch and English words people search and that he has the exact list. No such artifact is in the repo |
| **Competitor benchmark** | **DOES NOT EXIST.** Michael's sharpest question was "what are the best performing websites?" (31:22). Every comparison we hold is against spandesign.nl, which is Michael's own old site, not a competitor |
| API keys available | `.env.local` at repo root: `APIFY_KEY`, `ANTHROPIC_KEY`, `APOLLO_API_KEY`, `MILLION_VERIFIER_KEY`, `ZERO_BOUNCE_KEY` |
| Scrapegraph-ai | Not installed. P-1 deviated and called the Anthropic API directly (B3-L4 deviation, recorded) |
| Calculator | Named inside the EUR 925 scope at 27:00. **Not built, not in any slicing plan** |
| Price gate | Known issue #15 still open. `pricing.json` `michael_confirmed: false`. A test blocks any non-preview host |

**The one risk that outranks every other in this batch.** Michael's entire objection is trust. A document that
carries a claim we cannot show him the working for does more damage than a document that is short. CLAUDE.md
principle 6 and lesson L5 already forbid inventing a fact; here the stakes are the deal itself. Two claims made
verbally on the call are currently unbacked on disk: the keyword list and the top-three-competitor study. This
batch either does that work for real, or the document does not claim it.

## Questions and answers

### Round 1 — 22-09-2026

**B4-Q1. Deadline.** Michael's tentative Wednesday is 23-09-2026. When must the document reach him?
`Default: end of this week.`
**B4-A1 — no hard date, quality wins.** The meeting moves rather than the document shrinking. Kaushik's reasoning
is the one the transcript supports: Michael said "I need to be confident first" (38:02) and a thin document loses
the deal more surely than a late one. **Consequence for the plan: research runs before the writing, and the
remediation slice is inside this batch, not deferred.**

**B4-Q2. Batch scope.** Document only, or research and benchmark and document and fix?
`Default: research to benchmark to doc to fix.`
**B4-A2 — full V&V: research, benchmark, document, then fix what we lose on.** This is the directive's own fourth
bullet ("we will also be making changes in case the results say the analysis is not up to mark yet") taken
literally. It also closes the two unbacked verbal claims properly instead of writing around them.

**B4-Q3. What Michael can verify, given the site is `noindex`.** A Google ranking cannot be checked on a preview
that tells Google to stay out. `Default: two-stage.`
**B4-A3 — two stages, stated plainly in the document.**
- **Stage 1, today, paste-a-link, he runs it himself:** PageSpeed Insights, Google Rich Results Test, Schema.org
  validator, and asking ChatGPT / Claude / Perplexity one of the six target questions with our page given to it.
- **Stage 2, only after the domain switches:** Google ranking position, Search Console clicks and impressions,
  indexed-page count.
The document must say which is which. Promising a ranking check he cannot run this week is the exact black box he
rejected. **Not chosen: flipping the preview to indexable** — it would publish a second copy of Michael's content
on a domain he does not own while spandesign.nl is still live, which risks the 25 years of history that S-2's
byte-identical url decision exists to protect.

**B4-Q4. How the top three competitors get chosen.** `Default: let the Dutch SERP decide.`
**B4-A4 — the SERP decides, not us.** Apify scrapes Google NL for the six locked target queries; the three domains
that rank across them become the benchmark set; `p1_tools/seo_audit.py` then measures them on exactly the checks it
measures us on. Defensible to Michael in one sentence: we did not pick them, Google did. Recorded risk: if the SERP
returns consumer players (Plameco and similar, the brief's named anti-reference) they still go in the table, because
excluding an inconvenient result is the thing that would destroy the document's credibility.

### Round 2 — 22-09-2026

**B4-Q5. Search volume.** Apify returns SERP results, autocomplete and "people also ask", which are real demand
signals but not monthly volumes. Volumes need a paid API or Michael's own Google Ads account.
`Default: no volumes, rank by SERP evidence.`
**B4-A5 — buy the volumes from a paid API.** Kaushik overrode the default. Reasoning that fits the transcript:
Michael named Answer the Public and Ubersuggest at 33:57, so he already thinks in volume numbers, and "how many
times certain types of words are filled in by customers" (33:20) is a volume question asked in plain words. A
keyword table with no number next to it would read as the thin version of exactly what he asked for.
**Conditions this decision inherits:** the provider, the spend cap and the account are still open (see round 3);
every volume printed in the document must name its source and its date, because a volume is a derived claim and
principle 6 applies to it like any other.

**B4-Q6. The acceptance table.** Michael made the EUR 925 contingent on metrics he can challenge (37:12, 37:27).
`Default: yes, a numbered table.`
**B4-A6 — yes. A numbered pass/fail acceptance table is the spine of the document.** Every row carries four
columns: the metric, the threshold, **how Michael checks it himself**, and our current reading. He is explicitly
invited to strike or move any threshold. This is the single element that converts "black box" into "quantifiable
and qualifiable scope", which is the sentence the whole batch exists to answer.

**B4-Q7. The results claim.** He asked for "the results that it's going to bring" (41:00). We hold no forecast for
his site. `Default: no forecast.`
**B4-A7 — no forecast.** The document states what is measurable about the site today, then shows the case-study
numbers from `seo_aeo_research.md` clearly labelled as other companies' self-reported results, and says plainly
that nobody can promise a ranking. CLAUDE.md principle 6 and L5 already require this; here it is also the
persuasive move, because Michael has been sold a forecast before and it is the thing he distrusts.

**B4-Q8. The commercial questions.** Ownership, exit, hosting and data rights were his first objection (12:09) and
are not SEO. `Default: separate one-pager alongside.`
**B4-A8 — a second, separate one-pager, sent in the same email.** Keeps the SEO document at two pages and at the
reading level asked for, and gives the commercial answers a clean page of their own: who owns the code, the GitHub
access, the 45-day handover clause Kaushik described at 25:09, the NDA, EU hosting, and what happens to the data if
they part ways. Silence on this would read as evasion, since he raised it first.

### Round 3 — 22-09-2026

**B4-Q9. Which paid volume source, and what cap?** `Default: try the Apify actors first.`
**B4-A9 — DataForSEO, USD 50 deposit.** Kaushik overrode the default and chose the reliable route over the cheap
one. Consequences folded into the plan: DataForSEO becomes a **Gate 2 install with its own verification** (the
Google Ads search-volume endpoint returning real NL volumes for a known term, not a 200 response), the account and
deposit are Kaushik's action, and the credentials live in `directives/checkpoints/b4_tools/.env`, gitignored, never
in `app/` — the same rule P-1 followed for the Anthropic key.

**B4-Q10. Delivery format.** `Default: PDF via make-pdf.`
**B4-A10 — PDF, built with the `make-pdf` skill, markdown source versioned in the repo.** Reads on his phone,
prints, attaches to an email, and signals an engineering deliverable rather than a pitch. The markdown staying in
`directives/22092026_2pager/` means the next revision is a diff, not a rewrite.

**B4-Q11. The calculator, named inside the fixed fee at 27:00 but never built.** `Default: name it as in-scope,
not built, and say what it needs from Michael.`
**B4-A11 — OVERRIDDEN. No pricing in this document.** Kaushik: "dont mention pricing in this doc". The calculator
is only nameable by way of the fee scope it belongs to, so it comes out with it. The document does not enumerate
deliverables, does not price anything and does not reference the EUR 925.

**B4-Q12. The price band published on the preview site (known issue #15).** `Default: leave visible and ask him
to confirm.`
**B4-A12 — OVERRIDDEN, and it needs a disambiguation.** Kaushik: "no pricing or investment.. only what earns
credibility". Taken as the governing rule for the whole document: **it contains nothing about money.** No fee, no
investment, no commercial terms, no deliverable list. It contains the strategy, the research, the measurements,
the comparison and the instructions for checking all of it. That is the entire remit.
**Open, carried to round 4:** the question as asked was about a *different* price, the EUR 20k to 250k project
band the website itself publishes on the preview Michael will click into. That is known issue #15 and it does not
disappear because the document is silent about money. Re-asked below.

### Round 4 — 22-09-2026

**B4-Q13. The price band the WEBSITE publishes** (EUR 20k to 250k, known issue #15), as distinct from any fee.
`Default: hide it before he gets the link.`
**B4-A13 — leave it.** It is Michael's own number from the meeting at 12:33, it is site content rather than a fee,
and P-2 measured a real answer-first gain from it on six pages. The document stays silent about money; the site
keeps the band. **Known issue #15 stays OPEN and still blocks S-6** — this decision says nothing about go-live, only
about not touching the preview before Michael reads it.

**B4-Q14. Page budget.** An acceptance table plus a competitor comparison plus a keyword table plus verification
steps do not fit two pages at a fifth-grade reading level. `Default: two-page core plus a labelled appendix.`
**B4-A14 — let it run to four or five pages, one document, no appendix split.** Kaushik's call. Michael said "1-2
page" once but said "I need to read what you are thinking" (39:00) and "I need to be confident first" repeatedly,
and he is a man who has built four platforms and shipped a 2.2-million-euro one. Depth is the thing he is short of,
not brevity. **Constraint this puts on the writing:** at four to five pages the fifth-grade reading level and the
one-idea-per-paragraph discipline stop being nice and become the only thing keeping it readable.

**B4-Q15. Which query set the acceptance table uses.** The six were locked at P-1 and every number we hold uses
them. `Default: re-derive from the research, then re-measure.`
**B4-A15 — re-derive, then re-measure.** The keyword research picks the queries and `seo_audit.py` runs again over
the new set, so every number in the document describes the queries the document claims matter. This answers his
sharpest strategic point directly: "the intelligence is in the research prior, and without you asking me what type
of clients I would like, which industries, you cannot build the most effective website" (39:00). Costs one extra
measurement pass and is worth it. **If the research confirms the original six, that is a finding and the document
says so** rather than quietly reusing them.

**B4-Q16. The separate ownership one-pager.** `Default: yes, fee-free.`
**B4-A16 — yes, and it stays fee-free.** Who owns the code, where it lives, the 45-day handover clause, the NDA,
EU hosting, and what happens to the data if they part ways. No numbers. Ships in the same email as the SEO
document, as its own PDF.

### Round 5 — 22-09-2026

**B4-Q17. Tool transparency, against his hardest line:** a friend typed "pimp my website" into Claude and got
perfect SEO, "so that's not the intelligence" (39:00). `Default: name everything and beat the objection head-on.`
**B4-A17 — name everything, and answer the objection directly.** Claude Code, the skills, Apify, DataForSEO,
Lighthouse, all named with links so he can run them himself. Then the section that does the actual work: the six
sectors taken from his own meeting, the keyword study and the competitor benchmark — the research a one-line
prompt cannot produce. He is right that the tool is not the intelligence, and the document agrees with him in
writing before making its case. Conceding his point is what makes the rest credible.

**B4-Q18. Language.** `Default: English only.`
**B4-A18 — English only, both documents.** As the directive says. Dutch keywords still appear in Dutch inside the
tables, because a Dutch keyword translated into English stops being the thing being measured.

**B4-Q19. spandesign.pro**, his second live domain (28:31), never examined. `Default: measure it, one line.`
**B4-A19 — out of scope for batch 4.** Keeps the batch tight. **Logged as backlog X-7**, because two live domains
owned by one company selling the same thing can compete for the same words, and that is a real question someone
should answer before go-live.

**B4-Q20. Which writing rules apply.** This is BuLoop writing to a client, not SPANdesign site copy, so principle
9 does not transfer wholesale. `Default: mechanical rules yes, voice is Kaushik's own.`
**B4-A20 — keep the mechanical bans, drop the voice.** No em dashes, none of the banned words, no rule-of-three
padding, no Title Case headings. Run `humanizer`, and **measure the reading level with a Flesch-Kincaid script**
rather than asserting it, because "fifth grade" is a number and a number in this repo gets measured (L1). Voice is
Kaushik to Michael: direct, plain, technical where it has to be.

