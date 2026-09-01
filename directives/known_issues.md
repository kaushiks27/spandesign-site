# Known Issues — spandesign-site

> Open issues, newest first. Format: `#N | found DD-MM-YYYY | severity | one-line description | status`. Move resolved items to the bottom section with the fix reference.
>
> This tracks *product* bugs. How-we-build mistakes go in [`engineering_lessons.md`](engineering_lessons.md) instead.

## Open

- **#1 | found 01-09-2026 | high | `directives/01092026_spandesign_site/context/` holds Michael's revenue (~400k), margin (50%), targets and the raw 72-minute transcript, and `directives/` is not gitignored | OPEN.** The bundle README says to commit the folder; CLAUDE.md principle 8 says company data never gets committed. Both cannot be true. Settle before `git init` gets a remote: either the repo stays private and this is fine, or `context/` moves to `data/` and the pointers follow it. Decide with Kaushik, log in `decisions_log.md`.
- **#2 | found 01-09-2026 | medium | emilkowalski/skills, open-design and `flyctl` are not installed on this machine | OPEN.** All three are S-0 work under locked default L8 (install before the slice that needs it). Verify each by running it, not by reading a README. See #4 for the open-design trap.
- **#3 | found 01-09-2026 | medium | the live spandesign.nl serves `<html lang="en">` on Dutch pages | OPEN.** Named in the bundle README as "fix in S-0"; the slicing plan lists the `<html lang>` fix under S-5. Whichever slice takes it, the new site must never ship it. Do not carry it forward when porting markup.
- **#4 | found 01-09-2026 | low | `od` on macOS resolves to `/usr/bin/od`, the octal-dump utility, not nexu-io/open-design | OPEN.** `od mcp install claude-code` from the bundle README will silently hit the wrong binary. Check `command -v od` before believing an install worked.
## Resolved

- **#5 | found 01-09-2026 | low | asset counts disagreed across the bundle's own documents | RESOLVED 01-09-2026.** README said 298 (281 jpg, 15 pdf, 2 png); `spandesign_brief.md` and the slicing plan said 293 (10 pdf). Counted instead of guessing: `manifest.json` reports `unique_refs` 298, `downloaded` 298, `failed` [] over 49 source pages, and `find assets -type f ! -name manifest.json` returns 298 (281 jpg / 15 pdf / 2 png). **298 is the true number.** Fixed the sentence in `spandesign_brief.md` line 48 with the correction noted inline. The slicing plan's B-0 goal line still says 293 and was left alone because the plan is sign-off-locked (Q16) — flag it at Kaushik's B-0 verify.
