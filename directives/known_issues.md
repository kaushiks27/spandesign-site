# Known Issues — spandesign-site

> Open issues, newest first. Format: `#N | found DD-MM-YYYY | severity | one-line description | status`. Move resolved items to the bottom section with the fix reference.
>
> This tracks *product* bugs. How-we-build mistakes go in [`engineering_lessons.md`](engineering_lessons.md) instead.
>
> **Renumbered 22-09-2026 (B4-4):** the company-name gap B4-3 raised was filed as #19, which B4-2 had
> already used for the SERP authority gap two slices earlier. It is now **#21**. B4-2's pair (#19, #20)
> cross-reference each other, so the later duplicate moved. Anything written before 22-09-2026 that says
> "issue #19" and describes four pages means #21.

## Open

- **#27 | found 19-10-2026 | high | spandesign.pro does not appear on Google (Kaushik's screenshot `19102026_launch/image copy 2.png`, query "spandesign netherlands") | OPEN.** ROOT CAUSE: the domain has been crawlable for under an hour (L-2 deploy v14, ~13:28 UTC) and NOTHING tells Google it exists: before today it was GoDaddy parking, then `noindex` + `Disallow: /`; no Search Console (X-5 deferred, L-A9); zero inbound links (spandesign.nl, LinkedIn, Crunchbase all point at .nl); IndexNow does not reach Google. The site itself is correct (200, `index, follow`, robots Allow, sitemap 106 urls, checked as Googlebot 13:56 UTC). FIX: Search Console domain property (TXT in GoDaddy) + submit sitemap + Request indexing for `/` and `/en/`; then links from LinkedIn / .nl / a Business Profile. IndexNow (Bing, feeds ChatGPT/Copilot search) sent 13:57 UTC, HTTP 202. Expectation: even indexed, the brand query "spandesign" will favour .nl (25 years, all the links) for weeks. UPDATE 19-10-2026 ~14:30 UTC: Search Console domain property verified (Kaushik's Google account), sitemap `https://spandesign.pro/sitemap.xml` submitted (a mistaken home-page entry removed), Request indexing done for the key pages. Close when `site:spandesign.pro` returns the home page. Note: no `google-site-verification` TXT visible on ns49/ns50 at verify time; recheck at L-3.

- **#25 | found 19-10-2026 | low | the `www` CNAME on spandesign.pro still reads `spandesign.pro.`, not Fly's `jpp8mzg.spandesign-site.fly.dev` | OPEN, harmless.** Kaushik edited it in GoDaddy at L-1; both GoDaddy nameservers still served the old value ~15 min later (serial `2026101902`). www works today because it follows `@`, which points at Fly, and its certificate is issued. Recheck with `checkpoints/l1_tools/dns_check.sh` at L-3; if still old, re-edit with a screenshot of the saved row.

- **#24 | found 24-09-2026 | medium | PageSpeed now scores an "Agentic Browsing" category and we cannot read it | OPEN, unmeasured.** Kaushik's own PSI run shows **our site 2 of 3 and spandesign.nl 0 of 2** on a category Google calls Agentic Browsing. That is the closest thing Google ships to measuring the thing this whole project is built for, whether an AI agent can use the page, and **we do not know what our failing check is.** Two routes both closed today: the category is not in `lighthouse@13.4.1`, which is what every number in this repo was measured with, and the PSI API returned HTTP 429 on the anonymous daily quota. **Nothing in either document claims anything about it**, which is correct and is also a gap, because we are ahead on it and cannot say why. Close it by getting a PSI API key or a Lighthouse version that carries the category, then measuring it on both sites the way every other number here was measured. Evidence: `22092026_2pager/image.png` and `image copy.png`.

