#!/usr/bin/env python3
"""P-1: turn the audit json into the document Kaushik and Michael read.

The rule the whole report follows: every row carries the number it was scored on,
and a row we did not measure says so rather than being left out. A gap list that
quietly omits what was not checked is how "we did the SEO" became a claim with
nothing behind it in the first place.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from targets import PAGE_TYPES, QUERIES  # noqa: E402

# The same checks phrased for the gap list, where they follow "the page does not".
# Reusing CHECK_LABEL there produced "page does not carries FAQPage schema".
GAP_LABEL = {
    "answers_in_first_120_words": "answer the query in its first 120 words",
    "has_question_heading": "have a question-shaped heading",
    "names_company": "name SPANdesign",
    "names_city": "name Tilburg",
    "names_real_project": "name a real project",
    "has_contact_route": "give a way to get in touch",
    "enough_body": "carry 300 words of body",
    "has_faq_schema": "carry FAQPage schema",
}

CHECK_LABEL = {
    "answers_in_first_120_words": "answers the query in the first 120 words",
    "has_question_heading": "has a question-shaped heading",
    "names_company": "names SPANdesign",
    "names_city": "names Tilburg",
    "names_real_project": "names a real project",
    "has_contact_route": "gives a way to get in touch",
    "enough_body": "at least 300 words of body",
    "has_faq_schema": "carries FAQPage schema",
}


def _n(v, digits=0):
    return "n/a" if v is None else (f"{v:.{digits}f}" if digits else f"{round(v)}")



def gap_list(r: dict) -> list[dict]:
    """The ranked gap list, derived from the run rather than typed by hand.

    Two rules keep it honest. A failure that only appears on `old:*` runs is the
    old site's and is never listed as ours. A failure that only appears on `fly:*`
    and is `is-crawlable` is the deliberate preview `noindex`, which lib/seo.ts
    exists to produce; calling that a gap would be reporting our own decision back
    to us as a defect.
    """
    lh = r.get("lighthouse", {})
    shape = r.get("measured", {}).get("shape", {})
    gaps: list[dict] = []

    # LCP is judged on the host that serves real people, never on localhost.
    #
    # THE MISTAKE THIS ENCODES AGAINST (lesson L28). The first version of this
    # function read the local production build and reported "LCP over 2.5s on 7 of
    # 7 page types", and the note blamed the hero photograph. Both were wrong. On
    # the fly.dev host every page type comes in at 2041 to 2511 ms, and on
    # /contact/ the LCP element is a paragraph of text, not an image at all. A
    # localhost origin has a near-zero time to first byte, so Lighthouse's
    # simulated 4G model substitutes its own latency and the resulting number
    # describes the simulation, not the site.
    fly_lcp = {k: v["metrics"]["LCP_ms"] for k, v in lh.items()
               if k.startswith("fly:") and v.get("metrics", {}).get("LCP_ms")}
    over = {k: v for k, v in fly_lcp.items() if v > 2500}
    if fly_lcp and over:
        gaps.append({
            "rank": 1, "area": "performance",
            "gap": f"Largest Contentful Paint is over 2.5s on {len(over)} of {len(fly_lcp)} page types, mobile",
            "number": f"{min(over.values()):.0f} to {max(over.values()):.0f} ms, budget 2500",
            "where": ", ".join(sorted(k.split(":")[1] for k in over)),
            "note": "Measured on the fly.dev host over a real network. The other page types pass.",
        })
    elif fly_lcp:
        gaps.append({
            "rank": 1, "area": "performance",
            "gap": "no gap: Largest Contentful Paint passes on every page type",
            "number": f"{min(fly_lcp.values()):.0f} to {max(fly_lcp.values()):.0f} ms, budget 2500",
            "where": "all " + str(len(fly_lcp)) + " page types on the fly.dev host, mobile",
            "note": "Kept as a row on purpose. The first run of this audit reported the opposite from the local build and blamed the hero photograph; the correction is the finding (L28).",
        })

    # Accessibility failures that are ours.
    ours: dict[str, list[str]] = {}
    for k, v in lh.items():
        if not k.startswith("local:"):
            continue
        for f in v.get("failed_audits", []):
            if f["category"] == "accessibility" and f["weight"] > 0:
                ours.setdefault(f["id"], []).append(k)
    for aid, runs in ours.items():
        gaps.append({
            "rank": len(gaps) + 1, "area": "accessibility",
            "gap": f"`{aid}` fails",
            "number": f"{len(runs)} runs; accessibility {min(lh[k]['scores']['accessibility'] for k in runs)} instead of 100",
            "where": ", ".join(sorted(set(k.split(":")[1] for k in runs)),),
            "note": "Principle 5 is not graded on a curve.",
        })

    # The extractability checks that failed, counted over the exact query set.
    failed_checks: dict[str, list[str]] = {}
    for qid, s in shape.items():
        for check, ok in (s.get("checks") or {}).items():
            if not ok:
                failed_checks.setdefault(check, []).append(qid)
    for check, qids in sorted(failed_checks.items(), key=lambda kv: -len(kv[1])):
        gaps.append({
            "rank": len(gaps) + 1, "area": "AEO",
            "gap": f"the page does not {GAP_LABEL[check]}",
            "number": f"{len(qids)} of {len(shape)} query pages",
            "where": ", ".join(qids),
            "note": "Research technique 4, answer-first pages. Scoped into P-2." if check in
                    ("has_faq_schema", "answers_in_first_120_words") else "",
        })

    # What the model said a buyer still would not know. The same item across
    # several queries is one gap, not six.
    answers = r.get("aeo", {}).get("new") or {}
    missing: dict[str, set[str]] = {}
    for qid, v in answers.items():
        for m in (v.get("missing") or []):
            key = str(m).lower()
            # "no price at all" and "give me a quote for MY room" are not the same
            # gap, and lumping them together hid the whole effect of publishing the
            # band. Before, the model said "cost or price range". After, it said
            # "specific cost for a typical office project". The first is fixable
            # copy; the second is a quote, which no supplier publishes and which
            # this site answers with the quiz.
            wants_a_quote = any(x in key for x in ("exact", "specifiek", "specific", "per m²", "per jaar"))
            is_money = any(x in key for x in ("prijs", "kost", "pricing", "cost"))
            bucket = ("an exact quote rather than a band" if is_money and wants_a_quote else
                      "price" if is_money else
                      "lead time" if any(x in key for x in ("levertijd", "doorlooptijd", "lead time", "installation time")) else
                      "technical specification" if any(x in key for x in ("spec", "absorptie", "nrc", "materiaal", "material", "certific")) else
                      None)
            if bucket:
                missing.setdefault(bucket, set()).add(qid)
    for bucket, qids in sorted(missing.items(), key=lambda kv: -len(kv[1])):
        n = len(qids)
        gaps.append({
            "rank": len(gaps) + 1, "area": "content",
            # Written per bucket, not glued together from a noun. The first draft
            # of this produced "no page states a an exact quote rather than a
            # band", which is the second time a generated sentence in this report
            # read as broken English (L27). A phrase table cannot do that.
            "gap": {
                "price": "no page states a price",
                "lead time": "no page states a lead time",
                "technical specification": "no page states a technical specification",
                "an exact quote rather than a band": "the model now asks for a quote for one specific room",
            }[bucket],
            "number": f"raised on {n} of the {len(answers)} AI answers",
            "where": "every product and branch page",
            "note": ("NOT a gap to fix in copy. The band is published, so the model has moved on to asking for a "
                     "quote for one specific room. That is what the quiz is for, and no supplier publishes it."
                     if bucket.startswith("an exact quote") else
                     "BLOCKED on Michael. L5 forbids printing a price, a lead time or a spec no source states."),
        })
    return gaps

def render(r: dict) -> str:
    L: list[str] = []
    w = L.append
    label = r["label"]

    w(f"# SEO and AEO audit, {label} ({r['run_at'][:10]})")
    w("")
    w("> Produced by `directives/checkpoints/p1_tools/seo_audit.py`. The after-run uses the same")
    w("> script and the same target set (`targets.py`), so the two reports compare field by field.")
    w(">")
    w(f"> Measured against: local production build `{r['local']}` (indexable, so the SEO audit is")
    w(f"> real), the live preview `{r['fly']}`, and the site Michael has today, `{r['old']}`.")
    w("")

    # ---------------------------------------------------------------- headline
    lh = r.get("lighthouse", {})
    aeo = r.get("aeo", {})
    w("## The four numbers")
    w("")
    w("| What | Number | Where it came from |")
    w("|---|---|---|")
    seo_scores = [v["scores"]["seo"] for k, v in lh.items() if k.startswith("local:") and v.get("scores", {}).get("seo") is not None]
    perf_mobile = [v["scores"]["performance"] for k, v in lh.items() if k.startswith("local:") and k.endswith("mobile") and v.get("scores", {}).get("performance") is not None]
    a11y = [v["scores"]["accessibility"] for k, v in lh.items() if k.startswith("local:") and v.get("scores", {}).get("accessibility") is not None]
    if seo_scores:
        w(f"| Lighthouse SEO | **{min(seo_scores)} to {max(seo_scores)}** | {len(seo_scores)} runs, 7 page types, mobile and desktop |")
    if perf_mobile:
        w(f"| Lighthouse performance, mobile | **{min(perf_mobile)} to {max(perf_mobile)}** | 7 page types on the local production build |")
    if a11y:
        w(f"| Lighthouse accessibility | **{min(a11y)} to {max(a11y)}** | {len(a11y)} runs |")
    new_scores = [v.get("score", 0) for v in aeo.get("new", {}).values()]
    old_scores = [v.get("score", 0) for v in aeo.get("old", {}).values() if not v.get("skipped")]
    if new_scores:
        cites = sum(1 for v in aeo["new"].values() if v.get("would_cite"))
        w(f"| AI answer quality, new site | **{sum(new_scores)}/{5 * len(new_scores)}**, cited on {cites} of {len(new_scores)} queries | Claude given one page and nothing else |")
    if old_scores:
        oc = sum(1 for v in aeo["old"].values() if v.get("would_cite"))
        w(f"| AI answer quality, spandesign.nl today | **{sum(old_scores)}/{5 * len(old_scores)}**, cited on {oc} of {len(old_scores)} | same probe, same queries |")
    w("")

    # ---------------------------------------------------------------- gaps
    gaps = gap_list(r)
    w("## The gap list, ranked")
    w("")
    w("Derived from the run, not typed by hand. A failure that appears only on the old site is not listed as ours,")
    w("and the `noindex` on the fly.dev host is a decision (`lib/seo.ts`), not a defect.")
    w("")
    w("| # | Area | Gap | Number | Where |")
    w("|---|---|---|---|---|")
    for g in gaps:
        w(f"| {g['rank']} | {g['area']} | {g['gap']} | {g['number']} | {g['where']} |")
    w("")
    for g in gaps:
        if g.get("note"):
            w(f"- **{g['rank']}.** {g['note']}")
    w("")

    # ---------------------------------------------------------------- S-5 probes
    w("## 1. The two S-5 probes, re-run")
    w("")
    w("| Probe | Result | What it asserts |")
    w("|---|---|---|")
    meanings = {
        "seo_sweep.py": "canonical is self-referential, hreflang is reciprocal both ways, JSON-LD parses with the expected types, OG present, robots meta says index, on every published url",
        "legacy_urls.py": "every old WordPress url resolves 200 with no redirect chain",
    }
    for p in r.get("s5_probes", []):
        w(f"| `{p['script']}` | {'PASS' if p['passed'] else '**FAIL**'} | {meanings.get(p['script'], '')} |")
    w("")
    for p in r.get("s5_probes", []):
        w(f"<details><summary><code>{p['script']}</code> output</summary>")
        w("")
        w("```")
        for line in p["tail"]:
            w(line)
        w("```")
        w("</details>")
        w("")

    # ---------------------------------------------------------------- access
    acc = r.get("measured", {}).get("access", {})
    w("## 2. Can the AI crawlers get in?")
    w("")
    rob = acc.get("robots", {})
    w("| Check | Result |")
    w("|---|---|")
    w(f"| robots.txt | HTTP {rob.get('status')}{', **Disallow: /** (correct for a preview host, blocking for a live one)' if rob.get('disallow_all') else ''} |")
    for agent, named in (rob.get("named") or {}).items():
        w(f"| robots.txt names {agent} | {'yes' if named else '**no**'} |")
    w(f"| robots.txt points at the sitemap | {'yes' if rob.get('has_sitemap') else '**no**'} |")
    for agent, res in (acc.get("agents") or {}).items():
        ok = res.get("status") == 200 and res.get("words", 0) > 50
        w(f"| a real fetch as {agent} | HTTP {res.get('status')}, {res.get('words')} words of body {'' if ok else '**(nothing to read)**'} |")
    llms = acc.get("llms_txt", {})
    w(f"| llms.txt | HTTP {llms.get('status')}, {llms.get('words')} words, {llms.get('lists_urls')} urls"
      + (", **stub only**" if llms.get("is_stub") else "") + " |")
    w("")

    # ---------------------------------------------------------------- schema
    w("## 3. Is the structured data eligible, not just present?")
    w("")
    w("A JSON-LD node that parses but lacks a required field is ignored by Google, so this checks fields, not blocks.")
    w("")
    w("| Page type | Lang | Types published | Missing required fields |")
    w("|---|---|---|---|")
    for s in r.get("measured", {}).get("schema", []):
        miss = ", ".join(s["missing"]) if s["missing"] else "none"
        w(f"| {s['kind']} | {s['lang']} | {', '.join(s['types']) or '**none**'} | {'**' + miss + '**' if s['missing'] else miss} |")
    w("")

    # ---------------------------------------------------------------- shape
    w("## 4. Is the answer extractable? (the AEO half a model does not grade)")
    w("")
    shape = r.get("measured", {}).get("shape", {})
    w("| Query | Page | Words | Score | Failing checks |")
    w("|---|---|---|---|---|")
    for q in QUERIES:
        s = shape.get(q["id"], {})
        fails = [CHECK_LABEL[k] for k, v in (s.get("checks") or {}).items() if not v]
        w(f"| `{q['query']}` | `{q['page']}` | {s.get('words', 0)} | **{s.get('score', 0)}/{s.get('max', 8)}** | "
          f"{', '.join(fails) if fails else 'none'} |")
    w("")

    # ---------------------------------------------------------------- lighthouse
    if lh:
        w("## 5. Lighthouse")
        w("")
        w("Performance on a local build is a ceiling, not a promise; the fly.dev and spandesign.nl rows are over a real network.")
        w("")
        w("| Run | Perf | A11y | Best pr. | SEO | LCP ms | CLS | TBT ms | Bytes |")
        w("|---|---|---|---|---|---|---|---|---|")
        for k, v in lh.items():
            if v.get("error"):
                w(f"| {k} | error: {v['error'][:60]} | | | | | | | |")
                continue
            s, m = v["scores"], v["metrics"]
            w(f"| {k} | {_n(s.get('performance'))} | {_n(s.get('accessibility'))} | {_n(s.get('best-practices'))} | "
              f"{_n(s.get('seo'))} | {_n(m.get('LCP_ms'))} | {_n(m.get('CLS'), 3)} | {_n(m.get('TBT_ms'))} | "
              f"{_n((m.get('transfer_bytes') or 0) / 1024)} KB |")
        w("")
        w("### Failing Lighthouse audits, by weight")
        w("")
        seen: dict[str, dict] = {}
        for k, v in lh.items():
            for f in v.get("failed_audits", []):
                if f["weight"] > 0:
                    seen.setdefault(f["id"], {"title": f["title"], "category": f["category"], "weight": f["weight"], "runs": []})["runs"].append(k)
        if seen:
            w("| Audit | Category | Weight | Runs affected |")
            w("|---|---|---|---|")
            for aid, f in sorted(seen.items(), key=lambda kv: -kv[1]["weight"]):
                w(f"| `{aid}` {f['title']} | {f['category']} | {f['weight']} | {len(f['runs'])} |")
        else:
            w("No weighted audit failed in any run.")
        w("")

    # ---------------------------------------------------------------- aeo
    # ---------------------------------------------------------------- legacy
    lg = r.get("legacy")
    if lg:
        w("## 6. The site Michael has today, measured the same way")
        w("")
        w("Context for the go-live decision, not a gap list: this is a site we are replacing, not fixing.")
        w("")
        w("| Page | html lang | hreflang | JSON-LD types | Words | `<main>` landmark |")
        w("|---|---|---|---|---|---|")
        for path, v in (lg.get("pages") or {}).items():
            if v.get("status") != 200:
                w(f"| `{path}` | HTTP {v.get('status')} | | | | |")
                continue
            w(f"| `{path}` | `{v.get('html_lang')}`"
              + (" **(Dutch page declared English)**" if v.get("html_lang") == "en" else "")
              + f" | {v.get('hreflang_count')} | {', '.join(v.get('ld_types') or []) or 'none'} | {v.get('words')} | "
              + ("yes" if v.get("has_main_landmark") else "**no**") + " |")
        w("")
        rb = lg.get("robots", {})
        named = rb.get("names_ai_crawlers") or []
        w(f"- robots.txt names AI crawlers: **{', '.join(named) if named else 'none'}**")
        w(f"- llms.txt: **HTTP {lg.get('llms_txt_status')}**")
        en = lg.get("english") or {}
        missing = [k for k, v in en.items() if v.get("status") == 404]
        w(f"- English content: {len(missing)} of {len(en)} probed English paths return 404"
          + (f" (`{'`, `'.join(missing)}`)" if missing else ""))
        w("")

    if aeo.get("new"):
        w("## 7. What an AI assistant does with the page")
        w("")
        w("Claude was given one page and told it had no other knowledge. Score counts five things an answer needs")
        w("before it is worth citing: the supplier, the place, the product, a real project, and a next step.")
        w("")
        w("| Query | New site | Would cite | spandesign.nl today | Would cite |")
        w("|---|---|---|---|---|")
        for q in QUERIES:
            n = aeo["new"].get(q["id"], {})
            o = aeo.get("old", {}).get(q["id"], {})
            ostr = "no page" if (not o or o.get("skipped")) else f"{o.get('score', 0)}/5"
            ocite = "" if (not o or o.get("skipped")) else ("yes" if o.get("would_cite") else "**no**")
            w(f"| `{q['query']}` | **{n.get('score', 0)}/5** | {'yes' if n.get('would_cite') else '**no**'} | {ostr} | {ocite} |")
        w("")
        w("### What a buyer still would not know after reading our page")
        w("")
        for q in QUERIES:
            n = aeo["new"].get(q["id"], {})
            miss = n.get("missing") or []
            if miss:
                w(f"- **{q['query']}** — " + "; ".join(str(m) for m in miss[:4]))
        w("")
        w("<details><summary>The answers Claude wrote from our pages</summary>")
        w("")
        for q in QUERIES:
            n = aeo["new"].get(q["id"], {})
            w(f"**{q['query']}** ({n.get('score', 0)}/5)")
            w("")
            w("> " + str(n.get("answer", "")).replace("\n", " "))
            w("")
            w(f"Reason given: {n.get('would_cite_reason', '')}")
            w("")
        w("</details>")
        w("")

    return "\n".join(L) + "\n"


if __name__ == "__main__":
    import json
    src = Path(sys.argv[1])
    print(render(json.loads(src.read_text()))[:2000])
