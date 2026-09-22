#!/usr/bin/env python3
"""B4-1 step 3: turn the cached responses into counted answers. Buys nothing.

THE AUTHORITATIVE NUMBER IS GOOGLE ADS, PULLED TODAY. Labs also returns a volume,
but it is a stored value with its own `last_updated_time`, and B4-L5 requires
every number to name its source and its date. So the volume in every table is the
Google Ads one from `raw_ads/`, and the Labs value rides alongside as a cross-check
that the report prints where the two disagree.

WORD ORDER IS NOT DEMAND. Google reports `spanplafond badkamer` and
`badkamer spanplafond` as two rows of 880 each. They are one intent typed two ways,
and adding them states 1760 people where there are 880. Terms are therefore grouped
by their set of meaningful words, the group counts ONCE at its highest member, and
the report prints how many rows collapsed so the reader can check the effect.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

import seeds

HERE = Path(__file__).resolve().parent

# Dutch and English function words. Removing them is what makes "spanplafond in
# badkamer", "badkamer spanplafond" and "spanplafond badkamer" one group.
STOP = {
    "de", "het", "een", "in", "op", "voor", "met", "van", "bij", "aan", "te",
    "is", "wat", "hoe", "en", "of", "naar", "per", "je", "uw", "zijn",
    "the", "a", "an", "in", "on", "for", "with", "of", "at", "to", "is", "and",
}


def norm_group(keyword: str) -> frozenset:
    words = re.findall(r"[a-z0-9]+", keyword.lower())
    core = [w for w in words if w not in STOP]
    return frozenset(core or words)


def load_labs() -> dict:
    """keyword -> {volume, cpc, competition, intent, seeds, endpoints, updated}."""
    out: dict[str, dict] = {}
    for f in sorted((HERE / "raw").glob("nl-NL__*.json")):
        d = json.loads(f.read_text())
        ep = d["_endpoint"].rstrip("/").split("/")[-2]
        for it in d.get("items") or []:
            data = it.get("keyword_data") or it
            kw = data.get("keyword")
            if not kw:
                continue
            info = data.get("keyword_info") or {}
            rec = out.setdefault(kw, {
                "labs_volume": info.get("search_volume"),
                "labs_updated": info.get("last_updated_time"),
                "cpc": info.get("cpc"),
                "competition_level": info.get("competition_level"),
                "intent": ((data.get("search_intent_info") or {})
                           .get("main_intent")),
                "found_by_seeds": [], "found_by_endpoints": [],
            })
            if d["_seed"] not in rec["found_by_seeds"]:
                rec["found_by_seeds"].append(d["_seed"])
            if ep not in rec["found_by_endpoints"]:
                rec["found_by_endpoints"].append(ep)
    return out


def load_ads(tag: str) -> tuple[dict, str]:
    """keyword -> google ads row, plus the pull date they all share."""
    out, pulled = {}, ""
    for f in sorted((HERE / "raw_ads").glob(f"{tag}__*.json")):
        d = json.loads(f.read_text())
        pulled = d["_pulled_at"]
        for r in d.get("items") or []:
            out[r["keyword"]] = r
    return out, pulled


def build_rows(tag: str, labs: dict | None) -> list[dict]:
    ads, pulled = load_ads(tag)
    labs = labs or {}
    rows = []
    for kw, ad in ads.items():
        lab = labs.get(kw, {})
        rows.append({
            "keyword": kw,
            "volume": ad.get("search_volume"),
            "cpc": ad.get("cpc"),
            "competition": ad.get("competition"),
            "labs_volume": lab.get("labs_volume"),
            "labs_updated": lab.get("labs_updated"),
            "intent": lab.get("intent"),
            "found_by_seeds": lab.get("found_by_seeds", []),
            "found_by_endpoints": lab.get("found_by_endpoints", []),
            "sectors": seeds.sectors_for(kw),
            "products": seeds.products_for(kw),
            "consumer": seeds.is_consumer(kw),
            "noise": seeds.is_noise(kw),
            "brands": seeds.brands_in(kw),
            "group": sorted(norm_group(kw)),
            "market": tag,
            "source": "keywords_data/google_ads/search_volume/live",
            "pulled_at": pulled,
        })
    return rows


def dedupe(rows: list[dict]) -> tuple[list[dict], int]:
    """One row per intent group, the highest-volume member representing it."""
    groups: dict[frozenset, list[dict]] = {}
    for r in rows:
        groups.setdefault(frozenset(r["group"]), []).append(r)
    kept = []
    collapsed = 0
    for members in groups.values():
        members.sort(key=lambda r: (-(r["volume"] or 0), len(r["keyword"])))
        rep = dict(members[0])
        rep["variants"] = [m["keyword"] for m in members[1:]]
        collapsed += len(members) - 1
        kept.append(rep)
    kept.sort(key=lambda r: -(r["volume"] or 0))
    return kept, collapsed


def sector_totals(rows: list[dict]) -> dict:
    out = {}
    for s in seeds.SECTOR_TOKENS:
        terms = [r for r in rows if s in r["sectors"]]
        core = [r for r in terms if not r["noise"]]
        total = sum(r["volume"] or 0 for r in terms)
        core_total = sum(r["volume"] or 0 for r in core)
        out[s] = {
            "total_volume": total,
            "core_volume": core_total,          # excludes the noise rows
            "band": seeds.band(core_total),     # banded on the conservative number
            "term_count": len(terms),
            "terms_with_volume": sum(1 for r in terms if r["volume"]),
            "noise_terms": [r["keyword"] for r in terms if r["noise"]],
            "terms": sorted(terms, key=lambda r: -(r["volume"] or 0)),
        }
    return out


if __name__ == "__main__":
    labs = load_labs()
    nl = build_rows("nl-NL", labs)
    nl_d, collapsed = dedupe(nl)
    print(f"Dutch: {len(nl)} measured rows -> {len(nl_d)} intent groups "
          f"({collapsed} collapsed as word-order variants)")
    tot = sum(r['volume'] or 0 for r in nl_d)
    cons = sum(r['volume'] or 0 for r in nl_d if r['consumer'])
    sect = sum(r['volume'] or 0 for r in nl_d if r['sectors'])
    print(f"  total monthly volume {tot}, consumer-marked {cons} "
          f"({cons/tot:.0%}), sector-credited {sect} ({sect/tot:.0%})")
    print("\n  top 15 Dutch intent groups:")
    for r in nl_d[:15]:
        mark = "consumer" if r["consumer"] else ("B2B:" + ",".join(r["sectors"]) if r["sectors"] else "")
        print(f"    {r['keyword']:<38} {str(r['volume']):>6}  {mark}")
    print("\n  SECTORS:")
    for s, v in sector_totals(nl_d).items():
        print(f"    {s:<16} {v['total_volume']:>6} /mo  {v['band']:<5} "
              f"({v['terms_with_volume']}/{v['term_count']} terms with volume)")
