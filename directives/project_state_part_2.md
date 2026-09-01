# Project State — history (part 2)

> Superseded "Current" blocks from [`project_state.md`](project_state.md), newest first.
> CLAUDE.md principle 15: the session that supersedes an entry moves it here in the same session.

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
