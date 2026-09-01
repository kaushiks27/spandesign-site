#!/usr/bin/env python3
"""
Build the two documents Michael signs off on, GENERATED from what actually ships.

Writing these by hand would create a second copy of the copy, and a second copy
drifts (CLAUDE.md principle 15: duplicated state is a bug). Both are read
straight out of `app/messages/nl.json` and `app/content/projects.json`, so the
doc Michael reads is the text on the site, by construction.

Outputs:
  copy_signoff_s2.md         every Dutch line on the 13 S-2 pages, page by page
  project_tags_for_michael.csv  all 36 projects with the branch and product tags
                                we set, the evidence, and a column for his answer
"""

import csv
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[3]
BUNDLE = ROOT / "directives/01092026_spandesign_site"
NL = json.loads((ROOT / "app/messages/nl.json").read_text())
PROJECTS = json.loads((ROOT / "app/content/projects.json").read_text())
DOWNLOADS = json.loads((ROOT / "app/content/downloads.json").read_text())

URLS = {
    "spanplafond": "/spanplafond", "akoestisch": "/akoestische-oplossingen",
    "gespannen-wand": "/gespannen-wanden", "licht": "/lichtarmaturen-en-objecten",
    "zwembad": "/branches/zwembad", "kantoor": "/branches/kantoor",
    "school": "/branches/school", "hotel-horeca": "/branches/hotel-horeca",
    "museum-cultuur": "/branches/museum-cultuur", "zorg": "/branches/zorg",
}


def page_block(title, url, page, product_names=None):
    out = [f"### {title}", f"`{url}`", ""]
    out += [f"**Titel.** {page['heading']}", "", f"**Intro.** {page['lead']}", ""]
    for s in page.get("sections", []):
        out.append(f"**{s['heading']}**")
        out += ["", *[f"{b}\n" for b in s["body"]]]
    if page.get("specs"):
        out.append("**De harde gegevens**")
        out.append("")
        out += [f"- {x}" for x in page["specs"]]
        out.append("")
    return out


