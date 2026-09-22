# Project State — spandesign-site

> Single source of truth for CURRENT state. Read at every session start. Keep the "Current" block honest, short, and token-lean: ONLY the latest slice entry + live pointers + one Next action live here. Every superseded entry moves to `project_state_part_2.md` in the same session that supersedes it (CLAUDE.md principle 15) — if this file can't be read in one Read call, it has failed.

## Current

- **Version:** v1.1 deployed. **Batch 4: B4-0 ✅, B4-1 ✅ and B4-2 ✅, all 22-09-2026. B4-3 next.**
- **App name:** spandesign-site
- **Phase (one line):** Website plan S-0 to S-5 ✅, **S-6 ⏳ blocked on Michael**. Batch 3 (P-0 to P-5) ✅. **Batch 4: B4-0 ✅, B4-1 ✅, B4-2 ✅, B4-3 next, B4-4 to B4-6 ⏳.**
- **What batch 4 is.** Michael rejected the growth proposal on 21-09-2026, not Kaushik. He rejected a black box. He agreed to one small job conditional on SEO results he can define up front and verify himself. Batch 4 does the keyword research, the competitor benchmark, the re-measurement, the remediation, and then writes the two documents that decision hangs on. See [`22092026_2pager/slicing_plan.md`](22092026_2pager/slicing_plan.md).
- **The governing rule of both documents:** confession first. Every negative is named before any positive claim, and the documents contain **no money at all** (B4-L9, B4-L20).
- **B4-1 ✅ keyword research.** [`keyword_research.md`](22092026_2pager/keyword_research.md) + [`.json`](22092026_2pager/keyword_research.json) · [checkpoint](checkpoints/b4_1_keyword_research_checkpoint.md). Its findings are the four bullets below.
- **B4-2 ✅ (commit `997ef40`) the SERP named three competitors and none of them sells stretch ceilings.**
  [`22092026_2pager/competitor_benchmark.md`](22092026_2pager/competitor_benchmark.md) +
  [`.json`](22092026_2pager/competitor_benchmark.json). `serp_competitors` over the 22 Dutch terms returned
  `akoestiekwinkel.nl`, `easy-noisecontrol.nl` and `mvkantoor.nl`, all acoustic. Plameco placed 8th.
  USD 0.2704 of the USD 8.00 slice cap. See [`checkpoints/b4_2_competitor_benchmark_checkpoint.md`](checkpoints/b4_2_competitor_benchmark_checkpoint.md).
- **NEITHER OF OUR DOMAINS APPEARS ANYWHERE IN THE 50 DOMAINS THE SERP RETURNED.** We were not
  outranked, we were absent. spandesign.nl holds 38 referring domains and 72 organic keywords against
  371 to 910 and 778 to 993 for the three. That gap is authority, not code, and no build closes it
  this quarter. It is the first thing B4-5 has to say.
- **The new site publishes the fewest schema types of anyone measured**: 2 on the home page against 4
  for two competitors and 5 for our own old site. `Organization`, `WebPage` and `BreadcrumbList` are
  missing. Cheap, ours, and it goes to B4-4. Where we win is speed: Lighthouse mobile 98/100/100
  against 41 and 51, which does not outrank 761 referring domains and is reported after the losses.
