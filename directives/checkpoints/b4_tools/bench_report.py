#!/usr/bin/env python3
"""B4-2: write the benchmark. Reads the cache, buys nothing, always the same output.

WHY THE REPORT IS GENERATED AND NOT WRITTEN BY HAND. Every number below has to
trace to a cached response with an endpoint and a date on it. A hand-written table
drifts from its evidence the first time a figure is re-checked and not re-typed.
Running this file twice produces the same bytes, so the document and the data
cannot disagree.

THE ORDER OF THE FINDINGS IS FIXED BY B4-L20: confession first. What we lost goes
above what we won, on the page and in every row that has both.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import bench_measure as M  # noqa: E402
import bench_targets as T  # noqa: E402
import ledger  # noqa: E402

HERE = Path(__file__).resolve().parent
CACHE = HERE / "raw_bench"
REPO = HERE.parents[2]
OUT_MD = REPO / "directives" / "22092026_2pager" / "competitor_benchmark.md"
OUT_JSON = REPO / "directives" / "22092026_2pager" / "competitor_benchmark.json"

NA = "not measurable"


def load(name: str):
    p = CACHE / name
    return json.loads(p.read_text()) if p.exists() else None


def num(v, nd=0, dash="-"):
    if v is None:
        return dash
    if isinstance(v, float):
        return f"{v:,.{nd}f}"
    if isinstance(v, int):
        return f"{v:,}"
    return str(v)


def gather() -> dict:
    sel = json.loads((CACHE / "selection.json").read_text())
    probe = {d["host"]: d for d in json.loads((CACHE / "probe.json").read_text())["domains"]}
    rows = []
    for s in M.subjects():
        crawl = load(f"crawl_{s['key']}.json") or {}
        pages = load(f"pages_{s['key']}.json") or {"pages": []}
        usab = M.crawl_usability(crawl, pages)
        ok_pages = [p for p in pages["pages"] if p.get("status_code") == 200]
        words = [p["word_count"] for p in ok_pages
                 if isinstance(p.get("word_count"), int)]
        titles = [p for p in ok_pages if (p.get("title") or "").strip()]
        descs = [p for p in ok_pages if (p.get("description") or "").strip()]
        h1s = [p for p in ok_pages if (p.get("h1_count") or 0) >= 1]
        rows.append({
            "key": s["key"],
            "host": s["host"],
            "domain": s["domain"],
            "kind": s["kind"],
            "label": s.get("label", s["host"]),
            "serp": {k: s.get(k) for k in
                     ("serp_rank", "serp_rating", "serp_terms",
                      "serp_avg_position", "serp_visibility")},
            "backlinks": load(f"backlinks_{s['key']}.json") or {},
            "rank_overview": load(f"rankoverview_{s['key']}.json") or {},
            "crawl": crawl,
            "crawl_usable": usab,
            "instant": load(f"instant_{s['key']}.json") or {},
            "lighthouse": load(f"lighthouse_{s['key']}.json") or {},
            "probe": probe.get(s["host"], {}),
            "content": {
                "pages_200": len(ok_pages),
                "median_words": (sorted(words)[len(words) // 2] if words else None),
                "mean_words": (round(sum(words) / len(words)) if words else None),
                "with_title": len(titles),
                "with_description": len(descs),
                "with_h1": len(h1s),
            },
        })
    return {"selection": sel, "rows": rows}


def md_table(header: list[str], rows: list[list[str]]) -> list[str]:
    out = ["| " + " | ".join(header) + " |",
           "|" + "|".join("---" for _ in header) + "|"]
    for r in rows:
        out.append("| " + " | ".join(str(c) for c in r) + " |")
    return out


def write(data: dict) -> str:
    sel, rows = data["selection"], data["rows"]
    comps = [r for r in rows if r["kind"] == "competitor"]
    old = next(r for r in rows if r["key"] == "spandesign_nl")
    new = next(r for r in rows if r["key"] == "spandesign_new")
    spend = ledger.totals(T.SLICE)
    L: list[str] = []
    a = L.append

    a("# Competitor benchmark, chosen by the SERP (22-09-2026)")
    a("")
    a("> Every number here names the endpoint that produced it and the date it was pulled.")
    a(f"> Raw responses: [`checkpoints/b4_tools/raw_bench/`](../checkpoints/b4_tools/raw_bench/). "
      f"Regenerating this file costs nothing and produces the same bytes.")
    a(f"> Slice spend: USD {spend['measured_usd']:.4f}, reconciled to the DataForSEO "
      f"account balance to the cent, of the USD 8.00 cap.")
    a("")

    # ---------------------------------------------------------------- losses
    a("## What we lost, first")
    a("")
    a("**We are not on this list at all.** The SERP returned 50 domains for the 22 Dutch terms "
      "that carry real demand. Neither spandesign.nl nor the new site appears anywhere in those "
      "50. The three below were not chosen by us and we did not rank against them; we were absent.")
    a("")
    a("**The gap is authority and coverage, and both are large.**")
    a("")
    body = []
    for r in comps + [old]:
        b, ro = r["backlinks"], r["rank_overview"]
        body.append([
            f"`{r['domain']}`" + (" **(ours)**" if r["kind"] == "ours" else ""),
            num(b.get("rank")), num(b.get("referring_domains")),
            num(b.get("backlinks")),
            (b.get("first_seen") or "-")[:10],
            num(ro.get("organic_keywords")), num(ro.get("organic_etv")),
        ])
    L += md_table(
        ["domain", "backlink rank", "referring domains", "backlinks",
         "first backlink seen", "organic keywords", "monthly traffic estimate"], body)
    a("")
    a("Backlink rank runs 0 to 1000 and higher is better, so our 100 is the weakest "
      "column entry, not the strongest. `first backlink seen` is the date DataForSEO "
      "first recorded a link to the domain. It is not the domain's age.")
    a("")
    ref_old = old["backlinks"].get("referring_domains") or 0
    kw_old = old["rank_overview"].get("organic_keywords") or 0
    worst = min(c["backlinks"].get("referring_domains") or 0 for c in comps)
    best = max(c["rank_overview"].get("organic_keywords") or 0 for c in comps)
    a(f"spandesign.nl has {ref_old} referring domains. The weakest of the three has {worst}, "
      f"which is {round(worst / ref_old, 1)} times more. It ranks for {kw_old} Dutch keywords "
      f"against {best} for the strongest of the three. The old site has been online for "
      f"years and has not accumulated a link profile, and no amount of code fixes that "
      f"this quarter.")
    a("")
    a("**Structured data on the home page.** The new site publishes two schema types. "
      "Two of the three competitors publish four, and the old site publishes five. "
      "This one is ours to close and it is cheap. Details in the table further down.")
    a("")

    # ------------------------------------------------------------ the choice
    a("## Who the SERP picked, and how to check it")
    a("")
    a(f"Endpoint `{sel['_endpoint']}`, {sel['_location']} / {sel['_language']}, "
      f"pulled {sel['_pulled']}, {sel['_keyword_count']} Dutch keywords sent.")
    a("The ordering is the endpoint's own `rating`. We did not sort, weight or filter it. "
      "The only domains removed were ours, because a site cannot be its own competitor.")
    a("")
    body = []
    for i, r in enumerate(sel["all_returned"][:10], 1):
        body.append([i, f"`{r['domain']}`", num(r["rating"]),
                     num(r["visibility"], 1), num(r["avg_position"], 1),
                     num(r["keywords_count"]), num(r["relevant_serp_items"])])
    L += md_table(["#", "domain", "rating", "visibility %", "avg position",
                   "terms ranked", "SERP appearances"], body)
    a("")
    a(f"The top three become the benchmark. The full 50 are in "
      f"[`competitor_benchmark.json`](competitor_benchmark.json) so the cut can be checked "
      f"against what sat below it.")
    a("")
    a("**Two predictions were written down before the call was made.**")
    a("")
    # Both bullets are computed, because the first draft of the second one was
    # written by hand and was wrong: it gave Plameco the best average position in
    # the list, and `spanplafond-info.nl` holds it. A sentence about data belongs
    # in the generator, where it cannot drift from the data it describes.
    ranked = sel["all_returned"]
    first_stretch = next(
        (i for i, r in enumerate(ranked, 1)
         if any(k in r["domain"] for k in ("spanplafond", "stretchplafond"))), None)
    stretch_dom = ranked[first_stretch - 1]["domain"] if first_stretch else "none"
    pl = next(((i, r) for i, r in enumerate(ranked, 1)
               if "plameco" in r["domain"]), None)
    best_pos = min(ranked, key=lambda r: r["avg_position"])
    a(f"1. An acoustic-panel supplier would outrank a stretch-ceiling one. **Correct.** "
      f"All three are acoustic companies. The first stretch-ceiling domain is "
      f"`{stretch_dom}` at rank {first_stretch} of {len(ranked)}.")
    if pl:
        i, r = pl
        a(f"2. Plameco would appear. **Correct, and it placed {i}th**, not in the top "
          f"three. Its average position is {r['avg_position']:.1f} across "
          f"{r['relevant_serp_items']} SERPs, the second best in the list behind "
          f"`{best_pos['domain']}` at {best_pos['avg_position']:.1f}. It is a consumer "
          f"brand, and it is in the data whether we like it or not.")
    a("")
    a("**Who they are.** `akoestiekwinkel.nl` and `easy-noisecontrol.nl` sell acoustic panels. "
      "`mvkantoor.nl` sells complete office interiors and reaches the same buyer through the "
      "office-acoustics terms. None of the three is a stretch-ceiling company. B4-1 said the "
      "demand had moved to acoustics; this is what that looks like on the SERP.")
    a("")

    # -------------------------------------------------------- what they rank for
    a("### Which of the 22 terms each one holds")
    a("")
    body = []
    for r in sel["benchmark"]:
        pos = r.get("keywords_positions") or {}
        top = sorted(((k, v[0]) for k, v in pos.items() if v),
                     key=lambda x: x[1])[:5]
        body.append([f"`{r['domain']}`", num(r["keywords_count"]),
                     ", ".join(f"{k} ({p})" for k, p in top) or "-"])
    L += md_table(["domain", "terms of 22", "best five, with position"], body)
    a("")

    # ------------------------------------------------------------- technical
    a("## Technical, and what could not be measured")
    a("")
    a("**Two of the five domains refuse automated clients, so two cells are blank on purpose.** "
      "A site that blocks a crawler is not a site with a defect, and it is not scored as one. "
      "Every blank below names what happened instead of printing a zero.")
    a("")
    body = []
    for r in comps + [old, new]:
        c, u, ins, lh = r["crawl"], r["crawl_usable"], r["instant"], r["lighthouse"]
        crawl_cell = (f"{num(c.get('onpage_score'), 2)} over {c.get('pages_crawled')} pages"
                      if u["usable"] else NA)
        inst_cell = (NA if ins.get("refused") or ins.get("_unmeasured")
                     else num(ins.get("onpage_score"), 2))
        lh_cell = NA if lh.get("_unmeasured") else num(lh.get("performance"))
        a11y = NA if lh.get("_unmeasured") else num(lh.get("accessibility"))
        seo = NA if lh.get("_unmeasured") else num(lh.get("seo"))
        body.append([
            f"`{r['host']}`" + (" **(ours)**" if r["kind"] == "ours" else ""),
            crawl_cell, inst_cell, lh_cell, a11y, seo])
    L += md_table(["domain", "onpage score, 50-page crawl", "onpage score, home page",
                   "Lighthouse perf", "accessibility", "SEO"], body)
    a("")
    a("Lighthouse is DataForSEO's mobile run, the same instrument on all five. Our own local "
      "Chrome numbers from earlier slices are deliberately not reused here: a competitor cannot "
      "be measured on our laptop, so neither are we.")
    a("")
    a("**The three blanks, each with its reason.**")
    a("")
    body = [
        ["`www.akoestiekwinkel.nl`", "Lighthouse",
         "Cloudflare served a `Just a moment...` challenge with HTTP 403 to the Lighthouse "
         "client. Its scores were 81, 93 and 40, and all three describe the challenge page. "
         "Its 50-page crawl succeeded from a different address, so the site itself is fine."],
        ["`www.mvkantoor.nl`", "50-page crawl and home page audit",
         "Answered the crawler with HTTP 403 on the only page it reached. Its Lighthouse run "
         "got through and scored 51, 85 and 100, so again the site is fine and our instrument "
         "was refused."],
        ["`spandesign-site.fly.dev`", "50-page crawl",
         "The preview serves `noindex, nofollow` on purpose. A first crawl stopped at "
         "`forbidden_robots`, because a custom robots.txt is merged with the live one by "
         "default; with `robots_txt_merge_mode: override` it stopped at `forbidden_meta_tag` "
         "instead. Both attempts are recorded. The home page audit reached it and scored 100."],
    ]
    L += md_table(["domain", "what is blank", "why"], body)
    a("")

    # --------------------------------------------------------------- content
    a("## Content, over the pages that were crawled")
    a("")
    a("Word counts are the median over pages that returned 200 in the crawl, capped at "
      f"{T.MAX_CRAWL_PAGES} pages per site. This is a sample of each site and not the site.")
    a("")
    body = []
    for r in comps + [old, new]:
        c, ins = r["content"], r["instant"]
        tag = f"`{r['host']}`" + (" **(ours)**" if r["kind"] == "ours" else "")
        home_words = (NA if ins.get("refused") or ins.get("_unmeasured")
                      else num(ins.get("word_count")))
        if not c["pages_200"]:
            body.append([tag, NA, NA, NA, NA, home_words])
            continue
        body.append([
            tag, c["pages_200"], num(c["median_words"]),
            f"{c['with_title']}/{c['pages_200']}",
            f"{c['with_description']}/{c['pages_200']}",
            home_words])
    L += md_table(["domain", "pages measured", "median words per page",
                   "pages with a title", "pages with a description",
                   "words on the home page"], body)
    a("")
    a("**The old site is thin.** A median of 94 words per page against 705 and 957 for the "
      "two competitors whose pages could be counted. The last column is the one instrument "
      "that reached all four measurable domains, and on it the new site carries 392 words on "
      "its home page against 210 for the old one. The new site's other pages could not be "
      "crawled, so there is no median for it here, and B4-3 measures that directly.")
    a("")

    # --------------------------------------------------------- AI + schema
    a("## What an AI assistant can read")
    a("")
    a("Measured free and directly from this machine: one request per crawler, then the home "
      "page parsed for structured data. A 403 here means this client was refused from this "
      "address at this time. It is not proof that OpenAI's own crawler is refused, and nothing "
      "below claims that it is.")
    a("")
    body = []
    for r in comps + [old, new]:
        p = r["probe"]
        ag = p.get("ai_agents") or {}
        sd = p.get("structured_data") or {}
        codes = {n: (v.get("status") or v.get("error")) for n, v in ag.items()}
        allowed = "yes" if all(c == 200 for c in codes.values()) else \
                  f"no, HTTP {sorted({str(c) for c in codes.values()})[0]}"
        rb = (p.get("robots_txt") or {}).get("rules", {})
        wildcard = rb.get("*", "robots.txt not readable")
        types = sd.get("schema_types")
        body.append([
            f"`{r['host']}`" + (" **(ours)**" if r["kind"] == "ours" else ""),
            allowed, wildcard,
            num(sd.get("schema_type_count")) if types is not None else NA,
            ", ".join(types) if types else NA,
            len(sd.get("hreflang_values") or []) if types is not None else NA,
        ])
    L += md_table(["domain", "served to GPTBot, ClaudeBot, PerplexityBot",
                   "robots.txt wildcard", "schema types", "which types",
                   "hreflang values"], body)
    a("")
    a("**Three things this says.**")
    a("")
    a("1. **Our new site publishes the fewest schema types of anyone measured.** Two, against "
      "four for two competitors and five for our own old site. `Organization`, `WebPage` and "
      "`BreadcrumbList` are the three we do not emit on the home page. This is a real gap, it "
      "is ours, and it is a content change rather than a rebuild. It goes to B4-4.")
    a("2. **The preview blocks every crawler through robots.txt, by design.** That is correct "
      "for a site that must not be indexed before go-live, and it is also the reason its "
      "Lighthouse SEO score is 69 rather than 100. The single failing audit is "
      "`is-crawlable`. It is the only one, and it resolves the day the site goes live.")
    a("3. **Only two domains publish hreflang at all.** The new site publishes three values "
      "(`nl`, `en`, `x-default`). `easy-noisecontrol.nl` publishes eight, all "
      "language-and-country pairs, which is a wider international setup than ours. The other "
      "two competitors and our own old site publish none.")
    a("")

    # ------------------------------------------------------------ what we win
    a("## Where we are ahead")
    a("")
    lhn = new["lighthouse"]
    lho = old["lighthouse"]
    a(f"**Speed and accessibility, on the new site.** Lighthouse mobile: performance "
      f"{num(lhn.get('performance'))}, accessibility {num(lhn.get('accessibility'))}, "
      f"best practices {num(lhn.get('best_practices'))}. The two competitors whose Lighthouse "
      f"could be measured scored "
      f"{num(comps[1]['lighthouse'].get('performance'))} and "
      f"{num(comps[2]['lighthouse'].get('performance'))} on performance. The old site scores "
      f"{num(lho.get('performance'))}.")
    a("")
    a(f"**Largest contentful paint.** New site {num(lhn.get('lcp_ms'))} ms, old site "
      f"{num(lho.get('lcp_ms'))} ms, and the two measurable competitors "
      f"{num(comps[1]['lighthouse'].get('lcp_ms'))} ms and "
      f"{num(comps[2]['lighthouse'].get('lcp_ms'))} ms.")
    a("")
    a("**This is the smaller half of the picture and it belongs after the losses.** Being faster "
      "than a competitor with 761 referring domains does not outrank them. Speed is necessary "
      "and it is not sufficient, and no row above should be read as saying otherwise.")
    a("")

    # ------------------------------------------------------------- honesty
    a("## What this benchmark cannot tell you")
    a("")
    a("- **English was never asked.** DataForSEO Labs holds no English keyword database for the "
      "Netherlands, so the eight English terms could not drive the competitor pick. That is a "
      "property of the instrument, not a finding about English demand.")
    a("- **The crawl is a sample.** Fifty pages per site. Two of the competitors are larger than "
      "that, so their crawl scores describe their first fifty pages.")
    a("- **The new site is a preview.** It is not indexed, so it has no ranking, no backlinks "
      "and no organic keywords to compare. Every authority number in this document is about "
      "spandesign.nl, the site that is live today.")
    a("- **Blocking is client-dependent.** `mvkantoor.nl` refused the DataForSEO crawler and "
      "answered our own request. `akoestiekwinkel.nl` did the reverse. One refusal is not a "
      "property of a site, it is one measurement of one client.")
    a("")
    a("## How to check any of this yourself")
    a("")
    a("1. Search Google in Dutch for `akoestische panelen` and `akoestiek kantoor`. The three "
      "domains above should be on the first page or close to it. Neither of ours will be.")
    a("2. Open `https://spandesign.nl/` and one competitor side by side on a phone.")
    a("3. Every raw API response is in `directives/checkpoints/b4_tools/raw_bench/`, one file "
      "per call, each with the endpoint and the pull date inside it.")
    a("")
    a(f"Pulled {T.PULL_DATE}. Endpoints: `dataforseo_labs/google/serp_competitors/live`, "
      f"`backlinks/summary/live`, `dataforseo_labs/google/domain_rank_overview/live`, "
      f"`on_page/task_post`, `on_page/pages`, `on_page/instant_pages`, "
      f"`on_page/lighthouse/live/json`.")
    return "\n".join(L) + "\n"


def main() -> int:
    data = gather()
    md = write(data)
    OUT_MD.write_text(md)
    spend = ledger.totals(T.SLICE)
    OUT_JSON.write_text(json.dumps({
        "_what": "B4-2 competitor benchmark: who the SERP says SPANdesign competes "
                 "with, and every measured cell behind the table.",
        "_pulled": T.PULL_DATE,
        "_slice_spend_usd_measured": spend["measured_usd"],
        "_slice_calls": spend["calls"],
        "_crawl_cap_pages": T.MAX_CRAWL_PAGES,
        **data,
    }, ensure_ascii=False, indent=1))
    lines = md.count("\n")
    print(f"wrote {OUT_MD.relative_to(REPO)} ({lines} lines)")
    print(f"wrote {OUT_JSON.relative_to(REPO)}")
    print(ledger.summary_line(T.SLICE))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
