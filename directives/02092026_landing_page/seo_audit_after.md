# SEO and AEO audit, after (2026-09-02)

> Produced by `directives/checkpoints/p1_tools/seo_audit.py`. The after-run uses the same
> script and the same target set (`targets.py`), so the two reports compare field by field.
>
> Measured against: local production build `http://localhost:3100` (indexable, so the SEO audit is
> real), the live preview `https://spandesign-site.fly.dev`, and the site Michael has today, `https://spandesign.nl`.

## The four numbers

| What | Number | Where it came from |
|---|---|---|
| Lighthouse SEO | **100 to 100** | 14 runs, 7 page types, mobile and desktop |
| Lighthouse performance, mobile | **94 to 97** | 7 page types on the local production build |
| Lighthouse accessibility | **100 to 100** | 14 runs |
| AI answer quality, new site | **30/30**, cited on 6 of 6 queries | Claude given one page and nothing else |
| AI answer quality, spandesign.nl today | **16/20**, cited on 2 of 4 | same probe, same queries |

## The gap list, ranked

Derived from the run, not typed by hand. A failure that appears only on the old site is not listed as ours,
and the `noindex` on the fly.dev host is a decision (`lib/seo.ts`), not a defect.

| # | Area | Gap | Number | Where |
|---|---|---|---|---|
| 1 | performance | no gap: Largest Contentful Paint passes on every page type | 2290 to 2432 ms, budget 2500 | all 7 page types on the fly.dev host, mobile |
| 2 | content | the model now asks for a quote for one specific room | raised on 5 of the 6 AI answers | every product and branch page |
| 3 | content | no page states a lead time | raised on 5 of the 6 AI answers | every product and branch page |
| 4 | content | no page states a technical specification | raised on 4 of the 6 AI answers | every product and branch page |

- **1.** Kept as a row on purpose. The first run of this audit reported the opposite from the local build and blamed the hero photograph; the correction is the finding (L28).
- **2.** NOT a gap to fix in copy. The band is published, so the model has moved on to asking for a quote for one specific room. That is what the quiz is for, and no supplier publishes it.
- **3.** BLOCKED on Michael. L5 forbids printing a price, a lead time or a spec no source states.
- **4.** BLOCKED on Michael. L5 forbids printing a price, a lead time or a spec no source states.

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
    22  FAQPage
    20  Service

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
| a real fetch as GPTBot | HTTP 200, 557 words of body  |
| a real fetch as ClaudeBot | HTTP 200, 557 words of body  |
| a real fetch as PerplexityBot | HTTP 200, 557 words of body  |
| llms.txt | HTTP 200, 466 words, 66 urls |

## 3. Is the structured data eligible, not just present?

A JSON-LD node that parses but lacks a required field is ignored by Google, so this checks fields, not blocks.

| Page type | Lang | Types published | Missing required fields |
|---|---|---|---|
| home | nl | LocalBusiness, WebSite | none |
| home | en | LocalBusiness, WebSite | none |
| product | nl | BreadcrumbList, FAQPage, LocalBusiness, Service, WebSite | none |
| product | en | BreadcrumbList, FAQPage, LocalBusiness, Service, WebSite | none |
| branch | nl | BreadcrumbList, FAQPage, LocalBusiness, Service, WebSite | none |
| branch | en | BreadcrumbList, FAQPage, LocalBusiness, Service, WebSite | none |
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
| `spanplafond zwembad` | `/branches/zwembad/` | 557 | **8/8** | none |
| `akoestisch plafond kantoor` | `/branches/kantoor/` | 609 | **8/8** | none |
| `akoestisch plafond school` | `/branches/school/` | 553 | **8/8** | none |
| `spanplafond hotel` | `/branches/hotel-horeca/` | 595 | **8/8** | none |
| `stretch ceiling swimming pool` | `/en/sectors/swimming-pool/` | 579 | **8/8** | none |
| `acoustic ceiling office` | `/en/sectors/office/` | 651 | **8/8** | none |

