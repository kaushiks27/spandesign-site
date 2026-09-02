# Decisions Log — spandesign-site

> Intent-locks and Q&A answers, newest first, under dated headings. Batch-specific interviews live in `directives/DDMMYYYY_<feature>/decisions_log_<batch>.md` — for the website that is [`01092026_spandesign_site/decisions_log_b2_website.md`](01092026_spandesign_site/decisions_log_b2_website.md) (the 16 questions behind L1–L16). This file holds session intent-locks and cross-cutting decisions. When it crosses 300 lines, move the older tranche to `decisions_log_part_2.md` and link it from this header.

<!-- Newest entries go directly below this line -->

## 02-09-2026 — P-2 intent lock (the four fixable gaps, plus the pricing answers)

**Slice.** Fix what P-1 measured, give the six query pages a question-led opening and a real FAQ block with FAQPage schema, and produce the pricing and lead-time answers as a sheet Michael signs. **Not in scope:** publishing any price before he signs it, the GetLayers motion (P-3), the DNS switch.

**P-1's headline finding was corrected before this lock, and it shrank the slice.** "LCP over 2.5 s on 7 of 7 page types" was a localhost artefact; on the fly.dev host every page type is 2041 to 2511 ms and only the project page is over, by 11 ms. See lesson L28. So P-2's technical half is two small fixes, not a performance project.

| Q | Question | Answer |
|---|---|---|
| P2-1 | With the technical half now small, what does the slice hold? | **Fold the pricing work in.** The FAQ blocks and the answers that belong in them are the same work, so splitting them would write the copy twice |
| P2-2 | How far does the research go, when nothing unvetted is published? | **Reuse ours, scrape for context, sheet for Michael.** The meeting bands and `spandesign_facts.md` from `25_AI_company/01_AI_company_01` are the base; Dutch competitors are read for context only; the Hormozi hat turns it into a question sheet with a recommended answer per question |
| P2-3 | Does Michael's own 20k floor go on the site? | **A band, after he confirms the wording.** Traceable to the meeting, published only once he approves the sentence. So P-2 writes the sentence and the sheet; it does not ship the number |

**What the other repo already holds, found during this lock rather than assumed.** `25_AI_company/01_AI_company_01/directives/roles/` has all 8 role dossiers researched and cited, Hormozi included. `directives/01092026_span_design_prio1_2/offer/` holds a finished grand slam offer batch built from `spandesign_facts.md`, with a EUR 20.000 floor locked for the flyer and Michael's own bands quoted from the meeting at 12:33: good orders 100k to 250k, a large part 20k to 50k, a few under 10k. So the price is not an unknown, it is an unconfirmed-for-web known. Lead time, quote turnaround and slots per month are listed there as genuinely not known.

**Defaults taken without asking:**
- **The FAQ blocks are built from the 11 existing source-backed FAQ items**, selected per page, not newly invented. New questions are only added where a source supports the answer.
- **The price band is written into the copy as a gated string** that renders nothing until Michael's answer arrives, so shipping it later is a content change and not a code change.
- **Competitor pages are read for context only** and never quoted, never priced into our copy. A scraped number is a competitor's number.
- **`seo_audit.py --label after` is the gate**, and no row may regress.

**Locked by Kaushik 02-09-2026.**


## 02-09-2026 — P-1 intent lock (SEO/AEO audit, measured proof, no site changes)

**Slice.** Measure the site as built and publish a ranked gap list with a number on every row, plus the same measurements on the live spandesign.nl so Michael has a real before and after. **Not in scope:** any change to the site, any fix, any copy. Those are P-2.

| Q | Question | Answer |
|---|---|---|
| P1-1 | No Anthropic key on the machine, and B-0's Scrapegraph script imports a `dream100` folder that was never copied into this repo, so it cannot run | **The key is in the repo-root `.env.local`** (`ANTHROPIC_KEY`, gitignored by `.gitignore:18`, untracked, confirmed). So both halves ship: the extractability probe that needs no key, and a real Claude read of our pages and the old site's |
| P1-2 | The old spandesign.nl is live and serving 200. Measure it too? | **Yes**, the six pages our six queries target. Without it the report compares us to a standard rather than to what Michael has today, and the go-live decision has no number |
| P1-3 | Which six queries define success | **Pool, office, school, hotel.** `spanplafond zwembad`, `akoestisch plafond kantoor`, `akoestisch plafond school`, `spanplafond hotel`, `stretch ceiling swimming pool`, `acoustic ceiling office`. Both languages, four branches, and every one has real projects behind it in the grid |
| P1-4 | S-5's two probes already pass. Re-run or rebuild? | **Re-run as is.** Their output becomes rows in the report. New code is only what is missing: Lighthouse, schema required-field checks, the AI-crawler fetch, and the AEO probe |

**Deviation from B3-L4, flagged rather than taken quietly.** The locked default named Scrapegraph-ai as the AEO tool. P-1 calls the Anthropic API directly over stdlib `urllib` instead. Scrapegraph-ai 2.2.2 needs Python 3.12 and pulls the whole LangChain tree to do what one HTTPS POST does here, and the thing being measured is our own HTML, which we already fetch. The mechanism B3-L4 bought (a real model reading a real page and being scored) is unchanged. Apify stays unused, as locked.

