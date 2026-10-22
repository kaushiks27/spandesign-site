# Slicing plan, batch 6: Michael's website changes (`22102026_web_changes`)

> **Gate 1 output, 22-10-2026. LOCKED by Kaushik 22-10-2026** ("Intent locked", then "agree with your proposal").
> Decisions: [`../decisions_log.md`](../decisions_log.md) 22-10-2026 (W-Q1 to W-Q7). Source: `image.png` + `changes.md`.
> Runs before launch slice L-3. One slice per session. Kaushik verifies.
> **Legend:** ⏳ PENDING · 🟡 IN PROGRESS · ✅ DONE · ❌ BLOCKED · 🗄️ BACKLOG

## Roadmap tracker

| # | Slice | Source | Status | Gate / Evidence |
|---|---|---|---|---|
| W-1 | Company details: SPANdesign PRO BV, Mendes Da Costalaan 26, 1251 NP Laren, 06 41 07 23 76, michael@spandesign.pro; lead email alerts to Kaushik + michael@spandesign.pro | W-A1 to W-A8 | ✅ | Fly release v16, 22-10-2026 ~11:05 UTC. Live sweep: 106/106 sitemap pages carry the new email, 0 carry an old detail; llms.txt + JSON-LD say Laren. Test lead id 5: alert email to kaushiksm7@gmail.com + michael@spandesign.pro (Kaushik's Gmail, 11:07 UTC), SMS off as decided. IndexNow 202, 106 urls. Self-verified per W-A8 |
| W-2 | Pictures and polish from Michael's list | Kaushik's reminder 22-10 | 🗄️ | waits for Michael's list |

## W-1 details

**Goals:** change the `contact` block in both message files, and every copy of the old details outside it (footer,
About and Contact titles and descriptions, site description, privacy lines, llms.txt, JSON-LD legalName). Overwrite
`ALERT_EMAIL_TO` locally and on Fly. Deploy, test lead, IndexNow + Search Console for the changed pages.
**Verify:** no "Ringbaan", "013 52", "info@spandesign.nl" or "SPANdesign BV" left in rendered pages, NL + EN, 375 +
desktop; JSON-LD address Laren; test lead email lands at michael@spandesign.pro.
**Not built:** PDFs (W-A6), SMS (X-9), rebrand (R-1), pictures (W-2).
**Depends on:** nothing.