- **#23 | found 22-09-2026 | low | the product pages publish a property `Service` does not define, and the schema.org validator warns on it | OPEN, found by B4-5.** `validator.schema.org` returns 0 errors and 4 blocks on `/spanplafond/`, and one warning: `UNKNOWN_FIELD` for `inLanguage` on the `Service` node. `inLanguage` is valid on `WebPage` and on `CreativeWork`; it is not in `Service`'s property list. It is a warning and not an error, and nothing about the page is wrong for a reader. It is a one line removal in `app/src/lib/jsonld.ts`. **It is deliberately NOT fixed in B4-5**, for two reasons: B4-5 is a document slice whose locked intent excluded site code, and the screenshot the document ships shows `1 WARNING`, so fixing the code without retaking the picture would put a stale image in front of a client. Fix the code and the screenshot in the same slice, or neither. The document names the warning and says what it is, so Michael does not discover it. Evidence: `directives/checkpoints/b4_5_tools/shots/` and the validator's own JSON response.

- **#22 | found 22-09-2026 | medium | `would_cite` is a judgement that moves on its own, and B4-3's headline numbers are built on it | OPEN, owned by B4-5.** B4-4's re-run flipped two cells from cite to no-cite, both `fabric-ceiling` against `/en/stretch-ceiling/`, with the models' written reasons almost word for word unchanged and the five-fact score 5 of 5 before and after. `b4_4_tools/recheck_flip.py` then asked the identical question three more times per model against the page in its post-fix state, unchanged between the three asks (B4-4 DID edit that page, so "untouched" was only ever true between the re-asks, and B4-5 corrected the wording where it had leaked into the client document): **Claude answered cite=true 1 of 3, ChatGPT 1 of 3, and the score was 5 of 5 on all six asks.** So the five-fact score is a count and is stable; would-cite is a judgement call that lands either side of the line on a borderline query. The consequence: B4-3's "would-cite: Claude 28 of 30, ChatGPT 23, Gemini 24" is a single draw from a distribution, not a measurement, and B4-5 must either re-ask each cell N times and report the spread, or state plainly that the number carries run-to-run noise and lead with the score instead. Evidence: `checkpoints/b4_4_tools/flipcheck.json` and `before_after.json`.

- **#19 | found 22-09-2026 | high | we do not appear on any SERP that matters, and the gap is authority | OPEN, owned by B4-5, only partly closable.** B4-2 asked `serp_competitors` for the 50 domains that rank for the 22 Dutch terms with real demand. Neither `spandesign.nl` nor the new site is one of them. spandesign.nl holds 38 referring domains and ranks for 72 Dutch keywords; the weakest of the three competitors the SERP picked holds 371 and 845, the strongest 761 and 993. No amount of code closes a link gap this size this quarter, so B4-5 states it first and plainly rather than letting Michael find it. What IS closable is in #20. Evidence: [`22092026_2pager/competitor_benchmark.md`](22092026_2pager/competitor_benchmark.md).
- **#20 | found 22-09-2026 | medium | the new site publishes the fewest schema types of any domain measured | RESOLVED 22-09-2026 (B4-4), commit `cf281b0`.** Fixed on the live Fly host: **the home page now publishes 6 types against the 2 measured here**, past our own old WordPress's 5 and the best competitor's 4. `Organization` was added to the existing node's type array rather than as a duplicate node, `WebPage` is emitted per page, and the home page adds an `ItemList` of the four products it really renders. **A one-item `BreadcrumbList` was deliberately NOT added** although this issue names it and `easy-noisecontrol.nl` ships one: a trail with one stop states nothing true. Measured on Fly with this issue's own parser in `b4_4_tools/measure_b4_4.py`. Original finding follows.
  Original: Its home page emits `WebSite` and `LocalBusiness`, two types. `easy-noisecontrol.nl` and `mvkantoor.nl` emit four each, and our own old WordPress emits five. `Organization`, `WebPage` and `BreadcrumbList` are the three we do not publish on the home page. This is the one head-to-head row we lose that is entirely ours to fix, it is a change to what the page emits rather than a rebuild, and B4-L17 makes fixing it the bar for the phrase "best in class". Measured free, same method on all five domains, in `checkpoints/b4_tools/bench_probe.py`.

