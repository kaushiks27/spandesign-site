#!/usr/bin/env python3
"""B4-1: the seed table and the classification rules, as data you can argue with.

WHY THIS IS A SEPARATE FILE. Every number in `keyword_research.md` is produced by
these lists. If the sector verdict is wrong, it is wrong here, and Michael (or
anyone) should be able to read the rule without reading the harvester. Nothing in
this file makes a network call.

THE SEED RULE (B4-A43). Ten seeds: the four products, and the six sectors. Each
sector gets its OWN seed so its demand is counted over the exact terms that
describe it, never inferred from the product terms (L1). A sector seed is the
sector paired with `plafond` / `ceiling` rather than the bare sector word, because
`zwembad` alone harvests swimming pools, not ceilings in swimming pools.

THE ATTRIBUTION RULE. A harvested keyword is credited to a sector when it carries
a DOMAIN token (this is a ceiling/wall/light term at all) AND a token for that
sector. Dutch builds compound nouns, so `zwembadplafond` is one word and a
word-boundary match would drop it; matching is therefore substring, and the price
of that is paid by printing EVERY keyword credited to a sector in the report, so a
false positive is visible rather than buried in a total.
"""
from __future__ import annotations

# --- the ten seeds, per language -------------------------------------------
# The four products, exactly as the site's own taxonomy names them
# (app/content/projects.json -> products), then the six sectors (-> branches).

PRODUCT_SEEDS_NL = ["spanplafond", "akoestisch plafond", "gespannen wand", "lichtobject"]
SECTOR_SEEDS_NL = {
    "zwembad": "plafond zwembad",
    "kantoor": "plafond kantoor",
    "school": "plafond school",
    "hotel-horeca": "plafond hotel",
    "museum-cultuur": "plafond museum",
    "zorg": "plafond ziekenhuis",
}

PRODUCT_SEEDS_EN = ["stretch ceiling", "acoustic ceiling", "stretched wall", "light object"]
SECTOR_SEEDS_EN = {
    "zwembad": "swimming pool ceiling",
    "kantoor": "office ceiling",
    "school": "school ceiling",
    "hotel-horeca": "hotel ceiling",
    "museum-cultuur": "museum ceiling",
    "zorg": "hospital ceiling",
}

# --- where we measure, and why (B4-A41) ------------------------------------
# Dutch: the Netherlands. English: the Netherlands and Belgium, because that is
# who a Tilburg installer actually serves. Not UK, not Germany, not the US: those
# would return larger numbers describing buyers SPANdesign cannot install for.

MARKETS = [
    {"id": "nl-NL", "location_name": "Netherlands", "language_code": "nl", "lang": "nl"},
    {"id": "en-NL", "location_name": "Netherlands", "language_code": "en", "lang": "en"},
    {"id": "en-BE", "location_name": "Belgium", "language_code": "en", "lang": "en"},
]

# MEASURED 22-09-2026, and it changes the method for the English half.
# `dataforseo_labs/locations_and_languages` lists the languages Labs holds a
# keyword database for. The Netherlands has exactly one: Dutch. Belgium has
# French, Dutch and German. Neither offers English. Asking Labs for English in
# either market returns `40501 Invalid Field: 'language_code'` - a REJECTED
# REQUEST, which must never be read as "this market has no English demand".
#
# `keywords_data/google_ads/languages` does carry English (46 languages, chosen
# independently of location), so English volume IS measurable in both markets.
# It just cannot be DISCOVERED there: no English keyword database exists to
# suggest terms from. So the English set is supplied by us and only its volume
# is measured, and the report says so rather than presenting the two halves as
# if they were gathered the same way.
LABS_MARKETS = [m for m in MARKETS if m["lang"] == "nl"]
ADS_EN_MARKETS = [m for m in MARKETS if m["lang"] == "en"]

# --- classification vocabulary ---------------------------------------------

DOMAIN_TOKENS = [
    "plafond", "plafonds", "akoestisch", "akoestische", "akoestiek", "wand",
    "wanden", "lichtobject", "verlichting", "spanned",
    "ceiling", "ceilings", "acoustic", "acoustics", "stretch", "stretched",
    "wall", "walls", "lighting", "light object",
]

SECTOR_TOKENS = {
    "zwembad": ["zwembad", "zwembaden", "zwemhal", "zwemzaal", "swimming pool",
                "pool", "natatorium"],
    "kantoor": ["kantoor", "kantoren", "kantoorpand", "werkplek", "vergaderzaal",
                "vergaderruimte", "office", "offices", "workplace", "meeting room",
                "boardroom"],
    "school": ["school", "scholen", "klaslokaal", "klaslokalen", "klas",
               "onderwijs", "collegezaal", "universiteit", "campus",
               "classroom", "university", "lecture"],
    "hotel-horeca": ["hotel", "hotels", "restaurant", "restaurants", "horeca",
                     "cafe", "café", "brasserie", "lobby", "hospitality", "bar"],
    "museum-cultuur": ["museum", "musea", "theater", "theaters", "schouwburg",
                       "bibliotheek", "galerie", "concertzaal", "kerk", "cultuur",
                       "tentoonstelling", "gallery", "culture", "exhibition",
                       "theatre", "library", "church"],
    "zorg": ["zorg", "ziekenhuis", "ziekenhuizen", "zorginstelling", "verpleeghuis",
             "verzorgingshuis", "kliniek", "tandarts", "apotheek", "wachtkamer",
             "praktijk", "hospital", "healthcare", "clinic", "dental", "care home"],
}

