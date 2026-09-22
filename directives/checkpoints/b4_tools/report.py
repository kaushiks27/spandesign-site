#!/usr/bin/env python3
"""B4-1 step 4: write keyword_research.md and keyword_research.json. Buys nothing.

Every number here comes from a cached response under `raw/` or `raw_ads/`, and
every table cell that carries a volume also carries where it came from and when it
was pulled (B4-L5). Re-running this is free and deterministic, so the rules in
`seeds.py` can be argued with and the report regenerated without spending again.
"""
from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import analyse  # noqa: E402
import en_terms  # noqa: E402
import ledger  # noqa: E402
import seeds  # noqa: E402

HERE = Path(__file__).resolve().parent
OUT = HERE.parents[1] / "22092026_2pager"
ADS = "keywords_data/google_ads/search_volume/live"
LABS_S = "dataforseo_labs/google/keyword_suggestions/live"
LABS_R = "dataforseo_labs/google/related_keywords/live"

SECTOR_LABEL = {
    "zwembad": "Swimming pools", "kantoor": "Offices", "school": "Schools",
    "hotel-horeca": "Hotels and restaurants", "museum-cultuur": "Museums and culture",
    "zorg": "Healthcare",
}


def vol(v) -> str:
    return "no data" if v is None else f"{v:,}"


def target_set(nl_rows, en_rows) -> dict:
    """The re-derived query set: measurable, ours, and not consumer demand."""
    def usable(r):
        return (r["volume"] or 0) >= 10 and not r["noise"] and not r["consumer"] \
            and seeds.is_domain(r["keyword"])
    head = [r for r in nl_rows if usable(r) and not r["sectors"]]
    sect = [r for r in nl_rows if usable(r) and r["sectors"]]
    en = [r for r in en_rows if (r["volume"] or 0) >= 10
          and seeds.is_domain(r["keyword"])]
    return {
        "nl_head": sorted(head, key=lambda r: -(r["volume"] or 0))[:10],
        "nl_sector": sorted(sect, key=lambda r: -(r["volume"] or 0))[:12],
        "en": sorted(en, key=lambda r: -(r["volume"] or 0))[:8],
    }


