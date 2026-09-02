#!/usr/bin/env python3
"""
Hero contrast over the WebGL scene, sampled under the GLYPHS (P-5).

Two differences from S-1's herocontrast.py, both of them corrections:

1. Software GL. The S-1 tool launches with --disable-gpu, so the
   `lens-refraction` canvas never draws and the background it samples is the
   poster underneath - a real measurement of the wrong thing.

2. It samples the rectangles the CHARACTERS occupy, via a Range over each text
   node, not the element's box. The first run of this tool reported the eyebrow
   at 1.77:1 and the caption at 2.30:1 and both were false: those are block <p>s
   1184px wide with no max-width, so their boxes reach across the whole hero and
   the "lightest pixel in the box" was the bright card on the right, where no
   text sits. Under the actual glyphs the same row measured 56-75. This is
   lesson L31 in a third place: a probe must measure the thing it names.

The rest is S-1's method and is deliberately unchanged: hide the hero text,
screenshot, take the LIGHTEST pixel found under each run (the worst case for
white text), composite the text colour's own alpha onto it, and require 4.5:1,
or 3.0:1 where the type is genuinely large.
"""
import base64, io, json, subprocess, sys, time, urllib.request
from websockets.sync.client import connect
from PIL import Image

CH = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
PORT = 9364
url, W, H = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])

# Every text run in the hero, as the rectangles its characters actually occupy.
RUNS = r"""
(()=>{const s=document.querySelector('section');
const out=[];const walk=document.createTreeWalker(s,NodeFilter.SHOW_TEXT);
let n;
while(n=walk.nextNode()){
  const t=(n.textContent||'').trim(); if(!t) continue;
  const el=n.parentElement; const cs=getComputedStyle(el);
  const r=document.createRange(); r.selectNodeContents(n);
  for(const b of r.getClientRects()){
    if(b.width<2||b.height<2) continue;
    out.push({text:t.slice(0,26),x:Math.round(b.x),y:Math.round(b.y),
      w:Math.round(b.width),h:Math.round(b.height),
      fs:cs.fontSize,fw:cs.fontWeight,color:cs.color});
  }
}
return JSON.stringify(out)})()"""

def call(c, i, m, p=None):
    c.send(json.dumps({"id": i, "method": m, "params": p or {}}))
    while True:
        r = json.loads(c.recv())
        if r.get("id") == i:
            return r.get("result", {})

def lum(rgb):
    c = [x / 255 for x in rgb]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]

def cr(a, b):
    la, lb = lum(a), lum(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)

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

worst_fail = 0
try:
    with connect(ws, max_size=200_000_000) as c:
        i = 1
        call(c, i, "Emulation.setDeviceMetricsOverride",
             {"width": W, "height": H, "deviceScaleFactor": 1, "mobile": W < 600})
        i += 1; call(c, i, "Page.navigate", {"url": url}); time.sleep(7)
        i += 1
        runs = json.loads(call(c, i, "Runtime.evaluate", {"expression": RUNS, "returnByValue": True})["result"]["value"])
        i += 1
        call(c, i, "Runtime.evaluate", {"expression":
             "document.querySelectorAll('section h1, section p, section a').forEach(e=>e.style.visibility='hidden')"})
        time.sleep(1)
        i += 1
        s = call(c, i, "Page.captureScreenshot", {"format": "png"})
        im = Image.open(io.BytesIO(base64.b64decode(s["data"]))).convert("RGB")

        print(f"{'run':30}{'font':13}{'lightest bg':17}{'ratio':>9}  verdict")
        for b in runs:
            xs = range(max(0, b["x"]), min(im.width, b["x"] + b["w"]), max(1, b["w"] // 24))
            ys = range(max(0, b["y"]), min(im.height, b["y"] + b["h"]), max(1, b["h"] // 6))
            px = [im.getpixel((x, y)) for x in xs for y in ys]
            if not px:
                continue
            bg = max(px, key=lum)
            m = __import__("re").findall(r"[\d.]+", b["color"])
            fg = [float(x) for x in m[:3]]
            a = float(m[3]) if len(m) > 3 else 1.0
            fg = [a * fg[k] + (1 - a) * bg[k] for k in range(3)]
            ratio = cr(tuple(fg), bg)
            fs = float(b["fs"].replace("px", ""))
            large = fs >= 24 or (fs >= 18.66 and int(b["fw"]) >= 700)
            need = 3.0 if large else 4.5
            ok = "PASS" if ratio >= need else f"FAIL (needs {need})"
            if ratio < need:
                worst_fail += 1
            print(f"{b['text']:30}{b['fs'] + '/' + b['fw']:13}{str(bg):17}{ratio:8.2f}:1  {ok}")
finally:
    proc.terminate()
sys.exit(1 if worst_fail else 0)
