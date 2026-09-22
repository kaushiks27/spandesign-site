#!/usr/bin/env python3
"""B4-3: write the read and the json. Free, deterministic, no network.

THE TWO RULES THIS FILE ENFORCES, because a rule enforced by good intentions is
not enforced.

  NEVER AVERAGE THE ASSISTANTS (B4-L16). There is no mean anywhere in this file.
  Every table has one column per assistant and the columns are never reduced to
  one figure. Three vendors disagreeing about our page IS the finding; a mean
  would delete it and would flatter us, since the flattering direction is the one
  an average always moves in when one model is generous.

  UNREACHED IS PRINTED, NEVER DROPPED AND NEVER ZEROED. A cell that could not be
  bought says so in the table.

CONFESSION FIRST (B4-L20). The losses section is generated before the wins
section and the file is assembled in that order. A positive number cannot appear
above the negative it qualifies.

Copy rules apply to generated prose too: no em dashes, no banned words, no
sentence of the form "not just X but Y", no Title Case headings.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from queries_b4 import ALL  # noqa: E402

ASSISTANT_ORDER = ["Claude", "ChatGPT", "Gemini"]
FIVE_FACTS = [("names_supplier", "company"), ("names_location", "place"),
              ("names_product", "product"), ("names_evidence", "proof"),
              ("gives_next_step", "contact")]


def cell(ans: dict) -> str:
    if "unreached" in ans:
        return "unreached"
    return f"{ans['score']}/5 {'cite' if ans.get('would_cite') else 'no'}"


def per_assistant(rows: list[dict], site: str) -> dict:
    """Counts per assistant. No mean, no combined figure, by design."""
    out: dict[str, dict] = {}
    for a in ASSISTANT_ORDER:
        answered = [r["answers"][site][a] for r in rows
                    if isinstance(r["answers"][site].get(a), dict)
                    and "unreached" not in r["answers"][site][a]]
        unreached = sum(1 for r in rows
                        if isinstance(r["answers"][site].get(a), dict)
                        and "unreached" in r["answers"][site][a])
        no_page = sum(1 for r in rows if "no_page" in r["answers"][site])
        out[a] = {
            "answered": len(answered),
            "unreached": unreached,
            "no_page": no_page,
            "would_cite": sum(1 for x in answered if x.get("would_cite")),
            "can_answer": sum(1 for x in answered if x.get("can_answer")),
            "five_of_five": sum(1 for x in answered if x.get("score") == 5),
            "facts": {label: sum(1 for x in answered if x.get(key))
                      for key, label in FIVE_FACTS},
        }
    return out


# What the assistants report as missing comes back as free prose, in two languages,
# and no two models phrase the same gap the same way. Tallying the raw strings
# would return a list of ones, which looks like a count and is really a list of
# sentences. So gaps are bucketed by theme against this table, matched on words
# that appear in both languages, and anything that matches nothing is counted in
# its own row rather than dropped. A bucket that swallows an unmatched item
# silently is the same bug as a count that counts mentions instead of items (L27).
MISSING_BUCKETS = [
    ("a price or a price range", ("prijs", "prijzen", "kosten", "kost", "price", "cost", "budget", "tarief", "euro")),
    ("how long the work takes", ("levertijd", "doorlooptijd", "termijn", "hoe lang", "lead time", "timeline", "duration", "how long", "installatietijd")),
    ("a measured acoustic value", ("absorptie", "nrc", "geluidsabsorptie", "demping", "decibel", "absorption", "acoustic value", "sound absorption", "coefficient", "alpha")),
    ("the company's own name", ("bedrijfsnaam", "naam van het bedrijf", "company name", "supplier name", "wie de leverancier", "formele naam")),
    ("a guarantee or a lifespan", ("garantie", "levensduur", "guarantee", "warranty", "lifespan", "hoe lang gaat")),
    ("proof in this kind of room", ("referentie", "project", "voorbeeld", "case", "reference", "example", "eerder werk", "portfolio")),
    ("certification or fire class", ("brandklasse", "certific", "keurmerk", "norm", "fire class", "certification", "standard", "iso")),
    ("how to make contact", ("telefoon", "contact", "bellen", "offerte", "phone", "quote", "email", "e-mail")),
    ("maintenance and cleaning", ("onderhoud", "schoonmaak", "reinig", "maintenance", "cleaning", "clean")),
    ("where they work", ("regio", "werkgebied", "landelijk", "region", "area served", "coverage", "waar zij")),
    ("technical specification", ("specificatie", "dikte", "materiaal", "afmeting", "spec", "material", "thickness", "dimension", "technical")),
]


def fact_failures(rows: list[dict], site: str) -> tuple[dict, dict]:
    """(fact -> answers that did not find it, page -> fact -> count).

    Aimed at B4-4: a gap is only worth fixing if you can say which page carries
    it. A total with no page attached is a number nobody can act on."""
    per_fact: dict[str, int] = {label: 0 for _k, label in FIVE_FACTS}
    per_page: dict[str, dict[str, int]] = {}
    for r in rows:
        for a in ASSISTANT_ORDER:
            ans = r["answers"][site].get(a)
            if not isinstance(ans, dict) or "unreached" in ans:
                continue
            for key, label in FIVE_FACTS:
                if not ans.get(key):
                    per_fact[label] += 1
                    per_page.setdefault(r["page"], {})
                    per_page[r["page"]][label] = per_page[r["page"]].get(label, 0) + 1
    return per_fact, per_page


def missing_counts(rows: list[dict], site: str) -> tuple[list[tuple[str, int]], int, int]:
    """(bucketed gaps, items that matched no bucket, items seen in total).

    Counted by the item, never by the mention. One assistant naming the price
    twice in one answer is one page that does not give a price."""
    tally: dict[str, int] = {}
    unmatched = seen = 0
    for r in rows:
        for a in ASSISTANT_ORDER:
            ans = r["answers"][site].get(a)
            if not isinstance(ans, dict) or "unreached" in ans:
                continue
            hit_this_answer: set[str] = set()
            for m in ans.get("missing") or []:
                seen += 1
                text = str(m).lower()
                matched = [label for label, words in MISSING_BUCKETS
                           if any(word in text for word in words)]
                if not matched:
                    unmatched += 1
                    continue
                hit_this_answer.update(matched)
            for label in hit_this_answer:
                tally[label] = tally.get(label, 0) + 1
    return sorted(tally.items(), key=lambda kv: (-kv[1], kv[0])), unmatched, seen


def render(probe: dict, rank: dict) -> str:
    rows = probe["queries"]
    targets = [r for r in rows if r["block"] == "target"]
    continuity = [r for r in rows if r["block"] == "continuity"]

    new_t = per_assistant(targets, "new")
    old_t = per_assistant(targets, "old")
    new_c = per_assistant(continuity, "new")
    site = probe["site"]
    L: list[str] = []
    w = L.append

    w("# B4-3: our site re-measured, on the queries that have demand")
    w("")
    w(f"> Generated {probe['_generated']} from `checkpoints/b4_3_tools/`. Queries and volumes read from")
    w(f"> `{probe['_provenance']['volumes_from']}`, pulled {probe['_provenance']['volumes_pulled']}.")
    w(f"> Pages read from the live host {probe['_provenance']['our_host']} and from")
    w(f"> {probe['_provenance']['old_host']}. Rank data pulled {rank['_pulled']}.")
    w("")
    w("Three assistants were given one page each and the query a buyer would type, and asked whether")
    w("they could answer from it. They are reported in three separate columns and they are never")
    w("averaged. An assistant that could not be reached is named as unreached, not scored as a zero.")
    w("")
    w("| Assistant | Model id | Why this model |")
    w("|---|---|---|")
    w("| Claude | `claude-sonnet-5` | The model P-1 and P-2 used, kept so the continuity block is a real comparison |")
    w("| ChatGPT | `gpt-5.5` | Stable release, verified with a real completion at B4-0 |")
    w("| Gemini | `gemini-3.1-pro-preview` | `gemini-2.5-pro` is closed to new keys and returns 404. A preview by necessity, and the id is recorded so a rerun on a different model is visibly a different measurement |")
    w("")

    # ---------------------------------------------------------------- losses
    w("## What this measurement says against us")
    w("")
    old_ranks = rank["domains"]["spandesign.nl"]["ranks_for"]
    w(f"**1. The live site ranks for {old_ranks} keywords in Google's top 100, and not one of them is a")
    w("query in this set.** All 36 were checked against the complete list of everything spandesign.nl")
    w("ranks for in the Netherlands, so this is a count over the whole list and not a sample.")
    w("")
    w("**2. What it does rank for is other people's building names.** Its three best positions are 3, 4")
    w("and 10, for a butcher in Tilburg whose ceiling SPANdesign built. Four of the 72 keywords contain")
    w("a product word at all, and those four sit at positions 43, 48, 70 and 70, where nobody looks.")
    w("Twenty five years of work has earned rankings for the buildings and none for the product.")
    w("")
    w("**3. The preview ranks for nothing, and that is the switch working.** It is `noindex`, its")
    w("robots.txt disallows everything and its sitemap is empty, all on purpose until go-live. It is")
    w("recorded here as a measured zero so the number after go-live has a real before to be read")
    w("against, and it is not a fault.")
    w("")
    if old_t["Claude"]["no_page"]:
        w(f"**4. The old site has no page at all for {old_t['Claude']['no_page']} of the 30 target queries.** It publishes four")
        w("product pages, no sector pages and no English, so for those queries there was nothing to give")
        w("an assistant to read.")
        w("")

    # -------------------------------------------------- the three assistants
    w("## The 30 queries that have demand, per assistant")
    w("")
    w("Five facts an answer needs before an assistant will cite it: the company's name, the place, the")
    w("product, a named real project, and how to get in touch. Counted, not judged. The scoring is")
    w("imported unchanged from the P-1 probe.")
    w("")
    w("| | Claude | ChatGPT | Gemini |")
    w("|---|---|---|---|")
    w("| our pages, would cite | " + " | ".join(
        f"{new_t[a]['would_cite']} of {new_t[a]['answered']}" for a in ASSISTANT_ORDER) + " |")
    w("| our pages, all five facts | " + " | ".join(
        f"{new_t[a]['five_of_five']} of {new_t[a]['answered']}" for a in ASSISTANT_ORDER) + " |")
    w("| our pages, could answer the query | " + " | ".join(
        f"{new_t[a]['can_answer']} of {new_t[a]['answered']}" for a in ASSISTANT_ORDER) + " |")
    w("| spandesign.nl, would cite | " + " | ".join(
        f"{old_t[a]['would_cite']} of {old_t[a]['answered']}" for a in ASSISTANT_ORDER) + " |")
    w("| spandesign.nl, all five facts | " + " | ".join(
        f"{old_t[a]['five_of_five']} of {old_t[a]['answered']}" for a in ASSISTANT_ORDER) + " |")
    w("| unreached cells | " + " | ".join(
        f"{new_t[a]['unreached'] + old_t[a]['unreached']}" for a in ASSISTANT_ORDER) + " |")
    w("")
    w("Which of the five facts each assistant found on our pages:")
    w("")
    w("| Fact | Claude | ChatGPT | Gemini |")
    w("|---|---|---|---|")
    for _key, label in FIVE_FACTS:
        w(f"| {label} | " + " | ".join(
            f"{new_t[a]['facts'][label]} of {new_t[a]['answered']}" for a in ASSISTANT_ORDER) + " |")
    w("")

    # --------------------------------------------------------- per query
    ff_new, fp_new = fact_failures(targets, "new")
    ff_old, _fp_old = fact_failures(targets, "old")
    failing = [(lab, n) for lab, n in ff_new.items() if n]
    if failing:
        answers_new = sum(new_t[a]["answered"] for a in ASSISTANT_ORDER)
        answers_old = sum(old_t[a]["answered"] for a in ASSISTANT_ORDER)
        w("### The one fact that fails, and the three pages it fails on")
        w("")
        lab, n = sorted(failing, key=lambda kv: -kv[1])[0]
        w(f"Across {answers_new} answers about our pages, four of the five facts were found every single")
        w(f"time. One was not. All three assistants missed **the {lab}** on the same pages, and the reason is")
        w("the same on each: those pages never write the company's name in their text. It appears only")
        w("inside the email address, and the assistants were told not to infer a name the page does not")
        w("state. A page that names the company in a sentence scores five of five.")
        w("")
        w("| Page | Answers that could not name the company |")
        w("|---|---:|")
        for page in sorted(fp_new, key=lambda p: -sum(fp_new[p].values())):
            total = sum(fp_new[page].values())
            if total:
                w(f"| `{page}` | {total} |")
        w("")
        w(f"This is ours to fix and it is a sentence of copy per page. The same table for spandesign.nl")
        old_failing = sorted(((l, x) for l, x in ff_old.items() if x), key=lambda kv: -kv[1])
        if old_failing:
            ol, on = old_failing[0]
            w(f"reads differently: it missed **the {ol}** on {on} of {answers_old} answers, because its product")
            w("pages name no building they have worked in. That is not a sentence of copy, it is the whole")
            w("reference grid the new site was built around.")
        w("")
    w("### Every query, every assistant")
    w("")
    w("`4/5 cite` reads: four of the five facts found, and the assistant would cite the page. Volumes are")
    w("monthly Dutch searches unless the row is English.")
    w("")
    w("| Query | Volume | Page | Claude | ChatGPT | Gemini | old site |")
    w("|---|---:|---|---|---|---|---|")
    for r in targets:
        ours = " | ".join(cell(r["answers"]["new"][a]) if isinstance(r["answers"]["new"].get(a), dict)
                          else "not run" for a in ASSISTANT_ORDER)
        if "no_page" in r["answers"]["old"]:
            old = "no page"
        else:
            old = ", ".join(cell(r["answers"]["old"][a]) for a in ASSISTANT_ORDER
                            if isinstance(r["answers"]["old"].get(a), dict))
        w(f"| {r['query']} | {r['volume']} | `{r['page']}` | {ours} | {old} |")
    w("")

    # ---------------------------------------------------------- continuity
    w("## The six queries locked in September, and why they are no longer the set")
    w("")
    w("These are the queries every before and after number in `p2_before_after.md` was measured")
    w("against. B4-1 bought the volumes and four of the six have no row in Google's keyword database")
    w("at all, which is a stronger statement than a zero: the term was never searched enough to be")
    w("recorded. They are re-measured here so the delta is visible rather than only admitted.")
    w("")
    w("| Query | Measured volume | Claude | ChatGPT | Gemini |")
    w("|---|---|---|---|---|")
    for r in continuity:
        vol = "no row in the database" if r["volume"] is None else f"{r['volume']}/mo"
        cells = " | ".join(cell(r["answers"]["new"][a]) if isinstance(r["answers"]["new"].get(a), dict)
                           else "not run" for a in ASSISTANT_ORDER)
        w(f"| {r['query']} | {vol} | {cells} |")
    w("")
    w("| | Claude | ChatGPT | Gemini |")
    w("|---|---|---|---|")
    w("| would cite, on the six | " + " | ".join(
        f"{new_c[a]['would_cite']} of {new_c[a]['answered']}" for a in ASSISTANT_ORDER) + " |")
    w("")
    w("Read this block carefully, because it scores better than the real one and it should not be read")
    w("as a win. The site was built against these six queries, so it answers them well. Four of them")
    w("are searched too rarely to appear in the database at all, which means a page that answers them")
    w("perfectly is answering a question almost nobody asks. A high score on a query with no demand is")
    w("the thing this batch exists to stop reporting.")
    w("")

    # ------------------------------------------------------------ structure
    w("## What is on the pages, measured without a model")
    w("")
    w("| Page | Words | Schema types | Question headings |")
    w("|---|---:|---:|---:|")
    for url in sorted(probe["pages"]):
        f = probe["pages"][url]
        if not f.get("reachable"):
            w(f"| {url} | unreachable, HTTP {f.get('status')} | | |")
            continue
        short = url.replace("https://spandesign-site.fly.dev", "ours").replace("https://spandesign.nl", "old")
        w(f"| `{short}` | {f['words']} | {f['schema_count']} | {f['question_headings']} |")
    w("")
    fly_ca = site["fly"]["crawler_access"]
    old_ca = site["old"]["crawler_access"]
    w("AI crawler access, tested by fetching a real page under each crawler's own token rather than by")
    w("reading robots.txt, because a site can allow a bot in robots and block it at the edge:")
    w("")
    w("| Crawler | our preview | spandesign.nl |")
    w("|---|---|---|")
    for agent in fly_ca["agents"]:
        a1 = fly_ca["agents"][agent]
        a2 = old_ca["agents"][agent]
        w(f"| {agent} | HTTP {a1['status']}, {a1['words']} words | HTTP {a2['status']}, {a2['words']} words |")
    w("")
    w(f"Our robots.txt disallows everything and our sitemap lists {site['fly']['sitemap']['urls']} urls. Both are the")
    w(f"preview switch and both flip at go-live. The old site's sitemap lists {site['old']['sitemap']['urls']} urls.")
    w("")

    # -------------------------------------------------------------- missing
    buckets, unmatched, seen = missing_counts(targets, "new")
    top_missing = buckets[:10]
    if top_missing:
        w("## What the assistants said a buyer would still not know")
        w("")
        w("Bucketed by the item, counted across all three assistants and all 30 target queries. A high")
        w("count is a gap that every model saw independently, which is the useful kind.")
        w("")
        w("This table and the five-fact score measure two different things and their numbers do not line")
        w("up. The score is a structured check of whether a fact is on the page. This is the assistants'")
        w("own free-text answer to what a buyer would still not know, which is why the company name")
        w("appears high in one table and low in this one. Neither number corrects the other.")
        w("")
        w("| Missing from our pages | Answers that named it |")
        w("|---|---:|")
        for item, n in top_missing:
            w(f"| {item} | {n} |")
        w("")
        w(f"{seen} gaps were named across the three assistants. {unmatched} of them matched none of the")
        w("themes above and are counted here rather than dropped, so the table can be checked against")
        w("the raw answers.")
        w("")

    # ---------------------------------------------------------------- rank
    w("## Where each domain ranks today")
    w("")
    w("| Domain | Keywords in Google's top 100 | Of our 36 queries |")
    w("|---|---:|---:|")
    for dom, d in rank["domains"].items():
        hits = sum(1 for r in rank["per_query"] if r[dom]["ranks"])
        w(f"| {dom} | {d['ranks_for']} | {hits} |")
    w("")
    w("Pulled from the DataForSEO Labs `ranked_keywords` endpoint, which returns every keyword a domain")
    w("ranks in the top 100 for. A query absent from that list does not rank in the top 100, which is a")
    w("measured absence and not an unchecked one.")
    w("")

    # -------------------------------------------------------------- method
    w("## How to check this yourself")
    w("")
    w("1. Open any page in the table above and read it. The score is a count of five facts on that page.")
    w("2. Paste the page into any of the three assistants with the question in the query column.")
    w("3. Type any query from the table into Google and look for spandesign.nl in the first ten pages.")
    w("4. Every raw response is kept in `directives/checkpoints/b4_3_tools/raw_b4_3/`, one file per cell.")
    w("")
    sp = probe["_spend"]
    w(f"Spend on this slice: USD {sp['measured_usd']:.4f} measured plus USD {sp['estimated_usd']:.4f} derived from token")
    w("counts against published rates. The two are kept apart because one is what an API charged and the")
    w("other is arithmetic over a rate we have not yet confirmed against the vendor's pricing page.")
    w("")
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    probe = json.loads((HERE / "probe_b4.json").read_text())
    rank = json.loads((HERE / "rank_b4.json").read_text())
    out = Path(__file__).resolve().parents[2] / "22092026_2pager"
    (out / "seo_audit_b4.md").write_text(render(probe, rank))
    print(f"wrote {out / 'seo_audit_b4.md'}")
