# Keyword research and sector validation (B4-1)

> Pulled 2026-09-22 from DataForSEO. Volumes are Google Ads monthly averages for the
> Netherlands unless a row says otherwise. Full record with every term:
> [`keyword_research.json`](keyword_research.json). Regenerating this file is free;
> the responses are cached under `directives/checkpoints/b4_tools/raw*/`.

## What this can and cannot tell you

Read this first, because it limits every number below.

1. **The Dutch half and the English half are not the same kind of evidence.**
   DataForSEO holds no English keyword database for the Netherlands or Belgium.
   Dutch terms were found by asking the API what people also type, then measured.
   English terms were written by us and only measured. An English term missing
   below is missing because we did not think of it, not because nobody searches it.
2. **A sector total is a count over the exact terms that name that sector**, not a
   share of a bigger number. Every term is listed, so a wrong one is visible.
3. **"No data" is not zero.** Google reports nothing for terms below its reporting
   floor. It means the term is too small to target, not that it is never typed.
4. **Volumes are national monthly averages.** They do not say who is buying, and a
   B2B term at 200 a month can be worth more than a consumer term at 6,000.

Cost of this research: USD 1.3458 measured, 72 API calls.

## The finding that matters most

**Four of the six queries this site was built to win have no measurable search
volume.** They were locked at P-1 and the before/after in
[`02092026_landing_page/p2_before_after.md`](../02092026_landing_page/p2_before_after.md)
measures against them. This is our own error, found by us, and it is the first
thing that should go in the document Michael reads.

| Query locked at P-1 | Volume, NL | English, NL | English, BE |
|---|---|---|---|
| `spanplafond zwembad` | no data | no data | no data |
| `akoestisch plafond kantoor` | no data | no data | no data |
| `akoestisch plafond school` | no data | no data | no data |
| `spanplafond hotel` | no data | no data | no data |
| `stretch ceiling swimming pool` | 10 | 10 | 0 |
| `acoustic ceiling office` | 0 | 0 | no data |

The pattern is consistent and it is worth naming plainly: **Dutch buyers do not
type the product and the building together.** `spanplafond zwembad`,
`akoestisch plafond kantoor`, `akoestisch plafond school` and `spanplafond hotel`
are phrases we wrote, not phrases people search. What they type is either the
product alone (`spanplafond`, 6,600 a month) or the problem and the room
(`akoestiek kantoor`, 210 a month).

## Do the six sectors have real demand

Bands: real is 100 or more searches a month across that sector's own
terms, thin is 10 to 99, none is under 10.
The banded number excludes noise terms, which are listed in the last column.

| Sector | Monthly volume | Verdict | Terms found | With a volume | Excluded as noise |
|---|---|---|---|---|---|
| Offices (`kantoor`) | **840** | **real** | 18 | 13 | `plafond lamp kantoor`, `scheidingswand kantoor tweedehands` |
| Hotels and restaurants (`hotel-horeca`) | **250** | **real** | 13 | 10 | `slaapkamer lamp plafond hotel chique`, `hotel chique lamp plafond` |
| Swimming pools (`zwembad`) | **70** | **thin** | 6 | 4 | `plafond zwembad ingestort` |
| Schools (`school`) | **20** | **thin** | 6 | 1 | none |
| Museums and culture (`museum-cultuur`) | **20** | **thin** | 5 | 2 | `plafond oceanografisch museum monaco` |
| Healthcare (`zorg`) | **20** | **thin** | 3 | 2 | none |

**Two of the six sectors carry real search demand: offices and hotels/restaurants.**
The other four are thin. None is empty, but swimming pools, schools, museums and
healthcare together account for about 130 searches a month in Dutch.

A warning against over-reading this. Thin search demand is not the same as no
market. A school board resurfacing a gym ceiling is a real project that may never
be preceded by a Google search. What the table says is narrower and it is still
important: **search is not the channel that will bring those four sectors in.**

### The terms behind each verdict

- **Offices**: `akoestiek kantoor` 210, `akoestische panelen kantoor` 170, `akoestiek verbeteren kantoor` 140, `akoestische scheidingswand kantoor` 110, `akoestiek oplossingen kantoor` 90, `kantoor plafond` 70, `kantoor verlichting plafond` 10, `verlaagd plafond kantoor` 10
- **Hotels and restaurants**: `akoestiek restaurant verbeteren` 70, `akoestiek horeca` 50, `akoestiek restaurant` 40, `akoestiek verbeteren horeca` 30, `akoestisch plafond horeca` 20, `barrisol spanplafond` 10, `plafond hotel` 10, `verrijdbare akoestische scheidingswand` 10
- **Swimming pools**: `plafond zwembad` 30, `akoestiek zwembad` 30, `stretch ceiling swimming pool` 10, `spanplafond zwembad` no data, `plafond zwembad akoestisch` no data
- **Schools**: `akoestiek klaslokaal` 20, `plafond school` no data, `akoestisch plafond school` no data, `akoestiek school` no data, `plafond klaslokaal` no data, `akoestische panelen school` no data
- **Museums and culture**: `akoestiek theater` 10, `plafond theater` 10, `plafond museum` no data, `akoestiek museum` no data
- **Healthcare**: `plafond ziekenhuis` 10, `akoestiek ziekenhuis` 10, `plafond ziekenhuis akoestisch` no data