**Defaults taken without asking:**
- **Performance is measured on production builds only.** A `next dev` server is slow by construction, so a Lighthouse performance score from it would be a fiction. Local production build with `SITE_INDEXABLE=true` for the SEO and accessibility audits (the fly.dev preview is `noindex` by design and would fail the SEO audit on purpose), plus the live Fly host and the live old site for performance over a real network.
- **Seven page types, not a sample** (L1): home, product, branch, project detail, references grid, FAQ, contact. Both languages where the check is language-sensitive.
- **The audit reports what it measures, including our own failures.** A red row against our own S-5 work is the point of the slice.

**Locked by Kaushik 02-09-2026.**


## 02-09-2026 — S-5 closed on Kaushik's approval; batch 3 Gate 1 interview

**S-5.** Kaushik approved the site as served on https://spandesign-site.fly.dev ("I approve what we have on fly today so you may close S-5"). `pnpm verify` exit 0, committed `0d39b3c`, pushed. That approval is S-5's Step 4.

**Batch 3.** New directive [`02092026_landing_page/02092026_landing_page.md`](02092026_landing_page/02092026_landing_page.md): (1) SEO/AEO audit with measured proof, fix the gaps, deploy; (2) home page motion built with GetLayers. One-round interview and the locked defaults B3-L1 to B3-L8 live in [`02092026_landing_page/decisions_log_landing_page.md`](02092026_landing_page/decisions_log_landing_page.md); the plan is [`02092026_landing_page/slicing_plan.md`](02092026_landing_page/slicing_plan.md), **locked by Kaushik the same day** (P-0 ✅, P-1 to P-3 active, P-4 conditional). Headline decisions: GetLayers admitted with the Apple review as the anti-clutter gate (amends L7); motion budget "whatever GetLayers gives", Lighthouse measured after with a conditional tuning slice; proof is a measured before/after with no paid calls.

## 01-09-2026 — S-3 intent lock (references grid)

**Slice (locked).** `/referenties` (EN `/en/references`): all 36 projects as a photo card grid with branch × product filters synced to the URL; 36 project detail pages with the old page's photos in page order, its own text, tags with evidence, related projects; the S-2 project tables become links; "Referenties" enters the header. NOT in slice: new tags, reconciling Michael's tag sheet, deploy, quiz, Lighthouse.

**Q&A this round (one round, all four answered with the default):**

| # | Question | Answer |
|---|---|---|
| 1 | Dutch detail URL | **Root, byte-identical to WordPress**: `/zwembad-aquamar-katwijk`. Zero 301s. English at `/en/references/<slug>`. next-intl sorts static templates before dynamic ones, so `/faq` and friends still win. |
| 2 | Photo budget | **All 234 photos**, long edge capped at 1400px, only downscaled when larger. Adds roughly 35 to 45 MB; known issue #10 tracks the weight. |
| 3 | Grid scope | **All 36**, including the 10 with `branch: null`. Any branch filter hides them; the home proof strip keeps excluding them. |
| 4 | Gate 3 | **Run 3 open-design variants** of the grid page, Kaushik picks one. |

**Defaults taken without asking:** filtering is client-side with `router.replace` keeping `?branche=&product=` in the URL, so the page stays prerendered; English param names and values come from the routing slugs (`?sector=swimming-pool&product=acoustic`), one source; related projects = same branch first, then a shared product, never self, max 3; per-project text lives in `content/project-text.json` (NL from the source page, humanizer pass, then EN, each entry carrying `source_url`); the 8 projects whose source page has only a title and photographs get no body paragraph rather than an invented one (L5); photos and their order come from `site_text/<slug>.md`, filtered against `manifest.json`, so every image carries its source url.

**Mid-slice decisions, same day.**

- **Gate 3 pick: variant B, immersive** (Kaushik, from three open-design renders in project `spandesign-references-s3`: A editorial, B immersive, C architectural). Photography leads, text on the photo over the scrim gradient, sticky translucent filter bar. C's per-chip counts were folded in.
- **The "Schermafbeelding" files ship.** They were opened before deciding: they are screen grabs of room photographs (the lit wall at Interpolis, the light cylinders at the Biënnale), and for four projects they are the only photographs. My first exclusion regex also matched the word "logo" inside At Sea's photographer-named files (`H0A4038-HDR-LOGO_72dpi.jpg`); exclusion is now by exact path of the two theme logo files. Result: 241 photos, 51.9 MB, every project has at least one.
- **Two cities corrected at the generator, not in the output.** The extractor had written a note into `wenteltrap-utrecht`'s city field ("Veghel (paginatitel vermeldt Utrecht; de tekst noemt Veghel)"), and S-2's tables were printing it. The page title and the page text disagree, so under L5 that project publishes no city; HAS drops its "(Den Bosch)" alias. Both raw values survive as `city_raw`. Michael is asked about Wenteltrap in `project-text.json`'s note.
- **Humanizer pass, read as one set:** two sentences said something the source did not ("dat maakt lawaai" about the Ooghduyne slide, "in een oude kerk galmt het" about Esbeek). Both removed. `copy_lint.py` now checks `project-text.json` too: 682 strings, 0 findings.
- **Unit tests run under plain Node** (`node --test`, type stripping, no new dependency). That forced two small structural choices: the taxonomy moved out of `content.ts` (which imports JSON) into `lib/taxonomy.ts`, and `lib/projects.ts` uses relative `.ts` imports (`allowImportingTsExtensions`), because Node resolves neither the `@/` alias nor an extensionless import.

