# Slicing plan, SPANdesign website (task bundle 2)

> LOCKED 01-09-2026 (Q16). Written from the Gate 1 interview in
> [`decisions_log_b2_website.md`](decisions_log_b2_website.md).
> Directive: [`context/task_bundle_2.md`](context/task_bundle_2.md).
> This folder is the bundle. Copy it whole into the new repo as `directives/01092026_spandesign_site/` and start at S-0.
> Read first in the new repo: [`README.md`](README.md) → this plan → [`spandesign_brief.md`](spandesign_brief.md).

**Legend:** ⏳ PENDING · 🟡 IN PROGRESS · ✅ DONE · ❌ BLOCKED · 🗄️ BACKLOG

## What this is, in plain words

Michael's best sales come through his website and the website is an old WordPress that Google cannot find and
AI assistants never cite (meeting 50:42, 52:04). We rebuild it as a fast Dutch-first, English-second site with
four things his old site lacks: a hero video that looks like a 20,000 euro site, a quiz that sorts serious
buyers from browsers, a picture grid that lets a hotel owner or a pool manager find work like theirs in two
clicks, and the plumbing that makes people and AI agents find and quote the site. Live by week six.
Ops automation (quotes in 24 h, invoices) is a separate track with its own Gate 1 (Q1).

## Roadmap tracker

| Slice | Name | Status | Evidence |
|---|---|---|---|
| B-0 | Bundle: brief, assets, SEO/AEO research, hero walkthrough, lessons index (this repo) | 🟡 | built 01-09-2026: 298/298 assets, 17 `[read]` sources, 8 photos; awaiting Kaushik's verify |
| S-0 | New repo bootstrap + NL/EN scaffold + hello page live on Fly `ams` | ✅ | 01-09-2026, commit `20514c8`, live at https://spandesign-site.fly.dev (`/` nl, `/en` en), Fly `ams` org `aura-442`, db `spandesign-site-db` attached |
| S-1 | Design system + home page with hero video and language toggle | ✅ | 01-09-2026, commit `bb64591`. Tokens measured from the logo, `directives/design_system.md`, home NL/EN, variant C chosen via open-design. 0 contrast failures at 375/1280 both languages. Hero video still pending (poster ships); Lighthouse not yet run |
| S-2 | Product, branch, about, FAQ, downloads pages, copy NL → humanizer → EN | ✅ | 01-09-2026, commit `d937b61`. 13 pages x NL/EN = 30 urls, Dutch slugs byte-identical to WordPress. All 36 projects tagged in `projects.json` with per-tag evidence. 0 contrast failures and no overflow, measured on 30 urls x 375/1280. Copy doc + tag sheet ready for Michael |
| S-3 | References grid, 36 projects tagged branch × product | ✅ | 01-09-2026, commit `a5828f6`, verified by Kaushik. `/referenties` + 36 project pages on WordPress-identical Dutch URLs, EN under `/en/references/`, 104 urls. 241 photos with provenance. 0 contrast failures and no overflow on 208 page loads; photo-card text 5.26:1 worst case; 84 filter assertions pass |
| S-4 | Quiz + lead store + email + WhatsApp/SMS alert | ✅ | 01-09-2026, commit `4b73c3f`, verified by Kaushik. 7-step quiz on `/contact` + `/en/contact`, Postgres `leads`, scored hot/warm/cold with a shown reason, live email via Resend, SMS **delivered** (`SM020070e...`), password-gated `/admin/leads` with a working override. 34 unit tests + 88 browser assertions, 0 contrast failures, no overflow |
| S-5 | SEO/AEO layer, redirects, first full Fly deploy (GA4 + Search Console moved to X-5) | ✅ | 02-09-2026, commit `0d39b3c`, approved by Kaushik on the live Fly site. JSON-LD on 5 page types, hreflang, sitemap, robots naming the AI crawlers, `llms.txt`, trailing slashes matching WordPress, 3 legacy 308s, privacy page NL/EN, header menus one at a time. Measured proof is batch 3 P-1 |
| S-6 | Go-live: DNS, 301s, WordPress retired, Michael approval | ⏳ | after batch 3 (`02092026_landing_page/slicing_plan.md`) |
| X-1 | Ops track (quotes, invoices, monthly admin task) | 🗄️ | own Gate 1 |
| X-2 | Grid-wide AI upscale of the 281 photos | 🗄️ | |
| X-3 | "Upload your room, see it with a ceiling" (meeting 52:04) | 🗄️ | |
| X-4 | CRM sync of quiz leads | 🗄️ | after the CRM exists |

**Order.** Hard dependency chain first (S-0 scaffold → S-1 design tokens → S-2/S-3 pages use them → S-4 quiz sits on
the home page → S-5 needs every URL to exist → S-6 last). Highest user impact (hero + quiz) sits early so Michael sees
the site's face in week two. Structural-surprise risk (open-design install, Fly org, i18n routing) is all pushed into
S-0 where a failure costs one session, not the build. One slice per session.

