#!/usr/bin/env python3
"""B4-4: buy the 30 new-site cells again, and put before beside after.

WHAT THIS RE-BUYS AND WHY THAT MUCH. B4-4 changed `ContactBlock`, which is inside
`<main>` on every page, so every page's text changed and not only the four the
fix names. Re-running only those four would print a table mixing changed pages
with stale ones, and it would not answer the other half of B4-4's own bar: that
nothing regressed. So all 36 new-site rows are bought again, 108 calls,
about USD 0.94. That is 36 and not 30 because the six P-1 continuity queries also
point at pages of ours; the count was checked against the cache rather than
assumed from the plan. The 14 old-site rows are untouched and cost nothing:
spandesign.nl is not ours and did not change.

NOTHING IS DELETED. The B4-3 answers move into `raw_b4_3/before_b4_4/` and stay
there. `probe_b4.py` then finds no cache for the new-site cells and buys them,
finds the old-site cells and does not. That is the whole mechanism (L5: never
delete state, and a cached answer we paid for is state).

THE SPEND IS LABELLED B4-4. `assistants.SLICE` is overridden before the run so
these rows do not land under B4-3 and quietly break its reconciliation. B4-3's
own modules are not edited, which is what keeps its numbers comparable (B3-L8).
"""
from __future__ import annotations

import json
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
B43 = HERE.parent / "b4_3_tools"
sys.path.insert(0, str(B43))
sys.path.insert(0, str(HERE.parent / "b4_tools"))

import assistants  # noqa: E402
import ledger  # noqa: E402
import probe_b4  # noqa: E402

RAW = B43 / "raw_b4_3"
BEFORE = RAW / "before_b4_4"
AFTER = HERE / "probe_b4_4.json"


def park_new_site_cells() -> int:
    """Move every `new__*` answer aside so the probe re-buys exactly those."""
    BEFORE.mkdir(exist_ok=True)
    moved = 0
    for path in sorted(RAW.glob("new__*.json")):
        target = BEFORE / path.name
        if target.exists():
            path.unlink()  # already parked by an earlier attempt; keep the first
        else:
            shutil.move(str(path), str(target))
        moved += 1
    return moved


def load_before() -> dict:
    """The B4-3 answers, keyed the way the after run keys them."""
    out = {}
    for path in sorted(BEFORE.glob("new__*.json")):
        _, qid, assistant = path.stem.split("__")
        out[(qid, assistant)] = json.loads(path.read_text())
    return out


def main() -> int:
    if "--go" not in sys.argv:
        n = len(list(RAW.glob("new__*.json"))) or len(list(BEFORE.glob("new__*.json")))
        print(f"Would re-buy {n} new-site cells, about USD {n * 0.0087:.2f}.")
        print("The site must be DEPLOYED first: this reads the live Fly host, not")
        print("localhost, because a number belongs to the host it was taken on (L28).")
        print("Re-run with --go when the deploy is live.")
        return 0

    assistants.SLICE = "B4-4"
    # Park FIRST, always, then read. The earlier version read first and only
    # parked if the read came up empty, so a resumed run (some answers already
    # parked, the rest still live in raw_b4_3/) would have found a non-empty
    # "before", skipped the parking, and let the probe serve the un-parked cells
    # straight out of cache. It would have printed "0 up, 0 down" and looked like
    # a fix that changed nothing.
    parked = park_new_site_cells()
    before = load_before()
    print(f"parked {parked} answers, {len(before)} readable in {BEFORE.name}/\n")
    if not before:
        print("nothing to compare against; refusing to spend on a run with no before")
        return 2

    result = probe_b4.run()
    AFTER.write_text(json.dumps(result, ensure_ascii=False, indent=1))

    # Before beside after, per query, per assistant. Never averaged (B4-L16).
    rows, moved_up, moved_down = [], 0, 0
    for q in result["queries"]:
        for name, after in (q["answers"].get("new") or {}).items():
            if not isinstance(after, dict) or "score" not in after:
                continue
            b = before.get((q["id"], name))
            if not b or "score" not in b:
                continue
            rows.append({
                "query": q["id"], "assistant": name, "page": q["page_url"],
                "before_score": b["score"], "after_score": after["score"],
                "before_cite": b.get("would_cite"), "after_cite": after.get("would_cite"),
            })
            if after["score"] > b["score"]:
                moved_up += 1
            elif after["score"] < b["score"]:
                moved_down += 1

    (HERE / "before_after.json").write_text(json.dumps({
        "_what": "B4-3 against B4-4, per query and per assistant, never averaged",
        "_cells": len(rows), "_up": moved_up, "_down": moved_down, "rows": rows,
    }, ensure_ascii=False, indent=1))

    # `would_cite` is reported separately from `score` and is NOT treated as a
    # regression on its own. `recheck_flip.py` measured it: asked three more times
    # against an unchanged page, `fabric-ceiling` came back cite=true 1 of 3 on
    # Claude and 1 of 3 on ChatGPT, while `score` was 5 of 5 every single time.
    # So score is the count and would-cite is a judgement that moves on its own.
    # Printing a coin flip as a regression would be as wrong as hiding a real one.
    flips = [r for r in rows if r["before_cite"] and not r["after_cite"]]
    gained = [r for r in rows if not r["before_cite"] and r["after_cite"]]

    print(f"\n{len(rows)} comparable cells: {moved_up} up, {moved_down} DOWN, "
          f"{len(rows) - moved_up - moved_down} unchanged  (five-fact SCORE)")
    print(f"would-cite: {len(gained)} gained, {len(flips)} lost. Judgement, not a count.")
    for r in flips:
        print(f"  lost:   {r['assistant']:<8} {r['query']:<28} "
              f"score {r['before_score']}->{r['after_score']}  "
              f"{'SCORE HELD, re-ask before calling this a regression' if r['after_score'] >= r['before_score'] else 'SCORE ALSO FELL'}")
    if moved_down:
        print("\nREGRESSIONS, which B4-4 does not get to ship:")
        for r in rows:
            if r["after_score"] < r["before_score"]:
                print(f"  {r['query']:<34} {r['assistant']:<8} "
                      f"{r['before_score']} -> {r['after_score']}  {r['page']}")
    print(ledger.summary_line("B4-4"))
    return 1 if moved_down else 0


if __name__ == "__main__":
    raise SystemExit(main())
