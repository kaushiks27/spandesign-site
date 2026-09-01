#!/usr/bin/env python3
"""
Build app/content/projects.json from the 36 scraped project pages.

Why a script and not a hand-written JSON file: every branch and product tag on
this site has to trace back to a field on a real scraped page (CLAUDE.md
principle 6, lesson L5). The TAGS table below carries my judgement, but each row
also names the SOURCE FIELD the judgement was read from and quotes a fragment of
it. The script then ASSERTS that the quoted fragment really appears in that field
of that page's JSON. If someone re-scrapes the site and a page changes, this
build fails loudly instead of shipping a tag whose evidence has evaporated.

`branch: None` is a first-class answer, not a gap to be filled. Ten of the 36
pages are a private house, a shop, a showroom, an ice rink, or carry nothing but
a title and photographs. Filing those under one of the six branches would be
inventing a reference, which is the cardinal sin on this project.
"""

import json
import pathlib
import sys
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parents[3]
SRC = ROOT / "directives/01092026_spandesign_site/site_text"
OUT = ROOT / "app/content/projects.json"

BRANCHES = ["zwembad", "kantoor", "school", "hotel-horeca", "museum-cultuur", "zorg"]
PRODUCTS = ["spanplafond", "akoestisch", "gespannen-wand", "licht"]

# slug -> (branch, confidence, evidence_field, evidence_fragment)
#         products = [(product, evidence_field, evidence_fragment), ...]
TAGS = {
    "aart-co-tilburg": (None, "none", None, "page carries a title and photographs only", []),
    "appartement-nesselande": (None, "none", "sector", "Particulier", [
        ("spanplafond", "products_used", "Spanplafond")]),
    "at-sea-dronten": ("hotel-horeca", "high", "sector", "horeca", []),
    "biennale-brabant-2012-tilburg": ("museum-cultuur", "high", "sector", "Kunst en cultuur", [
        ("licht", "products_used", "RGB LED verlichting"),
        ("gespannen-wand", "products_used", "glaspaviljoen")]),
    "biennale-brabant-2015-tilburg": ("museum-cultuur", "medium", "scope_description", "belevingsexpositie", []),
    "de-huyskamer-gilze": ("hotel-horeca", "high", "building_type", "Restaurant", [
        ("spanplafond", "scope_description", "Spanplafonds/folies"),
        ("akoestisch", "products_used", "akoestisch")]),
    "de-kuyper-royal-distillers-schiedam": ("museum-cultuur", "medium", "building_type", "Rijksmonument", [
        ("licht", "products_used", "lichtarmaturen en objecten")]),
    "entree-spandesign-tilburg": ("kantoor", "high", "building_type", "Kantoor", [
        ("spanplafond", "products_used", "spanplafond"),
        ("licht", "products_used", "LED strips")]),
    "first-impression-tilburg": (None, "none", "sector", "Audiovisuele toepassingen", []),
    "has-hogeschool-s-hertogenbosch": ("school", "high", "building_type", "Hogeschool", [
        ("licht", "products_used", "lichtarmatuur/object")]),
    "heilige-adrianuskerk-esbeek": ("school", "high", "building_type", "basisschool", [
        ("akoestisch", "products_used", "akoestisch")]),
    "huis-roodenburch-dordrecht": ("museum-cultuur", "medium", "building_type", "Monumentaal pand", [
        ("spanplafond", "products_used", "Spanplafond")]),
    "ijsbaan-stappegoor-tilburg": (None, "none", "sector", "Sport / recreatie", [
        ("licht", "products_used", "Lichtarmaturen en objecten")]),
    "ijsselland-ziekenhuis-capelle-aan-den-ijssel": ("zorg", "high", "building_type", "Ziekenhuis", [
        ("akoestisch", "products_used", "Akoestisch doek")]),
    "interpolis-achmea-tilburg": ("kantoor", "high", "building_type", "kantoor", [
        ("gespannen-wand", "products_used", "gespannen wand")]),
    "it-support-groep-tilburg": ("kantoor", "high", "building_type", "kantoorpand", [
        ("gespannen-wand", "products_used", "Gespannen wand")]),
    "kantoor-spandesign-tilburg": ("kantoor", "high", "building_type", "Kantoor", [
        ("spanplafond", "products_used", "Spanplafond"),
        ("gespannen-wand", "products_used", "Gespannen wanden")]),
    "kookstudio-van-beckhoven-oisterwijk": ("hotel-horeca", "medium", "sector", "horeca", [
        ("spanplafond", "products_used", "spanplafond")]),
    "mars-food-europe-veghel": ("kantoor", "high", "building_type", "kantoorpand", []),
    "ons-koningsoord-berkel-enschot": (None, "none", None, "page carries a title and photographs only", []),
    "passage-oisterwijk": (None, "none", None, "page carries a title and photographs only", []),
    "price-waterhouse-cooper": ("kantoor", "low", "client_name", "Price Waterhouse Cooper", []),
    "prins-heerlijk-tilburg": ("hotel-horeca", "high", "building_type", "Lunchcaf", []),
    "receptie-endemol-amsterdam": ("kantoor", "high", "building_type", "Hoofdkwartier", [
        ("akoestisch", "products_used", "akoestische oplossing")]),
    "rmr-inspiratieruimtes-moergestel": (None, "none", "building_type", "showroom", [
        ("spanplafond", "products_used", "Spanplafonds")]),
    "scholengemeenschap-de-rooi-pannen-tilburg": ("school", "high", "building_type", "scholengemeenschap", [
        ("akoestisch", "products_used", "Akoestische folie"),
        ("spanplafond", "products_used", "akoestisch spanplafond")]),
    "slagerij-hein-hendriks-tilburg": (None, "none", "building_type", "Winkel", [
        ("spanplafond", "products_used", "Spanplafond")]),
    "sonos-hilversum": ("kantoor", "high", "building_type", "Kantoor", [
        ("gespannen-wand", "products_used", "gespannen wand"),
        ("licht", "products_used", "LED-verlichting")]),
    "subtropisch-zwembad-ooghduyne-julianadorp": ("zwembad", "high", "building_type", "Subtropisch zwembad", [
        ("akoestisch", "products_used", "Akoestisch plafond")]),
    "theaters-tilburg": ("museum-cultuur", "high", "building_type", "theater", []),
    "wenteltrap-utrecht": ("kantoor", "high", "building_type", "Kantoorpand", []),
    "woonhuis-gilze": (None, "none", "sector", "Particulier", []),
    "woonhuis-goirle": (None, "none", "sector", "Particulier", [
        ("akoestisch", "products_used", "Akoestisch spanplafond"),
        ("spanplafond", "products_used", "spanplafond")]),
    "xelion-delft": ("kantoor", "medium", "building_type", "Bedrijfspand", []),
    "zwembad-aquamar-katwijk": ("zwembad", "high", "building_type", "Zwembad", [
        ("spanplafond", "products_used", "spanplafond"),
        ("akoestisch", "products_used", "akoestisch")]),
    "zwembad-de-schelp-bergen-op-zoom": ("zwembad", "high", "building_type", "Zwembad", [
        ("spanplafond", "products_used", "Spanplafonds"),
        ("akoestisch", "products_used", "akoestisch")]),
}


