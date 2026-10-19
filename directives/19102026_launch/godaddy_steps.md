# GoDaddy steps: point spandesign.pro at the new site (L-1)

> For Kaushik, in Michael's GoDaddy account. Written 19-10-2026.
> Rollback values: [`rollback_spandesign_pro_dns.md`](rollback_spandesign_pro_dns.md). Plan: [`slicing_plan.md`](slicing_plan.md) L-1.
> Menu names checked against GoDaddy's own help pages (sources at the bottom). GoDaddy changes its screens often.
> **If anything on your screen looks different from these steps, stop and send Claude a screenshot. Do not guess.**

## Before you start

- There are three parts. **Part A changes nothing anyone can see.** Part B is the real switch.
- Do Part A, then tell Claude "Part A done". Wait until Claude says "certificates ready" before Part B.
- Email for spandesign.pro is live (Microsoft 365). The rows in the "Never touch" list keep it working.
  You will only ever touch the rows named in these steps.
- Copy every value from this page. Do not type it by hand.

## Part A: save a copy, then add two check-records (nothing changes for visitors)

### A1. Open the DNS page

1. Go to godaddy.com and sign in to **Michael's** account.
2. Open **My Products**, then **Domains** (it may say **Domain Portfolio**).
3. Find **spandesign.pro**. Do NOT open spandesign.nl. Check the name twice.
4. Click the three dots next to spandesign.pro, then **Edit DNS**. (Or open the domain and click the **DNS** tab.)
5. You now see a list of records with the columns Type, Name, Data (or Value), TTL.

### A2. Save a copy of every record (the zone file)

1. On the DNS page, open the **Actions** menu (it may be called **More**, or three dots at the top of the list).
2. Click **Export Zone File**. A small text file downloads.
3. Tell Claude it is in your Downloads folder. Claude saves it next to this page.

This file is the full backup. If anything goes wrong later, it shows exactly how things were.

### A3. Add check-record 1 (for spandesign.pro)

1. Click **Add New Record** (it may just say **Add**).
2. **Type:** `CNAME`
3. **Name:** `_acme-challenge`
4. **Value:** `spandesign.pro.jpp8mzg.flydns.net`
5. **TTL:** leave the default.
6. Click **Save**.

### A4. Add check-record 2 (for www.spandesign.pro)

1. Click **Add New Record** again.
2. **Type:** `CNAME`
3. **Name:** `_acme-challenge.www`
4. **Value:** `www.spandesign.pro.jpp8mzg.flydns.net`
5. **TTL:** leave the default.
6. Click **Save**.

If GoDaddy adds the domain to the end of a value by itself, that is fine. If it says a record with that name
already exists, stop and tell Claude.

**Now tell Claude "Part A done".** Fly reads these two records and makes the security certificates. It can take
a few minutes up to an hour. Claude checks and tells you "certificates ready". Then do Part B.

## Part B: the switch (only after Claude says "certificates ready")

You change four things. Each one has its row in the table at the bottom, so you can put it back.

### B1. Change the main address (the first `A` row with Name `@`)

1. In the list, find the row with **Type `A`** and **Name `@`**. The value may say `15.197.148.33`, or just **Parked**.
2. Click **Edit** (the pencil) on that row.
3. Change **Value** to: `66.241.125.22`
4. Leave the TTL as it is. Click **Save**.

### B2. Delete the second parking address

1. If there is a second row with **Type `A`** and **Name `@`** (value `3.33.130.190`), click **Delete** (the bin) on it.
2. Confirm the delete.
3. If there is no second row, skip this. After this step there must be exactly **one** `A @` row, and it says `66.241.125.22`.

### B3. Add the new-style address (AAAA)

1. Click **Add New Record**.
2. **Type:** `AAAA`
3. **Name:** `@`
4. **Value:** `2a09:8280:1::180:9645:0`
5. **TTL:** leave the default. Click **Save**.

### B4. Point www at the new site

1. Find the row with **Type `CNAME`** and **Name `www`**. Today its value is `@`.
2. Click **Edit** on that row.
3. Change **Value** to: `jpp8mzg.spandesign-site.fly.dev`
4. Click **Save**.

### B5. Check that forwarding is off

1. On the same domain, find **Forwarding** (a tab or a section on the DNS page).
2. If there is a forward for `spandesign.pro` or `www.spandesign.pro`, tell Claude before you delete it.
3. If it says there is no forwarding, you are done.

**Tell Claude "Part B done".** Claude checks that the site opens on both addresses, that email records did not
change, and that Google is still told to stay away (that changes later, in L-2).

## Never touch these rows (email and Microsoft)

If a row is in this list, do not click Edit or Delete on it, even if it looks unused.

| Type | Name | Value starts with |
|---|---|---|
| MX | `@` | `spandesign-pro.mail.protection.outlook.com` |
| TXT | `@` | `v=spf1 include:secureserver.net` |
| TXT | `@` | `NETORGFT20810201.onmicrosoft.com` |
| TXT | `_dmarc` | `v=DMARC1` |
| CNAME | `autodiscover` | `autodiscover.outlook.com` |
| CNAME | `msoid` | `clientconfig.microsoftonline-p.net` |
| CNAME | `email` | `email.secureserver.net` |
| SRV | `_sip._tls` | `sipdir.online.lync.com` |
| SRV | `_sipfederationtls._tcp` | `sipfed.online.lync.com` |
| CNAME | `_domainconnect` | `_domainconnect.gd.domaincontrol.com` |
| CNAME | `lyncdiscover` | `webdir.online.lync.com` |
| CNAME | `sip` | `sipdir.online.lync.com` |
| NS | `@` | `ns49` / `ns50.domaincontrol.com` (GoDaddy usually locks these anyway) |

## Undo (puts the parking page back, within about 10 minutes)

| Step | What you changed | To undo it |
|---|---|---|
| B1 | `A @` value to `66.241.125.22` | Edit it back to `15.197.148.33` |
| B2 | Deleted `A @` `3.33.130.190` | Add New Record: Type `A`, Name `@`, Value `3.33.130.190` |
| B3 | Added `AAAA @` | Delete that row |
| B4 | `CNAME www` value to `jpp8mzg.spandesign-site.fly.dev` | Edit it back to `@` |
| A3, A4 | Two `_acme-challenge` rows | Harmless. Leave them: they let the certificates renew by themselves |

The email rows were never touched, so undo never needs them.

## What Claude checks afterwards (for the record)

- `flyctl certs list -a spandesign-site`: both hosts show as issued.
- `https://spandesign.pro` and `https://www.spandesign.pro` open the site with no certificate warning, at phone and
  desktop width, Dutch at `/` and English at `/en/`.
- The same `dig` loop as [`rollback_spandesign_pro_dns.md`](rollback_spandesign_pro_dns.md): every "never touch" row is identical.
- `https://spandesign.pro/robots.txt` still says `Disallow: /`. The site stays hidden until L-2.

## Sources

- GoDaddy, Export my domain's zone file records: https://www.godaddy.com/help/export-my-domains-zone-file-records-4166
- GoDaddy, Add a CNAME record: https://www.godaddy.com/help/add-a-cname-record-19236
- GoDaddy, Edit a CNAME record: https://www.godaddy.com/help/edit-a-cname-record-19237
- GoDaddy, Add or edit an A record: https://www.godaddy.com/help/add-or-edit-an-a-record-42545
- GoDaddy, Edit my domain forwarding: https://www.godaddy.com/help/edit-my-domain-forwarding-19978
- Fly values: `flyctl certs setup spandesign.pro` and `www.spandesign.pro`, run 19-10-2026.
