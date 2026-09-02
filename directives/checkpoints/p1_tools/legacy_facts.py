#!/usr/bin/env python3
"""P-1: the SEO baseline of the site Michael has today, measured rather than assumed.

This is the "before" that matters to him. It is kept apart from the main audit
because it describes a site we do not control and cannot fix: it is context for
the go-live decision, not a gap list.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from measure import AI_AGENTS, extract, fetch, ld_nodes, words  # noqa: E402

OLD = "https://spandesign.nl"
# Slugs the new site publishes in English. On the old site they should 404,
# which is the whole argument for the English half of the new site.
EN_PROBES = ["/en/", "/english/", "/stretch-ceiling/", "/acoustic-solutions/", "/sectors/swimming-pool/"]
PAGES = ["/", "/spanplafond/", "/akoestische-oplossingen/", "/contact/"]


def run() -> dict:
    out: dict = {"base": OLD, "pages": {}, "english": {}, "robots": {}, "crawlers": {}}

    status, body, _ = fetch(f"{OLD}/robots.txt")
    out["robots"] = {
        "status": status,
        "body": body[:600],
        "names_ai_crawlers": [a for a in AI_AGENTS if re.search(rf"User-agent:\s*{re.escape(a)}", body, re.I)],
        "has_sitemap": "sitemap:" in body.lower(),
    }

    status, body, _ = fetch(f"{OLD}/llms.txt")
    out["llms_txt_status"] = status

    for p in EN_PROBES:
        code, _, headers = fetch(f"{OLD}{p}")
        out["english"][p] = {"status": code, "location": headers.get("Location")}

    for p in PAGES:
        code, html, _ = fetch(f"{OLD}{p}", ua=AI_AGENTS["ClaudeBot"])
        if code != 200:
            out["pages"][p] = {"status": code}
            continue
        text, headings, has_main = extract(html)
        lang = re.search(r'<html[^>]*\blang="([^"]+)"', html)
        canon = re.search(r'rel="canonical"\s+href="([^"]+)"', html)
        out["pages"][p] = {
            "status": code,
            "html_lang": lang.group(1) if lang else None,
            "canonical": canon.group(1) if canon else None,
            "hreflang_count": len(re.findall(r'hreflang="', html)),
            "ld_types": sorted({str(n.get("@type")) for n in ld_nodes(html)}),
            "has_main_landmark": has_main,
            "words": words(text),
            "headings": len(headings),
            "og_image": bool(re.search(r'property="og:image"', html)),
        }
    return out


if __name__ == "__main__":
    print(json.dumps(run(), ensure_ascii=False, indent=1))