def field_text(extracted, field):
    """A source field as one searchable lowercase string. Lists are joined."""
    v = extracted.get(field)
    if v is None:
        return ""
    if isinstance(v, list):
        return " | ".join(str(x) for x in v).lower()
    return str(v).lower()


# Projects whose client_name would print the same name on two cards. SPANdesign's
# own entrance and office both carry client_name "SPANdesign"; the page titles
# ("Entree SPANdesign", "Kantoor SPANdesign") tell them apart. Wenteltrap's
# client_name is "Mars Food Europe" (see known issue #11): the page's own title
# is the only name that page can vouch for. Still never typed by hand: the
# value comes from project_name on the same page.
NAME_FROM_PROJECT_TITLE = {
    "entree-spandesign-tilburg",
    "kantoor-spandesign-tilburg",
    "wenteltrap-utrecht",
}


def display_name(extracted, slug=None):
    """
    Never hand-written. client_name carries the correct casing where it exists;
    otherwise project_name with a duplicated trailing city removed.
    Same rule S-1 used for proof.json, kept identical so the two agree.
    """
    client = extracted.get("client_name")
    if client and slug not in NAME_FROM_PROJECT_TITLE:
        return client, "client_name"
    raw = extracted["project_name"]
    city = extracted.get("city")
    name = raw
    if city and name.lower().rstrip().endswith(city.lower()):
        name = name[: -len(city)].rstrip().rstrip(",").rstrip()
    if name.isupper():
        name = name.title().replace("Spandesign", "SPANdesign")
    return name, "project_name"


