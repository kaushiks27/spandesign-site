#!/usr/bin/env python3
"""B4-3: the exact query set every measurement in this slice runs over.

WHY THIS FILE EXISTS. B4-1 proved that four of the six queries locked at P-1 have
no measurable search volume, which means every before/after number in
`02092026_landing_page/p2_before_after.md` was measured against searches almost
nobody performs. B4-L12 therefore re-derives the set from the data and re-measures
on it. This file IS that set.

TWO BLOCKS, AND THEY ARE NEVER MIXED IN A TABLE.

  `TARGETS`     the 30 terms B4-1 derived, each with a measured volume.
  `CONTINUITY`  the 6 terms locked at P-1, carried so B4-5 can show the delta
                rather than only confess the fault. Four of them have no volume
                at all and the block says so on every row.

THE VOLUMES ARE READ, NEVER RETYPED. Every number comes out of
`22092026_2pager/keyword_research.json` at import time, the same way B4-2's
`bench_targets.py` read its terms. A hand-copied volume is a number with no
provenance, and provenance is the whole point of this batch.

THE PAGE MAPPING IS OURS, AND IT IS LABELLED AS OURS. Which page of ours should
win a query is a judgement we made, not a measurement, so every row carries a
`basis` sentence saying why that page and not another. A reader who disagrees with
a mapping can see it and argue with it, which is the standard B4-5 is held to.

No network calls in this file.
"""
from __future__ import annotations

import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
RESEARCH = REPO / "directives/22092026_2pager/keyword_research.json"

FLY = "https://spandesign-site.fly.dev"
OLD = "https://spandesign.nl"

# The four product pages and the six sector pages, as the live host serves them.
# Read off the rendered navigation on 22-09-2026, not off the route folder names,
# because the route folder is `product/[slug]` and the url is not (L1: check the
# thing you are claiming, which here is the url a buyer actually lands on).
P_STRETCH = "/spanplafond/"
P_ACOUSTIC = "/akoestische-oplossingen/"
P_WALL = "/gespannen-wanden/"
P_LIGHT = "/lichtarmaturen-en-objecten/"
B_POOL, B_OFFICE, B_SCHOOL = "/branches/zwembad/", "/branches/kantoor/", "/branches/school/"
B_HOTEL, B_MUSEUM, B_CARE = "/branches/hotel-horeca/", "/branches/museum-cultuur/", "/branches/zorg/"
E_STRETCH, E_ACOUSTIC = "/en/stretch-ceiling/", "/en/acoustic-solutions/"
E_POOL, E_OFFICE, E_MUSEUM = "/en/sectors/swimming-pool/", "/en/sectors/office/", "/en/sectors/museum-culture/"

# The old site has four product pages, a home page, an FAQ and a contact page, and
# NO sector pages at all. A None here is not a gap in our data: it is the finding
# that Michael's current site has nothing to answer that query with.
O_STRETCH = f"{OLD}/spanplafond/"
O_ACOUSTIC = f"{OLD}/akoestische-oplossingen/"
O_WALL = f"{OLD}/gespannen-wanden/"
O_HOME = f"{OLD}/"