- **FOUR OF THE SIX QUERIES LOCKED AT P-1 HAVE NO MEASURABLE SEARCH VOLUME.** `spanplafond zwembad` (B4-0's null, confirmed), `akoestisch plafond kantoor`, `akoestisch plafond school`, `spanplafond hotel`. The two English ones measure 10/mo and 0/mo. Dutch buyers do not type the product and the building together. **Every before/after number in [`02092026_landing_page/p2_before_after.md`](02092026_landing_page/p2_before_after.md) is measured against these six**, so B4-3 re-measures on the new set and B4-5 discloses this first, not last (B4-L20, B4-L22).
- **Two of the six sectors have real search demand.** Offices **840/mo** and hotels/restaurants **250/mo**. Swimming pools 70, schools 20, museums 20, healthcare 20, all thin. Thin is not empty: it means search is not the channel that reaches those four, not that the market is absent. Bands: ≥100 real, 10-99 thin, <10 none.
- **The biggest Dutch demand is acoustic panels, not stretch ceilings.** `akoestische panelen` and `akoestische wandpanelen` each **22,200/mo** against `spanplafond` 6,600. SPANdesign makes this product and the site barely names it. The one real gap B4-1 found, and it is content, not code.
- **Only 2% of Dutch ceiling demand carries a sector word**, and 3,530/mo is consumer demand (bathrooms, DIY chains, Plameco) that Michael cannot sell to. The branch grid earns its place as proof of work done before, not as the traffic route.
- **English is small and should not be justified on volume.** 4,310/mo in NL and 1,310/mo in BE across 57 terms, of which `acoustic panels` is 3,600. Keep `/en` for international buyers and AI answers.
- **DataForSEO Labs holds no English keyword database for NL or BE** (NL is Dutch only; BE is French, Dutch, German). English volume is measurable via Google Ads but English terms cannot be discovered, so that half of the set was written by us. B4-2 onward must not treat the two halves as the same kind of evidence.
- **Spend so far: USD 1.9061 of the USD 50 batch cap** (USD 1.8994 measured + USD 0.0067 estimated), reconciled to the DataForSEO account balance to the cent. `checkpoints/b4_tools/spend_ledger.jsonl` is the record. **USD 48.09 remains.** Note L42: `on_page/task_post` bills its full page reservation and refunds what it does not crawl, so a ledger built on envelope costs over-reports until it is reconciled.
- **spandesign.nl already holds 38 referring domains and domain rank 100, first seen 2023-11-14.** A real asset on the OLD site, which strengthens the case for the 301 map (site job 5) and is a number Michael can check himself.
- **Reusable skill:** `~/.claude/skills/dataforseo-seo/`, symlinked to `.claude/skills/dataforseo-seo`. Carries the 40104 trap, the `keyword_ideas` trap, and B4-1's two: the location/language check (L38) and seed vocabulary (L39).
- **Env keys** in the gitignored root `.env.local`: `OPENAI_KEY`, `GEMINI_KEY`, `DATAFORSEO_USER`, `DATAFORSEO_API_PASS`. DataForSEO funded with USD 50; balance USD 50.74 at B4-1 start.
- **`gemini-2.5-pro` is closed to new keys** and 404s. B4-3's Gemini leg runs on `gemini-3.1-pro-preview` by necessity. The model id is recorded beside every score.
- **Live:** https://spandesign-site.fly.dev, `noindex` + `Disallow: /` by design. Lighthouse warm: mobile 94 / desktop 88, accessibility 100 both. Old site https://spandesign.nl still live. **`spandesign.pro` never examined** - backlog X-7.
- **The price is published, and gated.** `app/content/pricing.json`, `michael_confirmed: false`, a test blocks any non-preview host. **Known issue #15 stays OPEN and still blocks S-6.**
- **Waiting on Michael:** confirm the price band, a lead time, an acoustic absorption value ([`02092026_landing_page/vragen_voor_michael_prijs.md`](02092026_landing_page/vragen_voor_michael_prijs.md)), the S-2 copy sign-off, the tag CSV, known issue #11, his mobile number, and his own photographs. **Two AI models independently named the absorption value as the single field that decides whether an acoustic page is worth citing** - and B4-1 now shows acoustics is where the demand is, so it is the highest-value unanswered question on his list.
- **Active slicing plan:** [`22092026_2pager/slicing_plan.md`](22092026_2pager/slicing_plan.md) (LOCKED, B4-3 next). Batch 3: [`02092026_landing_page/slicing_plan.md`](02092026_landing_page/slicing_plan.md) ✅. Website: [`01092026_spandesign_site/slicing_plan.md`](01092026_spandesign_site/slicing_plan.md), S-6 ⏳.
- **Active checkpoint:** [`checkpoints/b4_2_competitor_benchmark_checkpoint.md`](checkpoints/b4_2_competitor_benchmark_checkpoint.md) · site work: [`checkpoints/spandesign_site_in_progress.md`](checkpoints/spandesign_site_in_progress.md)
- **Verification tooling:** [`checkpoints/b4_tools/`](checkpoints/b4_tools/) now holds the full B4-1 pipeline (`seeds.py`, `en_terms.py`, `harvest.py`, `measure_ads.py`, `analyse.py`, `report.py`) plus 64 cached responses under `raw/` and `raw_ads/`. [`checkpoints/p1_tools/`](checkpoints/p1_tools/) is the one B4-3 extends. Others: `p3b_tools/`, `p5_tools/`, `s5_tools/` ... `s1_tools/`.
- **Stack (as built):** Next.js 16.3.3 · React 19.2.8 · TypeScript 5.9.3 · Tailwind 4.3.3 · `next-intl` 4.14.1 · `pg` 8.23 · Inter via `next/font` · Node 24.18 · pnpm 11.9
- **Git:** `main` pushed to https://github.com/kaushiks27/spandesign-site.
- **App server:** `cd app && pnpm dev` -> http://localhost:3000. Prod: `flyctl deploy --remote-only --ha=false` from `app/`.

## Next action

**B4-3: re-measure our own site, across three assistants.** Extend `p1_tools/seo_audit.py` to the
re-derived query set so every number describes the queries the document claims matter, and extend
`aeo_probe.py` from Claude alone to Claude, ChatGPT and Gemini. Per-assistant results reported
separately, never averaged (B4-L16). Any assistant that cannot be reached is named as unreached.

What B4-2 hands it:
- **We do not appear on any SERP that matters.** 50 domains came back for the 22 Dutch terms and
  neither of ours is among them. The AEO measurement is now the more honest half of the story,
  because the organic half is a loss we cannot argue with this quarter.
- **Two of the five domains block automated clients**, differently and inconsistently. Expect the
  same when probing assistants, and record what was refused rather than scoring it as bad.
- **The schema gap is ours and it is cheap**: the new site's home page publishes 2 types against
  4 and 5 elsewhere. B4-4 closes it.

Budget remaining: **USD 48.09** of the USD 50 batch cap.

Carried, unchanged: hero video not generated; `ALERT_PHONE_TO` is Kaushik's number; Twilio auth
token not rotated (issue #12); `flyctl postgres connect` broken (issue #13); project texts missing
from Michael's copy sign-off doc.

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
