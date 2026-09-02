#!/usr/bin/env python3
"""Fold the old-site baseline into a finished run and re-render the report.

Needed once, on 02-09-2026: `legacy_facts.py` was written while the before-run was
already in flight, and a running Python process does not pick up an edited import.
Re-running the whole audit to add one section would have thrown away 20 minutes of
Lighthouse for no new information. Harmless afterwards: it is idempotent.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import legacy_facts  # noqa: E402
from report import render  # noqa: E402

OUT = HERE.parents[2] / "directives/02092026_landing_page"

label = sys.argv[1] if len(sys.argv) > 1 else "before"
src = OUT / f"seo_audit_{label}.json"
data = json.loads(src.read_text())
if "legacy" not in data:
    print("measuring the old site...", flush=True)
    data["legacy"] = legacy_facts.run()
    src.write_text(json.dumps(data, ensure_ascii=False, indent=1))
(OUT / f"seo_audit_{label}.md").write_text(render(data))
print(f"re-rendered seo_audit_{label}.md")
