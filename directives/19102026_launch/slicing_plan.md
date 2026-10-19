# Slicing plan, batch 5: go live on spandesign.pro (`19102026_launch`)

> **Gate 1 output, 19-10-2026. LOCKED by Kaushik 19-10-2026** ("Kaushik locks the plan, then run Step 0 on L-0").
> Directive: [`19102026_launch.md`](19102026_launch.md) · Decisions: [`decisions_log_launch.md`](decisions_log_launch.md)
> Source of the domain change: [`../25092026_span_rebrand_web/image.png`](../25092026_span_rebrand_web/image.png) (WhatsApp, 25-09-2026)
> **Supersedes website slice S-6** (DNS of spandesign.nl, 301s, WordPress retired). spandesign.nl is not touched.
> Rule: one slice per session. Kaushik verifies every slice. No code before Step 0 of that slice.
> **Legend:** ⏳ PENDING · 🟡 IN PROGRESS · ✅ DONE · ❌ BLOCKED · 🗄️ BACKLOG

## What this is, in plain words

Michael has two domains selling the same thing. spandesign.nl stays exactly as it is. spandesign.pro becomes the
home for big projects, and the site we built goes there. This batch puts it live on spandesign.pro, opens it to
Google and AI assistants, and closes the safety gaps that were marked "fix before go-live". It does NOT rebrand the
site to "SPANdesign PRO", change the homepage photo, rewrite copy, or set up any Google account. Those come next.

## Roadmap tracker

