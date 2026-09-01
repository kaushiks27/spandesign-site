# Slicing Plan — 2026-05-27 CV API Migration (batch `27052026_API`)

> **FORMAT REFERENCE — this is the artifact CLAUDE.md Kickoff Gate 1 must emit.** Mirror the *structure*
> (Roadmap Tracker → per-slice ≤80w details → Locked Defaults → Decision→Slice coverage → continuation prompt),
> NOT the stack. This example is from a past Python/FastAPI project and your slices will look nothing like it.
> Copy the SHAPE, replace the content entirely.
>
> Source notes: [`27052026_API.md`](27052026_API.md) · Decisions: [`decisions_log_27052026_API.md`](decisions_log_27052026_API.md) · Template: [`plan_change_request_template.md`](plan_change_request_template.md)
> Rule: one slice per session. Each slice is browser-verifiable in isolation. Push + deploy only after Kaushik's visual-verify on that slice.
> Each slice ≤80 words, plain 10th-grade English, goals as bullets. Philosophy: "reduce the number of details and perfect each detail."
> Tracker legend (CLAUDE.md Kickoff Gate 1): ⏳ PENDING · 🟡 IN PROGRESS · ✅ DONE · ❌ BLOCKED · 🗄️ BACKLOG.
> Slice count: **2 active** (S-1, S-2) **+ 1 deferred** (S-3, follow-up batch). Locked 2026-05-27.

---

## Roadmap Tracker

| # | Slice | Source decisions | Status | Gate / Evidence |
|---|---|---|---|---|
| S-1 | CV API client + token storage + Rotation UI | Q5 | ✅ DONE (`512b759`, 2026-05-27) | Admin pastes token → Test & Save (live `projects-minimal` 200 gate) → masked confirm in card. `cv_api_config` populated, F1–F5/F8 covered by 8 tests, pytest 206/207, tsc clean, visually approved. Spec: [s1_cv_api_token_rotation.md](s1_cv_api_token_rotation.md). |
| S-2 | Sync button + preview + Commit + cascade ack | Q1, Q2, Q3, Q6, Q7, Q8 | ✅ DONE (`a119acf`, 2026-05-27) | Sync → preview → cascade ack → Commit → table refresh + Last-synced ts + `cv_sync_snapshots` row. Empty-snapshot guard added mid-verify (refuses sweep when API returns `[]` + DB has ≥1 project; `force=true` escape). pytest 221 passed / 1 skipped (+15), tsc clean, visually approved. Spec: [s2_cv_sync.md](s2_cv_sync.md). |
| S-3 | Drop upload subsystem (parsers, endpoints, `ProjectMilestone`, 23 dead Project cols, conflict picker UI) | Q1, Q4, Q9 | 🗄️ BACKLOG (follow-up batch) | Gated on S-2 green in prod for ≥1 real CV refresh. Scheduled as a separate dated batch folder once S-2 ships. |

---

## Slice Details

### S-1 — CV API client + token storage + Rotation UI

Stand up the connection to `cv.buloop.com` and let an admin rotate the API key in the browser. No Sync button yet — this slice ships only the plumbing and the key-rotation surface so S-2 can land cleanly without mixing two concerns. Token bootstraps from `CV_API_TOKEN` env on first boot, after which the DB row wins (matches the rotation-in-UI requirement).

**Goals:**
- New `app/backend/app/cv_api/` module: `httpx` client wrapping `GET /api/cv/projects-minimal` with 15s timeout + classified errors.
- New 1-row `cv_api_config` table; bootstrap from env if empty; DB-row wins after.
- `GET /api/admin/cv-config` (returns last-4 chars only) + `PATCH /api/admin/cv-config` (Test-and-Save: validate against live API before persist).
- Admin-only "CV API Key" section at top of `/admin/cv-source` — masked display `cv_revsheet_…XX` + Rotate modal (password-type input + Test & Save).
- `deployment_checklist.md` gains required secret `CV_API_TOKEN` (bootstrap only).

**Verify:** admin opens `/admin/cv-source` → sees masked key → Rotate → paste new key → Test & Save → confirm masked display refreshes. Wrong key → inline "Test failed" error, no DB write.
**Depends on:** —

---

### S-2 — Sync button + preview + Commit + cascade ack

Replace the drag-drop zone on `/admin/cv-source` with the "Sync with CV" button. One click fetches a fresh API snapshot, hashes it, runs the existing diff engine, and shows the user the same `+ ~ = ⚠` preview they see today after upload. The Commit step is atomic: either every row + cascade applies, or nothing does. Snapshots are saved for audit replay (determinism invariant).

