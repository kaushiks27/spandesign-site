# Decisions log, task bundle 2 (SPANdesign website + ops)

> Opened 01-09-2026, before the first interview question (CLAUDE.md Gate 1).
> Batch: task bundle 2 of the SPANdesign growth plan: website rebuilt for SEO + AEO (NL default, EN toggle),
> quiz, search grid by branch and product, landing-page hero video, then paperwork automation.
> Directive: [`context/task_bundle_2.md`](context/task_bundle_2.md)
> Sources: [`context/meeting_notes.md`](context/meeting_notes.md) (72-min call, 31-08-2026) ·
> [`context/growth_plan_michael_31082026.md`](context/growth_plan_michael_31082026.md) ·
> [`context/spandesign_research.md`](context/spandesign_research.md) ·
> bundle 1 outputs: `context/persona_top100.md`, `context/avatar.md`, `context/grading_factors.md`.
> This folder (`to_other_repo/`) is the bundle that moves to the new website repo.

## The ask, mapped

| # | Ask (directive) | What exists already | What is new |
|---|---|---|---|
| 1 | Read meeting notes, understand SPANdesign + Michael's problems | read 01-09-2026 (bundle 1) | facts table below |
| 2 | Scrape all of spandesign.nl (Scrapegraph-ai + Apify), save every image for reuse | 49 pages scraped to `data/spandesign/site/` (text + json, no binaries) | image + PDF + film download into the project folder, manifest with source url |
| 3 | Scrape top 3 to 5 proven SEO + AEO techniques with delivered results | nothing | research doc with sources marked `[read]`/`[snippet]` |
| 4 | Dutch default + English, toggle | site is NL only, `<html lang="en">` bug | i18n routing + toggle |
| 5 | emilkowalski/skills strictly for design | installed in `.claude/skills/` (apple-design, animate, emil-design-eng, prototype, pick-ui-library, ...) | copy into the new repo |
| 6 | nexu-io/open-design must be used for designing | not installed | install + use in the design step |
| 7 | Landing-page hero video via Higgsfield: photo pick → image prompt → video prompt → integrate | nothing | guided walkthrough doc + integration slice |
| 8 | Quiz + search grid by branch and product (growth plan, week 6) | Michael's own words at 15:36, 52:04 | quiz flow, grid data model |
| 9 | Ops: quote within 24 h of site visit, invoice the day a phase completes, one admin task automated per month | nothing; everything manual (30:31) | separate track, own slices |

## Facts established (traceable to meeting_notes.md timestamps)

| # | Fact | Where |
|---|---|---|
| F1 | Website is Michael's best inbound door today and it is "crappy", old WordPress, "unfindable" on SEO. | 50:42, 52:04 |
| F2 | He wants SEO and AEO (agents searching, not just people). | 51:54, 52:04 |
| F3 | Grid he described: verticals (branches: swimming pool, offices, musea, ...) × horizontals (products: acoustic, light, bioproof), filter by criteria, show the right pictures, inspirational. | 52:04 |
| F4 | Quiz to qualify inbound: do they know prices, what stage, what materials, who is the competition. | 15:36 |
| F5 | Nice-to-have he doubted on cost: customer uploads a photo, AI shows what it could look like. | 52:04 |
| F6 | 16 TB of project media exists (not in this repo). Supplier content can be reused. | 52:04, 55:19 |
| F7 | B2B only. Consumers left aside. | 5:28, 27:13 |
| F8 | Post-sale journey (quote → invoice → delivery) is manual and eats his time. | 29:33, 30:31 |
| F9 | Michael works with Claude himself, open to "let Claude build" vs license. | 10:09, 57:15, 59:47 |
| F10 | Current site tech: WordPress, Gravity Forms, Yoast, GTM, ExactMetrics, cookie banner, no CRM. | spandesign_research.md §8 |

## Q&A

_(one row per answered question; appended live)_

