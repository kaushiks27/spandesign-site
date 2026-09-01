# Engineering Lessons — self-annealing (spandesign-site)

> **Read this before building (Step 2), and again before Step 4 verify.** This is the anti-repeat log: every time an avoidable mistake bites during development, it gets one entry here with the RULE that prevents it next time. Distinct from [`known_issues.md`](known_issues.md) (which tracks *product* bugs) — this file tracks *how we build*, so the same trap is never hit twice.
>
> **How to anneal:** when you lose time to a mistake that a rule would have prevented, append a numbered entry (newest at top of its section) as `#N | date | area | what bit | THE RULE`. Keep each entry to a few lines. Fold near-duplicates together. Never delete a rule unless it is proven wrong — mark it superseded instead.
>
> **Skills anneal too** (CLAUDE.md principle 14): when a lesson lands in a house skill's domain, fold the fix into that skill's `SKILL.md` in the same session.

## Rules (apply every session)

### Data / migrations

None yet.

### Copy / derived claims

- **L1 | 01-09-2026 | seeded from prior projects | a number shown to a user must be counted over the EXACT set it describes, and a sample is not a count.** Never infer presence, absence or frequency from a spot-check of a few rows — issue the count with the same filter as the claim. When a sentence summarizes a GROUP, either state a fact true of the whole group or let a per-member list carry each real number; an aggregate built with `max`/`any`/`first` attributes one member's value to all of them. Prove it with a test whose members have DIFFERENT values — a fixture where every member matches passes while the bug ships.
- **L2 | 01-09-2026 | seeded from prior projects | spec copy is a hypothesis, not a fact.** Before rendering a sentence a directive dictated months earlier, run the query it asserts. If the data disagrees, the data wins and the copy changes. Flag the divergence in the decisions log rather than quietly keeping the nicer sentence.
- **L4 | 01-09-2026 | bootstrap | the bundle's own documents disagreed on the asset count (298 vs 293) and both were written by us.** Two documents restating the same number is the duplicated-state bug in prose form. THE RULE: a number that appears in more than one document has one authoritative source (here, `assets/manifest.json`) and everything else points at it or is checked against it. Before quoting a count from a doc, run the count. See known issue #5.
- **L5 | 01-09-2026 | bootstrap | SPANdesign's disputed facts are traps, not gaps.** The founding year (2012 vs 2013 vs "20+ years"), any price, any lead time and any process answer are all absent or contradictory in the sources. THE RULE: if a fact is not in `site_text/<slug>.md` or a `context/meeting_notes.md` timestamp, it does not go on the page — not even a hedged version. Ask Michael. This is principle 6 in its most concrete form.

### Verification

- **L3 | 01-09-2026 | seeded from prior projects | a passing typecheck is not evidence the thing works.** Step 4 exists because "it compiles" and "it shows the right value" are different claims. Run the logic on a real sample and read the actual output before stamping a row green.
- **L6 | 01-09-2026 | bootstrap | a tool named in a plan is not a tool installed on the machine.** The bundle's install list read as done; six of the named skills plus `flyctl` and open-design were absent, and `od` silently resolves to `/usr/bin/od`. THE RULE: verify every Gate 2 install by running the binary or listing the skill directory, never by reading the README that promised it. Naming an uninstalled tool in CLAUDE.md writes a broken pointer the next session will follow.

### i18n

- **L7 | 01-09-2026 | bootstrap | the site we are replacing serves `<html lang="en">` on Dutch pages.** THE RULE: every user-facing slice is verified in BOTH languages at Step 4 — `/` Dutch and `/en` English — and `lang`, `hreflang` and image `alt` text are part of that check, not a Step 5 afterthought. A page that renders correctly in one language is half-verified.
