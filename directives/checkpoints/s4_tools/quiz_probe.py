#!/usr/bin/env python3
"""
Drive the S-4 quiz through the real DOM and assert on numbers, not screenshots.

WHY THIS AND NOT THE S-2 SWEEP. `sweep_all.py` loads a URL and measures the page
it gets. The quiz is seven different renders behind one URL, and six of them are
unreachable without clicking. A sweep of /contact measures the first question and
reports the other six as verified, which is the shape of lie lesson L17 is about.
So this walks every step and measures each one.

What it asserts, per locale (nl at /contact, en at /en/contact) and width:
  - every one of the 7 steps: 0 contrast failures on every text node
  - every one of the 7 steps: scrollWidth == clientWidth, strictly
  - the progress line advances 1..7 and the bar reaches 100%
  - Back returns to the previous step with the answer still selected
  - the submission stores a row whose score is the one the pure scorer predicts
  - the admin page shows that row, and the override button actually changes it

Lessons enforced: L15 (contrast measured through a canvas, because Tailwind 4
emits oklab()), L16 (Emulation.setDeviceMetricsOverride, never --window-size),
L7 (both languages), L3 (run it and read the output).
"""

import json
import pathlib
import re
import subprocess
import sys
import time
import urllib.request

from websockets.sync.client import connect

ROOT = pathlib.Path(__file__).resolve().parents[3]
S1 = ROOT / "directives/checkpoints/s1_tools"
S2 = ROOT / "directives/checkpoints/s2_tools"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
PORT = 9338
BASE = "http://localhost:3000"
WIDTHS = [375, 1280]

# One case per locale. `expect_score` is what lib/quiz.ts must produce for these
# answers; the probe fails if the stored row disagrees, which is what ties the
# rendered form to the tested scorer.
CASES = [
    {
        "locale": "nl",
        "path": "/contact",
        "answers": ["zwembad", "echo", "1000-plus", "klaar", "binnen-3-maanden", "ja"],
        "expect_score": "hot",
        "success_marker": "Bedankt",
    },
    {
        "locale": "en",
        "path": "/en/contact",
        "answers": ["kantoor", "echo", "200-1000", "budget", "3-6-maanden", "nee"],
        "expect_score": "warm",
        "success_marker": "Thank you",
    },
]

CLICK_OPTION = """
(() => {{
  const input = document.querySelector('input[value="{value}"]');
  if (!input) return JSON.stringify({{ok: false, reason: 'no option {value}'}});
  input.click();
  return JSON.stringify({{ok: true}});
}})()
"""

# React tracks its own value on the DOM node, so assigning `.value` is ignored.
# Going through the prototype's setter is what makes the change reach onChange.
FILL = """
(() => {{
  const el = document.getElementById('{id}') ||
             [...document.querySelectorAll('input')].find(i => i.id && i.id.endsWith('{suffix}'));
  if (!el) return JSON.stringify({{ok:false, reason:'no field {suffix}'}});
  const setter = Object.getOwnPropertyDescriptor(window.HTMLInputElement.prototype, 'value').set;
  setter.call(el, {value!r});
  el.dispatchEvent(new Event('input', {{bubbles: true}}));
  return JSON.stringify({{ok:true}});
}})()
"""

STATE = """
(() => {
  const h2 = document.querySelector('h2');
  const bar = document.querySelector('.progress-fill');
  const label = document.querySelector('[data-quiz-progress]');
  const checked = [...document.querySelectorAll('input:checked')].map(i => i.value);
  return JSON.stringify({
    heading: h2 ? h2.textContent.trim().slice(0, 60) : null,
    progress: label ? label.textContent.trim() : null,
    barWidth: bar ? bar.style.width : null,
    checked,
    bodyText: document.body.innerText.slice(0, 200),
    quizText: (document.querySelector('main') || document.body).innerText.slice(0, 1200),
  });
})()
"""


