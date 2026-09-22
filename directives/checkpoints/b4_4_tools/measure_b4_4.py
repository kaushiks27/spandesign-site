#!/usr/bin/env python3
"""B4-4: the two things B4-4 fixed, measured with B4-3's own instrument.

WHY IT IMPORTS RATHER THAN REIMPLEMENTS. The before numbers came out of
`b4_3_tools/pages_b4.py` and `b4_tools/bench_probe.py`. A second implementation
of "count the schema types" or "read the main text" would produce a number that
is not comparable with the one it is printed next to, which is the whole failure
mode B3-L8 and L1 exist to stop. So the extractor and the JSON-LD parser are
imported unchanged, and this file only asks them about a different host.

TWO SCHEMA COUNTS, AND THE REASON THEY DIFFER. `pages_b4.ld_types` flattens the
`@graph` and stops. `bench_probe.structured_data` also descends into
`itemListElement` and `mainEntity`, so it sees the `ListItem` inside a
`BreadcrumbList` and the `Question` inside an `FAQPage`. On the home page the two
disagree by one, and the "2 against 4 and 5" in known issue #20 came from
`bench_probe`. So THAT is the count the before/after row uses, and both are
printed here rather than one being quietly chosen. Comparing a number to one its
own instrument did not produce is how B4-2 nearly published a false zero (L41).

HOST IS AN ARGUMENT, NOT A CONSTANT. Localhost is not a host anyone visits
(L28), so the number that goes in front of Michael is taken from the Fly host.
Localhost is allowed here only to see a change before it is deployed, and the
output always says which host it read.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "b4_3_tools"))
sys.path.insert(0, str(HERE.parent / "p1_tools"))

from page_text import extract  # noqa: E402
import pages_b4  # noqa: E402

sys.path.insert(0, str(HERE.parent / "b4_tools"))
import bench_probe  # noqa: E402

# The four pages known issue #21 names, plus two that already passed, so a
# regression on a page we did not touch would show up rather than go unasked.
PATHS = [
    "/akoestische-oplossingen/",
    "/en/acoustic-solutions/",
    "/branches/zwembad/",
    "/en/sectors/swimming-pool/",
    "/spanplafond/",
    "/branches/kantoor/",
    "/",
    "/en/",
]

EMAIL = re.compile(r"[\w.+-]+@[\w.-]+")


def measure(host: str) -> dict:
    rows = []
    for path in PATHS:
        url = host.rstrip("/") + path
        status, html = pages_b4.fetch(url)
        if status != 200:
            rows.append({"path": path, "status": status, "_unmeasured": "not 200"})
            continue
        text, _, _ = extract(html)
        types, bad = pages_b4.ld_types(html)
        bench = bench_probe.structured_data(html)
        # The name as an assistant would find it: inside <main>, with every email
        # address removed first, because the local part of info@spandesign.nl is
        # exactly what these four pages were counting as a mention.
        prose = EMAIL.sub(" ", text)
        rows.append({
            "path": path,
            "status": status,
            "name_in_prose": len(re.findall(r"SPANdesign", prose, re.I)),
            "name_including_email": len(re.findall(r"SPANdesign", text, re.I)),
            # The issue #20 row. Same parser that produced the before numbers.
            "schema_types": bench["schema_types"],
            "schema_type_count": bench["schema_type_count"],
            # The graph-only view, kept so the two are never silently conflated.
            "schema_types_graph_only": types,
            "schema_type_count_graph_only": len(types),
            "jsonld_blocks": bench["jsonld_blocks"],
            "unparseable_ld_blocks": bad + bench["jsonld_invalid"],
            "words": len(text.split()),
        })
    return {"host": host, "pages": rows}


def main() -> int:
    host = sys.argv[1] if len(sys.argv) > 1 else "https://spandesign-site.fly.dev"
    out = measure(host)
    print(f"read from {host}\n")
    print(f"{'page':<32} {'name in prose':>13} {'schema types':>13}  types "
          f"(bench_probe method, the one issue #20 used)")
    for r in out["pages"]:
        if "_unmeasured" in r:
            print(f"{r['path']:<32} {'HTTP ' + str(r['status']):>13}")
            continue
        print(f"{r['path']:<32} {r['name_in_prose']:>13} {r['schema_type_count']:>13}  "
              f"{','.join(r['schema_types'])}")
    (HERE / f"measured_{host.split('//')[-1].replace(':', '_').replace('/', '')}.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
