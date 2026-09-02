#!/usr/bin/env python3
"""S-5: follow every one of the 49 old WordPress urls to its end state.

Prints the FULL redirect chain per url. A url that 301s to another 301 and then
lands on a 200 would look fine in a summary that only reported the final status,
and a chain is exactly the migration bug this slice exists to avoid, so the hop
count is the number this tool is actually for (lesson L17: a summary may not
assert something it did not test).

Paths are absolute (Execution Speed rule 2). Run from anywhere:
    python3 directives/checkpoints/s5_tools/legacy_urls.py [base_url]
"""
import collections
import glob
import json
import os
import sys
import urllib.error
import urllib.request

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
SITE_TEXT = os.path.join(REPO, "directives", "01092026_spandesign_site", "site_text")
BASE = sys.argv[1].rstrip("/") if len(sys.argv) > 1 else "http://localhost:3000"


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


opener = urllib.request.build_opener(NoRedirect)


def fetch(path):
    req = urllib.request.Request(BASE + path, method="GET", headers={"User-Agent": "s5-verify"})
    try:
        response = opener.open(req, timeout=30)
        return response.status, response.headers.get("Location")
    except urllib.error.HTTPError as exc:
        return exc.code, exc.headers.get("Location")


def main():
    old = []
    for path in sorted(glob.glob(os.path.join(SITE_TEXT, "*.json"))):
        with open(path, encoding="utf-8") as handle:
            old.append(json.load(handle)["url"].replace("https://spandesign.nl", ""))
    if not old:
        sys.exit(f"no source urls found under {SITE_TEXT}")

    rows, failures = [], []
    for url in old:
        chain, current, seen = [], url, set()
        while True:
            if current in seen or len(chain) > 5:
                chain.append((current, "LOOP", None))
                break
            seen.add(current)
            status, location = fetch(current)
            chain.append((current, status, location))
            if status in (301, 302, 307, 308) and location:
                current = location if location.startswith("/") else location.replace(BASE, "")
                continue
            break
        rows.append((url, len(chain) - 1, chain[-1][1], chain))
        if chain[-1][1] != 200:
            failures.append((url, chain))

    print(f"base: {BASE}")
    print(f"checked {len(rows)} old urls\n")
    tally = collections.Counter((hops, status) for _, hops, status, _ in rows)
    for (hops, status), count in sorted(tally.items()):
        print(f"  {count:>3} urls: {hops} redirect hop(s) -> final {status}")

    print("\nthe three with no equal on the new site:")
    for url, _, _, chain in rows:
        if url in ("/producten/", "/particulieren/", "/spanplafond-voor-bedrijfsruimtes/"):
            print("  " + " -> ".join(f"{step[0]} [{step[1]}]" for step in chain))

    if failures:
        print(f"\nFAILURES ({len(failures)}):")
        for url, chain in failures:
            print("  " + " -> ".join(f"{step[0]} [{step[1]}]" for step in chain))
        sys.exit(1)

    chained = [r for r in rows if r[1] > 1]
    if chained:
        print(f"\nWARNING: {len(chained)} url(s) redirect more than once:")
        for url, hops, _, chain in chained:
            print(f"  {hops} hops: " + " -> ".join(f"{s[0]} [{s[1]}]" for s in chain))
        sys.exit(1)

    print(f"\nALL {len(rows)} OLD URLS RESOLVE 200, NO CHAINS.")


if __name__ == "__main__":
    main()
