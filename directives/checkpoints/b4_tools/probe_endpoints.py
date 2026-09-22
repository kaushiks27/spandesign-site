#!/usr/bin/env python3
"""B4-1 preflight: eyeball the first ten rows of each Labs endpoint before trusting either.

WHY THIS EXISTS AS ITS OWN SCRIPT. B4-0 proved `keyword_ideas` returned a DIY chain's
catalogue on a `spanplafond` seed: `kunststof`, `spotjes`, `gamma verf`, `schimmel`. It
returned a valid 200 with real rows the whole time. The only thing that caught it was a
human reading the words. So the two replacement endpoints get the same treatment on one
cheap seed BEFORE a ten-seed run is built on them, not after.

Cost: two live Labs calls at limit 10. Reserved against the B4-1 cap like any other call.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import dataforseo_client as dfs  # noqa: E402

from dfs_client import api, client, paid_call  # noqa: E402

SLICE = "B4-1"
SEED = "spanplafond"


def show(title: str, items: list) -> None:
    print(f"\n  --- {title}: first 10 rows ---")
    for it in items[:10]:
        kw = getattr(it, "keyword", "?")
        info = getattr(it, "keyword_info", None)
        vol = getattr(info, "search_volume", None) if info else None
        data = getattr(it, "keyword_data", None)
        if data is not None:  # related_keywords nests one level deeper
            kw = getattr(data, "keyword", kw)
            info2 = getattr(data, "keyword_info", None)
            vol = getattr(info2, "search_volume", None) if info2 else vol
        print(f"    {str(kw):<44} volume {vol}")


def main() -> int:
    c = client()
    lab = api("DataforseoLabsApi", c)

    req_s = dfs.DataforseoLabsGoogleKeywordSuggestionsLiveRequestInfo(
        keyword=SEED, location_name="Netherlands", language_code="nl", limit=10,
    )
    rows_s, cost_s = paid_call(
        lambda: lab.google_keyword_suggestions_live([req_s]),
        endpoint="dataforseo_labs/google/keyword_suggestions/live",
        api_name="dataforseo_labs", est_usd=0.15,
        note=f"B4-1 probe, seed: {SEED}", slice_id=SLICE,
    )
    show("keyword_suggestions", getattr(rows_s[0], "items", None) or [])
    print(f"  cost USD {cost_s:.4f}")

    req_r = dfs.DataforseoLabsGoogleRelatedKeywordsLiveRequestInfo(
        keyword=SEED, location_name="Netherlands", language_code="nl",
        limit=10, depth=1,
    )
    rows_r, cost_r = paid_call(
        lambda: lab.google_related_keywords_live([req_r]),
        endpoint="dataforseo_labs/google/related_keywords/live",
        api_name="dataforseo_labs", est_usd=0.15,
        note=f"B4-1 probe, seed: {SEED}", slice_id=SLICE,
    )
    show("related_keywords", getattr(rows_r[0], "items", None) or [])
    print(f"  cost USD {cost_r:.4f}")

    import ledger
    print("\n" + ledger.summary_line(SLICE))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
