# SPANdesign website bundle (task bundle 2)

> Everything the new repo needs to build spandesign.nl from scratch. Assembled 01-09-2026 in the BuLoop OS repo,
> intent locked by Kaushik (decisions log Q16). Copy this whole folder into the new repo as
> `directives/01092026_spandesign_site/` and start at slice S-0.

## Read in this order

1. [`slicing_plan.md`](slicing_plan.md), the plan: what gets built, in which order, the 16 locked defaults, how each slice is verified.
2. [`spandesign_brief.md`](spandesign_brief.md), one page on the company, Michael's own words about the site, the 36 references, the copy rules.
3. [`decisions_log_b2_website.md`](decisions_log_b2_website.md), the 16 interview questions and answers behind every default.
4. [`seo_aeo_research.md`](seo_aeo_research.md), the 3 to 5 techniques with a before/after number and the source that was read.
5. [`hero_video_walkthrough.md`](hero_video_walkthrough.md), the eight photos, the upscale prompt, the video prompt per shot, the cut and the export spec.

## What is in the folder

| Path | What | Used by |
|---|---|---|
| `assets/` + `assets/manifest.json` | All 298 files spandesign.nl serves today (281 jpg, 15 pdf, 2 png), 82 MB, each with source url, sha256, and the pages that reference it | S-1 hero, S-2 pages, S-3 grid, S-6 redirects |
| `site_text/` | The 49 scraped pages: `<slug>.md` raw text (url, fetched_at, sha256 in the header) and `<slug>.json` structured extraction | S-2 copy, S-3 project tags, S-5 redirect map |
| `context/` | `meeting_notes.md` (72-min raw transcript, 511 lines, kept whole as source material), `growth_plan_michael_31082026.md`, `spandesign_research.md`, `persona_top100.md`, `avatar.md`, `grading_factors.md`, `task_bundle_2.md` (the original ask) | every slice, for provenance |
| `ai_img_vid_lessons/` | Kaushik's prompt-writing course + API docs; `README.md` inside says which 20 files matter | hero walkthrough |
| `research_raw/` | `serp.json` (77 candidate urls from 10 queries), `summary.json`, `pages/*.json` (62 per-page extractions with url, fetched_at, tokens, cost) | provenance for `seo_aeo_research.md` |
| `tools/download_assets.py` | Re-downloads the assets from the site text, idempotent, no LLM | S-0 if assets need refreshing |
| `tools/seo_research.py` | The Apify + Scrapegraph-ai run that produced the research (needs `APIFY_KEY`, `ANTHROPIC_KEY`) | reference only |

## Tools and skills the new repo must install before their slice (locked default L8)

| What | Why | Slice |
|---|---|---|
| `workspace_bootstrap` skill (already in `~/.claude/skills/`) | CLAUDE.md, directives scaffold, gates | S-0 |
| emilkowalski/skills, copied verbatim from the BuLoop OS repo's `.claude/skills/` (`apple-design`, `animate`, `emil-design-eng`, `review-animations`, `find-animation-opportunities`, `improve-animations`, `animation-vocabulary`, `prototype`, `pick-ui-library`, `ask-sonner`) | The design lock (Q7) | S-0 |
| `humanizer` skill | Every page of copy (Q3) | S-2 |
| nexu-io/open-design (`od mcp install claude-code`, or the desktop app) | Mandatory design exploration (Q7). Not installed on this machine yet | S-0 |
| `flyctl` | Deploy to Fly.io `ams`, Aura org. Not installed on this machine yet | S-0 |
| Node 24, pnpm 11, `uv`, Python 3.12 | Present on this machine | S-0 |
| Keys in `.env.local`: `APIFY_KEY`, `ANTHROPIC_KEY` present; Postgres URL, Resend/Postmark, Twilio, GTM id, Search Console to be added | S-0, S-4, S-5 |

## Things nobody should have to rediscover

- The current site has `<html lang="en">` on Dutch pages. Fix in S-0.
- Michael is not named on the site; Coen Reijnen and Ton Schilders are. Ask Michael who goes on the about page.
- Consumers are out of scope; one line to the Wuijts showroom (Q8).
- No price, no lead time, no process answers anywhere on the old site. The FAQ in S-2 must add them, from Michael, never invented.
- Founding year is disputed across sources (2012, 2013, "20+ years"). Do not print a year without Michael's word.
- The 16 TB media archive and supplier content are not in this bundle. Grid v1 uses the 281 photos here.
