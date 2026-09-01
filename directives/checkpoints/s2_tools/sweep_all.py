#!/usr/bin/env python3
"""
Run the S-1 contrast sweep and overflow probe over EVERY page S-2 publishes, in
both languages, at 375 and 1280.

Why this exists rather than 120 invocations of cdp2.py: S-2 ships 30 URLs, and
launching Chrome once per URL per width would be 120 browser starts. This drives
one headless Chrome over CDP and re-uses it, which is the same measurement in a
fraction of the time.

Lessons this enforces:
  L15 - contrast must be MEASURED on the rendered DOM, resolving colours through
        a canvas, because Tailwind 4 emits oklab() that naive rgb parsing reads
        as near-black. A documented design rule is not enforcement.
  L16 - layout is asserted on NUMBERS (scrollWidth vs clientWidth, img.complete
        and naturalWidth) using Emulation.setDeviceMetricsOverride. Chrome's
        --window-size is clamped to a minimum width, so a "375px" screenshot is
        not 375px and its cropping looks exactly like overflow.
  L7  - every user-facing slice is verified in BOTH languages.
"""

import base64
import json
import pathlib
import subprocess
import sys
import time
import urllib.request

from websockets.sync.client import connect

ROOT = pathlib.Path(__file__).resolve().parents[3]
JS = ROOT / "directives/checkpoints/s1_tools"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
PORT = 9336
BASE = "http://localhost:3000"

PATHS = [
    "/", "/spanplafond", "/akoestische-oplossingen", "/gespannen-wanden",
    "/lichtarmaturen-en-objecten",
    "/branches/zwembad", "/branches/kantoor", "/branches/school",
    "/branches/hotel-horeca", "/branches/museum-cultuur", "/branches/zorg",
    "/over-ons", "/faq", "/downloads", "/contact",
    "/en", "/en/stretch-ceiling", "/en/acoustic-solutions", "/en/stretched-walls",
    "/en/light-objects",
    "/en/sectors/swimming-pool", "/en/sectors/office", "/en/sectors/school",
    "/en/sectors/hotel-hospitality", "/en/sectors/museum-culture",
    "/en/sectors/healthcare",
    "/en/about", "/en/faq", "/en/downloads", "/en/contact",
]
# S-3: the grid and all 36 project pages, both languages. Slugs come from the
# data so a new project is swept without editing this list.
_projects = json.loads((ROOT / "app/content/projects.json").read_text())["items"]
PATHS += ["/referenties", "/en/references"]
PATHS += [f"/{p['slug']}" for p in _projects]
PATHS += [f"/en/references/{p['slug']}" for p in _projects]

# Optional: sweep only the urls named on the command line. S-4 changed the hero
# poster and five branch photographs, which appear on 14 of the 104 urls; running
# the whole set to measure those is 190 page loads that answer nothing.
if sys.argv[1:]:
    PATHS = sys.argv[1:]

WIDTHS = [375, 1280]

SCROLL_JS = """
new Promise(res=>{let y=0;const step=()=>{y+=window.innerHeight*0.8;
  window.scrollTo(0,y);
  if(y<document.documentElement.scrollHeight){setTimeout(step,120)}
  else{window.scrollTo(0,0);setTimeout(res,400)}};step()})
"""

IMAGES_JS = """
JSON.stringify([...document.querySelectorAll('img')].map(i=>(
  {src:i.currentSrc.split('?')[0].slice(-46), done:i.complete, w:i.naturalWidth})))
"""


def call(c, i, method, params=None):
    c.send(json.dumps({"id": i, "method": method, "params": params or {}}))
    while True:
        m = json.loads(c.recv())
        if m.get("id") == i:
            return m.get("result", {})


