#!/usr/bin/env python3
"""
P-5: how bright is the hero room, by third of the frame, at each width.

The number is only taken once the poster reports `complete && naturalWidth > 0`;
otherwise the run aborts. L32: two earlier readings of this same hero described
an image that had never decoded, and the second one had "warmed" the `src`
attribute rather than the `srcset` candidate the browser actually requests.
"""
import base64, json, pathlib, subprocess, sys, time, urllib.parse, urllib.request
from websockets.sync.client import connect
from PIL import Image, ImageStat

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
PORT = 9350
OUT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
BASE = "http://localhost:3000"

SRCSET = "(()=>{const i=document.querySelector('section img');return i?(i.getAttribute('srcset')||''):''})()"
READY = ("(()=>{const i=document.querySelector('section img');"
         "return JSON.stringify({c:i.complete,nw:i.naturalWidth})})()")
HERO_BOX = ("(()=>{const s=document.querySelector('section');const b=s.getBoundingClientRect();"
            "return JSON.stringify({top:Math.round(b.top),h:Math.round(b.height)})})()")


def call(c, i, m, p=None):
    c.send(json.dumps({"id": i, "method": m, "params": p or {}}))
    while True:
        r = json.loads(c.recv())
        if r.get("id") == i:
            return r.get("result", {})


def main() -> int:
    proc = subprocess.Popen(
        [CHROME, "--headless", "--disable-gpu", f"--remote-debugging-port={PORT}",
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
    if not ws:
        print("could not attach to Chrome", file=sys.stderr)
        return 1

    src = Image.open(pathlib.Path(__file__).resolve().parents[3] / "app/public/hero/hero-poster.jpg").convert("L")
    sw, sh = src.size
    print(f"poster as shot            L={ImageStat.Stat(src).mean[0]:6.1f}")
    print(f"  its ceiling (top 45%)   L={ImageStat.Stat(src.crop((0, 0, sw, int(sh * .45)))).mean[0]:6.1f}\n")

    rows = []
    try:
        with connect(ws, max_size=200_000_000) as c:
            i = 0
            for width, height, path in ((375, 812, "/"), (1024, 800, "/"), (1280, 900, "/"),
                                        (1440, 900, "/"), (1280, 900, "/en")):
                i += 1
                call(c, i, "Emulation.setDeviceMetricsOverride",
                     {"width": width, "height": height, "deviceScaleFactor": 2, "mobile": width < 600})
                i += 1
                call(c, i, "Page.navigate", {"url": BASE + path})
                time.sleep(1.5)
                # Warm every srcset candidate, not the src attribute (L32).
                i += 1
                ss = call(c, i, "Runtime.evaluate", {"expression": SRCSET, "returnByValue": True})["result"]["value"]
                for u in [x.strip().split(" ")[0] for x in ss.split(",") if x.strip()]:
                    try:
                        urllib.request.urlopen(BASE + u if u.startswith("/") else u, timeout=60).read()
                    except Exception:
                        pass
                i += 1
                call(c, i, "Page.reload", {"ignoreCache": False})
                time.sleep(1.5)

                ok = False
                for _ in range(24):
                    i += 1
                    r = json.loads(call(c, i, "Runtime.evaluate", {"expression": READY, "returnByValue": True})["result"]["value"])
                    if r["c"] and r["nw"] > 0:
                        ok = True
                        break
                    time.sleep(0.5)
                if not ok:
                    print(f"ABORT {width}px {path}: poster never decoded, so no number is honest here")
                    return 2

                i += 1
                box = json.loads(call(c, i, "Runtime.evaluate", {"expression": HERO_BOX, "returnByValue": True})["result"]["value"])
                i += 1
                sh_ = call(c, i, "Page.captureScreenshot", {"format": "png"})
                p = OUT / f"hero_{width}_{path.strip('/') or 'nl'}.png"
                p.write_bytes(base64.b64decode(sh_["data"]))

                im = Image.open(p).convert("L")
                iw, ih = im.size
                scale = iw / width
                y0 = int(box["top"] * scale)
                y1 = min(ih, int((box["top"] + box["h"]) * scale))
                hero = im.crop((0, y0, iw, y1))
                hw, hh = hero.size
                thirds = [round(ImageStat.Stat(hero.crop((hw * k // 3, 0, hw * (k + 1) // 3, hh))).mean[0], 1)
                          for k in range(3)]
                whole = round(ImageStat.Stat(hero).mean[0], 1)
                rows.append((width, path, thirds, whole))
                print(f"{width:5d}px {path:4s}  left={thirds[0]:6.1f}  middle={thirds[1]:6.1f}  "
                      f"right={thirds[2]:6.1f}  whole={whole:6.1f}")
    finally:
        proc.terminate()

    print("\nBaseline from Kaushik's 02-09-2026 screenshot, before P-5:")
    print("     -      /     left= 110.1  middle= 102.0  right= 102.5  whole= 104.8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