## Where the demand actually is

534 Dutch terms were measured. Terms that differ only in word order were
grouped, which collapsed 96 of them, leaving 438 distinct intents
totalling **71,510 searches a month**.

| Term | Monthly volume | CPC | Who is searching |
|---|---|---|---|
| `akoestische panelen` | 22,200 | EUR 1.60 | not specific |
| `akoestische wandpanelen` | 22,200 | EUR 1.77 | not specific |
| `spanplafond` | 6,600 | EUR 3.08 | not specific |
| `akoestisch plafond` | 1,600 | EUR 3.65 | not specific |
| `spanplafond kosten` | 1,600 | EUR 2.58 | not specific |
| `akoestisch plafond panelen` | 1,300 | EUR 2.98 | not specific |
| `plafondpanelen akoestiek` | 1,300 | EUR 2.98 | not specific |
| `spanplafond badkamer` | 880 | EUR 3.06 | consumer |
| `plameco spanplafond` | 880 | EUR 1.10 | consumer |
| `akoestische wanden` | 590 | EUR 1.64 | not specific |
| `spanplafond nadelen` | 480 | EUR 1.26 | not specific |
| `wat kost spanplafond` | 480 | EUR 2.36 | not specific |
| `akoestiek platen` | 480 | EUR 1.42 | not specific |
| `geluids demping` | 480 | EUR 0.90 | not specific |
| `geluiddempende materialen` | 390 | EUR 1.00 | not specific |
| `oplossing akoestiek` | 320 | EUR 2.16 | not specific |

Three things follow from this table.

**1. The biggest Dutch demand is acoustic panels, not stretch ceilings.**
`akoestische panelen` and `akoestische wandpanelen` each return 22,200 a month,
against 6,600 for `spanplafond`. SPANdesign sells acoustic ceilings and stretched
walls, so this is demand the company can serve and the current site barely names.

**2. Of the 71,510 searches a month, 1,220 carry a sector word.**
That is 2%. The branch grid is built for a way of searching
that most people do not use. It still earns its place for the buyers who do, and for
proving the company has done this work before, but it is not the traffic route.

**3. Consumer demand is visible and it is not the client's market.** Terms marked
consumer (bathrooms, DIY chains, Plameco, doing it yourself) total 3,530 a
month. `spanplafond badkamer` at 880 and `plameco spanplafond` at 880 are homeowners.
Michael sells to companies that own large public rooms, so the head term `spanplafond`
carries traffic he cannot convert. Ranking for it is not the same as selling.

## The English half

Measured in both markets on the same day. Netherlands totals 4,310 a month across the 57 terms we supplied; Belgium totals 1,310.

| English term | Netherlands | Belgium |
|---|---|---|
| `acoustic panels` | 3,600 | 880 |
| `stretch ceiling` | 110 | 40 |
| `stretch ceilings` | 110 | 40 |
| `acoustic ceiling` | 40 | 20 |
| `acoustic ceilings` | 40 | 20 |
| `museum ceiling` | 40 | 10 |
| `office ceiling` | 30 | 10 |
| `reverberation time` | 30 | 10 |
| `fabric ceiling` | 20 | 10 |
| `acoustic panels office` | 20 | 10 |

`acoustic panels` at 3,600 a month in the Netherlands is the one English term with
real volume, and it is the same acoustic demand the Dutch data shows. Everything
else is small: `stretch ceiling` 110, `acoustic ceiling` 40. The English site is
worth keeping for international buyers and for AI assistants that answer in English,
and it should not be justified by search volume, because the volume is not there.

## The re-derived target query set

Selection rule: a measured volume of 10 a month or more, a ceiling, wall or light
term, and not marked consumer or noise. Ranked by volume.

**Dutch, product level.** These carry the traffic.

