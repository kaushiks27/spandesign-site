# Grading factors, SPANdesign Dream 100

> Written 01-09-2026 for two uses: the S-2 scoring of every candidate company, and the later report to Michael. 8th-grade language, under 100 words for the factors themselves.
> Avatar it grades against: [`avatar.md`](avatar.md). Full persona: [`persona_top100.md`](persona_top100.md).

## The five factors (99 words)

I grade every company on five things. 1. Big rooms: does it own or build hotels, schools, pools, offices or museums? Big rooms mean big ceilings and 20k to 250k jobs. 2. Live project: is a renovation or new build visible in the last twelve months? Michael closes buyers with a real job, not browsers. 3. The problem: echo, wet, curved or old ceilings, or a lighting wish. 4. Buys quality: premium positioning, not the cheapest. 5. Builds again: a firm or owner with more buildings next year. Each factor scores 0 to 2. Ten is a perfect fit.

## Where each factor comes from

| # | Factor | Rationale in one line | Source |
|---|---|---|---|
| F1 | Big rooms | Order size follows ceiling area; the good orders are 100k to 250k, so the list favours large public rooms. | `[m 4:27, 12:33]` |
| F2 | Live project | The ad leads failed because they were browsing; Michael wins when the buyer has a job on the table. | `[m 15:36, 26:35, 29:03]` |
| F3 | The problem | The reference pages repeat four problems: echo, wet rooms, curved or old ceilings, lighting effects. | `[site: akoestische-oplossingen, zwembad-de-schelp-bergen-op-zoom, huis-roodenburch-dordrecht, it-support-groep-tilburg]` |
| F4 | Buys quality | SPANdesign is not cheap; price shoppers cost site visits and did not buy. | `[m 26:35, 27:04]` |
| F5 | Builds again | Building companies are the only repeat customers; design-and-build firms use you again once you are in. | `[m 14:01, 1:08:51]` |

`[m mm:ss]` = `meeting_notes.md` timestamp. `[site: slug]` = scraped page in gitignored `data/spandesign/site/`.

## Scoring rule used in S-2

- Each factor scores 0 (no evidence), 1 (some), 2 (clear). The evidence url and a one-line reason are stored per factor on every row.
- A company makes the list only if F1 scores 2 and the total is 6 or more.
- Within each segment, companies rank by total score; the top ones fill the locked 40 / 20 / 40 quota.
- The score is a model judgment. It ships with its reasons so Kaushik or Michael can overrule any row, and overrides are logged.

## Status

Approved by Kaushik 01-09-2026 (decisions log Q11).