- **#17 | found 22-09-2026 | high | the site's target query set is invalid, and a shipped document measures against it | OPEN, owned by B4-3 and B4-5.** B4-1 measured the six queries locked at P-1 and four of them have no search volume at all: `spanplafond zwembad`, `akoestisch plafond kantoor`, `akoestisch plafond school`, `spanplafond hotel`. The two English ones return 10/mo and 0/mo. Dutch buyers do not type the product and the building together. The consequence is not the pages, which are still the proof a buyer wants, but the claims: every before/after number in [`02092026_landing_page/p2_before_after.md`](02092026_landing_page/p2_before_after.md) and both `seo_audit_before.md` and `seo_audit_after.md` are measured against queries nobody searches, so "cited 6 of 6" describes a test we set ourselves. Close it by re-measuring on `target_query_set` in [`22092026_2pager/keyword_research.json`](22092026_2pager/keyword_research.json) at B4-3, and by disclosing it in the B4-5 document before any positive claim (B4-L20, B4-L22). Do not quietly restate the old numbers.
- **#18 | found 22-09-2026 | medium | the site is organised around ceilings, and the demand is around acoustic panels | OPEN, content decision for Michael.** `akoestische panelen` and `akoestische wandpanelen` each measure 22,200/mo in the Netherlands against 6,600 for `spanplafond`, and `acoustic panels` is 3,600/mo in English. SPANdesign makes this product. The site treats it as a sub-feature of ceilings, so the largest single block of Dutch demand has no page built to answer it. This is copy and information architecture, not code, and it needs Michael's input on what he actually sells and installs before anything is written. It also raises the value of the unanswered acoustic absorption value (alpha-w or NRC), which two AI models independently named as the field that decides whether an acoustic page is worth citing.
- **#15 | found 02-09-2026 | high | the website publishes a price Michael has not confirmed | OPEN, published on Kaushik's authority 19-10-2026 (L-2).** UPDATE 19-10-2026: live on spandesign.pro with `approved_by: "Kaushik, on Michael's behalf"`, `approved_on: 2026-10-19` (L-A5, re-confirmed in the L-2 session). The test was widened, not deleted: `priceMayGoPublic()` accepts `michael_confirmed` OR a named, dated approval, and the Docker build now runs `pnpm test`, so the gate blocks a real deploy. Still awaiting Michael's own word; close by setting `michael_confirmed`. HISTORY: Kaushik published his own band from the meeting at 12:33 on 02-09-2026 so Michael can read it on the preview, which is `noindex` with `Disallow: /`. `app/content/pricing.json` records this as `confirmed: true, michael_confirmed: false`, and the last test in `app/src/lib/faq.test.ts` fails the build if the site targets anything but a preview host while that gap stands. Close it by getting his written yes and setting `michael_confirmed`, or by setting `confirmed` back to false. The question is in `directives/02092026_landing_page/vragen_voor_michael_prijs.md`.

- **#14 | found 02-09-2026 | medium | the site had never been measured | RESOLVED 02-09-2026 (P-1, P-2).** Baseline and after-run in `directives/02092026_landing_page/`. Lighthouse SEO 100, accessibility 100, performance 97 on every page type on Fly, extractability 48/48, AI answers 30/30.
- **#14 | found 02-09-2026 | medium | the site has never been measured: no Lighthouse run, no rich-results test, no read by an AI extractor, five slices after S-1 promised performance ≥90 | OPEN, closes at batch 3 P-1.** Every SEO/AEO claim in the pointer files is a description of code, not a number. `directives/02092026_landing_page/slicing_plan.md` P-1 builds the audit that produces the number; P-2 fixes what it finds.

