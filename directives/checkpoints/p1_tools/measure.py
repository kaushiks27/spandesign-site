#!/usr/bin/env python3
"""P-1: everything that can be measured off the HTML, with no model and no browser.

Three groups, and they answer three different questions:

  ACCESS      may an AI crawler fetch this at all?          (robots + a real fetch under its own token)
  STRUCTURE   is the machine-readable layer eligible?       (schema required fields, not just "a block exists")
  SHAPE       is the answer extractable once fetched?       (the AEO half a model cannot be trusted to grade)

The SHAPE checks are deliberately structural. A model's opinion of our copy is the
other half of the measurement (aeo_probe.py) and it is a judgement; these are counts,
so a fix can be aimed at one of them and the after-run proves it moved (B3-L8).
"""
from __future__ import annotations

import json
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from page_text import extract, words  # noqa: E402
from targets import AI_AGENTS, PAGE_TYPES, QUERIES, REQUIRED_SCHEMA  # noqa: E402

REPO = Path(__file__).resolve().parents[3]
TIMEOUT = 30
BROWSER_UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0 Safari/537.36"

# Dutch and English question openers. A heading that opens with one of these, or
# ends in a question mark, is the shape an AI answer can lift whole.
QUESTION_OPENERS = re.compile(
    r"^(wat|hoe|waarom|wanneer|welke|welk|wie|waar|kan|kun|kunt|moet|is|zijn|heeft|hebben|doet|does|do|what|how|why|when|which|who|where|can|is|are|should|will)\b",
    re.I,
)
STOPWORDS = {"de", "het", "een", "en", "of", "voor", "in", "op", "the", "a", "an", "and", "or", "for", "of"}


def fetch(url: str, ua: str = BROWSER_UA) -> tuple[int, str, dict]:
    req = urllib.request.Request(url, headers={"User-Agent": ua, "Accept": "text/html,*/*"})
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
            return r.status, r.read().decode("utf-8", "replace"), dict(r.headers)
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace") if e.fp else "", dict(e.headers or {})
    except Exception as e:  # noqa: BLE001 - a dead host is a result, not a crash
        return 0, f"{type(e).__name__}: {e}", {}


def ld_nodes(html: str) -> list[dict]:
    """Every JSON-LD node on the page, @graph flattened."""
    out: list[dict] = []
    for block in re.findall(r'<script[^>]+application/ld\+json[^>]*>(.*?)</script>', html, re.S | re.I):
        try:
            data = json.loads(block)
        except json.JSONDecodeError:
            out.append({"@type": "__UNPARSEABLE__"})
            continue
        for node in (data.get("@graph", [data]) if isinstance(data, dict) else data):
            if isinstance(node, dict):
                out.append(node)
    return out


def project_names() -> list[str]:
    """The 36 real project names, read from the file the site itself renders.

    The key is `items` / `display_name`. It was `projects` / `name` in my first
    draft, which silently returned an empty list and scored every page as naming
    no project (L25: a probe that measures the wrong thing reports the opposite of
    the truth). The assert below is why that cannot happen twice.
    """
    data = json.loads((REPO / "app/content/projects.json").read_text())
    names = [str(r["display_name"]) for r in data["items"] if r.get("display_name")]
    assert len(names) == data["_total"] == 36, f"expected 36 project names, read {len(names)}"
    return names


# --------------------------------------------------------------------------- ACCESS

def check_access(base: str) -> dict:
    """Can the named AI crawlers fetch a real page, and does robots let them?"""
    out: dict = {"robots": {}, "agents": {}, "llms_txt": {}}

    status, body, _ = fetch(f"{base}/robots.txt")
    out["robots"] = {
        "status": status,
        "disallow_all": bool(re.search(r"^\s*Disallow:\s*/\s*$", body, re.M)),
        "named": {a: bool(re.search(rf"^\s*User-Agent:\s*{re.escape(a)}\s*$", body, re.M | re.I)) for a in AI_AGENTS},
        "has_sitemap": "sitemap:" in body.lower(),
        "body": body[:2000],
    }

    status, body, _ = fetch(f"{base}/llms.txt")
    out["llms_txt"] = {
        "status": status,
        "words": words(body),
        # A preview host publishes a stub on purpose; say so rather than scoring it.
        "is_stub": "not published" in body.lower(),
        "lists_urls": len(re.findall(r"https?://", body)),
    }

    # A real fetch under each crawler's own token, on the page a query would land on.
    probe = QUERIES[0]["page"]
    for agent, ua in AI_AGENTS.items():
        status, html, _ = fetch(f"{base}{probe}", ua=ua)
        text, _, _ = extract(html) if status == 200 else ("", [], False)
        out["agents"][agent] = {"status": status, "words": words(text)}
    return out


