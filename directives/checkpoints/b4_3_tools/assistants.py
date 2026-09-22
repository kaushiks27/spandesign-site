#!/usr/bin/env python3
"""B4-3: Claude, ChatGPT and Gemini asked the same question about the same page.

B4-L16 puts three assistants in the document and forbids averaging them. This
module is where the three become comparable and where they stay separate.

WHAT IS HELD IDENTICAL. The system prompt, the question template and the five-fact
score all come from `p1_tools/aeo_probe.py` by import, not by copy. P-1 and P-2
measured Claude with exactly those three things, so the continuity block can only
be read as a delta if they are the same objects. Importing rather than pasting is
what guarantees that: if someone edits P-1's prompt, this module changes with it
and the drift is visible in one diff instead of hiding in two files.

WHAT IS NOT HELD IDENTICAL, AND IS DISCLOSED. Three different vendors, three
different decoders. Anthropic and OpenAI are given the JSON instruction in the
prompt; Gemini is additionally given `responseMimeType: application/json`, because
without it this model wraps its JSON in a markdown fence often enough to lose
rows, and losing a row would silently lower a score. Forcing the container does
not change what the model decides, only how it hands it over.

UNREACHED IS A THIRD STATE, NOT A ZERO. If a vendor refuses, rate-limits past its
retries or returns something unparseable, the cell records `unreached` with the
reason. B4-L16's second half says an assistant that could not be reached is named,
never omitted, and scoring it zero would be worse than omitting it: zero is a
claim about our page, and the only thing that failed was the phone line.

MONEY IS DERIVED HERE, NEVER MEASURED. These APIs return token counts, not cost.
Counts are exact, the money is computed from `b4_tools/model_rates.py` and written
to the ledger as `estimated`. The two never sum into one unqualified figure.
"""
from __future__ import annotations

import json
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "p1_tools"))
sys.path.insert(0, str(HERE.parent / "b4_tools"))

import ledger  # noqa: E402
from aeo_probe import SYSTEM, TEMPLATE, score  # noqa: E402  - imported, never copied
from model_rates import cost_usd  # noqa: E402

SLICE = "B4-3"
MAX_PAGE_CHARS = 24000  # the same window P-1 gave the model

# The exact model id sits beside every score in the report. A rerun that cannot
# reach the same id is then visibly a different measurement rather than a silently
# drifted one. `gemini-3.1-pro-preview` is a preview by necessity, not preference:
# `gemini-2.5-pro` returns 404 "no longer available to new users" on this key.
ASSISTANTS = {
    "Claude": {"vendor": "anthropic", "model": "claude-sonnet-5", "key": "ANTHROPIC_KEY"},
    "ChatGPT": {"vendor": "openai", "model": "gpt-5.5", "key": "OPENAI_KEY"},
    "Gemini": {"vendor": "google", "model": "gemini-3.1-pro-preview", "key": "GEMINI_KEY"},
}

RETRY_STATUS = {408, 409, 429, 500, 502, 503, 504, 529}


class Unreached(RuntimeError):
    """The vendor could not be made to answer. Never a score."""


def _post(url: str, payload: dict, headers: dict, timeout: int = 180) -> dict:
    req = urllib.request.Request(
        url, data=json.dumps(payload).encode(), method="POST",
        headers={"Content-Type": "application/json", **headers})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.load(r)


def _json_object(text: str) -> dict:
    """Pull the JSON object out of a reply. Raises if there is not one."""
    start, end = text.find("{"), text.rfind("}")
    if start < 0 or end <= start:
        raise Unreached(f"no JSON object in the reply: {text[:160]!r}")
    return json.loads(text[start:end + 1])


def _anthropic(model: str, key: str, prompt: str) -> tuple[dict, int, int]:
    # No `temperature`: this model rejects it as deprecated with HTTP 400. Noted in
    # P-1 and still true. Nothing is scored off wording, so it costs us nothing.
    payload = {"model": model, "max_tokens": 1200, "system": SYSTEM,
               "messages": [{"role": "user", "content": prompt}]}
    r = _post("https://api.anthropic.com/v1/messages", payload,
              {"anthropic-version": "2023-06-01", "x-api-key": key})
    text = "".join(b.get("text", "") for b in r.get("content", []))
    u = r.get("usage", {})
    return _json_object(text), int(u.get("input_tokens", 0)), int(u.get("output_tokens", 0))


