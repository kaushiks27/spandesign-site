#!/usr/bin/env python3
"""
Behaviour probe for the S-3 references grid: clicks the chips in a real
headless Chrome and asserts on what the DOM and the URL actually say, in both
languages. Numbers, not screenshots (L16), and every count asserted against the
figure established independently in the S-3 probe (L1).

Run with pnpm dev on :3000 and the s1_tools venv:
    directives/checkpoints/s1_tools/.venv/bin/python filter_probe.py
"""
import json, subprocess, sys, time, urllib.request
from websockets.sync.client import connect

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
PORT = 9338
BASE = "http://localhost:3000"

STATE_JS = """
JSON.stringify({
  url: location.pathname + location.search,
  count: document.querySelector('[aria-live]').textContent,
  cards: document.querySelectorAll('ul li a[href]').length - document.querySelectorAll('header ul li a[href], footer ul li a[href], nav ul li a[href]').length,
  pressed: [...document.querySelectorAll('button[aria-pressed="true"]')].map(b=>b.firstChild.textContent.trim()),
  scrollW: document.documentElement.scrollWidth, clientW: document.documentElement.clientWidth,
})
"""
def click_js(label):
    return f"""(()=>{{const b=[...document.querySelectorAll('button[aria-pressed]')].find(b=>b.firstChild.textContent.trim()==={json.dumps(label)}); if(!b) return 'NO BUTTON {label}'; b.click(); return 'ok';}})()"""

def call(c, i, method, params=None):
    c.send(json.dumps({"id": i, "method": method, "params": params or {}}))
    while True:
        m = json.loads(c.recv())
        if m.get("id") == i:
            return m.get("result", {})

def main():
    proc = subprocess.Popen([CHROME, "--headless", "--disable-gpu", f"--remote-debugging-port={PORT}", "--hide-scrollbars", "about:blank"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    ws = None
    for _ in range(40):
        try:
            d = json.load(urllib.request.urlopen(f"http://127.0.0.1:{PORT}/json"))
            ws = [t["webSocketDebuggerUrl"] for t in d if t["type"] == "page"][0]; break
        except Exception:
            time.sleep(0.5)
    fails = []
    i = [0]
    def ev(c, js):
        i[0] += 1
        r = call(c, i[0], "Runtime.evaluate", {"expression": js, "returnByValue": True})
        return r["result"].get("value")
    def state(c):
        return json.loads(ev(c, STATE_JS))
    def expect(name, got, want):
        ok = got == want
        print(("PASS " if ok else "FAIL ") + f"{name}: got {got!r}" + ("" if ok else f", want {want!r}"))
        if not ok: fails.append(name)
    try:
        with connect(ws, max_size=80_000_000) as c:
            for width in (1280, 375):
                i[0] += 1
                call(c, i[0], "Emulation.setDeviceMetricsOverride", {"width": width, "height": 900, "deviceScaleFactor": 1, "mobile": width < 600})
                for locale, path, labels in (
                    ("nl", "/referenties", {"zwembad": "Zwembad", "akoestisch": "Akoestische oplossingen", "licht": "Lichtarmaturen en objecten", "all": "Alle", "count36": "36 van 36 projecten", "count3": "3 van 36 projecten", "count0": "0 van 36 projecten", "q": "?branche=zwembad&product=akoestisch"}),
                    ("en", "/en/references", {"zwembad": "Swimming pool", "akoestisch": "Acoustic solutions", "licht": "Light fittings and objects", "all": "All", "count36": "36 of 36 projects", "count3": "3 of 36 projects", "count0": "0 of 36 projects", "q": "?sector=swimming-pool&product=acoustic-solutions"}),
                ):
                    tag = f"[{locale} {width}]"
                    i[0] += 1; call(c, i[0], "Page.navigate", {"url": BASE + path}); time.sleep(2.5)
                    s = state(c)
                    expect(f"{tag} initial count", s["count"], labels["count36"])
                    expect(f"{tag} initial url", s["url"], path)
                    expect(f"{tag} no horizontal overflow", s["scrollW"] <= s["clientW"], True)
                    ev(c, click_js(labels["zwembad"])); time.sleep(0.4); s = state(c)
                    expect(f"{tag} zwembad count", s["count"], labels["count3"])
                    ev(c, click_js(labels["akoestisch"])); time.sleep(0.4); s = state(c)
                    expect(f"{tag} zwembad+akoestisch count", s["count"], labels["count3"])
                    expect(f"{tag} url after two clicks", s["url"], path + labels["q"])
                    expect(f"{tag} pressed chips", sorted(s["pressed"]), sorted([labels["zwembad"], labels["akoestisch"]]))
                    ev(c, click_js(labels["akoestisch"])); time.sleep(0.2)
                    ev(c, click_js(labels["licht"])); time.sleep(0.4); s = state(c)
                    expect(f"{tag} zwembad+licht empty state", s["count"], labels["count0"])
                    has_reset = ev(c, "!!document.querySelector('button.press:not([aria-pressed])')")
                    expect(f"{tag} reset button shown", has_reset, True)
                    ev(c, "document.querySelector('button.press:not([aria-pressed])').click()"); time.sleep(0.4); s = state(c)
                    expect(f"{tag} reset clears url", s["url"], path)
                    expect(f"{tag} reset count", s["count"], labels["count36"])
                    # deep link
                    i[0] += 1; call(c, i[0], "Page.navigate", {"url": BASE + path + labels["q"]}); time.sleep(2.5); s = state(c)
                    expect(f"{tag} deep link count", s["count"], labels["count3"])
                    expect(f"{tag} deep link pressed", sorted(s["pressed"]), sorted([labels["zwembad"], labels["akoestisch"]]))
                    # other locale's spelling still resolves
                    other_q = "?sector=swimming-pool" if locale == "nl" else "?branche=zwembad"
                    i[0] += 1; call(c, i[0], "Page.navigate", {"url": BASE + path + other_q}); time.sleep(2.5); s = state(c)
                    expect(f"{tag} cross-locale param", s["count"], labels["count3"])
    finally:
        proc.terminate()
    print(f"\n{len(fails)} failures" if fails else "\nall filter probes pass")
    sys.exit(1 if fails else 0)

if __name__ == "__main__":
    main()
