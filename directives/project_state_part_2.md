# Project State — history (part 2)

> Superseded "Current" blocks from [`project_state.md`](project_state.md), newest first.
> CLAUDE.md principle 15: the session that supersedes an entry moves it here in the same session.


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