PRODUCT_TOKENS = {
    "spanplafond": ["spanplafond", "spanplafonds", "stretch ceiling", "stretch ceilings"],
    "akoestisch": ["akoestisch", "akoestische", "akoestiek", "geluidsdemping",
                   "nagalm", "galm", "acoustic", "acoustics", "sound absorb",
                   "soundproof", "reverberation"],
    "gespannen-wand": ["gespannen wand", "spanwand", "wandbespanning",
                       "stretched wall", "wall covering", "fabric wall"],
    "licht": ["lichtobject", "lichtplafond", "verlichting", "lichtkoepel",
              "backlit", "light object", "luminous ceiling", "lighting"],
}

# The consumer signal. NOT a sector: a counter-reading. Michael sells to companies
# that own big public rooms, so Dutch demand dominated by bathrooms, DIY chains and
# price-per-m2 is demand he cannot serve, however large the number looks.
CONSUMER_TOKENS = [
    "badkamer", "bathroom", "woonkamer", "slaapkamer", "keuken", "zolder",
    "huis", "thuis", "woning", "woonhuis", "appartement",
    "zelf", "doe het zelf", "diy", "zelf plaatsen", "zelf maken",
    "hornbach", "gamma", "praxis", "karwei", "plameco", "bauhaus", "ikea",
    "goedkoop", "aanbieding", "tweedehands", "marktplaats",
]

# Brands we are not, tracked separately: a competitor's name inside our demand.
BRAND_TOKENS = ["plameco", "hornbach", "gamma", "praxis", "karwei", "bauhaus",
                "barrisol", "clipso", "newmat", "extenzo"]


def _hit(keyword: str, tokens: list[str]) -> list[str]:
    """Substring match, lowercased. Dutch compounds are why it is not word-boundary."""
    k = keyword.lower()
    return [t for t in tokens if t in k]


def is_domain(keyword: str) -> bool:
    return bool(_hit(keyword, DOMAIN_TOKENS))


def sectors_for(keyword: str) -> list[str]:
    """Sectors a keyword is credited to. Empty unless it is a domain term."""
    if not is_domain(keyword):
        return []
    return [s for s, toks in SECTOR_TOKENS.items() if _hit(keyword, toks)]


def products_for(keyword: str) -> list[str]:
    return [p for p, toks in PRODUCT_TOKENS.items() if _hit(keyword, toks)]


def is_consumer(keyword: str) -> bool:
    return bool(_hit(keyword, CONSUMER_TOKENS))


def brands_in(keyword: str) -> list[str]:
    return _hit(keyword, BRAND_TOKENS)


# Terms that match a sector and a domain token and STILL are not demand for this
# business. Found by reading every credited term rather than trusting the totals:
# `plafond lamp kantoor` is someone buying a light fitting, `scheidingswand kantoor
# tweedehands` is second-hand furniture, and `plafond zwembad ingestort` is a news
# story about a pool ceiling COLLAPSING. Each sector therefore reports two numbers,
# and the verdict band is set on the smaller, conservative one.
NOISE_TOKENS = [
    "lamp", "lampen", "luster", "kroonluchter",
    "tweedehands", "marktplaats", "gebruikt", "huren", "occasion",
    "ingestort", "instorten", "schimmel", "lekkage",
    "monaco", "oceanografisch",
]


def is_noise(keyword: str) -> bool:
    return bool(_hit(keyword, NOISE_TOKENS))


# --- the verdict bands (B4-A42) --------------------------------------------
# Applied to the summed monthly volume of the exact terms credited to a sector.
BAND_REAL = 100
BAND_THIN = 10


def band(total_volume: int) -> str:
    if total_volume >= BAND_REAL:
        return "real"
    if total_volume >= BAND_THIN:
        return "thin"
    return "none"


# --- the six queries locked at P-1, for the delta (B4-L12) -----------------
P1_LOCKED_QUERIES = [
    "spanplafond zwembad",
    "akoestisch plafond kantoor",
    "akoestisch plafond school",
    "spanplafond hotel",
    "stretch ceiling swimming pool",
    "acoustic ceiling office",
]

# --- round 2: the same six sectors in the words a buyer actually uses -------
# WHY. Round 1 seeded every sector as `plafond <sector>` and returned ZERO rows
# for school and for museum. A zero verdict is the most consequential thing this
# slice can say, and one phrasing is not enough to support it: a Dutch facility
# manager with a noisy classroom searches `akoestiek`, `geluidsdemping` or
# `nagalm`, not `plafond school`. These seeds test the sectors in the acoustic
# and product vocabulary before any sector is reported as having no demand.
SECTOR_SEEDS_NL_ROUND2 = {
    "zwembad": ["akoestiek zwembad", "spanplafond zwembad", "plafond zwembad akoestisch"],
    "kantoor": ["akoestiek kantoor", "geluidsdemping kantoor", "spanplafond kantoor",
                "akoestische panelen kantoor"],
    "school": ["akoestiek school", "geluidsdemping school", "akoestiek klaslokaal",
               "plafond klaslokaal", "akoestische panelen school"],
    "hotel-horeca": ["akoestiek restaurant", "geluidsdemping restaurant",
                     "spanplafond hotel", "akoestiek horeca"],
    "museum-cultuur": ["akoestiek museum", "akoestiek theater", "plafond theater"],
    "zorg": ["akoestiek ziekenhuis", "geluidsdemping zorg", "plafond ziekenhuis akoestisch"],
}

ROUND2_SEEDS_NL = [s for v in SECTOR_SEEDS_NL_ROUND2.values() for s in v]

ALL_SEEDS_NL = PRODUCT_SEEDS_NL + list(SECTOR_SEEDS_NL.values()) + ROUND2_SEEDS_NL
ALL_SEEDS_EN = PRODUCT_SEEDS_EN + list(SECTOR_SEEDS_EN.values())
