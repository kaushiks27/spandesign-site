#!/usr/bin/env python3
"""B4-2: measure the three the SERP picked, and both of ours, with one instrument each.

THE RULE THIS FILE EXISTS TO KEEP. A benchmark is only worth reading if every cell
in a column was produced the same way. So each metric has exactly one source here,
applied to all five domains, and a domain that cannot be measured that way gets the
word "not comparable" rather than a number from somewhere else. Our own Lighthouse
numbers elsewhere in the repo come from a local Chrome; they are NOT reused here,
because a competitor cannot be measured with our laptop. Everything in this table
is DataForSEO's instrument, including on us.

FOUR PAID SOURCES, AND WHAT EACH ONE IS FOR:
  backlinks/summary          authority: rank, referring domains, first seen
  labs domain_rank_overview  what the domain already ranks for, and estimated traffic
  on_page crawl (50 pages)   technical health: onpage_score and the failed checks
  on_page lighthouse         speed and accessibility on the home page

EVERY CALL IS CACHED UNDER raw_bench/. A re-run is free and produces the same
numbers, which is what makes the report reproducible rather than remembered.

THE CRAWL AND robots.txt. DataForSEO's crawler obeys robots.txt. spandesign.nl
allows everything. The Fly preview serves `Disallow: /` on purpose, so it is
crawled with `custom_robots_txt`, a host we own and are entitled to crawl, and the
report says the override was used. The three competitors are crawled exactly as
they publish themselves, with no override, because overriding someone else's
robots.txt is not ours to do.
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import bench_targets as T  # noqa: E402
import ledger  # noqa: E402
from dfs_client import EmptyResult, NotProven, paid_raw, raw  # noqa: E402

HERE = Path(__file__).resolve().parent
CACHE = HERE / "raw_bench"
SELECTION = CACHE / "selection.json"

CRAWL_POLL_S = 15
CRAWL_DEADLINE_S = 600


def _cache(name: str) -> Path:
    return CACHE / name


def _load(name: str):
    p = _cache(name)
    return json.loads(p.read_text()) if p.exists() else None


def _save(name: str, obj) -> None:
    _cache(name).write_text(json.dumps(obj, ensure_ascii=False, indent=1))


def subjects() -> list[dict]:
    """The five rows of the table: three the SERP picked, then both of ours.

    Competitor domains come back from `serp_competitors` with a `www.` prefix.
    Backlinks and Labs are asked for the registrable domain so a competitor is not
    penalised for a subdomain split we never checked, while the crawl and
    Lighthouse need a real url. Both forms are derived here, once.
    """
    sel = json.loads(SELECTION.read_text())
    out = []
    for i, c in enumerate(sel["benchmark"], 1):
        host = c["domain"]
        out.append({
            "key": f"competitor_{i}",
            "label": host,
            "domain": host[4:] if host.startswith("www.") else host,
            "host": host,
            "target": f"https://{host}/",
            "custom_robots_txt": None,
            "backlinks_comparable": True,
            "kind": "competitor",
            "serp_rank": i,
            "serp_rating": c["rating"],
            "serp_terms": c["keywords_count"],
            "serp_avg_position": c["avg_position"],
            "serp_visibility": c["visibility"],
            "note": f"picked by the SERP at rank {i} of {len(sel['all_returned'])}",
        })
    for s in T.OUR_SITES:
        out.append({**s, "host": s["domain"], "kind": "ours",
                    "serp_rank": None, "serp_rating": None, "serp_terms": 0,
                    "serp_avg_position": None, "serp_visibility": None})
    return out


# ---------------------------------------------------------------------------
# Authority
# ---------------------------------------------------------------------------

def backlinks(s: dict) -> dict | None:
    """Referring domains, backlinks, rank, first seen. One live call per domain."""
    name = f"backlinks_{s['key']}.json"
    hit = _load(name)
    if hit:
        return hit
    if not s["backlinks_comparable"]:
        # A *.fly.dev subdomain inherits nothing and earns nothing. Asking for its
        # authority would return a number that is real and meaningless, which is
        # worse in a comparison table than an honest blank.
        blob = {"_not_comparable": s["note"], "_endpoint": None}
        _save(name, blob)
        return blob
    rows, cost = paid_raw(
        "backlinks/summary/live",
        [{"target": s["domain"], "internal_list_limit": 1,
          "backlinks_status_type": "live"}],
        api_name="backlinks", est_usd=0.10, require="target",
        note=f"B4-2 authority: {s['domain']}", slice_id=T.SLICE,
        on_envelope=lambda e: _save(f"_env_{name}", e),
    )
    r = rows[0]
    blob = {
        "_endpoint": "backlinks/summary/live",
        "_pulled": T.PULL_DATE,
        "_cost_usd_measured": cost,
        "target": r.get("target"),
        "rank": r.get("rank"),
        "backlinks": r.get("backlinks"),
        "referring_domains": r.get("referring_domains"),
        "referring_main_domains": r.get("referring_main_domains"),
        "referring_ips": r.get("referring_ips"),
        "first_seen": r.get("first_seen"),
        "lost_backlinks": r.get("lost_backlinks"),
        "broken_backlinks": r.get("broken_backlinks"),
        "referring_links_types": r.get("referring_links_types"),
    }
    _save(name, blob)
    return blob


def rank_overview(s: dict) -> dict | None:
    """What the domain already ranks for organically, and the traffic Labs estimates."""
    name = f"rankoverview_{s['key']}.json"
    hit = _load(name)
    if hit:
        return hit
    try:
        rows, cost = paid_raw(
            "dataforseo_labs/google/domain_rank_overview/live",
            [{"target": s["domain"], "location_name": T.LOCATION_NAME,
              "language_code": T.LANGUAGE_CODE}],
            # `require="target"`, not `"items"`: a domain Labs holds nothing for
            # returns `items: null` with a perfectly good task, and requiring
            # `items` would turn that genuine absence into a ShapeRejected and
            # stop the run. `target` is always present, so the shape guard still
            # works and the emptiness is judged explicitly below.
            api_name="dataforseo_labs", est_usd=0.10, require="target",
            note=f"B4-2 organic footprint: {s['domain']}", slice_id=T.SLICE,
            on_envelope=lambda e: _save(f"_env_{name}", e),
        )
    except EmptyResult as e:
        # ONLY an empty result may be written down as an absence. A domain Labs
        # holds no organic data for is a real and reportable answer. A wrong
        # `require` field is not, and `ShapeRejected` is deliberately NOT caught
        # here: it would cache our own bug as a fact about a competitor, which is
        # L38 wearing a different hat. It happened once on this very call, when
        # `require="metrics"` was asked of a row that nests it under `items`.
        blob = {"_endpoint": "dataforseo_labs/google/domain_rank_overview/live",
                "_pulled": T.PULL_DATE, "_no_data_reason": str(e),
                "_no_data_kind": "task succeeded, returned nothing"}
        _save(name, blob)
        return blob
    items = rows[0].get("items") or []
    if not items:
        blob = {"_endpoint": "dataforseo_labs/google/domain_rank_overview/live",
                "_pulled": T.PULL_DATE, "_cost_usd_measured": cost,
                "_no_data_reason": "result row carried an empty items list",
                "_no_data_kind": "task succeeded, returned nothing"}
        _save(name, blob)
        return blob
    m = (items[0].get("metrics") or {}).get("organic") or {}
    blob = {
        "_endpoint": "dataforseo_labs/google/domain_rank_overview/live",
        "_pulled": T.PULL_DATE,
        "_cost_usd_measured": cost,
        "organic_keywords": m.get("count"),
        "organic_etv": m.get("etv"),
        "estimated_paid_traffic_cost": m.get("estimated_paid_traffic_cost"),
        "pos_1": m.get("pos_1"),
        "pos_2_3": m.get("pos_2_3"),
        "pos_4_10": m.get("pos_4_10"),
        "pos_11_20": m.get("pos_11_20"),
        "is_new": m.get("is_new"),
    }
    _save(name, blob)
    return blob


# ---------------------------------------------------------------------------
# Technical crawl
# ---------------------------------------------------------------------------

def crawl_post(s: dict) -> str:
    """Start the crawl and return its task id. Separate from the wait on purpose.

    On-Page crawls run on DataForSEO's side, so five of them can be in flight at
    once. Posting inside the polling loop would make the slice wait for each site
    in turn for no reason at all; posting all five first turns a sum into a max.
    """
    name = f"crawlpost_{s['key']}.json"
    hit = _load(name)
    if hit:
        return hit["task_id"]

    task = {
        "target": s["target"],
        "max_crawl_pages": T.MAX_CRAWL_PAGES,
        # Both of these multiply cost per page and neither is needed for the
        # metrics this table prints.
        "load_resources": False,
        "enable_javascript": False,
        "enable_browser_rendering": False,
        "tag": f"b4-2-{s['key']}",
    }
    if s["custom_robots_txt"]:
        task["custom_robots_txt"] = s["custom_robots_txt"]

    ledger.reserve(T.SLICE, 0.60)
    env = raw("on_page/task_post", [task])
    _save(f"_env_post_{name}", env)
    t0 = env["tasks"][0]
    if t0.get("status_code") not in (20000, 20100):
        raise NotProven(f"on_page/task_post {s['key']}: {t0.get('status_message')}")
    task_id = t0["id"]
    ledger.record(T.SLICE, "on_page", "on_page/task_post",
                  float(env.get("cost") or 0.0), ledger.MEASURED,
                  f"B4-2 crawl posted: {s['target']} "
                  f"({T.MAX_CRAWL_PAGES} pages max)", rows=1)
    _save(name, {"task_id": task_id, "target": s["target"],
                 "_pulled": T.PULL_DATE,
                 "_custom_robots_txt_used": bool(s["custom_robots_txt"])})
    print(f"    crawl posted for {s['host']}, task {task_id}")
    return task_id


def crawl(s: dict) -> dict:
    """Wait for a posted crawl to finish and keep its summary."""
    name = f"crawl_{s['key']}.json"
    hit = _load(name)
    if hit:
        return hit
    task_id = crawl_post(s)

    deadline = time.time() + CRAWL_DEADLINE_S
    summary = None
    while time.time() < deadline:
        time.sleep(CRAWL_POLL_S)
        senv = raw(f"on_page/summary/{task_id}")
        res = (senv.get("tasks") or [{}])[0].get("result") or []
        if not res:
            continue
        summary = res[0]
        prog = summary.get("crawl_progress")
        # `pages_crawled` at the top level is ALWAYS null. The real one lives
        # under `crawl_status` (L37). Reading the decoy reports a good crawl as
        # a robots.txt block.
        st = summary.get("crawl_status") or {}
        print(f"    {s['host']}: {prog}, "
              f"{st.get('pages_crawled')} crawled, {st.get('pages_in_queue')} queued")
        if prog == "finished":
            break
    if summary is None or summary.get("crawl_progress") != "finished":
        raise NotProven(f"on_page crawl for {s['host']} did not finish in "
                        f"{CRAWL_DEADLINE_S}s. Not reported as a result.")

    st = summary.get("crawl_status") or {}
    pm = summary.get("page_metrics") or {}
    blob = {
        "_endpoint": "on_page/task_post + on_page/summary/{id}",
        "_pulled": T.PULL_DATE,
        "_task_id": task_id,
        "_max_crawl_pages": T.MAX_CRAWL_PAGES,
        "_custom_robots_txt_used": bool(s["custom_robots_txt"]),
        "pages_crawled": st.get("pages_crawled"),
        "pages_in_queue": st.get("pages_in_queue"),
        "crawl_progress": summary.get("crawl_progress"),
        "domain_info": summary.get("domain_info"),
        "onpage_score": pm.get("onpage_score"),
        "links_external": pm.get("links_external"),
        "links_internal": pm.get("links_internal"),
        "duplicate_title": pm.get("duplicate_title"),
        "duplicate_description": pm.get("duplicate_description"),
        "duplicate_content": pm.get("duplicate_content"),
        "broken_links": pm.get("broken_links"),
        "broken_resources": pm.get("broken_resources"),
        "non_indexable": pm.get("non_indexable"),
        "checks": pm.get("checks"),
    }
    _save(name, blob)
    return blob


def crawl_usability(crawl_blob: dict, pages_blob: dict) -> dict:
    """Did the crawler actually SEE the site, or did the site refuse it?

    WHY THIS IS NOT OPTIONAL. www.mvkantoor.nl returned 403 to DataForSEO's
    crawler on the only page it reached, and the summary duly reported
    `onpage_score 0` over 1 page. Printed straight into a benchmark that reads as
    "this competitor's site scores zero on technical health", which is false: its
    Lighthouse run scored 51 on performance and 100 on SEO, so the site is fine
    and it was our crawler that was turned away. That is the L27 mistake exactly,
    a property of the measurement reported as a property of the thing measured.

    So every crawl-derived cell asks this function first, and a domain that
    refused the crawler gets "not measurable, the site returned 403" in place of
    a number. Blocking a crawler is not a defect and is not scored as one.
    """
    di = crawl_blob.get("domain_info") or {}
    status = di.get("extended_crawl_status")
    pages = pages_blob.get("pages") or []
    ok = [p for p in pages if p.get("status_code") == 200]
    if status == "no_errors" and ok:
        return {"usable": True, "reason": None, "pages_200": len(ok),
                "extended_crawl_status": status}
    codes = sorted(str(p.get("status_code")) for p in pages)
    if codes:
        what = (f"the site answered the crawler with {', '.join(sorted(set(codes)))} "
                f"on every page it reached")
    else:
        what = "the crawler was refused before it reached any page"
    return {
        "usable": False,
        "reason": (f"{what} (extended_crawl_status: {status}). "
                   f"Not a defect, and not scored as one."),
        "pages_200": len(ok),
        "extended_crawl_status": status,
    }


def crawled_pages(s: dict) -> dict:
    """Per-page metrics over the same crawl: word counts, h1s, titles, urls.

    This is where content depth comes from. It is the same crawler over the same
    page cap on all five domains, so the column compares like with like; it is a
    sample of each site, not each site, and the report says "first N pages" in
    every sentence that uses it (L1).
    """
    name = f"pages_{s['key']}.json"
    hit = _load(name)
    if hit:
        return hit
    crawl_blob = crawl(s)
    task_id = crawl_blob["_task_id"]
    rows, cost = paid_raw(
        # `require="items_count"`, not `"items"`. A crawl that legitimately
        # reached nothing returns `items: null`, and requiring `items` would turn
        # that into a ShapeRejected and stop the run over a real, reportable fact.
        "on_page/pages", [{"id": task_id, "limit": T.MAX_CRAWL_PAGES}],
        api_name="on_page", est_usd=0.10, require="items_count",
        note=f"B4-2 page metrics: {s['host']}", slice_id=T.SLICE,
        on_envelope=lambda e: _save(f"_env_{name}", e),
    )
    items = rows[0].get("items") or []
    pages = []
    for it in items:
        meta = it.get("meta") or {}
        content = meta.get("content") or {}
        htags = meta.get("htags") or {}
        pages.append({
            "url": it.get("url"),
            "status_code": it.get("status_code"),
            "onpage_score": it.get("onpage_score"),
            "word_count": content.get("plain_text_word_count"),
            "readability_flesch_kincaid": content.get("flesch_kincaid_readability_index"),
            "title": meta.get("title"),
            "title_length": meta.get("title_length"),
            "description": meta.get("description"),
            "description_length": meta.get("description_length"),
            "h1_count": len(htags.get("h1") or []),
            "h2_count": len(htags.get("h2") or []),
            "h3_count": len(htags.get("h3") or []),
            "internal_links": meta.get("internal_links_count"),
            "images_count": meta.get("images_count"),
            "images_size": meta.get("images_size"),
            "size": it.get("size"),
            "checks": it.get("checks"),
        })
    blob = {
        "_endpoint": "on_page/pages",
        "_pulled": T.PULL_DATE,
        "_task_id": task_id,
        "_cost_usd_measured": cost,
        "_sample": f"first {len(pages)} pages crawled, cap {T.MAX_CRAWL_PAGES}",
        "pages": pages,
    }
    _save(name, blob)
    return blob


def instant_home(s: dict) -> dict:
    """One home page, audited directly. The only instrument all five can share.

    WHY A SECOND TECHNICAL COLUMN EXISTS. The 50-page crawl is the better
    measurement and two of the five domains cannot supply it: www.mvkantoor.nl
    refuses automated clients with a 403, and our own Fly preview carries
    `noindex, nofollow` on purpose so the crawler declines it
    (`forbidden_meta_tag`, even after `robots_txt_merge_mode: override` cleared
    the robots.txt block). Leaving two rows blank would make the table unreadable
    exactly where Michael most needs it, and filling them from the crawl column
    would compare a sample of fifty pages against nothing.

    `instant_pages` fetches one url directly and audits it, so it reaches the
    noindex preview. It is a WEAKER claim than the crawl, about one page rather
    than fifty, and the report prints it in its own column under its own heading
    rather than blending the two into a single number.
    """
    name = f"instant_{s['key']}.json"
    hit = _load(name)
    if hit:
        return hit
    rows, cost = paid_raw(
        "on_page/instant_pages",
        [{"url": s["target"], "load_resources": False,
          "enable_javascript": False}],
        api_name="on_page", est_usd=0.05, require="items_count",
        note=f"B4-2 home page audit: {s['target']}", slice_id=T.SLICE,
        on_envelope=lambda e: _save(f"_env_{name}", e),
    )
    items = rows[0].get("items") or []
    if not items:
        blob = {"_endpoint": "on_page/instant_pages", "_pulled": T.PULL_DATE,
                "_cost_usd_measured": cost,
                "_unmeasured": "the endpoint returned no page for this url"}
        _save(name, blob)
        return blob
    it = items[0]
    meta = it.get("meta") or {}
    content = meta.get("content") or {}
    htags = meta.get("htags") or {}
    status = it.get("status_code")
    blob = {
        "_endpoint": "on_page/instant_pages",
        "_pulled": T.PULL_DATE,
        "_cost_usd_measured": cost,
        "_scope": "the home page only, not the site",
        "url": it.get("url"),
        "status_code": status,
        # A page the server refused has no content to score. Reporting
        # `onpage_score: None` as a zero would invent a defect (L27).
        "refused": status != 200,
        "onpage_score": it.get("onpage_score"),
        "word_count": content.get("plain_text_word_count"),
        "title": meta.get("title"),
        "title_length": meta.get("title_length"),
        "description": meta.get("description"),
        "description_length": meta.get("description_length"),
        "h1_count": len(htags.get("h1") or []),
        "h2_count": len(htags.get("h2") or []),
        "internal_links": meta.get("internal_links_count"),
        "external_links": meta.get("external_links_count"),
        "images_count": meta.get("images_count"),
        "size": it.get("size"),
        "checks": it.get("checks"),
    }
    _save(name, blob)
    return blob


LIGHTHOUSE_SCHEMA = 2


def _derive_lighthouse(lr: dict) -> dict:
    """Turn one Lighthouse report into the row the table prints.

    THE CHECK THAT MATTERS IS `http-status-code`. www.akoestiekwinkel.nl serves a
    403 bot-challenge page to automated clients, and Lighthouse cheerfully scored
    that challenge page: performance 81, accessibility 93, SEO 40. Every one of
    those numbers describes a block page, not the site that ranks first in the
    Netherlands for acoustic panels with 993 organic keywords. Printing them would
    have been the L27 mistake at its most damaging, because they are plausible and
    they flatter us.

    So when the audit says the fetch was not a 200, the run is marked refused and
    NO score from it is reported. A competitor that blocks our instrument is
    recorded as unmeasured, never as bad.
    """
    cats = lr.get("categories") or {}
    audits = lr.get("audits") or {}

    def score(cat: str):
        v = (cats.get(cat) or {}).get("score")
        return round(v * 100) if isinstance(v, (int, float)) else None

    def ms(audit: str):
        return (audits.get(audit) or {}).get("numericValue")

    http_audit = audits.get("http-status-code") or {}
    refused = http_audit.get("score") == 0
    # The status lives in `displayValue`; `explanation` is None on this audit.
    http_status = http_audit.get("displayValue") or http_audit.get("explanation")
    # Which SEO audits failed, so a low score is explained instead of asserted.
    seo_failures = []
    for ref in (cats.get("seo") or {}).get("auditRefs", []):
        a = audits.get(ref["id"]) or {}
        if a.get("score") is not None and a["score"] < 1:
            seo_failures.append({"id": ref["id"], "title": a.get("title")})

    blob = {
        "_endpoint": "on_page/lighthouse/live/json",
        "_pulled": T.PULL_DATE,
        "_schema": LIGHTHOUSE_SCHEMA,
        "_strategy": "mobile",
        "_lighthouse_version": lr.get("lighthouseVersion"),
        "_final_url": lr.get("finalDisplayedUrl") or lr.get("finalUrl"),
        "_fetch_time": lr.get("fetchTime"),
        "refused": refused,
        "http_status": http_status,
        "seo_failures": seo_failures,
    }
    if refused:
        blob["_unmeasured"] = (
            f"the site served HTTP {http_status} to the "
            "Lighthouse client, so every score in this run describes a block "
            "page and none of them is reported"
        )
        return blob
    blob.update({
        "performance": score("performance"),
        "accessibility": score("accessibility"),
        "best_practices": score("best-practices"),
        "seo": score("seo"),
        "lcp_ms": ms("largest-contentful-paint"),
        "fcp_ms": ms("first-contentful-paint"),
        "tbt_ms": ms("total-blocking-time"),
        "cls": ms("cumulative-layout-shift"),
        "speed_index_ms": ms("speed-index"),
    })
    return blob


def lighthouse(s: dict) -> dict:
    """Lighthouse on the home page, from DataForSEO, for all five equally.

    Our own local Chrome runs elsewhere in this repo are deliberately not reused:
    a competitor cannot be measured on our laptop, so neither are we here. The
    two instruments do not produce the same number and the report says so.

    Re-derivation is free. The raw envelope is cached, so changing what this
    function extracts never costs another call.
    """
    name = f"lighthouse_{s['key']}.json"
    hit = _load(name)
    if hit and hit.get("_schema") == LIGHTHOUSE_SCHEMA:
        return hit
    envname = f"_env_{name}"
    env = _load(envname)
    if env is None:
        try:
            paid_raw(
                "on_page/lighthouse/live/json",
                [{"url": s["target"], "for_mobile": True}],
                api_name="on_page", est_usd=0.50, require="categories",
                note=f"B4-2 lighthouse mobile: {s['target']}", slice_id=T.SLICE,
                on_envelope=lambda e: _save(envname, e),
            )
        except EmptyResult as e:
            blob = {"_endpoint": "on_page/lighthouse/live/json",
                    "_pulled": T.PULL_DATE, "_schema": LIGHTHOUSE_SCHEMA,
                    "_unmeasured": str(e),
                    "_kind": "task succeeded, returned nothing"}
            _save(name, blob)
            return blob
        env = _load(envname)
    lr = ((env.get("tasks") or [{}])[0].get("result") or [{}])[0]
    cost = float(env.get("cost") or 0.0)
    blob = _derive_lighthouse(lr)
    blob["_cost_usd_measured"] = cost
    _save(name, blob)
    return blob


def main() -> int:
    subs = subjects()
    print(f"B4-2 measurement over {len(subs)} domains, "
          f"crawl cap {T.MAX_CRAWL_PAGES} pages\n")
    print("  posting all crawls first, so they run concurrently:")
    for s in subs:
        crawl_post(s)
    print()
    for s in subs:
        print(f"  {s['host']}  ({s['kind']})")
        b = backlinks(s)
        if b.get("_not_comparable"):
            print(f"    authority: not comparable ({b['_not_comparable']})")
        else:
            print(f"    authority: rank {b.get('rank')}, "
                  f"{b.get('referring_domains')} referring domains, "
                  f"first seen {b.get('first_seen')}")
        ro = rank_overview(s)
        if ro.get("_no_data_reason"):
            print("    organic: no data returned")
        else:
            print(f"    organic: {ro.get('organic_keywords')} keywords, "
                  f"etv {ro.get('organic_etv')}")
        c = crawl(s)
        p = crawled_pages(s)
        u = crawl_usability(c, p)
        if u["usable"]:
            print(f"    crawl: {c['pages_crawled']} pages, "
                  f"onpage_score {c['onpage_score']}")
        else:
            print(f"    crawl: NOT MEASURABLE, {u['reason']}")
        ip = instant_home(s)
        if ip.get("refused"):
            print(f"    home page audit: refused, HTTP {ip['status_code']}")
        elif ip.get("_unmeasured"):
            print("    home page audit: no page returned")
        else:
            print(f"    home page audit: onpage_score {ip['onpage_score']}, "
                  f"{ip['word_count']} words")
        lh = lighthouse(s)
        if lh.get("_unmeasured"):
            print(f"    lighthouse: NOT MEASURABLE, {lh['_unmeasured']}")
        else:
            print(f"    lighthouse mobile: perf {lh['performance']}, "
                  f"a11y {lh['accessibility']}, seo {lh['seo']}")
        print()
    print(ledger.summary_line(T.SLICE))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