## B-0 Bundle (this repo, this session)

**Goals.** `assets/` holds every jpg, png, pdf referenced by spandesign.nl (293 files) plus `manifest.json`
(source url, sha256, bytes, referenced-by page). `spandesign_brief.md` is the one-page context for the new repo.
`seo_aeo_research.md` names 3 to 5 techniques, each with a before/after number from a `[read]` source. `hero_video_walkthrough.md`
picks 6 to 8 photos, gives the upscale prompt and the video prompt per photo, written from `ai_img_vid_lessons/`.
`ai_img_vid_lessons/README.md` indexes the files that matter.
**Verify.** Kaushik opens 5 random assets against the live site, reads the research sources, approves the photo picks.
**Depends on.** Locked plan (Q16). Cap 20 EUR (L16).

## S-0 Bootstrap

**Goals.** New repo `spandesign-site`. Run `workspace_bootstrap` (CLAUDE.md, directives scaffold, gates). Copy this
bundle into `directives/`. Install: emilkowalski skills (verbatim into `.claude/skills/`), `humanizer`, open-design
(`od mcp install claude-code`, desktop app or source), `flyctl`, `uv`. Next.js + TypeScript + Tailwind, `next-intl` with
NL at `/` and EN at `/en/`, `.env.local` keys, Fly Postgres in `ams`. Hello page deployed in the Aura org.
**Verify.** Preview URL returns 200 at `/` (Dutch) and `/en` (English); toggle keeps the page; lint, tsc, build green.
**Depends on.** B-0. Fly account access to the Aura org.

## S-1 Design system + home

**Goals.** Tokens from the SPANdesign logo (`assets/2019/10/Span-Design-Logo-RGB-v2.png`) applied through `apple-design`;
open-design used to generate 3 home variants, one chosen. Home: hero video (10 to 15 s muted loop, poster, static under
reduced motion, ≤8 MB webm + mp4), one-line promise, quiz entry, 4 product tiles, 6 branch tiles, proof strip from the
references, contact block. Motion per `animate` + `emil-design-eng`, reviewed with `review-animations`.
**Verify.** 375 / 768 / 1280 walkthrough; contrast ≥4.5:1; Lighthouse performance ≥90 with the video; toggle NL/EN.
**Depends on.** S-0. The Higgsfield video from `hero_video_walkthrough.md` (Kaushik generates; poster ships first if late).

## S-2 Content pages

**Goals.** 4 product pages, 6 branch pages (zwembad, kantoor, school, hotel, museum, zorg), about, FAQ, downloads (10 PDFs),
one line for consumers pointing to the Wuijts showroom. Copy: Dutch first from `site_text/*.md` facts and the
meeting, `humanizer` pass, then English. Every claim traces to a page url or a meeting timestamp; no invented numbers.
Copy delivered to Michael as one doc for sign-off before it ships.
**Verify.** Kaushik reads 3 pages in both languages; Michael signs the copy doc.
**Depends on.** S-1 tokens and components.

## S-3 References grid

**Goals.** `content/projects.json`: 36 projects with slug, name, city, branch, products, photos (from `assets/`), source url.
Tags set by us from the scraped page text, exported to one sheet for Michael to confirm. Grid page with branch × product
filters, URL-addressable (`/referenties?branche=zwembad&product=akoestisch`), project detail pages, related projects.
Adding a project later is a JSON row, no code.
**Verify.** Filter counts match the JSON; Michael's confirmed sheet equals the tags; 375 px scroll inside container.
**Depends on.** S-1.

## S-4 Quiz + lead store + alerts

**Goals.** Quiz replaces the contact form (L4 questions). Score hot / warm / cold with the reason shown to Michael.
Postgres `leads` table (answers, score, reason, consent, created_at, source page). Email to info@spandesign.nl,
WhatsApp or SMS to Michael's phone within one minute, both logged. Honeypot + rate limit against fake leads (meeting 24:54).
**Verify.** Kaushik submits 3 test leads at 375 and 1280; row, email and phone alert arrive; wrong score is correctable.
**Depends on.** S-1, S-0 Postgres.

## S-5 SEO/AEO layer

**Goals.** JSON-LD (Organization, LocalBusiness, Service, FAQPage, CreativeWork per project, BreadcrumbList), hreflang
NL/EN, sitemap, robots allowing GPTBot, ClaudeBot, PerplexityBot, Google-Extended, `llms.txt`, OG images, meta per page,
`<html lang>` fixed. 301 map from the 49 old WordPress URLs. The 3 to 5 techniques from `seo_aeo_research.md` applied.
GA4 via Michael's GTM behind a consent banner, Search Console verified, privacy page.
**Verify.** Rich-results test passes on 3 page types; Lighthouse SEO 100; `curl -I` on 10 old URLs returns 301 to the right page.
**Depends on.** S-2, S-3, S-4 (every URL exists).