| # | Slice | Source | Status | Gate / Evidence |
|---|---|---|---|---|
| L-0 | Pre-flight: restore database access, measure the image, save the rollback (Twilio moved to X-8 by L0-A1) | L-A10 | ✅ | Commit `73f7474`. #13 fixed (operator login fails → `ok`, fingerprint `932c49c7` → `8553391e`), #7 retired, #10 152.7 MB, [`rollback_spandesign_pro_dns.md`](rollback_spandesign_pro_dns.md). Verified by Kaushik 19-10-2026 |
| L-1 | Point spandesign.pro at the site: Fly certificates + Kaushik's GoDaddy steps. Site still hidden from Google | L-A6, L-A11 | ✅ | Commit `c33f528`. Both certs Issued (Let's Encrypt, to 17-01-2027); A/AAAA on Fly; 12/12 mail rows identical (`dns_check.sh`); both hosts 200 NL+EN, true-375 no overflow; still `noindex`. www CNAME edit not yet published (#25). Verified by Kaushik 19-10-2026 |
| L-2 | The go-live build: address, price approval, redirects, crawlers open. Deploy. Then the PageSpeed before/after + one go-live message for Michael | L-A3, L-A5, L-A10, L-A13, L-A14 to L-A22 | ✅ | Commit `9101107`. Live 19-10-2026: robots Allow, canonical/sitemap .pro, www + fly.dev 308 one hop, price on dated approval, 75/75 tests in the Docker build, PSI .pro mobile 94/100/100/100 Agentic 3/3 (`pagespeed_19102026.png`). Test lead: email ok, SMS to Michael failed → SMS off (X-9). Verified by Kaushik 19-10-2026 |
| L-3 | Day-after: IndexNow ping, live checks, pointer sync (Michael's message moved to L-2 by L-A21) | L-A10 | ⏳ | |
| R-1 | SPANdesign PRO rebrand + new homepage photo (Michael's ask, 25-09) | L-A1 | 🗄️ | own Gate 1, next batch |
| R-2 | Rewrite the 36 project texts so .pro is not a copy of .nl | L-A2 | 🗄️ | new known issue |
| X-5 | Search Console + GA4 + consent banner + Bing Webmaster Tools | L-A9 | 🗄️ | widened, not duplicated |
| X-8 | Rotate the leaked Twilio auth token BuLoop-wide: 4 Fly apps (spandesign-site, dental-voice-ops-api, ud-dialer, aura-hq) + 5 local env files. Secondary-then-promote, zero downtime | L0-A1 | 🗄️ | skipped by Kaushik 19-10-2026; the risk that caused September's suspension stays live |
| X-9 | SMS lead alerts off (L2-A3). Restore: Twilio geo permission for NL (21408), test, `ALERT_CHANNEL=sms` | L2-A3 | 🗄️ | email alerts live; test lead id 3 proved the SMS failure |

## Order logic (three axes)

- **Hard dependency.** The fly.dev → spandesign.pro redirect in L-2 takes the site DOWN if it ships before
  spandesign.pro answers with a valid certificate. So DNS and certificates (L-1) come before the go-live build (L-2).
  L-1 is safe on its own: the site's address setting still says fly.dev, so it stays `noindex` on the new domain too.
- **Structural surprise.** GoDaddy is the one part we cannot see or undo by ourselves, and it holds live Microsoft
  365 mail. It gets its own slice with a saved rollback, so a mistake costs one slice, not the launch.
- **User impact.** L-0 changes nothing a buyer sees but protects the lead alert, which is the site's whole promise.
  It is cheap and goes first so launch day never waits on it.

## Slice details

### L-0 — Pre-flight safety

**Goals:** Rotate the Twilio auth token (#12) and update the Fly secret, never printing either. Set a new
`OPERATOR_PASSWORD` on `spandesign-site-db` and `ALTER ROLE postgres` to match (#13). Measure the deploy image (#10).
Save GoDaddy's current spandesign.pro records into this folder as the rollback (already captured below).
**Verify:** a real test SMS delivered on the new token; `flyctl postgres connect` opens a prompt; image size printed.
**Depends on:** nothing. Kaushik approves each secret change (rule 10: know the rotation before running it).

### L-1 — spandesign.pro answers, still hidden

**Goals:** `flyctl certs add spandesign.pro` and `www.spandesign.pro`. Write `godaddy_steps.md`: fifth-grade,
click by click, for Kaushik in Michael's account. Delete the two parked A records, add A `66.241.125.22`, AAAA
`2a09:8280:1::180:9645:0`, CNAME `www` → `spandesign-site.fly.dev`, switch off any GoDaddy forwarding. **Never touch
MX, TXT, SPF, autodiscover.** Rollback steps on the same page.
**Verify:** both certificates "Ready"; `https://spandesign.pro` and `www` show the site at 375px and desktop, NL and
EN; MX/TXT byte-identical to the rollback; robots still `Disallow: /`.
**Depends on:** L-0's rollback saved.

### L-2 — The go-live build

**Goals:** `NEXT_PUBLIC_SITE_URL=https://spandesign.pro` as a build argument (Dockerfile + `fly.toml`). Price:
`pricing.json` records Kaushik's dated approval on Michael's behalf, `michael_confirmed` stays false, the test
accepts a named, dated approval rather than being deleted. Host redirects: `www` and `fly.dev` → `spandesign.pro`,
permanent, path kept. `ADMIN_BASE_URL` → spandesign.pro. IndexNow key file. `pnpm verify` green. Deploy. **Added 19-10-2026 (L-A14 to
L-A22):** after the deploy, PageSpeed on `spandesign.nl/` and `spandesign.pro/`, mobile + desktop, median of 3 runs each
in one hour; one PNG (mobile circles for both sites, then one table: 4 scores + Agentic Browsing, Mobile and Desktop
rows); numbers as measured, Kaushik told first if any is worse than 24-09; one English WhatsApp text: live, the
before/after, next is R-1. Kaushik sends it.
**Verify:** live robots allows crawlers, sitemap lists every page, canonical + hreflang read .pro, no `noindex`,
Lighthouse mobile SEO 100, fly.dev and www redirect in one hop, quiz test lead reaches Michael. Both languages.
The PNG's every number matches its PSI run (median shown); Kaushik approves image + text before sending.
**Depends on:** L-1 ✅.

### L-3 — Day after

**Goals:** Send the IndexNow ping. Re-check certificates, uptime, redirects, robots. Sync pointer files (S-6
superseded, X-7 resolved, #15 and alert-recipient notes corrected, new duplicate-content issue). (The message to Michael
moved to L-2, L-A21.)
**Verify:** IndexNow returns 200/202; all checks green; pointer files agree with each other.
**Depends on:** L-2 ✅, ideally 24 hours later.

## Rollback snapshot (spandesign.pro, probed 19-10-2026)

| Record | Value | Change? |
|---|---|---|
| NS | ns49 / ns50.domaincontrol.com | no |
| A (apex) | 15.197.148.33, 3.33.130.190 (GoDaddy parking, JS redirect to `/lander`) | **replaced** |
| www | resolves to the same parking IPs | **replaced** |
| MX | `0 spandesign-pro.mail.protection.outlook.com` | **never** |
| TXT | `NETORGFT20810201.onmicrosoft.com`, `v=spf1 include:secureserver.net -all` | **never** |

## Locked defaults

| # | Default | From |
|---|---|---|
| LD1 | Site launches as-is: "SPANdesign" name, today's hero photo. Rebrand is R-1 | L-A1 |
| LD2 | Duplicate text with .nl accepted at launch, logged, rewritten in R-2 | L-A2 |
| LD3 | Price published on Kaushik's dated approval; rule kept, test widened, never deleted | L-A3, L-A5 |
| LD4 | Company details stay SPANdesign BV, Tilburg, info@spandesign.nl | L-A4 |
| LD5 | Kaushik clicks in GoDaddy, inside Michael's account | L-A6 |
| LD6 | No Google or Bing accounts, no GA4, no consent banner in this batch (X-5) | L-A9 |
| LD7 | Site OPEN to crawlers at launch | L-A13 |
| LD8 | spandesign.pro is the main address; www and fly.dev forward to it | L-A10, L-A11 |
| LD9 | Michael's 25-09 "Perfect" is the go-live OK; launch ASAP | L-A12 |
| LD10 | Lead alerts already reach Michael in production; L-2's test lead proves it | L-A8 |
| LD11 | spandesign.nl, its DNS and its mail are never touched | WhatsApp 25-09 |

## Decision → slice coverage

| Decision | Slice |
|---|---|
| L-A1 rebrand after | R-1 |
| L-A2 duplicates | R-2, issue logged in L-3 |
| L-A3 / L-A5 price | L-2 |
| L-A4 company details | unchanged, no slice |
| L-A6 GoDaddy by Kaushik | L-1 |
| L-A7 / L-A9 Google accounts | X-5 |
| L-A8 alerts | L-2 (test lead), L-3 (doc fix) |
| L-A10 extras | L-0 (#12, #13, #10, rollback), L-2 (redirects, IndexNow file), L-3 (ping) |
| L-A11 main address | L-1, L-2 |
| L-A12 timing | L-2 (message to Michael, moved by L-A21) |
| L-A14 to L-A22 PageSpeed before/after for Michael | L-2 |
| L-A13 open to crawlers | L-2 |
