/* Celestial Observatory (U2 converged spec 12 Dec): 42 ESTABLISHED stars, 5 constellations, altitudes Cosmos->Constellation->Star Focus(sheet). Precomputed coords (#data-obs); cyan glow = ESTABLISHED only (R45). */
(function(){
"use strict";
var isl=document.getElementById("data-obs"),cv=document.getElementById("obs-canvas");
if(!isl||!cv)return;
var raw;try{raw=JSON.parse(isl.textContent);}catch(e){return;}
var T={};if(typeof PROOFS!=="undefined")PROOFS.forEach(function(p){T[p.id]=p.title.split(" — ")[0];});
var C=raw.c.map(function(c){return{n:c[0],x:c[1],y:c[2]};});
var S=raw.s.map(function(a){return{id:a[0],c:a[1],x:a[2],y:a[3],rx:a[4],ry:a[5],r:a[6],g:a[7],lm:a[8],d:a[9],reach:a[10],t:(T[a[0]]||a[0])};});
var BG=[];for(var i=0;i<60;i++)BG.push([((i*37)%97)/97,((i*53)%89)/89]);
var mir=document.querySelector(".obs-mirror");
if(mir)S.forEach(function(s){var b=document.createElement("button");b.className="obs-mirror-btn";b.setAttribute("data-obs-proof",s.id);b.textContent=(T[s.id]||s.id)+" — "+C[s.c].n+", depth "+s.d+", reach "+s.reach;mir.appendChild(b);});
var ctx=cv.getContext("2d"),alt=0,focus=null,sh=0;
var _mq=window.matchMedia&&window.matchMedia("(prefers-reduced-motion: reduce)");var red=typeof window.__mnReduced!=="undefined"?window.__mnReduced:(_mq&&_mq.matches);if(_mq){var _rm=function(e){red=window.__mnReduced=e.matches;};if(_mq.addEventListener)_mq.addEventListener("change",_rm);else if(_mq.addListener)_mq.addListener(_rm);}
var _tc={};function tok(n){if(!_tc[n])_tc[n]=getComputedStyle(document.documentElement).getPropertyValue(n).trim();return _tc[n];}
function xy(s,W,H){return alt===1&&focus===s.c?[s.rx*W,s.ry*H]:[s.x*W,s.y*H];}
var E=raw.e||[];
function draw(){
var r=cv.getBoundingClientRect(),dpr=Math.min(window.devicePixelRatio||1,2);
cv.width=Math.max(300,r.width*dpr);cv.height=Math.max(200,r.height*dpr);
var W=cv.width,H=cv.height,dark=document.documentElement.getAttribute("data-theme")!=="light";
var grad=ctx.createRadialGradient(W/2,H*0.42,10,W/2,H*0.42,Math.max(W,H)*0.75);
grad.addColorStop(0,tok("--sky-b"));grad.addColorStop(1,tok("--sky-a"));
ctx.fillStyle=grad;ctx.fillRect(0,0,W,H);
/* topographic contour texture (seeded sine bands) */
ctx.strokeStyle=tok("--contour");ctx.lineWidth=1*dpr;
for(var band=0;band<7;band++){ctx.globalAlpha=dark?0.13:0.20;ctx.beginPath();
for(var x=0;x<=W;x+=14*dpr){var y=H*(0.10+band*0.13)+Math.sin(x/(150*dpr)+band*1.7)*16*dpr+Math.sin(x/(47*dpr)+band)*5*dpr;
if(x===0)ctx.moveTo(x,y);else ctx.lineTo(x,y);}ctx.stroke();}
ctx.globalAlpha=1;
/* fine dotted grid */
ctx.fillStyle=tok("--grid-dot");ctx.globalAlpha=dark?0.11:0.16;
for(var gx=10*dpr;gx<W;gx+=20*dpr)for(var gy=10*dpr;gy<H;gy+=20*dpr)ctx.fillRect(gx,gy,1.2*dpr,1.2*dpr);
ctx.globalAlpha=1;
var ink=tok("--ink"),dim=tok("--ink-dim");
/* curved filaments: real dependency edges only */
E.forEach(function(e){
var a=S[e[0]],b=S[e[1]];if(!a||!b)return;
if(alt===1&&(a.c!==focus||b.c!==focus))return;
var pa=xy(a,W,H),pb=xy(b,W,H);
var mx=(pa[0]+pb[0])/2,my=(pa[1]+pb[1])/2;
var dx=pb[0]-pa[0],dy=pb[1]-pa[1];
var cx=mx-dy*0.18,cy=my+dx*0.18;
var lmEdge=a.lm||b.lm,chal=a.g==="challenge"||b.g==="challenge";
ctx.beginPath();ctx.moveTo(pa[0],pa[1]);ctx.quadraticCurveTo(cx,cy,pb[0],pb[1]);
if(chal){ctx.strokeStyle=tok("--challenge");ctx.setLineDash([4*dpr,4*dpr]);ctx.globalAlpha=0.7;}
else if(lmEdge){var g=ctx.createLinearGradient(pa[0],pa[1],pb[0],pb[1]);
g.addColorStop(0,tok(a.lm?"--lm-halo":"--filament"));g.addColorStop(1,tok(b.lm?"--lm-halo":"--filament"));
ctx.strokeStyle=g;ctx.setLineDash([]);ctx.globalAlpha=0.55;}
else{ctx.strokeStyle=tok("--filament");ctx.setLineDash([]);ctx.globalAlpha=dark?0.24:0.30;}
ctx.lineWidth=(lmEdge?1.4:1)*dpr;ctx.stroke();ctx.setLineDash([]);ctx.globalAlpha=1;
});
sh=red?0:(sh+0.02)%6.283;
var LBL=[];
S.forEach(function(s){
if(alt===1&&s.c!==focus)return;
var p=xy(s,W,H),rad=Math.max(s.r*dpr*(W/900),2.2*dpr);
if(s.lm)rad*=1.35;
var tw=red?1:0.88+0.12*Math.sin(sh+s.x*40);
var halo=s.g==="challenge"?tok("--challenge"):s.lm?tok("--lm-halo"):tok("--node-halo");
var core=s.g==="challenge"?tok("--challenge-deep"):s.lm?tok("--lm-core"):tok("--node-core");
var glow=ctx.createRadialGradient(p[0],p[1],0,p[0],p[1],rad*4.2);
glow.addColorStop(0,halo);glow.addColorStop(1,"transparent");
ctx.globalCompositeOperation=dark?"screen":"source-over";
ctx.globalAlpha=(s.lm?0.55:0.38)*tw;ctx.fillStyle=glow;
ctx.beginPath();ctx.arc(p[0],p[1],rad*4.2,0,6.283);ctx.fill();
ctx.globalCompositeOperation="source-over";ctx.globalAlpha=tw;
ctx.fillStyle=core;
if(s.g==="challenge"){ctx.beginPath();ctx.moveTo(p[0],p[1]-rad*1.5);ctx.lineTo(p[0]+rad*1.5,p[1]);ctx.lineTo(p[0],p[1]+rad*1.5);ctx.lineTo(p[0]-rad*1.5,p[1]);ctx.closePath();ctx.strokeStyle=core;ctx.lineWidth=1.6*dpr;ctx.stroke();
ctx.setLineDash([3*dpr,3*dpr]);ctx.beginPath();ctx.arc(p[0],p[1],rad*2.4,0,6.283);ctx.stroke();ctx.setLineDash([]);}
else{ctx.beginPath();ctx.arc(p[0],p[1],rad,0,6.283);ctx.fill();
if(s.lm){ctx.strokeStyle=tok("--lm-halo");ctx.lineWidth=1.2*dpr;ctx.globalAlpha=0.8*tw;
ctx.beginPath();ctx.moveTo(p[0]-rad*2.1,p[1]);ctx.lineTo(p[0]-rad*1.3,p[1]);ctx.moveTo(p[0]+rad*1.3,p[1]);ctx.lineTo(p[0]+rad*2.1,p[1]);
ctx.moveTo(p[0],p[1]-rad*2.1);ctx.lineTo(p[0],p[1]-rad*1.3);ctx.moveTo(p[0],p[1]+rad*1.3);ctx.lineTo(p[0],p[1]+rad*2.1);ctx.stroke();}}
ctx.globalAlpha=1;
if((alt===0&&s.lm)||alt===1)LBL.push({t:s.t,x:p[0],y:p[1]-rad-6*dpr,fs:11*dpr,col:ink,b:0});
});
if(alt===0)C.forEach(function(c){LBL.push({t:c.n.toUpperCase(),x:c.x*W,y:c.y*H,fs:12*dpr,col:dim,b:1});});
/* label fit (live-check fix 13 Dec): shrink-to-fit, clamp
 * inside canvas, nudge vertically off collisions — no
 * label may clip the edge or overprint another. */
var placed=[];
LBL.forEach(function(L){
ctx.font=(L.b?"600 ":"")+L.fs+"px sans-serif";
var w=ctx.measureText(L.t).width;
if(w>W-8*dpr){L.fs=Math.max(8*dpr,L.fs*(W-8*dpr)/w);
ctx.font=(L.b?"600 ":"")+L.fs+"px sans-serif";
w=ctx.measureText(L.t).width;}
var x=Math.min(Math.max(L.x,w/2+4*dpr),W-w/2-4*dpr),y=L.y;
for(var k=0;k<6;k++){
var hit=placed.some(function(q){return Math.abs(q.x-x)<(q.w+w)/2+2*dpr&&Math.abs(q.y-y)<13*dpr;});
if(!hit)break;
y=L.y+(k%2===0?1:-1)*Math.ceil((k+1)/2)*14*dpr;
y=Math.min(Math.max(y,12*dpr),H-4*dpr);}
placed.push({x:x,y:y,w:w});
ctx.fillStyle=L.col;ctx.textAlign="center";ctx.fillText(L.t,x,y);
});
}
function setAlt(a,c){
alt=a;focus=(c===undefined||c===null)?null:c;
var cr=document.getElementById("obs-crumb");
if(cr)cr.textContent=a===0?"Cosmos — all 42 proven":C[c].n+" — foundations low, summits high";
document.querySelectorAll("[data-obs-chip]").forEach(function(b){b.setAttribute("aria-pressed",String(a===1&&+b.getAttribute("data-obs-chip")===c));});
draw();
}
cv.addEventListener("click",function(ev){
var r=cv.getBoundingClientRect(),dpr=Math.min(window.devicePixelRatio||1,2);
var px=(ev.clientX-r.left)*dpr,py=(ev.clientY-r.top)*dpr,best=null,bd=1e9;
S.forEach(function(s){
if(alt===1&&s.c!==focus)return;
var p=xy(s,cv.width,cv.height),d=Math.hypot(px-p[0],py-p[1]);
if(d<=Math.max(22*dpr,s.r*dpr*(cv.width/900))&&d<bd){bd=d;best=s;}
});
if(best&&typeof openDetail==="function")openDetail(best.id,"universe");
});
document.querySelectorAll("[data-obs-chip]").forEach(function(b){b.addEventListener("click",function(){var c=+b.getAttribute("data-obs-chip");if(alt===1&&focus===c)setAlt(0);else setAlt(1,c);});});
var bk=document.getElementById("obs-back");if(bk)bk.addEventListener("click",function(){setAlt(0);});
var dk=document.getElementById("obs-dock"),db=document.getElementById("obs-dock-toggle");
if(dk&&db)db.addEventListener("click",function(){db.setAttribute("aria-expanded",String(dk.classList.toggle("open")));});
document.querySelectorAll("[data-obs-proof]").forEach(function(b){b.addEventListener("click",function(){if(typeof openDetail==="function")openDetail(b.getAttribute("data-obs-proof"),"universe");});});
window.addEventListener("resize",draw);
draw();
window.MathnetObs={setAlt:setAlt,draw:draw};
})();
