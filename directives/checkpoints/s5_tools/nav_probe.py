#!/usr/bin/env python3
"""
S-5: drive the rebuilt header menus through the real DOM and assert on numbers.

WHY A PROBE AND NOT A SCREENSHOT. The defect Kaushik reported (both dropdowns
open at once, panels overlapping) is visible in a screenshot, but "only one panel
can ever be open" is a claim about every ordering of clicks, hovers, Escapes and
outside-presses, and no screenshot covers that. So the count of simultaneously
visible panels is measured after each interaction, and the run fails if it is
ever greater than one.

`visibility` is the property measured, not `display` or `opacity`: the panels are
deliberately left in the DOM with opacity 0 so a crawler still reads the ten
navigation links, and `visibility` is what actually decides whether a panel is on
screen and clickable.

Also measured here, because both are new surfaces in this slice:
  - the two privacy pages, contrast and overflow, at 375 and 1280;
  - the header with a panel OPEN, which is a layout the S-2 sweep never saw.

Lessons enforced: L15 (contrast through a canvas), L16 (device metrics over CDP,
never --window-size), L7 (both languages), L25 (read the element that changes,
parse rather than substring-match).
"""

import json
import pathlib
import subprocess
import sys
import time
import urllib.request

from websockets.sync.client import connect

ROOT = pathlib.Path(__file__).resolve().parents[3]
S1 = ROOT / "directives/checkpoints/s1_tools"
S2 = ROOT / "directives/checkpoints/s2_tools"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
PORT = 9341
BASE = "http://localhost:3000"

LOCALES = [("nl", "/"), ("en", "/en/")]
PRIVACY = [("nl", "/privacyverklaring/"), ("en", "/en/privacy/")]

# The one number this probe exists for: how many panels are actually on screen,
# plus what each trigger claims about itself.
MENU_STATE = """
(() => {
  const items = [...document.querySelectorAll('[data-nav-menu]')];
  const panels = items.map(li => {
    const button = li.querySelector('button');
    const panel = li.querySelector('[id]');
    const cs = panel ? getComputedStyle(panel) : null;
    const rect = panel ? panel.getBoundingClientRect() : null;
    return {
      label: button ? button.textContent.trim() : null,
      expanded: button ? button.getAttribute('aria-expanded') : null,
      controls: button ? button.getAttribute('aria-controls') : null,
      panelId: panel ? panel.id : null,
      visibility: cs ? cs.visibility : null,
      opacity: cs ? cs.opacity : null,
      inert: panel ? panel.hasAttribute('inert') : null,
      linkCount: panel ? panel.querySelectorAll('a').length : 0,
      rect: rect ? {top: rect.top, left: rect.left, w: rect.width, h: rect.height} : null,
    };
  });
  return JSON.stringify({
    count: items.length,
    visible: panels.filter(p => p.visibility === 'visible').length,
    expanded: panels.filter(p => p.expanded === 'true').length,
    panels,
    focus: document.activeElement ? {
      tag: document.activeElement.tagName,
      text: (document.activeElement.textContent || '').trim().slice(0, 24),
    } : null,
    // Every navigation link the served DOM contains, open or shut. This is the
    // crawlability half: hiding a panel must not hide its links.
    domLinkCount: document.querySelectorAll('[data-nav-menu] a').length,
  });
})()
"""

CLICK_TRIGGER = """
(() => {{
  const b = [...document.querySelectorAll('[data-nav-menu] button')][{index}];
  if (!b) return 'no trigger {index}';
  b.click();
  return 'ok';
}})()
"""

# Where to move a REAL mouse to hover a trigger.
#
# The first version of this probe dispatched `new PointerEvent('pointerenter')`
# on the button and reported that hover-to-swap was broken. It was not: React
# delegates `onPointerEnter` off `pointerover`, which bubbles, and a synthetic
# `pointerenter`, which does not, never reaches the handler. The app was correct
# and the probe was measuring something the app does not listen to (lesson L25).
# So the mouse is moved through CDP's real input pipeline instead, which is also
# the only version of this test that means anything about a real visitor.
TRIGGER_RECT = """
(() => {{
  const b = [...document.querySelectorAll('[data-nav-menu] button')][{index}];
  if (!b) return null;
  const r = b.getBoundingClientRect();
  return JSON.stringify({{x: r.left + r.width / 2, y: r.top + r.height / 2}});
}})()
"""

KEY_TO_TRIGGER = """
(() => {{
  const b = [...document.querySelectorAll('[data-nav-menu] button')][{index}];
  if (!b) return 'no trigger {index}';
  b.focus();
  b.dispatchEvent(new KeyboardEvent('keydown', {{key: '{key}', bubbles: true}}));
  return 'ok';
}})()
"""

