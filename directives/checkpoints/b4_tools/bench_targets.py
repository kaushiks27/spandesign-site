#!/usr/bin/env python3
"""B4-2: the exact inputs of the benchmark. Data only, no network calls.

ONE FILE SO SELECTION AND MEASUREMENT CANNOT DRIFT. The query set that picks the
competitors and the domain list that gets measured both come from here, the way
`p1_tools/targets.py` did it for the audit (B3-L8). If a later slice re-runs the
benchmark, it re-runs it over this, not over a list retyped into a second script.

WHY THE QUERY SET IS READ FROM B4-1 AND NOT RETYPED. `keyword_research.json`
carries `target_query_set`, re-derived from measured demand on 22-09-2026. Copying
those 22 strings into this file would create a second copy of one fact, which is
the duplicated-state bug (CLAUDE.md principle 15c) and the one L4 already cost us.
So this module READS them and asserts what it expected to find.

WHY DUTCH ONLY, AND WHY THAT IS NOT US FILTERING. `serp_competitors` is a Labs
endpoint, and Labs holds no English keyword database for the Netherlands (L38:
asking for one returns `40501 Invalid Field: 'language_code'`, which the harvester
once cached as "no demand"). The 8 English terms are therefore UNASKABLE here, not
unwanted. That is a property of the instrument and the report says so.
"""
from __future__ import annotations

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
KEYWORD_JSON = REPO / "directives" / "22092026_2pager" / "keyword_research.json"

SLICE = "B4-2"
PULL_DATE = "22-09-2026"

LOCATION_NAME = "Netherlands"
LANGUAGE_CODE = "nl"

# B4-Q42: how deep each crawl goes. Printed beside every crawl-derived cell,
# because "onpage_score over the first 50 pages" and "onpage_score" are different
# claims and only the first one is true (L1).
MAX_CRAWL_PAGES = 50

# Our own domains, excluded from the competitor list for the only defensible
# reason: you cannot be your own competitor. Nothing else is excluded by us.
OURS = {"spandesign.nl", "www.spandesign.nl", "spandesign.pro", "www.spandesign.pro",
        "spandesign-site.fly.dev"}


def dutch_query_set() -> list[dict]:
    """The 22 Dutch terms B4-1 re-derived, read from its own record.

    Returns the head terms and the sector terms together, unfiltered. B4-L4 puts
    the choice of competitor in the SERP's hands; dropping the price terms or the
    consumer-leaning ones here would quietly move it back into ours.
    """
    data = json.loads(KEYWORD_JSON.read_text())
    tqs = data["target_query_set"]
    terms = list(tqs["nl_head"]) + list(tqs["nl_sector"])
    if not terms:
        raise RuntimeError(f"{KEYWORD_JSON} carries an empty Dutch target query set")
    for t in terms:
        if t.get("market") != "nl-NL":
            raise RuntimeError(f"non-Dutch term in the Dutch set: {t}")
    return terms


def english_query_set() -> list[dict]:
    """The 8 English terms. Reported as unaskable here, never silently dropped."""
    return list(json.loads(KEYWORD_JSON.read_text())["target_query_set"]["en"])


# The two sites of ours that go in the table (B4-Q41).
#
# `crawlable` records WHY a crawl needs help, not whether it is allowed. The Fly
# preview serves `Disallow: /` on purpose (it must never be indexed before
# go-live), and the DataForSEO crawler obeys robots.txt, so a crawl of it returns
# an empty result that reads exactly like an API fault. `custom_robots_txt`
# overrides that for our own host, which we own and are entitled to crawl.
#
# `backlinks_comparable` is False for the Fly host because a `*.fly.dev`
# subdomain inherits nothing and earns nothing. Printing its referring-domain
# count next to a competitor's would be a real number in a column where it means
# nothing, so the row says "not comparable" instead.
OUR_SITES = [
    {
        "key": "spandesign_nl",
        "label": "spandesign.nl (the site he has today)",
        "domain": "spandesign.nl",
        "target": "https://spandesign.nl/",
        "custom_robots_txt": None,
        "backlinks_comparable": True,
        "note": "live WordPress, 25 years old, robots.txt allows all",
    },
    {
        "key": "spandesign_new",
        "label": "spandesign-site.fly.dev (the new site, preview)",
        "domain": "spandesign-site.fly.dev",
        "target": "https://spandesign-site.fly.dev/",
        # Our own host, noindex by design. Crawled under an override we are
        # entitled to grant, and the report states the override was used.
        "custom_robots_txt": "User-agent: *\nAllow: /\n",
        "backlinks_comparable": False,
        "note": "preview host, noindex + Disallow: / by design; crawled with custom_robots_txt",
    },
]


def summary() -> str:
    nl = dutch_query_set()
    en = english_query_set()
    vols = [t["volume"] for t in nl if t.get("volume")]
    return (
        f"B4-2 inputs, pulled {PULL_DATE}\n"
        f"  Dutch terms driving the pick : {len(nl)} "
        f"(head {len([t for t in nl if not t['sectors']])}, "
        f"sector {len([t for t in nl if t['sectors']])}), "
        f"combined volume {sum(vols):,}/mo\n"
        f"  English terms                : {len(en)}, not askable of Labs in NL (L38)\n"
        f"  Locale                       : {LOCATION_NAME} / {LANGUAGE_CODE}\n"
        f"  Crawl depth                  : {MAX_CRAWL_PAGES} pages per domain\n"
        f"  Our rows                     : {', '.join(s['domain'] for s in OUR_SITES)}"
    )


if __name__ == "__main__":
    print(summary())
    print("\n  the 22 Dutch terms, in the order they will be sent:")
    for t in dutch_query_set():
        sec = ",".join(t["sectors"]) or "-"
        print(f"    {t['keyword']:<38} {str(t['volume']):>6}/mo   {sec}")
