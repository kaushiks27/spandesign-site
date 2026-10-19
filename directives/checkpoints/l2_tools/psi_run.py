#!/usr/bin/env python3
"""L-2 copy of b4_5b_tools/psi_shot.py (the instrument behind the 24-09 numbers, L45/L52).

Added at L-2: reads the Agentic Browsing badge (label-paired, visible only, L54), asserts
the desktop form factor too, and appends one JSON line per run (scores, badge, report
url, UTC time) to a log, so every number in Michael's image traces to a PSI report.

Usage: psi_run.py <psi url> <out.png> <cdp port> <runs.jsonl> <site> <form> <run#>

Capture a real PageSpeed Insights result, waiting for the run to finish.

WHY NOT --virtual-time-budget. PSI fires a real Lighthouse run on Google's side and
renders when it returns. Virtual time does not wait for that, so the screenshot lands
on an empty panel that looks exactly like a broken page. This polls the DOM for the
score gauges and only shoots once they carry a number.
"""
import json, subprocess, sys, time, urllib.request
from websockets.sync.client import connect
import base64, pathlib

URL, OUT = sys.argv[1], pathlib.Path(sys.argv[2])
LOG, SITE, FORM, RUN = pathlib.Path(sys.argv[4]), sys.argv[5], sys.argv[6], int(sys.argv[7])
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
PORT = int(sys.argv[3])

p = subprocess.Popen([CHROME, f"--remote-debugging-port={PORT}", "--headless=new",
                      "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                      "--window-size=1300,1400",
                      # PSI answers a HeadlessChrome user agent with a false "Unable to resolve <url>"
                      # for EVERY site (L-2, lesson L59). A normal Chrome UA gets a real report.
                      "--user-agent=Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/155.0.0.0 Safari/537.36", "about:blank"],
                     stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
try:
    for _ in range(60):
        try:
            ws = [t for t in json.load(urllib.request.urlopen(f"http://127.0.0.1:{PORT}/json"))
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
                    if "error" in r: raise RuntimeError(r["error"])
                    return r.get("result", {})
        def ev(expr):
            return cmd("Runtime.evaluate", expression=expr, returnByValue=True)["result"].get("value")

        cmd("Page.enable")
        cmd("Emulation.setDeviceMetricsOverride", width=1300, height=1400,
            deviceScaleFactor=2, mobile=False)
        cmd("Page.navigate", url=URL)

        # Wait for the gauges to carry real numbers.
        ready = False
        for n in range(80):
            time.sleep(2)
            # Read the LABEL with each value. A bare .lh-gauge__percentage sweep also
            # matches the field-data block that PSI shows for a site with real user
            # data, which is how the old site first reported 98/84/100/100: those were
            # CrUX percentages, not Lighthouse categories. Pairing each number with
            # its own label makes that mistake impossible to repeat.
            got = ev("""(()=>{
              const out=[];
              // PSI keeps BOTH the mobile and the desktop report in the DOM and hides
              // one. A document-wide selector therefore returns whichever renders
              // first, which is how the old site first read 99/84/100/100: those were
              // its DESKTOP scores taken off a hidden panel while the Mobile tab was
              // the selected one. Only visible gauges count.
              const vis = e => e && e.offsetParent !== null && e.getClientRects().length > 0;
              document.querySelectorAll('.lh-gauge__wrapper, a.lh-gauge__wrapper').forEach(w=>{
                if(!vis(w)) return;
                const v=w.querySelector('.lh-gauge__percentage');
                const l=w.querySelector('.lh-gauge__label');
                if(v&&l&&v.textContent.trim()) out.push([l.textContent.trim(), v.textContent.trim()]);
              });
              return JSON.stringify(out);
            })()""")
            try:
                vals = json.loads(got or "[]")
            except Exception:
                vals = []
            want = {"Performance", "Accessibility", "Best Practices", "SEO"}
            seen = {k: v for k, v in vals}
            if want <= set(seen):
                ready = True
                print(f"  after {2*(n+1)}s: " + "  ".join(f"{k}={seen[k]}" for k in
                      ["Performance", "Accessibility", "Best Practices", "SEO"]))
                break
        if not ready:
            print("  TIMED OUT waiting for scores. Nothing written.")
            raise SystemExit(2)

        ff = ev("""(()=>{
          const t=document.body.innerText;
          const m=t.match(/Emulated [^\\n]{0,60}/);
          return m? m[0] : 'UNKNOWN';
        })()""")
        print(f"  report says: {ff}")
        if "Moto" not in (ff or "") and FORM == "mobile":
            print("  REFUSING: asked for mobile and the report does not say it. Nothing written.")
            raise SystemExit(3)
        if "Desktop" not in (ff or "") and FORM == "desktop":
            print("  REFUSING: asked for desktop and the report does not say it. Nothing written.")
            raise SystemExit(3)

        # Agentic Browsing: a pass/total badge, not a gauge. Find the VISIBLE element whose
        # own text is exactly the label, then the smallest ancestor that carries an n/m.
        agentic = ev("""(()=>{
          const vis = e => e && e.offsetParent !== null && e.getClientRects().length > 0;
          const labs=[...document.querySelectorAll('*')].filter(e=>vis(e) && e.children.length===0
                      && e.textContent.trim()==='Agentic Browsing');
          for(const l of labs){ let a=l;
            for(let k=0;k<4 && a;k++){ a=a.parentElement;
              const m=a && a.innerText.match(/(\\d+)\\s*\\/\\s*(\\d+)/);
              if(m && !/Performance|SEO/.test(a.innerText)) return m[1]+'/'+m[2]; } }
          return null;
        })()""")
        print(f"  agentic: {agentic}")
        rec = {"site": SITE, "form": FORM, "run": RUN,
               "at_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
               "report_url": ev("location.href"), "emulated": ff,
               "scores": {k: int(seen[k]) for k in ["Performance", "Accessibility", "Best Practices", "SEO"]},
               "agentic": agentic, "png": OUT.name}
        with LOG.open("a") as fh:
            fh.write(json.dumps(rec) + "\n")

        # Dismiss the cookie banner so it is not in the picture.
        ev("""(()=>{
          const b=[...document.querySelectorAll('button,a')].find(e=>/got it|accept|ok/i.test(e.textContent||''));
          if(b) b.click(); return 1;
        })()""")
        time.sleep(1)
        # Frame the scores block.
        box = ev("""(()=>{
          const vis = e => e && e.offsetParent !== null && e.getClientRects().length > 0;
          const lab=[...document.querySelectorAll('.lh-gauge__label')].find(e=>/^SEO$/i.test(e.textContent.trim()) && vis(e));
          if(!lab) return null;
          const row=lab.closest('.lh-scores-header, .lh-scores-container') || lab.parentElement.parentElement.parentElement;
          const r=row.getBoundingClientRect();
          // CDP's clip is in PAGE coordinates; getBoundingClientRect returns VIEWPORT
          // coordinates. Adding the scroll offset is the difference between a picture
          // of the gauges and a picture of blank paper.
          return JSON.stringify({x:Math.max(0,r.left+window.scrollX-30),
                                 y:Math.max(0,r.top+window.scrollY-30),
                                 w:Math.min(1300,r.width+60), h:r.height+60});
        })()""")
        params = {"format": "png", "captureBeyondViewport": True}
        if box:
            b = json.loads(box)
            params["clip"] = {"x": b["x"], "y": b["y"], "width": b["w"], "height": b["h"], "scale": 2}
        data = cmd("Page.captureScreenshot", **params)["data"]
        OUT.write_bytes(base64.b64decode(data))
        print(f"  wrote {OUT.name}")
finally:
    p.terminate()