- **#12 | found 01-09-2026 | high | the Twilio account was suspended, so no lead alert could reach Michael's phone | RESOLVED 01-09-2026, same session.** The API answered `account ACb269...5291 with status 4 is not active`, usage records were empty and no message had ever been sent. The likely cause is recorded in the env file itself: a note that the auth token had been shown in a chat screenshot, and Twilio scans public sources for leaked tokens. Kaushik reactivated the account during the session. Proven working end to end: message `SM020070e789d3597805132f527f203aa1`, from `+13313203372`, **delivered**. **Still open inside this:** `MICHAEL_ALERT_NUMBER` is currently Kaushik's number, not Michael's, and the auth token flagged as leaked has still not been rotated. **Added 19-10-2026 (L-0):** the same auth token (Fly digest `fd18ac7f264904c1`) is used by four live Fly apps (spandesign-site, dental-voice-ops-api, ud-dialer, aura-hq) and five local env files, so rotating it is a BuLoop-wide job. Kaushik deferred it: backlog X-8 in `19102026_launch/slicing_plan.md`. Twilio supports zero-downtime rotation (`POST /v1/AuthTokens/Secondary`, then `/Promote`).

- **#11 | found 01-09-2026 | low | the old `wenteltrap-utrecht` page is titled Utrecht but carries the Mars Food Europe (Veghel) text word for word | OPEN, ask Michael.** The new site publishes it with no city and the Mars text, since that is what the source says. Michael should say which building the photographs show; the fix is then a line in `build_projects.py` (`CITY_OVERRIDES`) and `project-text.json`, no code.

- **#10 (updated at S-3):** `app/public/projects/` adds 241 photographs, 51.9 MB, capped at 1400px (Kaushik's pick, all photos). The repo and the Fly image are now roughly 75 MB of static assets. Same plan: measure the image before S-6; move to a CDN or volume only if it hurts.


- **#6 | found 01-09-2026 | low | the bundle README's open-design install command does not install anything | OPEN (documented, not yet corrected in the bundle).** `od mcp install claude-code` fails twice over: `od` is `/usr/bin/od`, and the agent name is `claude`, not `claude-code`. The hosted `https://open-design.ai/install.sh` is a 75-line wrapper that exits unless `od` is already on PATH, and `@open-design/cli` is a 404 on npm. The real macOS route is the DMG. Fixed on this machine with a `~/.local/bin/opendesign` shim; the bundle README still carries the wrong line.
- **#3 | found 01-09-2026 | medium | the live spandesign.nl serves `<html lang="en">` on Dutch pages | RESOLVED 01-09-2026 for the new site.** `src/app/[locale]/layout.tsx` derives `lang` from the route param, so the bug cannot be reintroduced by editing copy. Verified live: `/` serves `lang="nl"`, `/en` serves `lang="en"`. The old site keeps the bug until S-6 retires it.
## #21 - four pages never wrote the company's name (RESOLVED 22-09-2026 by B4-4, commit `cf281b0`)

**Fixed, and the class closed with it.** On the live Fly host all four pages now carry the name twice
in the text an extractor reads, against once before, and that once was inside an email address. The
re-run bought all 108 new-site cells again: **32 moved up, 0 moved down, and all 32 are on these four
pages and no others.** The five-fact score is now 5 of 5 on every query for all three assistants, 36
of 36 each, against Claude 30, ChatGPT 23 and Gemini 23 before.

Two fixes, because one would not have held. `SPANdesign BV` is the first line of the ContactBlock
address, which is inside `<main>` on every page, and each page names the company in its own prose.
`app/src/lib/attribution.test.ts` fails the build if either stops being true. Writing that test BEFORE
fixing the four pages is what found **six more pages** that had been scoring 5 of 5 only because a
shared FAQ answer, or a project row that happens to be SPANdesign's own office, carried the name
(lesson L46).

Original finding follows.


