#!/usr/bin/env python3
"""Is the `fabric-ceiling` would-cite flip our change, or is it the model?

WHY THIS EXISTS. The re-run moved 32 cells up and 0 down on score, and then two
cells flipped `would_cite` from true to false: Claude and ChatGPT, both on
`fabric-ceiling`, both against `/en/stretch-ceiling/`. Their written reasons are
almost word for word what they were before ("the page does not use the term
fabric ceiling", "does not state the exact material composition"), and the score
stayed 5 of 5 both times. That reads like a judgement call landing on the other
side of the same line, not like a page that got worse.

"Reads like" is not a measurement. So ask the identical question three more times
per model and look at the spread. If the answer varies with nothing changing, the
flip is the instrument and the report says so. If it comes back false every time,
the change did something and B4-4 owes an explanation.

This is cheap: 6 calls, about USD 0.06, and it decides whether a real negative
goes in front of Michael or a false one does.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "b4_3_tools"))
sys.path.insert(0, str(HERE.parent / "b4_tools"))

import assistants  # noqa: E402
import ledger  # noqa: E402
import pages_b4  # noqa: E402
from queries_b4 import ALL  # noqa: E402

QID = "fabric-ceiling"
MODELS = ["Claude", "ChatGPT"]
N = 3


def main() -> int:
    assistants.SLICE = "B4-4"
    env = ledger.load_env()
    q = next(x for x in ALL if x["id"] == QID)
    facts = pages_b4.page_facts(q["page_url"])
    prompt = assistants.build_prompt(q["query"], q["intent"], facts["text"])

    out = {"_what": f"{QID} asked {N} extra times per model, page unchanged between asks",
           "_page": q["page_url"], "runs": {}}
    for name in MODELS:
        votes = []
        for i in range(N):
            r = assistants.ask(name, prompt, env, note=f"B4-4 flipcheck:{QID}:{name}:{i}")
            votes.append({"score": r.get("score"), "would_cite": r.get("would_cite")})
            print(f"  {name:<8} ask {i+1}  score {r.get('score')}/5  "
                  f"cite={r.get('would_cite')}")
        out["runs"][name] = votes
        cites = [v["would_cite"] for v in votes]
        print(f"  -> {name}: would_cite {sum(1 for c in cites if c)}/{N} true, "
              f"score always {set(v['score'] for v in votes)}\n")

    (HERE / "flipcheck.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
    print(ledger.summary_line("B4-4"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
