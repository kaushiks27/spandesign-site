# Project State — spandesign-site

> Single source of truth for CURRENT state. Read at every session start. Keep the "Current" block honest, short, and token-lean: ONLY the latest slice entry + live pointers + one Next action live here. Every superseded entry moves to `project_state_part_2.md` in the same session that supersedes it (CLAUDE.md principle 15) — if this file can't be read in one Read call, it has failed.

## Current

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

## Next action

Pull **P-2 (fix the 4 fixable gaps, deploy)**: Step 0 intent lock first. The targets are named in `02092026_landing_page/seo_audit_before.md`: LCP over 2.5 s on 7 of 7 page types, `heading-order` on `/referenties/`, no FAQPage schema on the 6 query pages, and 4 of 6 query pages not answering in their first 120 words. The price, lead-time and specification gaps stay blocked on Michael and are never invented (L5).

**Sequencing risk to settle at P-2's Step 0:** B3-L3 gives P-3 an unbounded motion budget, and P-2's headline fix is LCP. Motion added after the fix can undo it, so decide whether P-2's LCP work is re-measured at the end of P-3.

Carried, none of it blocking P-1: hero video still not generated; `ALERT_PHONE_TO` is Kaushik's number; Twilio auth token not rotated (known issue #12); `flyctl postgres connect` broken (known issue #13); project texts still missing from Michael's copy sign-off doc.

## Backlog

Carried from the slicing plans, not re-litigated here:

- **X-1** Ops track: quotes within 24 h, invoices, the monthly admin task. Own Gate 1.
- **X-2** Grid-wide AI upscale of the 281 photos.
- **X-3** "Upload your room, see it with a ceiling" (meeting 52:04).
- **X-4** CRM sync of quiz leads, after a CRM exists.
- **X-5** GA4 via Michael's GTM behind a consent banner, Search Console verification (moved out of S-5 by Kaushik, 01-09-2026). Needs his GTM id and Search Console access.
## History

Superseded "Current" blocks live in [`project_state_part_2.md`](project_state_part_2.md). Slice detail also lives in `directives/checkpoints/` and the decisions log.
