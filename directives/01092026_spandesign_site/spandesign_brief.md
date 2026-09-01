# SPANdesign, the brief for the website repo

> One page of context so the new repo never has to read the 72-minute transcript. Every fact carries its source:
> `[m 12:33]` = `context/meeting_notes.md` timestamp, `[site: slug]` = scraped page in `site_text/<slug>.md`,
> `[research §n]` = `context/spandesign_research.md`. Nothing here is invented.
> Full transcript: `context/meeting_notes.md`. Persona: `context/persona_top100.md`. Avatar: `context/avatar.md`.

## The company

- SPANdesign BV, Ringbaan Oost 94, 5013 CD Tilburg. KvK 59469455. BTW NL 8535.06.619 B01. Phone 013 52 11 087.
  info@spandesign.nl. `[research §3]`
- Stretch ceilings (spanplafonds), stretched walls, acoustic ceilings, light ceilings and objects, bioproof ceilings for
  hospitals and offices. `[site: home, akoestische-oplossingen, gespannen-wanden, lichtarmaturen-en-objecten]` `[m 1:05:13]`
- High-end, business only. Hotels, stores, car showrooms, museums, schools, restaurants, offices, public swimming pools.
  Consumers deliberately left aside. `[m 4:27, 5:28, 27:13]`
- 25 years old, bought by Michael Nijenhuis last year, fully analog, about 400k revenue, 50% margin, target 1M to 1.5M
  from January. Two workers can deliver 1M; the constraint is demand, not supply. `[m 5:28, 11:13, 12:11, 15:17]`
- Good orders 100k to 250k euro; most 20k to 50k; a few under 10k. Ceilings last 30 years, so end clients are one-off;
  building companies and design-and-build firms are the repeat channel. `[m 12:33, 13:20, 14:01, 1:08:51]`
- Michael lives in Laren (Noord-Holland), workshop in Tilburg. Coen Reijnen and Ton Schilders are the two advisors named on
  the site; Michael is not named on it today. `[research §2, §2b]`
- Michael uses Claude himself and knows web tooling; he sold a painter-quoting platform (Planbuilding). `[m 6:40, 10:09]`

## What Michael said about the website (his words drive the scope)

- "We're unfindable, SEO. Old WordPress." Wants SEO and AEO: "agents are also searching". His best sales come from the
  website today, "and it's a crappy website". `[m 50:42, 51:54, 52:04]`
- Wants a quiz on the site to learn stage, price awareness, materials, competition, so browsers stop costing him site
  visits (60 leads, 2 sales, most "gathering information", expected cheap). `[m 15:36, 22:01, 26:35]`
- Wants a search grid: verticals (swimming pool, offices, musea) × horizontals (acoustic, light, bioproof), filtered by
  criteria, showing the right pictures, "inspirational". `[m 52:04]`
- Nice-to-have he doubted on cost: upload your own room photo, AI shows it with a ceiling. Backlog. `[m 52:04]`
- 16 TB of project photos and video exist; suppliers have content he may reuse. Not in this repo. `[m 52:04, 55:19]`
- Response time matters: "if I don't respond immediately it becomes a dead lead". `[m 29:03]`

## The site today (what we replace)

- WordPress, Apache, PHP 8.2, jQuery page-builder theme, Gravity Forms, Yoast, GTM + ExactMetrics, cookie banner.
  `<html lang="en">` on a Dutch site. No CRM, no chat, no scheduler. `[research §8]`
- Pages: home, over-ons, spanplafond, akoestische-oplossingen, gespannen-wanden, lichtarmaturen-en-objecten,
  particulieren, spanplafond-voor-bedrijfsruimtes (zakelijk), referenties (36 projects, each its own page), downloads
  (10 PDFs: 2 reference brochures, terms, 7 technical drawings; 1 YouTube film), faq (9 product questions, nothing on
  price, lead time or process), contact (form only, no prices, no booking). `[site: home, downloads, faq, contact]` `[research §7]`
- Tagline "Stretch your imagination". Claims the site makes and we may repeat: 100% recyclable, no painting or upkeep,
  fire class B-s2-d0, NEN-EN 14716, hypoallergenic, about 76% light transmission on light ceilings, about 95% fewer raw
  materials than conventional products. `[research §4]`
- Private buyers are sent to a third-party showroom, Wuijts Wooncomfort, Tilburg. `[research §7]`
- 298 media files referenced across the pages (281 jpg, 15 pdf, 2 png). Copies in `assets/`, index in `assets/manifest.json`.
  (Corrected 01-09-2026: an earlier draft said 293/10 pdf. `manifest.json` reports unique_refs 298, downloaded 298, failed 0 over 49 source pages, and `find assets -type f` agrees.)

## The 36 references (grid seed)

Offices and corporates: Interpolis/Achmea Tilburg, PwC, Sonos, Xelion Delft, Endemol reception Amsterdam, Mars Food Europe
Veghel, De Kuyper Royal Distillers Schiedam, First Impression Tilburg, IT Support Groep Tilburg, Aarts & Co Tilburg,
Kantoor SPANdesign, Entree SPANdesign. Public and health: IJsselland Ziekenhuis Capelle, HAS Hogeschool Den Bosch,
De Rooi Pannen Tilburg, Theaters Tilburg, Ons Koningsoord Berkel-Enschot, Heilige Adrianuskerk Esbeek, Biënnale Brabant
2012 and 2015, IJsbaan Stappegoor Tilburg. Pools: Aquamar Katwijk, De Schelp Bergen op Zoom, Ooghduyne Julianadorp.
Hospitality and retail: Kok Verhoeven, Prins Heerlijk, Passage Oisterwijk, Slagerij Hein Hendriks, Kookstudio Van
Beckhoven, At Sea Dronten, Wenteltrap Utrecht, Huis Roodenburch Dordrecht, De Huyskamer Gilze. Homes: Goirle, Gilze,
Moergestel, Nesselande. `[site: referenties]` Full per-project text: `site_text/<slug>.md` (+ `.json` extraction) in this bundle.

## Who the site sells to

The avatar (approved by Kaushik 01-09-2026, `context/avatar.md`): a Dutch company that owns or builds big public rooms with a
renovation or new build in the next twelve months and a real problem in the room: echo, wet, a curved or old ceiling, or a
look they want. Buys quality, not the cheapest quote. One project lead decides, a director signs, 20k to 250k per job.
Segments and titles per segment: `context/persona_top100.md`.

## What the site must do (the jobs, in order)

1. Make a serious B2B buyer trust SPANdesign in ten seconds: hero video, proof strip of named buildings, high-end look.
2. Let that buyer find work like theirs in two clicks: branch × product grid.
3. Sort serious buyers from browsers before Michael drives anywhere: the quiz, with an alert to his phone.
4. Be found by Google and quoted by AI assistants for "spanplafond zwembad", "akoestisch plafond kantoor" and their English forms.
5. Keep every old URL alive (301) so 25 years of links and Google history are not lost.

## Copy rules for this site

- SPANdesign's voice, Dutch first. Plain, short, concrete. Name the room problem first (echo, wet, old ceiling), then the fix.
- No em dashes. No "not just X, but Y". No buzzwords (seamless, robust, elevate, leverage, passionate, vibrant, unlock, empower).
- Premium words: "investment" not "cost", "customized" not "standard", "upgrade" not "maintenance" (growth plan D5).
- Every number traces to a page url or a meeting timestamp. Never invent a project, a client, a year or a percentage.
- Every page passes the `humanizer` skill before Michael sees it.
