# SEO + AEO techniques with a measured result

> Written 01-09-2026 for slice S-5 of [`slicing_plan.md`](slicing_plan.md). Locked default L10: a technique enters only
> with a before/after number from a page that was actually fetched and read. Method: 10 Google queries through Apify
> `google-search-scraper` gave 77 candidate urls; Scrapegraph-ai + Claude read 62 of them (15 returned 403 or timed out)
> and extracted the numbers; 35 pages carried hard numbers, 27 did not and were dropped. Raw extractions:
> `research_raw/`. Spend: $5.59 of the $22 B-0 cap. Every source below is `[read]`.
>
> Honesty note. Almost every number here is self-reported by an agency or a vendor about its own client. None of it is a
> controlled study except where "A/B" or "split test" is written. Treat these as "this worked for someone, measured", not as
> a promise for spandesign.nl. Two pages were dropped for a different reason: GreenBanana SEO repeats Go Fish Digital's
> exact figures (+43%, +83%, 25X) as if they were its own three clients, and Acquia's "case study" is labelled illustrative
> on the page itself.

## The five techniques, ranked by how well the evidence fits a small Dutch B2B site

| # | Technique | Best evidence (measured, first-party) | Fit for spandesign.nl | Slice |
|---|---|---|---|---|
| 1 | Structured data (JSON-LD) on every page type | SearchPilot split test: FAQ markup gave **+9% organic traffic** on an e-commerce customer (2024). Google Search Central: Rotten Tomatoes **+25% CTR** on pages with structured data vs without; Nestlé **+82% CTR**. Senuto (own blog): CTR **6.9% → 9.6%** six months after Recipe markup. | High. The old site has zero structured data. We ship Organization, LocalBusiness, Service, FAQPage, CreativeWork per project, BreadcrumbList. | S-5 |
| 2 | Core Web Vitals green, especially LCP on the hero | web.dev, Rakuten 24 one-month A/B test: optimised page **+33.13% conversion rate, +53.37% revenue per visitor, −35.12% exit rate**. web.dev: Vodafone Italy LCP **+31% → +8% sales**; Nykaa LCP +40% → **+28% organic traffic**. | High, and it is the one place our hero video can hurt us. Poster-first, ≤8 MB, lazy everything below the fold, Lighthouse ≥90 with the video playing. | S-1, S-5 |
| 3 | Language subfolders + hreflang done right (`/` NL, `/en/`) | Inflow for Gaia: moved from a language drop-down + URL parameters to `/es/`, `/de/`, `/fr/` subfolders with hreflang; **+41% organic subscriptions** outside the US over two 3-month periods, Spain users **+73.2%** (2022). TenStrat: fixing wrong reciprocal hreflang on an e-commerce site gave **+28% SEO clicks, +12% CTR**. LinkPanda (own SaaS): translations in subfolders with hreflang, **3,500 → 13,700 monthly visitors in 5 months**. | High. Exactly our Q14 structure. The lesson from TenStrat: hreflang must be reciprocal and complete on every page, or it hurts. | S-0, S-5 |
| 4 | Answer-first pages for AI search (AEO/GEO): one question per H2, a direct 2-sentence answer, facts with numbers, FAQ block, author byline | Go Fish Digital, own site, under 90 days: **+43% monthly AI-referral traffic, +83% conversions from AI referrals, 25× the conversion rate of traditional search** (2025). Amsive, own client data: LLM-referred visitors converted at **3.76% vs 1.19%** organic (insurance) and **5.53% vs 3.7%** (e-commerce). Mersel AI: an anonymous AS9100D contract manufacturer went **0 → 7 AI-attributed RFQs a month at $50K+ average order in 90 days** (agency-reported, Q1 2026). | High for Michael's "agents are also searching" (52:04). AI-referred visitors are few but buy. The contract-manufacturer case is the closest analogue to a €20k–250k ceiling job. | S-2, S-5 |
| 5 | Topical authority: one hub per branch with a cluster of specific pages, internally linked | RK SEO (own employer's site): 81 pieces across 5 topics in 6.5 months, **+73% organic leads, +112% clicks, +121% page-1 keywords** (2024). Oncrawl / Koray Gübür: education site **10,000 → 200,000 monthly organic clicks in 145 days** with a topical map and internal linking, no technical SEO. Search Logistics (local service business): service pages rewritten for users + Google Business Profile, **453 → 681 enquiries a month** year on year. | Medium-high. Our branch pages (zwembad, kantoor, school, hotel, museum, zorg) are the hubs; the 36 project pages are the cluster. Michael does not need 81 articles; he needs each branch hub to answer the five questions a buyer in that branch asks. | S-2, S-3 |

## Numbers that argue for the go-live discipline (S-5, S-6)

- Search Engine Journal, RZIM redesign (first-party, 2017): consolidation onto one domain with a one-to-one 301 map and
  content pruning gave **+99% organic traffic and +40% leads** in 8 months. Their warning is ours: a redesign without a
  redirect map loses the history. We have 49 old URLs to map (`site_text/`).
- (un)Common Logic, medical college (agency, 18 months): relaunch plus meta rewrite took organic conversion **2.1% → 5.6%**
  and quarterly organic leads **155 → 772**. The meta-title work alone moved organic CTR **3.36% → 4.90%** in three months.

## What we bake in regardless (L10, no case study needed)

hreflang + canonical on every page · sitemap.xml with both languages · robots.txt allowing GPTBot, ClaudeBot, PerplexityBot,
Google-Extended · `llms.txt` · OG image per page · `<html lang>` correct per locale · Search Console verified · 301 map ·
Lighthouse SEO 100.

One caveat on `llms.txt`: no page we read carried a measured, first-party result for it. Erlin.AI claims "+32% coverage
lift" from vendor benchmark data on 500+ brands, which is not a case study. We ship it because it costs ten minutes, not
because it is proven.

## How this turns into work

| Slice | Concrete action from this research |
|---|---|
| S-0 | `/` and `/en/` subfolders, reciprocal hreflang generated from one routing table, never hand-written (technique 3). |
| S-1 | Hero: poster image is the LCP element, video loads after first paint; budget LCP < 2.5 s on 4G (technique 2). |
| S-2 | Every branch and product page opens with the question a buyer types and a two-sentence answer; FAQ block of 5 real questions per page, from Michael, with FAQPage schema; byline "SPANdesign, Tilburg" (techniques 1, 4, 5). |
| S-3 | Each project page carries CreativeWork schema with location, building type, product, and links up to its branch hub (technique 5). |
| S-5 | JSON-LD for all six types, validated with the rich-results test on three page types; `llms.txt`; robots; 301 map tested on all 49 old URLs (techniques 1, 3, go-live discipline). |
| S-6 | Baseline Search Console clicks and impressions the week before DNS switch; compare at +30 and +90 days, per language. That is our own before/after. |

## Sources (all `[read]` on 01-09-2026 through Scrapegraph-ai; raw extraction in `research_raw/pages/`)

1. SearchPilot, "Testing schema markup", 27-06-2024. https://www.searchpilot.com/resources/case-studies/testing-schema-markup
2. Google Search Central, "Introduction to structured data", updated 10-12-2025. https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data
3. Senuto, E. Podrez-Siama, "Schema data structure", 16-09-2021. https://www.senuto.com/en/blog/schema-data-structure/
4. web.dev, Rakuten 24 case study, updated 24-08-2022. https://web.dev/case-studies/rakuten
5. web.dev, "The business impact of Core Web Vitals", 2021. https://web.dev/case-studies/vitals-business-impact
6. Inflow, L. Haskell, Gaia international SEO case study, 18-01-2023. https://www.goinflow.com/blog/international-seo-case-study/
7. TenStrat, hreflang fixes case study. https://tenstrat.com/seo-hreflang-fixes-case-study/
8. LinkPanda, C. Lier, international SEO, updated 21-03-2026. https://linkpanda.com/international-seo/
9. Go Fish Digital, P. Algrim, GEO case study, 24-09-2025. https://gofishdigital.com/blog/generative-engine-optimization-geo-case-study-driving-leads/
10. Amsive, L. Welles Medley, AEO guide, 26-08-2026. https://www.amsive.com/insights/seo/answer-engine-optimization-aeo-evolving-your-seo-strategy-in-the-age-of-ai-search/
11. Mersel AI, J. Wu, GEO engagements, updated 04-05-2026. https://www.mersel.ai/generative-engine-optimization
12. RK SEO, R. Krutza, topical authority case study, 26-07-2024. https://www.rkseo.xyz/topical-authority-google-core-updates-case-study/
13. Oncrawl, K. T. Gübür, topical authority, 11-02-2021. https://www.oncrawl.com/technical-seo/importance-topical-authority-semantic-seo/
14. Search Logistics, local service lead growth. https://www.searchlogistics.com/case-studies/local-service-lead-growth/
15. Search Engine Journal, M. Davis, RZIM redesign, 14-02-2017. https://www.searchenginejournal.com/website-redesign-increased-organic-traffic-99-8-months-case-study/185430/
16. (un)Common Logic, medical college SEO. https://www.uncommonlogic.com/case-studies/seo-beyond-rankings-revenue/
17. Erlin.AI, GEO trends, 15-05-2026 (vendor benchmark, used only for the llms.txt caveat). https://www.erlin.ai/blog/generative-engine-optimization-trends

Dropped after reading: GreenBanana SEO (duplicates source 9's numbers), Acquia (self-labelled illustrative), Searchbloom
(sales page, no client data), roundup posts that only re-quote sources 4 and 5 (NitroPack, Website Speedy, tryansly,
ContentGecko, theStacc, Digital Agency Network, Omnibound), Breakloo and ExtraDigital (anonymous, no before value),
Skalum (e-commerce Shopify, not comparable), The Search Initiative (no absolute before/after for traffic).
