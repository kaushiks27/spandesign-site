# Rollback: spandesign.pro DNS before go-live

> Captured 19-10-2026 by `dig` from this laptop (L-0), BEFORE any change. DNS host: GoDaddy (`ns49`/`ns50.domaincontrol.com`).
> SOA serial `2026060800`. Apex A TTL 600 s, so a rollback takes effect within about 10 minutes.
> `dig` cannot list a whole zone. **First step of L-1 is GoDaddy's own "Export zone file"**, saved next to this file,
> which is the complete truth. This table is the cross-check.

## What L-1 changes (and how to put it back)

| Name | Type | Value today | L-1 sets it to |
|---|---|---|---|
| `spandesign.pro` (`@`) | A | `15.197.148.33` | `66.241.125.22` (Fly) |
| `spandesign.pro` (`@`) | A | `3.33.130.190` | deleted |
| `spandesign.pro` (`@`) | AAAA | none | `2a09:8280:1::180:9645:0` (Fly) |
| `www` | CNAME | `spandesign.pro.` (`@`) | `spandesign-site.fly.dev.` |

**Undo:** set `@` back to the two A records above, delete the AAAA, set `www` back to CNAME `@`. That restores
GoDaddy's parking page, which is all the domain served before.

## What L-1 must NEVER touch (live Microsoft 365 mail and identity)

| Name | Type | Value |
|---|---|---|
| `@` | MX | `0 spandesign-pro.mail.protection.outlook.com.` |
| `@` | TXT | `v=spf1 include:secureserver.net -all` |
| `@` | TXT | `NETORGFT20810201.onmicrosoft.com` (Microsoft domain proof) |
| `_dmarc` | TXT | `v=DMARC1; p=quarantine; adkim=r; aspf=r; rua=mailto:dmarc_rua@onsecureserver.net;` |
| `autodiscover` | CNAME | `autodiscover.outlook.com.` |
| `msoid` | CNAME | `clientconfig.microsoftonline-p.net.` |
| `email` | CNAME | `email.secureserver.net.` |
| `_sip._tls` | SRV | `100 1 443 sipdir.online.lync.com.` |
| `_sipfederationtls._tcp` | SRV | `100 1 5061 sipfed.online.lync.com.` |
| `_domainconnect` | CNAME | `_domainconnect.gd.domaincontrol.com.` (GoDaddy internal) |
| `lyncdiscover` | CNAME | `webdir.online.lync.com.` (added 19-10-2026 at L-1, found in the zone export) |
| `sip` | CNAME | `sipdir.online.lync.com.` (added 19-10-2026 at L-1, found in the zone export) |

**Correction 19-10-2026 (L-1):** `lyncdiscover` and `sip` were listed here as absent and are NOT; GoDaddy's zone
export ([`backup/spandesign.pro.txt`](backup/spandesign.pro.txt)) shows both, and `dig` confirms them now. Still checked and absent: `selector1/2._domainkey`, `enterpriseregistration`, `enterpriseenrollment`,
`mail`, `ftp`, `_autodiscover._tcp`.

**Post-change check (L-1 Verify):** re-run the same `dig` loop and diff against this table. Every row in the
"never touch" table must be byte-identical.
