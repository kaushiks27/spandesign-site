# Decisions log — batch 4, the SEO proof document for Michael (`22092026_2pager`)

> Gate 1 interview for the directive [`22092026_2pager.md`](22092026_2pager.md), opened 22-09-2026 BEFORE the first
> question (CLAUDE.md Gate 1). One question at a time, each with a `Default:`. Every answer is recorded here verbatim
> in substance, with the conflict check against CLAUDE.md invariants where one applies.
> Output of this session: [`slicing_plan.md`](slicing_plan.md) in this folder.

## Why this batch exists

Michael rejected the growth-partner proposal on 21-09-2026. He did not reject Kaushik. He rejected a black box:
"I need a quantifiable and a qualifiable scope so that I can put my head around it" (38:02). What he agreed to instead
is one small job at a fixed EUR 925 — website, lead-capture quiz, calculator — and he made it **contingent on
pre-agreed SEO metrics that he can challenge before he signs and verify himself afterwards** (37:12, 37:27).

The document this batch produces is the prerequisite for that decision. It is not marketing. It is, in his own frame
and Kaushik's own words at 41:00, "a product verification and validation report".

## What the probe found before the first question (22-09-2026)

| Thing | State on disk |
|---|---|
| Site, built and deployed | https://spandesign-site.fly.dev 200. 104 public urls, NL at `/`, EN at `/en/`. **`noindex` + `Disallow: /` by design** |
| Old site | https://spandesign.nl 200, still live |
## What the probe found, and rounds 1 to 5

Moved to [`decisions_log_b4_2pager_part_2.md`](decisions_log_b4_2pager_part_2.md) when this file passed 300
lines (principle 13). That part holds the state-of-disk probe table and answers **B4-A1 to B4-A20**: the
deadline, the batch scope, two-stage verification, how the competitors get chosen, the search-volume source,
the acceptance table, the no-forecast rule, the separate ownership page, the page budget, the re-derived
query set, tool transparency, English only, spandesign.pro out of scope, and the writing rules.

## Questions and answers, continued

### Round 6 — 22-09-2026

**B4-Q21. The AEO probe asks Claude whether our pages answer the target questions, and Claude is also our build
tool.** Michael could fairly call that marking our own homework. `Default: test across three assistants.`
**B4-A21 — three assistants: Claude, ChatGPT, Gemini.** Same questions, same pages, same scoring. The claim
becomes "three independent assistants name SPANdesign", and he can reproduce it by hand in a browser in five
minutes. **Open dependency:** an OpenAI key and a Gemini key. Neither is in `.env.local` today, so this is a Gate 2
item with a named fallback — if a key cannot be had, the probe runs on what is available and the document states
exactly which models answered, never implying more.

**B4-Q22. What triggers the remediation slice.** `Default: we must beat all three competitors on every measured
metric.` **B4-A22 — the hard bar. Any single metric where a competitor beats us triggers a fix.** That is the bar
that earns the phrase "best in class" in the directive. **With one honest carve-out that the plan must encode:**
some gaps are blocked on Michael, not on us (lead time, acoustic values, his own photographs, the Wenteltrap
page). Those cannot be fixed by working harder and they are not quietly dropped either — they become named asks
in the document, with the loss stated.

**B4-Q23. The six sectors.** He named them, but also said "I want B2B, we can focus on three to four more"
(39:00). `Default: validate them with the keyword data.`
**B4-A23 — validate them.** Show real demand per sector. If zorg or museum-cultuur has almost no search demand,
the document says so and shows which sectors do. This is the most uncomfortable check in the batch and the most
valuable, because it is the direct answer to his "the intelligence is in the research prior".

**B4-Q24. Evidence depth.** `Default: screenshots of the real tool runs plus links.`
**B4-A24 — screenshots of actual runs, plus links he can click.** A real Lighthouse panel, a real Rich Results
pass, a real AI answer quoting his site. He has built four platforms; a screenshot of a green score proves we ran
it rather than typed it, and it survives being read on a phone.

---

### Round 7 — 22-09-2026 — the document's architecture (Kaushik, unprompted, mid-session)

**B4-D25 — CONFESSION FIRST. This is the governing structure of both documents, not a section of one.**

Kaushik's instruction, verbatim in substance: call out every negative before Michael can ask it, and only then
make the positive case. Every "but" in the document runs **negative first, positive second**. Never "this is a
great website, but"; always "here is what is wrong, unproven or missing, **and** here is what is nevertheless
true and measured".

**Why this is right for this reader, from the transcript.** Michael has been sold to and has bought badly. He
paid an agency EUR 3,500 across three to four months for 67 leads of which five were fake. He ran Apollo.io and
Ripley campaigns that did not work. He said "I have the feeling it's a sales conversation every time, and I'm
willing to buy, but I need to know what I'm buying" (39:00) and "I don't want to have a black box" (38:02). A
document that opens with its own weaknesses is the only opening he has not already been shown by someone selling
him something. It also costs us nothing, because every weakness on the list is either already fixed, already
measured, or genuinely his to close.

**Mechanically this means:**
1. The document opens with the objections, in his words where possible, quoted from the 21-09 call.
2. Each one is answered with a number or a thing he can click, never with an adjective.
3. Our own unproven and missing items are disclosed in the same list, not buried later. We raise them; he does not
   discover them.
