# SEO and AEO audit, before (2026-09-02)

> Produced by `directives/checkpoints/p1_tools/seo_audit.py`. The after-run uses the same
> script and the same target set (`targets.py`), so the two reports compare field by field.
>
> Measured against: local production build `http://localhost:3100` (indexable, so the SEO audit is
> real), the live preview `https://spandesign-site.fly.dev`, and the site Michael has today, `https://spandesign.nl`.

## The four numbers

| What | Number | Where it came from |
|---|---|---|
| Lighthouse SEO | **100 to 100** | 14 runs, 7 page types, mobile and desktop |
| Lighthouse performance, mobile | **95 to 97** | 7 page types on the local production build |
| Lighthouse accessibility | **99 to 100** | 14 runs |
| AI answer quality, new site | **29/30**, cited on 6 of 6 queries | Claude given one page and nothing else |
| AI answer quality, spandesign.nl today | **16/20**, cited on 2 of 4 | same probe, same queries |

## The gap list, ranked

Derived from the run, not typed by hand. A failure that appears only on the old site is not listed as ours,
and the `noindex` on the fly.dev host is a decision (`lib/seo.ts`), not a defect.

| # | Area | Gap | Number | Where |
|---|---|---|---|---|
| 1 | performance | Largest Contentful Paint is over 2.5s on 1 of 7 page types, mobile | 2511 to 2511 ms, budget 2500 | project |
| 2 | accessibility | `heading-order` fails | 2 runs; accessibility 99 instead of 100 | references |
| 3 | AEO | the page does not carry FAQPage schema | 6 of 6 query pages | spanplafond-zwembad, akoestisch-kantoor, akoestisch-school, spanplafond-hotel, stretch-ceiling-pool, acoustic-ceiling-office |
| 4 | AEO | the page does not answer the query in its first 120 words | 4 of 6 query pages | spanplafond-zwembad, akoestisch-school, spanplafond-hotel, stretch-ceiling-pool |
| 5 | content | no page states a price | raised on 6 of the 6 AI answers | every product and branch page |
| 6 | content | no page states a lead time | raised on 5 of the 6 AI answers | every product and branch page |
| 7 | content | no page states a technical specification | raised on 4 of the 6 AI answers | every product and branch page |

- **1.** Measured on the fly.dev host over a real network. The other page types pass.
- **2.** Principle 5 is not graded on a curve.
- **3.** Research technique 4, answer-first pages. Scoped into P-2.
- **4.** Research technique 4, answer-first pages. Scoped into P-2.
- **5.** BLOCKED on Michael. L5 forbids printing a price, a lead time or a spec no source states. This is the single biggest thing standing between our pages and a complete AI answer.
- **6.** BLOCKED on Michael. L5 forbids printing a price, a lead time or a spec no source states. This is the single biggest thing standing between our pages and a complete AI answer.
- **7.** BLOCKED on Michael. L5 forbids printing a price, a lead time or a spec no source states. This is the single biggest thing standing between our pages and a complete AI answer.

## 1. The two S-5 probes, re-run

| Probe | Result | What it asserts |
|---|---|---|
| `seo_sweep.py` | PASS | canonical is self-referential, hreflang is reciprocal both ways, JSON-LD parses with the expected types, OG present, robots meta says index, on every published url |
| `legacy_urls.py` | PASS | every old WordPress url resolves 200 with no redirect chain |

<details><summary><code>seo_sweep.py</code> output</summary>

```
  all resolve 200 with no redirect

base http://localhost:3100, origin http://localhost:3100
pages in sitemap: 106   fetched 200: 106

JSON-LD nodes published, by @type:
   106  LocalBusiness
   106  WebSite
   104  BreadcrumbList
    72  CreativeWork
    20  Service
     2  FAQPage

PASS: 106 pages, canonical + reciprocal hreflang + JSON-LD + OG all correct.
```
</details>

<details><summary><code>legacy_urls.py</code> output</summary>

```
base: http://localhost:3100
checked 49 old urls

   46 urls: 0 redirect hop(s) -> final 200
    3 urls: 1 redirect hop(s) -> final 200

the three with no equal on the new site:
  /particulieren/ [308] -> /contact/ [200]
  /producten/ [308] -> /spanplafond/ [200]
  /spanplafond-voor-bedrijfsruimtes/ [308] -> /spanplafond/ [200]

ALL 49 OLD URLS RESOLVE 200, NO CHAINS.
```
</details>