`/akoestische-oplossingen/`, `/en/acoustic-solutions/`, `/branches/zwembad/` and
`/en/sectors/swimming-pool/` contain the string "SPANdesign" exactly once each, inside the address
`info@spandesign.nl`, and nowhere in their text. All three assistants scored these pages 4 of 5 and
several declined to cite them, with the reason given as "noemt de leverancier niet expliciet bij
naam". Every other page names the company in a sentence and scores 5 of 5, so this is not a template
fault, it is four pages of copy. Measured across 150 model answers in
[`22092026_2pager/seo_audit_b4.md`](22092026_2pager/seo_audit_b4.md); it is the ONLY one of the five
facts failing anywhere on our site. **Fix in B4-4: one sentence per page, in that page's language.**

## Resolved

- **#13 | found 01-09-2026 | medium | the Fly Postgres superuser password rotation in S-0 left `flyctl postgres connect` unusable | RESOLVED 19-10-2026 by L-0, commit `73f7474`.** Known issue #7 rotated the printed password with `ALTER ROLE`, but the cluster's own `OPERATOR_PASSWORD` was never updated to match, so flyctl authenticates with a stale value and every `flyctl postgres connect` returns `password authentication failed for user "postgres"`. Nothing on the site depends on it (the app authenticates as its own attached user), but it means there is currently **no operator route into the production database**, which is exactly the thing you need on the day something goes wrong. S-4 sidestepped it by running Postgres 18 locally in Docker. The fix is to set a new `OPERATOR_PASSWORD` secret on `spandesign-site-db` and `ALTER ROLE postgres` to the same value, in one session, without printing either (lesson L12). **Fixed:** a new `OPERATOR_PASSWORD` was imported over a pipe (never printed), the DB restarted healthy 3/3, and `ALTER ROLE postgres` was set from the machine's own env with statement logging off. Proof: operator login fails before and answers `ok` after; `flyctl postgres connect` returned `current_user = postgres`. Script: `checkpoints/l0_tools/fix_db_operator.sh`.
- **#7 | found 01-09-2026 | medium | the Postgres superuser password for `spandesign-site-db` was printed into an agent transcript on 01-09-2026 | RESOLVED 19-10-2026 by L-0, commit `73f7474`.** `flyctl postgres create` prints the connection string once and it was not redacted. **Rotated the same session** (`ALTER ROLE` confirmed) and the old value deleted from the scratchpad. Blast radius was small: the cluster has only a private ingress IP (`fdaa:…`), no public route, and the app authenticates as a separate attached user, not `postgres`. Re-check at S-6 that no copy of the old value survives anywhere. **Closed:** the leaked first value was still the cluster's `OPERATOR_PASSWORD` secret until L-0 replaced it (fingerprint `932c49c7` → `8553391e`), so it now opens nothing.
- **#10 | found 01-09-2026 | low | the repo carries 22 MB of download files in `app/public/downloads/` and the `.git` directory is 101 MB | RESOLVED 19-10-2026, measured by L-0.** The 16 documents the old site serves are committed as public assets (locked default L11 applies the same logic to the 298 scraped assets). It is correct that they ship: they are the documents a specifier downloads. Two consequences to keep in view. The push after S-2 took over two minutes, and every one of those bytes goes into the Fly image, so **the deploy image is now large enough that it should be measured before the S-6 go-live**, not discovered then. If it hurts, the fix is a CDN or Fly volume for the PDFs rather than deleting them, and `content/downloads.json` already carries each file's sha256 so a move can be verified byte for byte. **Measured:** the deployed image is 152.7 MB compressed in 11 layers, largest 72.1 MB. Not a problem for Fly; no CDN move needed.

