"""Diagnostic: open a PSI url headless and print the visible text + url every 20 s."""
import json, subprocess, sys, time, urllib.request
from websockets.sync.client import connect
URL, PORT = sys.argv[1], int(sys.argv[2])
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
p = subprocess.Popen([CHROME, f"--remote-debugging-port={PORT}", "--headless=new", "--no-sandbox", "--disable-gpu",
                      "--window-size=1300,1400", "--user-agent=Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/155.0.0.0 Safari/537.36", "about:blank"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
try:
    for _ in range(60):
        try:
            ws = [t for t in json.load(urllib.request.urlopen(f"http://127.0.0.1:{PORT}/json")) if t["type"] == "page"][0]["webSocketDebuggerUrl"]; break
        except Exception: time.sleep(0.3)
    with connect(ws, max_size=None) as c:
        i = [0]
        def cmd(m, **pr):
            i[0] += 1; c.send(json.dumps({"id": i[0], "method": m, "params": pr}))
            while True:
                r = json.loads(c.recv())
                if r.get("id") == i[0]: return r.get("result", {})
        cmd("Page.navigate", url=URL)
        for n in range(int(sys.argv[3]) if len(sys.argv)>3 else 6):
            time.sleep(20)
            v = cmd("Runtime.evaluate", expression="location.href+' || '+document.body.innerText.slice(0,700).replace(/\\n+/g,' | ')", returnByValue=True)["result"].get("value")
            print(f"t={20*(n+1)}s {v}\n")
finally:
    p.terminate()
