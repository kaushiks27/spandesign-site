# Decisions log, launch batch (19-10-2026)

> Gate 1 log for [`19102026_launch.md`](19102026_launch.md). Opened BEFORE the first question.
> Each answer is recorded as `L-Qn` (question + default) and `L-An` (Kaushik's answer).

## The ask, verbatim

"Launch spandesign webpage to spandesign.pro and turn on google search and flip all switches so we
go live. the domain is on godaddy so i'll need 5th grade instructions from you to set this all up."

## What changed since the website plan (source: `25092026_span_rebrand_web/image.png`, WhatsApp 25-09-2026)

Michael: two companies doing the same thing, spandesign.nl and spandesign.pro. **spandesign.nl stays
the same. spandesign.pro is big projects.** Kaushik: will not touch spandesign.nl at all, will rebrand
the new site into **SPANdesign PRO**. Michael: "Perfect. Maybe a different homepage image?" Kaushik: "100%".

So S-6 as planned (DNS of spandesign.nl, 301s, WordPress retired) is **superseded**: .nl is not moved
and not redirected. This also resolves backlog X-7.

## Probe, 19-10-2026 (before any question)

| Fact | Evidence |
|---|---|
| spandesign.pro DNS is GoDaddy (`ns49/ns50.domaincontrol.com`) | `dig NS` |
| Apex A = 15.197.148.33 + 3.33.130.190, a GoDaddy parking page that JS-redirects to `/lander` | `curl` body |
| **Live Microsoft 365 mail on .pro**: MX `spandesign-pro.mail.protection.outlook.com`, TXT `NETORGFT20810201.onmicrosoft.com`, SPF `include:secureserver.net` | `dig MX/TXT`. Must not be touched |
| spandesign.nl is also GoDaddy DNS, WordPress at 92.205.172.11, own M365 mail | `dig` |
| Fly app `spandesign-site`: IPv4 66.241.125.22 (shared), IPv6 2a09:8280:1::180:9645:0. No certificates yet | `flyctl ips list`, `flyctl certs list` |
| `NEXT_PUBLIC_SITE_URL` is set nowhere for production (not Dockerfile, fly.toml, or secrets), so prod falls back to the fly.dev default and stays `noindex` | `lib/seo.ts:25`, Dockerfile |
| `faq.test.ts` fails the build if the site targets a non-fly.dev host while `pricing.json` has `michael_confirmed: false` (#15) | test file |
| Rebrand not started: 0 commits since 24-09, no "PRO" in code or copy, hero unchanged since 01-09 | `git log`, grep |
| Lead alerts: SMS to Kaushik's number, email from buloop.com (spandesign domains not verified in Resend) | `.env.local` comments |
| No GA4, GTM or consent banner in the code (X-5 still backlog) | grep |
| Project pages carry spandesign.nl's text word for word (36 projects), and .nl stays live | `project-text.json`, #11 |

## Questions and answers

(filled in as the interview runs)

### Round 1 (19-10-2026)

**L-Q1. How much rebrand before go-live?** `Default: light rebrand first (name + titles + schema + new hero photo).`
**L-A1. OVERRIDDEN: go live as-is, rebrand after.** The site launches on spandesign.pro still saying
"SPANdesign" with today's hero photo. The PRO rebrand and Michael's new homepage photo become the next batch.

**L-Q2. Duplicate text with spandesign.nl (36 project pages, .nl stays live)?** `Default: launch now, rewrite later.`
**L-A2. Default taken.** Launch with today's text, open a known issue, rewrite project text in a follow-up batch.

**L-Q3. The unconfirmed price band (#15)?** `Default: hide price for launch.`
**L-A3. OVERRIDDEN: launch WITH the price.** Kaushik: "i approve it, if michael needs change he will tell me".
**CONFLICT FLAGGED** with CLAUDE.md principle 6 ("never print a price that Michael has not confirmed")
and the `faq.test.ts` gate. Raised back to Kaushik in round 2 before encoding (L-Q5).

**L-Q4. Is PRO the same company for name, address, KvK, phone, email?** `Default: same details for now.`
**L-A4. Default taken.** SPANdesign BV, Tilburg address, existing phone, info@spandesign.nl. Change only on Michael's word.

### Round 2 (19-10-2026)

**L-Q5. The price rule conflict (principle 6 + `faq.test.ts`).** `Default: Kaushik WhatsApps Michael for a dated yes.`
**L-A5. OVERRIDDEN: Kaushik's approval stands.** Encode it honestly, never by deleting the rule:
`pricing.json` records `approved_by: "Kaushik, on Michael's behalf", approved_on: 2026-10-19`, `michael_confirmed`
stays `false`, and the test accepts a NAMED, DATED approval as the alternative to Michael's own. #15 moves from
"blocks go-live" to "published on Kaushik's authority, awaiting Michael's word".

**L-Q6. Who clicks in GoDaddy?** `Default: Kaushik, in Michael's account (login or Delegate Access).`
**L-A6. Default taken.** Instructions are written for Kaushik, click by click, fifth-grade level.

**L-Q7. What does "turn on Google" mean?** `Default: Search Console only, no tracking, no banner.`
**L-A7. OVERRIDDEN: Search Console + Analytics (GA4).** GA4 needs a cookie consent banner before it may load
(principle 8). That banner is new build work and is in scope.

**L-Q8. Where do lead alerts go on launch day?** `Default: keep Kaushik until Michael is ready.`
**L-A8. Kaushik: alerts ALREADY go to Michael in production.** Pointer files (`project_state.md` "ALERT_PHONE_TO is
Kaushik's number") are stale, and that is a doc-rot fix owed by this batch. Verifying the live secrets over SSH was
refused by the permission guard (production read), so it is unverified by us. The launch-day test lead proves it.

### Round 3 (19-10-2026)

**L-Q9. Which Google account owns Search Console + GA4?** `Default: Michael's, Kaushik as admin, GA4 direct.`
**L-A9. OVERRIDDEN: launch WITHOUT Google accounts for now; move to backlog.** Search Console, GA4 and therefore the
consent banner leave this batch (supersedes L-A7). Backlog X-5 is updated, not duplicated. Whether the site is
OPEN to Google crawlers at launch is a separate question, asked as L-Q13.

**L-Q10. Extra launch switches?** `Default: none chosen by Kaushik.`
**L-A10. Delegated: "you choose, what would a smart business man avoid?"** Agent's pick, with the reason each earns its place:
- IN: retire the fly.dev preview (permanent redirect to spandesign.pro). Avoids Google seeing two copies of our own site.
- IN: rotate the Twilio auth token (#12). It was flagged as leaked, and that leak got the account suspended once
  already, which silently kills the lead alert, the thing the site's promise rests on.
- IN: restore operator access to the database (#13). Launch day is when you need a way in if leads break.
- IN: a written rollback: GoDaddy's current records for spandesign.pro saved before anything changes (rule 10).
- IN: measure the deploy image size before go-live (#10 said "watch at S-6").
- OUT, to backlog with Google: Bing Webmaster Tools (needs an account, same reason as L-A9).
- CONDITIONAL on L-A13: IndexNow ping (no account needed, only useful if the site is open to crawlers).

**L-Q11. Main address?** `Default: spandesign.pro, www forwards to it.`
**L-A11. Default taken.**

**L-Q12. Michael's go-live OK and timing?** `Default: WhatsApp 25-09 counts, ASAP.`
**L-A12. Default taken.** His "Perfect" on 25-09 is the go-live approval. Kaushik tells him on the day.

### Round 4 (19-10-2026)

**L-Q13. Without Google accounts, is spandesign.pro still OPEN to crawlers?** `Default: open (noindex off, robots allow, sitemap live).`
**L-A13. Default taken.** Google and AI assistants may find and list the site on their own. SEO score 69 → 100, as
Kaushik told Michael on WhatsApp. IndexNow (L-A10, conditional) is therefore IN.

## Interview closed

13 questions, 4 rounds. Plan written to [`slicing_plan.md`](slicing_plan.md), awaiting Kaushik's lock.

### Round 5 (19-10-2026, after L-1 ✅): a PageSpeed before/after for Michael, added to L-2

Source: Kaushik's [`test1.jpeg`](test1.jpeg), the PSI mobile comparison from the B4-5b growth report (24-09-2026:
old .nl 59/94/92/100, Agentic 0/2; new fly.dev 94/100/100/69, Agentic 2/3; the 69 is the deliberate `noindex`).
Ask, verbatim: "Can you add this test to the scope to give to micheal now? after we deployed all chanegs today?"

- **L-Q14. What does Michael receive?** `Default: fresh comparison only.` **L-A14. Default taken.** Not the full growth report.
- **L-Q15. When?** `Default: right after the L-2 deploy.` **L-A15. Default taken.** Part of L-2, same day as go-live.
- **L-Q16. Contents?** **L-A16: mobile scores + Agentic Browsing row + desktop scores.** No "then vs now" column.
- **L-Q17. Delivery and language?** `Default: image + WhatsApp text, Dutch.` **L-A17. OVERRIDDEN: English.** Kaushik sends it.
- **L-Q18. Run-to-run noise?** `Default: median of 3.` **L-A18. Default taken.** 3 runs per site per device, same hour.
- **L-Q19. A new-site score worse than 24-09?** `Default: show as measured.` **L-A19. Default taken.** Kaushik told first, with cause.
- **L-Q20. Layout with desktop?** `Default: mobile circles + one table.` **L-A20. Default taken.**
- **L-Q21. Versus L-3's "it is live" message?** `Default: one message.` **L-A21. Default taken.** Sent after L-2; L-3 keeps checks only.
- **L-Q22. Confirm the summary.** **L-A22. "Yes, lock it."** Agent defaults inside it: an Agentic cell PSI does not show
  reads "not shown by PageSpeed"; pages compared are the two home pages (`spandesign.nl/`, `spandesign.pro/`).
  Instrument rule (L45, L52, L54): both sites on the same PSI instrument, same hour, Mobile tab read from the visible report.
