#!/usr/bin/env python3
"""B4-3: the full matrix. 36 queries x 3 assistants x our page and the old one.

WHAT THIS SIMULATES. An assistant answering a Dutch buyer's search fetches a few
pages and writes from them. If the page it fetched does not carry the company, the
place, the product, a named piece of proof and a way to make contact, the answer
either does not name us or is not written from our page at all. That is the whole
of the site's fourth job, and P-1 measured it with one model. Three vendors
disagree about prose, so one vendor's opinion was never enough to put in front of
Michael. B4-L16 is that objection answered.

THE OLD SITE IS THE BEFORE, AND IT IS A SHORT COLUMN ON PURPOSE. Only 14 of the
36 queries have any page on spandesign.nl to point at, because the old site
publishes four product pages, no sector pages and no English. The 22 empty cells
are not missing data. They are the finding, and the report prints them as
"the old site has no page for this query" rather than as a blank.

EVERY RESPONSE IS CACHED BEFORE IT IS SCORED. A rerun costs nothing, and a bug in
the scoring cannot destroy an answer we paid for (L40).
"""
from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "b4_tools"))

import assistants  # noqa: E402
import ledger  # noqa: E402
import pages_b4  # noqa: E402
from queries_b4 import ALL, PROVENANCE  # noqa: E402

RAW = HERE / "raw_b4_3"
RAW.mkdir(exist_ok=True)


def cached(site: str, qid: str, assistant: str, make) -> dict:
    path = RAW / f"{site}__{qid}__{assistant}.json"
    if path.exists():
        r = json.loads(path.read_text())
        r["_cached"] = True
        return r
    r = make()
    path.write_text(json.dumps(r, ensure_ascii=False, indent=1))
    r["_cached"] = False
    return r


def run(page_data: dict | None = None) -> dict:
    env = ledger.load_env()
    if page_data is None:
        print("fetching pages", flush=True)
        page_data = pages_b4.run()
    pages = page_data["pages"]

    out: dict = {
        "_what": "B4-3: our site and spandesign.nl, read by three AI assistants on B4-1's query set",
        "_generated": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "_provenance": PROVENANCE,
        "_assistants": {k: dict(v) for k, v in assistants.ASSISTANTS.items()},
        "_scoring": ("Five facts an answer needs before it is worth citing, counted not judged: "
                     "the supplier's name, the location, the product, a named real project, "
                     "and how to get in touch. Imported unchanged from p1_tools/aeo_probe.py."),
        "site": page_data["site"],
        "pages": {u: {k: v for k, v in f.items() if k != "text"} for u, f in pages.items()},
        "queries": [],
    }

    total = 0
    for q in ALL:
        row = dict(q)
        row["answers"] = {"new": {}, "old": {}}

        for site, url in (("new", q["page_url"]), ("old", q["legacy"])):
            if not url:
                row["answers"][site] = {"no_page": "spandesign.nl publishes no page for this query"}
                continue
            facts = pages.get(url, {})
            if not facts.get("reachable"):
                row["answers"][site] = {"unreachable": f"{url} returned {facts.get('status')}"}
                continue
            prompt = assistants.build_prompt(q["query"], q["intent"], facts["text"])
            for name in assistants.ASSISTANTS:
                r = cached(site, q["id"], name,
                           lambda n=name: assistants.ask(
                               n, prompt, env, note=f"B4-3 {site}:{q['id']}:{n}"))
                row["answers"][site][name] = r
                total += 1
                if not r.get("_cached"):
                    mark = "UNREACHED" if "unreached" in r else (
                        f"{r['score']}/5 {'cite' if r.get('would_cite') else 'no-cite'}")
                    print(f"  {site:<3} {q['id']:<34} {name:<8} {mark}", flush=True)
        out["queries"].append(row)

    out["_calls_in_matrix"] = total
    out["_spend"] = ledger.totals("B4-3")
    return out


if __name__ == "__main__":
    result = run()
    (HERE / "probe_b4.json").write_text(json.dumps(result, ensure_ascii=False, indent=1))
    print(f"\n{result['_calls_in_matrix']} cells")
    print(ledger.summary_line("B4-3"))
