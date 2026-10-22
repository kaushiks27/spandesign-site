# Project State — history (part 2)

> Superseded "Current" blocks from [`project_state.md`](project_state.md), newest first.
> CLAUDE.md principle 15: the session that supersedes an entry moves it here in the same session.


## L-2, superseded as the current entry on 22-10-2026 by W-1

- **L-2 ✅ (commit `9101107`, verified by Kaushik 19-10-2026).** spandesign.pro is LIVE and indexable: robots Allow, `index, follow`,
  canonical/hreflang/sitemap on .pro; www and fly.dev 308 to it in one hop; price published on Kaushik's dated approval
  (#15 open for Michael's own word); IndexNow key in place. PSI medians: .pro mobile 94/100/100/100, Agentic 3/3; .nl
  mobile 49/94/69/100, 0/2 ([`19102026_launch/pagespeed_19102026.png`](19102026_launch/pagespeed_19102026.png)).
  Rollback: redeploy image `deployment-01M34S3Z6JXD23C2S18VN9G9NA`. L-1 and L-0 history in `project_state_part_2.md`.

## L-1, superseded as the current entry on 19-10-2026 by L-2

- **L-1 ✅ (commit `c33f528`).** spandesign.pro and www.spandesign.pro serve the site on Fly certificates (Let's Encrypt,
  validated before the switch, renew via the two `_acme-challenge` rows, which must stay). Still `noindex`, robots
  `Disallow: /`, canonical fly.dev. All 12 mail/Microsoft rows identical ([`checkpoints/l1_tools/dns_check.sh`](checkpoints/l1_tools/dns_check.sh)).
  Open: the www CNAME still reads `spandesign.pro.` on GoDaddy (#25), harmless. L-0 history in `project_state_part_2.md`.

## L-0, superseded as the current entry on 19-10-2026 by L-1

- **L-0 ✅ (commit `73f7474`).** Emergency database access restored (#13, and #7's leaked value retired); image measured at 152.7 MB (#10); every spandesign.pro DNS record saved in [`19102026_launch/rollback_spandesign_pro_dns.md`](19102026_launch/rollback_spandesign_pro_dns.md), including 10 Microsoft 365 records L-1 must never touch.


## B4-5 and B4-5b, superseded as the current block on 19-10-2026 by the launch batch

> Moved whole. Both slices are still 🟡 at their verify gates and still uncommitted; nothing below
> was resolved by the launch batch. Their checkpoints are `checkpoints/b4_5_checkpoint.md` and
> `checkpoints/b4_5b_checkpoint.md`. One line here is now known to be stale: "`ALERT_PHONE_TO` is
> Kaushik's number". Kaushik said on 19-10-2026 that production alerts already reach Michael (L-A8).

### Current (as it stood)


- **Version:** v1.1 deployed. **Batch 4: B4-0 to B4-4 ✅. B4-5 and B4-5b 🟡 both built, both at the verify gate, NOTHING committed.**
- **App name:** spandesign-site
- **Phase (one line):** Website plan S-0 to S-5 ✅, **S-6 ⏳ blocked on Michael**. Batch 3 ✅. **Batch 4: B4-0 to B4-4 ✅, B4-5 🟡, B4-5b 🟡, B4-6 ⏳.**
- **What batch 4 is.** Michael rejected a black box on 21-09-2026, not Kaushik. He agreed to one small job conditional on SEO results he can define up front and verify himself. Batch 4 does the research, the benchmark, the re-measurement, the remediation, and writes the two documents that decision hangs on. [`22092026_2pager/slicing_plan.md`](22092026_2pager/slicing_plan.md).
- **The governing rule of both documents:** confession first, and **no money at all** (B4-L9, B4-L20).
- **B4-5b 🟡 THE FOUR-PAGE REPORT IS THE ONE MICHAEL READS FIRST** (added scope, 24-09-2026).
  [`22092026_2pager/growth_report.md`](22092026_2pager/growth_report.md) + `.pdf`, **31 pages: 4 of
  report and 27 of appendix.** His business as we understand it, the approach and why it makes the
  site findable, a short limits block, the results, and four checks he runs himself.
  See [`checkpoints/b4_5b_checkpoint.md`](checkpoints/b4_5b_checkpoint.md).
  - **Kaushik's ruling: the four-pager leads and the 14-page proof document is LEFT ALONE**, and he
    may or may not send it. So this report **never refers to it** and every claim stands on its own.
  - **Flesch-Kincaid 3.97** against the fifth-grade ask. **Body exactly 4 pages**, and the content
    measures under a four-page budget, so it is not a squeeze. The 0.9in margin and why is in the
    checkpoint.
  - **ZERO business figures.** Kaushik overrode the default and took the strict reading of B4-L9: no
    revenue, no close rate, no lead counts, no target date. `cpc` is dropped from the appendix by the
    generator so no later edit can put money back.
  - **The appendix is GENERATED and provably exhaustive**: all **438 Dutch and 57 English** terms
    appear, and the builder writes nothing if one is missing.
  - **L45 recurred and was caught**: the results table had paired the old site's speed score from the
    benchmark service with the new site's from today's own local run on a different page.
  - **REVISED 24-09-2026 after Kaushik ran the check himself and asked why our SEO reads 69 while
    spandesign.nl reads 100.** Verified: the SEO category is 10 audits, ours passes 9 and fails only
    `is-crawlable`, whose weight is exactly 31% of the category, so 69 is the `noindex` and nothing
    else. **The report had no SEO row, so Michael would have met that number unguided**, which is the
    failure B4-L22 exists to prevent. It now carries the row plus the note that makes the document's
    strongest point: **the old site scores 100 on Google's checklist and is found for none of the 36
    searches**, so the score measures tidiness, not findability. The table's speed numbers also moved
    to Lighthouse mobile, the instrument `pagespeed.web.dev` runs, so every figure in it is one
    Michael can reproduce at step 1. Measured like for like: performance 99 against 63, LCP 1.8s
    against 8.5s.
  - **SECTION 5 ADDED, and the body is now 5 pages** (Kaushik authorised the extra page). Before and
    after in PageSpeed Insights, two real screenshots taken today, **both Mobile and both confirmed
    by the report's own "Emulated Moto G Power" line** rather than by the URL requested: old site
    59/94/92/100, new site 94/100/100/69. The 69 gets one sentence in section 4 and the full
    explanation beside the picture. **Three selector traps were hit capturing those two images**, any
    one of which would have printed a wrong number for a client: virtual time does not wait for PSI's
    run; a document-wide gauge sweep also matches the CrUX field-data block; and **PSI keeps both the
    mobile and desktop reports in the DOM**, so the hidden desktop panel reported the old site's
    performance as 99 when it is 59. `b4_5b_tools/psi_shot.py` now refuses to write a file whose
    report does not confirm the form factor asked for.
  - **NEW known issue #24, and the document now names it rather than ignoring it.** PageSpeed now scores an
    **Agentic Browsing** category: ours 2 of 3, the old site 0 of 2. We are ahead on the one metric
    closest to this project's purpose and **cannot say why**, because the category is absent from
    `lighthouse@13.4.1` and the PSI API returned 429. The growth report now says plainly that we are ahead on it, that we are not perfect, and that we do not know what our failing item is.
- **B4-5 🟡 THE DOCUMENT IS WRITTEN AND MEASURED.**
  [`22092026_2pager/seo_proof_document.md`](22092026_2pager/seo_proof_document.md) + `.pdf`, **14 pages**.
  It opens on the authority gap (#19), the invalid query set (#17) and the would-cite noise (#22),
  in that order, before any positive claim. **Every number B4-1, B4-2, B4-3 and B4-4 produced now
  lives in that document**, which is why this block points at it instead of restating them.
  See [`checkpoints/b4_5_checkpoint.md`](checkpoints/b4_5_checkpoint.md).
  - **Measured, not asserted: Flesch-Kincaid 5.58**, 0 em dashes, 0 banned words, 0 money with one
    named exception the linter prints rather than hides. Layout 0 failures over 5 tables and 3 images.
  - **Three real screenshots, and two of them are amber on purpose.** Lighthouse 97/100/100 and
    **SEO 69** (the noindex switch), the schema.org validator at 0 errors and **1 warning**, and a
    real `gpt-5.5` answer naming SPANdesign BV, the Tilburg address and four projects.
  - **The Google Rich Results Test refused an unauthenticated client and is NOT claimed.** The
    refusal is kept as evidence. Michael is logged in and it will work for him.
  - **NEW known issue #23**, found by that validator: `inLanguage` on a `Service` node, which the
    schema does not define. **Deliberately not fixed**, because the shipped screenshot shows it. Code
    and screenshot move in the same slice or neither.
  - **One deviation: 14 pages against B4-A14's four to five.** B4-A14 predates B4-L19's screenshots
    and today's added scope. Kaushik decides: leave it, or cut sections 3 and 4 to about 9 pages.
  - **Three errors caught before the PDF was built**, all now lessons L49, L50, L51: a false "we did
    not touch that page", 761 printed as the largest of 761/910/371 in the confession list, and
    today's Lighthouse run mixed into a comparison built on a different instrument.
- **Waiting on Michael, unchanged and now named in the document:** the price band, a lead time, an
  acoustic absorption value, the S-2 copy sign-off (plus B4-4's 22 changed lines), the tag CSV,
  known issue #11, his mobile number, his own photographs.
- **Reusable skill:** `~/.claude/skills/dataforseo-seo/`, symlinked to `.claude/skills/dataforseo-seo`.
- **Env keys** in the gitignored root `.env.local`: `OPENAI_KEY`, `GEMINI_KEY`, `DATAFORSEO_USER`, `DATAFORSEO_API_PASS`.
- **`gemini-2.5-pro` is closed to new keys** and 404s. The Gemini leg runs on `gemini-3.1-pro-preview`, recorded beside every score.
- **Live:** https://spandesign-site.fly.dev, `noindex` + `Disallow: /` by design. Old site https://spandesign.nl still live. **`spandesign.pro` never examined** - backlog X-7.
- **The price is published, and gated.** `app/content/pricing.json`, `michael_confirmed: false`. **Known issue #15 stays OPEN and still blocks S-6.**
- **Active slicing plan:** [`22092026_2pager/slicing_plan.md`](22092026_2pager/slicing_plan.md) (LOCKED, B4-6 next). Batch 3 ✅. Website: S-6 ⏳.
- **Active checkpoint:** [`checkpoints/b4_5_checkpoint.md`](checkpoints/b4_5_checkpoint.md) · site work: [`checkpoints/spandesign_site_in_progress.md`](checkpoints/spandesign_site_in_progress.md)
- **Verification tooling:** [`checkpoints/b4_5_tools/`](checkpoints/b4_5_tools/) (doc lint, layout check, the AI answer capture) · `b4_4_tools/` · `b4_3_tools/` · `b4_tools/` (the full DataForSEO pipeline and the ledger) · `p1_tools/` ... `s1_tools/`.
- **Stack (as built):** Next.js 16.3.3 · React 19.2.8 · TypeScript 5.9.3 · Tailwind 4.3.3 · `next-intl` 4.14.1 · `pg` 8.23 · Inter via `next/font` · Node 24.18 · pnpm 11.9
- **Git:** `main` pushed to https://github.com/kaushiks27/spandesign-site.
- **App server:** `cd app && pnpm dev` -> http://localhost:3000. Prod: `flyctl deploy --remote-only --ha=false` from `app/`.

### Next action (as it stood)

**Kaushik verifies B4-5b first** (the Step 4 gate), because it is the document Michael reads
first. Open [`22092026_2pager/growth_report.pdf`](22092026_2pager/growth_report.pdf) and read
section 1, which is the part Kaushik called the important one: does it have Michael's business
right. One judgement call is his: **the word "price" is kept out of this document entirely**, while
the other one names it as the fact buyers most often miss.

**B4-5 stays at its own gate, untouched**, with its three decisions still open: the **14 pages**
against the locked four to five, the one **"price"**, and whether **section 9** (the unnamed other
client) belongs in front of Michael at all. It is frozen until Kaushik says otherwise.

After the gates: commit B4-5 and B4-5b, then B4-6, the ownership one-pager.

Spend: **USD 4.32 of the USD 50 batch cap. USD 45.68 remains.**

Carried, unchanged: hero video not generated; `ALERT_PHONE_TO` is Kaushik's number; Twilio auth
token not rotated (issue #12); `flyctl postgres connect` broken (issue #13); issue #23 open by
design until its screenshot is retaken with its fix.



## B4-3 and B4-4 slice detail, superseded as the current block on 22-09-2026 by B4-5

> Moved whole. Every finding below is now carried by
> [`22092026_2pager/seo_proof_document.md`](22092026_2pager/seo_proof_document.md), which is the
> artifact these numbers were gathered for, so `project_state.md` points at the document rather
> than restating them.

- **B4-4 ✅ remediation, deployed and re-measured, commit `cf281b0`.** Both gaps that were ours are closed in
  the code. See [`checkpoints/b4_4_checkpoint.md`](checkpoints/b4_4_checkpoint.md).
  - **Issue #21 is fixed, and the class with it.** All ten product and branch pages, in both
    languages, now name SPANdesign in their own prose, and `SPANdesign BV` is the first line of the
    ContactBlock address, which sits inside `<main>` on every page. `app/src/lib/attribution.test.ts`
    fails the build if any page's copy omits the name outside an email address. The four pages went
    from 0 mentions in prose to 2. **The test found six MORE pages that had passed B4-3 only by luck**,
    on a shared FAQ answer or a project row; those are fixed too, sixteen extra lines, every one a
    subject rename on a sentence already there, with no new fact.
  - **Issue #20 is fixed: the home page goes from 2 schema types to 6**, past the old WordPress's 5
    and the best competitor's 4. `Organization` is added to the existing node's type array rather than
    as a second node, `WebPage` is emitted per page, and the home page adds an `ItemList` of the four
    products it really renders. **A one-item `BreadcrumbList` was refused** even though issue #20 names
    it and a competitor ships one: a trail with one stop states nothing true.
  - **`pnpm verify` exit 0**: lint, typecheck, 72 tests, build, 104 static pages. Sweep over 208
    page/width combinations: 0 contrast failures, no overflow at 375 or 1280, every image decoded.
    0 em dashes, 0 banned words on the 22 changed copy lines.
  - **DEPLOYED, and the re-run proves it on the live host. 108 cells, 32 up, 0 down, 76 unchanged**,
    and all 32 are on the four pages and no others. **Every assistant now scores 5 of 5 on all 36
    queries**, 36/36 each, against Claude 30, ChatGPT 23 and Gemini 23 before. USD 1.0450 of a USD
    3.00 slice cap.
- **ONE NUMBER WENT THE WRONG WAY AND IT IS THE INSTRUMENT, MEASURED NOT ASSUMED.** Would-cite:
  ChatGPT 28 → 31, Gemini 30 → 31, **Claude 34 → 33**. Both losses are `fabric-ceiling` on an
  unchanged page with unchanged stated reasoning. Asked three more times per model: **cite=true 1 of 3
  on Claude, 1 of 3 on ChatGPT, score 5 of 5 on all six asks.** So the five-fact score is a count and
  would-cite is a judgement that moves on its own. **Known issue #22: B4-3's "Claude 28 of 30,
  ChatGPT 23, Gemini 24" is one draw from a distribution**, and B4-5 must lead with the score and
  disclose the noise rather than quote would-cite as a measurement.
- **B4-3 ✅ our site re-measured across Claude, ChatGPT and Gemini, commit `9928302`.**
  [`22092026_2pager/seo_audit_b4.md`](22092026_2pager/seo_audit_b4.md) + [`probe_b4.json`](22092026_2pager/probe_b4.json)
  + [`rank_b4.json`](22092026_2pager/rank_b4.json). 36 queries, 150 model cells, **zero unreached**, three
  columns, never averaged. See [`checkpoints/b4_3_seo_audit_checkpoint.md`](checkpoints/b4_3_seo_audit_checkpoint.md).
- **spandesign.nl RANKS FOR 72 KEYWORDS IN GOOGLE'S TOP 100 AND NOT ONE OF THE 36 QUERIES THAT MATTER.**
  Its three best positions, 3, 4 and 10, are for a butcher in Tilburg whose ceiling it built. Four of the 72
  contain a product word, at positions 43, 48, 70 and 70. Twenty five years of work has earned rankings for
  other people's buildings and none for the product. B4-2 said we are absent from the SERPs; this says what
  the old domain's presence actually consists of, and Michael can check any row in Google himself.
- **On our own pages exactly ONE of the five facts fails, on four pages: the company's own name.**
  `/akoestische-oplossingen/`, `/en/acoustic-solutions/`, `/branches/zwembad/` and `/en/sectors/swimming-pool/`
  write "SPANdesign" once each, inside `info@spandesign.nl`, and nowhere in their text. Every page that names
  it in a sentence scores 5 of 5. **Known issue #21, and B4-4's cheapest win: one sentence per page.**
  The old site's failing fact is proof, on 30 of 30: its product pages name no building it has worked in.
- **The three assistants disagree by 5 points and that is why B4-L16 forbids averaging.** Would-cite on our
  pages: Claude 28 of 30, ChatGPT 23, Gemini 24. The gaps every model named independently are price (65
  answers), technical specification (57), lead time (40) and a measured acoustic value (25). Three of those
  four are blocked on Michael, which makes his answer list the bottleneck it has been since S-2.
- **The six P-1 queries score BETTER than the real set and it is not a win.** 6 of 6 would-cite on Claude,
  because the site was built for them, and four of them are searched too rarely to appear in the database.
- **FOUR OF THE SIX QUERIES LOCKED AT P-1 HAVE NO MEASURABLE SEARCH VOLUME.** `spanplafond zwembad` (B4-0's null, confirmed), `akoestisch plafond kantoor`, `akoestisch plafond school`, `spanplafond hotel`. The two English ones measure 10/mo and 0/mo. Dutch buyers do not type the product and the building together. **Every before/after number in [`02092026_landing_page/p2_before_after.md`](02092026_landing_page/p2_before_after.md) is measured against these six**, so B4-3 re-measures on the new set and B4-5 discloses this first, not last (B4-L20, B4-L22).
- **Two of the six sectors have real search demand.** Offices **840/mo** and hotels/restaurants **250/mo**. Swimming pools 70, schools 20, museums 20, healthcare 20, all thin. Thin is not empty: it means search is not the channel that reaches those four, not that the market is absent. Bands: ≥100 real, 10-99 thin, <10 none.
- **The biggest Dutch demand is acoustic panels, not stretch ceilings.** `akoestische panelen` and `akoestische wandpanelen` each **22,200/mo** against `spanplafond` 6,600. SPANdesign makes this product and the site barely names it. The one real gap B4-1 found, and it is content, not code.
- **Only 2% of Dutch ceiling demand carries a sector word**, and 3,530/mo is consumer demand (bathrooms, DIY chains, Plameco) that Michael cannot sell to. The branch grid earns its place as proof of work done before, not as the traffic route.
- **English is small and should not be justified on volume.** 4,310/mo in NL and 1,310/mo in BE across 57 terms, of which `acoustic panels` is 3,600. Keep `/en` for international buyers and AI answers.
- **DataForSEO Labs holds no English keyword database for NL or BE** (NL is Dutch only; BE is French, Dutch, German). English volume is measurable via Google Ads but English terms cannot be discovered, so that half of the set was written by us. B4-2 onward must not treat the two halves as the same kind of evidence.
- **Spend so far: USD 3.2655 of the USD 50 batch cap** (USD 1.9220 measured + USD 1.3435 estimated). B4-3 cost USD 1.3817 of its USD 6.00 cap and **reconciled to the DataForSEO balance with zero variance** (49.122984 to 49.077984 is exactly USD 0.045000). `checkpoints/b4_tools/spend_ledger.jsonl` is the record. **USD 46.73 remains.** Note L42: `on_page/task_post` bills its full page reservation and refunds what it does not crawl, so a ledger built on envelope costs over-reports until it is reconciled.
- **spandesign.nl already holds 38 referring domains and domain rank 100, first seen 2023-11-14.** A real asset on the OLD site, which strengthens the case for the 301 map (site job 5) and is a number Michael can check himself.

## B4-1, superseded as the current slice on 22-09-2026 by B4-2

- **B4-1 ✅ the research is done, and it found our own biggest error.**
  [`22092026_2pager/keyword_research.md`](22092026_2pager/keyword_research.md) +
  [`.json`](22092026_2pager/keyword_research.json). 72 calls, USD 1.3458 of the USD 6.00 slice cap.
  Regenerating the report from cache is free and byte-identical.
  See [`checkpoints/b4_1_keyword_research_checkpoint.md`](checkpoints/b4_1_keyword_research_checkpoint.md).
  Its substantive findings stayed in `project_state.md` Current, because B4-3 and B4-5 both build on them.

## v1.1 — batch 4 B4-0 done (22-09-2026), superseded by B4-1 the same day

### State at the time

- **Version:** v1.1 deployed. Batch 4 slicing plan LOCKED 22-09-2026. B4-0 done the same day.
- **B4-0: all six proofs green.** `prove_dataforseo.py` exit 0 in one run: Keywords Data, Labs,
  On-Page instant, On-Page crawl (10 pages of spandesign.nl, onpage_score 92.98) and Backlinks.
  OpenAI `gpt-5.5` and Gemini `gemini-3.1-pro-preview` both answered a real prompt. Account
  verification (known issue #16) resolved by Kaushik the same day.
  See [`checkpoints/b4_0_gate2_checkpoint.md`](checkpoints/b4_0_gate2_checkpoint.md).
- **Spend at the time: USD 0.2675 of the USD 50 batch cap**, all inside B4-0's USD 2.00 slice cap.
- **First real numbers.** `spanplafond` 6600/mo, `akoestisch plafond` 1600/mo in the Netherlands.
  `spanplafond zwembad`, one of the six queries locked at P-1, returned a null volume.
  **B4-1 confirmed it, and found three more of the six are also null.**
- **B4-1 must not use Labs `keyword_ideas`.** Seeded with `spanplafond` it returned a DIY chain's
  product range. Superseded: B4-1 used `keyword_suggestions` and `related_keywords` as instructed.

## v0.8 — batch 3 P-1 shipped (02-09-2026), superseded by P-2 the same day

### State at the time

- **Version:** v0.8 — batch 3 P-1 shipped 02-09-2026. The site is measured for the first time; `02092026_landing_page/seo_audit_before.md` is the baseline every later claim compares to.
- **App name:** spandesign-site
- **Phase (one line):** Batch 3 P-1 ✅ approved. P-2 (fix the 4 fixable gaps, deploy) is next; P-3 audits the GetLayers library before building motion. S-6 go-live follows.
- **Live:** https://spandesign-site.fly.dev serves the whole site in both languages, `noindex` + `Disallow: /` by design until DNS moves (derived from `NEXT_PUBLIC_SITE_URL`, see `app/src/lib/seo.ts`).
- **Published URLs:** 104 public + `/privacyverklaring/` and `/en/privacy/` + `/admin/leads`. Trailing slashes on, matching WordPress. Three 308s: `/producten/` and `/spanplafond-voor-bedrijfsruimtes/` → `/spanplafond/`, `/particulieren/` → `/contact/`.
- **SEO layer, now measured (P-1, 02-09-2026):** Lighthouse **SEO 100** on all 7 page types at both widths, accessibility 99 to 100, performance 95 to 97 mobile. Structured data complete on **14/14** page-and-language combinations. All 3 named AI crawlers fetch a real page. Both S-5 probes still pass. Full report + raw json in `02092026_landing_page/`.
- **Active slicing plan:** [`02092026_landing_page/slicing_plan.md`](02092026_landing_page/slicing_plan.md) — **LOCKED 02-09-2026.** P-0 ✅, P-1 ✅, P-2 → P-3 ⏳, P-4 conditional. Website plan [`01092026_spandesign_site/slicing_plan.md`](01092026_spandesign_site/slicing_plan.md): S-0 to S-5 ✅, S-6 ⏳ after batch 3.
- **Quiz, leads, alerts:** unchanged from S-4 (see part 2). `ALERT_EMAIL_TO` and `ALERT_PHONE_TO` are now comma-separated lists; `MICHAEL_ALERT_NUMBER` still read as a fallback.
- **Design system:** [`design_system.md`](design_system.md). Motion tokens `--ease-out`, `--ease-in-out`, `--dur-press/fast/base/slow`; everything gated by `prefers-reduced-motion`.
- **Local database:** Postgres 18 in Docker (`docker start spandesign-pg`). Known issue #13 still open.
- **Waiting on Michael:** copy sign-off docs, `project_tags_for_michael.csv`, known issue #11, his mobile number, and for X-5 his GTM id + Search Console access.
- **Waiting on Kaushik (batch 3):** the two `/plugin` commands + GetLayers sign-in, run interactively (P-3 Gate 2). The Anthropic key is in the repo-root `.env.local`, gitignored.
- **Active checkpoint:** [`checkpoints/spandesign_site_in_progress.md`](checkpoints/spandesign_site_in_progress.md)
- **Verification tooling:** [`checkpoints/p1_tools/`](checkpoints/p1_tools/) (`seo_audit.py` produces both the before and the after from one target set; `aeo_probe.py` scores what an AI assistant can say from one page) + [`checkpoints/s5_tools/`](checkpoints/s5_tools/) (`legacy_urls.py` prints the whole redirect chain per old url; `seo_sweep.py`; `nav_probe.py`) + `s4_tools/` + `s3_tools/` + `s2_tools/` + `s1_tools/`.
- **Stack (as built):** Next.js 16.3.3 · React 19.2.8 · TypeScript 5.9.3 · Tailwind 4.3.3 · `next-intl` 4.14.1 · `pg` 8.23 · Inter via `next/font` · Node 24.18 · pnpm 11.9
- **Git:** `main` at `0d39b3c`, pushed to private repo https://github.com/kaushiks27/spandesign-site.
- **App server:** `cd app && pnpm dev` → http://localhost:3000. Prod: `flyctl deploy --remote-only --ha=false` from `app/`.

### Next action at the time

Pull **P-2 (fix the 4 fixable gaps, deploy)**: Step 0 intent lock first. The targets are named in `02092026_landing_page/seo_audit_before.md`: LCP over 2.5 s on 7 of 7 page types, `heading-order` on `/referenties/`, no FAQPage schema on the 6 query pages, and 4 of 6 query pages not answering in their first 120 words. The price, lead-time and specification gaps stay blocked on Michael and are never invented (L5).

**Sequencing risk to settle at P-2's Step 0:** B3-L3 gives P-3 an unbounded motion budget, and P-2's headline fix is LCP. Motion added after the fix can undo it, so decide whether P-2's LCP work is re-measured at the end of P-3.

Carried, none of it blocking P-1: hero video still not generated; `ALERT_PHONE_TO` is Kaushik's number; Twilio auth token not rotated (known issue #12); `flyctl postgres connect` broken (known issue #13); project texts still missing from Michael's copy sign-off doc.

## v0.6 — S-4 shipped (01-09-2026), superseded by S-5 on 02-09-2026

### State at the time

- **Version:** v0.6 — S-4 shipped 01-09-2026 (`4b73c3f`). The quiz, the lead store and both alerts work end to end.
- **App name:** spandesign-site
- **Phase (one line):** S-4 ✅ done and verified by Kaushik; S-5 (SEO/AEO layer, redirects, Search Console, GA4 behind consent) is next and unstarted.
- **Live:** https://spandesign-site.fly.dev — **still serving the S-0 hello page.** S-1 to S-4 are local only. Nothing has been deployed since S-0.
- **Published URLs:** 104 public + `/admin/leads` (noindex, password, outside the locale tree, so it publishes no second URL).
- **Active slicing plan:** [`01092026_spandesign_site/slicing_plan.md`](01092026_spandesign_site/slicing_plan.md) — LOCKED. B-0 🟡, S-0 to S-3 ✅, S-4 ✅, S-5 → S-6 ⏳.
- **Quiz:** 7 steps on `/contact` and `/en/contact`. Scoring is `app/src/lib/quiz.ts`, pure and covered by 34 `node --test` cases. Weights come from the meeting (stage and timeline carry the most, because low intent and long timelines are what wasted Michael's last 60 leads).
- **Leads:** Postgres `leads`, one row per submission with answers, score, reason, the signals behind it, consent, source page and a salted IP hash. Michael corrects a score at `/admin/leads`; the computed score is never overwritten.
- **Alerts:** email live via Resend from `info@buloop.com` (verified domain) to `ALERT_EMAIL_TO`; SMS live via Twilio `+13313203372`, **delivered** in test (`SM020070e789d3597805132f527f203aa1`). `ALERT_CHANNEL` switches sms / whatsapp / off with no code change.
- **Images:** hero poster and 5 of 6 branch photographs replaced with 4K upscales of the same photographs (Kaushik authorised 01-09-2026). `hotel-horeca` keeps its original because no 4K version of that photograph exists. Provenance recorded in `content/branch-images.json`; masters stay gitignored in `data/4k/`.
- **Design system:** [`design_system.md`](design_system.md). S-4 added `.step-enter` (direction-aware step transitions), `.progress-fill` and `.honeypot`.
- **Local database:** Postgres 18 in Docker (`docker start spandesign-pg`). The Fly cluster is private-ingress only and `flyctl postgres connect` is currently broken, see known issue #13.
- **Waiting on Michael:** copy sign-off docs (project text still not in them), `project_tags_for_michael.csv`, known issue #11 (Wenteltrap city), **and his mobile number** — `MICHAEL_ALERT_NUMBER` is currently Kaushik's.
- **Active checkpoint:** [`checkpoints/spandesign_site_in_progress.md`](checkpoints/spandesign_site_in_progress.md)
- **Verification tooling:** [`checkpoints/s4_tools/`](checkpoints/s4_tools/) (`quiz_probe.py` walks all 7 steps in both languages at both widths and drives the admin override; `build_4k_images.py`) + `s3_tools/` + `s2_tools/sweep_all.py` (now takes an explicit url list) + `s1_tools/`.
- **Stack (as built):** Next.js 16.3.3 · React 19.2.8 · TypeScript 5.9.3 · Tailwind 4.3.3 · `next-intl` 4.14.1 · `pg` 8.23 · Inter via `next/font` · Node 24.18 · pnpm 11.9
- **Git:** `main` at `4b73c3f`, pushed to private repo https://github.com/kaushiks27/spandesign-site.
- **App server:** `cd app && pnpm dev` → http://localhost:3000. Prod: `flyctl deploy --remote-only --ha=false` from `app/`.

### Next action at the time

Pull **S-5 (SEO/AEO layer, redirects, Search Console, GA4 behind consent)**: Step 0 intent lock first. It needs every URL to exist, which is now true (104 public + the quiz). Scope per the plan: JSON-LD, hreflang, sitemap, robots allowing the AI crawlers, `llms.txt`, OG images, the 301 map from the 49 old WordPress URLs, GA4 via Michael's GTM behind a consent banner, privacy page.

Carried, none of it blocking S-5: hero video still not generated; Lighthouse >=90 never measured, now four slices old; nothing deployed to Fly since S-0; `MICHAEL_ALERT_NUMBER` is Kaushik's number, not Michael's; the Twilio auth token flagged as leaked is still not rotated (known issue #12); `flyctl postgres connect` is broken (known issue #13); project texts still missing from Michael's copy sign-off doc.

## Older still

Everything from S-3 backwards, and the remaining superseded blocks, moved to
[`project_state_part_3.md`](project_state_part_3.md) on 22-09-2026 at the 300-line cap.
