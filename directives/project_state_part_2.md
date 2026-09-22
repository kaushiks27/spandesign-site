# Project State — history (part 2)

> Superseded "Current" blocks from [`project_state.md`](project_state.md), newest first.
> CLAUDE.md principle 15: the session that supersedes an entry moves it here in the same session.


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

## v0.5 — S-3 shipped (01-09-2026), superseded by S-4 the same day

### State at the time

- **Version:** v0.5 — S-3 shipped 01-09-2026. References grid + 36 project pages live in both languages.
- **App name:** spandesign-site
- **Phase (one line):** S-3 ✅ done and verified by Kaushik; S-4 (quiz + lead store + alerts) is next and unstarted.
- **Live:** https://spandesign-site.fly.dev — **still serving the S-0 hello page.** S-1, S-2 and S-3 are on `main` and local only; nothing has been deployed since S-0. Deploying is a one-command job whenever Michael needs to see it.
- **Published URLs:** 104 (30 from S-2 + `/referenties`, `/en/references`, 36 Dutch project URLs byte-identical to WordPress at the root, 36 English under `/en/references/`). The map is `app/src/i18n/routing.ts` `pathnames`.
- **Active slicing plan:** [`01092026_spandesign_site/slicing_plan.md`](01092026_spandesign_site/slicing_plan.md) — LOCKED. B-0 🟡 (awaiting verify), S-0 ✅, S-1 ✅, S-2 ✅, S-3 ✅, S-4 → S-6 ⏳.
- **Design system:** [`design_system.md`](design_system.md). S-3 added `--scrim-strong` and the `.photo-scrim` gradient (lengths, not percentages; §1's 0.65 floor holds under every text line).
- **Waiting on Michael:** copy sign-off docs (regenerated at S-3, project text is NOT yet in them; see Next action), `project_tags_for_michael.csv` (regenerated: three display names and two cities changed), and known issue #11 (Wenteltrap: Utrecht or Veghel?).
- **Active checkpoint:** [`checkpoints/spandesign_site_in_progress.md`](checkpoints/spandesign_site_in_progress.md)
- **Verification tooling:** [`checkpoints/s3_tools/`](checkpoints/s3_tools/) (image build, filter probe, card contrast) + [`s2_tools/sweep_all.py`](checkpoints/s2_tools/sweep_all.py) (now sweeps all 104 urls) + [`s1_tools/`](checkpoints/s1_tools/) (CDP drivers, `.venv`).
- **Stack (as built):** Next.js 16.3.3 · React 19.2.8 · TypeScript 5.9.3 · Tailwind 4.3.3 · `next-intl` 4.14.1 · Inter via `next/font` · Node 24.18 (`node --test` for unit tests) · pnpm 11.9
- **Git:** `main` at `a5828f6`, pushed to private repo https://github.com/kaushiks27/spandesign-site.
- **App server:** `cd app && pnpm dev` → http://localhost:3000. Prod: `flyctl deploy --remote-only --ha=false` from `app/`.
- **Database:** `spandesign-site-db` (unmanaged Fly Postgres, `ams`, org `aura-442`), attached; `DATABASE_URL` a deployed secret. Empty until S-4.
- **Tooling installed:** 10 emilkowalski skills + 13 taste-skill skills · `flyctl` · open-design 0.21.1 (`opendesign --no-open`; project `spandesign-references-s3` holds the three S-3 variants) · `humanizer` · `uv` · `gh`.

### Next action at the time

Run **S-4 (quiz + lead store + alerts)**: Step 0 intent lock first (L4 questions, hot/warm/cold score with a shown reason, Postgres `leads`, email + one WhatsApp/SMS, honeypot + rate limit). Before or alongside: add the 36 project texts to Michael's copy sign-off doc (`build_signoff_docs.py` reads `nl.json` only today; extend it to read `project-text.json`), then pull **S-4 (quiz + lead store + alerts)**. Still carried: hero video (Kaushik), Lighthouse ≥90 not measured (three slices old), nothing deployed since S-0.

## v0.4 — S-2 shipped (01-09-2026), superseded by S-3 the same day

- **Version:** v0.4 — S-2 shipped 01-09-2026. 13 content pages live in both languages, 30 published URLs, Dutch slugs byte-identical to WordPress.
- **Phase:** S-2 done and verified by Kaushik; S-3 (references grid) next and unstarted.
- **Git:** `main` at `d937b61`, private repo `kaushiks27/spandesign-site`.
- **Live at the time:** https://spandesign-site.fly.dev still served the S-0 hello page.
- **Next action at the time:** run S-3 on top of the already-tagged `projects.json`.

## v0.3 — S-1 shipped (01-09-2026), superseded by S-2 the same day

- **Version:** v0.3 — S-1 shipped 01-09-2026. Design system + home page live in both languages.
- **Phase:** S-1 done and verified by Kaushik; S-2 (content pages) next and unstarted.
- **Git:** `main` at `bb64591`, private repo `kaushiks27/spandesign-site`.
- **Live at the time:** https://spandesign-site.fly.dev still served the S-0 hello page; S-1 was on `main` and local only.
- **Next action at the time:** run S-2, the 13 content pages, reusing the S-1 tokens and components.
- **Open at the time and still open:** the hero video is Kaushik's to generate (poster ships until then), and Lighthouse ≥90 has not been measured.

## v0.2 — S-0 shipped (01-09-2026), superseded by S-1 the same day

- **Version:** v0.2 — S-0 shipped 01-09-2026. Bilingual scaffold live.
- **Phase:** S-0 done; S-1 (design system + home page) next and unstarted.
- **Git:** `main` at `20514c8`, private repo `kaushiks27/spandesign-site`.
- **Tooling as recorded at the time:** 10 emilkowalski skills, `flyctl`, open-design 0.21.1 "installed". The open-design entry was wrong: it had never run (known issue #8, fixed at S-1).
- **Next action at the time:** run S-1, starting the open-design daemon and deriving colour tokens from the logo.

## v0.1 — workspace scaffolded (01-09-2026), superseded by S-0 the same day

- **Version:** v0.1 — workspace scaffolded 01-09-2026. No app code yet.
- **Phase:** bundle landed and plan locked; S-0 (bootstrap) not started.
- **Git:** not a git repo. `git init` not run, no remote.
- **App server:** not scaffolded.
- **Blocking installs:** emilkowalski/skills, open-design, `flyctl` — all missing.
- **Next action at the time:** run S-0 from the locked slicing plan.


## Superseded 02-09-2026 by P-3b

- **v0.9 — P-2 shipped and deployed 02-09-2026.** Every gap P-1 measured that was ours to fix was closed and the price band went onto the preview for Michael. Phase line then read: P-0, P-1, P-2, P-3a ✅, P-3b next.
- **P-3a's own entry:** GetLayers Gate 2 passed, `getlayers_start` returned its guide, five modes and `revealChoreography`; the library audit picked `cards-almanac`, `carousel-spotlight` and `shoal`, and Kaushik chose `cards-almanac` (B3-L12). Real catalogue sizes recorded there: Styles 43 · Sections 21 · Scenes 114 · Gradients 98 · Backgrounds 78 · Templates 42 · Compositions 109 (L30 corrects the earlier 10 and 1088).


## Superseded 22-09-2026 by batch 4 Gate 1 (was the batch 3 close-out block)

### Current, as it stood 02-09-2026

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

### Next action, as it stood 02-09-2026

**S-6, go-live.** Batch 3 is finished and deployed. S-6 is blocked on Michael, not on us: the price gate
(`michael_confirmed: false` in `content/pricing.json`, enforced by a test) plus his copy sign-off. See
"Waiting on Michael" above.

**Nothing is owed from batch 3.** The motion review ran on 02-09-2026 and its four blocking findings are fixed and
pushed. The 12 non-blocking rows sit in the commit message of `37eab4c` and in L19 below; none of them blocks S-6.

Carried: hero video still not generated (`HERO_VIDEO.available` is false, so the hero is a poster); `ALERT_PHONE_TO` is Kaushik's number; Twilio auth token not rotated (known issue #12); `flyctl postgres connect` broken (known issue #13); project texts still missing from Michael's copy sign-off doc.

---

## Superseded 22-09-2026 (batch 4 planned, before B4-0 ran)

### Current (as it stood)

- **Version:** v1.1 deployed. **Batch 4 is planned, not started.** Gate 1 ran 22-09-2026 and the slicing plan is written, awaiting Kaushik's lock.
- **App name:** spandesign-site
- **Phase (one line):** Website plan S-0 to S-5 ✅, **S-6 ⏳ blocked on Michael**. Batch 3 (P-0 to P-5) ✅ complete. **Batch 4 (B4-0 to B4-6) planned 22-09-2026** — the SEO proof document Michael made his decision conditional on.
- **What batch 4 is.** Michael rejected the growth proposal on 21-09-2026, not Kaushik. He rejected a black box. He agreed to one small job conditional on SEO results he can define up front and verify himself. Batch 4 does the keyword research, the competitor benchmark, the re-measurement, the remediation, and then writes the two documents that decision hangs on. See [`22092026_2pager/slicing_plan.md`](22092026_2pager/slicing_plan.md).
- **The governing rule of both documents:** confession first. Every negative is named before any positive claim, and the documents contain **no money at all** — no fee, no investment, no deliverable pricing (B4-L9, B4-L20).
- **Live:** https://spandesign-site.fly.dev, `noindex` + `Disallow: /` by design. Lighthouse warm: mobile 94 / desktop 88, accessibility 100 both. Old site https://spandesign.nl still live. **`spandesign.pro` is a second live domain we have never examined** — backlog X-7.
- **Measured proof already held** (`p1_tools/seo_audit.py`): Lighthouse SEO 100 on 7 page types x 2 widths; accessibility 100; performance 97 on Fly; structured data 14/14; extractability 48/48; AI answers 30/30 cited 6 of 6 against spandesign.nl's 16/20 cited 2 of 4. Reports in [`02092026_landing_page/p2_before_after.md`](02092026_landing_page/p2_before_after.md). **All of it is measured against Michael's own old site, never against a competitor** — which is exactly the gap batch 4 closes.
- **New credentials, all in the gitignored root `.env.local`:** `OPENAI_KEY`, `GEMINI_KEY`, `DATAFORSEO_USER`, `DATAFORSRO_API_PASS` (**typo: missing the E; rename in B4-0, do not silently edit**). DataForSEO funded with USD 50, all four API families in scope, ledger required.
- **The price is published, and gated.** `app/content/pricing.json`, `michael_confirmed: false`, a test blocks any non-preview host. **Known issue #15 stays OPEN and still blocks S-6.** B4-A13 decided only that the preview is not touched before Michael reads it.
- **Waiting on Michael:** confirm the price band, a lead time, an acoustic absorption value ([`02092026_landing_page/vragen_voor_michael_prijs.md`](02092026_landing_page/vragen_voor_michael_prijs.md)), the S-2 copy sign-off, the tag CSV, known issue #11, his mobile number, and his own photographs.
- **Active slicing plan:** [`22092026_2pager/slicing_plan.md`](22092026_2pager/slicing_plan.md) (B4-0 to B4-6, awaiting lock). Batch 3: [`02092026_landing_page/slicing_plan.md`](02092026_landing_page/slicing_plan.md) ✅. Website: [`01092026_spandesign_site/slicing_plan.md`](01092026_spandesign_site/slicing_plan.md), S-6 ⏳.
- **Active checkpoint:** [`checkpoints/spandesign_site_in_progress.md`](checkpoints/spandesign_site_in_progress.md)
- **Verification tooling:** [`checkpoints/p1_tools/`](checkpoints/p1_tools/) is the one batch 4 extends. Also `p3b_tools/`, `p5_tools/`, `s5_tools/` … `s1_tools/`. **Run them with `directives/checkpoints/s1_tools/.venv/bin/python`.**
- **Stack (as built):** Next.js 16.3.3 · React 19.2.8 · TypeScript 5.9.3 · Tailwind 4.3.3 · `next-intl` 4.14.1 · `pg` 8.23 · Inter via `next/font` · Node 24.18 · pnpm 11.9
- **Git:** `main` pushed to https://github.com/kaushiks27/spandesign-site.
- **App server:** `cd app && pnpm dev` → http://localhost:3000. Prod: `flyctl deploy --remote-only --ha=false` from `app/`.

### Next action (as it stood)

**Lock the batch 4 slicing plan, then run B4-0.** The plan is written and every decision is recorded in
[`22092026_2pager/decisions_log_b4_2pager.md`](22092026_2pager/decisions_log_b4_2pager.md) and its part 2. It needs
Kaushik's "slicing plan locked" before any build.

**B4-0 is Gate 2 and nothing else:** rename the `DATAFORSRO_API_PASS` typo, install the DataForSEO Python client
under `directives/checkpoints/b4_tools/`, prove all four API families with real calls returning real data, verify
the OpenAI and Gemini keys with real completions, write the spend ledger against the USD 50 cap, and build the
reusable skill at `.claude/skills/dataforseo-seo/`. Stop rule: if a family will not answer, re-plan rather than
substituting Apify silently.

Carried, unchanged: hero video not generated; `ALERT_PHONE_TO` is Kaushik's number; Twilio auth token not rotated
(issue #12); `flyctl postgres connect` broken (issue #13); project texts missing from Michael's copy sign-off doc.

## Superseded on 22-09-2026 by B4-3 (was the "Current" block's B4-2 detail)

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
