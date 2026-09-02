#!/usr/bin/env python3
"""
Prove the three mount gates by what the browser actually FETCHED (P-5).

Not by a flag and not by opacity: the claim being tested is "three.js and the
lens never load unless the scene will really run", and only the transfer list
can settle that. It also avoids the trap the first version of this probe fell
into - asking the canvas for a WebGL context in order to check whether one
existed, which creates one, so every case reported true (L25).

The verdict is in BYTES, not in the number of matching names. The dev server
emits a ~0 KB Turbopack stub whose filename contains "three" on every page,
gated or not, and counting names called that a failure three times over. A
budget is the honest test: a gate that has held transfers essentially nothing.
"""
import json, subprocess, sys, time, urllib.request
from websockets.sync.client import connect

CH = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
PORT = 9366
# Everything the scene, and only the scene, pulls.
SCENE_ASSETS = ("three", "lens.glb", "plane-left", "plane-right")
# A gate that held must transfer essentially nothing for the scene.
BUDGET_KB = 20

RESOURCES = r"""
JSON.stringify(performance.getEntriesByType('resource')
  .map(e=>({n:e.name.split('/').slice(-1)[0].split('?')[0], b:Math.round(e.transferSize||0)})))"""
OPACITY = "(()=>{const c=document.querySelector('section canvas');return c?getComputedStyle(c).opacity:'none'})()"


def call(c, i, m, p=None):
    c.send(json.dumps({"id": i, "method": m, "params": p or {}}))
    while True:
        r = json.loads(c.recv())
        if r.get("id") == i:
            return r.get("result", {})


CASES = [
    ("desktop 1440, motion ok", 1440, 900, False, "no-preference", True),
    ("desktop 1440, REDUCED motion", 1440, 900, False, "reduce", False),
    ("phone 375, touch", 375, 812, True, "no-preference", False),
    ("tablet 900, under 1024px", 900, 1200, False, "no-preference", False),
]

proc = subprocess.Popen(
    [CH, "--headless=new", "--enable-unsafe-swiftshader", "--use-gl=angle",
     "--use-angle=swiftshader", f"--remote-debugging-port={PORT}",
     "--hide-scrollbars", "about:blank"],
    stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
ws = None
for _ in range(40):
    try:
        d = json.load(urllib.request.urlopen(f"http://127.0.0.1:{PORT}/json"))
        ws = [t["webSocketDebuggerUrl"] for t in d if t["type"] == "page"][0]
        break
    except Exception:
        time.sleep(0.5)

failures = []
try:
    with connect(ws, max_size=200_000_000) as c:
        i = 0
        for name, w, h, mobile, motion, expect in CASES:
            i += 1; call(c, i, "Emulation.setDeviceMetricsOverride",
                         {"width": w, "height": h, "deviceScaleFactor": 2, "mobile": mobile})
            i += 1; call(c, i, "Emulation.setTouchEmulationEnabled", {"enabled": mobile})
            i += 1; call(c, i, "Emulation.setEmulatedMedia",
                         {"features": [{"name": "prefers-reduced-motion", "value": motion}]})
            i += 1; call(c, i, "Network.clearBrowserCache")
            i += 1; call(c, i, "Page.navigate", {"url": "http://localhost:3000/"})
            time.sleep(6.0)
            i += 1
            res = json.loads(call(c, i, "Runtime.evaluate", {"expression": RESOURCES, "returnByValue": True})["result"]["value"])
            i += 1
            op = call(c, i, "Runtime.evaluate", {"expression": OPACITY, "returnByValue": True})["result"]["value"]
            hits = [r for r in res if any(k in r["n"] for k in SCENE_ASSETS)]
            kb = round(sum(r["b"] for r in hits) / 1024)
            # A gated page may still see a near-empty dev stub; what must never
            # appear is the actual payload.
            ran = kb > BUDGET_KB
            ok = ran == expect
            if not ok:
                failures.append(name)
            print(f"{name:30s} scene assets fetched: {len(hits):2d}  {kb:5d} KB   "
                  f"canvas opacity {op:>4}   {'as designed' if ok else 'UNEXPECTED'}")
            if hits and len(hits) < 8:
                for r in hits:
                    print(f"      {r['b'] // 1024:5d} KB  {r['n']}")
finally:
    proc.terminate()

print()
print("FAIL: " + ", ".join(failures) if failures else
      f"PASS: every gated case transfers under {BUDGET_KB} KB for the scene; "
      f"only the desktop case pays for it")
sys.exit(1 if failures else 0)
