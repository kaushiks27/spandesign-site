#!/usr/bin/env python3
"""
Measured contrast of the white text on the S-3 photo cards.

sweep.js reads CSS backgrounds, and a photograph has none, so this does what
herocontrast.py did for the S-1 hero, for EVERY card on a page: scroll the card
into view, hide its text, screenshot, sample the pixels behind each text box,
take the lightest one (worst case for white text), and compute the ratio.
Numbers, not a look (L16). Usage:

    .venv/bin/python card_contrast.py http://localhost:3000/referenties 1280
"""
import base64, io, json, re, subprocess, sys, time, urllib.request
from PIL import Image
from websockets.sync.client import connect

CH = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
PORT = 9339
url, W = sys.argv[1], int(sys.argv[2])

def lum(rgb):
    c = [x / 255 for x in rgb]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]
def cr(a, b):
    la, lb = lum(a), lum(b); hi, lo = max(la, lb), min(la, lb); return (hi + 0.05) / (lo + 0.05)

p = subprocess.Popen([CH, "--headless", "--disable-gpu", f"--remote-debugging-port={PORT}", "--hide-scrollbars", "about:blank"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
ws = None
for _ in range(40):
    try:
        d = json.load(urllib.request.urlopen(f"http://127.0.0.1:{PORT}/json"))
        ws = [t["webSocketDebuggerUrl"] for t in d if t["type"] == "page"][0]; break
    except Exception:
        time.sleep(0.5)
def call(c, i, m, p2=None):
    c.send(json.dumps({"id": i, "method": m, "params": p2 or {}}))
    while True:
        r = json.loads(c.recv())
        if r.get("id") == i: return r.get("result", {})

worst_ratio, fails, n = 99, [], 0
try:
    with connect(ws, max_size=80_000_000) as c:
        call(c, 1, "Emulation.setDeviceMetricsOverride", {"width": W, "height": 900, "deviceScaleFactor": 1, "mobile": W < 600})
        call(c, 2, "Page.navigate", {"url": url}); time.sleep(3)
        count = call(c, 3, "Runtime.evaluate", {"expression": "document.querySelectorAll('.photo-scrim').length", "returnByValue": True})["result"]["value"]
        i = 10
        for k in range(count):
            i += 1
            call(c, i, "Runtime.evaluate", {"expression": f"document.querySelectorAll('.photo-scrim')[{k}].closest('a').scrollIntoView({{block:'center'}})"})
            time.sleep(0.9)
            # wait for the image to decode
            i += 1
            call(c, i, "Runtime.evaluate", {"expression": f"(()=>{{const img=document.querySelectorAll('.photo-scrim')[{k}].closest('a').querySelector('img'); return img? img.decode().catch(()=>0):0}})()", "awaitPromise": True})
            i += 1
            r = call(c, i, "Runtime.evaluate", {"expression": f"""JSON.stringify([...document.querySelectorAll('.photo-scrim')[{k}].querySelectorAll('h3,p')].map(e=>{{const b=e.getBoundingClientRect();const cs=getComputedStyle(e);return {{t:e.textContent.slice(0,30),x:Math.round(b.x),y:Math.round(b.y),w:Math.round(b.width),h:Math.round(b.height),fs:cs.fontSize,fw:cs.fontWeight,color:cs.color}}}}))""", "returnByValue": True})
            boxes = json.loads(r["result"]["value"])
            i += 1
            call(c, i, "Runtime.evaluate", {"expression": f"document.querySelectorAll('.photo-scrim')[{k}].querySelectorAll('h3,p').forEach(e=>e.style.visibility='hidden')"})
            time.sleep(0.15)
            i += 1
            s = call(c, i, "Page.captureScreenshot", {"format": "png"})
            im = Image.open(io.BytesIO(base64.b64decode(s["data"]))).convert("RGB")
            i += 1
            call(c, i, "Runtime.evaluate", {"expression": f"document.querySelectorAll('.photo-scrim')[{k}].querySelectorAll('h3,p').forEach(e=>e.style.visibility='')"})
            for b in boxes:
                if b["w"] < 4 or b["h"] < 4: continue
                xs = range(max(0, b["x"] + 1), min(im.width, b["x"] + b["w"] - 1), max(1, b["w"] // 24))
                ys = range(max(0, b["y"] + 1), min(im.height, b["y"] + b["h"] - 1), max(1, b["h"] // 6))
                px = [im.getpixel((x, y)) for x in xs for y in ys]
                if not px: continue
                worst = max(px, key=lum)
                m = re.findall(r"[\d.]+", b["color"]); fg = tuple(float(x) for x in m[:3])
                ratio = cr(fg, worst); n += 1
                fs = float(b["fs"].replace("px", "")); large = fs >= 24 or (fs >= 18.66 and int(b["fw"]) >= 700)
                need = 3.0 if large else 4.5
                worst_ratio = min(worst_ratio, ratio)
                if ratio < need: fails.append((k, b["t"], b["fs"], str(worst), round(ratio, 2), need))
finally:
    p.terminate()
print(f"{url} @ {W}: {count} cards, {n} text boxes measured, worst ratio {worst_ratio:.2f}:1, failures {len(fails)}")
for f in fails: print("  FAIL card", f)
sys.exit(1 if fails else 0)
