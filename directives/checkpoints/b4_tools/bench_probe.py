#!/usr/bin/env python3
"""B4-2: the two columns no paid endpoint gives, measured free and identically.

WHAT THIS ADDS AND WHY IT IS NOT IN bench_measure.py. DataForSEO can tell us how
fast a page is and how many links point at it. It cannot tell us the two things
site job 4 turns on: whether an AI assistant's crawler is allowed to read the page
at all, and whether the page publishes structured data an assistant can quote. Both
are answerable with an HTTP request and an HTML parse, so both are free, and free
means every domain gets the identical treatment with no budget argument.

THE AI-CRAWLER COLUMN IS A DIRECT MEASUREMENT, NOT AN INFERENCE. We do not read a
robots.txt and conclude what GPTBot would get. We send the request AS GPTBot and
record what came back, then read robots.txt separately and record what it says.
When those two disagree, both are printed: a site can allow a bot in robots.txt and
still have a CDN refuse it, which is exactly what two of these five domains do.

WHAT THIS IS NOT. A 403 to our request is evidence that this client, from this IP,
at this moment, was refused. It is not proof that OpenAI's own crawler is refused,
and the report says so. Naming the limit is the point; a measurement that overstates
its own reach is the thing B4-5 exists to avoid.
"""
from __future__ import annotations

import json
import sys
import time
import urllib.error
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import bench_measure as M  # noqa: E402
import bench_targets as T  # noqa: E402

HERE = Path(__file__).resolve().parent
CACHE = HERE / "raw_bench"
OUT = CACHE / "probe.json"

# The three crawlers that decide whether an assistant can quote a page, named
# exactly as `p1_tools/targets.py` names them so the two audits agree.
AGENTS = {
    "GPTBot": "Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko); compatible; "
              "GPTBot/1.2; +https://openai.com/gptbot",
    "ClaudeBot": "Mozilla/5.0 (compatible; ClaudeBot/1.0; +claudebot@anthropic.com)",
    "PerplexityBot": "Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko); compatible; "
                     "PerplexityBot/1.0; +https://perplexity.ai/perplexitybot",
}
BASELINE = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
            "(KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36")

TIMEOUT_S = 25
POLITE_DELAY_S = 1.0


def get(url: str, ua: str) -> dict:
    """One request, one honest record of what came back. Never raises."""
    req = urllib.request.Request(url, headers={
        "User-Agent": ua,
        "Accept": "text/html,application/xhtml+xml,*/*;q=0.8",
        "Accept-Language": "nl-NL,nl;q=0.9,en;q=0.8",
    })
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT_S) as r:
            body = r.read().decode("utf-8", errors="replace")
            return {"status": r.status, "bytes": len(body), "body": body,
                    "final_url": r.url, "error": None}
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")
        return {"status": e.code, "bytes": len(body), "body": body,
                "final_url": url, "error": None}
    except Exception as e:  # noqa: BLE001
        # A timeout is not a block and must not be printed as one.
        return {"status": None, "bytes": 0, "body": "", "final_url": url,
                "error": f"{type(e).__name__}: {e}"}


def robots_rules(domain_root: str) -> dict:
    """What robots.txt SAYS about each AI crawler, read but never trusted alone."""
    r = get(f"{domain_root}robots.txt", BASELINE)
    if r["status"] != 200:
        return {"fetched": False, "status": r["status"], "rules": {}}
    text = r["body"]
    blocks, current = {}, []
    for line in text.splitlines():
        line = line.split("#", 1)[0].strip()
        if not line:
            continue
        if ":" not in line:
            continue
        field, value = (x.strip() for x in line.split(":", 1))
        f = field.lower()
        if f == "user-agent":
            current = [value.lower()]
            blocks.setdefault(value.lower(), [])
        elif f in ("disallow", "allow") and current:
            for agent in current:
                blocks.setdefault(agent, []).append((f, value))
    rules = {}
    for name in list(AGENTS) + ["*"]:
        key = name.lower()
        entries = blocks.get(key)
        if entries is None:
            rules[name] = "no rule of its own" if key != "*" else "no wildcard block"
        else:
            disallowed_root = any(f == "disallow" and v == "/" for f, v in entries)
            rules[name] = "blocked from the whole site" if disallowed_root else "allowed"
    return {"fetched": True, "status": 200, "rules": rules,
            "bytes": r["bytes"]}


