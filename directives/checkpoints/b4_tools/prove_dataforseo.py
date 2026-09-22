#!/usr/bin/env python3
"""B4-0: prove all four DataForSEO families with real calls returning real data.

THE BAR (B4-L24). A family is proven when a live call comes back with result rows
carrying the field we actually need, not when it returns a 200. `dfs_client.unwrap`
enforces that, so nothing here has a success path reachable by an empty answer.

WHY THESE TARGETS. The keywords are the Dutch terms the site is built to win
(CLAUDE.md core job 4). The crawl and backlinks targets are **spandesign.nl**, the
live old site, for two reasons: it is the honest "before" B4-2 benchmarks against,
and our own Fly preview serves `Disallow: /` by design, which a robots-respecting
crawler would refuse. Proving the crawler against a host we deliberately blocked
would prove nothing.

WHY THE CRAWL IS HERE AND NOT DEFERRED (B4-A38). B4-0 is the structural-surprise
slice. On-Page's real shape is post-a-task-then-poll, and that asynchronous path
is what B4-2 depends on. Proving only `instant_pages` would leave the risk sitting
exactly where the plan says not to leave it.

EVERY CALL IS RESERVED AGAINST THE CAP FIRST. Estimates below are deliberately
pessimistic against published rates; the recorded cost is the one DataForSEO
returns in its own response envelope.
"""
from __future__ import annotations

import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import dataforseo_client as dfs  # noqa: E402

import ledger  # noqa: E402
from dfs_client import NotProven, api, client, paid_call, raw  # noqa: E402

NL_KEYWORDS = ["spanplafond", "akoestisch plafond", "spanplafond zwembad"]
CRAWL_TARGET = "spandesign.nl"
CRAWL_PAGES = 10
POLL_TIMEOUT_S = 420
POLL_EVERY_S = 15

results: list[tuple[str, bool, str]] = []


def announce(family: str, ok: bool, detail: str) -> None:
    results.append((family, ok, detail))
    print(f"{'PASS' if ok else 'FAIL'}  {family}: {detail}\n")


def prove_keywords_data(c) -> None:
    """Google Ads search volume, live, on the real Dutch terms."""
    req = dfs.KeywordsDataGoogleAdsSearchVolumeLiveRequestInfo(
        keywords=NL_KEYWORDS, location_name="Netherlands", language_code="nl"
    )
    rows, cost = paid_call(
        lambda: api("KeywordsDataApi", c).google_ads_search_volume_live([req]),
        endpoint="keywords_data/google_ads/search_volume/live",
        api_name="keywords_data", est_usd=0.12, require="keyword",
        note=f"{len(NL_KEYWORDS)} NL terms",
    )
    with_volume = [r for r in rows if getattr(r, "search_volume", None) is not None]
    if not with_volume:
        raise NotProven("every row came back without a search_volume")
    for r in rows:
        print(f"    {r.keyword:<26} volume {r.search_volume}  "
              f"competition {r.competition}  cpc {r.cpc}")
    announce("Keywords Data", True,
             f"{len(rows)} rows, {len(with_volume)} with a real volume, USD {cost:.4f}")


def prove_labs(c) -> None:
    """Labs keyword ideas: the endpoint B4-1 uses to widen the query set."""
    req = dfs.DataforseoLabsGoogleKeywordIdeasLiveRequestInfo(
        keywords=["spanplafond"], location_name="Netherlands",
        language_code="nl", limit=10,
    )
    rows, cost = paid_call(
        lambda: api("DataforseoLabsApi", c).google_keyword_ideas_live([req]),
        endpoint="dataforseo_labs/google/keyword_ideas/live",
        api_name="dataforseo_labs", est_usd=0.15, note="seed: spanplafond",
    )
    items = getattr(rows[0], "items", None) or []
    if not items:
        raise NotProven("result row carried no items")
    for it in items[:5]:
        kw = getattr(it, "keyword", "?")
        info = getattr(it, "keyword_info", None)
        vol = getattr(info, "search_volume", None) if info else None
        print(f"    {kw:<34} volume {vol}")
    announce("DataForSEO Labs", True,
             f"{len(items)} keyword ideas returned, USD {cost:.4f}")


def prove_on_page_instant(c) -> None:
    """The fast live path: one page, parsed, with its on-page checks."""
    req = dfs.OnPageInstantPagesRequestInfo(url=f"https://{CRAWL_TARGET}/")
    rows, cost = paid_call(
        lambda: api("OnPageApi", c).instant_pages([req]),
        endpoint="on_page/instant_pages", api_name="on_page",
        est_usd=0.02, note=f"https://{CRAWL_TARGET}/",
    )
    items = getattr(rows[0], "items", None) or []
    if not items:
        raise NotProven("instant_pages returned no page item")
    page = items[0]
    meta = getattr(page, "meta", None)
    print(f"    url            {getattr(page, 'url', '?')}")
    print(f"    status         {getattr(page, 'status_code', '?')}")
    print(f"    title          {getattr(meta, 'title', None)!r}")
    print(f"    onpage score   {getattr(page, 'onpage_score', None)}")
    print(f"    internal links {getattr(meta, 'internal_links_count', None)}")
    announce("On-Page (instant)", True,
             f"1 page parsed with a real onpage_score, USD {cost:.4f}")