# slug -> city to publish, where the extracted city field is not a plain city.
# S-3 found two: the extractor wrote a note into wenteltrap-utrecht's city
# ("Veghel (paginatitel vermeldt Utrecht; de tekst noemt Veghel)") because the
# page title says Utrecht and the page text says Veghel. A disputed fact does not
# go on the page (lesson L5), so it publishes no city; the raw value survives in
# city_raw for Michael's sheet. HAS carried the alias "(Den Bosch)" in the field.
CITY_OVERRIDES = {
    "wenteltrap-utrecht": None,
    "has-hogeschool-s-hertogenbosch": "'s-Hertogenbosch",
}


def main():
    errors = []
    rows = []

    for path in sorted(SRC.glob("*.json")):
        doc = json.loads(path.read_text())
        if doc.get("page_type") != "project":
            continue
        slug = doc["slug"]
        e = doc["extracted"]

        if slug not in TAGS:
            errors.append(f"{slug}: no row in TAGS")
            continue
        branch, conf, ev_field, ev_frag, products = TAGS[slug]

        if branch is not None and branch not in BRANCHES:
            errors.append(f"{slug}: branch {branch!r} is not one of the six")

        # The assertion that makes a tag traceable rather than asserted.
        if ev_field is not None:
            if ev_frag.lower() not in field_text(e, ev_field):
                errors.append(
                    f"{slug}: branch evidence {ev_frag!r} not found in "
                    f"extracted.{ev_field} = {e.get(ev_field)!r}"
                )

        product_rows = []
        for product, pf, pfrag in products:
            if product not in PRODUCTS:
                errors.append(f"{slug}: product {product!r} is not one of the four")
            if pfrag.lower() not in field_text(e, pf):
                errors.append(
                    f"{slug}: product evidence {pfrag!r} not found in "
                    f"extracted.{pf} = {e.get(pf)!r}"
                )
            product_rows.append({"product": product, "field": pf, "quote": pfrag})

        name, name_from = display_name(e, slug)
        rows.append({
            "slug": slug,
            "display_name": name,
            "display_name_from": name_from,
            "project_name_raw": e["project_name"],
            "city": CITY_OVERRIDES.get(slug, e.get("city")) if slug in CITY_OVERRIDES else e.get("city"),
            "city_raw": e.get("city"),
            "branch": branch,
            "branch_confidence": conf,
            "branch_evidence": (
                {"field": ev_field, "quote": ev_frag} if ev_field
                else {"field": None, "quote": ev_frag}
            ),
            "products": [p["product"] for p in product_rows],
            "product_evidence": product_rows,
            # Kept verbatim so nothing the source said is lost when a tag is
            # withheld. Michael's confirmation sheet reads from this.
            "products_raw": e.get("products_used"),
            "building_type_raw": e.get("building_type"),
            "sector_raw": e.get("sector"),
            "source_url": doc["url"],
            "source_file": f"site_text/{slug}.json",
        })

    if errors:
        print("PROVENANCE CHECK FAILED:", file=sys.stderr)
        for x in errors:
            print("  -", x, file=sys.stderr)
        sys.exit(1)

    if len(rows) != 36:
        print(f"expected 36 projects, built {len(rows)}", file=sys.stderr)
        sys.exit(1)

    doc = {
        "_comment": (
            "Generated by directives/checkpoints/s2_tools/build_projects.py. Do not "
            "hand-edit: re-run the script. Every branch and product tag names the "
            "scraped source field it was read from, and the build fails if that "
            "field no longer contains the quoted fragment. branch:null means the "
            "source does not support any of the six branches - it is an answer, "
            "not a missing value."
        ),
        "_generated": "2026-09-01",
        "_source_of_truth": "directives/01092026_spandesign_site/site_text/*.json where page_type == 'project'",
        "_total": len(rows),
        "branches": BRANCHES,
        "products": PRODUCTS,
        "items": rows,
    }
    OUT.write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n")

    print(f"wrote {OUT.relative_to(ROOT)}  ({len(rows)} projects, all evidence verified)")
    bc = Counter(r["branch"] for r in rows)
    print("branch:", {k or "(null)": v for k, v in bc.most_common()})
    pc = Counter(p for r in rows for p in r["products"])
    print("product:", dict(pc.most_common()))
    print("untagged branch:", sorted(r["slug"] for r in rows if r["branch"] is None))


if __name__ == "__main__":
    main()