class _Tags(HTMLParser):
    r"""Pull the tags we need with a real parser, not a regex over attributes.

    THE BUG THIS REPLACES. The first version matched
    `type=["\']application/ld\+json["\']` and www.mvkantoor.nl writes its tag as
    `<script type=application/ld+json class=rank-math-schema>`, unquoted, which
    HTML permits. The regex found nothing and the probe reported that a
    competitor publishes no structured data at all. It publishes an Organization
    graph; we simply could not see it. A false zero about someone else's site is
    the cardinal sin with a different hat on, and the fix is not a cleverer
    regex, it is to stop parsing HTML attributes by hand.
    """

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.jsonld: list[str] = []
        self.hreflang: list[str] = []
        self.canonical: str | None = None
        self.description: str | None = None
        self.h1 = 0
        self._in_ld = False

    def handle_starttag(self, tag, attrs):
        a = {k.lower(): (v or "") for k, v in attrs}
        if tag == "script" and a.get("type", "").strip().lower() == "application/ld+json":
            self._in_ld = True
            self.jsonld.append("")
        elif tag == "link":
            rel = a.get("rel", "").lower()
            if a.get("hreflang"):
                self.hreflang.append(a["hreflang"].strip())
            if "canonical" in rel and a.get("href"):
                self.canonical = self.canonical or a["href"].strip()
        elif tag == "meta":
            if a.get("name", "").strip().lower() == "description":
                self.description = a.get("content", "")
        elif tag == "h1":
            self.h1 += 1

    def handle_endtag(self, tag):
        if tag == "script":
            self._in_ld = False

    def handle_data(self, data):
        if self._in_ld and self.jsonld:
            self.jsonld[-1] += data


def structured_data(html: str) -> dict:
    """Count the JSON-LD types a page publishes, and the other quotable signals.

    An assistant quotes what it can parse. A page with a `FAQPage` node answers a
    question in a form a model can lift; a page with none makes the model guess
    from prose. This counts what is THERE, and says nothing about whether Google
    would grant a rich result, which is a different claim and not measured here.
    """
    parser = _Tags()
    try:
        parser.feed(html)
    except Exception:  # noqa: BLE001
        pass
    types, invalid = [], 0
    for block in parser.jsonld:
        block = block.strip()
        if not block:
            continue
        try:
            parsed = json.loads(block)
        except Exception:  # noqa: BLE001
            invalid += 1
            continue
        stack = [parsed]
        while stack:
            node = stack.pop()
            if isinstance(node, list):
                stack.extend(node)
            elif isinstance(node, dict):
                ty = node.get("@type")
                if isinstance(ty, str):
                    types.append(ty)
                elif isinstance(ty, list):
                    types.extend(x for x in ty if isinstance(x, str))
                for key in ("@graph", "mainEntity", "itemListElement"):
                    if key in node:
                        stack.append(node[key])
    return {
        "jsonld_blocks": len([b for b in parser.jsonld if b.strip()]),
        "jsonld_invalid": invalid,
        "schema_types": sorted(set(types)),
        "schema_type_count": len(set(types)),
        "hreflang_values": sorted(set(parser.hreflang)),
        "h1_count": parser.h1,
        "meta_description": bool((parser.description or "").strip()),
        "meta_description_length": len((parser.description or "").strip()),
        "canonical": parser.canonical,
    }


def probe(s: dict) -> dict:
    root = f"https://{s['host']}/"
    print(f"  {s['host']}")
    base = get(root, BASELINE)
    time.sleep(POLITE_DELAY_S)
    agents = {}
    for name, ua in AGENTS.items():
        r = get(root, ua)
        agents[name] = {"status": r["status"], "bytes": r["bytes"],
                        "error": r["error"]}
        print(f"    as {name:<14} -> {r['status'] or r['error']}")
        time.sleep(POLITE_DELAY_S)
    rb = robots_rules(root)

    # Structured data is only read off a page the server actually served. Parsing
    # a 403 challenge page would report "zero schema types" for a site that
    # publishes plenty, which is the same class of error as scoring a block page.
    if base["status"] == 200:
        sd = structured_data(base["body"])
        sd["_read_from"] = "the home page, HTTP 200"
    else:
        sd = {"_unmeasured": f"the home page returned HTTP {base['status']} to "
                             f"this client, so there is no page to parse"}
    print(f"    baseline {base['status']}, "
          f"schema types {sd.get('schema_type_count', 'n/a')}, "
          f"robots.txt {'read' if rb['fetched'] else 'not read'}")
    return {
        "host": s["host"],
        "kind": s["kind"],
        "_pulled": T.PULL_DATE,
        "_method": "direct HTTP from this machine, one request per user agent",
        "baseline": {"status": base["status"], "bytes": base["bytes"],
                     "final_url": base["final_url"], "error": base["error"],
                     "user_agent": "a current desktop Chrome string"},
        "ai_agents": agents,
        "robots_txt": rb,
        "structured_data": sd,
    }


def main() -> int:
    subs = M.subjects()
    print(f"B4-2 free probe over {len(subs)} domains: "
          f"AI-crawler access and structured data\n")
    out = {
        "_what": "What each domain serves to an AI crawler, and what structured "
                 "data its home page publishes. Free, direct, identical method.",
        "_pulled": T.PULL_DATE,
        "_caveat": "A 403 here proves this client was refused from this IP at this "
                   "time. It does not prove OpenAI's or Anthropic's own crawler is "
                   "refused, and no row in the report claims that it does.",
        "_agents": AGENTS,
        "domains": [probe(s) for s in subs],
    }
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1))
    print(f"\n  wrote {OUT.relative_to(HERE)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
