import sys,json,subprocess,time,urllib.request,base64
from websockets.sync.client import connect
CH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
url,W,H=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
mode=sys.argv[4]           # "probe" or "shot"
arg=sys.argv[5]            # js file, or output png
p=subprocess.Popen([CH,"--headless","--disable-gpu","--remote-debugging-port=9334",
  "--hide-scrollbars",url],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
ws=None
for _ in range(40):
    try:
        d=json.load(urllib.request.urlopen("http://127.0.0.1:9334/json"))
        ws=[t["webSocketDebuggerUrl"] for t in d if t["type"]=="page"][0]; break
    except Exception: time.sleep(0.5)
def call(c,i,method,params=None):
    c.send(json.dumps({"id":i,"method":method,"params":params or {}}))
    while True:
        m=json.loads(c.recv())
        if m.get("id")==i: return m.get("result",{})
try:
    with connect(ws,max_size=80_000_000) as c:
        call(c,1,"Emulation.setDeviceMetricsOverride",
             {"width":W,"height":H,"deviceScaleFactor":2,"mobile":W<600})
        call(c,2,"Page.navigate",{"url":url}); time.sleep(4)
        if mode=="probe":
            r=call(c,3,"Runtime.evaluate",{"expression":open(arg).read(),"returnByValue":True})
            print(r["result"].get("value"))
        else:
            r=call(c,3,"Page.captureScreenshot",{"format":"png","captureBeyondViewport":True})
            open(arg,"wb").write(base64.b64decode(r["data"]))
            print("saved",arg)
finally:
    p.terminate()
