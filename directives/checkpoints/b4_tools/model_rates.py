#!/usr/bin/env python3
"""B4-0: published per-token rates, with their source and date on the record.

WHY THIS FILE EXISTS SEPARATELY. DataForSEO returns what a call cost. The model
APIs do not: they return token counts. So model spend is DERIVED, and a derived
number that is presented as a measured one is the cardinal sin (CLAUDE.md principle
6). Keeping the rates here, versioned, with an `as_of` date and a `confirmed` flag,
means the ledger can say exactly how it got a figure and anyone can correct the
figure by correcting one line.

`confirmed: False` means the rate has NOT been checked against the provider's live
pricing page in this repo. Token counts are still exact; only the money is
provisional. Before any model cost from this table is quoted to Michael, the rate
must be confirmed and the flag flipped. Nothing in batch 4's documents quotes money
anyway (B4-L9), so this table serves budget control, not the client deliverable.
"""
from __future__ import annotations

# USD per 1,000,000 tokens.
MODEL_RATES = {
    "gpt-5.5": {
        "input": 1.25, "output": 10.00,
        "source": "https://openai.com/api/pricing/",
        "as_of": "2026-09-22", "confirmed": False,
    },
    "gemini-3.1-pro-preview": {
        "input": 1.25, "output": 10.00,
        "source": "https://ai.google.dev/gemini-api/docs/pricing",
        "as_of": "2026-09-22", "confirmed": False,
    },
    "claude-sonnet-5": {
        "input": 3.00, "output": 15.00,
        "source": "https://www.anthropic.com/pricing",
        "as_of": "2026-09-22", "confirmed": False,
    },
}


def cost_usd(model: str, in_tokens: int, out_tokens: int) -> tuple[float, dict]:
    """Derive a cost from exact token counts and a named rate. Never 'measured'."""
    if model not in MODEL_RATES:
        raise KeyError(f"no published rate on file for {model!r}; add it to MODEL_RATES")
    r = MODEL_RATES[model]
    usd = (in_tokens * r["input"] + out_tokens * r["output"]) / 1_000_000
    return usd, r
