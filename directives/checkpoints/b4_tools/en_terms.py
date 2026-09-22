#!/usr/bin/env python3
"""B4-1: the English keyword set, supplied by us because it cannot be discovered.

WHY THIS FILE EXISTS AT ALL, AND WHY THAT IS A DISCLOSURE.
`dataforseo_labs/locations_and_languages` holds no English keyword database for
the Netherlands (Dutch only) or Belgium (French, Dutch, German). So the English
half of this research CANNOT be gathered the way the Dutch half was: there is
nothing to ask "what else do people type". Google Ads will still return a volume
for any English term in those markets, so what is measurable is a list we write.

That makes the two halves different kinds of evidence, and the report says so:
Dutch terms were FOUND by the API and then measured; English terms were CHOSEN by
us and only measured. A term missing from this list is missing because we did not
think of it, not because nobody searches it. The Dutch half carries no such hole.

HOW THE LIST WAS BUILT. Four parts, each traceable:
  1. the four products from the site's own taxonomy, in English;
  2. the six sectors crossed with the two products we actually sell into them;
  3. the two English queries locked at P-1, verbatim, so the delta is measurable;
  4. the commercial and intent variants of the Dutch terms that the harvest showed
     carry real Dutch volume (cost, price, installation, supplier), translated.
"""
from __future__ import annotations

PRODUCTS = [
    "stretch ceiling", "stretch ceilings", "acoustic ceiling", "acoustic ceilings",
    "stretched wall", "stretched walls", "light object", "luminous ceiling",
    "backlit ceiling", "printed ceiling", "tensioned ceiling", "membrane ceiling",
    "fabric ceiling", "acoustic panels", "sound absorbing ceiling",
]

SECTOR_CROSSES = [
    "stretch ceiling swimming pool", "acoustic ceiling swimming pool",
    "swimming pool ceiling", "pool ceiling",
    "acoustic ceiling office", "stretch ceiling office", "office ceiling",
    "office acoustics", "acoustic panels office",
    "acoustic ceiling school", "stretch ceiling school", "school ceiling",
    "classroom acoustics", "acoustic ceiling classroom",
    "stretch ceiling hotel", "acoustic ceiling hotel", "hotel ceiling",
    "acoustic ceiling restaurant", "restaurant acoustics",
    "stretch ceiling museum", "acoustic ceiling museum", "museum ceiling",
    "stretch ceiling hospital", "acoustic ceiling hospital", "hospital ceiling",
    "healthcare acoustics",
]

# Verbatim, so the P-1 delta is a measurement and not a judgement call.
P1_ENGLISH = ["stretch ceiling swimming pool", "acoustic ceiling office"]

INTENT = [
    "stretch ceiling cost", "stretch ceiling price", "stretch ceiling installation",
    "stretch ceiling installer", "stretch ceiling supplier", "stretch ceiling company",
    "acoustic ceiling cost", "acoustic ceiling price", "acoustic ceiling supplier",
    "acoustic ceiling installation", "reverberation time", "sound absorption ceiling",
    "stretch ceiling netherlands", "acoustic ceiling netherlands",
    "stretch ceiling belgium", "acoustic ceiling belgium",
]


def all_terms() -> list[str]:
    seen, out = set(), []
    for group in (PRODUCTS, SECTOR_CROSSES, P1_ENGLISH, INTENT):
        for t in group:
            if t not in seen:
                seen.add(t)
                out.append(t)
    return out


if __name__ == "__main__":
    ts = all_terms()
    print(len(ts), "English terms")
    for t in ts:
        print(" ", t)