- **#1 | found 01-09-2026 | high | `context/` holds Michael's revenue, margin and the raw transcript, and `directives/` is not gitignored | RESOLVED 01-09-2026.** Kaushik's call at the S-0 intent lock: the repo is a **private** GitHub repo (`kaushiks27/spandesign-site`, verified `isPrivate=true` after the first push), and that is accepted as sufficient protection for `context/`. The bundle README and principle 8 are reconciled by the repo being private, not by moving the folder. `data/` and secrets stay gitignored regardless — this decision covers `context/` only. **If the repo is ever made public, this reopens.**
- **#2 | found 01-09-2026 | medium | emilkowalski/skills, open-design and `flyctl` not installed | RESOLVED 01-09-2026 (S-0).** All 10 emilkowalski skills copied verbatim from `26_ Xyvorine_Engine/.claude/skills/` into `.claude/skills/`, each verified to carry a `SKILL.md`. `flyctl` v0.4.96 installed to `~/.fly/bin` and added to `~/.zshrc`; `flyctl version` and `flyctl auth whoami` both run. open-design 0.21.1 installed from the DMG. See #6 for what the bundle got wrong about that install.
- **#4 | found 01-09-2026 | low | `od` resolves to `/usr/bin/od`, not open-design | RESOLVED 01-09-2026 (S-0).** Sidestepped rather than fought: the shim is named `opendesign` at `~/.local/bin/opendesign`, so it cannot collide. `command -v od` still returns `/usr/bin/od` and that is now harmless. Project MCP config in `.mcp.json` points at the shim's absolute path.
- **#5 | found 01-09-2026 | low | asset counts disagreed across the bundle's own documents | RESOLVED 01-09-2026.** README said 298 (281 jpg, 15 pdf, 2 png); `spandesign_brief.md` and the slicing plan said 293 (10 pdf). Counted instead of guessing: `manifest.json` reports `unique_refs` 298, `downloaded` 298, `failed` [] over 49 source pages, and `find assets -type f ! -name manifest.json` returns 298 (281 jpg / 15 pdf / 2 png). **298 is the true number.** Fixed the sentence in `spandesign_brief.md` line 48 with the correction noted inline. The slicing plan's B-0 goal line still says 293 and was left alone because the plan is sign-off-locked (Q16) — flag it at Kaushik's B-0 verify.

## #8 — open-design was installed but had never run (RESOLVED 01-09-2026, S-1)

**Symptom.** `opendesign` died instantly with `ERR_MODULE_NOT_FOUND: Cannot find package 'better-sqlite3'`. The MCP server in `.mcp.json` answered every call with `cannot reach the OpenDesign daemon at http://127.0.0.1:7456`. S-0 recorded this tool as installed and verified.

**Two independent causes, both in the vendor's packaging.**

1. **ABI.** `better-sqlite3`, `sharp`, `node-pty`, `hyperframes` and `blake3-wasm` are native modules compiled for **Electron's** ABI (145). The S-0 shim ran the daemon on **system node 24**, ABI 137. That combination can never work. Fix: `ELECTRON_RUN_AS_NODE=1` with the Electron binary at `/Applications/Open Design.app/Contents/MacOS/Open Design`, which is a headless node of the right ABI and needs no GUI session. (The GUI itself does not launch on this machine — `open -a` returns 0, no process, no crash report — but with this route the GUI is not needed.)
2. **Resolution.** The installer leaves every native module *and* all ten `@open-design/*` packages in `node_modules/.ignored/`, where bare-specifier resolution cannot reach them. `node_modules/@open-design/` exists but is empty.

**What was changed on this machine (reversible).**

- Symlinks added in `/Applications/Open Design.app/Contents/Resources/app/node_modules/`: `better-sqlite3`, `blake3-wasm`, `fsevents`, `hyperframes`, `node-pty`, `sharp`, each pointing at its `.ignored/` original.
- Symlinks added in `.../node_modules/@open-design/`: `agui-adapter`, `components`, `contracts`, `diagnostics`, `download`, `host`, `platform`, `plugin-runtime`, `registry-protocol`, `release`.
- `~/.local/bin/opendesign` rewritten to use the Electron runtime. The comment block in that file explains why.
- To undo: delete those symlinks. Nothing was copied, moved or deleted; `.ignored/` is untouched.

**Proof it is fixed.** Daemon logs `[od] listening on http://127.0.0.1:7456`, `lsof` shows the LISTEN socket, `opendesign tools directions --json` returns the five built-in directions, and the MCP `list_projects` call returns `{"projects":[]}` instead of a connection error.