| # | Question | Default offered | Kaushik's answer |
|---|---|---|---|
| Q1 | Scope of the new repo: website + ops, or website only? | Website only; ops automation gets its own later Gate 1 (needs Michael's quote/invoice samples) | **Website only, as defaulted.** Ops track is out of this bundle. |
| Q2 | Stack + hosting: rebuild as Next.js on Fly.io replacing WordPress? | Next.js + TypeScript, static-first for SEO, Fly.io, WordPress retired at go-live, old URLs 301-redirected, Michael points DNS | **Agreed, as defaulted.** |
| Q3 | Copy source + voice: rewrite scraped Dutch for SEO/AEO, translate to EN, Michael approves? | Dutch first from scraped pages + meeting facts, EN translated from it, every claim traceable, Michael signs off page by page | **Agreed. Every page of copy must pass the `humanizer` skill before it ships.** |
| Q4 | Quiz: what it captures, where submissions go, is the 5-minute alert in scope? | Quiz replaces the contact form; every submission stored in Postgres with a score, emailed to info@spandesign.nl, one WhatsApp/SMS alert to Michael's phone; CRM sync deferred | **Agreed, as defaulted.** |
| Q5 | Search grid v1 from the 36 references, tagged by us, Michael confirms; 16 TB media out of scope until he sends a selection? | Yes; grid data model accepts more projects later without code changes | **Agreed, as defaulted.** |
| Q6 | Hero video split: we pick 6 to 8 photos + write upscale and video prompts, Kaushik runs Higgsfield, we integrate one loop? | One 10 to 15 s muted loop, poster fallback, static under reduced motion, served from the app (≤8 MB, webm + mp4) | **Agreed, as defaulted.** |
| Q7 | Design references + anti-references (Gate 3) | apple.com product pages; anti: today's spandesign.nl, consumer competitors like Plameco; colour from SPANdesign's logo, not BuLoop orange | **Agreed. Design = Apple design via emilkowalski/skills (`apple-design`) plus the motion skills from the same repo (`animate`, `emil-design-eng`, `review-animations`, `find-animation-opportunities`, `prototype`, `pick-ui-library`). Hard rules added by Kaushik: (a) image + video prompts must be written from the lessons in `to_other_repo/ai_img_vid_lessons/`; (b) every skill authorized in the task file (emilkowalski/skills, nexu-io/open-design, Scrapegraph-ai, Apify, humanizer) is installed in the new repo before its slice starts; the bar is a world-class, $20,000 website.** |
| Q8 | Site map v1 | Home (hero video + quiz entry), 4 product pages, 6 branch pages (pool, office, school, hotel, museum, healthcare), references grid, about, downloads, FAQ, quiz/contact; particulieren dropped, one line to the Wuijts showroom | **Agreed, as defaulted.** Lessons folder kept whole, relevant files indexed in a README (Kaushik did not object). |
| Q9 | SEO/AEO research bar: only sources with a before/after number, marked `[read]`; basics baked in regardless (JSON-LD, hreflang, llms.txt, AI crawlers allowed, Core Web Vitals green) | Yes to both; nothing enters on a `[snippet]` alone | **Agreed, as defaulted.** |
| Q10 | Where the 293 scraped files live: download now into `to_other_repo/assets/` with a manifest (source url, sha256); new repo commits them as public assets? | Yes; already public on spandesign.nl | **Agreed, as defaulted.** |
| Q11 | AI upscaling scope | Only the 6 to 8 hero source photos (Nano Banana Pro 4K) inside the Higgsfield walkthrough; the other 281 ship via `next/image`; grid-wide upscale and the upload-your-room idea (52:04) to backlog | **Agreed, as defaulted.** |
| Q12 | Privacy, analytics, region: Fly.io `ams`, Michael's GA4 via GTM behind consent, Search Console verified, privacy page? | Yes to all four; no other trackers, no chat widgets | **Yes to all four. Deploy inside the Aura org on Fly.io.** |
| Q13 | Process in the new repo: `workspace_bootstrap`, one slice per session, Fly preview for Michael, he approves copy + go-live only? | Yes; Kaushik verifies every slice, Michael sees the preview, never the repo | **Agreed, as defaulted.** |
| Q14 | Language routing: NL at `/`, EN under `/en/`, full parity, header toggle keeps the page, choice remembered, hreflang everywhere? | Yes; no browser-language auto-redirect, Dutch first | **Agreed, as defaulted.** |
| Q15 | Produce asset download, SEO/AEO research and the Higgsfield walkthrough inside this bundle now, so the new repo starts with code only? | Yes; bundle = plan + decisions + context brief + assets + research + hero walkthrough + lessons index | **Agreed, as defaulted.** |
| Q16 | Sign-off on slice order B-0 (here) then S-0..S-6 in the new repo, one slice per session, B-0 research cap 20 EUR | Locked, go | **Locked.** 01-09-2026. |

## Open questions

All sixteen answered 01-09-2026. Interview closed.

## Locked decisions

See [`slicing_plan.md`](slicing_plan.md) Locked defaults L1 to L16. Intent locked 01-09-2026 by Kaushik (Q16).