## 2. Can the AI crawlers get in?

| Check | Result |
|---|---|
| robots.txt | HTTP 200 |
| robots.txt names GPTBot | yes |
| robots.txt names ClaudeBot | yes |
| robots.txt names PerplexityBot | yes |
| robots.txt points at the sitemap | yes |
| a real fetch as GPTBot | HTTP 200, 317 words of body  |
| a real fetch as ClaudeBot | HTTP 200, 317 words of body  |
| a real fetch as PerplexityBot | HTTP 200, 317 words of body  |
| llms.txt | HTTP 200, 466 words, 66 urls |

## 3. Is the structured data eligible, not just present?

A JSON-LD node that parses but lacks a required field is ignored by Google, so this checks fields, not blocks.

| Page type | Lang | Types published | Missing required fields |
|---|---|---|---|
| home | nl | LocalBusiness, WebSite | none |
| home | en | LocalBusiness, WebSite | none |
| product | nl | BreadcrumbList, LocalBusiness, Service, WebSite | none |
| product | en | BreadcrumbList, LocalBusiness, Service, WebSite | none |
| branch | nl | BreadcrumbList, LocalBusiness, Service, WebSite | none |
| branch | en | BreadcrumbList, LocalBusiness, Service, WebSite | none |
| project | nl | BreadcrumbList, CreativeWork, LocalBusiness, WebSite | none |
| project | en | BreadcrumbList, CreativeWork, LocalBusiness, WebSite | none |
| references | nl | BreadcrumbList, LocalBusiness, WebSite | none |
| references | en | BreadcrumbList, LocalBusiness, WebSite | none |
| faq | nl | BreadcrumbList, FAQPage, LocalBusiness, WebSite | none |
| faq | en | BreadcrumbList, FAQPage, LocalBusiness, WebSite | none |
| contact | nl | BreadcrumbList, LocalBusiness, WebSite | none |
| contact | en | BreadcrumbList, LocalBusiness, WebSite | none |

## 4. Is the answer extractable? (the AEO half a model does not grade)

| Query | Page | Words | Score | Failing checks |
|---|---|---|---|---|
| `spanplafond zwembad` | `/branches/zwembad/` | 317 | **6/8** | answers the query in the first 120 words, carries FAQPage schema |
| `akoestisch plafond kantoor` | `/branches/kantoor/` | 364 | **7/8** | carries FAQPage schema |
| `akoestisch plafond school` | `/branches/school/` | 304 | **6/8** | answers the query in the first 120 words, carries FAQPage schema |
| `spanplafond hotel` | `/branches/hotel-horeca/` | 346 | **6/8** | answers the query in the first 120 words, carries FAQPage schema |
| `stretch ceiling swimming pool` | `/en/sectors/swimming-pool/` | 323 | **6/8** | answers the query in the first 120 words, carries FAQPage schema |
| `acoustic ceiling office` | `/en/sectors/office/` | 383 | **7/8** | carries FAQPage schema |

## 5. Lighthouse

Performance on a local build is a ceiling, not a promise; the fly.dev and spandesign.nl rows are over a real network.

