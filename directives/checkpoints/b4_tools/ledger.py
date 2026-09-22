#!/usr/bin/env python3
"""B4-0: the spend ledger. Every paid call in batch 4 goes through here (B4-A39).

WHY A LEDGER AND NOT A NOTE. B4-L24 funds the batch with USD 50 against an API
priced per request. The plan's own risk list says that money goes quickly when a
tool is told to go deep. A budget written in a document is not a budget; a budget
is a function that refuses the call. `reserve()` is that function.

THE ORDER OF EVENTS, AND WHY IT IS THIS WAY. DataForSEO only tells you what a call
cost after it has run it. So the cap cannot be enforced on the true number. It is
enforced in two steps instead:

  1. `reserve(est)` BEFORE the call, against a deliberately pessimistic published
     rate. If spent-so-far plus the estimate crosses the cap, the call never leaves
     the machine.
  2. `record(actual)` AFTER it, with the real cost read off the response.

That means the cap can be crossed only by the difference between a pessimistic
estimate and reality, and never by a call we chose to make blind.

MEASURED IS NEVER MIXED WITH ESTIMATED. DataForSEO returns `cost` in its own
response, so its rows are `measured`. OpenAI, Gemini and Anthropic do not, so their
rows are derived from token counts against a published rate and are `estimated`.
The two never sum into one unqualified number: `totals()` reports them apart and
together, and anything printing a single figure has to say which it is. A guessed
number presented as a measured one is the cardinal sin (CLAUDE.md principle 6).
"""
from __future__ import annotations

import json
import os
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
LEDGER = HERE / "spend_ledger.jsonl"

# B4-L24: the batch is funded with USD 50.
BATCH_CAP_USD = 50.00
# B4-A37: B4-0's own share, enforced in code, not in intent.
# B4-4 re-buys the 36 new-site cells (108 model calls) to prove the fix and to
# show no page regressed. B4-3 paid USD 0.0087 a cell, so the expected bill is
# about USD 0.94; the cap is three times that so a retry or a longer page cannot
# stop the run, and still nothing like the USD 46.73 left in the batch.
SLICE_CAPS_USD = {"B4-0": 2.00, "B4-1": 6.00, "B4-2": 8.00, "B4-3": 6.00, "B4-4": 3.00}

MEASURED = "measured"
ESTIMATED = "estimated"


class BudgetExceeded(RuntimeError):
    """Raised instead of making a call that would cross a cap."""


def _rows() -> list[dict]:
    if not LEDGER.exists():
        return []
    out = []
    for line in LEDGER.read_text().splitlines():
        line = line.strip()
        if line:
            out.append(json.loads(line))
    return out


def totals(slice_id: str | None = None) -> dict:
    """Spend so far. Measured and estimated reported apart, never silently summed."""
    rows = _rows()
    if slice_id:
        rows = [r for r in rows if r.get("slice") == slice_id]
    measured = sum(r["cost_usd"] for r in rows if r["basis"] == MEASURED)
    estimated = sum(r["cost_usd"] for r in rows if r["basis"] == ESTIMATED)
    return {
        "calls": len(rows),
        "measured_usd": round(measured, 6),
        "estimated_usd": round(estimated, 6),
        "combined_usd": round(measured + estimated, 6),
    }


def reserve(slice_id: str, est_cost_usd: float) -> None:
    """Refuse, before the call, anything that would cross the slice or batch cap."""
    if est_cost_usd < 0:
        raise ValueError("estimate cannot be negative")
    slice_spent = totals(slice_id)["combined_usd"]
    batch_spent = totals()["combined_usd"]
    cap = SLICE_CAPS_USD.get(slice_id)
    if cap is not None and slice_spent + est_cost_usd > cap:
        raise BudgetExceeded(
            f"{slice_id} cap USD {cap:.2f}: spent {slice_spent:.4f}, "
            f"this call estimated at {est_cost_usd:.4f}. Call not made."
        )
    if batch_spent + est_cost_usd > BATCH_CAP_USD:
        raise BudgetExceeded(
            f"batch cap USD {BATCH_CAP_USD:.2f}: spent {batch_spent:.4f}, "
            f"this call estimated at {est_cost_usd:.4f}. Call not made."
        )


def record(
    slice_id: str,
    api: str,
    endpoint: str,
    cost_usd: float,
    basis: str,
    note: str = "",
    **extra,
) -> dict:
    """Append one cost row. `basis` is MEASURED or ESTIMATED, and it is not optional."""
    if basis not in (MEASURED, ESTIMATED):
        raise ValueError(f"basis must be {MEASURED!r} or {ESTIMATED!r}, got {basis!r}")
    row = {
        "ts": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "slice": slice_id,
        "api": api,
        "endpoint": endpoint,
        "cost_usd": round(float(cost_usd), 6),
        "basis": basis,
        "note": note,
        **extra,
    }
    with LEDGER.open("a") as fh:
        fh.write(json.dumps(row) + "\n")
    return row


def load_env() -> dict:
    """Read the gitignored repo-root .env.local. Values are returned, never printed."""
    env_path = Path(__file__).resolve().parents[3] / ".env.local"
    if not env_path.exists():
        raise FileNotFoundError(f"missing {env_path}")
    env = {}
    for line in env_path.read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        env[k.strip()] = v.strip().strip('"').strip("'")
    env.update({k: v for k, v in os.environ.items() if k in env})
    return env


def summary_line(slice_id: str | None = None) -> str:
    t = totals(slice_id)
    scope = slice_id or "batch 4"
    cap = SLICE_CAPS_USD.get(slice_id, BATCH_CAP_USD) if slice_id else BATCH_CAP_USD
    return (
        f"{scope}: {t['calls']} calls, "
        f"USD {t['measured_usd']:.4f} measured + USD {t['estimated_usd']:.4f} estimated "
        f"= USD {t['combined_usd']:.4f} of USD {cap:.2f}"
    )


if __name__ == "__main__":
    import sys

    arg = sys.argv[1] if len(sys.argv) > 1 else None
    print(summary_line(arg))
    for r in _rows():
        if arg and r.get("slice") != arg:
            continue
        print(
            f"  {r['ts']}  {r['api']:<14} {r['endpoint']:<40} "
            f"USD {r['cost_usd']:.6f}  {r['basis']}  {r['note']}"
        )
