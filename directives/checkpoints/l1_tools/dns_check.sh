#!/usr/bin/env bash
# L-1 DNS check for spandesign.pro. Read-only. Asks GoDaddy's own nameserver, so the answer is fresh, not cached.
# Part 1: every "never touch" row from rollback_spandesign_pro_dns.md must be byte-identical. Exit 1 if not.
# Part 2: prints the rows L-1 changes, and the two _acme-challenge records, for the eye.
set -u
NS=ns49.domaincontrol.com
q() { dig +short @"$NS" "$1" "$2" | sort | tr '\n' ' ' | sed 's/ $//'; }
fail=0
check() { # name type expected
  got=$(q "$1" "$2")
  if [ "$got" = "$3" ]; then echo "ok    $2 $1"; else echo "DIFF  $2 $1: expected [$3] got [$got]"; fail=1; fi
}
echo "== never touch"
check spandesign.pro MX '0 spandesign-pro.mail.protection.outlook.com.'
check spandesign.pro TXT '"NETORGFT20810201.onmicrosoft.com" "v=spf1 include:secureserver.net -all"'
check _dmarc.spandesign.pro TXT '"v=DMARC1; p=quarantine; adkim=r; aspf=r; rua=mailto:dmarc_rua@onsecureserver.net;"'
check autodiscover.spandesign.pro CNAME 'autodiscover.outlook.com.'
check msoid.spandesign.pro CNAME 'clientconfig.microsoftonline-p.net.'
check email.spandesign.pro CNAME 'email.secureserver.net.'
check _sip._tls.spandesign.pro SRV '100 1 443 sipdir.online.lync.com.'
check _sipfederationtls._tcp.spandesign.pro SRV '100 1 5061 sipfed.online.lync.com.'
check _domainconnect.spandesign.pro CNAME '_domainconnect.gd.domaincontrol.com.'
check lyncdiscover.spandesign.pro CNAME 'webdir.online.lync.com.'
check sip.spandesign.pro CNAME 'sipdir.online.lync.com.'
check spandesign.pro NS 'ns49.domaincontrol.com. ns50.domaincontrol.com.'
echo "== L-1 rows (target: A 66.241.125.22 · AAAA 2a09:8280:1::180:9645:0 · www CNAME jpp8mzg.spandesign-site.fly.dev.)"
for r in "spandesign.pro A" "spandesign.pro AAAA" "www.spandesign.pro CNAME" \
         "_acme-challenge.spandesign.pro CNAME" "_acme-challenge.www.spandesign.pro CNAME"; do
  set -- $r; echo "      $2 $1: [$(q "$1" "$2")]"
done
exit $fail