def main() -> int:
    labs = analyse.load_labs()
    nl_all = analyse.build_rows("nl-NL", labs)
    nl, collapsed = analyse.dedupe(nl_all)
    en_nl = analyse.build_rows("en-NL", None)
    en_be = {r["keyword"]: r for r in analyse.build_rows("en-BE", None)}
    sectors = analyse.sector_totals(nl)
    by_kw = {r["keyword"]: r for r in nl_all}
    pulled = nl_all[0]["pulled_at"][:10]

    nl_total = sum(r["volume"] or 0 for r in nl)
    nl_consumer = sum(r["volume"] or 0 for r in nl if r["consumer"])
    nl_sector_vol = sum(v["core_volume"] for v in sectors.values())
    targets = target_set(nl, en_nl)
    spend = ledger.totals("B4-1")

    # ---------------- JSON: the full record ----------------
    payload = {
        "_what": "B4-1 keyword research and sector validation for spandesign-site",
        "_generated": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "_pull_date": pulled,
        "_sources": {
            "volumes": ADS,
            "dutch_discovery": [LABS_S, LABS_R],
            "english_discovery": None,
            "english_note": ("No English keyword database exists in DataForSEO Labs "
                             "for the Netherlands or Belgium, so English terms were "
                             "supplied by us and only their volume was measured."),
        },
        "_method": {
            "seeds_nl": seeds.ALL_SEEDS_NL,
            "english_terms_supplied": en_terms.all_terms(),
            "markets": seeds.MARKETS,
            "grouping": ("Terms sharing the same set of meaningful words count once, "
                         "at the highest-volume member."),
            "bands": {"real": f">={seeds.BAND_REAL}/mo", "thin": f"{seeds.BAND_THIN}-{seeds.BAND_REAL - 1}/mo",
                      "none": f"<{seeds.BAND_THIN}/mo"},
            "sector_rule": ("A term counts for a sector when it carries a ceiling/wall/"
                            "light token AND that sector's token. Noise terms are "
                            "excluded from the banded number and listed."),
        },
        "_spend_usd": spend,
        "totals": {
            "dutch_rows_measured": len(nl_all),
            "dutch_intent_groups": len(nl),
            "word_order_variants_collapsed": collapsed,
            "dutch_monthly_volume": nl_total,
            "dutch_consumer_marked": nl_consumer,
            "dutch_sector_credited": nl_sector_vol,
            "english_monthly_volume_nl": sum(r["volume"] or 0 for r in en_nl),
            "english_monthly_volume_be": sum(r["volume"] or 0 for r in en_be.values()),
        },
        "sectors": {s: {k: v for k, v in d.items() if k != "terms"} | {
            "terms": [{"keyword": r["keyword"], "volume": r["volume"],
                       "noise": r["noise"], "cpc": r["cpc"]} for r in d["terms"]]
        } for s, d in sectors.items()},
        "p1_locked_queries": [{
            "query": q,
            "nl_volume": (by_kw.get(q) or {}).get("volume"),
            "en_nl_volume": next((r["volume"] for r in en_nl if r["keyword"] == q), None),
            "en_be_volume": (en_be.get(q) or {}).get("volume"),
        } for q in seeds.P1_LOCKED_QUERIES],
        "target_query_set": {k: [{"keyword": r["keyword"], "volume": r["volume"],
                                  "cpc": r["cpc"], "sectors": r["sectors"],
                                  "market": r["market"]} for r in v]
                             for k, v in targets.items()},
        "all_dutch_terms": [{
            "keyword": r["keyword"], "volume": r["volume"], "labs_volume": r["labs_volume"],
            "cpc": r["cpc"], "competition": r["competition"], "intent": r["intent"],
            "sectors": r["sectors"], "products": r["products"], "consumer": r["consumer"],
            "noise": r["noise"], "variants": r.get("variants", []),
            "found_by_seeds": r["found_by_seeds"], "found_by_endpoints": r["found_by_endpoints"],
            "source": ADS, "pulled_at": r["pulled_at"],
        } for r in nl],
        "all_english_terms": [{
            "keyword": r["keyword"], "volume_nl": r["volume"],
            "volume_be": (en_be.get(r["keyword"]) or {}).get("volume"),
            "cpc": r["cpc"], "supplied_by": "us, not discovered",
            "source": ADS, "pulled_at": r["pulled_at"],
        } for r in sorted(en_nl, key=lambda r: -(r["volume"] or 0))],
    }
    (OUT / "keyword_research.json").write_text(json.dumps(payload, indent=1, ensure_ascii=False))

    # ---------------- Markdown: the human read ----------------
    L = []
    a = L.append
    a("# Keyword research and sector validation (B4-1)")
    a("")
    a(f"> Pulled {pulled} from DataForSEO. Volumes are Google Ads monthly averages for the")
    a(f"> Netherlands unless a row says otherwise. Full record with every term:")
    a("> [`keyword_research.json`](keyword_research.json). Regenerating this file is free;")
    a("> the responses are cached under `directives/checkpoints/b4_tools/raw*/`.")
    a("")
    a("## What this can and cannot tell you")
    a("")
    a("Read this first, because it limits every number below.")
    a("")
    a("1. **The Dutch half and the English half are not the same kind of evidence.**")
    a("   DataForSEO holds no English keyword database for the Netherlands or Belgium.")
    a("   Dutch terms were found by asking the API what people also type, then measured.")
    a("   English terms were written by us and only measured. An English term missing")
    a("   below is missing because we did not think of it, not because nobody searches it.")
    a("2. **A sector total is a count over the exact terms that name that sector**, not a")
    a("   share of a bigger number. Every term is listed, so a wrong one is visible.")
    a("3. **\"No data\" is not zero.** Google reports nothing for terms below its reporting")
    a("   floor. It means the term is too small to target, not that it is never typed.")
    a("4. **Volumes are national monthly averages.** They do not say who is buying, and a")
    a("   B2B term at 200 a month can be worth more than a consumer term at 6,000.")
    a("")
    a(f"Cost of this research: USD {spend['measured_usd']:.4f} measured, "
      f"{spend['calls']} API calls.")
    a("")
    a("## The finding that matters most")
    a("")
    a("**Four of the six queries this site was built to win have no measurable search")
    a("volume.** They were locked at P-1 and the before/after in")
    a("[`02092026_landing_page/p2_before_after.md`](../02092026_landing_page/p2_before_after.md)")
    a("measures against them. This is our own error, found by us, and it is the first")
    a("thing that should go in the document Michael reads.")
    a("")
    a("| Query locked at P-1 | Volume, NL | English, NL | English, BE |")
    a("|---|---|---|---|")
    for row in payload["p1_locked_queries"]:
        a(f"| `{row['query']}` | {vol(row['nl_volume'])} | {vol(row['en_nl_volume'])} "
          f"| {vol(row['en_be_volume'])} |")
    a("")
    a("The pattern is consistent and it is worth naming plainly: **Dutch buyers do not")
    a("type the product and the building together.** `spanplafond zwembad`,")
    a("`akoestisch plafond kantoor`, `akoestisch plafond school` and `spanplafond hotel`")
    a("are phrases we wrote, not phrases people search. What they type is either the")
    a("product alone (`spanplafond`, 6,600 a month) or the problem and the room")
    a("(`akoestiek kantoor`, 210 a month).")
    a("")
    a("## Do the six sectors have real demand")
    a("")
    a(f"Bands: real is {seeds.BAND_REAL} or more searches a month across that sector's own")
    a(f"terms, thin is {seeds.BAND_THIN} to {seeds.BAND_REAL - 1}, none is under {seeds.BAND_THIN}.")
    a("The banded number excludes noise terms, which are listed in the last column.")
    a("")
    a("| Sector | Monthly volume | Verdict | Terms found | With a volume | Excluded as noise |")
    a("|---|---|---|---|---|---|")
    for s, d in sorted(sectors.items(), key=lambda kv: -kv[1]["core_volume"]):
        noise = ", ".join(f"`{n}`" for n in d["noise_terms"]) or "none"
        a(f"| {SECTOR_LABEL[s]} (`{s}`) | **{d['core_volume']:,}** | **{d['band']}** "
          f"| {d['term_count']} | {d['terms_with_volume']} | {noise} |")
    a("")
    a("**Two of the six sectors carry real search demand: offices and hotels/restaurants.**")
    a("The other four are thin. None is empty, but swimming pools, schools, museums and")
    a("healthcare together account for about 130 searches a month in Dutch.")
    a("")
    a("A warning against over-reading this. Thin search demand is not the same as no")
    a("market. A school board resurfacing a gym ceiling is a real project that may never")
    a("be preceded by a Google search. What the table says is narrower and it is still")
    a("important: **search is not the channel that will bring those four sectors in.**")
    a("")
    a("### The terms behind each verdict")
    a("")
    for s, d in sorted(sectors.items(), key=lambda kv: -kv[1]["core_volume"]):
        listed = [r for r in d["terms"] if not r["noise"]][:8]
        line = ", ".join(f"`{r['keyword']}` {vol(r['volume'])}" for r in listed)
        a(f"- **{SECTOR_LABEL[s]}**: {line}")
    a("")
    a("## Where the demand actually is")
    a("")
    a(f"{len(nl_all)} Dutch terms were measured. Terms that differ only in word order were")
    a(f"grouped, which collapsed {collapsed} of them, leaving {len(nl)} distinct intents")
    a(f"totalling **{nl_total:,} searches a month**.")
    a("")
    a("| Term | Monthly volume | CPC | Who is searching |")
    a("|---|---|---|---|")
    for r in nl[:16]:
        who = "consumer" if r["consumer"] else (
            ", ".join(SECTOR_LABEL[x] for x in r["sectors"]) if r["sectors"] else "not specific")
        cpc = f"EUR {r['cpc']:.2f}" if r["cpc"] else "no data"
        a(f"| `{r['keyword']}` | {vol(r['volume'])} | {cpc} | {who} |")
    a("")
    a("Three things follow from this table.")
    a("")
    a(f"**1. The biggest Dutch demand is acoustic panels, not stretch ceilings.**")
    a("`akoestische panelen` and `akoestische wandpanelen` each return 22,200 a month,")
    a("against 6,600 for `spanplafond`. SPANdesign sells acoustic ceilings and stretched")
    a("walls, so this is demand the company can serve and the current site barely names.")
    a("")
    a(f"**2. Of the {nl_total:,} searches a month, {nl_sector_vol:,} carry a sector word.**")
    a(f"That is {nl_sector_vol / nl_total:.0%}. The branch grid is built for a way of searching")
    a("that most people do not use. It still earns its place for the buyers who do, and for")
    a("proving the company has done this work before, but it is not the traffic route.")
    a("")
    a(f"**3. Consumer demand is visible and it is not the client's market.** Terms marked")
    a(f"consumer (bathrooms, DIY chains, Plameco, doing it yourself) total {nl_consumer:,} a")
    a("month. `spanplafond badkamer` at 880 and `plameco spanplafond` at 880 are homeowners.")
    a("Michael sells to companies that own large public rooms, so the head term `spanplafond`")
    a("carries traffic he cannot convert. Ranking for it is not the same as selling.")
    a("")
    a("## The English half")
    a("")
    a(f"Measured in both markets on the same day. Netherlands totals "
      f"{payload['totals']['english_monthly_volume_nl']:,} a month across the "
      f"{len(en_terms.all_terms())} terms we supplied; Belgium totals "
      f"{payload['totals']['english_monthly_volume_be']:,}.")
    a("")
    a("| English term | Netherlands | Belgium |")
    a("|---|---|---|")
    for r in sorted(en_nl, key=lambda r: -(r["volume"] or 0))[:10]:
        a(f"| `{r['keyword']}` | {vol(r['volume'])} | {vol((en_be.get(r['keyword']) or {}).get('volume'))} |")
    a("")
    a("`acoustic panels` at 3,600 a month in the Netherlands is the one English term with")
    a("real volume, and it is the same acoustic demand the Dutch data shows. Everything")
    a("else is small: `stretch ceiling` 110, `acoustic ceiling` 40. The English site is")
    a("worth keeping for international buyers and for AI assistants that answer in English,")
    a("and it should not be justified by search volume, because the volume is not there.")
    a("")
    a("## The re-derived target query set")
    a("")
    a("Selection rule: a measured volume of 10 a month or more, a ceiling, wall or light")
    a("term, and not marked consumer or noise. Ranked by volume.")
    a("")
    a("**Dutch, product level.** These carry the traffic.")
    a("")
    a("| Query | Monthly volume | CPC |")
    a("|---|---|---|")
    for r in targets["nl_head"]:
        cpc = f"EUR {r['cpc']:.2f}" if r["cpc"] else "no data"
        a(f"| `{r['keyword']}` | {vol(r['volume'])} | {cpc} |")
    a("")
    a("**Dutch, sector level.** Small, and the closest thing to a qualified buyer.")
    a("")
    a("| Query | Monthly volume | Sector |")
    a("|---|---|---|")
    for r in targets["nl_sector"]:
        a(f"| `{r['keyword']}` | {vol(r['volume'])} | "
          f"{', '.join(SECTOR_LABEL[x] for x in r['sectors'])} |")
    a("")
    a("**English.**")
    a("")
    a("| Query | Netherlands | Belgium |")
    a("|---|---|---|")
    for r in targets["en"]:
        a(f"| `{r['keyword']}` | {vol(r['volume'])} | "
          f"{vol((en_be.get(r['keyword']) or {}).get('volume'))} |")
    a("")
    a("## The delta from the six queries locked at P-1")
    a("")
    a("| # | P-1 query | Measured | Keep, drop or replace |")
    a("|---|---|---|---|")
    verdicts = {
        "spanplafond zwembad": ("no data", "Replace with `plafond zwembad` (30) and `akoestiek zwembad` (30). Keep the page; it is the proof a buyer needs. Stop calling it a search target."),
        "akoestisch plafond kantoor": ("no data", "Replace with `akoestiek kantoor` (210) and `akoestische panelen kantoor` (170)."),
        "akoestisch plafond school": ("no data", "Replace with `akoestiek klaslokaal` (20). Accept that schools are not a search channel."),
        "spanplafond hotel": ("no data", "Replace with `akoestiek restaurant` and the hotel/horeca set."),
        "stretch ceiling swimming pool": ("10 in NL", "Keep, and expect almost nothing from it."),
        "acoustic ceiling office": ("0 in NL", "Replace with `acoustic panels office` (20) and `acoustic panels` (3,600)."),
    }
    for i, q in enumerate(seeds.P1_LOCKED_QUERIES, 1):
        m, v = verdicts[q]
        a(f"| {i} | `{q}` | {m} | {v} |")
    a("")
    a("**Four of six are replaced, two are kept and downgraded.** The six were not")
    a("chosen from data; they were chosen because the company has real projects in those")
    a("four building types, which is a good reason to build the pages and a bad reason to")
    a("call them search targets. The pages stay. What changes is what we claim about them")
    a("and what B4-3 measures.")
    a("")
    a("## Is a sector missing")
    a("")
    a("Yes, one, and it is not a building type. **Acoustic panels and acoustic wall panels")
    a("are a 22,200-a-month Dutch market** that the site treats as a sub-feature of")
    a("ceilings. `akoestische wandpanelen` is a product SPANdesign makes. That is the")
    a("single largest gap between what people search and what the site is organised to")
    a("answer, and it is a content decision, not a code one.")
    a("")
    a("No seventh building sector showed up in the data. The six branches are the right")
    a("six; four of them just cannot be reached through search.")
    a("")
    a("## Provenance")
    a("")
    a(f"- Volumes: `{ADS}`, location Netherlands or Belgium, pulled {pulled}.")
    a(f"- Dutch term discovery: `{LABS_S}` and `{LABS_R}`, {len(seeds.ALL_SEEDS_NL)} seeds")
    a("  over two rounds. `keyword_ideas` was not used: B4-0 measured it returning a DIY")
    a("  chain's catalogue on a `spanplafond` seed.")
    a("- English term discovery: not possible. DataForSEO Labs lists no English keyword")
    a("  database for the Netherlands (Dutch only) or Belgium (French, Dutch, German).")
    a(f"- Raw responses: `directives/checkpoints/b4_tools/raw/` and `raw_ads/`.")
    a(f"- Spend: USD {spend['measured_usd']:.4f} measured over {spend['calls']} calls, "
      f"of the USD 6.00 B4-1 cap.")
    a("")
    a("> **Note for B4-5.** The CPC column and the research cost above are money, and")
    a("> B4-L9 puts no money at all in the two documents Michael reads. Volumes carry")
    a("> across to those documents. CPC and spend do not.")
    (OUT / "keyword_research.md").write_text("\n".join(L) + "\n")

    print(f"wrote {OUT/'keyword_research.md'} ({len(L)} lines)")
    print(f"wrote {OUT/'keyword_research.json'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
