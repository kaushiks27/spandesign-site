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

### Execution speed

- **L13 | 01-09-2026 | S-0 post-mortem | roughly 30 of 55 tool calls produced no information.** The five biggest holes, each now a hard rule in CLAUDE.md's **Execution Speed** section: prose documentation was trusted over the artifact registry (11 calls on one install, and the registry answered it in one); an error's own remediation line was ignored for five calls; `rm -rf node_modules` was used as a diagnostic; lint/tsc/build ran as three calls with a clean rebuild between edits; and questions were asked before the environment probe finished, so there were three question rounds instead of one. THE RULE: the speed rules are checked in the enforcement self-check before reporting done, and a miss is logged here like any other repeat-able mistake.

### Framework versions and tooling

- **L8 | 01-09-2026 | S-0 | a documented install command is not an install.** The bundle's `od mcp install claude-code` failed three ways at once: `od` is macOS's octal-dump utility, the hosted `install.sh` is a wrapper that exits unless the CLI is already present, the npm package is a 404, and the agent name is `claude`, not `claude-code`. THE RULE: before writing an install command into a plan, run it. When a tool ships as a desktop app, find its real binary inside the bundle (`Contents/Resources/`) and put a **non-colliding** shim on PATH rather than shadowing a system command. This is L6 applied to the install line itself, not just the install.
- **L9 | 01-09-2026 | S-0 | a config key that is read back is not a config key that is applied.** pnpm 11 renamed `onlyBuiltDependencies` to `allowBuilds`. `pnpm config get onlyBuiltDependencies` happily echoed the old key back while pnpm ignored it, so `pnpm install` kept exiting 1 and blocking `pnpm exec`. Three edits were spent trusting the readback. THE RULE: verify a config change by the BEHAVIOUR it was supposed to change (here, `pnpm install; echo $?`), never by reading the setting back. A getter that reflects your input proves only that you wrote it.
- **L10 | 01-09-2026 | S-0 | this Next.js is not the Next.js in training data.** Next 16 renamed the `middleware.ts` file convention to `proxy.ts`, and folders prefixed with `_` are private and never routable (an `__probe` test route 404s for that reason alone). `create-next-app` also drops its own `CLAUDE.md`/`AGENTS.md` into the app folder, which contradicts this repo's single-source-of-truth rule and must be deleted. THE RULE: on a major-version scaffold, read the deprecation warnings the build prints and act on them in the same slice; they are cheapest to fix before any page depends on the old shape. `node_modules/next/dist/docs/` carries the version's real docs.
- **L11 | 01-09-2026 | S-0 | `next-intl`'s `<Link locale=...>` silently defeats `localePrefix: "as-needed"`.** Passing an explicit `locale` prop sets `forcePrefix` internally, so the Dutch link rendered `/nl` instead of `/`. It 307s to the right place, so every click still worked and the bug was invisible in the browser, but it published a duplicate Dutch URL for every page and cost a redirect hop. Caught only by reading the rendered `href`s. THE RULE: build locale-switch hrefs with `getPathname`, and verify a language toggle by reading the actual `href` attributes in the served HTML, not by clicking it.

### Verification

- **L3 | 01-09-2026 | seeded from prior projects | a passing typecheck is not evidence the thing works.** Step 4 exists because "it compiles" and "it shows the right value" are different claims. Run the logic on a real sample and read the actual output before stamping a row green.
- **L6 | 01-09-2026 | bootstrap | a tool named in a plan is not a tool installed on the machine.** The bundle's install list read as done; six of the named skills plus `flyctl` and open-design were absent, and `od` silently resolves to `/usr/bin/od`. THE RULE: verify every Gate 2 install by running the binary or listing the skill directory, never by reading the README that promised it. Naming an uninstalled tool in CLAUDE.md writes a broken pointer the next session will follow.

### Secrets

- **L12 | 01-09-2026 | S-0 | a redaction pattern written from one line of expected output missed the line that mattered.** `flyctl postgres create` prints the password twice: once as `Password:` and once inside `Connection string: postgres://user:PASS@host`. The filter caught the first and published the second into the transcript. THE RULE: when a command is known to print a credential, never filter its output — write it to a file and print only the fields you name. Treat any `://user:pass@` form as a credential line. And a rotation path must be proven BEFORE the risky command runs: `flyctl postgres connect -c` is the config-file flag, not a SQL flag, and the fix was to pipe SQL on stdin.

### i18n

- **L7 | 01-09-2026 | bootstrap | the site we are replacing serves `<html lang="en">` on Dutch pages.** THE RULE: every user-facing slice is verified in BOTH languages at Step 4 — `/` Dutch and `/en` English — and `lang`, `hreflang` and image `alt` text are part of that check, not a Step 5 afterthought. A page that renders correctly in one language is half-verified.
