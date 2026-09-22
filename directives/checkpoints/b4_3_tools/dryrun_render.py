#!/usr/bin/env python3
"""B4-3 scaffolding: render the report off whatever cells are cached, and nothing else.

This exists to catch a bug in `report_b4.py` while the matrix is still filling,
rather than after it. It makes no calls and it is never the source of a delivered
number: cells that have not been bought yet are marked `not run` and the render is
thrown away. Deleted at the end of the slice if it earns nothing.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import pages_b4  # noqa: E402
import report_b4  # noqa: E402
from assistants import ASSISTANTS  # noqa: E402
from queries_b4 import ALL, PROVENANCE  # noqa: E402

RAW = HERE / "raw_b4_3"
pd = json.loads((HERE / "_pages_cache.json").read_text()) if (HERE / "_pages_cache.json").exists() else pages_b4.run()
(HERE / "_pages_cache.json").write_text(json.dumps(pd, ensure_ascii=False))

probe = {"_generated": "DRY RUN", "_provenance": PROVENANCE,
         "_assistants": ASSISTANTS, "site": pd["site"],
         "pages": {u: {k: v for k, v in f.items() if k != "text"} for u, f in pd["pages"].items()},
         "queries": [], "_spend": {"measured_usd": 0.0, "estimated_usd": 0.0}}
for q in ALL:
    row = dict(q)
    row["answers"] = {"new": {}, "old": {}}
    for site, url in (("new", q["page_url"]), ("old", q["legacy"])):
        if not url:
            row["answers"][site] = {"no_page": "spandesign.nl publishes no page for this query"}
            continue
        for name in ASSISTANTS:
            p = RAW / f"{site}__{q['id']}__{name}.json"
            if p.exists():
                row["answers"][site][name] = json.loads(p.read_text())
    probe["queries"].append(row)

rank = json.loads((HERE / "rank_b4.json").read_text())
out = report_b4.render(probe, rank)
(HERE / "_dryrun.md").write_text(out)
print(out[:3000])
print(f"\n... {len(out.splitlines())} lines")
