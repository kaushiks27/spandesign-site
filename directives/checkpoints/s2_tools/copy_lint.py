#!/usr/bin/env python3
"""
Mechanical check of CLAUDE.md operating principle 9 over messages/*.json.

This exists because S-1 shipped em dashes in both meta titles despite the ban
being written down (lesson L15: a documented rule is not enforcement). A rule
that can be checked by a script should be, every slice, before Step 4.
"""

import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[3]

BANNED_WORDS = [
    # From CLAUDE.md principle 9, plus the Dutch cognates that would sneak the
    # same register back in through the translation.
    "seamless", "robust", "elevate", "leverage", "passionate", "compassionate",
    "vibrant", "crucial", "pivotal", "testament", "unlock", "delve",
    "underscore", "tapestry", "empower",
    "naadloos", "robuust", "cruciaal", "moeiteloos", "ontgrendel",
]
BANNED_PATTERNS = [
    (r"[—]", "em dash (hard ban)"),
    (r"\bnot just\b[^.]{0,60}\bbut\b", "'not just X, but Y'"),
    (r"\bniet alleen\b[^.]{0,60}\bmaar ook\b", "'niet alleen X, maar ook Y'"),
    (r"\bfungeer[a-z]*\s+als\b", "'fungeert als' (say 'is')"),
    (r"\bserves as\b", "'serves as' (say 'is')"),
    (r"\bboasts\b", "'boasts'"),
    (r"\bstands as\b", "'stands as'"),
]


def walk(node, path=""):
    if isinstance(node, dict):
        for k, v in node.items():
            yield from walk(v, f"{path}.{k}" if path else k)
    elif isinstance(node, list):
        for i, v in enumerate(node):
            yield from walk(v, f"{path}[{i}]")
    elif isinstance(node, str):
        yield path, node


def main():
    findings = []
    for name in ("nl", "en"):
        doc = json.loads((ROOT / f"app/messages/{name}.json").read_text())
        for path, text in walk(doc):
            low = text.lower()
            for word in BANNED_WORDS:
                if re.search(rf"\b{re.escape(word)}\b", low):
                    findings.append((name, path, f"banned word: {word}", text))
            for pattern, label in BANNED_PATTERNS:
                if re.search(pattern, low):
                    findings.append((name, path, label, text))

    # S-3: the authored project copy lives outside messages/*.json and is held
    # to the same rules.
    doc = json.loads((ROOT / "app/content/project-text.json").read_text())
    for path, text in walk(doc.get("items", {})):
        low = text.lower()
        for word in BANNED_WORDS:
            if re.search(rf"\b{re.escape(word)}\b", low):
                findings.append(("project-text", path, f"banned word: {word}", text))
        for pattern, label in BANNED_PATTERNS:
            if re.search(pattern, low):
                findings.append(("project-text", path, label, text))

    if findings:
        print(f"COPY LINT FAILED ({len(findings)} findings)", file=sys.stderr)
        for lang, path, why, text in findings:
            print(f"  [{lang}] {path}\n      {why}\n      {text[:120]}", file=sys.stderr)
        sys.exit(1)

    total = sum(1 for name in ("nl", "en")
                for _ in walk(json.loads((ROOT / f"app/messages/{name}.json").read_text())))
    print(f"copy lint clean: {total} strings checked across nl + en, 0 findings")


if __name__ == "__main__":
    main()