# keyword -> (our page, the closest page on spandesign.nl, the buyer's question,
#             why this page and not another)
MAPPING: dict[str, tuple[str, str | None, str, str]] = {
    # --- head terms, Dutch -------------------------------------------------
    "akoestische panelen": (
        P_ACOUSTIC, O_ACOUSTIC,
        "Welke akoestische panelen halen de galm uit een grote ruimte, en wie levert ze?",
        "Our acoustic page is titled for both ceilings and walls, so it is the only page that answers a panel query.",
    ),
    "akoestische wandpanelen": (
        P_ACOUSTIC, O_ACOUSTIC,
        "Welke wandpanelen nemen geluid op in een kantoor of zaal?",
        "Wall-mounted acoustic fabric is on the acoustic page, not the stretched-wall page, which is about covering a bad wall.",
    ),
    "spanplafond": (
        P_STRETCH, O_STRETCH,
        "Wat is een spanplafond, waar wordt het toegepast en wie levert het?",
        "The product page for the product the query names.",
    ),
    "akoestisch plafond": (
        P_ACOUSTIC, O_ACOUSTIC,
        "Wat is een akoestisch plafond en wanneer heb je er een nodig?",
        "Same page, same product, head term rather than a panel term.",
    ),
    "spanplafond kosten": (
        P_STRETCH, O_STRETCH,
        "Wat kost een spanplafond per vierkante meter, en waar hangt die prijs van af?",
        "The product page is where the price band sits. Note the band is gated off the live host by known issue 15.",
    ),
    "akoestisch plafond panelen": (
        P_ACOUSTIC, O_ACOUSTIC,
        "Welke plafondpanelen zijn akoestisch, en hoeveel geluid nemen ze op?",
        "Acoustic page again. The query is the same product in a third phrasing.",
    ),
    "plafondpanelen akoestiek": (
        P_ACOUSTIC, O_ACOUSTIC,
        "Welke plafondpanelen verbeteren de akoestiek van een ruimte?",
        "Acoustic page. Reversed word order of the previous term, and Google treats it as a separate keyword.",
    ),
    "akoestische wanden": (
        P_ACOUSTIC, O_ACOUSTIC,
        "Hoe maak je een wand akoestisch, en wat levert dat op?",
        "The acoustic page names acoustic walls in its own title. The stretched-wall page is about appearance, not sound.",
    ),
    "spanplafond nadelen": (
        P_STRETCH, O_STRETCH,
        "Wat zijn de nadelen van een spanplafond, en wanneer moet je er niet aan beginnen?",
        "A sceptical query about the product, so the product page has to answer it or nothing will.",
    ),
    "wat kost spanplafond": (
        P_STRETCH, O_STRETCH,
        "Wat kost een spanplafond, in een bedrag dat ik kan gebruiken?",
        "Same page as the other price query, kept separate because it is a separate measured keyword.",
    ),
    # --- sector terms, Dutch ------------------------------------------------
    "akoestiek kantoor": (
        B_OFFICE, None,
        "Hoe los je galm op in een kantoor of vergaderruimte?",
        "The office sector page. The old site has no sector pages at all, which is why the legacy column is empty.",
    ),
    "akoestische panelen kantoor": (
        B_OFFICE, None,
        "Welke akoestische panelen werken in een kantoortuin?",
        "Office sector page: the query names the room, and the room is what the sector page is for.",
    ),
    "akoestiek verbeteren kantoor": (
        B_OFFICE, None,
        "Wat kun je concreet doen om de akoestiek van een kantoor te verbeteren?",
        "Office sector page. A how-query about the same room.",
    ),
    "akoestische scheidingswand kantoor": (
        B_OFFICE, None,
        "Welke scheidingswand houdt geluid tegen tussen werkplekken?",
        "Office sector page, though this query is about a partition and our product is a ceiling and a wall covering. Recorded as a mapping we expect to score badly.",
    ),
    "akoestiek oplossingen kantoor": (
        B_OFFICE, None,
        "Welke akoestische oplossingen zijn er voor een kantoor?",
        "Office sector page.",
    ),
    "kantoor plafond": (
        B_OFFICE, None,
        "Welk plafond kies je voor een kantoor?",
        "Office sector page. A plain product-in-room query.",
    ),
    "akoestiek restaurant verbeteren": (
        B_HOTEL, None,
        "Hoe krijg je de galm uit een restaurant zonder de inrichting te slopen?",
        "Hotel and hospitality sector page, which is where the restaurant projects sit.",
    ),
    "akoestiek horeca": (
        B_HOTEL, None,
        "Wat doe je aan geluid in een horecazaak?",
        "Hotel and hospitality sector page.",
    ),
    "akoestiek restaurant": (
        B_HOTEL, None,
        "Waarom is het zo luid in restaurants, en wat helpt ertegen?",
        "Hotel and hospitality sector page.",
    ),
    "plafond zwembad": (
        B_POOL, None,
        "Welk plafond kan tegen een zwembadklimaat?",
        "Swimming pool sector page. This is the term that actually has volume, and `spanplafond zwembad` is the one that has none.",
    ),
    "akoestiek zwembad": (
        B_POOL, None,
        "Hoe dempt je het geluid in een zwembad?",
        "Swimming pool sector page.",
    ),
    "akoestiek verbeteren horeca": (
        B_HOTEL, None,
        "Hoe verbeter je de akoestiek in een horecaruimte?",
        "Hotel and hospitality sector page.",
    ),
    # --- English ------------------------------------------------------------
    "acoustic panels": (
        E_ACOUSTIC, None,
        "Who supplies acoustic panels for large rooms in the Netherlands?",
        "The English acoustic page. The old site publishes no English at all, so every English legacy cell is empty by fact.",
    ),
    "stretch ceiling": (
        E_STRETCH, None,
        "What is a stretch ceiling and who installs one?",
        "The English product page.",
    ),
    "stretch ceilings": (
        E_STRETCH, None,
        "What are stretch ceilings used for?",
        "Same page. Google measures the plural separately, so we do too.",
    ),
    "acoustic ceiling": (
        E_ACOUSTIC, None,
        "What ceiling absorbs sound in a big room?",
        "The English acoustic page.",
    ),
    "acoustic ceilings": (
        E_ACOUSTIC, None,
        "What kinds of acoustic ceilings are there?",
        "Same page, plural measured separately.",
    ),
    "museum ceiling": (
        E_MUSEUM, None,
        "What ceiling suits a museum or an exhibition space?",
        "The English museum and culture sector page.",
    ),
    "office ceiling": (
        E_OFFICE, None,
        "What ceiling works in an office?",
        "The English office sector page.",
    ),
    "fabric ceiling": (
        E_STRETCH, None,
        "What is a fabric ceiling and what is it made of?",
        "The English stretch ceiling page: the fabric is the product.",
    ),
}

