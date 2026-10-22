# Decisions Log — spandesign-site

> Intent-locks and Q&A answers, newest first, under dated headings. Batch-specific interviews live in `directives/DDMMYYYY_<feature>/decisions_log_<batch>.md` — for the website that is [`01092026_spandesign_site/decisions_log_b2_website.md`](01092026_spandesign_site/decisions_log_b2_website.md) (the 16 questions behind L1–L16). This file holds session intent-locks and cross-cutting decisions. When it crosses 300 lines, move the older tranche to `decisions_log_part_2.md` and link it from this header. **Splits:** batch 4 (22-09 to 24-09-2026) is in [`decisions_log_part_2.md`](decisions_log_part_2.md), batch 3 in [`decisions_log_part_3.md`](decisions_log_part_3.md), the website build in [`decisions_log_part_4.md`](decisions_log_part_4.md) (renumbered 19-10-2026). This file is the launch batch onward.

<!-- Newest entries go directly below this line -->

## 22-10-2026 — W-1 company details: intent locked

Source: Michael's WhatsApp 22-10-2026 2:40 PM ([`22102026_web_changes/image.png`](22102026_web_changes/image.png), not
committed) and Kaushik's notes ([`22102026_web_changes/changes.md`](22102026_web_changes/changes.md)). Plan:
[`22102026_web_changes/slicing_plan.md`](22102026_web_changes/slicing_plan.md). Supersedes L-A4 ("same details for now").

- **W-Q1 Email.** Michael never answered "email is michael@spandesign.pro?" in WhatsApp. **W-A1:** Kaushik: "Already
  confirmed" (22-10-2026). Source of the address is Kaushik's dated confirmation.
- **W-Q2 Name. W-A2:** legal name "SPANdesign PRO BV" (contact block, footer, privacy, JSON-LD legalName, llms.txt).
  Brand, logo, headings stay "SPANdesign" until R-1.
- **W-Q3 City. W-A3:** Tilburg → Laren only where it means "where the company is" (footer, titles, meta, llms.txt).
  Project cities, the old Tilburg office project and the Wuijts showroom line stay.
