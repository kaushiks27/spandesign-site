# Project State — spandesign-site

> Single source of truth for CURRENT state. Read at every session start. Keep the "Current" block honest, short, and token-lean: ONLY the latest slice entry + live pointers + one Next action live here. Every superseded entry moves to `project_state_part_2.md` in the same session that supersedes it (CLAUDE.md principle 15) — if this file can't be read in one Read call, it has failed.

## Current

- **Version:** v1.1 — **batch 3 is complete and deployed 02-09-2026.** The home page's proof strip is six real rooms that pin and pile (P-3b), and the hero is the GetLayers Scene `lens-refraction` refracting two SPANdesign rooms through a glass lens (P-5).
- **App name:** spandesign-site
- **Phase (one line):** P-0, P-1, P-2, P-3a, P-3b, **P-5 ✅**; **P-4 closed as not triggered** (mobile 94, its gate was <90). Batch 3 done, **including the owed `/review-animations`**. **S-6 go-live is next.**
- **Live:** https://spandesign-site.fly.dev, redeployed 02-09-2026 with the pile and the lens hero. Still `noindex` + `Disallow: /` by design. **Lighthouse warm: mobile 94 / desktop 88, accessibility 100 both.** The host is noisy (mobile read 98 / 86 / 94 across three runs); TBT, 10 ms mobile and 150 ms desktop, is the figure to trust.
- **Measured, both runs from one script** (`checkpoints/p1_tools/seo_audit.py`): Lighthouse SEO **100** on 7 page types x 2 widths; accessibility **100** everywhere after the references fix; performance **97** on all 7 page types on Fly with every LCP under 2500 ms; structured data complete **14/14**; extractability **48/48**; AI answers **30/30, cited 6 of 6** against spandesign.nl's 16/20 cited 2 of 4. Reports: [`02092026_landing_page/p2_before_after.md`](02092026_landing_page/p2_before_after.md).
- **The price is published, and gated.** `app/content/pricing.json` carries Michael's own band from the meeting at 12:33, switched on by Kaushik for the preview. `michael_confirmed` is **false**, and a test in `app/src/lib/faq.test.ts` fails the build if the site targets anything but a preview host while it stays false. **This blocks S-6.**
- **Published URLs:** 104 public + privacy + `/admin/leads`. Product and branch pages now carry a five-question FAQ block plus the price, marked up as `FAQPage`.
- **Waiting on Michael:** the three questions in [`02092026_landing_page/vragen_voor_michael_prijs.md`](02092026_landing_page/vragen_voor_michael_prijs.md) (confirm the price, the lead time, an acoustic absorption value), plus the S-2 copy sign-off, the tag CSV, known issue #11 and his mobile number.
- **GetLayers `cards-almanac` is built.** Its contract (motion + composition preserve, skin mutable) is honoured: all ten CONFIG constants ship verbatim in `app/src/components/ProofStack.tsx`, the skin is our tokens. The six rooms are curated in `app/content/proof-stack.json` with per-row provenance, and `app/src/lib/proof-stack.test.ts` fails the build if a card ever repeats a branch-tile photograph. Audit: [`02092026_landing_page/getlayers_library_audit.md`](02092026_landing_page/getlayers_library_audit.md).
- **The motion review is done** (02-09-2026, `37eab4c`). `/review-animations` over every animated surface, not just the pile and the hero: 16 findings, **4 blocking, all 4 fixed**. The quiz progress bar animated `width` (now `scaleX`); the branch tiles' hover zoom was ungated, so a tap on a phone left the photo zoomed (now gated like `ProjectCard`); the nav dropdown opened at 320ms, over the 300ms ceiling (now `--dur-menu`, 220ms in / 180ms out); the proof pile wrote `filter: brightness()` on six card-sized layers every frame (now an opacity overlay, same arithmetic, no filter pass). **The 12 non-blocking findings are logged, not applied** — the biggest is that the blanket `prefers-reduced-motion` rule deletes motion rather than reducing it, which is why `.proof-stack` and `.nav-panel` each need a hand-written escape hatch.
- **Active slicing plan:** [`02092026_landing_page/slicing_plan.md`](02092026_landing_page/slicing_plan.md) — LOCKED. P-0, P-1, P-2, P-3a, P-3b ✅, P-4 conditional. Website plan: S-0 to S-5 ✅, S-6 ⏳.
- **Active checkpoint:** [`checkpoints/spandesign_site_in_progress.md`](checkpoints/spandesign_site_in_progress.md)
- **Verification tooling:** [`checkpoints/p3b_tools/`](checkpoints/p3b_tools/) (`stack_probe.py` asserts the pile at 2 widths x 2 languages x motion/reduced; `build_hd_proof_images.py`) + `p1_tools/` + `s5_tools/` + `s4_tools/` + `s3_tools/` + `s2_tools/` + `s1_tools/`. **Run them with `directives/checkpoints/s1_tools/.venv/bin/python`** — the system python has no `websockets`.
- **Stack (as built):** Next.js 16.3.3 · React 19.2.8 · TypeScript 5.9.3 · Tailwind 4.3.3 · `next-intl` 4.14.1 · `pg` 8.23 · Inter via `next/font` · Node 24.18 · pnpm 11.9
- **Git:** `main` pushed to https://github.com/kaushiks27/spandesign-site.
- **App server:** `cd app && pnpm dev` → http://localhost:3000. Prod: `flyctl deploy --remote-only --ha=false` from `app/`.

## Next action

**S-6, go-live.** Batch 3 is finished and deployed. S-6 is blocked on Michael, not on us: the price gate
(`michael_confirmed: false` in `content/pricing.json`, enforced by a test) plus his copy sign-off. See
"Waiting on Michael" above.

**Nothing is owed from batch 3.** The motion review ran on 02-09-2026 and its four blocking findings are fixed and
pushed. The 12 non-blocking rows sit in the commit message of `37eab4c` and in L19 below; none of them blocks S-6.

Carried: hero video still not generated (`HERO_VIDEO.available` is false, so the hero is a poster); `ALERT_PHONE_TO` is Kaushik's number; Twilio auth token not rotated (known issue #12); `flyctl postgres connect` broken (known issue #13); project texts still missing from Michael's copy sign-off doc.
## Backlog

Carried from the slicing plans, not re-litigated here:

- **X-1** Ops track: quotes within 24 h, invoices, the monthly admin task. Own Gate 1.
- **X-2** Grid-wide AI upscale of the 281 photos.
- **X-3** "Upload your room, see it with a ceiling" (meeting 52:04).
- **X-4** CRM sync of quiz leads, after a CRM exists.
- **X-5** GA4 via Michael's GTM behind a consent banner, Search Console verification (moved out of S-5 by Kaushik, 01-09-2026). Needs his GTM id and Search Console access.
## History

Superseded "Current" blocks live in [`project_state_part_2.md`](project_state_part_2.md). Slice detail also lives in `directives/checkpoints/` and the decisions log.