## 01-09-2026 — S-2 intent lock (content pages)

**Slice (locked).** 13 content pages in Dutch and English: 4 product, 6 branch, about, FAQ, downloads. Reuses the S-1 tokens and components. NOT in this slice: the references grid and project detail pages (S-3), the quiz (S-4), JSON-LD / 301s / GA4 (S-5).

**Q&A this round.**

| # | Question | Answer |
|---|---|---|
| 1 | URL slugs, and do the English pages mirror the Dutch? | **Dutch slugs byte-identical to the WordPress URLs; English slugs translated** via `next-intl` `pathnames`. Kaushik first asked for the business consequence: the seven pages that already rank keep their exact URL and so need no 301 at all, and the English pages still carry an English keyword. Apple localizes the path prefix and keeps slugs English worldwide, but only because its slugs are proper nouns; "spanplafond" is a Dutch common noun a buyer types, so the same underlying principle (the URL matches what the reader would say) gives Dutch-on-`/`, English-on-`/en`. |
| 2 | Branch pages are new. Which URL shape? | **`/branches/zwembad`**, English `/en/sectors/swimming-pool`. Rejected `/spanplafond-zwembad` because it welds one product to each branch when most branches buy two or three. Rejected flat `/zwembad` because three project slugs already begin `zwembad-`. |
| 3 | 26 routes in one session, or split? | **Whole S-2 as locked.** The 13 pages share one template pair, so the marginal cost per page is copy, not code. |
| 4 | Branch pages need project examples but `proof.json` tags only 15 of 36 and zero hotel/horeca. | **Tag all 36 now and list them.** Pulls S-3's tagging forward into S-2. Michael's confirmation sheet therefore also moves earlier. |

**Consequences of Q4, accepted.** `content/projects.json` supersedes `content/proof.json` this slice rather than at S-3, so S-3 inherits a tagged set instead of building one. Every tag carries the source field it was read from and a confidence, because several pages carry only a name and a city.

**Defaults taken without asking (override any and I will change them).**

- **Internal routes are structured, external URLs are flat.** `next-intl` cannot translate a dynamic parameter's value, so `/branches/[branch]` would have published `/en/sectors/zwembad`. The internal route is `/branch/zwembad` and each of the 13 pages gets a literal `pathnames` entry, which is what lets the Dutch and English slugs differ. Verified against the installed `next-intl` types, not from memory: `Pathnames` is `Record<string, ...>`, so literal keys are legal.
- **No project is filed under a branch the source does not support.** Where a page carries only a name and a city, or the building is a shop, a showroom or a private house, `branch` is null and the reason is recorded. A null is visible and fixable; a guess is not. This is L5 and principle 6.
- **The YouTube film on the downloads page is linked, not embedded.** An embed loads Google's player and sets cookies before any consent, which L13 forbids.
- **A `/contact` page is added** even though S-2's goal line does not name it: the header links to Contact, the WordPress `/contact/` URL must survive, and it costs one reuse of `ContactBlock`. It carries no form; S-4 replaces that with the quiz.
- **The consumer line (L9) lives in the footer**, sitewide, pointing at the Wuijts Wooncomfort showroom in Tilburg. The `particulieren` page stays dropped.

## 01-09-2026 — S-0 shipped, and a speed post-mortem

- **S-0 is ✅.** Commit `20514c8` on `main`, pushed to the private repo `kaushiks27/spandesign-site`. Live at https://spandesign-site.fly.dev, Fly `ams`, org `aura-442`. `spandesign-site-db` attached. `pnpm verify` green.
- **Postgres kind: unmanaged (`fly pg`), not managed (`fly mpg`).** Decided by precedent at Kaushik's instruction ("check what company brain repo did"): every DB across the personal, `aura-442` and `unlimited_design` orgs is unmanaged, and company_brain/Hippo went further still. Hippo's pgvector workaround does not apply here — a `leads` table needs no extension. Trade accepted: Fly does not support unmanaged Postgres and we own disaster recovery. Fly's daily volume snapshots (5-day retention) are the DR story until S-4 makes the table real.
- **Kaushik asked, mid-slice, for the execution to be at least 2x faster next slice**, excluding his own approval time. Post-mortem run against the actual call log, not from memory: ~30 of 55 tool calls produced no information. Root causes and their fixes are now a numbered **Execution Speed** section in CLAUDE.md, referenced from Gate 2, Step 0, Step 2 and the enforcement self-check, and logged as lesson L13. The concrete changes: one batched session-start read, absolute paths only, one question round per slice, run the fix an error names before theorising, never delete state to debug, verify config by behaviour, resolve installs from the registry, and a single `pnpm verify` script replacing three calls.