# --------------------------------------------------------------------------- STRUCTURE

def check_schema(base: str) -> list[dict]:
    """Per page type and language: are the required fields on the required @types?

    Google drops a node that parses but is missing a required field, so counting
    blocks would have scored our intent instead of our eligibility.
    """
    rows: list[dict] = []
    for kind, nl_path, en_path in PAGE_TYPES:
        for lang, path in (("nl", nl_path), ("en", en_path)):
            status, html, _ = fetch(f"{base}{path}")
            nodes = ld_nodes(html)
            by_type: dict[str, dict] = {}
            for n in nodes:
                t = n.get("@type")
                if isinstance(t, list):
                    t = t[0] if t else None
                if isinstance(t, str):
                    by_type.setdefault(t, n)
            missing: list[str] = []
            for want_type, want_fields in REQUIRED_SCHEMA[kind].items():
                if want_type not in by_type:
                    missing.append(f"{want_type} (absent)")
                    continue
                for f in want_fields:
                    if not by_type[want_type].get(f):
                        missing.append(f"{want_type}.{f}")
            rows.append({
                "kind": kind, "lang": lang, "path": path, "status": status,
                "types": sorted(by_type), "unparseable": any(n.get("@type") == "__UNPARSEABLE__" for n in nodes),
                "missing": missing, "ok": status == 200 and not missing,
            })
    return rows


# --------------------------------------------------------------------------- SHAPE

def check_shape(base: str, url_override: str | None = None, q: dict | None = None,
                names: list[str] | None = None) -> dict:
    """The seven extractability checks, on the page a query should win."""
    names = names or project_names()
    url = url_override or f"{base}{q['page']}"
    status, html, _ = fetch(url, ua=AI_AGENTS["ClaudeBot"])
    if status != 200:
        return {"url": url, "status": status, "score": 0, "checks": {}, "words": 0, "headings": []}

    text, headings, has_main = extract(html)
    body = text.lower()
    first120 = " ".join(text.split()[:120]).lower()

    terms = [w for w in re.findall(r"\w+", q["query"].lower()) if w not in STOPWORDS]
    covered = sum(1 for t in terms if t in first120)

    heads = [h for _, h in headings]
    question_heads = [h for h in heads if h.strip().endswith("?") or QUESTION_OPENERS.match(h.strip())]
    faq_here = any(n.get("@type") == "FAQPage" for n in ld_nodes(html))

    checks = {
        # 1. Does the top of the page answer the thing that was asked?
        "answers_in_first_120_words": covered == len(terms),
        # 2. Is any heading shaped like the question a person typed?
        "has_question_heading": bool(question_heads),
        # 3. Can the answer be attributed? An uncited answer is not a citation.
        "names_company": "spandesign" in body,
        "names_city": "tilburg" in body,
        # 4. Is there proof on the page, not just a claim?
        "names_real_project": any(n.lower() in body for n in names if len(n) > 6),
        # 5. Can the reader act without leaving the answer?
        "has_contact_route": bool(re.search(r"013\s?52\s?11\s?087|info@spandesign|contact", body)),
        # 6. Is there enough on the page to be worth quoting? 300 words is the
        #    thin-content line the research's technique 4 works from.
        "enough_body": words(text) >= 300,
        # 7. Is a question/answer pair marked up for the machine?
        "has_faq_schema": faq_here,
    }
    return {
        "url": url, "status": status, "words": words(text), "has_main_landmark": has_main,
        "headings": heads, "question_headings": question_heads,
        "query_term_coverage": f"{covered}/{len(terms)}",
        "checks": checks, "score": sum(checks.values()), "max": len(checks),
        "text": text,
    }


def run(base: str) -> dict:
    names = project_names()
    return {
        "base": base,
        "access": check_access(base),
        "schema": check_schema(base),
        "shape": {q["id"]: check_shape(base, q=q, names=names) for q in QUERIES},
    }


if __name__ == "__main__":
    print(json.dumps(run(sys.argv[1] if len(sys.argv) > 1 else "http://localhost:3000"), ensure_ascii=False)[:400])
