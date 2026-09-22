# Project State — spandesign-site

> Single source of truth for CURRENT state. Read at every session start. Keep the "Current" block honest, short, and token-lean: ONLY the latest slice entry + live pointers + one Next action live here. Every superseded entry moves to `project_state_part_2.md` in the same session that supersedes it (CLAUDE.md principle 15) — if this file can't be read in one Read call, it has failed.

## Current

- **Version:** v1.1 deployed. **Batch 4 slicing plan LOCKED 22-09-2026. B4-0 ✅ DONE the same day.**
- **App name:** spandesign-site
- **Phase (one line):** Website plan S-0 to S-5 ✅, **S-6 ⏳ blocked on Michael**. Batch 3 (P-0 to P-5) ✅. **Batch 4: B4-0 ✅, **B4-1 next**, B4-2 to B4-6 ⏳.**
- **What batch 4 is.** Michael rejected the growth proposal on 21-09-2026, not Kaushik. He rejected a black box. He agreed to one small job conditional on SEO results he can define up front and verify himself. Batch 4 does the keyword research, the competitor benchmark, the re-measurement, the remediation, and then writes the two documents that decision hangs on. See [`22092026_2pager/slicing_plan.md`](22092026_2pager/slicing_plan.md).
- **The governing rule of both documents:** confession first. Every negative is named before any positive claim, and the documents contain **no money at all** (B4-L9, B4-L20).
- **B4-0 ✅ all six proofs green.** `prove_dataforseo.py` exit 0 in one run: Keywords Data, Labs, On-Page instant, On-Page crawl (10 pages of spandesign.nl, onpage_score 92.98) and Backlinks. OpenAI `gpt-5.5` and Gemini `gemini-3.1-pro-preview` both answered a real prompt. Account verification (known issue #16) resolved by Kaushik the same day. See [`checkpoints/b4_0_gate2_checkpoint.md`](checkpoints/b4_0_gate2_checkpoint.md).
- **Spend so far: USD 0.2675 of the USD 50 batch cap** (USD 0.2608 measured + USD 0.0067 estimated), all inside B4-0's USD 2.00 slice cap. `checkpoints/b4_tools/spend_ledger.jsonl` is the record.
- **First real numbers, and one of them is uncomfortable.** `spanplafond` **6600/mo**, `akoestisch plafond` **1600/mo** in the Netherlands. But `spanplafond zwembad`, one of the six queries locked at P-1, returned a **null volume**. If B4-1 confirms it, a locked target query has no measurable demand and B4-L20 says we disclose that first, not last.
- **spandesign.nl already holds 38 referring domains and domain rank 100, first seen 2023-11-14.** A real asset on the OLD site, which strengthens the case for the 301 map (site job 5) and is a number Michael can check himself.
- **B4-1 must not use Labs `keyword_ideas`.** Seeded with `spanplafond` it returned a DIY chain's product range (`kunststof`, `spotjes`, `gamma verf`, `schimmel`). Use `keyword_suggestions` and `related_keywords`, and eyeball the first ten rows before building a query set.
- **Reusable skill:** `~/.claude/skills/dataforseo-seo/`, symlinked to `.claude/skills/dataforseo-seo`. Listed and invocable. Carries the 40104 trap and the reference modules.
- **Env keys** in the gitignored root `.env.local`: `OPENAI_KEY`, `GEMINI_KEY`, `DATAFORSEO_USER`, `DATAFORSEO_API_PASS` (**the DATAFORSRO typo was renamed in B4-0**). DataForSEO funded with USD 50.
- **`gemini-2.5-pro` is closed to new keys** and 404s. B4-3's Gemini leg runs on `gemini-3.1-pro-preview` by necessity. The model id is recorded beside every score.
- **Live:** https://spandesign-site.fly.dev, `noindex` + `Disallow: /` by design. Lighthouse warm: mobile 94 / desktop 88, accessibility 100 both. Old site https://spandesign.nl still live. **`spandesign.pro` never examined** - backlog X-7.
- **Measured proof already held** (`p1_tools/seo_audit.py`): Lighthouse SEO 100 on 7 page types x 2 widths; accessibility 100; performance 97 on Fly; structured data 14/14; extractability 48/48; AI answers 30/30 cited 6 of 6 against spandesign.nl's 16/20 cited 2 of 4. Reports in [`02092026_landing_page/p2_before_after.md`](02092026_landing_page/p2_before_after.md). **All of it measured against Michael's own old site, never a competitor** - the gap batch 4 closes.
- **The price is published, and gated.** `app/content/pricing.json`, `michael_confirmed: false`, a test blocks any non-preview host. **Known issue #15 stays OPEN and still blocks S-6.**
- **Waiting on Michael:** confirm the price band, a lead time, an acoustic absorption value ([`02092026_landing_page/vragen_voor_michael_prijs.md`](02092026_landing_page/vragen_voor_michael_prijs.md)), the S-2 copy sign-off, the tag CSV, known issue #11, his mobile number, and his own photographs. **Two AI models independently named the absorption value as the single field that decides whether an acoustic page is worth citing** - it is an SEO gap, not a nicety.
- **Active slicing plan:** [`22092026_2pager/slicing_plan.md`](22092026_2pager/slicing_plan.md) (LOCKED, B4-0 🟡). Batch 3: [`02092026_landing_page/slicing_plan.md`](02092026_landing_page/slicing_plan.md) ✅. Website: [`01092026_spandesign_site/slicing_plan.md`](01092026_spandesign_site/slicing_plan.md), S-6 ⏳.
- **Active checkpoint:** [`checkpoints/b4_0_gate2_checkpoint.md`](checkpoints/b4_0_gate2_checkpoint.md) · site work: [`checkpoints/spandesign_site_in_progress.md`](checkpoints/spandesign_site_in_progress.md)
- **Verification tooling:** [`checkpoints/p1_tools/`](checkpoints/p1_tools/) is the one B4-3 extends. New: [`checkpoints/b4_tools/`](checkpoints/b4_tools/), run with its own `.venv/bin/python`. Others: `p3b_tools/`, `p5_tools/`, `s5_tools/` ... `s1_tools/`.
- **Stack (as built):** Next.js 16.3.3 · React 19.2.8 · TypeScript 5.9.3 · Tailwind 4.3.3 · `next-intl` 4.14.1 · `pg` 8.23 · Inter via `next/font` · Node 24.18 · pnpm 11.9
- **Git:** `main` pushed to https://github.com/kaushiks27/spandesign-site.
- **App server:** `cd app && pnpm dev` -> http://localhost:3000. Prod: `flyctl deploy --remote-only --ha=false` from `app/`.

## Next action

**B4-1: keyword research and sector validation.** Real Dutch and English volumes, intent and
keyword ideas across the six sectors and four products; answer whether each of the six sectors has
real search demand and whether one is missing; re-derive the target query set and state the delta
from the six locked at P-1.

Two things B4-0 hands it, both load-bearing:
- **Use `keyword_suggestions` and `related_keywords`, never `keyword_ideas`** (which returned a DIY
  chain's catalogue on a `spanplafond` seed). Eyeball the first ten rows before trusting a set.
- **`spanplafond zwembad` came back with a null volume.** Confirm or refute it early. If it holds,
  a locked P-1 query has no measurable demand and that goes in the document first, not last.

Budget remaining: **USD 49.73** of the USD 50 batch cap.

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