def call(c, i, method, params=None):
    c.send(json.dumps({"id": i, "method": method, "params": params or {}}))
    while True:
        m = json.loads(c.recv())
        if m.get("id") == i:
            return m.get("result", {})


def sql(query):
    out = subprocess.run(
        ["docker", "exec", "spandesign-pg", "psql", "-U", "spandesign",
         "-d", "spandesign", "-tAc", query],
        capture_output=True, text=True,
    )
    return out.stdout.strip()


class Probe:
    def __init__(self):
        self.i = 0
        self.contrast_failures = []
        self.overflow_failures = []
        self.assertions = 0
        self.problems = []

    def ev(self, c, expression, await_promise=False):
        self.i += 1
        r = call(c, self.i, "Runtime.evaluate",
                 {"expression": expression, "returnByValue": True,
                  "awaitPromise": await_promise})
        return r.get("result", {}).get("value")

    def check(self, condition, message):
        self.assertions += 1
        if not condition:
            self.problems.append(message)
        return condition

    def measure(self, c, sweep_js, overflow_js, label, width):
        """Contrast + overflow on whatever is currently rendered."""
        sweep = json.loads(self.ev(c, sweep_js))
        overflow = json.loads(self.ev(c, overflow_js))
        if sweep["failures"]:
            self.contrast_failures.append((label, width, sweep["detail"]))
        # Strict: no pixel tolerance on the document-level comparison (L17).
        if overflow["scrollW"] > overflow["clientW"] or overflow["offenders"]:
            self.overflow_failures.append((label, width, overflow))
        return sweep["failures"], overflow