| Query | Monthly volume | CPC |
|---|---|---|
| `akoestische panelen` | 22,200 | EUR 1.60 |
| `akoestische wandpanelen` | 22,200 | EUR 1.77 |
| `spanplafond` | 6,600 | EUR 3.08 |
| `akoestisch plafond` | 1,600 | EUR 3.65 |
| `spanplafond kosten` | 1,600 | EUR 2.58 |
| `akoestisch plafond panelen` | 1,300 | EUR 2.98 |
| `plafondpanelen akoestiek` | 1,300 | EUR 2.98 |
| `akoestische wanden` | 590 | EUR 1.64 |
| `spanplafond nadelen` | 480 | EUR 1.26 |
| `wat kost spanplafond` | 480 | EUR 2.36 |

**Dutch, sector level.** Small, and the closest thing to a qualified buyer.

| Query | Monthly volume | Sector |
|---|---|---|
| `akoestiek kantoor` | 210 | Offices |
| `akoestische panelen kantoor` | 170 | Offices |
| `akoestiek verbeteren kantoor` | 140 | Offices |
| `akoestische scheidingswand kantoor` | 110 | Offices |
| `akoestiek oplossingen kantoor` | 90 | Offices |
| `kantoor plafond` | 70 | Offices |
| `akoestiek restaurant verbeteren` | 70 | Hotels and restaurants |
| `akoestiek horeca` | 50 | Hotels and restaurants |
| `akoestiek restaurant` | 40 | Hotels and restaurants |
| `plafond zwembad` | 30 | Swimming pools |
| `akoestiek zwembad` | 30 | Swimming pools |
| `akoestiek verbeteren horeca` | 30 | Hotels and restaurants |

**English.**

| Query | Netherlands | Belgium |
|---|---|---|
| `acoustic panels` | 3,600 | 880 |
| `stretch ceiling` | 110 | 40 |
| `stretch ceilings` | 110 | 40 |
| `acoustic ceiling` | 40 | 20 |
| `acoustic ceilings` | 40 | 20 |
| `museum ceiling` | 40 | 10 |
| `office ceiling` | 30 | 10 |
| `fabric ceiling` | 20 | 10 |

## The delta from the six queries locked at P-1

| # | P-1 query | Measured | Keep, drop or replace |
|---|---|---|---|
| 1 | `spanplafond zwembad` | no data | Replace with `plafond zwembad` (30) and `akoestiek zwembad` (30). Keep the page; it is the proof a buyer needs. Stop calling it a search target. |
| 2 | `akoestisch plafond kantoor` | no data | Replace with `akoestiek kantoor` (210) and `akoestische panelen kantoor` (170). |
| 3 | `akoestisch plafond school` | no data | Replace with `akoestiek klaslokaal` (20). Accept that schools are not a search channel. |
| 4 | `spanplafond hotel` | no data | Replace with `akoestiek restaurant` and the hotel/horeca set. |
| 5 | `stretch ceiling swimming pool` | 10 in NL | Keep, and expect almost nothing from it. |
| 6 | `acoustic ceiling office` | 0 in NL | Replace with `acoustic panels office` (20) and `acoustic panels` (3,600). |

**Four of six are replaced, two are kept and downgraded.** The six were not
chosen from data; they were chosen because the company has real projects in those
four building types, which is a good reason to build the pages and a bad reason to
call them search targets. The pages stay. What changes is what we claim about them
and what B4-3 measures.

## Is a sector missing

Yes, one, and it is not a building type. **Acoustic panels and acoustic wall panels
are a 22,200-a-month Dutch market** that the site treats as a sub-feature of
ceilings. `akoestische wandpanelen` is a product SPANdesign makes. That is the
single largest gap between what people search and what the site is organised to
answer, and it is a content decision, not a code one.

No seventh building sector showed up in the data. The six branches are the right
six; four of them just cannot be reached through search.

## Provenance

- Volumes: `keywords_data/google_ads/search_volume/live`, location Netherlands or Belgium, pulled 2026-09-22.
- Dutch term discovery: `dataforseo_labs/google/keyword_suggestions/live` and `dataforseo_labs/google/related_keywords/live`, 32 seeds
  over two rounds. `keyword_ideas` was not used: B4-0 measured it returning a DIY
  chain's catalogue on a `spanplafond` seed.
- English term discovery: not possible. DataForSEO Labs lists no English keyword
  database for the Netherlands (Dutch only) or Belgium (French, Dutch, German).
- Raw responses: `directives/checkpoints/b4_tools/raw/` and `raw_ads/`.
- Spend: USD 1.3458 measured over 72 calls, of the USD 6.00 B4-1 cap.

> **Note for B4-5.** The CPC column and the research cost above are money, and
> B4-L9 puts no money at all in the two documents Michael reads. Volumes carry
> across to those documents. CPC and spend do not.
