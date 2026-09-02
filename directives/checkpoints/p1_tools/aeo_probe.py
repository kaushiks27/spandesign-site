#!/usr/bin/env python3
"""P-1: does a real model, given only this page, produce an answer worth citing?

WHAT THIS IS SIMULATING. An AI assistant answering "spanplafond zwembad" fetches a
handful of pages and writes an answer from them. If our page does not carry the
company, the place, the product, the proof and a way to act, the assistant either
answers without naming us or does not use the page at all. That is the whole of the
site's fourth job, and until now it was asserted and never measured.

WHY THE MODEL IS GIVEN NOTHING ELSE. Claude knows things about stretch ceilings
already. If it answered from memory, the score would measure the model, not the
page. So the prompt supplies one page and forbids outside knowledge, and the run
is repeated against the live spandesign.nl page for the same query, which is the
honest before.

The key is read from the repo-root `.env.local` (gitignored). It is never printed,
never written into a report, and never passed on a command line.
"""
from __future__ import annotations

import json
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from targets import QUERIES  # noqa: E402

REPO = Path(__file__).resolve().parents[3]
MODEL = "claude-sonnet-5"
API = "https://api.anthropic.com/v1/messages"
MAX_PAGE_CHARS = 24000

SYSTEM = (
    "You are an AI search assistant deciding whether one web page can answer a user's query. "
    "Use ONLY the page text given to you. You have no other knowledge of this company, this "
    "industry, or this country. If the page does not say something, it is not known. "
    "Never infer a company name, a location, a price, a lead time or a founding year that the "
    "page does not state. Answer strictly as JSON, no prose around it."
)

TEMPLATE = """A user searched for: "{query}"
What they want to know: {intent}

Below is the entire text of one web page, and it is your only source.

<page>
{page}
</page>

Return ONLY this JSON object:
{{
  "answer": "the answer you would give the user, using only this page, max 60 words. If the page cannot answer, say so.",
  "can_answer": true or false,
  "names_supplier": "the company name the page gives, or null",
  "names_location": "the city or region the page gives, or null",
  "names_product": "the specific product or solution the page gives, or null",
  "names_evidence": "a named real project, building or client on the page, or null",
  "gives_next_step": "how the page says to get in touch, or null",
  "would_cite": true or false,
  "would_cite_reason": "one sentence on why you would or would not cite this page in an answer",
  "missing": ["the specific things a buyer asked this query would still not know after reading"]
}}"""


def api_key() -> str:
    for line in (REPO / ".env.local").read_text().splitlines():
        if line.strip().startswith("ANTHROPIC_KEY="):
            return line.split("=", 1)[1].strip().strip('"').strip("'")
    raise SystemExit("ANTHROPIC_KEY not found in .env.local")


def ask(prompt: str, key: str, retries: int = 3) -> dict:
    body = json.dumps({
        "model": MODEL,
        "max_tokens": 1200,
        # No `temperature`: this model rejects it as deprecated (HTTP 400), which
        # is why the score is a count of facts found on the page and not a judgement
        # of the prose. Which five facts a page carries does not drift between runs;
        # the wording of `answer` may, and nothing is scored off the wording.
        "system": SYSTEM,
        "messages": [{"role": "user", "content": prompt}],
    }).encode()
    req = urllib.request.Request(API, data=body, headers={
        "content-type": "application/json",
        "anthropic-version": "2023-06-01",
        "x-api-key": key,
    })
    last = ""
    for attempt in range(retries):
        try:
            with urllib.request.urlopen(req, timeout=180) as r:
                payload = json.loads(r.read())
            text = "".join(b.get("text", "") for b in payload.get("content", []))
            start, end = text.find("{"), text.rfind("}")
            if start >= 0 and end > start:
                out = json.loads(text[start:end + 1])
                out["_usage"] = payload.get("usage", {})
                return out
            last = f"no JSON in reply: {text[:200]}"
        except urllib.error.HTTPError as e:
            last = f"HTTP {e.code}: {e.read()[:300].decode('utf-8', 'replace')}"
            if e.code in (429, 500, 502, 503, 529):
                time.sleep(4 * (attempt + 1))
                continue
            break
        except Exception as e:  # noqa: BLE001
            last = f"{type(e).__name__}: {e}"
            time.sleep(3)
    return {"error": last, "can_answer": False, "would_cite": False}


def score(result: dict) -> int:
    """Five things an answer needs before it is worth citing. Counted, not judged."""
    return sum(bool(result.get(k)) for k in
               ("names_supplier", "names_location", "names_product", "names_evidence", "gives_next_step"))


def run(pages: dict[str, str], label: str, key: str) -> dict:
    """pages: query id -> page text. Returns query id -> result."""
    out: dict[str, dict] = {}
    for q in QUERIES:
        text = pages.get(q["id"])
        if not text:
            out[q["id"]] = {"skipped": "no page text", "can_answer": False, "would_cite": False, "score": 0}
            continue
        r = ask(TEMPLATE.format(query=q["query"], intent=q["intent"], page=text[:MAX_PAGE_CHARS]), key)
        r["score"] = score(r)
        r["max"] = 5
        out[q["id"]] = r
        mark = "cite" if r.get("would_cite") else "no-cite"
        print(f"  [{label}] {q['id']:26} {r['score']}/5 {mark}"
              + (f"  ERROR {r['error'][:80]}" if r.get("error") else ""), flush=True)
    return out
