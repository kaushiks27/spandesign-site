#!/usr/bin/env python3
"""B4-3: fetch every page the query set points at, once, and say what is on it.

WHICH HOST, AND WHY IT MATTERS. Everything here reads the LIVE Fly host, because
a number belongs to the host it was taken on and localhost is not a host anyone
visits (L28). The consequence is that three things will read as failures and are
not: the preview serves `noindex`, its robots.txt disallows everything, and its
sitemap is empty. All three are deliberate, they are gated on SITE_INDEXABLE, and
they flip at go-live. They are recorded as `by_design` so no table can print them
as a defect.

THE SCHEMA READ USES A PARSER, NOT A REGEX. B4-2 published that a competitor had
no structured data because a regex wanted quoted attributes and that site writes
them unquoted, which HTML permits (L43). The same regex still sits in P-1's
`measure.py`. It happens to work on our own pages because Next quotes its
attributes, but a check that is only right by luck is not a check, so this module
carries a parser and B4-4 inherits it.

CRAWLER ACCESS IS A REAL FETCH UNDER THE REAL TOKEN, not a robots.txt reading. A
site can allow a bot in robots and block it at the edge, and only the fetch knows.
"""
from __future__ import annotations

import json
import re
import sys
import urllib.error
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "p1_tools"))

from page_text import extract, words  # noqa: E402
from queries_b4 import ALL, FLY, OLD  # noqa: E402

TIMEOUT = 45
BROWSER_UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
              "(KHTML, like Gecko) Chrome/141.0 Safari/537.36")
AI_AGENTS = {
    "GPTBot": "Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko); compatible; GPTBot/1.2; +https://openai.com/gptbot",
    "ClaudeBot": "Mozilla/5.0 (compatible; ClaudeBot/1.0; +claudebot@anthropic.com)",
    "PerplexityBot": "Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko); compatible; PerplexityBot/1.0; +https://perplexity.ai/perplexitybot",
}


def fetch(url: str, ua: str = BROWSER_UA) -> tuple[int, str]:
    req = urllib.request.Request(url, headers={"User-Agent": ua, "Accept": "text/html,*/*"})
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
            return r.status, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace") if e.fp else ""
    except Exception as e:  # noqa: BLE001 - a dead host is a result, not a crash
        return 0, f"{type(e).__name__}: {e}"


class _LdScripts(HTMLParser):
    """Collect every application/ld+json payload. Attribute quoting is irrelevant
    to a parser, which is the entire reason this exists instead of a regex (L43)."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.blocks: list[str] = []
        self._grab = False
        self._buf: list[str] = []

    def handle_starttag(self, tag, attrs):
        if tag == "script":
            a = {k.lower(): (v or "") for k, v in attrs}
            if a.get("type", "").strip().lower() == "application/ld+json":
                self._grab, self._buf = True, []

    def handle_data(self, data):
        if self._grab:
            self._buf.append(data)

    def handle_endtag(self, tag):
        if tag == "script" and self._grab:
            self.blocks.append("".join(self._buf))
            self._grab = False


def ld_types(html: str) -> tuple[list[str], int]:
    """(sorted @type names, unparseable block count). @graph flattened."""
    p = _LdScripts()
    p.feed(html)
    types: set[str] = set()
    bad = 0
    for block in p.blocks:
        try:
            data = json.loads(block)
        except json.JSONDecodeError:
            bad += 1
            continue
        nodes = data.get("@graph", [data]) if isinstance(data, dict) else data
        for node in nodes if isinstance(nodes, list) else [nodes]:
            if isinstance(node, dict):
                t = node.get("@type")
                for one in (t if isinstance(t, list) else [t]):
                    if one:
                        types.add(str(one))
    return sorted(types), bad


QUESTION_HEADING = re.compile(
    r"^(wat|hoe|waarom|wanneer|welke|welk|wie|waar|kan|kun|kunt|moet|is|zijn|heeft|hebben|"
    r"what|how|why|when|which|who|where|can|are|should|does|do)\b", re.I)


def page_facts(url: str) -> dict:
    """Everything readable off one page with no model and no browser."""
    status, html = fetch(url)
    if status != 200:
        return {"url": url, "status": status, "reachable": False, "text": ""}
    text, headings, _ = extract(html)
    types, unparseable = ld_types(html)
    heading_texts = [h[1] for h in headings]
    return {
        "url": url,
        "status": status,
        "reachable": True,
        "text": text,
        "words": words(text),
        "headings": len(heading_texts),
        "question_headings": sum(
            1 for h in heading_texts if h.strip().endswith("?") or QUESTION_HEADING.match(h.strip())),
        "schema_types": types,
        "schema_count": len(types),
        "schema_unparseable_blocks": unparseable,
        "noindex": 'content="noindex' in html or "content='noindex" in html,
        "has_canonical": 'rel="canonical"' in html or "rel='canonical'" in html,
    }


def crawler_access(base: str, probe_path: str) -> dict:
    """What each AI crawler is actually served, plus what robots says it may have."""
    status, robots = fetch(f"{base}/robots.txt")
    out = {
        "robots_status": status,
        "robots_disallow_all": bool(re.search(r"^\s*Disallow:\s*/\s*$", robots, re.M)),
        "robots_names_agent": {a: bool(re.search(rf"^\s*User-agent:\s*{re.escape(a)}\s*$", robots, re.M | re.I))
                               for a in AI_AGENTS},
        "robots_has_sitemap": "sitemap:" in robots.lower(),
        "agents": {},
    }
    for agent, ua in AI_AGENTS.items():
        s, html = fetch(f"{base}{probe_path}", ua=ua)
        text = extract(html)[0] if s == 200 else ""
        out["agents"][agent] = {"status": s, "words": words(text), "served": s == 200}
    return out


def sitemap_urls(base: str) -> dict:
    status, body = fetch(f"{base}/sitemap.xml")
    return {"status": status, "urls": len(re.findall(r"<loc>", body))}


def run() -> dict:
    """Fetch every distinct page once. Query rows share pages, so this is 13 fetches."""
    ours = sorted({q["page_url"] for q in ALL})
    theirs = sorted({q["legacy"] for q in ALL if q["legacy"]})

    pages: dict[str, dict] = {}
    for url in ours + theirs:
        pages[url] = page_facts(url)
        f = pages[url]
        state = f"{f['words']} words, {f['schema_count']} schema types" if f["reachable"] else f"UNREACHABLE {f['status']}"
        print(f"  {url:<62} {state}", flush=True)

    probe = ALL[0]["page"]
    site = {
        "fly": {
            "crawler_access": crawler_access(FLY, probe),
            "sitemap": sitemap_urls(FLY),
            # SITE_INDEXABLE is false on the preview on purpose. Saying so here is
            # what stops B4-5 printing a deliberate setting as a defect.
            "by_design": [
                "noindex on every page: the preview must not be indexed before go-live",
                "robots.txt Disallow: / for the same reason",
                "an empty sitemap.xml is the same switch, not a missing sitemap",
            ],
        },
        "old": {
            "crawler_access": crawler_access(OLD, "/spanplafond/"),
            "sitemap": sitemap_urls(OLD),
            "by_design": [],
        },
    }
    return {"pages": pages, "site": site}


if __name__ == "__main__":
    r = run()
    print()
    for host, s in r["site"].items():
        ca = s["crawler_access"]
        served = ", ".join(f"{a} {'200' if d['served'] else d['status']}" for a, d in ca["agents"].items())
        print(f"{host}: robots disallow-all={ca['robots_disallow_all']}  "
              f"sitemap {s['sitemap']['urls']} urls  served: {served}")
