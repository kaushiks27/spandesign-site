# Project State — history (part 2)

> Superseded "Current" blocks from [`project_state.md`](project_state.md), newest first.
> CLAUDE.md principle 15: the session that supersedes an entry moves it here in the same session.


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