# The six locked at P-1. `page` and `legacy` are carried verbatim from
# `p1_tools/targets.py` so the continuity block measures the same thing P-1 and
# P-2 measured. Changing either would make the delta meaningless.
CONTINUITY_SOURCE = [
    ("spanplafond-zwembad", "spanplafond zwembad", "nl", B_POOL, O_STRETCH,
     "Wie levert spanplafonds voor zwembaden in Nederland, en wat kost het aan onderhoud?"),
    ("akoestisch-kantoor", "akoestisch plafond kantoor", "nl", B_OFFICE, O_ACOUSTIC,
     "Welk plafond haalt de galm uit een kantoor of vergaderruimte?"),
    ("akoestisch-school", "akoestisch plafond school", "nl", B_SCHOOL, O_ACOUSTIC,
     "Wat doe je aan galm in een klaslokaal of aula?"),
    ("spanplafond-hotel", "spanplafond hotel", "nl", B_HOTEL, O_STRETCH,
     "Wie maakt spanplafonds voor hotels, restaurants en horeca?"),
    ("stretch-ceiling-pool", "stretch ceiling swimming pool", "en", E_POOL, None,
     "Who supplies stretch ceilings for swimming pools in the Netherlands?"),
    ("acoustic-ceiling-office", "acoustic ceiling office", "en", E_OFFICE, None,
     "What ceiling fixes echo in an office?"),
]


def _slug(keyword: str) -> str:
    return keyword.replace(" ", "-")


def _load() -> dict:
    return json.loads(RESEARCH.read_text())


def build() -> tuple[list[dict], list[dict], dict]:
    """(targets, continuity, provenance). Volumes read from B4-1, never retyped."""
    data = _load()
    tqs = data["target_query_set"]

    targets: list[dict] = []
    for tier, rows in (("nl_head", tqs["nl_head"]), ("nl_sector", tqs["nl_sector"]), ("en", tqs["en"])):
        for row in rows:
            kw = row["keyword"]
            if kw not in MAPPING:
                raise KeyError(
                    f"B4-1 derived {kw!r} and this file has no page mapping for it. "
                    "Every derived term gets a mapping or the set is a sample (L1)."
                )
            page, legacy, intent, basis = MAPPING[kw]
            targets.append({
                "id": _slug(kw),
                "query": kw,
                "lang": "en" if tier == "en" else "nl",
                "tier": tier,
                "volume": row["volume"],
                "volume_market": row["market"],
                "cpc": row.get("cpc"),
                "sectors": row.get("sectors") or [],
                "page": page,
                "page_url": FLY + page,
                "legacy": legacy,
                "intent": intent,
                "mapping_basis": basis,
                "block": "target",
            })

    p1 = {r["query"]: r for r in data["p1_locked_queries"]}
    continuity: list[dict] = []
    for qid, kw, lang, page, legacy, intent in CONTINUITY_SOURCE:
        measured = p1[kw]
        vol = measured["nl_volume"] if lang == "nl" else measured["en_nl_volume"]
        continuity.append({
            "id": qid,
            "query": kw,
            "lang": lang,
            "tier": "p1_locked",
            # null means DataForSEO holds no row for this term at all, which is a
            # stronger statement than a zero and is kept distinct from one (L38).
            "volume": vol,
            "volume_market": "nl-NL" if lang == "nl" else "en-NL",
            "cpc": None,
            "sectors": [],
            "page": page,
            "page_url": FLY + page,
            "legacy": legacy,
            "intent": intent,
            "mapping_basis": "Carried verbatim from p1_tools/targets.py so the delta against P-2 is like for like.",
            "block": "continuity",
        })

    provenance = {
        "volumes_from": str(RESEARCH.relative_to(REPO)),
        "volumes_pulled": data["_pull_date"],
        "research_generated": data["_generated"],
        "our_host": FLY,
        "old_host": OLD,
        "mapping_author": "us, at B4-3, and every row carries its own basis sentence",
    }
    return targets, continuity, provenance


TARGETS, CONTINUITY, PROVENANCE = build()
ALL = TARGETS + CONTINUITY

assert len(TARGETS) == 30, f"expected B4-1's 30 derived terms, built {len(TARGETS)}"
assert len(CONTINUITY) == 6, f"expected the 6 P-1 queries, built {len(CONTINUITY)}"
assert len({q["id"] for q in ALL}) == 36, "duplicate query id"


if __name__ == "__main__":
    print(f"{len(TARGETS)} target queries, {len(CONTINUITY)} continuity queries\n")
    for q in ALL:
        vol = "no row" if q["volume"] is None else f"{q['volume']:>6}/mo"
        leg = q["legacy"] or "-- old site has no page --"
        print(f"  {q['block']:<10} {q['lang']}  {vol}  {q['query']:<38} {q['page']:<34} {leg}")