def _openai(model: str, key: str, prompt: str) -> tuple[dict, int, int]:
    payload = {"model": model, "max_completion_tokens": 1600,
               "messages": [{"role": "system", "content": SYSTEM},
                            {"role": "user", "content": prompt}]}
    r = _post("https://api.openai.com/v1/chat/completions", payload,
              {"Authorization": f"Bearer {key}"})
    text = r["choices"][0]["message"]["content"] or ""
    u = r.get("usage", {})
    return _json_object(text), int(u.get("prompt_tokens", 0)), int(u.get("completion_tokens", 0))


def _google(model: str, key: str, prompt: str) -> tuple[dict, int, int]:
    payload = {
        "systemInstruction": {"parts": [{"text": SYSTEM}]},
        "contents": [{"role": "user", "parts": [{"text": prompt}]}],
        "generationConfig": {"responseMimeType": "application/json", "maxOutputTokens": 4096},
    }
    r = _post(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
              payload, {"x-goog-api-key": key})
    cands = r.get("candidates") or []
    if not cands:
        raise Unreached(f"no candidate returned: {json.dumps(r)[:200]}")
    parts = cands[0].get("content", {}).get("parts") or []
    text = "".join(p.get("text", "") for p in parts)
    u = r.get("usageMetadata", {})
    if not text.strip():
        raise Unreached(f"empty candidate, finishReason={cands[0].get('finishReason')}")
    return _json_object(text), int(u.get("promptTokenCount", 0)), int(u.get("candidatesTokenCount", 0))


_VENDORS = {"anthropic": _anthropic, "openai": _openai, "google": _google}


def ask(assistant: str, prompt: str, env: dict, *, note: str, retries: int = 3) -> dict:
    """One question to one assistant. Returns the parsed answer or an unreached cell."""
    spec = ASSISTANTS[assistant]
    key = env.get(spec["key"])
    if not key:
        return {"unreached": f"{spec['key']} missing from .env.local", "assistant": assistant,
                "model": spec["model"]}

    last = ""
    for attempt in range(retries):
        try:
            answer, tin, tout = _VENDORS[spec["vendor"]](spec["model"], key, prompt)
        except urllib.error.HTTPError as e:
            body = e.read()[:300].decode("utf-8", "replace")
            last = f"HTTP {e.code}: {body}"
            if e.code in RETRY_STATUS and attempt < retries - 1:
                time.sleep(5 * (attempt + 1))
                continue
            break
        except Unreached as e:
            last = str(e)
            if attempt < retries - 1:
                time.sleep(3)
                continue
            break
        except Exception as e:  # noqa: BLE001
            last = f"{type(e).__name__}: {e}"
            if attempt < retries - 1:
                time.sleep(3)
                continue
            break

        usd, rate = cost_usd(spec["model"], tin, tout)
        ledger.reserve(SLICE, usd)
        ledger.record(SLICE, spec["vendor"], spec["model"], usd, ledger.ESTIMATED,
                      note, rows=1, in_tokens=tin, out_tokens=tout,
                      rate_source=rate["source"], rate_confirmed=rate["confirmed"])
        answer["assistant"] = assistant
        answer["model"] = spec["model"]
        answer["in_tokens"], answer["out_tokens"] = tin, tout
        answer["score"] = score(answer)
        answer["max"] = 5
        return answer

    # Named, not omitted, and not a zero (B4-L16).
    return {"unreached": last, "assistant": assistant, "model": spec["model"]}


def build_prompt(query: str, intent: str, page_text: str) -> str:
    return TEMPLATE.format(query=query, intent=intent, page=page_text[:MAX_PAGE_CHARS])


if __name__ == "__main__":
    env = ledger.load_env()
    page = ("SPANdesign uit Tilburg levert akoestische plafonds en spanplafonds. "
            "Gerealiseerd: zwembad De Schelp in Bergen op Zoom. Bel 013 590 1111.")
    for name in ASSISTANTS:
        r = ask(name, build_prompt("akoestisch plafond", "Wat haalt de galm eruit?", page),
                env, note="B4-3 smoke test")
        if "unreached" in r:
            print(f"  {name:<8} UNREACHED  {r['unreached'][:120]}")
        else:
            print(f"  {name:<8} {r['model']:<26} score {r['score']}/5  cite={r.get('would_cite')}")
    print("\n" + ledger.summary_line(SLICE))
