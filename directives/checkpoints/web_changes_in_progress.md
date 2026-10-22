# Checkpoint: Michael's website changes (`22102026_web_changes`)

> Plan: [`../22102026_web_changes/slicing_plan.md`](../22102026_web_changes/slicing_plan.md). Decisions: `../decisions_log.md` 22-10-2026 (W-Q1 to W-A8).

## W-1 company details, 22-10-2026, ✅ (Fly release v16)

**Built**
- `messages/nl.json` + `en.json`: 13 exact replacements each (script asserted every count): contact block, footer,
  site + About descriptions, About + Contact titles, contact meta, privacy company line and privacy request email.
- JSON-LD `legalName` now reads the contact block (`facts.company`); `telephone` is the international +31641072376.
  llms.txt names the company from the same block. One fact, one place.
- `jsonld.test.ts`: new test fails the build if any old detail (Ringbaan, 013 52 11 087, info@spandesign.nl,
  SPANdesign BV, 5013 CD) returns to either message file.
- `.env.local` + Fly secret `ALERT_EMAIL_TO` = kaushiksm7@gmail.com,michael@spandesign.pro (staged, applied by deploy).

**Green checks**
- `pnpm verify` green (lint, typecheck, all tests incl. the new one, build).
- Local: 108 built pages, 0 with an old detail. 375px: scrollWidth 375 on /contact/, /en/contact/, /, /en/.
- Live: 106/106 sitemap pages carry michael@spandesign.pro, 0 carry an old detail; contact JSON-LD Laren / 1251 NP /
  +31641072376 / SPANdesign PRO BV; llms.txt line correct.
- Test lead id 5 ("TEST W-1 Kaushik, please ignore", scored KOUD): alert email to both addresses, in Kaushik's Gmail
  11:07 UTC. SMS leg "channel off" as decided. IndexNow 202 for 106 urls.

**Audit (intent vs delivered)**

| # | Locked intent | Delivered | Status |
|---|---|---|---|
| 1 | Name SPANdesign PRO BV, brand untouched | contact, footer, privacy, JSON-LD, llms.txt; logo/headings unchanged | pass |
| 2 | Laren where it means the company | footer, titles, meta, llms.txt; project cities untouched | pass |
| 3 | Phone NL 06 / EN +31, landline gone | as stated, tel:+31641072376 | pass |
| 4 | Email michael@spandesign.pro | every page, privacy requests too | pass |
| 5 | Alerts to Kaushik + michael@spandesign.pro | test lead id 5 recipients both | pass (Michael's inbox itself not visible to us) |
| 6 | PDFs, SMS, rebrand untouched | untouched | pass |

**Not checked:** that Michael's own inbox shows lead 5 (we cannot see it). Lead 5 is still "cold" with no note; mark it
"test" in /admin/leads if it bothers him.

**Next step:** L-3 (launch day-after checks) or W-2 once Michael sends his picture list.

## Paused, 22-10-2026

Kaushik: "close this project for now". Site live on v16, alerts on, local dev server stopped. Resume list lives in
`project_state.md` "Next action". No code in flight.
