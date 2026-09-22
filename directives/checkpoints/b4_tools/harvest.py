#!/usr/bin/env python3
"""B4-1 step 1: harvest keyword sets from the two Labs endpoints, and cache them.

WHY CACHE TO DISK. Every call here is money. Analysis is not: the sector rules in
`seeds.py` will be argued with and changed, and re-running the analysis must not
re-buy the data. Each (endpoint, market, seed) writes one JSON file under `raw/`;
a re-run skips any file that already exists, so the harvest is resumable and a
second `--report` costs nothing.

WHY NOT `keyword_ideas`. B4-0 measured it: seeded with `spanplafond` it returned
`kunststof`, `spotjes`, `gamma verf`, `gamma assortiment`, `schimmel` - the product
range of a DIY chain. It returns ad-group category neighbours, not seed variants.
`keyword_suggestions` (terms containing the seed) and `related_keywords`
(semantically related terms) are the two that describe this market.

WHY THE RAW JSON PATH. L36: `dataforseo-client` 2.1.7 types at least one numeric
field wrongly and raises on a valid 200. Keyword results carry far more numeric
fields than On-Page does, so this reads plain JSON through `dfs_client.paid_raw`,
which applies the same envelope/task/result bar as the typed path.
"""
from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import ledger  # noqa: E402
import seeds  # noqa: E402
from dfs_client import NotProven, paid_raw  # noqa: E402

SLICE = "B4-1"
HERE = Path(__file__).resolve().parent
RAW = HERE / "raw"
LIMIT = 1000  # 200 truncated `spanplafond` at 200 of 372 available rows: a sample, not a count (L1)

ENDPOINTS = {
    "suggestions": "dataforseo_labs/google/keyword_suggestions/live",
    "related": "dataforseo_labs/google/related_keywords/live",
}


def slug(s: str) -> str:
    return "".join(c if c.isalnum() else "-" for c in s.lower()).strip("-")


def plan() -> list[dict]:
    """Every (endpoint, market, seed) this slice buys. Dutch seeds in the Dutch
    market; English seeds in both English markets (B4-A41)."""
    jobs = []
    for m in seeds.LABS_MARKETS:
        seed_list = seeds.ALL_SEEDS_NL if m["lang"] == "nl" else seeds.ALL_SEEDS_EN
        for seed in seed_list:
            for ep_name, ep_path in ENDPOINTS.items():
                jobs.append({
                    "endpoint": ep_name, "path": ep_path, "market": m["id"],
                    "location_name": m["location_name"],
                    "language_code": m["language_code"], "seed": seed,
                    "file": RAW / f"{m['id']}__{ep_name}__{slug(seed)}.json",
                })
    return jobs


def payload(job: dict) -> list:
    body = {
        "keyword": job["seed"],
        "location_name": job["location_name"],
        "language_code": job["language_code"],
        "limit": LIMIT,
        "include_seed_keyword": True,
    }
    if job["endpoint"] == "related":
        body["depth"] = 1
    return [body]


def main() -> int:
    RAW.mkdir(exist_ok=True)
    jobs = plan()
    todo = [j for j in jobs if not j["file"].exists()]
    print(f"{len(jobs)} jobs, {len(jobs) - len(todo)} already cached, {len(todo)} to buy")
    print(ledger.summary_line(SLICE) + "\n")

    failures = []
    for i, job in enumerate(todo, 1):
        label = f"[{i}/{len(todo)}] {job['market']} {job['endpoint']:<11} {job['seed']}"
        try:
            result, cost = paid_raw(
                job["path"], payload(job), api_name="dataforseo_labs",
                est_usd=0.08, slice_id=SLICE,
                note=f"{job['market']} {job['endpoint']} seed: {job['seed']}",
            )
        except ledger.BudgetExceeded as e:
            print(f"{label}\n    STOPPED: {e}")
            return 2
        except NotProven as e:
            # A seed with no data is a real answer about the market. A REJECTED
            # REQUEST is not, and the difference is the whole point of this branch.
            # The first version of this script cached both as `_empty`, and a
            # malformed `language_code` on 40 English calls would have been
            # reported as "no English demand in the Netherlands". Only an
            # empty result may be cached; anything else stops the run. (L38)
            if "result is empty" not in str(e):
                print(f"{label}\n    REQUEST REJECTED, not cached: {e}")
                return 3
            print(f"{label}\n    no data: {e}")
            failures.append({"job": label, "reason": str(e)})
            job["file"].write_text(json.dumps({
                "_pulled_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                "_endpoint": job["path"], "_market": job["market"],
                "_seed": job["seed"], "_location": job["location_name"],
                "_language": job["language_code"], "_empty": True,
                "_reason": str(e), "items": [],
            }, indent=1))
            continue
        items = (result[0].get("items") or [])
        job["file"].write_text(json.dumps({
            "_pulled_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "_endpoint": job["path"], "_market": job["market"],
            "_seed": job["seed"], "_location": job["location_name"],
            "_language": job["language_code"], "_cost_usd": cost,
            "_items_returned": len(items), "_total_count": result[0].get("total_count"),
            "items": items,
        }, indent=1))
        print(f"{label}\n    {len(items):>4} rows, USD {cost:.4f}")

    print("\n" + ledger.summary_line(SLICE))
    if failures:
        print(f"\n{len(failures)} seed/market pairs returned no data (recorded as empty):")
        for f in failures:
            print("   ", f["job"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
