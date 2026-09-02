#!/usr/bin/env python3
"""P-1: Lighthouse, run where each category is honest.

THE TRAP THIS AVOIDS. Three different hosts answer three different questions and
mixing them up produces a number that means nothing:

  local production build, SITE_INDEXABLE=true   SEO + accessibility + best practices
      The fly.dev host serves `noindex` on purpose (lib/seo.ts), so auditing SEO
      there would score the staging decision instead of the SEO work. A `next dev`
      server is slow by construction, so it can never carry a performance number.
  the live fly.dev host                          performance
      A production build over a real network, which is what a visitor gets.
  the live spandesign.nl                         both, as the before
      What Michael has today.

Every run is mobile emulation unless `--desktop`, because 375px is the width
Michael approves on and the width most of his buyers arrive at.
"""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

CATEGORIES = ["performance", "accessibility", "best-practices", "seo"]
LH = ["pnpm", "dlx", "lighthouse@13.4.1"]
CHROME_FLAGS = "--headless=new --no-sandbox --disable-gpu --disable-dev-shm-usage"


def run_one(url: str, desktop: bool = False, timeout: int = 300) -> dict:
    """One Lighthouse run. Returns the four scores plus the metrics that explain them."""
    out = Path(tempfile.mkdtemp(prefix="lh_")) / "report.json"
    cmd = LH + [
        url,
        "--output=json", f"--output-path={out}",
        "--only-categories=" + ",".join(CATEGORIES),
        f"--chrome-flags={CHROME_FLAGS}",
        "--quiet", "--max-wait-for-load=45000",
    ]
    if desktop:
        cmd.append("--preset=desktop")
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return {"url": url, "error": f"timed out after {timeout}s"}
    if not out.exists():
        return {"url": url, "error": (proc.stderr or proc.stdout or "no report")[-400:]}

    data = json.loads(out.read_text())
    shutil.rmtree(out.parent, ignore_errors=True)

    scores = {}
    for key, cat in data.get("categories", {}).items():
        scores[key] = round(cat["score"] * 100) if cat.get("score") is not None else None

    audits = data.get("audits", {})
    def num(k):
        return audits.get(k, {}).get("numericValue")

    # Only the audits that failed, so the report can say what to fix rather than
    # only what the score was. Informative and manual audits are not failures.
    failed = []
    for key, cat in data.get("categories", {}).items():
        for ref in cat.get("auditRefs", []):
            a = audits.get(ref["id"], {})
            if a.get("score") is not None and a["score"] < 1 and a.get("scoreDisplayMode") not in ("informative", "manual", "notApplicable"):
                failed.append({"category": key, "id": ref["id"], "title": a.get("title", ""), "weight": ref.get("weight", 0)})
    failed.sort(key=lambda f: -f["weight"])

    return {
        "url": url,
        "form_factor": "desktop" if desktop else "mobile",
        "scores": scores,
        "metrics": {
            "LCP_ms": num("largest-contentful-paint"),
            "CLS": num("cumulative-layout-shift"),
            "TBT_ms": num("total-blocking-time"),
            "FCP_ms": num("first-contentful-paint"),
            "SI_ms": num("speed-index"),
            "transfer_bytes": num("total-byte-weight"),
        },
        "failed_audits": failed[:14],
    }


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--desktop"]
    print(json.dumps(run_one(args[0], desktop="--desktop" in sys.argv), indent=1))
