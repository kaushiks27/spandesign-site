# Project State — spandesign-site

> Single source of truth for CURRENT state. Read at every session start. Keep the "Current" block honest, short, and token-lean: ONLY the latest slice entry + live pointers + one Next action live here. Every superseded entry moves to `project_state_part_2.md` in the same session that supersedes it (CLAUDE.md principle 15) — if this file can't be read in one Read call, it has failed.

## Current

- **Version:** v1.1 deployed. **Batch 4: B4-0 ✅, B4-1 ✅, B4-2 ✅, B4-3 🟡 and B4-4 🟡 (both verify pending), all 22-09-2026.**
  **B4-4 is deployed and re-measured on the live host. Verify and commit are all that remain.**
- **App name:** spandesign-site
- **Phase (one line):** Website plan S-0 to S-5 ✅, **S-6 ⏳ blocked on Michael**. Batch 3 (P-0 to P-5) ✅. **Batch 4: B4-0 ✅, B4-1 ✅, B4-2 ✅, B4-3 🟡 and B4-4 🟡 both verify pending, B4-5 and B4-6 ⏳.**
- **What batch 4 is.** Michael rejected the growth proposal on 21-09-2026, not Kaushik. He rejected a black box. He agreed to one small job conditional on SEO results he can define up front and verify himself. Batch 4 does the keyword research, the competitor benchmark, the re-measurement, the remediation, and then writes the two documents that decision hangs on. See [`22092026_2pager/slicing_plan.md`](22092026_2pager/slicing_plan.md).
- **The governing rule of both documents:** confession first. Every negative is named before any positive claim, and the documents contain **no money at all** (B4-L9, B4-L20).
- **B4-1 ✅ keyword research.** [`keyword_research.md`](22092026_2pager/keyword_research.md) + [`.json`](22092026_2pager/keyword_research.json) · [checkpoint](checkpoints/b4_1_keyword_research_checkpoint.md). Its findings are the four bullets below.
- **B4-4 🟡 remediation built, verify pending, DEPLOY OWED.** Both gaps that were ours are closed in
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
- **B4-3 🟡 our site re-measured across Claude, ChatGPT and Gemini, verify pending.**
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
- **Reusable skill:** `~/.claude/skills/dataforseo-seo/`, symlinked to `.claude/skills/dataforseo-seo`. Carries the 40104 trap, the `keyword_ideas` trap, and B4-1's two: the location/language check (L38) and seed vocabulary (L39).
- **Env keys** in the gitignored root `.env.local`: `OPENAI_KEY`, `GEMINI_KEY`, `DATAFORSEO_USER`, `DATAFORSEO_API_PASS`. DataForSEO funded with USD 50; balance USD 50.74 at B4-1 start.
- **`gemini-2.5-pro` is closed to new keys** and 404s. B4-3's Gemini leg runs on `gemini-3.1-pro-preview` by necessity. The model id is recorded beside every score.
- **Live:** https://spandesign-site.fly.dev, `noindex` + `Disallow: /` by design. Lighthouse warm: mobile 94 / desktop 88, accessibility 100 both. Old site https://spandesign.nl still live. **`spandesign.pro` never examined** - backlog X-7.
- **The price is published, and gated.** `app/content/pricing.json`, `michael_confirmed: false`, a test blocks any non-preview host. **Known issue #15 stays OPEN and still blocks S-6.**
- **Waiting on Michael:** confirm the price band, a lead time, an acoustic absorption value ([`02092026_landing_page/vragen_voor_michael_prijs.md`](02092026_landing_page/vragen_voor_michael_prijs.md)), the S-2 copy sign-off, the tag CSV, known issue #11, his mobile number, and his own photographs. **Two AI models independently named the absorption value as the single field that decides whether an acoustic page is worth citing** - and B4-1 now shows acoustics is where the demand is, so it is the highest-value unanswered question on his list.
- **Active slicing plan:** [`22092026_2pager/slicing_plan.md`](22092026_2pager/slicing_plan.md) (LOCKED, B4-4 next). Batch 3: [`02092026_landing_page/slicing_plan.md`](02092026_landing_page/slicing_plan.md) ✅. Website: [`01092026_spandesign_site/slicing_plan.md`](01092026_spandesign_site/slicing_plan.md), S-6 ⏳.
- **Active checkpoint:** [`checkpoints/b4_3_seo_audit_checkpoint.md`](checkpoints/b4_3_seo_audit_checkpoint.md) · site work: [`checkpoints/spandesign_site_in_progress.md`](checkpoints/spandesign_site_in_progress.md)
- **Verification tooling:** [`checkpoints/b4_tools/`](checkpoints/b4_tools/) now holds the full B4-1 pipeline (`seeds.py`, `en_terms.py`, `harvest.py`, `measure_ads.py`, `analyse.py`, `report.py`) plus 64 cached responses under `raw/` and `raw_ads/`. [`checkpoints/p1_tools/`](checkpoints/p1_tools/) is the one B4-3 extends. Others: `p3b_tools/`, `p5_tools/`, `s5_tools/` ... `s1_tools/`.
- **Stack (as built):** Next.js 16.3.3 · React 19.2.8 · TypeScript 5.9.3 · Tailwind 4.3.3 · `next-intl` 4.14.1 · `pg` 8.23 · Inter via `next/font` · Node 24.18 · pnpm 11.9
- **Git:** `main` pushed to https://github.com/kaushiks27/spandesign-site.
- **App server:** `cd app && pnpm dev` -> http://localhost:3000. Prod: `flyctl deploy --remote-only --ha=false` from `app/`.