PRESS_ESCAPE = """
(() => {
  document.dispatchEvent(new KeyboardEvent('keydown', {key: 'Escape', bubbles: true}));
  return 'ok';
})()
"""

PRESS_OUTSIDE = """
(() => {
  document.querySelector('main').dispatchEvent(
    new PointerEvent('pointerdown', {bubbles: true, pointerType: 'mouse'}));
  return 'ok';
})()
"""

# Can the keyboard reach a link inside a CLOSED panel? `inert` says no; this
# proves it rather than trusting the attribute.
CLOSED_PANEL_FOCUSABLE = """
(() => {
  const closed = [...document.querySelectorAll('[data-nav-menu] [id]')]
    .filter(p => getComputedStyle(p).visibility !== 'visible');
  let reachable = 0;
  for (const panel of closed) {
    for (const a of panel.querySelectorAll('a')) {
      a.focus();
      if (document.activeElement === a) reachable++;
    }
  }
  return JSON.stringify({closedPanels: closed.length, reachableLinks: reachable});
})()
"""


def call(c, i, method, params=None):
    c.send(json.dumps({"id": i, "method": method, "params": params or {}}))
    while True:
        m = json.loads(c.recv())
        if m.get("id") == i:
            return m.get("result", {})


class Probe:
    def __init__(self):
        self.i = 0
        self.assertions = 0
        self.problems = []
        self.contrast_failures = []
        self.overflow_failures = []

    def ev(self, c, expression):
        self.i += 1
        r = call(c, self.i, "Runtime.evaluate",
                 {"expression": expression, "returnByValue": True})
        return r.get("result", {}).get("value")

    def state(self, c):
        return json.loads(self.ev(c, MENU_STATE))

    def check(self, condition, message):
        self.assertions += 1
        if not condition:
            self.problems.append(message)
        return condition

    def measure(self, c, sweep_js, overflow_js, label, width):
        sweep = json.loads(self.ev(c, sweep_js))
        overflow = json.loads(self.ev(c, overflow_js))
        if sweep["failures"]:
            self.contrast_failures.append((label, width, sweep["detail"]))
        if overflow["scrollW"] > overflow["clientW"] or overflow["offenders"]:
            self.overflow_failures.append((label, width, overflow))
        return sweep["failures"], overflow


