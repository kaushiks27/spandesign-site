#!/usr/bin/env python3
"""B4-3: one cheap call to LOOK at ranked_keywords before writing code against it.

L37 and L41 both cost a slice a debug cycle for the same reason: a field was read
at a path that was guessed. One call, printed keys, then the real code. The
envelope is cached first so this is bought once (L40).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "b4_tools"))
from dfs_client import paid_raw  # noqa: E402

CACHE = HERE / "raw_b4_3" / "_shape_ranked_keywords.json"

rows, cost = paid_raw(
    "dataforseo_labs/google/ranked_keywords/live",
    [{"target": "spandesign.nl", "location_name": "Netherlands",
      "language_code": "nl", "limit": 3}],
    api_name="dataforseo_labs", est_usd=0.10, require="target",
    note="B4-3 shape probe: ranked_keywords", slice_id="B4-3",
    on_envelope=lambda e: CACHE.write_text(json.dumps(e, ensure_ascii=False, indent=1)),
)
print("result[0] keys:", sorted(rows[0].keys()))
items = rows[0].get("items") or []
print("total_count:", rows[0].get("total_count"), "items returned:", len(items))
if items:
    print("item keys:", sorted(items[0].keys()))
    kd = items[0].get("keyword_data") or {}
    print("keyword_data keys:", sorted(kd.keys()))
    print("keyword:", kd.get("keyword"))
    print("keyword_info:", json.dumps(kd.get("keyword_info"), ensure_ascii=False)[:200])
    se = items[0].get("ranked_serp_element") or {}
    print("ranked_serp_element keys:", sorted(se.keys()))
    print("serp_item keys:", sorted((se.get("serp_item") or {}).keys()))
print(f"cost USD {cost}")
