(()=>{
// Resolve ANY css colour (rgb, oklab, oklch, color()) to rgba via canvas.
const cv=document.createElement('canvas');cv.width=cv.height=1;
const cx=cv.getContext('2d',{willReadFrequently:true});
function rgba(col,under){cx.clearRect(0,0,1,1);cx.fillStyle=under||'#fff';cx.fillRect(0,0,1,1);
 cx.fillStyle=col;cx.fillRect(0,0,1,1);const d=cx.getImageData(0,0,1,1).data;return [d[0],d[1],d[2]];}
function alphaOf(col){cx.clearRect(0,0,1,1);cx.fillStyle=col;cx.fillRect(0,0,1,1);
 return cx.getImageData(0,0,1,1).data[3]/255;}
function lum(r,g,b){const f=[r,g,b].map(v=>{v/=255;return v<=0.03928?v/12.92:Math.pow((v+0.055)/1.055,2.4)});return .2126*f[0]+.7152*f[1]+.0722*f[2];}
function cr(a,b){const la=lum(...a),lb=lum(...b);const hi=Math.max(la,lb),lo=Math.min(la,lb);return (hi+.05)/(lo+.05);}
function bgOf(el){let e=el;while(e&&e!==document.documentElement){const s=getComputedStyle(e);
 if(s.backgroundImage!=='none')return null;
 if(alphaOf(s.backgroundColor)>0.999)return rgba(s.backgroundColor);
 e=e.parentElement;}return [255,255,255];}
const out=[];
document.querySelectorAll('body *').forEach(el=>{
 const hasText=[...el.childNodes].some(n=>n.nodeType===3&&n.textContent.trim().length>1);
 if(!hasText)return;
 const r=el.getBoundingClientRect(); if(r.width<1||r.height<1)return;
 const s=getComputedStyle(el); if(s.visibility==='hidden'||s.display==='none'||+s.opacity===0)return;
 const bg=bgOf(el); if(!bg)return;
 const bgHex='rgb('+bg.join(',')+')';
 const fg=rgba(s.color,bgHex);            // composites the text alpha onto its real bg
 const fs=parseFloat(s.fontSize), fw=parseInt(s.fontWeight)||400;
 const large = fs>=24 || (fs>=18.66 && fw>=700);
 const need = large?3:4.5, ratio=cr(fg,bg);
 if(ratio<need) out.push({cls:String(el.className||'').slice(0,48),
   txt:el.textContent.trim().slice(0,30),fs:fs+'/'+fw,ratio:+ratio.toFixed(2),need,
   fg:fg.join(','),bg:bg.join(',')});
});
return JSON.stringify({failures:out.length,detail:out.slice(0,20)},null,1);})()