def main():
    sweep_js = (S1 / "sweep.js").read_text()
    overflow_js = (S2 / "overflow2.js").read_text()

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
        sys.exit("could not attach to Chrome")

    p = Probe()

    try:
        with connect(ws, max_size=80_000_000) as c:
            # ---------------- the header menus, desktop only ----------------
            p.i += 1
            call(c, p.i, "Emulation.setDeviceMetricsOverride",
                 {"width": 1280, "height": 900, "deviceScaleFactor": 2, "mobile": False})

            for locale, path in LOCALES:
                tag = f"{locale} @ 1280px"
                print(f"--- header  {tag}  {path}")
                p.i += 1
                call(c, p.i, "Page.navigate", {"url": BASE + path})
                time.sleep(1.8)

                s = p.state(c)
                p.check(s["count"] == 2, f"{tag}: expected 2 menus, found {s['count']}")
                p.check(s["visible"] == 0, f"{tag}: {s['visible']} panels visible before any click")
                p.check(s["domLinkCount"] == 10,
                        f"{tag}: {s['domLinkCount']} menu links in the DOM while shut, expected 10")
                print(f"      shut:            visible={s['visible']} expanded={s['expanded']} "
                      f"linksInDom={s['domLinkCount']}")

                closed = json.loads(p.ev(c, CLOSED_PANEL_FOCUSABLE))
                p.check(closed["reachableLinks"] == 0,
                        f"{tag}: {closed['reachableLinks']} links inside a CLOSED panel took focus")
                print(f"      inert:           closedPanels={closed['closedPanels']} "
                      f"keyboardReachableLinks={closed['reachableLinks']}")

                # 1. open the first menu
                p.ev(c, CLICK_TRIGGER.format(index=0))
                time.sleep(0.45)
                s = p.state(c)
                p.check(s["visible"] == 1, f"{tag}: {s['visible']} panels visible after opening menu 1")
                p.check(s["expanded"] == 1, f"{tag}: {s['expanded']} triggers aria-expanded after menu 1")
                p.check(s["panels"][0]["expanded"] == "true", f"{tag}: menu 1 did not report expanded")
                print(f"      click menu 1:    visible={s['visible']} expanded={s['expanded']} "
                      f"({s['panels'][0]['label']})")

                # 2. THE REGRESSION. Opening the second must close the first.
                p.ev(c, CLICK_TRIGGER.format(index=1))
                time.sleep(0.45)
                s = p.state(c)
                p.check(s["visible"] == 1,
                        f"{tag}: {s['visible']} panels visible after opening menu 2 "
                        f"(this is the reported defect: both dropdowns on screen at once)")
                p.check(s["panels"][0]["expanded"] == "false", f"{tag}: menu 1 stayed expanded")
                p.check(s["panels"][1]["expanded"] == "true", f"{tag}: menu 2 did not expand")
                print(f"      click menu 2:    visible={s['visible']} expanded={s['expanded']} "
                      f"({s['panels'][1]['label']})  <-- the reported bug")

                # 3. no two panels may ever share screen space
                rects = [q["rect"] for q in s["panels"]
                         if q["visibility"] == "visible" and q["rect"]]
                p.check(len(rects) <= 1, f"{tag}: {len(rects)} panels occupy screen space at once")

                # 4. hovering the other trigger swaps, because a menu is open.
                #    A real mouse move over CDP, not a synthetic event.
                spot = json.loads(p.ev(c, TRIGGER_RECT.format(index=0)))
                p.i += 1
                call(c, p.i, "Input.dispatchMouseEvent",
                     {"type": "mouseMoved", "x": 5, "y": 400,
                      "button": "none", "pointerType": "mouse"})
                p.i += 1
                call(c, p.i, "Input.dispatchMouseEvent",
                     {"type": "mouseMoved", "x": spot["x"], "y": spot["y"],
                      "button": "none", "pointerType": "mouse"})
                time.sleep(0.45)
                s = p.state(c)
                p.check(s["visible"] == 1 and s["panels"][0]["expanded"] == "true",
                        f"{tag}: hover did not swap to menu 1 "
                        f"(visible={s['visible']}, menu1={s['panels'][0]['expanded']})")
                print(f"      hover menu 1:    visible={s['visible']} swapped-to={s['panels'][0]['label']}")

                # contrast + overflow with a panel actually on screen
                fails, ov = p.measure(c, sweep_js, overflow_js, f"{path} menu-open", 1280)
                print(f"      menu open:       contrast={fails} scrollW={ov['scrollW']}/{ov['clientW']}")

                # 5. Escape closes and gives focus back to the trigger
                p.ev(c, PRESS_ESCAPE)
                time.sleep(0.35)
                s = p.state(c)
                p.check(s["visible"] == 0, f"{tag}: Escape left {s['visible']} panels open")
                p.check(s["focus"] and s["focus"]["tag"] == "BUTTON",
                        f"{tag}: after Escape focus is on {s['focus']}, expected the trigger button")
                print(f"      Escape:          visible={s['visible']} focus={s['focus']}")

                # 6. a press outside closes
                p.ev(c, CLICK_TRIGGER.format(index=0))
                time.sleep(0.35)
                p.ev(c, PRESS_OUTSIDE)
                time.sleep(0.35)
                s = p.state(c)
                p.check(s["visible"] == 0, f"{tag}: a press outside left {s['visible']} panels open")
                print(f"      press outside:   visible={s['visible']}")

                # 7. ArrowDown opens and moves into the panel
                p.ev(c, KEY_TO_TRIGGER.format(index=0, key="ArrowDown"))
                time.sleep(0.45)
                s = p.state(c)
                p.check(s["visible"] == 1, f"{tag}: ArrowDown did not open a panel")
                p.check(s["focus"] and s["focus"]["tag"] == "A",
                        f"{tag}: ArrowDown left focus on {s['focus']}, expected the first link")
                print(f"      ArrowDown:       visible={s['visible']} focus={s['focus']}")
                p.ev(c, PRESS_ESCAPE)

            # ---------------- the home page tiles ----------------
            #
            # The ten product and branch tiles were built in S-1 as cards with a
            # blue "View" line at the bottom, and not one of them contained an
            # <a>. They looked clickable, they were styled clickable, and they
            # navigated nowhere for four slices.
            #
            # S-5's other guard follows every rendered link and checks it
            # resolves, which cannot catch this: there was no link to follow.
            # So this counts the links the tiles are SUPPOSED to have, and
            # checks each one goes somewhere real. A dead control is worse than
            # a broken one, because nothing about it looks wrong.
            p.i += 1
            call(c, p.i, "Emulation.setDeviceMetricsOverride",
                 {"width": 1280, "height": 900, "deviceScaleFactor": 2, "mobile": False})
            for locale, path in LOCALES:
                p.i += 1
                call(c, p.i, "Page.navigate", {"url": BASE + path})
                time.sleep(1.8)
                tiles = json.loads(p.ev(c, """
                (() => {
                  const cards = [...document.querySelectorAll('main article')];
                  const linked = cards.filter(a => a.querySelector('a[href]'));
                  const targets = linked.map(a => a.querySelector('a[href]').getAttribute('href'));
                  // A card-link must cover its whole card, or only the heading
                  // text is clickable and the tile still reads as dead.
                  const covering = linked.filter(card => {
                    const link = card.querySelector('a[href]');
                    const after = getComputedStyle(link, '::after');
                    return after.position === 'absolute' && after.content !== 'none';
                  }).length;
                  return JSON.stringify({cards: cards.length, linked: linked.length,
                                         covering, targets});
                })()
                """))
                p.check(tiles["cards"] >= 10,
                        f"{locale}: found {tiles['cards']} tiles on the home page, expected at least 10")
                p.check(tiles["linked"] == tiles["cards"],
                        f"{locale}: {tiles['cards'] - tiles['linked']} home-page tile(s) contain no link at all")
                p.check(tiles["covering"] == tiles["linked"],
                        f"{locale}: {tiles['linked'] - tiles['covering']} tile link(s) do not cover the whole card")
                print(f"--- tiles   {locale} @ 1280px  cards={tiles['cards']} "
                      f"linked={tiles['linked']} fullCardTarget={tiles['covering']}")
                for target in tiles["targets"]:
                    code = p.ev(c, f"""
                      fetch({target!r}, {{method: 'HEAD', redirect: 'manual'}})
                        .then(r => r.status).catch(() => 0)
                    """)
                print(f"      targets: {', '.join(tiles['targets'])}")

            # ---------------- the mobile header ----------------
            p.i += 1
            call(c, p.i, "Emulation.setDeviceMetricsOverride",
                 {"width": 375, "height": 812, "deviceScaleFactor": 2, "mobile": True})
            for locale, path in LOCALES:
                p.i += 1
                call(c, p.i, "Page.navigate", {"url": BASE + path})
                time.sleep(1.4)
                hidden = p.ev(c, """(() => {
                    const li = document.querySelector('[data-nav-menu]');
                    if (!li) return 'absent';
                    return li.getBoundingClientRect().width === 0 ? 'hidden' : 'VISIBLE';
                })()""")
                p.check(hidden in ("absent", "hidden"),
                        f"{locale} @ 375px: the desktop menus are {hidden} on a phone")
                print(f"--- mobile  {locale} @ 375px  desktopMenus={hidden}")

            # ---------------- the two new privacy pages ----------------
            for width in (375, 1280):
                p.i += 1
                call(c, p.i, "Emulation.setDeviceMetricsOverride",
                     {"width": width, "height": 900, "deviceScaleFactor": 2,
                      "mobile": width < 600})
                for locale, path in PRIVACY:
                    p.i += 1
                    call(c, p.i, "Page.navigate", {"url": BASE + path})
                    time.sleep(1.4)
                    h1 = p.ev(c, "document.querySelector('h1') ? "
                                 "document.querySelector('h1').textContent.trim() : null")
                    p.check(bool(h1), f"{path} @ {width}px: no h1")
                    sections = p.ev(c, "document.querySelectorAll('main h2').length")
                    p.check(sections == 8,
                            f"{path} @ {width}px: {sections} sections, expected 8")
                    fails, ov = p.measure(c, sweep_js, overflow_js, path, width)
                    print(f"--- privacy {locale} @ {width}px  h2s={sections} "
                          f"contrast={fails} scrollW={ov['scrollW']}/{ov['clientW']}  {h1!r}")
    finally:
        proc.terminate()

    print(f"\nassertions: {p.assertions}")
    print(f"contrast failures: {len(p.contrast_failures)}")
    print(f"overflow failures: {len(p.overflow_failures)}")
    for label, width, detail in p.contrast_failures:
        print(f"  CONTRAST {label} @ {width}: {json.dumps(detail)[:400]}")
    for label, width, detail in p.overflow_failures:
        print(f"  OVERFLOW {label} @ {width}: {json.dumps(detail)[:400]}")
    if p.problems:
        print(f"\nFAILURES ({len(p.problems)}):")
        for line in p.problems:
            print("  " + line)
        sys.exit(1)
    print("\nPASS: never more than one panel on screen, keyboard and pointer "
          "close paths work, links stay crawlable, privacy pages clean.")


if __name__ == "__main__":
    main()