## Next action

**Verify B4-4, then commit B4-3 and B4-4 together.** B4-3 is still uncommitted. The walkthrough is in
[`checkpoints/b4_4_checkpoint.md`](checkpoints/b4_4_checkpoint.md); the 22 changed copy lines are
listed there and any of them can be vetoed. Note the slice went past its locked scope: the guard test
found six pages beyond the four, so sixteen extra lines were written, every one a subject rename on a
sentence already on the page.

**Then B4-5**, the SEO proof document. It now has a real remediation row, and three disclosures it
must open with rather than bury: the authority gap (#19, not closable this quarter), the invalid query
set (#17), and **the would-cite noise (#22), which undercuts a number B4-3 already published**. Price,
lead time and the acoustic value stay Michael's, and all three assistants named them as what a buyer
still would not know.

Budget remaining: **USD 45.69** of the USD 50 batch cap.

Carried, unchanged: hero video not generated; `ALERT_PHONE_TO` is Kaushik's number; Twilio auth
token not rotated (issue #12); `flyctl postgres connect` broken (issue #13); project texts missing
from Michael's copy sign-off doc. **The 22 new copy lines join the S-2 copy sign-off Michael still
owes.**

## Backlog

Carried from the slicing plans, not re-litigated here:

- **X-1** Ops track: quotes within 24 h, invoices, the monthly admin task. Own Gate 1.
- **X-2** Grid-wide AI upscale of the 281 photos.
- **X-3** "Upload your room, see it with a ceiling" (meeting 52:04).
- **X-4** CRM sync of quiz leads, after a CRM exists.
- **X-5** GA4 via Michael's GTM behind a consent banner, Search Console verification (moved out of S-5 by Kaushik, 01-09-2026). Needs his GTM id and Search Console access.
- **X-7** `spandesign.pro`, Michael's second live domain (raised by him 21-09-2026). Never examined. Two live domains selling the same thing can compete for the same words. Answer before go-live. Out of scope for batch 4 by B4-A19.
## History

Superseded "Current" blocks live in [`project_state_part_2.md`](project_state_part_2.md). Slice detail also lives in `directives/checkpoints/` and the decisions log.