| Run | Perf | A11y | Best pr. | SEO | LCP ms | CLS | TBT ms | Bytes |
|---|---|---|---|---|---|---|---|---|
| local:home:mobile | 96 | 100 | 100 | 100 | 2759 | 0.000 | 1 | 349 KB |
| local:home:desktop | 99 | 100 | 100 | 100 | 884 | 0.000 | 0 | 567 KB |
| local:product:mobile | 96 | 100 | 100 | 100 | 2754 | 0.000 | 0 | 336 KB |
| local:product:desktop | 99 | 100 | 100 | 100 | 836 | 0.000 | 0 | 479 KB |
| local:branch:mobile | 97 | 100 | 100 | 100 | 2679 | 0.000 | 0 | 319 KB |
| local:branch:desktop | 99 | 100 | 100 | 100 | 835 | 0.000 | 0 | 469 KB |
| local:project:mobile | 95 | 100 | 100 | 100 | 2983 | 0.000 | 0 | 630 KB |
| local:project:desktop | 99 | 100 | 100 | 100 | 1000 | 0.000 | 0 | 809 KB |
| local:references:mobile | 97 | 99 | 100 | 100 | 2683 | 0.000 | 2 | 772 KB |
| local:references:desktop | 96 | 99 | 100 | 100 | 1380 | 0.000 | 0 | 1407 KB |
| local:faq:mobile | 97 | 100 | 100 | 100 | 2604 | 0.000 | 0 | 293 KB |
| local:faq:desktop | 100 | 100 | 100 | 100 | 556 | 0.000 | 0 | 383 KB |
| local:contact:mobile | 97 | 100 | 100 | 100 | 2603 | 0.000 | 0 | 295 KB |
| local:contact:desktop | 100 | 100 | 100 | 100 | 575 | 0.000 | 0 | 381 KB |
| fly:home | 97 | 100 | 100 | 69 | 2347 | 0.000 | 52 | 327 KB |
| fly:branch | 96 | 100 | 100 | 69 | 2399 | 0.000 | 20 | 298 KB |
| old:home | 59 | 94 | 92 | 100 | 9980 | 0.000 | 43 | 1230 KB |
| old:product | 75 | 96 | 92 | 100 | 5461 | 0.000 | 24 | 1010 KB |
| fly:product | 99 | 100 | 100 | 69 | 2066 | 0.000 | 23 | 316 KB |
| fly:project | 96 | 100 | 100 | 69 | 2511 | 0.000 | 26 | 605 KB |
| fly:references | 99 | 99 | 100 | 69 | 2041 | 0.030 | 0 | 747 KB |
| fly:faq | 97 | 100 | 100 | 69 | 2301 | 0.000 | 14 | 273 KB |
| fly:contact | 98 | 100 | 100 | 69 | 2328 | 0.000 | 42 | 274 KB |

### Failing Lighthouse audits, by weight

| Audit | Category | Weight | Runs affected |
|---|---|---|---|
| `largest-contentful-paint` Largest Contentful Paint | performance | 25 | 21 |
| `first-contentful-paint` First Contentful Paint | performance | 10 | 9 |
| `speed-index` Speed Index | performance | 10 | 9 |
| `link-name` Links do not have a discernible name | accessibility | 7 | 2 |
| `is-crawlable` Page is blocked from indexing | seo | 4.043478260869565 | 7 |
| `heading-order` Heading elements are not in a sequentially-descending order | accessibility | 3 | 4 |
| `image-size-responsive` Serves images with low resolution | best-practices | 1 | 2 |
| `errors-in-console` Browser errors were logged to the console | best-practices | 1 | 2 |

## 6. The site Michael has today, measured the same way

Context for the go-live decision, not a gap list: this is a site we are replacing, not fixing.

| Page | html lang | hreflang | JSON-LD types | Words | `<main>` landmark |
|---|---|---|---|---|---|
| `/` | `en` **(Dutch page declared English)** | 0 | BreadcrumbList, Organization, WebPage, WebSite | 264 | **no** |
| `/spanplafond/` | `en` **(Dutch page declared English)** | 0 | BreadcrumbList, Organization, WebPage, WebSite | 330 | **no** |
| `/akoestische-oplossingen/` | `en` **(Dutch page declared English)** | 0 | BreadcrumbList, Organization, WebPage, WebSite | 317 | **no** |
| `/contact/` | `en` **(Dutch page declared English)** | 0 | BreadcrumbList, Organization, WebPage, WebSite | 134 | **no** |

- robots.txt names AI crawlers: **none**
- llms.txt: **HTTP 404**
- English content: 4 of 5 probed English paths return 404 (`/english/`, `/stretch-ceiling/`, `/acoustic-solutions/`, `/sectors/swimming-pool/`)

## 7. What an AI assistant does with the page

Claude was given one page and told it had no other knowledge. Score counts five things an answer needs
before it is worth citing: the supplier, the place, the product, a real project, and a next step.

| Query | New site | Would cite | spandesign.nl today | Would cite |
|---|---|---|---|---|
| `spanplafond zwembad` | **5/5** | yes | 4/5 | **no** |
| `akoestisch plafond kantoor` | **5/5** | yes | 4/5 | yes |
| `akoestisch plafond school` | **4/5** | yes | 4/5 | yes |
| `spanplafond hotel` | **5/5** | yes | 4/5 | **no** |
| `stretch ceiling swimming pool` | **5/5** | yes | no page |  |
| `acoustic ceiling office` | **5/5** | yes | no page |  |

