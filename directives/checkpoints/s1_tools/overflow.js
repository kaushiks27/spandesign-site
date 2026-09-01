(()=>{const d=document.documentElement;
const out={scrollW:d.scrollWidth,clientW:d.clientWidth,inner:window.innerWidth,offenders:[]};
document.querySelectorAll('body *').forEach(el=>{const r=el.getBoundingClientRect();
 if(r.width>0&&(r.right>d.clientWidth+1)){out.offenders.push({tag:el.tagName,cls:String(el.className||'').slice(0,70),right:Math.round(r.right),w:Math.round(r.width)})}});
out.offenders=out.offenders.slice(0,12);return JSON.stringify(out,null,1)})()
