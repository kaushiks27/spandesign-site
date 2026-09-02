#!/usr/bin/env python3
"""
Probe the P-3b proof stack: geometry, the pile mechanic, and reduced motion.

Assertions are on NUMBERS read from the element that actually changes (L25), at
both widths and in both languages (L7). Screenshots are taken as well, because a
class of real defect produces no failing number at all (L18) - but nothing is
decided by how they look.
"""
import json, pathlib, subprocess, sys, time, urllib.request
from websockets.sync.client import connect

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
PORT = 9342
BASE = "http://localhost:3000"
SHOTS = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")

# Read the state of the pile: every card's pin, its live transform, and whether
# its caption is actually visible. opacity is read as a COMPUTED value, not
# inferred from the class, because the class is what we are testing.
STATE = r"""
(() => {
  const cards = [...document.querySelectorAll('.proof-card')];
  const d = document.documentElement;
  return JSON.stringify({
    scrollW: d.scrollWidth, clientW: d.clientWidth,
    armed: document.querySelector('.proof-stack')?.classList.contains('is-armed') ?? null,
    live: document.querySelector('.proof-stack [aria-live]')?.textContent ?? '',
    cards: cards.map(c => {
      const name = c.querySelector('.proof-name');
      const cover = c.querySelector('.proof-cover');
      const b = c.getBoundingClientRect();
      return {
        top: getComputedStyle(c).top,
        offsetH: c.offsetHeight,
        inlineTransform: c.style.transform || '',
        inlineDim: c.querySelector('[data-proof-dim]')?.style.opacity || '',
        zIndex: c.style.zIndex || '',
        isIn: c.classList.contains('is-in'),
        nameOpacity: name ? getComputedStyle(name).opacity : null,
        coverTransform: cover ? getComputedStyle(cover).transform : null,
        rectRight: Math.round(b.right),
        name: name ? name.textContent : null,
      };
    }),
  });
})()
"""

SCROLL_TO_STACK = r"""
new Promise(res => {
  const el = document.querySelector('.proof-stack');
  if (!el) return res('no stack');
  const y = el.getBoundingClientRect().top + window.scrollY - window.innerHeight * 0.15;
  window.scrollTo(0, y);
  setTimeout(() => res('ok'), 700);
})
"""


def call(c, i, method, params=None):
    c.send(json.dumps({"id": i, "method": method, "params": params or {}}))
    while True:
        m = json.loads(c.recv())
        if m.get("id") == i:
            return m.get("result", {})


def main() -> int:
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
        return 1

    failures = []
    i = 0
    try:
        with connect(ws, max_size=120_000_000) as c:
            for width, height in ((375, 812), (1280, 900)):
                for path in ("/", "/en"):
                    for reduce in (False, True):
                        i += 1
                        call(c, i, "Emulation.setDeviceMetricsOverride",
                             {"width": width, "height": height, "deviceScaleFactor": 2,
                              "mobile": width < 600})
                        i += 1
                        call(c, i, "Emulation.setEmulatedMedia", {"features": [
                            {"name": "prefers-reduced-motion", "value": "reduce" if reduce else "no-preference"}]})
                        i += 1
                        call(c, i, "Page.navigate", {"url": BASE + path})
                        time.sleep(1.8)
                        i += 1
                        call(c, i, "Runtime.evaluate",
                             {"expression": SCROLL_TO_STACK, "awaitPromise": True})
                        time.sleep(0.8)
                        i += 1
                        r = call(c, i, "Runtime.evaluate",
                                 {"expression": STATE, "returnByValue": True})
                        s = json.loads(r["result"]["value"])
                        tag = f"{path} @{width} {'reduced' if reduce else 'motion'}"

                        if len(s["cards"]) != 6:
                            failures.append(f"{tag}: {len(s['cards'])} cards, expected 6")
                        if s["armed"] is not True:
                            failures.append(f"{tag}: stack never armed, so nothing would reveal")
                        if s["scrollW"] > s["clientW"]:
                            failures.append(f"{tag}: page scrolls horizontally "
                                            f"({s['scrollW']} > {s['clientW']})")

                        pins = [int(float(c_["top"].replace("px", ""))) for c_ in s["cards"]]
                        steps = {b - a for a, b in zip(pins, pins[1:])}
                        if steps != {34}:
                            failures.append(f"{tag}: pin offsets are {sorted(steps)}, "
                                            f"and the mechanic is a flat 34px per card")
                        for c_ in s["cards"]:
                            if c_["offsetH"] > height:
                                failures.append(f"{tag}: a card is {c_['offsetH']}px tall "
                                                f"in a {height}px viewport")

                        if reduce:
                            moved = [c_ for c_ in s["cards"] if c_["inlineTransform"]]
                            if moved:
                                failures.append(f"{tag}: {len(moved)} cards still carry an "
                                                f"inline transform under reduced motion")
                            dim = [c_ for c_ in s["cards"] if c_["inlineDim"]]
                            if dim:
                                failures.append(f"{tag}: {len(dim)} cards still dimmed "
                                                f"under reduced motion")
                            hidden = [c_ for c_ in s["cards"]
                                      if c_["nameOpacity"] is not None and float(c_["nameOpacity"]) < 1]
                            if hidden:
                                failures.append(f"{tag}: {len(hidden)} captions are not fully "
                                                f"visible under reduced motion")
                        else:
                            if not any(c_["inlineTransform"] for c_ in s["cards"]):
                                failures.append(f"{tag}: no card carries a transform, "
                                                f"so the pile is not running")
                            if not any(c_["isIn"] for c_ in s["cards"]):
                                failures.append(f"{tag}: no card has revealed")
                            # The buried-card dim is an overlay's opacity, not a
                            # filter on the card, so a missing overlay would now
                            # fail silently rather than visibly.
                            if not any(c_["inlineDim"] for c_ in s["cards"]):
                                failures.append(f"{tag}: no card carries a dim overlay, "
                                                f"so the buried-card dim is not running")
                            if not s["live"].strip():
                                failures.append(f"{tag}: the live region announced nothing")

                        print(f"{tag:26s} cards={len(s['cards'])} pins={pins} "
                              f"live={s['live']!r} in={[c_['isIn'] for c_ in s['cards']]}")

                        if not reduce:
                            i += 1
                            shot = call(c, i, "Page.captureScreenshot", {"format": "png"})
                            out = SHOTS / f"stack_{width}_{path.strip('/') or 'nl'}.png"
                            out.write_bytes(__import__("base64").b64decode(shot["data"]))
    finally:
        proc.terminate()

    print()
    if failures:
        print(f"FAIL ({len(failures)}):")
        for f in failures:
            print("  -", f)
        return 1
    print("PASS: 8 combinations (2 widths x 2 languages x motion/reduced), no failures")
    return 0


if __name__ == "__main__":
    sys.exit(main())
