/* Verify the scroll-linked motion logic without a browser or external dependencies. */
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
let scroll = 0, reduced = false, nextId = 0;
const callbacks = new Map(), listeners = {};
function element(top, height, extras = {}) {
  const classes = new Set();
  return {
    ...extras, style: {}, classList: {
      add: x => classes.add(x), remove: x => classes.delete(x),
      toggle: (x, enabled) => enabled ? classes.add(x) : classes.delete(x),
      contains: x => classes.has(x)
    },
    getBoundingClientRect: () => ({top:top-scroll, bottom:top+height-scroll, height})
  };
}
const stages = [element(400,130),element(620,130),element(780,190),element(1000,130),element(1180,210)];
const feed = element(530,90);
const packets = [8.33,25,41.67,58.33,75,91.67].map(origin=>element(0,7,{dataset:{origin:String(origin)}}));
const joints = [element(750,30),element(970,30),element(1130,50)].map(joint=>({...joint,querySelector:()=>joint.packet||(joint.packet=element(0,7))}));
const flow = element(380,1090,{
  querySelectorAll: selector => ({
    '[data-flow-stage]':stages,'.flow-packet':packets,'.flow-throat, .flow-outlet':joints
  })[selector],
  querySelector: ()=>feed
});
const context = {
  document: {documentElement:{classList:{add(){}}},readyState:'loading',addEventListener(){},querySelector:()=>flow},
  window: {innerHeight:800,addEventListener:(type,cb)=>listeners[type]=cb},
  matchMedia:()=>({get matches(){return reduced},addEventListener:(type,cb)=>listeners[type]=cb}),
  requestAnimationFrame: cb=>{callbacks.set(++nextId,cb);return nextId},
  cancelAnimationFrame: id=>callbacks.delete(id)
};
vm.createContext(context);
vm.runInContext(fs.readFileSync(path.join(__dirname,'../site/assets/js/site.js'),'utf8'),context);
const stop=context.initIntelligenceFlow({});
const flush=()=>{for(const [id,cb] of [...callbacks]){callbacks.delete(id);cb()}};
const move=to=>{scroll=to;listeners.scroll();listeners.scroll();assert.equal(callbacks.size,1);flush()};
flush();
assert(flow.classList.contains('flow-motion'));
assert(stages[0].classList.contains('is-flow-active'));
const start=parseFloat(packets[0].style.top);
move(350);
assert(parseFloat(packets[0].style.top)>start,'Packets move downward');
assert(parseFloat(packets[0].style.left)>8.33,'Packets converge from source to funnel centre');
assert.equal(stages.filter(s=>s.classList.contains('is-flow-active')).length,1);
move(850);
assert(stages.at(-1).classList.contains('is-flow-active'),'Outputs become active');
move(0);
assert.equal(parseFloat(packets[0].style.top),start,'Reverse scroll reverses motion');
reduced=true;listeners.change();flush();
assert(!flow.classList.contains('flow-motion'),'Reduced motion removes animation');
assert(stages.every(s=>!s.classList.contains('is-flow-active')));
reduced=false;listeners.change();flush();
assert(flow.classList.contains('flow-motion'));
move(2000);
assert(!flow.classList.contains('flow-motion'),'Off-screen animation stops');
move(0);
listeners.scroll();
stop();
assert.equal(callbacks.size,0,'Cleanup cancels queued work');
console.log('PASS: scroll-linked movement, convergence, stage focus, reverse scroll, reduced motion, off-screen cleanup.');