## S-6 Go-live

**Goals.** **First: settle the price.** `app/content/pricing.json` publishes Michael's own band with `michael_confirmed: false`; a test in `faq.test.ts` fails the build the moment the site targets a non-preview host while that is still false. Either he confirms the wording or `confirmed` goes back to false. Then: Michael points DNS to Fly; TLS on; WordPress retired; sitemap submitted; 404 log watched two weeks; a one-page
"what changed and how to update the site" note for Michael.
**Verify.** spandesign.nl serves the new site; Michael approves on his phone.
**Depends on.** S-5, Michael's copy sign-off.

## Locked defaults

| # | Default | From |
|---|---|---|
| L1 | Website only in the new repo. Ops automation gets its own Gate 1 later. | Q1 |
| L2 | Next.js + TypeScript, static-first, Fly.io `ams` in the Aura org, Fly Postgres. WordPress retired at go-live, old URLs 301. | Q2, Q12 |
| L3 | Copy: Dutch first from scraped pages + meeting facts, English translated from it, `humanizer` pass on every page, Michael signs off page by page. SPANdesign's voice, not BuLoop's. No em dashes, no banned buzzwords. | Q3 |
| L4 | Quiz replaces the contact form. Questions (default, Michael refines): building type · what the room needs (echo, wet, look, old ceiling) · room size m² · stage (idea, budget, tender, ready) · timeline · budget known yes/no · name, company, phone, email · consent. Stored in Postgres, emailed, one WhatsApp/SMS alert. CRM deferred. | Q4 |
| L5 | Grid v1 = the 36 references, tagged by us, Michael confirms. Branches: zwembad, kantoor, school, hotel/horeca, museum/cultuur, zorg. Products: spanplafond, akoestisch, gespannen wand, licht, bioproof. 16 TB media out of scope until a selection arrives. | Q5 |
| L6 | Hero: one 10 to 15 s muted loop, poster fallback, static under reduced motion, ≤8 MB webm + mp4. Kaushik runs Higgsfield; every prompt written from `ai_img_vid_lessons/`. | Q6, Q7 |
| L7 | Design strictly via emilkowalski/skills (`apple-design` base; `animate`, `emil-design-eng`, `review-animations`, `find-animation-opportunities`, `prototype`, `pick-ui-library`). open-design mandatory for design exploration. Reference apple.com product pages; anti-references today's spandesign.nl and consumer competitors (Plameco). Colour from SPANdesign's logo. Bar: a world-class 20,000 euro site. | Q7 |
| L8 | Every authorized skill or tool (emilkowalski/skills, open-design, Scrapegraph-ai, Apify, humanizer) is installed before the slice that needs it. | Q7 |
| L9 | Site map per S-2 + home + grid + quiz. Particulieren page dropped. | Q8 |
| L10 | SEO/AEO techniques enter only with a before/after number from a `[read]` source; basics baked in regardless. | Q9 |
| L11 | The 293 scraped files live in `assets/` with a manifest and are committed in the new repo as public assets. | Q10 |
| L12 | Upscaling: only the hero source photos (Nano Banana Pro 4K). Grid-wide upscale and upload-your-room to backlog. | Q11 |
| L13 | Privacy: EU hosting, consent banner, privacy page, GA4 via GTM only, no other trackers or chat widgets. Quiz stores the minimum. | Q12 |
| L14 | `workspace_bootstrap` in the new repo, one slice per session, Kaushik verifies every slice, Michael sees the Fly preview and approves copy + go-live only. | Q13 |
| L15 | NL at `/`, EN at `/en/`, full parity, header toggle keeps the page, choice remembered, hreflang everywhere, no browser-language redirect. | Q14 |
| L16 | Bundle produced in this repo (B-0). B-0 paid-call cap 20 EUR, logged in `data/spandesign/spend_log.jsonl`. | Q15, Q16 |

## Decision to slice coverage

| Decision | Slice |
|---|---|
| Q1 scope | all (ops → X-1) |
| Q2 stack, Q12 region/privacy | S-0, S-5, S-6 |
| Q3 copy + humanizer | S-2, S-3 (project text), S-4 (quiz copy) |
| Q4 quiz | S-4 |
| Q5 grid | S-3 |
| Q6 hero split, Q11 upscale | B-0 (walkthrough), S-1 (integration) |
| Q7 design skills, open-design, references | S-0 (install), S-1, S-2, S-3 |
| Q8 site map | S-1, S-2, S-3 |
| Q9 SEO/AEO bar | B-0 (research), S-5 |
| Q10 assets | B-0, S-0 (commit) |
| Q13 process | S-0 onward |
| Q14 i18n | S-0, S-1 |
| Q15, Q16 bundle + cap | B-0 |
