#!/usr/bin/env python3
"""Build Michael's PageSpeed before/after image from psi/runs.jsonl (L-2, L-A14 to L-A22).

Every number is the MEDIAN of that site x device x category over the logged runs, and
nothing else: no number is typed by hand. Layout per L-A20: mobile circles for both
sites, then one table (4 scores + Agentic Browsing, Mobile and Desktop rows).

Usage: build_png.py            -> writes psi/compare.html, psi/medians.json, psi/compare.png
"""
import base64, json, pathlib, statistics, subprocess, sys, time, urllib.request

from websockets.sync.client import connect

HERE = pathlib.Path(__file__).resolve().parent
PSI = HERE / "psi"
CATS = ["Performance", "Accessibility", "Best Practices", "SEO"]
SITES = {"nl": "spandesign.nl", "pro": "spandesign.pro"}
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"


def load():
    runs = [json.loads(l) for l in (PSI / "runs.jsonl").read_text().splitlines() if l.strip()]
    med, detail = {}, {}
    for site in SITES:
        for form in ["mobile", "desktop"]:
            rs = [r for r in runs if r["site"] == site and r["form"] == form]
            if len(rs) < 3:
                sys.exit(f"REFUSING: {site} {form} has {len(rs)} runs, need 3 (L-A18).")
            m = {c: int(statistics.median(r["scores"][c] for r in rs)) for c in CATS}
            ag = [r["agentic"] for r in rs]
            if all(a is None for a in ag):
                m["Agentic"] = "not shown by PageSpeed"  # L-A22 agent default
            else:
                vals = sorted((a for a in ag if a), key=lambda s: int(s.split("/")[0]))
                m["Agentic"] = vals[len(vals) // 2]
            med[f"{site}_{form}"] = m
            detail[f"{site}_{form}"] = [{"run": r["run"], "at_utc": r["at_utc"], "report_url": r["report_url"],
                                         **r["scores"], "agentic": r["agentic"]} for r in rs]
    times = sorted(r["at_utc"] for r in runs)
    return med, detail, times[0], times[-1]


def colour(v):
    return ("var(--good)", "var(--good-bg)") if v >= 90 else ("var(--mid)", "var(--mid-bg)") if v >= 50 else ("var(--bad)", "var(--bad-bg)")


def gauge(v, label):
    fg, bg = colour(v)
    r, c = 34, 2 * 3.14159 * 34
    return f"""<div class="g"><svg viewBox="0 0 80 80" width="80" height="80" aria-hidden="true">
      <circle cx="40" cy="40" r="{r}" fill="{bg}" stroke="none"/>
      <circle cx="40" cy="40" r="{r}" fill="none" stroke="{fg}" stroke-width="6" stroke-linecap="round"
        stroke-dasharray="{c * v / 100:.1f} {c:.1f}" transform="rotate(-90 40 40)"/>
      <text x="40" y="47" text-anchor="middle" fill="{fg}">{v}</text></svg><span>{label}</span></div>"""


def badge(a):
    if "/" not in a:
        return f'<div class="g"><span class="pill">n/a</span><span>Agentic Browsing</span></div>'
    p, t = (int(x) for x in a.split("/"))
    cls = "good" if p == t else "bad" if p == 0 else "mid"
    return f'<div class="g"><span class="pill {cls}">{a}</span><span>Agentic Browsing</span></div>'


def html(med, t0, t1):
    rows = []
    for form, name in [("mobile", "Mobile"), ("desktop", "Desktop")]:
        for site in SITES:
            m = med[f"{site}_{form}"]
            other = med[f"{'pro' if site == 'nl' else 'nl'}_{form}"]
            cells = "".join(f"<td{' class=b' if m[c] > other[c] else ''}>{m[c]}</td>" for c in CATS)
            rows.append(f"<tr><th>{name}, {SITES[site]}</th>{cells}<td>{m['Agentic']}</td></tr>")
    block = lambda site: "".join(gauge(med[f"{site}_mobile"][c], c) for c in CATS) + badge(med[f"{site}_mobile"]["Agentic"])
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><style>
:root{{--ink:#111;--muted:#555;--line:#ddd;--good:#0a7a33;--good-bg:#e6f6ec;--mid:#b54708;--mid-bg:#fff4e5;--bad:#c4161c;--bad-bg:#fdecec}}
body{{margin:0;background:#fff;color:var(--ink);font:16px/1.4 -apple-system,"Inter","Helvetica Neue",Arial,sans-serif}}
main{{width:1000px;box-sizing:border-box;padding:40px 48px}} h1{{font-size:28px;margin:0 0 4px}} .sub{{color:var(--muted);margin:0 0 28px}}
h2{{font-size:20px;margin:24px 0 10px}} .card{{border:1px solid var(--line);border-radius:12px;padding:20px 0;display:flex;justify-content:center;gap:44px}}
.g{{display:flex;flex-direction:column;align-items:center;gap:8px;font-size:14px;min-width:110px}}
.g text{{font:600 22px ui-monospace,Menlo,monospace}} .pill{{font:600 18px ui-monospace,Menlo,monospace;padding:14px 18px;border-radius:999px;background:#eee}}
.pill.good{{color:var(--good);background:var(--good-bg)}} .pill.mid{{color:var(--mid);background:var(--mid-bg)}} .pill.bad{{color:var(--bad);background:var(--bad-bg)}}
table{{width:100%;border-collapse:collapse;margin-top:28px;font-variant-numeric:tabular-nums lining-nums}}
th,td{{text-align:left;padding:12px 10px;border-bottom:1px solid var(--line)}} thead th{{border-bottom:2px solid var(--ink);font-size:14px}}
td.b{{font-weight:700}} .foot{{color:var(--muted);font-size:13px;margin-top:18px}}
</style></head><body><main>
<h1>spandesign.nl and spandesign.pro, measured today</h1>
<p class="sub">Google PageSpeed Insights, home pages, {time.strftime("%-d %B %Y", time.strptime(t0[:10], "%Y-%m-%d"))}</p>
<h2>spandesign.nl, mobile</h2><div class="card">{block("nl")}</div>
<h2>spandesign.pro, mobile</h2><div class="card">{block("pro")}</div>
<table><thead><tr><th></th>{"".join(f"<th>{c}</th>" for c in CATS)}<th>Agentic Browsing</th></tr></thead><tbody>{"".join(rows)}</tbody></table>
<p class="foot">Each number is the middle of 3 PageSpeed runs per site and device, all run between {t0[11:16]} and {t1[11:16]} UTC.
Bold marks the higher score of the two sites. Scores move a few points from run to run; your own run will land near these.</p>
</main></body></html>"""


def shoot(page: pathlib.Path, out: pathlib.Path, port=9460):
    p = subprocess.Popen([CHROME, f"--remote-debugging-port={port}", "--headless=new", "--disable-gpu",
                          "--hide-scrollbars", "about:blank"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        for _ in range(60):
            try:
                ws = [t for t in json.load(urllib.request.urlopen(f"http://127.0.0.1:{port}/json"))
                      if t["type"] == "page"][0]["webSocketDebuggerUrl"]
                break
            except Exception:
                time.sleep(0.3)
        with connect(ws, max_size=None) as c:
            i = [0]
            def cmd(m, **pr):
                i[0] += 1
                c.send(json.dumps({"id": i[0], "method": m, "params": pr}))
                while True:
                    r = json.loads(c.recv())
                    if r.get("id") == i[0]:
                        return r.get("result", {})
            cmd("Emulation.setDeviceMetricsOverride", width=1000, height=1200, deviceScaleFactor=2, mobile=False)
            cmd("Page.enable"); cmd("Page.navigate", url=page.as_uri()); time.sleep(1.5)
            h = cmd("Runtime.evaluate", expression="document.querySelector('main').getBoundingClientRect().height",
                    returnByValue=True)["result"]["value"]
            data = cmd("Page.captureScreenshot", format="png", captureBeyondViewport=True,
                       clip={"x": 0, "y": 0, "width": 1000, "height": h, "scale": 2})["data"]
            out.write_bytes(base64.b64decode(data))
    finally:
        p.terminate()


if __name__ == "__main__":
    med, detail, t0, t1 = load()
    (PSI / "medians.json").write_text(json.dumps({"window_utc": [t0, t1], "medians": med, "runs": detail}, indent=2))
    page = PSI / "compare.html"
    page.write_text(html(med, t0, t1))
    shoot(page, PSI / "compare.png")
    print(json.dumps(med, indent=1))
    print(f"window {t0} .. {t1}; wrote compare.png")