**Goals:**
- New `POST /api/admin/cv-sync/preview` (no body; server fetches snapshot, hashes, diffs vs DB).
- New `POST /api/admin/cv-sync/commit` (accepts `snapshot_hash` + cascade acks; rejects with 409 if API state moved since preview).
- Append-only `cv_sync_snapshots` table (raw JSON + SHA-256 + timestamp + actor); rotates after 50 rows.
- Replace drag-drop zone with "Sync with CV" button + "Last synced: <ts>" line. Reuse existing diff-table component + cascade-warning + per-item ack.
- `missing_from_cv` sweep on Commit (rows absent from snapshot flip `True`; returning rows flip `False`).
- Inline error pills: bad-token (links to Rotate modal), server-unreachable, sync-interrupted. Button disabled mid-flight.

**Verify:** click Sync → diff renders → ack each cascade item → Commit → table refreshes + Last-synced ts updates + one row appears in `cv_sync_snapshots`. Kill cv.buloop.com → click Sync → red "CV server unreachable" pill; DB untouched.
**Depends on:** S-1.

---

### S-3 — Drop upload subsystem (deferred to follow-up batch)

After S-2 has run against real CV data in prod and produced ≥1 successful refresh, retire the old upload path. This is a pure deletion slice — no new behaviour, only schema + code shrinkage. Lives in a new dated batch folder (`directives/DDMMYYYY_cv_upload_cleanup/`) so the rollback boundary stays clean.

**Goals:**
- Delete `POST /api/admin/cv-import/preview` + `POST /api/admin/cv-import/commit` endpoints and their router.
- Delete `app/backend/app/cv_import/parsers.py` + `diff.py` (and the `xlrd` + `openpyxl` deps if no other consumer).
- Drop `ProjectMilestone` table + the conflict picker / row-pick UI components.
- Drop the 23 Project columns sourced only from `CVJobInfoExport.xls` (named list locked at start of that batch's Step 0).
- Update `file_map.md` + `dependency_map.md` + `known_issues.md` (clear the "lingering upload code" row).

**Verify:** `/admin/cv-source` still works end-to-end via Sync; pytest green; no dead imports.
**Depends on:** S-2 green in prod ≥1 real CV refresh.

---

## Locked Defaults (from interview 2026-05-27, see decisions log for full rationale)

1. **Q1 — Drop milestone uploads entirely.** No xlsx files anywhere in the new world. Table populates from API.
2. **Q2 — Preview-then-commit Sync UX.** Reuses existing diff infrastructure; user clicks Commit explicitly.
3. **Q3 — Project absent from API → `missing_from_cv=True`.** Same sweep behaviour as today's upload; no auto-demote, no hard-delete.
4. **Q4 — Schema cleanup deferred to follow-up batch (S-3).** Upload code lingers briefly so Sync has an escape hatch in early prod.
5. **Q5 — Single shared dev/prod token + DB-backed rotation UI.** Env var bootstraps; DB row wins after; rotation requires Test-and-Save against live API.
6. **Q6 — Manual Sync only.** No scheduler, no page-load auto-fetch. Last-synced timestamp shown next to the button.
7. **Q7 — Cascade-warning UI preserved.** Per-item ack survives for `prod_start` / `prod_end` / `ship_end` changes (money-math safety).
8. **Q8 — Atomic snapshot + inline error pills.** All-or-nothing; classified errors (bad-token / unreachable / interrupted); button locked mid-flight.
9. **Q9 — Scope locked to CV-only.** No other uploads exist in the app today.

---

## Decision → Slice coverage

| Decision | S-1 | S-2 | S-3 (deferred) |
|---|---|---|---|
| Q1 — Drop milestone uploads | — | — (no new behaviour) | ✅ deletes parsers + `ProjectMilestone` |
| Q2 — Preview-then-commit | — | ✅ both endpoints |  — |
| Q3 — `missing_from_cv` sweep | — | ✅ Commit step | — |
| Q4 — Cleanup deferred | — | — | ✅ this slice |
| Q5 — Token + Rotation UI | ✅ full | reused by Sync | — |
| Q6 — Manual trigger + Last-synced ts | — | ✅ button + ts line | — |
| Q7 — Cascade-warning preserved | — | ✅ reused component | — |
| Q8 — Atomic + inline errors | ✅ error classes | ✅ pills + 409 staleness guard | — |
| Q9 — CV-only scope | ✅ scope boundary | ✅ scope boundary | ✅ scope boundary |

---

## Per-slice session loop (reference)

Per CLAUDE.md Prompting Protocol: Kickoff Gates → Step 0 (Smallest Slice + Intent Lock) → Step 1 (Design Brief) → Step 2 (Implementation) → Step 3 (Intent-vs-Delivered Audit) → Step 4 (Verification) → Step 5 (Commit + Push) → Step 6 (Pointer/State Sync) → Step 7 (Rolling Checkpoint + Continuation Prompt).

Each slice gets its own spec file (`s1_cv_api_token_rotation.md`, `s2_cv_sync.md`) at kickoff; this slicing plan is the index.

---

```
### Continuation prompt
Continue CV API migration — read project_state.md + directives/27062026_migration_API/slicing_plan.md, then start S-1 (CV API client + token + Rotation UI) per CLAUDE.md protocols.
```