4. Only after that list does the document make its case.
5. No positive claim is allowed to be the first half of a sentence whose second half is a concession.

### Round 8 — 22-09-2026 — the confession list itself

**B4-Q26. The overstatement.** On the call Kaushik said the Apify keyword scrape and the top-three competitor
study were already done (31:44, 46:21). Neither is on disk. Confession-first logic argues for raising it.
`Default: raise it in one line.`
**B4-A26 — do not raise it. Date everything honestly instead.** The keyword study and the benchmark carry the date
they were run, 22-09-2026 onward, and nothing anywhere claims they predate the build. Nothing in the document is
false and the truth is legible to anyone who reads the dates. **Bound on this decision, which the writing must
respect:** B4-L21 is a decision not to volunteer a statement, never a licence to imply the opposite. No sentence
may suggest this research informed the original build. If it did not, it is written in the past tense of this week.

**B4-Q27. How brutal is the self-disclosure.** `Default: everything substantive.`
**B4-A27 — everything substantive; the cosmetic in-progress items stay out.** The list he gets, none of which he
has found yet: the site is invisible to Google today and no ranking can be proven until his domain switches; we
had never measured against a single competitor until he asked, so he was right; the six sectors came from his own
meeting rather than from search-demand data, and that check is only happening now; the photographs are his old
site's, not the better ones on his hard drives; the site cannot state a lead time or an acoustic value because
those facts do not exist in any source we have; the Wenteltrap page carries another building's text; there is no
hero video; and SEO is months, not days.

**B4-Q28. Quoting him back to himself.** `Default: quote with timestamps.`
**B4-A28 — "not necessarily". Paraphrase, do not transcribe.** His concerns are addressed in substance and in
order, but the document does not read as a transcript with timestamps. It should feel like a man who listened,
not like a man who reviewed the tape.

**B4-Q29. The ownership one-pager's hardest admissions.** `Default: all four.`
**B4-A29 — all four, in this order.** (1) Kaushik is one person plus freelancers. (2) The bus factor: what happens
if he disappears. (3) Michael does not own the code today. (4) Where his data lives and who holds the keys right
now. Each is stated as the real negative it is, then answered: the 45-day handover clause, full repository access,
a standard Next.js stack any competent developer can pick up, EU hosting in Amsterdam.

### Round 9 — 22-09-2026 — the close, and the tooling

**B4-Q30. What the document asks Michael to do,** given it contains no money. `Default: multiple.`
**B4-A30 — two asks, both his to act on.** (1) Run the verification checks himself before they next meet, listed
step by step. (2) Challenge or approve the acceptance table. He invited the challenge on the call; putting it in
writing makes the table something he co-wrote. **Not asked for in the document:** the four facts only he has
(lead time, acoustic value, his photographs, the Wenteltrap building). They appear in the self-disclosure list as
things the site cannot do yet, which makes the need obvious without the document turning into a request list.

**B4-Q31 / Q32. Keys.** **B4-A31 — Kaushik added `OPENAI_KEY`, `GEMINI_KEY`, `DATAFORSEO_USER` and
`DATAFORSRO_API_PASS` to the root `.env.local`, and funded DataForSEO with USD 50.** Confirmed present and
gitignored (`.gitignore:18`). **Defect found in the probe: the password key is spelled `DATAFORSRO`, missing the
E.** Not silently edited. Renaming it is the first action of B4-0, with Kaushik told, because a typo in a
credential name fails at the least convenient moment and a tool reading `DATAFORSRO_API_PASS` would enshrine it.

**B4-A32 — DataForSEO reshapes the plan, and this is the most important technical finding of the session.** It was
scoped as a source of search volumes. It is far more: **Labs** returns SERP competitors, their ranked keywords,
their estimated traffic and the exact keyword gap, which is a direct and much stronger answer to "what are the
best performing websites" than the Apify SERP scrape B4-A4 planned; **On-Page** runs a technical audit and
Lighthouse against any domain, so the head-to-head table needs no crawler of our own; **Backlinks** measures
domain authority and referring domains, the one dimension this project has never looked at. Apify is therefore
demoted to a fallback. **B4-A4 stands in principle** — the SERP still picks the competitors — but DataForSEO Labs
is the instrument, not Apify.

**B4-Q33. API families and spend.** `Default: all four, USD 25 cap.`
**B4-A33 — all four families, the full USD 50, "exploit the features to the max".** Keywords Data, Labs, On-Page,
Backlinks. **Guardrail the plan must carry:** a spend ledger written on every call, because a per-request API with
an instruction to go deep is exactly how a USD 50 balance disappears before the after-measurement. The
after-measurement at go-live and at +30 and +90 days needs credit too, and the plan says so out loud.

**B4-Q34. The house skill.** `Default: full reusable SEO/AEO research skill.`
**B4-A34 — a full, reusable skill at `.claude/skills/dataforseo-seo/`,** built on
https://github.com/dataforseo/PythonClient. Not a wrapper for this batch: it carries the method, which endpoint
answers which question, the cost of each call, and the credit guardrails, so the next client's SEO research is an
invocation rather than a rebuild. CLAUDE.md principle 14.

**B4-A35 — access.** The document gives Michael the Fly preview link and **offers** repository access rather than
provisioning it unasked: "say the word and I will add you today". The door is visibly open and Kaushik does not
have to action a GitHub invite before sending.