**Note.** 0.21.1 is the latest published release, so "reinstall it" was never a fix. The daemon must be running for any Gate 3 design exploration; start it with `opendesign --no-open`.

## #16 - the DataForSEO account was not verified, and every paid family was refused (RESOLVED 22-09-2026, B4-0)

All four paid families return HTTP 403 with `status_code: 40104`, "Please verify your account
before using the API. You can complete verification in the user panel: https://app.dataforseo.com/".

**It is not a credentials problem and not a funding problem.** The free `appendix/user_data`
endpoint authenticates on the same credentials in the same session and reports login
`kaushik@buloop.com` with a balance of USD 51.00. Free passes, paid is refused: the signature of
an unverified account.

**It is not the B4-0 stop-rule condition.** That rule fires when a family will not answer. These
families were never reached. No re-plan is owed, and nothing was substituted for them.

**RESOLVED.** Kaushik verified the account the same day. `prove_dataforseo.py` then passed all five
checks in one run, exit 0: Keywords Data, Labs, On-Page instant, On-Page crawl (10 pages) and Backlinks.

**One thing worth keeping.** Clearing verification is NOT instant. For several minutes afterwards the
same request returned 20000 on 2 of 8 attempts and 40104 on the rest, because the flag propagates
across their fleet node by node. `dfs_client.raw()` now carries a bounded retry on 40104 alone, which
logs every time it fires. See lessons L34 (amended), L36 and L37.

## #9 — `next dev` keeps regenerating `app/AGENTS.md` and `app/CLAUDE.md` (open, low)

S-0 deleted both as a competing instruction source (lesson L10). They came back the moment `next dev` ran in S-1. The file is written by `node_modules/next/dist/server/lib/generate-agent-files.js` and says so in its own header: removing it from a diff only recreates it, and committing it keeps the tree clean.

Their content does not actually conflict with this repo's rules; it restates L10 ("this is NOT the Next.js you know, read `node_modules/next/dist/docs/`"). **Decision for S-1: commit them rather than fight the generator**, and treat `CLAUDE.md` at the repo root as the single source of truth as before. Revisit only if Next starts writing guidance that contradicts ours.


## #26 — the hero scrim dims the whole photograph to protect text in one third of it (open, raised by Kaushik 02-09-2026; renumbered from a duplicate #15 on 19-10-2026, L47. Older files call it #15)

**Symptom.** The landing page's hero room reads grey rather than as a white stretch ceiling. Screenshot: [`02092026_landing_page/bugs/image.png`](02092026_landing_page/bugs/image.png).

**Measured on that screenshot**, which is a real browser rendering the real page, not a headless capture (L32):

| | mean luminance |
|---|---|
| `hero-poster.jpg` as the photographer shot it | **180** / 255 |
| its ceiling (top 45% of the frame) | **189** |
| the hero as the page shows it | **105** |
| left third, where every word of copy sits | 110 |
| right third, no text on it at all | **102.5** |

**Cause.** `Hero.tsx`'s scrim is a vertical-only gradient holding a flat `--scrim` (0.65) from 40% to 76% of the frame height, so it spans the full width. The copy occupies roughly the left third. The two thirds carrying no text are dimmed as hard as the third that does — 102.5 against 110 is within noise. The scrim value itself is not wrong: S-1 measured 0.65 as what white text needs over a blown-out white ceiling, and the contrast sweep still reports 0 failures. What is wrong is that it is applied everywhere instead of where the text is.

**Not a bug in the image pipeline.** The optimizer returns a correct 2560x1429 JPEG, and the sweep reports the hero `<img>` complete with a non-zero `naturalWidth` at both widths.

**Compounding.** `HERO_VIDEO.available` is still false, so this dimmed poster is the whole hero.

**Candidate fixes, none built:** a directional scrim that is strong under the copy and clears across the frame; a local vibrancy panel behind the copy only (the site header already uses that material); a crop that puts the copy over a naturally darker part of the room. Needs its own Gate 1 slice.
