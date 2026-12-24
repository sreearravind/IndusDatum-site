/* Verify geometry and scroll-linked behavior without a browser or external dependencies. */
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
let scroll=0,reduced=false,nextId=0;
const callbacks=new Map(),listeners={};
function element(top,height,extras={}){
  const classes=new Set();
  return {...extras,style:{},classList:{
    add:x=>classes.add(x),remove:x=>classes.delete(x),
    toggle:(x,enabled)=>enabled?classes.add(x):classes.delete(x),
    contains:x=>classes.has(x)
  },getBoundingClientRect:()=>({top:top-scroll,bottom:top+height-scroll,height,width:640})};
}
const arcPositions=[];
const renderContext={
  save(){},restore(){},setTransform(){},clearRect(){},fillRect(){},beginPath(){},closePath(){},fill(){},stroke(){},setLineDash(){},
  moveTo(x,y){assert(Number.isFinite(x)&&Number.isFinite(y));},
  lineTo(x,y){assert(Number.isFinite(x)&&Number.isFinite(y));},
  arc(x,y,r){assert(Number.isFinite(x)&&Number.isFinite(y)&&r>0);arcPositions.push([x,y,r]);},
  createRadialGradient(){return {addColorStop(){}};}
};
const canvas={width:720,height:540,getContext:()=>renderContext};
const stages=Array.from({length:5},()=>element(500,100));
const figure=element(490,480);
const flow=element(400,780,{
  querySelectorAll:()=>stages,
  querySelector:selector=>selector==='[data-flow-figure]'?figure:canvas
});
const context={
  document:{documentElement:{classList:{add(){}}},readyState:'loading',addEventListener(){},querySelector:()=>flow},
  window:{innerHeight:800,devicePixelRatio:1,addEventListener:(type,cb)=>listeners[type]=cb},
  matchMedia:()=>({get matches(){return reduced},addEventListener:(type,cb)=>listeners[type]=cb}),
  requestAnimationFrame:cb=>{callbacks.set(++nextId,cb);return nextId},
  cancelAnimationFrame:id=>callbacks.delete(id)
};
vm.createContext(context);
vm.runInContext(fs.readFileSync(path.join(__dirname,'../site/assets/js/site.js'),'utf8'),context);
function capture(p){arcPositions.length=0;context.drawFunnel3D(renderContext,720,540,p);assert(arcPositions.length>20);return JSON.stringify(arcPositions);}
assert.notEqual(capture(.1),capture(.5),'Data and core geometry change during scrolling');
assert.notEqual(capture(.5),capture(.95),'Outlet packets move into the decision outputs');
const original=context.drawFunnel3D;
const progress=[];
context.drawFunnel3D=(ctx,w,h,p)=>{progress.push(p);original(ctx,w,h,p);};
const stop=context.initIntelligenceFlow({});
const flush=()=>{for(const [id,cb] of [...callbacks]){callbacks.delete(id);cb();}};
const move=to=>{scroll=to;listeners.scroll();listeners.scroll();assert.equal(callbacks.size,1);flush();};
flush();
assert(figure.classList.contains('is-rendered'));
assert(flow.classList.contains('flow-motion'));
const start=progress.at(-1);
move(350);
assert(progress.at(-1)>start,'Forward scrolling advances particles');
assert.equal(stages.filter(s=>s.classList.contains('is-flow-active')).length,1);
move(1020);
assert(stages.at(-1).classList.contains('is-flow-active'),'Outputs become active');
move(0);
assert.equal(progress.at(-1),start,'Reverse scrolling reverses movement');
listeners.resize();flush();
assert.equal(progress.at(-1),start,'Resize repaints at the current scroll progress');
reduced=true;listeners.change();flush();
assert(!figure.classList.contains('is-rendered'),'Reduced-motion users get static raster fallback');
assert(!flow.classList.contains('flow-motion'));
reduced=false;listeners.change();flush();
assert(figure.classList.contains('is-rendered'));
const count=progress.length;
move(2000);
assert(!flow.classList.contains('flow-motion'));
assert.equal(progress.length,count,'Off-screen animation does not render');
move(0);listeners.scroll();stop();
assert.equal(callbacks.size,0,'Cleanup cancels queued work');
console.log('PASS: projected 3D geometry, scroll progress/reversal, output stage, repaint, static reduced-motion fallback, off-screen cleanup.');