def main():
    L = []
    A = L.append
    A("# Copy voor akkoord, S-2")
    A("")
    A("> Gegenereerd uit `app/messages/nl.json` door")
    A("> `directives/checkpoints/s2_tools/build_signoff_docs.py`. Dit is letterlijk de")
    A("> tekst die op de site staat, niet een samenvatting ervan. Bewerk dit bestand")
    A("> niet: geef de wijziging door, dan passen wij de site aan en draaien wij dit")
    A("> opnieuw.")
    A("")
    A("**Michael, wat wij van je nodig hebben:** lees de dertien pagina's hieronder en")
    A("geef per pagina akkoord of een correctie. De Engelse versie is een vertaling")
    A("hiervan, dus wat je hier wijzigt gaat daar mee.")
    A("")
    A("**Wat er bewust NIET staat.** Geen oprichtingsjaar, geen prijs, geen levertijd,")
    A("geen doorlooptijd. Die staan nergens op de oude site en in geen enkel")
    A("gespreksverslag, en wij verzinnen ze niet. Als je ze op de site wilt, geef dan")
    A("de cijfers door en wij zetten ze erin.")
    A("")
    A("## Producten")
    A("")
    for key in ["spanplafond", "akoestisch", "gespannen-wand", "licht"]:
        L.extend(page_block(NL["products"][key]["name"], URLS[key], NL["productPages"][key]))
    A("## Branches")
    A("")
    for key in ["zwembad", "kantoor", "school", "hotel-horeca", "museum-cultuur", "zorg"]:
        L.extend(page_block(NL["branches"][key]["name"], URLS[key], NL["branchPages"][key]))
    A("## Over ons")
    A("")
    L.extend(page_block("Over ons", "/over-ons", NL["aboutPage"]))
    A("## Veelgestelde vragen")
    A("")
    A("`/faq`")
    A("")
    for item in NL["faqPage"]["items"]:
        A(f"**{item['question']}**")
        A("")
        A(item["answer"])
        A("")
    A("## Downloads")
    A("")
    A("`/downloads`. De 17 bestanden van de oude site, in dezelfde vier groepen.")
    A("De film linkt naar YouTube in plaats van hem in te sluiten, omdat een")
    A("ingesloten speler cookies zet voordat de bezoeker toestemming heeft gegeven.")
    A("")
    for group in DOWNLOADS["groups"]:
        items = [i for i in DOWNLOADS["items"] if i["group"] == group]
        A(f"**{NL['downloadsPage']['groups'][group]}** ({len(items)})")
        A("")
        for i in items:
            A(f"- {i['title_nl']}")
        A("")
    A("## Contact")
    A("")
    A("`/contact`. Adres, telefoon en e-mail. Nog geen formulier: dat wordt de")
    A(f"vragenlijst. {NL['contactPage']['lead']}")
    A("")
    A("## Vragen aan jou")
    A("")
    A("1. Klopt het dat Coen Reijnen en Ton Schilders de juiste namen zijn om te noemen?")
    A("2. Wil je een oprichtingsjaar op de site? De bronnen spreken elkaar tegen")
    A("   (2012, 2013, \"meer dan 20 jaar\"), dus wij hebben er geen gezet.")
    A("3. De oude site noemt nergens een prijs, een levertijd of hoe het proces loopt.")
    A("   Dat zijn de drie dingen die een koper het eerste vraagt. Wil je ze erbij?")
    A("4. De pagina voor particulieren is vervallen. In de voettekst staat nu één regel")
    A("   die naar de showroom van Wuijts Wooncomfort verwijst. Akkoord?")
    A("5. Bij \"Sprinkler, inbouw\" stond op de oude site \"Spinkler\". Wij hebben de")
    A("   spelfout gecorrigeerd.")

    # CLAUDE.md principle 13 caps every .md at 300 lines. The whole document is
    # 375, so it splits at the branch pages, with a pointer each way.
    split = L.index("## Branches")
    part1 = L[:split] + [
        "---", "",
        "**De rest van de copy staat in "
        "[`copy_signoff_s2_part_2.md`](copy_signoff_s2_part_2.md)**: de zes",
        "branchepagina's, over ons, de veelgestelde vragen, downloads, contact, en de",
        "vijf vragen aan jou.", "",
    ]
    part2 = [
        "# Copy voor akkoord, S-2, deel 2",
        "",
        "> Vervolg op [`copy_signoff_s2.md`](copy_signoff_s2.md), waar de inleiding en",
        "> de vier productpagina's staan. Ook dit deel is gegenereerd uit",
        "> `app/messages/nl.json`; bewerk het niet met de hand.",
        "",
    ] + L[split:]

    out = BUNDLE / "copy_signoff_s2.md"
    out.write_text("\n".join(part1) + "\n")
    out2 = BUNDLE / "copy_signoff_s2_part_2.md"
    out2.write_text("\n".join(part2) + "\n")

    # ---- the tag confirmation sheet ----
    # The evidence quotes are the source page's own Dutch wording, except the
    # placeholder we wrote for pages that carry no text at all. Michael reads
    # this sheet, so that one gets translated too.
    NL_EVIDENCE = {
        "page carries a title and photographs only":
            "de pagina bevat alleen een titel en foto's",
    }
    csv_path = BUNDLE / "project_tags_for_michael.csv"
    with csv_path.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow([
            "project", "plaats", "branche (wij)", "zekerheid",
            "waarop gebaseerd", "producten (wij)",
            "wat de oude pagina zelf zegt over het gebouw",
            "producten volgens de oude pagina",
            "KLOPT DIT? (ja / nee + correctie)", "bron",
        ])
        for p in PROJECTS["items"]:
            w.writerow([
                p["display_name"], p["city"] or "",
                p["branch"] or "GEEN", p["branch_confidence"],
                (f'{p["branch_evidence"]["field"]}: {p["branch_evidence"]["quote"]}'
                 if p["branch_evidence"]["field"]
                 else NL_EVIDENCE.get(p["branch_evidence"]["quote"],
                                      p["branch_evidence"]["quote"])),
                ", ".join(p["products"]) or "GEEN",
                p["building_type_raw"] or "", 
                "; ".join(p["products_raw"] or []),
                "", p["source_url"],
            ])

    for f in (out, out2):
        n = len(f.read_text().splitlines())
        flag = "  OVER THE 300-LINE CAP" if n > 300 else ""
        print(f"wrote {f.relative_to(ROOT)} ({n} lines){flag}")
    print(f"wrote {csv_path.relative_to(ROOT)} ({len(PROJECTS['items'])} projects)")


if __name__ == "__main__":
    main()
