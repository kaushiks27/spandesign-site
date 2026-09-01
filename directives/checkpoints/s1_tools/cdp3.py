import sys,json,subprocess,time,urllib.request,base64
from websockets.sync.client import connect
CH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
url,W,H,sel,out=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4],sys.argv[5]
p=subprocess.Popen([CH,"--headless","--disable-gpu","--remote-debugging-port=9335","--hide-scrollbars",url],
  stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
ws=None
for _ in range(40):
    try:
        d=json.load(urllib.request.urlopen("http://127.0.0.1:9335/json"))
        ws=[t["webSocketDebuggerUrl"] for t in d if t["type"]=="page"][0]; break
    except Exception: time.sleep(0.5)
def call(c,i,m,p2=None):
    c.send(json.dumps({"id":i,"method":m,"params":p2 or {}}))
    while True:
        r=json.loads(c.recv())
        if r.get("id")==i: return r.get("result",{})
try:
    with connect(ws,max_size=80_000_000) as c:
        call(c,1,"Emulation.setDeviceMetricsOverride",{"width":W,"height":H,"deviceScaleFactor":2,"mobile":W<600})
        call(c,2,"Page.navigate",{"url":url}); time.sleep(4)
        call(c,3,"Runtime.evaluate",{"expression":f"document.querySelector('{sel}').scrollIntoView({{block:'start'}})"})
        time.sleep(3)
        # report whether images in view actually decoded
        r=call(c,4,"Runtime.evaluate",{"expression":
          "JSON.stringify([...document.querySelectorAll('img')].map(i=>({src:i.currentSrc.split('?')[0].slice(-40),done:i.complete,w:i.naturalWidth})))",
          "returnByValue":True})
        print(r["result"].get("value"))
        s=call(c,5,"Page.captureScreenshot",{"format":"png"})
        open(out,"wb").write(base64.b64decode(s["data"])); print("saved",out)
finally: p.terminate()
