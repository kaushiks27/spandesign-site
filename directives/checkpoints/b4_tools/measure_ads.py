#!/usr/bin/env python3
"""B4-1 step 2: put a Google Ads volume, dated today, against every term.

WHY A SECOND SOURCE WHEN LABS ALREADY RETURNS A VOLUME. Two reasons. The Labs
`keyword_info.search_volume` is a stored value with its own `last_updated_time`,
so quoting it without saying when it was stored is quoting an undated number
(B4-L5 requires a date). And the English half has no Labs data at all, so its only
possible source is this endpoint. Running BOTH over the Dutch set gives the report
a cross-check it can print: where the two disagree, the report shows both.

WHY EVERY TERM AND NOT A SHORTLIST. Measured 22-09-2026: this endpoint bills a
FLAT USD 0.09 per task, the same for 3 keywords as for 10. Sending a chosen subset
would therefore save nothing and would mean the sector totals rest on terms we
picked. Everything harvested goes in.
"""
from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import en_terms  # noqa: E402
import ledger  # noqa: E402
import seeds  # noqa: E402
from dfs_client import paid_raw  # noqa: E402

SLICE = "B4-1"
HERE = Path(__file__).resolve().parent
RAW = HERE / "raw_ads"
ENDPOINT = "keywords_data/google_ads/search_volume/live"
CHUNK = 600  # the endpoint's own ceiling is higher; this keeps one task readable


def harvested_dutch_keywords() -> list[str]:
    """Every distinct keyword the Dutch Labs harvest returned, seed terms included."""
    out, seen = [], set()
    for f in sorted((HERE / "raw").glob("nl-NL__*.json")):
        d = json.loads(f.read_text())
        for it in d.get("items") or []:
            kw = it.get("keyword") or (it.get("keyword_data") or {}).get("keyword")
            if kw and kw not in seen:
                seen.add(kw)
                out.append(kw)
    for s in seeds.ALL_SEEDS_NL + seeds.P1_LOCKED_QUERIES:
        if s not in seen and not s.isascii() or True:
            if s not in seen:
                seen.add(s)
                out.append(s)
    return out


def already_measured(tag: str) -> set[str]:
    done = set()
    for f in (RAW).glob(f"{tag}__*.json"):
        for r in json.loads(f.read_text()).get("items") or []:
            done.add(r["keyword"])
    return done


def measure(keywords: list[str], *, location: str, language: str, tag: str) -> None:
    """Price only what has not been priced. A later seed round adds terms; it must
    not re-buy the ones already on disk, and it must not leave them unmeasured."""
    RAW.mkdir(exist_ok=True)
    done = already_measured(tag)
    keywords = [k for k in keywords if k not in done]
    if not keywords:
        print(f"  all {len(done)} terms already measured for {tag}")
        return
    print(f"  {len(done)} already measured, {len(keywords)} new")
    existing = len(list(RAW.glob(f"{tag}__*.json")))
    for i in range(0, len(keywords), CHUNK):
        chunk = keywords[i:i + CHUNK]
        out = RAW / f"{tag}__{existing + i // CHUNK}.json"
        rows, cost = paid_raw(
            ENDPOINT,
            [{"keywords": chunk, "location_name": location,
              "language_code": language}],
            api_name="keywords_data", est_usd=0.12, require="keyword",
            slice_id=SLICE, note=f"{tag}: {len(chunk)} terms",
        )
        out.write_text(json.dumps({
            "_pulled_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "_endpoint": ENDPOINT, "_location": location, "_language": language,
            "_tag": tag, "_requested": len(chunk), "_returned": len(rows),
            "_cost_usd": cost, "items": rows,
        }, indent=1))
        with_vol = sum(1 for r in rows if r.get("search_volume") is not None)
        print(f"  {out.name}: {len(rows)} rows, {with_vol} with a volume, USD {cost:.4f}")


def main() -> int:
    nl = harvested_dutch_keywords()
    print(f"Dutch: {len(nl)} distinct harvested terms -> Google Ads, Netherlands/nl")
    measure(nl, location="Netherlands", language="nl", tag="nl-NL")

    en = en_terms.all_terms()
    print(f"\nEnglish: {len(en)} supplied terms -> Google Ads, in both English markets")
    for m in seeds.ADS_EN_MARKETS:
        print(f"  {m['id']} ({m['location_name']}/{m['language_code']})")
        measure(en, location=m["location_name"], language=m["language_code"],
                tag=m["id"])

    print("\n" + ledger.summary_line(SLICE))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
