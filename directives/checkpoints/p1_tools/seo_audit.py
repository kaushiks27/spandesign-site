#!/usr/bin/env python3
"""P-1: the whole audit, in one command, producing one report and one json.

    python3 seo_audit.py --label before
    python3 seo_audit.py --label after      # P-2, same script, comparable numbers (B3-L8)

WHAT IT RUNS, AND WHY EACH PIECE IS WHERE IT IS

  1. The two S-5 probes, unchanged (P1-4). `seo_sweep.py` asserts canonical,
     reciprocal hreflang, JSON-LD presence and OG on every published url;
     `legacy_urls.py` walks every old WordPress url and prints the whole redirect
     chain. Re-running beats rewriting: they already passed once, so a failure now
     is a regression and a pass is a row in the report either way.
  2. Access, structure and shape (`measure.py`) against the local production build.
  3. Lighthouse, split by host so each category is measured where it is honest
     (`lighthouse_run.py` explains the split).
  4. The AEO probe (`aeo_probe.py`) against our pages AND the live spandesign.nl,
     which is the before Michael actually has.

PRE-CONDITIONS, asserted rather than assumed:
  - a local PRODUCTION build is serving at --local with SITE_INDEXABLE=true and
    NEXT_PUBLIC_SITE_URL equal to that same origin (a dev server cannot carry a
    performance number, and a mismatched origin fails the canonical audit for a
    reason that has nothing to do with the site);
  - the fly host and spandesign.nl answer 200.
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import aeo_probe  # noqa: E402
import measure  # noqa: E402
from lighthouse_run import run_one  # noqa: E402
from targets import PAGE_TYPES, QUERIES  # noqa: E402

REPO = HERE.parents[2]
S5 = REPO / "directives/checkpoints/s5_tools"
OUT = REPO / "directives/02092026_landing_page"
FLY = "https://spandesign-site.fly.dev"
OLD = "https://spandesign.nl"


def preflight(local: str) -> None:
    """Refuse to produce a number that would be a fiction."""
    status, html, _ = measure.fetch(local + "/")
    assert status == 200, f"no server at {local} (got {status}). Start the production build first."
    assert 'content="index' in html, f"{local} serves noindex; run it with SITE_INDEXABLE=true"
    assert f'rel="canonical" href="{local}/"' in html, (
        f"{local} canonical does not match its own origin; rebuild with NEXT_PUBLIC_SITE_URL={local}")
    for host in (FLY, OLD):
        code = measure.fetch(host + "/")[0]
        assert code == 200, f"{host} returned {code}"
    print(f"preflight ok: {local} production+indexable, {FLY} and {OLD} up\n", flush=True)


def run_s5_probe(script: str, args: list[str]) -> dict:
    p = subprocess.run([sys.executable, str(S5 / script), *args], capture_output=True, text=True, timeout=900)
    tail = (p.stdout or "").strip().splitlines()
    return {"script": script, "args": args, "exit": p.returncode,
            "passed": p.returncode == 0, "tail": tail[-14:], "stderr": (p.stderr or "")[-400:]}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--label", default="before", choices=["before", "after"])
    ap.add_argument("--local", default="http://localhost:3100")
    ap.add_argument("--skip-lighthouse", action="store_true")
    ap.add_argument("--skip-aeo", action="store_true")
    a = ap.parse_args()

    preflight(a.local)
    r: dict = {"label": a.label, "run_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
               "local": a.local, "fly": FLY, "old": OLD}

    print("1/5 re-running the two S-5 probes", flush=True)
    r["s5_probes"] = [
        run_s5_probe("seo_sweep.py", [a.local, a.local]),
        run_s5_probe("legacy_urls.py", [a.local]),
    ]
    for p in r["s5_probes"]:
        print(f"  {p['script']:18} {'PASS' if p['passed'] else 'FAIL'}", flush=True)

    print("2/5 access, schema and shape", flush=True)
    r["measured"] = measure.run(a.local)
    ok = sum(1 for s in r["measured"]["schema"] if s["ok"])
    print(f"  schema: {ok}/{len(r['measured']['schema'])} page+language combinations complete", flush=True)

    print("3/5 lighthouse", flush=True)
    r["lighthouse"] = {}
    if not a.skip_lighthouse:
        # SEO, accessibility and best practices: the local production build.
        for kind, nl_path, en_path in PAGE_TYPES:
            for form in (False, True):
                key = f"local:{kind}:{'desktop' if form else 'mobile'}"
                r["lighthouse"][key] = run_one(a.local + nl_path, desktop=form)
                s = r["lighthouse"][key].get("scores", {})
                print(f"  {key:28} perf {s.get('performance')} a11y {s.get('accessibility')} "
                      f"bp {s.get('best-practices')} seo {s.get('seo')}", flush=True)
        # Performance over a real network, ours and the one Michael has today.
        #
        # ALL SEVEN page types on Fly, not a sample of two. The before-run measured
        # two, reported "LCP fails on 7 of 7" from the LOCAL numbers, and was
        # wrong on both counts (lesson L28). The gap list is judged on these rows,
        # so a missing row here is a page whose real speed nobody knows.
        network = [(f"fly:{kind}", FLY + nl_path) for kind, nl_path, _ in PAGE_TYPES]
        network += [("old:home", OLD + "/"), ("old:product", OLD + "/spanplafond/")]
        for name, url in network:
            r["lighthouse"][name] = run_one(url)
            s = r["lighthouse"][name].get("scores", {})
            print(f"  {name:28} perf {s.get('performance')} a11y {s.get('accessibility')} "
                  f"bp {s.get('best-practices')} seo {s.get('seo')}", flush=True)

    print("4/5 AEO probe", flush=True)
    r["aeo"] = {}
    if not a.skip_aeo:
        key = aeo_probe.api_key()
        ours, theirs = {}, {}
        for q in QUERIES:
            ours[q["id"]] = measure.check_shape(a.local, q=q).get("text", "")
            if q["legacy"]:
                status, html, _ = measure.fetch(q["legacy"], ua=measure.AI_AGENTS["ClaudeBot"])
                if status == 200:
                    theirs[q["id"]] = measure.extract(html)[0]
        r["aeo"] = {"new": aeo_probe.run(ours, "new", key), "old": aeo_probe.run(theirs, "old", key)}

    print("5/5 the old site's own baseline, then the report", flush=True)
    import legacy_facts  # noqa: PLC0415
    r["legacy"] = legacy_facts.run()
    print("5/5 writing the report", flush=True)
    (OUT / f"seo_audit_{a.label}.json").write_text(json.dumps(r, ensure_ascii=False, indent=1))
    from report import render  # noqa: PLC0415 - imported here so a render bug never loses a run
    (OUT / f"seo_audit_{a.label}.md").write_text(render(r))
    print(f"wrote seo_audit_{a.label}.json and seo_audit_{a.label}.md", flush=True)


if __name__ == "__main__":
    main()