def prove_on_page_crawl(c) -> None:
    """The async path B4-2 actually depends on: post a task, then poll it."""
    ledger.reserve("B4-0", 0.10)
    posted = raw("on_page/task_post", [{
        "target": CRAWL_TARGET, "max_crawl_pages": CRAWL_PAGES,
        "load_resources": False, "enable_javascript": False,
    }])
    if posted.get("status_code") != 20000 or not posted.get("tasks"):
        raise NotProven(f"task_post envelope {posted.get('status_code')} "
                        f"{posted.get('status_message')}")
    task = posted["tasks"][0]
    if task.get("status_code") not in (20000, 20100):
        raise NotProven(f"task_post task {task.get('status_code')} "
                        f"{task.get('status_message')}")
    task_id = task["id"]
    ledger.record("B4-0", "on_page", "on_page/task_post",
                  float(posted.get("cost") or 0.0), ledger.MEASURED,
                  f"{CRAWL_TARGET} max {CRAWL_PAGES} pages")
    print(f"    task posted, polling up to {POLL_TIMEOUT_S}s")

    # Polled over the raw path, not the typed client: see the note at the foot of
    # dfs_client.py. The generated model types `onpage_score` as an int and the API
    # returns a float, so the typed call raises on a response that is entirely valid.
    deadline = time.time() + POLL_TIMEOUT_S
    summary = None
    while time.time() < deadline:
        time.sleep(POLL_EVERY_S)
        env = raw(f"on_page/summary/{task_id}")
        task = (env.get("tasks") or [{}])[0]
        res = (task.get("result") or [None])[0]
        if not res:
            print("    ... not ready")
            continue
        # pages_crawled lives under crawl_status, NOT at the top level, where a
        # same-named key exists and is always null. Reading the top-level one makes
        # a successful 10-page crawl look like a crawl that found nothing.
        st = res.get("crawl_status") or {}
        print(f"    ... {res.get('crawl_progress')}, "
              f"{st.get('pages_crawled')} crawled, {st.get('pages_in_queue')} queued")
        if res.get("crawl_progress") == "finished":
            summary = res
            break
    if summary is None:
        raise NotProven(f"crawl did not finish inside {POLL_TIMEOUT_S}s")

    crawled = (summary.get("crawl_status") or {}).get("pages_crawled") or 0
    if not crawled:
        raise NotProven("crawl finished with zero pages crawled")
    info = summary.get("domain_info") or {}
    pm = summary.get("page_metrics") or {}
    checks = pm.get("checks") or {}
    print(f"    pages crawled  {crawled}")
    print(f"    onpage score   {pm.get('onpage_score')}")
    print(f"    cms            {info.get('cms')}")
    print(f"    server         {info.get('server')}")
    print(f"    broken links   {pm.get('broken_links')}")
    dchecks = info.get("checks") or {}
    print(f"    total pages    {info.get('total_pages')}")
    print(f"    checks firing  {sum(1 for v in checks.values() if v)} of {len(checks)}")
    print(f"    domain checks  sitemap={dchecks.get('sitemap')} "
          f"robots={dchecks.get('robots_txt')} ssl={dchecks.get('ssl')} "
          f"http2={dchecks.get('http2')}")
    announce("On-Page (crawl)", True,
             f"{crawled} pages crawled to completion, onpage_score "
             f"{pm.get('onpage_score')}")


def prove_backlinks(c) -> None:
    """Backlinks summary: the authority numbers B4-2's head-to-head needs."""
    req = dfs.BacklinksSummaryLiveRequestInfo(
        target=CRAWL_TARGET, include_subdomains=True, internal_list_limit=5,
    )
    rows, cost = paid_call(
        lambda: api("BacklinksApi", c).summary_live([req]),
        endpoint="backlinks/summary/live", api_name="backlinks",
        est_usd=0.06, require="target", note=CRAWL_TARGET,
    )
    s = rows[0]
    print(f"    target            {s.target}")
    print(f"    rank              {getattr(s, 'rank', None)}")
    print(f"    backlinks         {getattr(s, 'backlinks', None)}")
    print(f"    referring domains {getattr(s, 'referring_domains', None)}")
    print(f"    referring IPs     {getattr(s, 'referring_ips', None)}")
    print(f"    first seen        {getattr(s, 'first_seen', None)}")
    announce("Backlinks", True,
             f"authority profile returned for {s.target}, USD {cost:.4f}")


STEPS = [
    ("Keywords Data", prove_keywords_data),
    ("DataForSEO Labs", prove_labs),
    ("On-Page (instant)", prove_on_page_instant),
    ("On-Page (crawl)", prove_on_page_crawl),
    ("Backlinks", prove_backlinks),
]

if __name__ == "__main__":
    only = sys.argv[1:] or None
    with client() as c:
        for name, fn in STEPS:
            if only and name not in only:
                continue
            print(f"== {name}")
            try:
                fn(c)
            except (NotProven, ledger.BudgetExceeded) as e:
                announce(name, False, str(e))
            except Exception as e:  # noqa: BLE001
                announce(name, False, f"{type(e).__name__}: {e}")

    print("=" * 70)
    for name, ok, detail in results:
        print(f"{'PASS' if ok else 'FAIL':<5} {name:<20} {detail}")
    print(ledger.summary_line("B4-0"))
    failed = [n for n, ok, _ in results if not ok]
    if failed:
        print(f"\nSTOP RULE (B4-0): {', '.join(failed)} did not answer with real "
              "data. Re-plan the batch. Do not substitute Apify.")
        raise SystemExit(1)
