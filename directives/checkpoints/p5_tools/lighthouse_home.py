#!/usr/bin/env python3
"""
P-4's number for the home page, after P-3b's pile and P-5's hero (B3-L14).

WHY NOT p1_tools/lighthouse_run.py UNCHANGED. That runner passes --disable-gpu,
which makes WebGL unavailable, so HeroLens's own gate declines to mount and the
run would score a page no desktop visitor receives - a performance number for a
hero that was never there. Desktop is therefore run with software GL so the
scene really loads and its 648 KB is really paid for.

Mobile is run with the stock flags on purpose: the scene is gated off touch
devices by design, so a phone genuinely never loads it and the mobile number is
honest as it stands. That is the number B3-L14 gates P-4 on.
"""
import json, pathlib, subprocess, sys, tempfile

LH = ["pnpm", "dlx", "lighthouse@13.4.1"]
URL = "https://spandesign-site.fly.dev/"
BASE = "--headless=new --no-sandbox --disable-dev-shm-usage"
RUNS = [
    ("mobile  (scene gated off, as designed)", False, BASE + " --disable-gpu"),
    ("desktop (scene actually running)", True, BASE + " --enable-unsafe-swiftshader --use-gl=angle --use-angle=swiftshader"),
]

for label, desktop, flags in RUNS:
    out = pathlib.Path(tempfile.mkdtemp(prefix="lh5_")) / "r.json"
    cmd = LH + [URL, "--output=json", f"--output-path={out}",
                "--only-categories=performance,accessibility,best-practices",
                f"--chrome-flags={flags}", "--quiet"]
    if desktop:
        cmd.append("--preset=desktop")
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=600)
    if not out.exists():
        print(f"{label}: FAILED\n{r.stderr[-600:]}")
        continue
    d = json.loads(out.read_text())
    c, a = d["categories"], d["audits"]
    def s(k): return round((c[k]["score"] or 0) * 100)
    def m(k): return a[k]["displayValue"] if k in a else "-"
    print(f"\n== {label}")
    print(f"   performance {s('performance')}   accessibility {s('accessibility')}   "
          f"best-practices {s('best-practices')}")
    for k in ("first-contentful-paint", "largest-contentful-paint",
              "total-blocking-time", "cumulative-layout-shift", "speed-index"):
        print(f"     {k:26s} {m(k)}")
    lcp = a.get("largest-contentful-paint-element", {})
    items = (lcp.get("details", {}) or {}).get("items", [])
    if items:
        node = (items[0].get("items", [{}])[0] or {}).get("node", {})
        print(f"     LCP element: {str(node.get('snippet',''))[:90]}")