### What a buyer still would not know after reading our page

- **spanplafond zwembad** — Concrete onderhoudskosten of prijsindicatie voor spanplafonds in zwembaden; Prijs van installatie of materiaalkosten
- **akoestisch plafond kantoor** — Exacte absorptiewaarden of materiaalspecificaties; Prijsindicatie; Levertijd; Installatieproces details
- **akoestisch plafond school** — Prijs van de akoestische oplossing; Levertijd of doorlooptijd van installatie; Technische specificaties (geluidsabsorptiecoëfficiënt, materiaaldikte); Naam van het bedrijf dat de oplossing levert
- **spanplafond hotel** — Prijzen of kostenindicatie; Levertijden; Volledige projectenlijst met alle klanten in horeca
- **stretch ceiling swimming pool** — Pricing; Lead times; Material specifications/certifications; Full list of swimming pool projects beyond three named
- **acoustic ceiling office** — Specific materials or NRC/absorption ratings; Cost or price range; Installation time or lead time; Technical specifications of the acoustic sheet

<details><summary>The answers Claude wrote from our pages</summary>

**spanplafond zwembad** (5/5)

> De pagina (Spandesign, Tilburg) levert spanplafonds en akoestische oplossingen voor zwembaden, met projecten zoals Zwembad Aquamar en Zwembad De Schelp. De afwerking is onderhoudsvrij en makkelijk schoon te maken, maar concrete onderhoudskosten worden niet genoemd.

Reason given: De pagina noemt een concrete leverancier, locatie en projecten voor zwembadplafonds, al ontbreekt informatie over onderhoudskosten.

**akoestisch plafond kantoor** (5/5)

> Een geperforeerd akoestisch doek (spanplafond) met absorptiemateriaal erachter haalt de galm uit een kantoor of vergaderruimte. Het doek is demontabel, waardoor kabelgoten, klimaatinstallatie en sprinklers erboven bereikbaar blijven. Voorbeeld: receptie van Endemol Shine Nederland in Amsterdam.

Reason given: De pagina benoemt specifiek het akoestisch doek als oplossing tegen galm in kantoren, met een concreet voorbeeldproject en contactmogelijkheid.

**akoestisch plafond school** (4/5)

> Gebruik een geperforeerd akoestisch doek met absorptiemateriaal erachter om galm in klaslokalen en aula's te dempen. Voor bestaande (gebogen) plafonds kan akoestische folie strak worden aangebracht zonder extra constructiebelasting, zoals gedaan bij De Rooi Pannen in Tilburg.

Reason given: De pagina legt concreet uit welke akoestische oplossing tegen galm in klaslokalen werkt en onderbouwt dit met een echt schoolproject.

**spanplafond hotel** (5/5)

> Spandesign (Tilburg, adres Ringbaan Oost 94) maakt spanplafonds en akoestische oplossingen voor hotels en horeca, zoals bij De Huyskamer in Gilze en de kookstudio van Robert van Beckhoven in Oisterwijk. Neem contact op via telefoon, e-mail of het contactformulier.

Reason given: De pagina noemt expliciet de branche hotel/horeca, biedt concrete projectvoorbeelden en productinformatie plus contactgegevens.

**stretch ceiling swimming pool** (5/5)

> This page is from Spandesign (Tilburg, NL), which supplies stretch ceilings and acoustic solutions for swimming pools, with completed projects at Zwembad Aquamar (Katwijk) and Zwembad De Schelp (Bergen op Zoom). Contact via phone 013 52 11 087 or info@spandesign.nl.

Reason given: The page explicitly names a supplier, its location, product offerings, and real swimming pool projects with contact details.

**acoustic ceiling office** (5/5)

> A perforated acoustic sheet with absorption material behind it, installed as a demountable ceiling, reduces echo/reverberation in offices while keeping access to cable trays, climate systems and sprinklers above.

Reason given: It directly names a specific acoustic ceiling solution (perforated sheet with absorption) and explains how it reduces echo while keeping ceiling access, backed by a real project example.

</details>