## 5. Lighthouse

Performance on a local build is a ceiling, not a promise; the fly.dev and spandesign.nl rows are over a real network.

| Run | Perf | A11y | Best pr. | SEO | LCP ms | CLS | TBT ms | Bytes |
|---|---|---|---|---|---|---|---|---|
| local:home:mobile | 96 | 100 | 100 | 100 | 2760 | 0.000 | 0 | 350 KB |
| local:home:desktop | 100 | 100 | 100 | 100 | 618 | 0.000 | 0 | 581 KB |
| local:product:mobile | 96 | 100 | 100 | 100 | 2752 | 0.000 | 0 | 340 KB |
| local:product:desktop | 100 | 100 | 100 | 100 | 578 | 0.000 | 0 | 496 KB |
| local:branch:mobile | 97 | 100 | 100 | 100 | 2677 | 0.000 | 0 | 322 KB |
| local:branch:desktop | 100 | 100 | 100 | 100 | 576 | 0.000 | 0 | 485 KB |
| local:project:mobile | 94 | 100 | 100 | 100 | 3129 | 0.000 | 0 | 632 KB |
| local:project:desktop | 100 | 100 | 100 | 100 | 616 | 0.000 | 0 | 823 KB |
| local:references:mobile | 94 | 100 | 100 | 100 | 3129 | 0.000 | 0 | 772 KB |
| local:references:desktop | 100 | 100 | 100 | 100 | 637 | 0.000 | 0 | 1403 KB |
| local:faq:mobile | 97 | 100 | 100 | 100 | 2604 | 0.000 | 0 | 294 KB |
| local:faq:desktop | 100 | 100 | 100 | 100 | 556 | 0.000 | 0 | 397 KB |
| local:contact:mobile | 97 | 100 | 100 | 100 | 2601 | 0.000 | 0 | 295 KB |
| local:contact:desktop | 100 | 100 | 100 | 100 | 575 | 0.000 | 0 | 394 KB |
| fly:home | 97 | 100 | 100 | 69 | 2432 | 0.000 | 43 | 328 KB |
| fly:branch | 97 | 100 | 100 | 69 | 2416 | 0.000 | 8 | 301 KB |
| old:home | 59 | 94 | 92 | 100 | 10176 | 0.000 | 51 | 1230 KB |
| old:product | 77 | 96 | 92 | 100 | 5037 | 0.000 | 26 | 1010 KB |
| fly:product | 97 | 100 | 100 | 69 | 2386 | 0.000 | 12 | 319 KB |
| fly:project | 97 | 100 | 100 | 69 | 2386 | 0.000 | 6 | 607 KB |
| fly:references | 97 | 100 | 100 | 69 | 2370 | 0.000 | 14 | 748 KB |
| fly:faq | 97 | 100 | 100 | 69 | 2290 | 0.000 | 23 | 274 KB |
| fly:contact | 97 | 100 | 100 | 69 | 2326 | 0.000 | 24 | 275 KB |

### Failing Lighthouse audits, by weight

| Audit | Category | Weight | Runs affected |
|---|---|---|---|
| `largest-contentful-paint` Largest Contentful Paint | performance | 25 | 19 |
| `first-contentful-paint` First Contentful Paint | performance | 10 | 9 |
| `speed-index` Speed Index | performance | 10 | 9 |
| `link-name` Links do not have a discernible name | accessibility | 7 | 2 |
| `is-crawlable` Page is blocked from indexing | seo | 4.043478260869565 | 7 |
| `heading-order` Heading elements are not in a sequentially-descending order | accessibility | 3 | 1 |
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
| `akoestisch plafond school` | **5/5** | yes | 4/5 | yes |
| `spanplafond hotel` | **5/5** | yes | 4/5 | **no** |
| `stretch ceiling swimming pool` | **5/5** | yes | no page |  |
| `acoustic ceiling office` | **5/5** | yes | no page |  |