## 01-09-2026 — S-0 intent lock (bootstrap)

**Locked slice (S-0, whole).** Install the Gate 2 tools, scaffold `app/` as Next.js + TypeScript + Tailwind + `next-intl` with NL at `/` and EN at `/en/` and a header toggle that keeps the page, get lint + tsc + build green, provision Fly Postgres and deploy a hello page to Fly `ams` in the Aura org, then `git init` and push to a private GitHub remote. NOT in this slice: design tokens, real copy, hero video, quiz, grid.

**Answers given by Kaushik this session:**

- **Q A | S-0 stays whole, not split.** The Fly deploy and Postgres stay in this session rather than moving to an S-0b. Accepted cost: the slice pauses mid-build for `fly auth login` and for the Aura org slug.
- **Q B | `git init` plus a private GitHub remote.** A private repo is accepted as sufficient protection for `directives/01092026_spandesign_site/context/` (Michael's revenue, margin, targets, raw transcript). **This closes known issue #1** with that reasoning on the record. `data/` and secrets stay gitignored regardless — the private-repo decision covers `context/` only, not PII or keys. `gh` is authenticated as `kaushiks27`.
- **Q C | open-design is installed now, in S-0**, not deferred to S-1, following the plan text literally.
- **Q D | Fly org slug is read, never guessed.** Kaushik completes `fly auth login` in the browser when prompted; the exact slug is confirmed from `fly orgs list` before any app is created.
- **Q E | open-design installs from the signed DMG.** Download `open-design-0.21.1-mac-arm64.dmg`, verify it against the published `.sha256`, mount, copy to `/Applications`. Kaushik launches it once and hands over the Settings → MCP server snippet. Homebrew is NOT installed (rejected as a larger machine footprint than the slice needs).

**Gate 2 preflight, verified on disk rather than from a README (lesson L6):**

- All 10 emilkowalski skills already exist locally at `26_ Xyvorine_Engine/.claude/skills/` — `apple-design`, `animate`, `emil-design-eng`, `review-animations`, `find-animation-opportunities`, `improve-animations`, `animation-vocabulary`, `prototype`, `pick-ui-library`, `ask-sonner`. Copied in, no network needed.
- Present: `humanizer`, Node 24.18.0, pnpm 11.9.0, `uv`, `gh`, `git`.
- Missing: `flyctl`, `brew`, open-design. `od` resolves to `/usr/bin/od` (known issue #4 confirmed by running it).
- **The bundle's open-design install command is wrong.** `od mcp install claude-code` and `curl -fsSL https://open-design.ai/install.sh | sh` do not install the CLI — the hosted script is a 75-line wrapper that exits if `od` is not already on PATH, and `@open-design/cli` returns 404 on npm. The real macOS route is the DMG desktop app. Logged as lesson L8 and known issue #6.

## 01-09-2026 — workspace scaffolded

- Workspace bootstrapped with the `workspace_bootstrap` skill: CLAUDE.md, directives pointer files, Gate 1 planning templates, `.gitignore`, `data/`.
- **App name: `spandesign-site`** (Kaushik, this session). Matches the name S-0 uses in the locked slicing plan, so plan and repo refer to the same thing.
- **The task-bundle-2 folder was MOVED, not copied**, from `resources/to_other_repo/` to `directives/01092026_spandesign_site/` (Kaushik, this session). One copy on disk: two copies of the same plan is the duplicated state principle 15 calls a bug. `resources/` is gone.
- **Nothing is `[PENDING BRIEF]`.** Unlike a cold bootstrap, the brief, the plan and the 16 locked defaults arrived with the bundle. Every domain claim in CLAUDE.md traces to `spandesign_brief.md`, `slicing_plan.md` or `README.md` in the feature folder.
- **Three deviations from the stock `workspace_bootstrap` template, taken deliberately:**
  1. **Gate 1 is marked already done.** The website's slicing plan was locked 01-09-2026 under Q16. A fresh Gate 1 would re-plan settled work. The gate still fires for genuinely new work; X-1 (ops) is named as the known example.
  2. **Gate 3 names emilkowalski/skills + open-design, not `impeccable_fe`.** Locked default L7 binds this repo's design to those. `impeccable_fe`, `superpower_planning` and `find_skills` are also not installed on this machine, so naming them would have written three broken pointers into CLAUDE.md on day one.
  3. **Operating principle 9 says SPANdesign's voice, not Kaushik's.** Locked default L3: this is a client site. The em-dash ban and the banned-buzzword list carry over unchanged; the premium-word rules from growth plan D5 are added.
- **Next decision owed:** the S-0 intent lock. Then known issue #1 (whether Michael's revenue, margin and transcript can be committed) before this repo gets a git remote.

## 01-09-2026 — S-1 intent lock (design system + home page)

**Slice (locked).** Design tokens derived from the SPANdesign logo + `directives/design_system.md`, then the **full home page as the slicing plan specifies it**: hero (video slot, poster-first), one-line promise, quiz entry, 4 product tiles, 6 branch tiles, proof strip, contact block. Dutch at `/`, English at `/en`.

**Prerequisite ordering.** Gate 3's open-design is broken on this machine (see known issue #8). Kaushik chose **repair open-design first**, then generate the 3 home variants through it and pick one. The repair is the session's first action; if it cannot be made to work, S-1 stops and reports rather than silently dropping the L7 exploration step.

**Q&A this round (one round, per Execution Speed rule 3):**

| # | Question | Answer |
|---|---|---|
| 1 | open-design will not run; Gate 3 calls it mandatory. Proceed how? | **Repair open-design first**, variants after. Not the in-repo fallback. |
| 2 | Ship the full home this session, or split tokens+hero+contact? | **Full home as planned.** Flagged: the tiles point at S-2 pages that do not exist yet and the proof strip has no `projects.json` until S-3; Kaushik accepted both. |
| 3 | Logo blue `#0085CA` is 4.03:1 on white, under the 4.5:1 rule. | **Two-step blue.** `#0085CA` for large display text, borders and non-text accents; `#0072AD` (5.24:1) for body-size links and small text on white. The logo file itself is never recoloured. |
| 4 | No hero video exists (Higgsfield is Kaushik's job). | **Poster-first, video slot wired.** Poster is shot 1, `assets/2019/07/BDF2110.jpg` (Zwembad Ooghduyne, Julianadorp). `<video>` renders only when `hero.webm`/`hero.mp4` exist, so dropping the files in later needs no code change. |

**Defaults taken without asking (override any of these and I will change them):**

- **Proof strip data.** No `content/projects.json` until S-3, so S-1 writes a minimal `content/proof.json` whose every row carries the `site_text/<slug>.md` source url it came from. S-3 supersedes it; it is not a second copy of project data, it is the same data arriving early.
- **Home copy.** Michael's own line "STRETCH YOUR IMAGINATION" is kept as the hero (traceable to `site_text/home.md`, and it is his voice, not ours). A problem-first Dutch subline is written under it per L3. All home copy still goes to Michael in the S-2 sign-off doc; nothing here is final until he reads it.
- **No invented facts.** No founding year, no price, no lead time, no project Michael has not confirmed (L5).

**Colour derivation (measured, not chosen).** `assets/2019/10/Span-Design-Logo-RGB-v2.png` (1750×628) is flat two-colour across 149,426 opaque pixels: `#1D1D1B` (87.3%) and `#0085CA` (12.7%, H=200.5 S=100% L=39.6%). There is no third colour in the logo. Measured contrasts: ink on white 16.88:1, logo blue on white 4.03:1.

## 01-09-2026 — S-4 intent lock (quiz + lead store + alerts)

**Slice.** A multi-step quiz replacing the contact form, scoring each lead hot/warm/cold with a written reason, storing it in Postgres `leads`, alerting by email, with a password-gated page where Michael sees the reason and can correct a wrong score. **Not in scope:** CRM sync (X-4), GA4/consent (S-5), hero video.

| Q | Question | Answer |
|---|---|---|
| S4-1 | Phone alert channel, given WhatsApp Business needs Meta verification | **Twilio SMS, written behind one swappable adapter** so WhatsApp is later a config change, not a rewrite |
| S4-2 | Where the quiz lives as a URL | **On `/contact`** (`/en/contact`), the WordPress-identical URL already linked from the header, footer, both CTAs and 36 old project pages. Inherits its Google history, needs no 301 |
| S4-3 | Michael's score-correction surface (principle 7) | **Password-protected `/admin/leads`**: score, reason, override control; overrides logged as labeled data |
| S4-4 | Sending domain, since spandesign.nl DNS is Michael's and belongs to S-6 | **`buloop.com`** (Kaushik, mid-session). Verified in Resend today; swap to a spandesign.nl sender at S-6 |
| S4-5 | Twilio account is SUSPENDED (`status 4`), so no SMS can arrive at verify | **Build the adapter, ship email live, SMS flips on with one env change** when the account is back. Not stubbed logic, only a blocked vendor |
| S4-6 | `app/.env.local` was a paste of the Dialer app's secrets | **Trim to the keys this app uses.** Dialer secrets, `OPENAI_API_KEY` and the TwiML SIDs do not belong in a client repo |

**Two findings behind S4-5 and S4-6, both from probing rather than reading.** The Twilio API answers `account ACb269…5291 with status 4 is not active`; usage records are empty and **no message has ever been sent** from the account, so Kaushik's question "which app in production uses the US number" resolves to *none* — there was nothing to stop. The likely cause is recorded in the env file itself: a note that the auth token was shown in a chat screenshot. Twilio scans public sources for leaked tokens and auto-suspends. Logged as known issue #12.

**Locked by Kaushik 01-09-2026.**

## 01-09-2026 — S-5 intent lock (SEO/AEO layer, redirects, Fly deploy) + header nav fix

**Slice.** The full SEO/AEO layer over all 104 urls, plus a working deploy of the whole site to the Fly url so Michael can review it, plus a fold-in fix to the header dropdowns. **Not in scope:** GA4, GTM, the consent banner and Search Console (all moved to backlog by Kaushik this session), the DNS switch to spandesign.nl, the hero video, Lighthouse tuning.

**Kaushik reframed the goal mid-lock**, and it changed the slice: the immediate objective is *a fully working standalone site on `spandesign-site.fly.dev` that Michael reviews*, with the migration to his real domain as a later step. Deploying is therefore part of S-5, not S-6, and the analytics half of S-5 moves out.

| Q | Question | Answer |
|---|---|---|
| S5-1 | Three old WordPress urls have no equal on the new site (`/producten/`, `/particulieren/`, `/spanplafond-voor-bedrijfsruimtes/`) | Not answered directly; Kaushik reframed to the Fly-first plan. **Default taken: nearest real page.** `/producten/` and `/spanplafond-voor-bedrijfsruimtes/` -> `/spanplafond/`, `/particulieren/` -> `/contact/`. No new pages, no invented copy. Rejected "all three to home": Google reads a mass redirect to home as a soft 404 and drops the ranking those urls carry |
| S5-2 | Every old url ends in a slash; Next drops it. Keep it? | "What would a 20+ year experienced architect do, do the same." **Answer: keep the slash** (`trailingSlash: true`). S-2 deliberately made every Dutch slug byte-identical to WordPress; that design only pays off if the slash matches too, otherwise all 49 old links cost a redirect hop and the routing table is half-delivered. Risk flagged and tested: the global switch also affects `POST /api/leads` |
| S5-3 | Canonical domain, given the site is not on spandesign.nl yet | **The Fly url**, from one env var (`NEXT_PUBLIC_SITE_URL`), so S-6 is an env change and not a pass over every page |
| S5-4 | GA4 + Search Console both need something from Michael | **Backlog.** "I need the website working as a real one in the fly link." Logged as X-5 |

**Defaults taken without asking (override any of these and I will change them):**

- **The Fly build is `noindex`.** Canonicals point at the Fly url as Kaushik chose, but if that host is indexable Google indexes `spandesign-site.fly.dev`, and at migration the site inherits a competing indexed host that splits ranking with spandesign.nl. Derived from the host in `NEXT_PUBLIC_SITE_URL` so it cannot be misconfigured: a `.fly.dev` host serves `noindex` and a `Disallow: /` robots, any other host serves the real thing. One env var flips it at S-6. Invisible to Michael.
- **The privacy page stays in the slice even though GA4 left it.** The quiz stores a name, email, phone and a salted IP hash. A privacy statement is required for that whether or not an analytics tag ever ships, so it is not analytics work.
- **Lighthouse SEO 100 is measured against the indexable configuration**, not against the noindex Fly build, because `noindex` fails that audit by design. Stated rather than quietly skipped.
- **No invented facts** in the new privacy copy or any JSON-LD field. No founding year, no price, no lead time (L5). A schema field with no confirmed source is omitted, never guessed.

**Fold-in (Kaushik, flagged critical, with a screenshot).** The header's Products and Sectors menus are native `<details>` elements, so both open at once and the two panels overlap on screen. Fix: Apple's behaviour, one menu open at a time.

**Locked by Kaushik 01-09-2026.**

## 02-09-2026 — P-3a intent lock (GetLayers Gate 2 + library audit)

**Slice.** Gate 2 (Kaushik installs the GetLayers plugin and signs in; verified by `getlayers_start` answering), then the B3-L9 library audit under the `apple-design` hat, ending in **three picks with the reason each survived and one recommendation**. **Not in scope:** any motion code, any change to `app/`, any deploy. The build is P-3b, a separate session with its own verify.

**Probe findings that changed the slice, all measured before the questions.**

- GetLayers is **not installed**; `~/.claude/plugins` holds only the official marketplace. Install route resolved from the registry, not from `image.png`: `textura-agency/getlayers-plugin` returns 200, its `.claude-plugin/marketplace.json` names the plugin `getlayers@getlayers`, and `plugin.json` registers a **remote** MCP at `https://mcp.getlayers.ai/mcp`. The sign-in is a browser flow, so Gate 2 is Kaushik's action and nothing else in the slice can start without it (L8, L14).
- **The library is 5 to 100x bigger than the screenshot implied.** Read off each catalogue's own `ItemList` on getlayers.ai: Templates **42**, 3D Scenes **114**, Sections **10**, Backgrounds **78**, Gradients **1088**. The plan's phrase "walk all five catalogues" is only literally possible for Sections and Templates. Every catalogue's public page lists just its first 24, so the counts came from `numberOfItems`, not from counting cards (L1).
- The public pages carry names, tags and thumbnails but **not the judgement material** (descriptions, compositions, `recomposeOptions`, previews), which is why the audit needs the MCP rather than a scrape.
- Preliminary read from public data, explicitly not the deliverable: **Sections is the only catalogue whose items hold photographs** (Mirror Hall, Slider Slipstream, Carousel Spotlight, Showcase Equator are slider / draggable / scroll-driven card walls). The other three are abstract art and fluid renders, which is the material this site does not sell.

| Q | Question | Answer (verbatim option) | Encoded as |
|---|---|---|---|
| P3-1 | GetLayers needs two `/plugin` commands and a browser sign-in only Kaushik can run | "You run them now (Recommended)" | Gate 2 stands as the first action. No fallback scrape, no hand-built substitute. Slice waits on `getlayers_start` answering |
| P3-2 | P-3 as locked is audit + pick + build + review + Lighthouse + deploy, more than one session | "Split: P-3a audit, P-3b build (Recommended)" | **B3-L10**: P-3 splits into P-3a (this session, ends at the three picks) and P-3b (the build). Tracker gains one row. Everything else in P-3's detail block is unchanged and carries to P-3b |
| P3-3 | 1088 gradients and 114 scenes cannot honestly be walked one by one | "Exhaustive on Sections + Templates, searched elsewhere (Recommended)" | **B3-L11**: all 10 Sections and all 42 Templates read individually; Scenes, Backgrounds and Gradients reached with `getlayers_search` in our own words plus a spread sample. The report states exactly what was looked at and what was not (L1, L17) |

**Unchanged and not re-litigated:** B3-L7 (core design frozen, motion is the only variable), B3-L6 (the remote MCP receives public site code only, never `.env.local`, lead data or `context/`), B3-L5 (hero stays Kaushik's real footage, no stock GetLayers video background), and the B3-L9 test every candidate must pass: **does it make a photograph of a real room read better, or does it only decorate?**

**Locked by Kaushik 02-09-2026.**

## 02-09-2026 — P-3a closed: the GetLayers pick

**Gate 2 passed on behaviour**, not on a status line: `getlayers_start` returned its guide, its five modes and its `revealChoreography` document. The route is mode 5, "add motion to an existing project", whose own first rule (read their code first) was already satisfied.

**Audit delivered** to the B3-L11 breadth: all 21 Sections and all 42 Templates read individually via `getlayers_explore`; Scenes, Backgrounds and Gradients reached by `getlayers_search` in our own words. Written up in [`02092026_landing_page/getlayers_library_audit.md`](02092026_landing_page/getlayers_library_audit.md).

**Two catalogue numbers I had reported were wrong** and the MCP corrected them: Sections is **21** not 10, Gradients is **98** not 1088. Lesson L30.

**Three of five catalogues fell to GetLayers' own hard rule rather than to taste.** `tone` never mixes for Scenes and Backgrounds because their contrast is baked into shader constants and video; our site is light. Compositions are out of scope under B3-L7.

| Q | Question | Answer (verbatim option) | Encoded as |
|---|---|---|---|
| P3-4 | Which of the three picks do we build in P-3b? | "cards-almanac (Recommended)" | **B3-L12**: P-3b builds `cards-almanac` and nothing else from the audit. It replaces `ProofStrip`'s three-column list of 15 building names with the real project photographs, pinned and piling on scroll, each settling flat over the last. `carousel-spotlight` and `shoal` are not built |

**Why this pick, in one line, so P-3b does not drift from it:** it is the only candidate that fixes something measurably weak — the home page's trust argument is currently typed out as text while 241 real project photographs sit unused in `public/projects/`.

**Still binding on P-3b:** B3-L7 (tokens, two-blue rule, 0.65 scrim, type, section order and every word of copy unchanged), the `apple-design` + `emil-design-eng` + `review-animations` gate which can still cut the proposal, `prefers-reduced-motion` static, both languages at 375 and 1280, and Lighthouse before and after because this adds the first JS animation dependency the site has carried.

**Locked by Kaushik 02-09-2026.**

## 02-09-2026 — P-3b intent lock (batch 3, home page motion)

**Slice:** `ProofStrip` stops being a three-column list of 26 building names and becomes a pinned, piling
column of real project photographs, built from the GetLayers Section `cards-almanac` (chosen at P-3a, B3-L12).

**Not in this slice:** tokens, type, copy, section order, every other home section, the references page,
`carousel-spotlight`, `shoal`. B3-L7 holds: motion is the only variable.

**Gate 2 (this slice):** passed. `getlayers_start` returned its guide and `catalogHealth`; `getlayers_browse`
returned the `cards-almanac` card (light tone, luxe/calm, `role: cards`, tags sticky-stack/scroll/editorial).

**Questions asked in one round, all three answered with the recommendation:**

1. **Q P-3b.1 — How many projects pile, and which?** → **6, one per branch.** One project each for zwembad,
   kantoor, school, zorg, hotel-horeca, museum-cultuur, picked by photo count inside each branch. Reason: six
   screens shows the whole range, which is the home page's second job ("find work like theirs in two clicks"),
   and every card gets a cover from a project that actually has photographs. Rejected: 8 photo-richest (four of
   eight land in one branch), all 26 (26 screens of scroll stops reading as a gesture).
2. **Q P-3b.2 — What does the card carry, is it clickable?** → **the same face as `ProjectCard`.** Photograph
   full-bleed, name + city + "Branch · Product" over the existing `.photo-scrim`, whole card links to the
   project page. Reason: the home page and the references grid then speak one language, and it reuses S-3's
   card rather than forking a second one (principle 1).
3. **Q P-3b.3 — Does it pile at 375px?** → **yes, on every width**, with shorter cards on mobile. Reason:
   Michael approves go-live on his phone, so the phone gets the design, not a fallback.

**Locked as B3-L13** in the batch 3 slicing plan.

## 02-09-2026 — P-5 intent lock (hero scrim)

**Raised by Kaushik** with a screenshot at `02092026_landing_page/bugs/image.png`, asking what the P-3a lens says
about the landing page. Known issue #15.

**The finding, measured on that real browser rendering rather than a headless capture (L32):** `hero-poster.jpg` is
a bright photograph (mean luminance 180/255, its ceiling 189). The page shows it at **105**. The left third, where
every word of copy sits, measures 110; the right third, which carries no text at all, measures **102.5**. The scrim
holds a flat 0.65 across the full width, so two thirds of the frame are dimmed to protect text that occupies one.
The 0.65 value is not wrong — S-1 measured it as what white text needs over a blown-out white ceiling — applying it
where there is no text is.

**Ruled out before proposing, wearing the same lens:** no GetLayers asset belongs in the hero. `hero-mirror-hall`
was already rejected at P-3a for putting a ripple over a photograph, and `shoal` was picked precisely because it
works where there is no photograph to compete with. Adding either decorates around the actual problem.

**Q P-5.1 — how should the hero stop dimming the room?** → **Directional scrim.** Keep full strength under the copy,
fade horizontally across the frame. No new dependency, no layout change, and the existing contrast sweep re-measures
it. Rejected: a vibrancy panel behind the copy (strongest guarantee, but a visible panel and a real composition
change on the one screen S-1 settled); reframing the crop (cheapest, but treats the symptom and leaves the ceiling dim).

**Q P-5.2 — sequencing?** → **Hero slice now, deploy P-3b and P-5 together.** Accepted consequence, stated before
the choice: P-4's Lighthouse number then covers two changes at once and cannot attribute a regression to one of them.

**The breakpoint is measured, not chosen.** Glyph extent (a Range over the text nodes, because the eyebrow and the
caption are block `<p>`s whose boxes span the container while their sentences do not): 375px **93.6%**, 390px 93.8%,
768px 71.7%, 1024px **53.8%**, 1280px 44.3%, 1440px 44.9%, 1280 /en 42.8%. So the horizontal clear applies at
**≥1024px only**. Below that the hero renders exactly as it does today, because there is no dark column to clear
toward.

**Locked as B3-L14.**

## 02-09-2026 — P-5 built: `lens-refraction` is the hero (B3-L15)

**Kaushik chose "lens-refraction straight away"** over the gated prototype, after being told the three costs up
front. That is his call and it was reaffirmed, so the full thing is built rather than a trial.

**Why the asset is usable at all.** Its contract: "the scene is two photographic interior planes seen through a
glass lens ... re-skinning means replacing the two images, not tinting." So it carries SPANdesign rooms, not stock
ones. It is the only Scene of 114 that can.

**The two rooms.** Back plane: Ooghduyne, the room the hero already showed, so the Dutch subline about a swimming
pool still matches the picture. Floating card: RMR Moergestel, a high-gloss stretch ceiling over an upholstered
stretched wall (`products: ["spanplafond"]`). Interpolis was built first and rejected on sight: all three of its
frames are the same "Zeehuis" signage wall, and in the lens the lettering reads as another company's sign.
Kaushik reviewed RMR and kept it.

**Three things the scene shipped without, all added:**
1. `prefers-reduced-motion` — zero handling in the source. The scene now never starts, and the poster is the hero,
   the same choice L6 made for the hero video.
2. A touch fallback — `pointermove` only, and "the lens follows the pointer, and that IS the interaction". Rather
   than invent an ambient drift in a layer the contract preserves, the scene does not mount without a fine pointer.
3. Vendoring — the source pulls three.js from unpkg and its `.glb` from raw.githubusercontent.com. Both are now
   ours: `three@0.170.0` as a dependency, the mesh de-DRACO'd at build time (dropping a 279 KB wasm decoder plus a
   57 KB wrapper for 143 KB of geometry that gzips to 57).

**One deliberate departure from the preserved composition, and why.** The scene's back plane is 4 x 5.266 world
units, an island in a full-screen canvas. In our wide, short hero that left bare ground either side and a hard
vertical edge — Kaushik: "empty background and sharp corners are bugging me". The back plane now covers the frame,
oversized 1.12x to hide its own parallax drift and re-measured on resize. The floating card keeps its shipped 3x3
and gained a corner radius.

**A bug Kaushik caught that I introduced.** Rounding the card's corners with `transparent: true` made it invisible
to the lens: three builds the transmission render target from opaque objects only, so the glass refracted straight
past the card to the plane behind. Corners are now cut with `discard` and the card stays opaque.

**Measured.** Hero contrast over the rendered scene, sampled under the glyphs: every run 6.72:1 to 10.48:1 at 1280
and 1440, against 4.5 (3.0 for the display). Gates proven in bytes: desktop pays 648 KB for the scene, every gated
case under 1 KB. Site sweep still 0 contrast failures, `scrollWidth == clientWidth`, all images complete. The proof
stack is unaffected: 8 probe combinations, no failures. `pnpm verify` exit 0.

**Owed:** Lighthouse on the home page, which now covers the pile AND the hero (B3-L14 accepted that), the deploy,
and `/review-animations`.
