#!/usr/bin/env python3
"""B4-0: prove the OpenAI and Gemini keys with a real completion each.

THE BAR. Not a 200 from `/models`, which only proves the key is a key. Each model
is given the same real question the B4-3 probe will ask, and has to return usable
JSON. A key that lists models but cannot complete is not a verified key.

WHY THESE TWO MODELS. B4-L16 puts three assistants in the document: Claude,
ChatGPT and Gemini, reported separately. The numbers have to reproduce months later
when Michael re-runs the checks, so the first choice was stable GA on both sides:
`gpt-5.5` and `gemini-2.5-pro`. OpenAI allowed it. Google did not: `gemini-2.5-pro`
returns 404 "no longer available to new users" on this key, and the API itself
names `gemini-3.1-pro-preview` as the replacement. So Gemini runs on a preview
model not by preference but because it is what this key can reach, and B4-3 carries
the risk that a withdrawn preview takes its numbers with it. The mitigation is that
B4-3 records the exact model id beside every score, so a rerun that cannot use the
same model is visibly a different measurement rather than a silently drifted one.

COST IS DERIVED, NOT MEASURED. Token counts come back exact and are recorded as
such; the money is computed from `model_rates.py` and written to the ledger as
`estimated`. See that file for why the distinction is kept.
"""
from __future__ import annotations

import json
import sys
import urllib.error
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import ledger  # noqa: E402
from model_rates import cost_usd  # noqa: E402

SLICE = "B4-0"
OPENAI_MODEL = "gpt-5.5"
GEMINI_MODEL = "gemini-3.1-pro-preview"

PROMPT = (
    "A Dutch facility manager searches for \"akoestisch plafond kantoor\". "
    "Name the single most important thing a supplier's web page must state to be "
    "worth citing in your answer, and why. "
    "Reply as JSON only: {\"thing\": \"...\", \"why\": \"...\"}"
)

results: list[tuple[str, bool, str]] = []


def post(url: str, payload: dict, headers: dict) -> dict:
    req = urllib.request.Request(
        url, data=json.dumps(payload).encode(), method="POST",
        headers={"Content-Type": "application/json", **headers},
    )
    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            return json.load(resp)
    except urllib.error.HTTPError as e:
        body = e.read()[:400].decode(errors="replace")
        raise RuntimeError(f"HTTP {e.code}: {body}") from None


def announce(name: str, ok: bool, detail: str) -> None:
    results.append((name, ok, detail))
    print(f"{'PASS' if ok else 'FAIL'}  {name}: {detail}\n")


def prove_openai(env: dict) -> None:
    data = post(
        "https://api.openai.com/v1/chat/completions",
        {"model": OPENAI_MODEL,
         "messages": [{"role": "user", "content": PROMPT}],
         "max_completion_tokens": 2000},
        {"Authorization": f"Bearer {env['OPENAI_KEY']}"},
    )
    text = (data["choices"][0]["message"]["content"] or "").strip()
    if not text:
        raise RuntimeError("completion returned empty content")
    usage = data.get("usage", {})
    tin = usage.get("prompt_tokens", 0)
    tout = usage.get("completion_tokens", 0)
    usd, rate = cost_usd(OPENAI_MODEL, tin, tout)
    ledger.record(SLICE, "openai", f"chat/completions:{OPENAI_MODEL}", usd,
                  ledger.ESTIMATED, "B4-0 key verification",
                  in_tokens=tin, out_tokens=tout,
                  rate_source=rate["source"], rate_confirmed=rate["confirmed"])
    print(f"    model    {data.get('model')}")
    print(f"    tokens   {tin} in / {tout} out (exact, from the API)")
    print(f"    reply    {text[:220]}")
    announce("OpenAI", True,
             f"real completion from {OPENAI_MODEL}, USD {usd:.6f} estimated")


def prove_gemini(env: dict) -> None:
    url = (f"https://generativelanguage.googleapis.com/v1beta/models/"
           f"{GEMINI_MODEL}:generateContent?key={env['GEMINI_KEY']}")
    data = post(url, {"contents": [{"parts": [{"text": PROMPT}]}]}, {})
    cands = data.get("candidates") or []
    if not cands:
        raise RuntimeError(f"no candidates returned: {json.dumps(data)[:300]}")
    parts = cands[0].get("content", {}).get("parts") or []
    text = "".join(p.get("text", "") for p in parts).strip()
    if not text:
        raise RuntimeError("candidate returned empty text")
    usage = data.get("usageMetadata", {})
    tin = usage.get("promptTokenCount", 0)
    tout = usage.get("candidatesTokenCount", 0)
    usd, rate = cost_usd(GEMINI_MODEL, tin, tout)
    ledger.record(SLICE, "gemini", f"generateContent:{GEMINI_MODEL}", usd,
                  ledger.ESTIMATED, "B4-0 key verification",
                  in_tokens=tin, out_tokens=tout,
                  rate_source=rate["source"], rate_confirmed=rate["confirmed"])
    print(f"    model    {GEMINI_MODEL}")
    print(f"    tokens   {tin} in / {tout} out (exact, from the API)")
    print(f"    reply    {text[:220]}")
    announce("Gemini", True,
             f"real completion from {GEMINI_MODEL}, USD {usd:.6f} estimated")


if __name__ == "__main__":
    env = ledger.load_env()
    for name, fn in (("OpenAI", prove_openai), ("Gemini", prove_gemini)):
        print(f"== {name}")
        missing = "OPENAI_KEY" if name == "OpenAI" else "GEMINI_KEY"
        if not env.get(missing):
            announce(name, False, f"{missing} missing from .env.local")
            continue
        try:
            fn(env)
        except Exception as e:  # noqa: BLE001
            announce(name, False, str(e))

    print("=" * 70)
    for name, ok, detail in results:
        print(f"{'PASS' if ok else 'FAIL':<5} {name:<8} {detail}")
    print(ledger.summary_line("B4-0"))
    if [n for n, ok, _ in results if not ok]:
        raise SystemExit(1)
