#!/usr/bin/env python3
"""B4-2: let the SERP name the competitors, and record enough that it can be re-run.

WHY `serp_competitors` AND NOT `competitors_domain`. The obvious endpoint,
`competitors_domain`, answers "who else ranks for the things spandesign.nl already
ranks for". That question takes OUR CURRENT SITE as its starting point, so it can
only ever return the neighbours of a 25-year-old WordPress that Google barely
surfaces. It would quietly re-pick the competitors of the past.
`serp_competitors` starts from the KEYWORDS instead: give it the 22 Dutch terms
B4-1 measured real demand for, and it returns who is actually on those SERPs.
That is the question B4-L4 asks, so that is the endpoint.

WHAT "THE SERP PICKS" MEANS IN CODE. The ranking is `serp_competitors`' own order
(its visibility metric), untouched. This script sorts nothing, weights nothing and
drops nothing except our own domains, for the one reason that survives scrutiny:
you cannot be your own competitor. Every other domain it returned is written to
`selection.json`, including the ones below the cut, so the three at the top can be
checked against the twenty that were not chosen. If a consumer brand or a webshop
wins, it goes in the table (B4-L4, and B4-1 already predicted both).

THE PREDICTIONS ARE NOT INPUTS. B4-1 expects an acoustic-panel supplier and expects
Plameco. Neither belief is encoded here. They are written into the output as
predictions made BEFORE the call, so the report can say whether the data agreed.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import bench_targets as T  # noqa: E402
import ledger  # noqa: E402
from dfs_client import paid_raw  # noqa: E402

HERE = Path(__file__).resolve().parent
CACHE = HERE / "raw_bench"
SELECTION = CACHE / "selection.json"
ENDPOINT = "dataforseo_labs/google/serp_competitors/live"

TOP_N = 3

# Written down before the call, so the report can state whether the SERP agreed
# with what B4-1 expected rather than quietly matching the story to the result.
PREDICTIONS_BEFORE_THE_CALL = [
    "an acoustic-panel supplier will outrank a stretch-ceiling one, because the "
    "demand is at akoestische panelen 22,200/mo against spanplafond 6,600/mo",
    "Plameco will appear, and it is a consumer brand we would rather not list",
]


def fetch(force: bool = False) -> dict:
    """One paid call, cached. A cache hit re-runs the whole slice for free."""
    raw_path = CACHE / "serp_competitors.json"
    if raw_path.exists() and not force:
        print(f"  cache hit: {raw_path.name}, no call made")
        return json.loads(raw_path.read_text())

    terms = [t["keyword"] for t in T.dutch_query_set()]
    payload = [{
        "keywords": terms,
        "location_name": T.LOCATION_NAME,
        "language_code": T.LANGUAGE_CODE,
        "limit": 50,
    }]
    # Pessimistic by design: under-reserving defeats the cap. The measured cost
    # is read off the envelope and recorded by `paid_raw`, never guessed.
    #
    # `require="items"`, not `"domain"`. This endpoint returns ONE result row per
    # SERP set, with the competing domains nested under `items`; the first attempt
    # asked for `domain` at the top level, was rejected by the shape check, and was
    # billed USD 0.018 for a response nobody kept (L40). `on_envelope` now writes
    # the raw envelope to disk BEFORE that check, so the next wrong guess is free.
    envelope_path = CACHE / "serp_competitors_envelope.json"
    result, cost = paid_raw(
        ENDPOINT, payload,
        api_name="dataforseo_labs", est_usd=1.00, require="items",
        note=f"B4-2 competitor pick over {len(terms)} Dutch terms",
        slice_id=T.SLICE,
        on_envelope=lambda env: envelope_path.write_text(
            json.dumps(env, ensure_ascii=False, indent=1)),
    )
    blob = {
        "_endpoint": ENDPOINT,
        "_pulled": T.PULL_DATE,
        "_location": T.LOCATION_NAME,
        "_language": T.LANGUAGE_CODE,
        "_keywords_sent": terms,
        "_cost_usd_measured": cost,
        "result": result,
    }
    raw_path.write_text(json.dumps(blob, ensure_ascii=False, indent=1))
    print(f"  measured USD {cost:.4f}, cached to {raw_path.name}")
    return blob


def rows(blob: dict) -> list[dict]:
    """Flatten to one row per domain, in the order the endpoint returned them.

    Every metric here sits at the ITEM's top level. An earlier version of this
    function read `etv` and `keywords_count` from a nested `metrics.organic`,
    which is the shape other Labs endpoints use; both columns printed as "-" and
    would have gone into the report as missing data rather than as a bug in the
    reader. Dump one item and read its keys before mapping any of them (L41).

    `keywords_positions` is kept because it is what makes the pick checkable: it
    names which of the 22 terms each domain ranks for, and at what position, so
    "the SERP chose them" can be verified term by term instead of believed.
    """
    out = []
    for r in blob["result"]:
        for it in r.get("items") or []:
            out.append({
                "domain": it.get("domain"),
                "avg_position": it.get("avg_position"),
                "median_position": it.get("median_position"),
                "rating": it.get("rating"),
                "etv": it.get("etv"),
                "keywords_count": it.get("keywords_count"),
                "visibility": it.get("visibility"),
                "relevant_serp_items": it.get("relevant_serp_items"),
                "keywords_positions": it.get("keywords_positions"),
                "se_type": it.get("se_type"),
            })
    return out


def main() -> int:
    force = "--force" in sys.argv
    print(T.summary())
    print(f"\n  endpoint: {ENDPOINT}")
    blob = fetch(force=force)
    all_rows = rows(blob)
    if not all_rows:
        raise SystemExit("serp_competitors returned no domains. Stop, do not improvise.")

    ours = [r for r in all_rows if (r["domain"] or "").lower() in T.OURS]
    pool = [r for r in all_rows if (r["domain"] or "").lower() not in T.OURS]

    print(f"\n  --- every domain the SERP returned, in its own order "
          f"({len(all_rows)} rows) ---")
    print(f"  {'#':>3}  {'domain':<32} {'rating':>7} {'vis%':>6} {'avg pos':>8} "
          f"{'kw':>4} {'serp':>5} {'etv':>7}")
    for i, r in enumerate(all_rows, 1):
        mark = "  <- ours" if (r["domain"] or "").lower() in T.OURS else ""
        def n(v, d=1):
            return f"{v:.{d}f}" if isinstance(v, (int, float)) else "-"
        print(f"  {i:>3}  {str(r['domain']):<32} {n(r['rating'], 0):>7} "
              f"{n(r['visibility']):>6} {n(r['avg_position']):>8} "
              f"{str(r['keywords_count'] or '-'):>4} "
              f"{str(r['relevant_serp_items'] or '-'):>5} {n(r['etv'], 0):>7}{mark}")

    top = pool[:TOP_N]
    print(f"\n  --- the benchmark, taken as returned (top {TOP_N} of {len(pool)}) ---")
    for i, r in enumerate(top, 1):
        print(f"  {i}. {r['domain']}")
    if ours:
        for r in ours:
            print(f"  (our own domain {r['domain']} appeared at overall rank "
                  f"{all_rows.index(r) + 1} and is excluded from the competitor list)")
    else:
        print("  (neither of our domains appeared anywhere in the returned list, "
              "which is itself a finding)")

    SELECTION.write_text(json.dumps({
        "_what": "B4-2: who the SERP says SPANdesign competes with, and everyone it "
                 "returned below them. Selection is the endpoint's own order, "
                 "unsorted and unfiltered except for our own domains.",
        "_endpoint": ENDPOINT,
        "_pulled": T.PULL_DATE,
        "_location": T.LOCATION_NAME,
        "_language": T.LANGUAGE_CODE,
        "_keywords_sent": blob["_keywords_sent"],
        "_keyword_count": len(blob["_keywords_sent"]),
        "_english_terms_not_askable": len(T.english_query_set()),
        "_exclusion_rule": "only spandesign.nl / spandesign.pro / the fly.dev "
                           "preview, because a site cannot be its own competitor",
        "_predictions_made_before_the_call": PREDICTIONS_BEFORE_THE_CALL,
        "_cost_usd_measured": blob.get("_cost_usd_measured"),
        "top_n": TOP_N,
        "benchmark": top,
        "our_domains_in_result": ours,
        "all_returned": all_rows,
    }, ensure_ascii=False, indent=1))
    print(f"\n  wrote {SELECTION.relative_to(HERE)}")
    print("\n" + ledger.summary_line(T.SLICE))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