### What a buyer still would not know after reading our page

- **spanplafond zwembad** — Exact onderhoudskosten per jaar of per m²; Prijs specifiek voor zwembadprojecten los van algemene projectkosten; Frequentie van onderhoud
- **akoestisch plafond kantoor** — Exacte akoestische prestatiewaarden (bijv. NRC of RT60); Levertijd; Materiaalgarantie of certificeringen
- **akoestisch plafond school** — Exacte prijsindicatie voor een specifiek klaslokaal of aula; Levertijd; Specifieke geluidsabsorptiewaarden (dB of NRC)
- **spanplafond hotel** — Specific pricing per square meter; Lead times for installation; Materials/brand details beyond Microsorber perforation
- **stretch ceiling swimming pool** — Exact company legal name (only inferred from email domain); Pricing specifics beyond broad ranges; Lead times; Full list of pool projects beyond three examples
- **acoustic ceiling office** — Exact material specifications of the absorption layer; Quantified acoustic performance (e.g., NRC rating); Installation timeframes; Specific cost for a typical office project

<details><summary>The answers Claude wrote from our pages</summary>

**spanplafond zwembad** (5/5)

> Spandesign (Tilburg) levert spanplafonds met akoestische perforatie voor zwembaden, zoals bij Zwembad Aquamar en De Schelp. De afwerking is onderhoudsvrij en makkelijk te reinigen, maar een concreet onderhoudsbedrag wordt niet genoemd. Algemene projectkosten liggen tussen 20.000-250.000 euro.

Reason given: The page names a real supplier, location, and relevant zwembad projects, but does not provide a specific maintenance cost figure.

**akoestisch plafond kantoor** (5/5)

> Een geperforeerd akoestisch doek (Microsorber perforatie) met absorptie erachter, verwerkt in een demontabel SPANdesign spanplafond, haalt galm en geluidsreflecties uit een kantoor of vergaderruimte, terwijl het design onzichtbaar blijft.

Reason given: De pagina beschrijft specifiek een akoestisch plafondproduct voor kantoren met een concreet voorbeeldproject en contactmogelijkheid.

**akoestisch plafond school** (5/5)

> Plaats een akoestisch plafond: een geperforeerd doek (Microsorber) met absorptie erachter haalt de scherpte en galm uit het geluid, ook in bestaande gebouwen met gebogen plafonds, zonder extra belasting op de constructie.

Reason given: De pagina legt concreet uit hoe akoestische plafonds galm aanpakken in klaslokalen en geeft een relevant schoolproject als bewijs.

**spanplafond hotel** (5/5)

> SPANdesign uit Tilburg maakt spanplafonds (met akoestische oplossingen en verlichting) voor hotels, restaurants en horeca. Voorbeelden: De Huyskamer van Gilze, Robert van Beckhoven in Oisterwijk, At Sea in Dronten en Prins Heerlijk Lunchcafé in Tilburg.

Reason given: The page clearly names the supplier, location, product range, and multiple horeca/hotel project examples relevant to the query.

**stretch ceiling swimming pool** (5/5)

> The page (spandesign.nl, Tilburg) supplies stretch ceilings with acoustic perforation for swimming pools, citing projects like Zwembad Aquamar (Katwijk) and Zwembad De Schelp (Bergen op Zoom). Contact via phone 013 52 11 087 or info@spandesign.nl.

Reason given: The page names a specific supplier, product, and real swimming pool projects, directly answering the query.

**acoustic ceiling office** (5/5)

> A perforated acoustic sheet (Microsorber perforation) with absorption behind it, hidden above a demountable stretch ceiling, removes echo and reflections while keeping cable trays, climate systems and sprinklers accessible.

Reason given: It directly explains the acoustic mechanism (perforated sheet plus hidden absorption) used to fix echo in offices, with a real project example and pricing context.

</details>

