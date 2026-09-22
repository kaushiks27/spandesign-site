#!/usr/bin/env python3
"""B4-3: where Michael's live site actually ranks today, on the queries that matter.

WHY THIS IS BOUGHT AND NOT ASSERTED. B4-2 established the domain-level loss: 50
domains came back for the 22 Dutch terms with real demand and neither of ours was
among them. That is a fact about a list. This is the narrower question Michael can
check with his own hands: for each of the 36 queries, where does spandesign.nl sit
in Google today. An answer of "nowhere" is worth buying, because it is the before
that every later measurement is read against.

WHY ONE CALL AND NOT THIRTY. `ranked_keywords` returns EVERY term a domain ranks
in the top 100 for, in one request. If one of our 36 is not in that list, the
domain does not rank in the top 100 for it, full stop. That is a complete list
checked against 36 terms, not 36 samples, and it costs one call instead of thirty
(L1: a count over the exact set, never a sample).

THE PREVIEW IS EXPECTED TO RETURN NOTHING, AND IT IS ASKED ANYWAY. The Fly host
is noindex and robots-disallowed by design, so it cannot rank and the honest value
is zero. Buying that zero rather than assuming it is what makes it a measurement,
and it gives B4-4 a baseline that go-live is read against.
"""
from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "b4_tools"))

from dfs_client import EmptyResult, paid_raw  # noqa: E402
from queries_b4 import ALL  # noqa: E402

RAW = HERE / "raw_b4_3"
SLICE = "B4-3"
LOCATION, LANGUAGE = "Netherlands", "nl"
PULL_DATE = datetime.now(timezone.utc).date().isoformat()

DOMAINS = [
    ("spandesign.nl", "Michael's live site. The before."),
    ("spandesign-site.fly.dev", "Our preview. noindex and robots-disallowed by design, so a zero here is the setting working, not a failure."),
]


def _cache(name: str):
    p = RAW / name
    return json.loads(p.read_text()) if p.exists() else None


def _save(name: str, obj) -> None:
    (RAW / name).write_text(json.dumps(obj, ensure_ascii=False, indent=1))


def ranked(domain: str, note: str) -> dict:
    name = f"ranked_{domain.replace('.', '_')}.json"
    hit = _cache(name)
    if hit:
        return hit
    try:
        rows, cost = paid_raw(
            "dataforseo_labs/google/ranked_keywords/live",
            [{"target": domain, "location_name": LOCATION,
              "language_code": LANGUAGE, "limit": 1000}],
            # `require="target"`, not `"items"`: a domain that ranks for nothing
            # returns a good task with `items: null`, and requiring `items` would
            # turn a genuine absence into a ShapeRejected and stop the run (L41).
            api_name="dataforseo_labs", est_usd=0.30, require="target",
            note=f"B4-3 ranked keywords: {domain}", slice_id=SLICE,
            on_envelope=lambda e: _save(f"_env_{name}", e),
        )
    except EmptyResult as e:
        # Only a genuinely empty result may be written down as an absence (L38).
        blob = {"_endpoint": "dataforseo_labs/google/ranked_keywords/live",
                "_pulled": PULL_DATE, "domain": domain, "why": note,
                "ranks_for": 0, "total_count_raw": None, "items_count_raw": 0, "keywords": [],
                "_no_data_kind": "task succeeded, returned nothing", "_no_data_reason": str(e)}
        _save(name, blob)
        return blob

    row = rows[0]
    items = row.get("items") or []
    keywords = []
    for it in items:
        kd = it.get("keyword_data") or {}
        se = (it.get("ranked_serp_element") or {}).get("serp_item") or {}
        keywords.append({
            "keyword": kd.get("keyword"),
            "search_volume": (kd.get("keyword_info") or {}).get("search_volume"),
            "position": se.get("rank_absolute"),
            "rank_group": se.get("rank_group"),
            "url": se.get("url"),
            "check_url": (it.get("ranked_serp_element") or {}).get("check_url"),
        })
    # `total_count` comes back NULL for a domain that ranks for nothing, while
    # `items_count` is a truthful 0. Reading the plausible top-level field and
    # believing it is exactly L37, so both are kept and the reported number is
    # the one that is never null.
    total, items_count = row.get("total_count"), row.get("items_count")
    blob = {
        "_endpoint": "dataforseo_labs/google/ranked_keywords/live",
        "_pulled": PULL_DATE, "_cost_usd_measured": cost,
        "domain": domain, "why": note,
        "location": LOCATION, "language": LANGUAGE,
        "ranks_for": int(total if total is not None else (items_count or 0)),
        "total_count_raw": total,
        "items_count_raw": items_count,
        "returned": len(keywords),
        "keywords": keywords,
    }
    _save(name, blob)
    return blob


def run() -> dict:
    out = {"_pulled": PULL_DATE, "domains": {}, "per_query": []}
    for domain, note in DOMAINS:
        blob = ranked(domain, note)
        out["domains"][domain] = {k: v for k, v in blob.items() if k != "keywords"}
        print(f"  {domain:<26} ranks for {blob.get('ranks_for')} keywords "
              f"in the top 100 ({LOCATION}, {LANGUAGE})", flush=True)

    # The intersection. A term absent from a COMPLETE top-100 list is a measured
    # "does not rank", which is a different and stronger statement than "we did
    # not look".
    tables = {d: {k["keyword"]: k for k in (ranked(d, n)["keywords"] or [])} for d, n in DOMAINS}
    for q in ALL:
        row = {"id": q["id"], "query": q["query"], "volume": q["volume"], "block": q["block"]}
        for domain, _ in DOMAINS:
            hit = tables[domain].get(q["query"])
            row[domain] = ({"ranks": True, "position": hit["position"], "url": hit["url"],
                            "check_url": hit["check_url"]}
                           if hit else
                           {"ranks": False,
                            "basis": "absent from the complete list of every keyword this domain "
                                     "ranks in the top 100 for, pulled " + PULL_DATE})
        out["per_query"].append(row)

    ranking = [r for r in out["per_query"] if r["spandesign.nl"]["ranks"]]
    out["_summary"] = {
        "queries_checked": len(ALL),
        "old_site_ranks_top100_for": len(ranking),
        "preview_ranks_top100_for": sum(1 for r in out["per_query"] if r["spandesign-site.fly.dev"]["ranks"]),
    }
    return out


if __name__ == "__main__":
    r = run()
    (HERE / "rank_b4.json").write_text(json.dumps(r, ensure_ascii=False, indent=1))
    s = r["_summary"]
    print(f"\nOf {s['queries_checked']} queries, spandesign.nl ranks in the top 100 for "
          f"{s['old_site_ranks_top100_for']}, and the preview for {s['preview_ranks_top100_for']}.")
    for row in r["per_query"]:
        if row["spandesign.nl"]["ranks"]:
            print(f"  {row['query']:<38} position {row['spandesign.nl']['position']}")