def main():
    sweep_js = (JS / "sweep.js").read_text()
    overflow_js = (ROOT / "directives/checkpoints/s2_tools/overflow2.js").read_text()

    proc = subprocess.Popen(
        [CHROME, "--headless", "--disable-gpu", f"--remote-debugging-port={PORT}",
         "--hide-scrollbars", "about:blank"],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    ws = None
    for _ in range(40):
        try:
            d = json.load(urllib.request.urlopen(f"http://127.0.0.1:{PORT}/json"))
            ws = [t["webSocketDebuggerUrl"] for t in d if t["type"] == "page"][0]
            break
        except Exception:
            time.sleep(0.5)
    if not ws:
        print("could not attach to Chrome", file=sys.stderr)
        sys.exit(1)

    contrast_failures, overflow_failures, image_failures = [], [], []
    checked = 0
    i = 0

    try:
        with connect(ws, max_size=80_000_000) as c:
            for width in WIDTHS:
                i += 1
                call(c, i, "Emulation.setDeviceMetricsOverride",
                     {"width": width, "height": 900, "deviceScaleFactor": 2,
                      "mobile": width < 600})
                for path in PATHS:
                    url = BASE + path
                    i += 1
                    call(c, i, "Page.navigate", {"url": url})
                    time.sleep(1.4)

                    # next/image lazy-loads anything below the fold, so a probe
                    # that measures without scrolling reports every branch tile
                    # as a broken image. Walk the page first, then come back up.
                    i += 1
                    call(c, i, "Runtime.evaluate", {"expression": SCROLL_JS,
                                                    "awaitPromise": True})
                    time.sleep(1.2)

                    i += 1
                    r = call(c, i, "Runtime.evaluate",
                             {"expression": sweep_js, "returnByValue": True})
                    sweep = json.loads(r["result"]["value"])
                    if sweep["failures"]:
                        contrast_failures.append((path, width, sweep["detail"]))

                    i += 1
                    r = call(c, i, "Runtime.evaluate",
                             {"expression": overflow_js, "returnByValue": True})
                    ov = json.loads(r["result"]["value"])
                    # Strict. A "+1" tolerance here hid a real 0.72px header overflow
                    # while the summary line went on to claim equality.
                    if ov["scrollW"] > ov["clientW"] or ov["offenders"]:
                        overflow_failures.append((path, width, ov))

                    i += 1
                    r = call(c, i, "Runtime.evaluate",
                             {"expression": IMAGES_JS, "returnByValue": True})
                    imgs = json.loads(r["result"]["value"])
                    broken = [x for x in imgs if not x["done"] or x["w"] == 0]
                    if broken:
                        image_failures.append((path, width, broken))

                    checked += 1
                    print(f"  {width:>4}px  {path:<34} "
                          f"contrast:{sweep['failures']:<2} "
                          f"scrollW:{ov['scrollW']}/{ov['clientW']} "
                          f"img:{len(imgs)}", flush=True)
    finally:
        proc.terminate()

    print(f"\n{'='*72}\n{checked} page/width combinations measured "
          f"({len(PATHS)} urls x {len(WIDTHS)} widths)\n{'='*72}")

    ok = True
    if contrast_failures:
        ok = False
        print(f"\nCONTRAST FAILURES ({len(contrast_failures)} page/width combos):")
        for path, width, detail in contrast_failures:
            print(f"  {path} @ {width}px")
            for d in detail:
                print(f"      {d['ratio']} < {d['need']}  {d['fs']}  "
                      f"{d['txt']!r}  fg={d['fg']} bg={d['bg']}  .{d['cls']}")
    else:
        print(f"\ncontrast: 0 failures across every text node on all {len(PATHS)} urls, both widths")

    if overflow_failures:
        ok = False
        print(f"\nHORIZONTAL OVERFLOW ({len(overflow_failures)}):")
        for path, width, ov in overflow_failures:
            print(f"  {path} @ {width}px  scrollW={ov['scrollW']} clientW={ov['clientW']}")
            for o in ov["offenders"]:
                print(f"      {o['tag']} right={o['right']} w={o['w']} .{o['cls']}")
    else:
        print("overflow:  none. scrollWidth == clientWidth on every url at 375 and 1280 "
              "(measured strictly, no pixel tolerance)")

    if image_failures:
        ok = False
        print(f"\nIMAGES THAT DID NOT DECODE ({len(image_failures)}):")
        for path, width, broken in image_failures:
            print(f"  {path} @ {width}px")
            for b in broken:
                print(f"      {b['src']} complete={b['done']} naturalWidth={b['w']}")
    else:
        print("images:    every <img> reports complete with a non-zero naturalWidth")

    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