- **W-Q4 Phone. W-A4:** landline 013 52 11 087 removed. NL "06 41 07 23 76", EN "+31 6 41 07 23 76", link +31641072376.
- **W-Q5 Alerts.** Audit 22-10: local `.env.local` emails kaushiksm7@gmail.com + michael@spandesign.nl, SMS list
  +917338933122 + +31641072376, `ALERT_CHANNEL=off`. Live values not read (guard refused the production read).
  **W-A5 (Kaushik approved the proposal):** email alerts to Kaushik + michael@spandesign.pro, .nl dropped, by
  overwriting `ALERT_EMAIL_TO` on Fly at deploy; SMS list unchanged (Michael's number already on it), SMS stays off (X-9).
  One test lead proves the new inbox.
- **W-Q6 PDFs. W-A6:** all 16 downloads untouched (5 carry old details, incl. the terms), nothing said to Michael.
- **W-Q7 Scope. W-A7:** company details only. Pictures and polish wait for Michael's list; inbox/dashboard is X-1.
- **Lock:** "Intent locked", with deploy + IndexNow + Search Console re-index after Kaushik's localhost check.
- **W-A8 (Kaushik, mid-build, 22-10-2026):** "you build it and self verify and also auto deploy and notify me when deploy
  is completed... since this is a simple change". Step 4 becomes self-verified; deploy without a localhost gate.

## 19-10-2026 — Launch batch, L-0 pre-flight: intent locked

Plan [`19102026_launch/slicing_plan.md`](19102026_launch/slicing_plan.md) LOCKED by Kaushik ("Kaushik locks the plan, then run Step 0 on L-0").

**Slice:** restore the operator route into the production database (#13, and with it the leaked first password from #7
stops being the cluster's operator password), measure the deploy image (#10), save the spandesign.pro DNS rollback.
**Not built:** Twilio rotation, no app code, no DNS change, nothing a visitor sees.
**Visible end-state:** `flyctl postgres connect` answers `select current_user` with `postgres`; image size printed;
`19102026_launch/rollback_spandesign_pro_dns.md` on disk.

Probe that shaped the round (19-10-2026): the leaked Twilio auth token is shared, digest `fd18ac7f264904c1`, by **four
live Fly apps** (spandesign-site, dental-voice-ops-api, ud-dialer, aura-hq) and **five local env files**. A first
recursive grep reported zero files and was wrong (it missed `app/.env.local`, the control); the per-file search found
them. Twilio's own spec (`twilio-oai`, accounts v1) has `POST /AuthTokens/Secondary` + `POST /AuthTokens/Promote`, so a
zero-downtime rotation exists.

- **L0-Q1. Twilio key scope?** `Default: rotate everywhere with secondary-then-promote.` **L0-A1. OVERRIDDEN: skip for now.**
  Logged as a BuLoop-wide backlog item (it touches three other clients' apps). Launch carries the risk that caused the
  September suspension, accepted by Kaushik.
- **L0-Q2. Verify the other apps before retiring the old key?** **L0-A2. Moot** (answered "health check is enough", no rotation).
- **L0-Q3. Restart the database now (~1 min offline, site not public)?** `Default: yes.` **L0-A3. Default taken.**

## 19-10-2026 — Launch batch, L-1: spandesign.pro answers, still hidden: intent locked

**Slice.** `spandesign.pro` and `www.spandesign.pro` serve today's site over https with valid Fly certificates.
Still `noindex` + robots `Disallow: /` (the build still says fly.dev). Kaushik makes the GoDaddy edits from
`19102026_launch/godaddy_steps.md`, click by click, rollback on the same page.
**Not built:** no deploy, no redirect, no address change, no crawler opening (all L-2). No code.
**Visible end-state:** both certificates `Ready`; both hosts show the site at 375px and desktop, NL and EN; MX, TXT,
DMARC, autodiscover and SRV byte-identical to [`rollback_spandesign_pro_dns.md`](19102026_launch/rollback_spandesign_pro_dns.md).

Probe (19-10-2026): no certificates on `spandesign-site`; IPv4 `66.241.125.22` shared, IPv6 `2a09:8280:1::180:9645:0`
dedicated; **no CAA record** on spandesign.pro, so nothing blocks Let's Encrypt; A/MX/TXT match the rollback, SOA
serial unchanged `2026060800`; fly.dev robots `Disallow: /`.

- **L1-Q1. Production actions, named per L56:** `flyctl certs add spandesign.pro` and `www.spandesign.pro` on
  `spandesign-site` (undo: `flyctl certs remove`), plus read-only `certs show/check`, `dig`, `curl`. No deploy, no
  secret, no restart, no shell. `Default: approve all.` **L1-A1. Default taken ("Approve all").**
- **L1-Q2 (not asked, agent default, stated in chat).** Validate the certificates BEFORE the switch via two
  `_acme-challenge` CNAMEs, so spandesign.pro never serves a certificate error. Costs two extra GoDaddy rows.
- **L1-Q3 (not asked, agent default).** Kaushik clicks in GoDaddy when it suits him; live verification follows.

## 19-10-2026 — Launch batch, L-2: the go-live build: intent locked

**Slice.** One deploy that makes spandesign.pro the live, indexable site: `NEXT_PUBLIC_SITE_URL=https://spandesign.pro`
as a build argument, price published on Kaushik's dated approval (#15 test widened, never deleted), www and fly.dev
308 to spandesign.pro with the path kept, IndexNow key file, `ADMIN_BASE_URL` secret to spandesign.pro. Then one
test lead, then the PageSpeed before/after PNG (.nl vs .pro, mobile + desktop, median of 3) and one English WhatsApp text.
**Not built:** rebrand (R-1), IndexNow ping (L-3), Google accounts (X-5), Twilio (X-8), the www CNAME edit (#25).
**Visible end-state:** spandesign.pro open to crawlers, canonical/hreflang/sitemap on .pro, fly.dev and www redirect in
one hop, test lead alert delivered, PNG + text approved by Kaushik.

Probe (19-10-2026): live v13 (22-09, image `deployment-01M34S3Z6JXD23C2S18VN9G9NA`) is the rollback; both certs
Issued; no host redirect or IndexNow file in code; `faq.test.ts` blocks a non-fly.dev build while
`michael_confirmed` is false; `image.png` / `image copy.png` in the launch folder are #25 (GoDaddy refuses an Add).

- **L2-Q1. Production actions, named per L56:** set `ADMIN_BASE_URL` (one restart), deploy the go-live build, a
  read-only shell to read the test lead's alert result, redeploy v13 if anything breaks. **L2-A1. "Approve all".**
- **L2-Q2. Test lead:** one quiz entry on spandesign.pro/contact named "TEST L-2 Kaushik, please ignore", real SMS +
  email to Michael, then marked cold with note "test". **L2-A2. "Send it, labelled TEST".**
- Agent defaults (stated, not asked): deploy today (LD9); 308 path-preserving redirects on every path including
  `/api` and `/admin`; PSI via `b4_5b_tools/psi_shot.py`, 12 runs in one hour.
- **Finding (test lead id 3, 13:30 UTC):** email `sent` (Resend) to both recipients; SMS to Kaushik `queued`; SMS to
  Michael's +31 number **failed, Twilio 400 (21408)**: SMS to the Netherlands is not enabled in the Twilio account's
  geo permissions. Michael has never received an SMS alert. Lead marked cold, note "test".
- **L2-A3 (Kaushik, unprompted, 19-10-2026): "turn off sms feature for now and add that to backlog. just email is fine."**
  Done: Fly secret `ALERT_CHANNEL=off` (one restart, site 200), local `.env.local` the same. Backlog X-9.
- **Verify 19-10-2026:** Kaushik "apprved" (walkthrough + image + text). Asked for a 50-word version for Michael;
  written, humanizer rules applied, saved to `19102026_launch/whatsapp_golive_michael.md`.
- **19-10-2026 ~13:56 UTC, Kaushik: "root cause for spandesign pro not on Google, ASAP".** Root cause logged as known issue #27 (no discovery path, crawlable < 1 h). IndexNow ping brought forward from L-3 (HTTP 202, 106 urls, 13:57 UTC). Search Console needs Kaushik's Google login + a GoDaddy TXT row: reopens X-5 / L-A9.
- **19-10-2026 ~14:30 UTC:** Kaushik set up Search Console himself (domain property verified, sitemap submitted, indexing requested). This takes the Search Console part of X-5 out of the backlog; GA4, the consent banner and Bing stay in X-5.
