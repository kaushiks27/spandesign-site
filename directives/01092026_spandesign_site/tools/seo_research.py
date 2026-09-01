"""B-0: find SEO + AEO techniques that come with a before/after number (locked default L10).

Stage 1  Apify google-search-scraper on a fixed query list -> candidate urls (data/spandesign/seo_research/serp.json)
Stage 2  Scrapegraph-ai + Claude reads each candidate page and extracts {technique, client, before, after, timeframe, quote}
         -> data/spandesign/seo_research/pages/<sha>.json + the raw page text <sha>.md (provenance, marks the source [read])
Every paid call is logged to data/spandesign/spend_log.jsonl under slice "B-0"; the slice stops at B0_CAP_USD.
Resumable: a url whose page json exists is skipped.
"""
from __future__ import annotations
import hashlib, json, re, sys, time
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "dream100"))
import html2text, httpx  # noqa: E402
from scrapegraphai.graphs import SmartScraperGraph  # noqa: E402
from apify_util import run_actor  # noqa: E402
from config import CLAUDE_MODEL, DATA_DIR, Settings, scrapegraph_llm_config  # noqa: E402

OUT = DATA_DIR / "seo_research"; PAGES = OUT / "pages"; SPEND_LOG = DATA_DIR / "spend_log.jsonl"
B0_CAP_USD = 22.0  # 20 EUR, slicing_plan L16
USD_IN, USD_OUT = 5.0, 25.0
QUERIES = [
    "answer engine optimization case study results AI overviews citations increase",
    "llms.txt case study results traffic AI crawlers",
    "schema markup structured data case study organic traffic increase percent",
    "generative engine optimization case study ChatGPT Perplexity referral traffic increase",
    "FAQ schema rich results case study click-through rate increase",
    "Core Web Vitals improvement case study conversion rate increase",
    "hreflang international SEO case study organic traffic increase",
    "B2B website redesign SEO case study organic leads increase percent",
    "topical authority content clusters case study organic traffic results",
    "Google Business Profile local SEO case study leads increase contractor",
]
SKIP = ("youtube.com", "linkedin.com", "reddit.com", "facebook.com", "twitter.com", "x.com", "pinterest.", "quora.com", "amazon.")
PROMPT = ("You are auditing whether this page reports a real, measured SEO or AEO (answer engine / AI search) result. "
          "Return JSON: {is_case_study: bool, technique: str, what_was_done: str, client_or_site: str, industry: str, "
          "metric_name: str, before_value: str, after_value: str, percent_change: str, timeframe: str, evidence_quote: str, "
          "has_hard_numbers: bool, published_date: str, author_or_org: str}. Only what the page states; empty string when absent. "
          "has_hard_numbers is true only if both a before and an after (or an explicit % change) appear on the page.")

def b0_spent() -> float:
    if not SPEND_LOG.exists(): return 0.0
    return sum(json.loads(l)["usd"] for l in SPEND_LOG.read_text().split("\n") if l.strip() and json.loads(l).get("slice") == "B-0")

def guard(next_usd: float) -> None:
    s = b0_spent()
    if s + next_usd >= B0_CAP_USD: raise SystemExit(f"B-0 cap reached: {s:.2f} USD of {B0_CAP_USD}. Stopping.")

def serp() -> list[dict]:
    f = OUT / "serp.json"
    if f.exists(): return json.loads(f.read_text())
    guard(1.0)
    items = run_actor("apify/google-search-scraper", {"queries": "\n".join(QUERIES), "resultsPerPage": 10, "maxPagesPerQuery": 1,
                      "countryCode": "us", "languageCode": "en", "mobileResults": False, "includeUnfilteredResults": False},
                      label="b0_seo_serp", slice_name="B-0", max_usd=1.0)
    cands, seen = [], set()
    for it in items:
        for r in it.get("organicResults", []):
            u = r.get("url", ""); host = urlparse(u).netloc.lower()
            if not u or u in seen or any(s in host for s in SKIP) or u.lower().endswith(".pdf"): continue
            seen.add(u); cands.append({"query": it.get("searchQuery", {}).get("term", ""), "url": u, "title": r.get("title", ""), "position": r.get("position")})
    f.write_text(json.dumps(cands, indent=2, ensure_ascii=False)); return cands

def read_page(c: dict, settings: Settings) -> dict:
    sha = hashlib.sha256(c["url"].encode()).hexdigest()[:16]
    jf = PAGES / f"{sha}.json"
    if jf.exists(): return json.loads(jf.read_text())
    guard(0.5)
    r = httpx.get(c["url"], follow_redirects=True, timeout=40, headers={"User-Agent": "Mozilla/5.0 (BuLoop research)"}); r.raise_for_status()
    h = html2text.HTML2Text(); h.ignore_images = True; h.body_width = 0; md = h.handle(r.text)
    fetched = datetime.now(timezone.utc).isoformat()
    (PAGES / f"{sha}.md").write_text(f"<!-- url: {c['url']}\n     fetched_at: {fetched}\n     sha256_html: {hashlib.sha256(r.text.encode()).hexdigest()} -->\n\n{md}")
    g = SmartScraperGraph(prompt=PROMPT, source=c["url"], config=scrapegraph_llm_config(settings)); res = g.run()
    info = {i["node_name"]: i for i in g.get_execution_info()}["TOTAL RESULT"]
    usd = info["prompt_tokens"] / 1e6 * USD_IN + info["completion_tokens"] / 1e6 * USD_OUT
    with SPEND_LOG.open("a") as f:
        f.write(json.dumps({"ts": fetched, "slice": "B-0", "service": "anthropic", "model": CLAUDE_MODEL, "unit": "tokens",
                            "in": info["prompt_tokens"], "out": info["completion_tokens"], "usd": round(usd, 4), "ref": c["url"]}) + "\n")
    rec = {**c, "sha": sha, "fetched_at": fetched, "status": "read", "usd": round(usd, 4),
           "extracted": res.get("content", res) if isinstance(res, dict) else res}
    jf.write_text(json.dumps(rec, indent=2, ensure_ascii=False)); return rec

def main() -> None:
    settings = Settings.load(); PAGES.mkdir(parents=True, exist_ok=True)
    cands = serp(); print(f"{len(cands)} candidate urls", flush=True)
    recs, failed = [], []
    for i, c in enumerate(cands, 1):
        try:
            rec = read_page(c, settings); recs.append(rec)
            e = rec["extracted"] if isinstance(rec["extracted"], dict) else {}
            print(f"[{i}/{len(cands)}] {'NUM ' if e.get('has_hard_numbers') else '    '}{c['url'][:90]}  ${rec['usd']}", flush=True)
        except SystemExit: raise
        except Exception as ex:  # noqa: BLE001
            failed.append({"url": c["url"], "error": repr(ex)[:200]}); print(f"[{i}/{len(cands)}] ERR {c['url'][:80]} {ex!r}"[:220], flush=True)
        time.sleep(0.2)
    (OUT / "summary.json").write_text(json.dumps({"generated_at": datetime.now(timezone.utc).isoformat(), "b0_spent_usd": round(b0_spent(), 2),
        "with_numbers": [r for r in recs if isinstance(r["extracted"], dict) and r["extracted"].get("has_hard_numbers")],
        "without_numbers": [r["url"] for r in recs if not (isinstance(r["extracted"], dict) and r["extracted"].get("has_hard_numbers"))],
        "failed": failed}, indent=2, ensure_ascii=False))
    print(f"done: {len(recs)} read, {len(failed)} failed, B-0 spent ${b0_spent():.2f}")

if __name__ == "__main__":
    main()