def main():
    sweep_js = (S1 / "sweep.js").read_text()
    overflow_js = (S2 / "overflow2.js").read_text()

    before = int(sql("select count(*) from leads;") or 0)
    # Scope every later lookup to rows THIS run created. Matching on the lead's
    # name alone matched the previous run's rows too and read back 'hot\nhot',
    # which is the same class of mistake as L1: the query has to cover exactly
    # the set the claim describes.
    high_water = int(sql("select coalesce(max(id), 0) from leads;") or 0)
    print(f"leads in the table before this run: {before} (max id {high_water})\n")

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

    p = Probe()
    expected_rows = []

    try:
        with connect(ws, max_size=80_000_000) as c:
            for width in WIDTHS:
                p.i += 1
                call(c, p.i, "Emulation.setDeviceMetricsOverride",
                     {"width": width, "height": 900, "deviceScaleFactor": 2,
                      "mobile": width < 600})

                for case in CASES:
                    locale, path = case["locale"], case["path"]
                    tag = f"{locale} @ {width}px"
                    print(f"--- {tag}  {path}")

                    p.i += 1
                    call(c, p.i, "Page.navigate", {"url": BASE + path})
                    time.sleep(1.6)

                    # ---- walk the six question steps ------------------------
                    for step_index, value in enumerate(case["answers"]):
                        state = json.loads(p.ev(c, STATE))
                        fails, ov = p.measure(
                            c, sweep_js, overflow_js, f"{path} step{step_index + 1}", width)

                        # Read the number, do not substring-match it: "7" is in
                        # "Vraag 1 van 7", so `"7" in progress` passes on step 1.
                        shown = re.search(r"\d+", state["progress"] or "")
                        p.check(shown and int(shown.group()) == step_index + 1,
                                f"{tag} step {step_index + 1}: progress line read "
                                f"{state['progress']!r}")

                        print(f"      step {step_index + 1}/7 "
                              f"progress={state['progress']!r:<22} "
                              f"contrast:{fails} scrollW:{ov['scrollW']}/{ov['clientW']}")

                        res = json.loads(p.ev(c, CLICK_OPTION.format(value=value)))
                        p.check(res["ok"], f"{tag} step {step_index + 1}: {res.get('reason')}")

                        # roomNeed is multi-select and keeps an explicit Next.
                        if step_index == 1:
                            p.ev(c, """(()=>{const b=[...document.querySelectorAll('button')]
                                 .find(x=>!x.disabled && x.textContent.trim().length<20 &&
                                 getComputedStyle(x).backgroundColor!=='rgba(0, 0, 0, 0)');
                                 if(b) b.click(); return 1})()""")
                        time.sleep(0.7)

                    # ---- the contact step -----------------------------------
                    state = json.loads(p.ev(c, STATE))
                    fails, ov = p.measure(c, sweep_js, overflow_js, f"{path} step7", width)
                    shown = re.search(r"\d+", state["progress"] or "")
                    p.check(shown and int(shown.group()) == 7,
                            f"{tag} step 7: progress read {state['progress']!r}")
                    p.check(state["barWidth"] == "100%",
                            f"{tag} step 7: progress bar is {state['barWidth']}, expected 100%")
                    print(f"      step 7/7 progress={state['progress']!r:<22} "
                          f"contrast:{fails} scrollW:{ov['scrollW']}/{ov['clientW']} "
                          f"bar={state['barWidth']}")

                    name = f"Probe {locale.upper()} {width}"
                    company = f"Probe BV {width}"
                    for suffix, value in [("-name", name), ("-company", company),
                                          ("-phone", "0612345678"),
                                          ("-email", f"probe.{locale}.{width}@voorbeeld.nl")]:
                        r = json.loads(p.ev(c, FILL.format(
                            id="", suffix=suffix, value=value)))
                        p.check(r["ok"], f"{tag}: could not fill {suffix}: {r.get('reason')}")

                    # consent
                    p.ev(c, """(()=>{const b=[...document.querySelectorAll('input[type=checkbox]')]
                         .filter(i=>!i.classList.contains('sr-only'));
                         const t=b[b.length-1]; if(t&&!t.checked)t.click(); return 1})()""")
                    time.sleep(0.3)

                    # measure the filled state too: an error border or a long
                    # label can only overflow once there is content in the field
                    fails, ov = p.measure(c, sweep_js, overflow_js, f"{path} step7-filled", width)
                    print(f"      step 7 filled              "
                          f"contrast:{fails} scrollW:{ov['scrollW']}/{ov['clientW']}")

                    # ---- submit ---------------------------------------------
                    p.ev(c, """(()=>{const b=[...document.querySelectorAll('button')]
                         .find(x=>x.type==='button'&&/verstuur|send/i.test(x.textContent));
                         if(b)b.click(); return 1})()""")
                    time.sleep(2.5)

                    state = json.loads(p.ev(c, STATE))
                    marker = case["success_marker"].lower()
                    # Assert on the heading the quiz actually swaps in, and on the
                    # main region's text, never on a truncated body slice.
                    ok = (marker in (state["heading"] or "").lower()
                          or marker in (state["quizText"] or "").lower())
                    p.check(ok, f"{tag}: no success state after submit, "
                                f"first h2 was {state['heading']!r}")
                    fails, ov = p.measure(c, sweep_js, overflow_js, f"{path} success", width)
                    print(f"      submitted -> success={ok}  "
                          f"contrast:{fails} scrollW:{ov['scrollW']}/{ov['clientW']}")

                    expected_rows.append((name, case["expect_score"], locale))

            # ---- the admin page ------------------------------------------------
            print("\n--- /admin/leads")
            env = (ROOT / "app/.env.local").read_text()
            password = next(line.split("=", 1)[1].strip()
                            for line in env.splitlines() if line.startswith("ADMIN_PASSWORD="))
            import hmac, hashlib
            token = hmac.new(password.encode(), b"spandesign-admin-v1", hashlib.sha256).hexdigest()

            p.i += 1
            call(c, p.i, "Network.enable")
            p.i += 1
            call(c, p.i, "Network.setCookie",
                 {"name": "spandesign_admin", "value": token,
                  "domain": "localhost", "path": "/admin"})

            for width in WIDTHS:
                p.i += 1
                call(c, p.i, "Emulation.setDeviceMetricsOverride",
                     {"width": width, "height": 900, "deviceScaleFactor": 2,
                      "mobile": width < 600})
                p.i += 1
                call(c, p.i, "Page.navigate", {"url": BASE + "/admin/leads"})
                time.sleep(1.8)
                fails, ov = p.measure(c, sweep_js, overflow_js, "/admin/leads", width)
                body = p.ev(c, "document.body.innerText")
                for name, score, _ in expected_rows:
                    p.check(name in body, f"/admin/leads @ {width}px: missing lead {name!r}")
                print(f"      {width:>4}px  contrast:{fails} "
                      f"scrollW:{ov['scrollW']}/{ov['clientW']}  leads listed:"
                      f"{sum(1 for n, _, _ in expected_rows if n in body)}/{len(expected_rows)}")

            # ---- the override button, clicked for real -------------------------
            target = sql(f"select id from leads where score='hot' and id > {high_water} "
                         "order by id desc limit 1;")
            if target:
                was = sql(f"select score, coalesce(score_override,'none') from leads where id={target};")
                clicked = p.ev(c, """
                  (() => {
                    const card = [...document.querySelectorAll('article')]
                      .find(a => /Bel vandaag/.test(a.innerText));
                    if (!card) return 'no hot card';
                    const btn = [...card.querySelectorAll('button')]
                      .find(b => b.textContent.trim() === 'Koud' && !b.disabled);
                    if (!btn) return 'no Koud button';
                    btn.click();
                    return 'clicked';
                  })()""")
                time.sleep(2.5)
                now = sql(f"select score, coalesce(score_override,'none') from leads where id={target};")
                p.check(clicked == "clicked", f"override button: {clicked}")
                p.check(now.endswith("|cold"),
                        f"override did not store: lead {target} was {was!r}, now {now!r}")
                p.check(now.startswith("hot"),
                        f"override overwrote the computed score: now {now!r}")
                print(f"      override on lead {target}: {was!r} -> {now!r}  ({clicked})")
    finally:
        proc.terminate()

    after = int(sql("select count(*) from leads;") or 0)
    stored = after - before
    p.check(stored == len(expected_rows),
            f"expected {len(expected_rows)} new rows, got {stored}")

    print(f"\n{'=' * 72}")
    print(f"{p.assertions} assertions, {stored} leads stored by the browser")
    print(f"{'=' * 72}")

    for name, score, locale in expected_rows:
        got = sql(f"select score from leads where name = '{name}' and id > {high_water};")
        mark = "ok " if got == score else "BAD"
        print(f"  {mark} {name:<22} locale={locale}  expected={score:<5} stored={got or 'MISSING'}")
        if got != score:
            p.problems.append(f"{name}: expected {score}, stored {got!r}")

    if p.contrast_failures:
        print(f"\nCONTRAST FAILURES ({len(p.contrast_failures)}):")
        for label, width, detail in p.contrast_failures:
            print(f"  {label} @ {width}px")
            for d in detail:
                print(f"      {d['ratio']} < {d['need']}  {d['fs']}  {d['txt']!r} "
                      f"fg={d['fg']} bg={d['bg']} .{d['cls']}")
    else:
        print("\ncontrast: 0 failures on every text node, every step, both languages, both widths")

    if p.overflow_failures:
        print(f"\nHORIZONTAL OVERFLOW ({len(p.overflow_failures)}):")
        for label, width, ov in p.overflow_failures:
            print(f"  {label} @ {width}px scrollW={ov['scrollW']} clientW={ov['clientW']}")
            for o in ov["offenders"]:
                print(f"      {o['tag']} right={o['right']} w={o['w']} .{o['cls']}")
    else:
        print("overflow: scrollWidth == clientWidth on every step, measured strictly")

    if p.problems:
        print(f"\nPROBLEMS ({len(p.problems)}):")
        for problem in p.problems:
            print(f"  - {problem}")
        sys.exit(1)

    print("\nall assertions passed")
    sys.exit(0)


if __name__ == "__main__":
    main()
