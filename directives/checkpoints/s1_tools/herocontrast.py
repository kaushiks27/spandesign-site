import sys,json,subprocess,time,urllib.request,base64,io
from websockets.sync.client import connect
from PIL import Image
CH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
url,W,H=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
p=subprocess.Popen([CH,"--headless","--disable-gpu","--remote-debugging-port=9336","--hide-scrollbars",url],
  stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
ws=None
for _ in range(40):
    try:
        d=json.load(urllib.request.urlopen("http://127.0.0.1:9336/json"))
        ws=[t["webSocketDebuggerUrl"] for t in d if t["type"]=="page"][0]; break
    except Exception: time.sleep(0.5)
def call(c,i,m,p2=None):
    c.send(json.dumps({"id":i,"method":m,"params":p2 or {}}))
    while True:
        r=json.loads(c.recv())
        if r.get("id")==i: return r.get("result",{})
def lum(rgb):
    c=[x/255 for x in rgb]; c=[x/12.92 if x<=0.03928 else ((x+0.055)/1.055)**2.4 for x in c]
    return 0.2126*c[0]+0.7152*c[1]+0.0722*c[2]
def cr(a,b):
    la,lb=lum(a),lum(b); hi,lo=max(la,lb),min(la,lb); return (hi+0.05)/(lo+0.05)
SEL={"eyebrow":"section p.uppercase","h1":"h1","subline":"h1 + p","caption":"section p:last-of-type"}
try:
    with connect(ws,max_size=80_000_000) as c:
        call(c,1,"Emulation.setDeviceMetricsOverride",{"width":W,"height":H,"deviceScaleFactor":1,"mobile":W<600})
        call(c,2,"Page.navigate",{"url":url}); time.sleep(4)
        r=call(c,3,"Runtime.evaluate",{"expression":
          "JSON.stringify(Object.fromEntries(Object.entries("+json.dumps(SEL)+").map(([k,s])=>{const e=document.querySelector(s);"
          "if(!e)return [k,null];const b=e.getBoundingClientRect();const cs=getComputedStyle(e);return [k,{x:Math.round(b.x),y:Math.round(b.y),w:Math.round(b.width),h:Math.round(b.height),fs:cs.fontSize,fw:cs.fontWeight,color:cs.color}]})))",
          "returnByValue":True})
        boxes=json.loads(r["result"]["value"])
        # hide all hero text so we can sample the background it sits on
        call(c,4,"Runtime.evaluate",{"expression":
          "document.querySelectorAll('section h1, section p, section a').forEach(e=>e.style.visibility='hidden')"})
        time.sleep(1)
        s=call(c,5,"Page.captureScreenshot",{"format":"png"})
        im=Image.open(io.BytesIO(base64.b64decode(s["data"]))).convert("RGB")
        print(f"{'element':10}{'font':14}{'text colour':24}{'bg sampled':16}{'ratio':>10}  verdict")
        for k,b in boxes.items():
            if not b: print(f"{k:10} NOT FOUND"); continue
            xs=range(max(0,b['x']+2),min(im.width,b['x']+b['w']-2),max(1,b['w']//12))
            ys=range(max(0,b['y']+2),min(im.height,b['y']+b['h']-2),max(1,b['h']//5))
            px=[im.getpixel((x,y)) for x in xs for y in ys]
            if not px: continue
            worst=max(px,key=lambda q:lum(q))     # lightest background = worst for white text
            m=__import__('re').findall(r'[\d.]+', b['color'])
            fg=[float(x) for x in m[:3]]; a=float(m[3]) if len(m)>3 else 1.0
            fg=[a*fg[i]+(1-a)*worst[i] for i in range(3)]   # composite text alpha onto its real bg
            ratio=cr(tuple(fg),worst)
            fs=float(b['fs'].replace('px','')); large = fs>=24 or (fs>=18.66 and int(b['fw'])>=700)
            need=3.0 if large else 4.5
            ok="PASS" if ratio>=need else f"FAIL (needs {need})"
            print(f"{k:10}{b['fs']+'/'+b['fw']:14}{b['color'][:22]:24}{str(worst):16}{ratio:9.2f}:1  {ok}")
finally: p.terminate()
