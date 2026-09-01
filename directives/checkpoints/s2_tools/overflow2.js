(()=>{const d=document.documentElement;
// An element inside a deliberate overflow-x container is SUPPOSED to be wider
// than the viewport; that is the design_system.md §5 rule ("grids and tables
// scroll inside their own container"). Flagging it is a false positive, and the
// first run of this probe produced 12 of them per branch page from the project
// table. Only report boxes that escape into the page itself.
function inScroller(el){let e=el.parentElement;
 while(e&&e!==document.body){const ox=getComputedStyle(e).overflowX;
  if(ox==='auto'||ox==='scroll')return true; e=e.parentElement;} return false;}
const out={scrollW:d.scrollWidth,clientW:d.clientWidth,inner:window.innerWidth,offenders:[]};
document.querySelectorAll('body *').forEach(el=>{const r=el.getBoundingClientRect();
 if(r.width>0&&r.right>d.clientWidth+1&&!inScroller(el)){
  out.offenders.push({tag:el.tagName,cls:String(el.className||'').slice(0,70),
   right:Math.round(r.right),w:Math.round(r.width)})}});
out.offenders=out.offenders.slice(0,12);return JSON.stringify(out,null,1)})()
