/* Progressive navigation, subtle scroll entrances, and direct email copying. */
document.documentElement.classList.add('js-enabled');
let siteController;
let sectionObserver;
let stopIntelligenceFlow;
function initSite() {
  siteController?.abort();
  sectionObserver?.disconnect();
  stopIntelligenceFlow?.();
  siteController = new AbortController();
  const listenerOptions = {signal:siteController.signal};
  const nav = document.querySelector('.main-nav');
  const menu = document.querySelector('.menu-toggle');
  const drop = document.querySelector('.drop-toggle');
  const platform = document.querySelector('.nav-platform');
  const closeMenu = () => { nav?.classList.remove('is-open'); menu?.setAttribute('aria-expanded','false'); };
  const closeDrop = () => { platform?.classList.remove('is-open'); drop?.setAttribute('aria-expanded','false'); };
  menu?.addEventListener('click', () => {
    const open = nav.classList.toggle('is-open'); menu.setAttribute('aria-expanded',String(open));
  }, listenerOptions);
  drop?.addEventListener('click', () => {
    const open = platform.classList.toggle('is-open'); drop.setAttribute('aria-expanded',String(open));
  }, listenerOptions);
  nav?.addEventListener('click', e => { if(e.target.closest('a')) { closeMenu(); closeDrop(); } }, listenerOptions);
  document.addEventListener('keydown', e => { if(e.key==='Escape') {
    if(platform?.classList.contains('is-open')){closeDrop();drop?.focus();}
    else if(nav?.classList.contains('is-open')){closeMenu();menu?.focus();}
  } }, listenerOptions);
  document.addEventListener('click', e => { if(!platform?.contains(e.target)) closeDrop(); if(!nav?.contains(e.target)&&!menu?.contains(e.target)) closeMenu(); }, listenerOptions);
  // Only animate when a section is about to enter; content is always visible without JS.
  if('IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
    sectionObserver = new IntersectionObserver(entries => entries.forEach(e => {
      if(e.isIntersecting) {e.target.classList.add('is-visible');sectionObserver.unobserve(e.target);}
    }),{threshold:.08});
    document.querySelectorAll('.section').forEach(el => sectionObserver.observe(el));
  }
  stopIntelligenceFlow = initIntelligenceFlow(listenerOptions);
  document.querySelectorAll('[data-copy]').forEach(button => button.addEventListener('click', async () => {
    const status = document.querySelector('.copy-status');
    try {
      await navigator.clipboard.writeText(button.dataset.copy);
      if(status) status.textContent='Email address copied.';
    } catch {
      if(status) status.textContent='Please select the displayed email address and copy it manually.';
    }
  }, listenerOptions));
}
// Actual 3D geometry projected to a lightweight, depth-layered Canvas scene.
// All values are illustrative geometry, not live industrial data.
function drawFunnel3D(ctx, width, height, progress = .52) {
  const W = 720, H = 540, tau = Math.PI * 2, n = 64;
  const clamp = t => Math.max(0, Math.min(1, t));
  const lerp = (a,b,t) => a+(b-a)*t;
  const tilt = 0.32, cos = Math.cos(tilt), sin = Math.sin(tilt);
  const scale = 72, focal = 16;
  const project = ([x,y,z]) => {
    const v = y*cos+z*sin, d = z*cos-y*sin, f = focal/(focal-d);
    return [W/2+x*scale*f, H/2+v*scale*f, d];
  };
  const polar = (r,y,a) => [r*Math.cos(a),y,r*Math.sin(a)];
  const ring = (r,y,steps=n,start=0,end=tau) =>
    Array.from({length:steps+1},(_,i)=>polar(r,y,lerp(start,end,i/steps)));
  function outline(points, color, width=1, closed=false) {
    ctx.beginPath();
    points.forEach((p,i)=>{const [x,y]=project(p);i?ctx.lineTo(x,y):ctx.moveTo(x,y);});
    if(closed) ctx.closePath();
    if(color){ctx.strokeStyle=color;ctx.lineWidth=width;ctx.stroke();}
  }
  function polygon(points, fill, stroke, width=1) {
    outline(points,null,1,true);
    ctx.fillStyle=fill;ctx.fill();
    if(stroke){ctx.strokeStyle=stroke;ctx.lineWidth=width;ctx.stroke();}
  }
  function dot(p,r,color,halo=0) {
    const [x,y]=project(p);
    if(halo) {
      const glow=ctx.createRadialGradient(x,y,0,x,y,r+halo);
      glow.addColorStop(0,'rgba(113,235,219,.42)');glow.addColorStop(1,'rgba(23,166,157,0)');
      ctx.beginPath();ctx.arc(x,y,r+halo,0,tau);ctx.fillStyle=glow;ctx.fill();
    }
    ctx.beginPath();ctx.arc(x,y,r,0,tau);ctx.fillStyle=color;ctx.fill();
  }
  function sample(path,t) {
    const value=clamp(t)*(path.length-1);
    const i=Math.min(path.length-2,Math.floor(value)), u=value-i;
    const a=path[Math.max(0,i-1)],b=path[i],c=path[i+1],d=path[Math.min(path.length-1,i+2)];
    // A Catmull-Rom spline keeps the projected streams rounded instead of sharply kinked.
    const spline=k=>{
      const v=.5*((2*b[k])+(-a[k]+c[k])*u+(2*a[k]-5*b[k]+4*c[k]-d[k])*u*u+(-a[k]+3*b[k]-3*c[k]+d[k])*u*u*u);
      return Math.max(Math.min(b[k],c[k]),Math.min(Math.max(b[k],c[k]),v));
    };
    return [spline(0),spline(1),spline(2)];
  }
  function curve(path,color,width=1) {
    outline(Array.from({length:73},(_,i)=>sample(path,i/72)),color,width);
  }
  // Group the back and front of each real circular frustum (not flat trapezoids).
  const shells = [
    {a:[2.57,-2.28], b:[2.05,-1.22], type:'glass'},
    {a:[2.05,-1.22], b:[1.02,1.02], type:'glass'},
    {a:[1.02,1.02], b:[.36,1.78], type:'metal'},
    {a:[.36,1.78], b:[.28,2.38], type:'metal'}
  ];
  function shellFaces(front) {
    for (const {a,b,type} of shells) {
      for(let i=0;i<n;i++){
        const p=i*tau/n, q=(i+1)*tau/n, angle=(p+q)/2, near=Math.sin(angle)>0;
        if(near!==front) continue;
        const light=.5+.5*Math.cos(angle+1.2);
        let color;
        if(type==='glass'){
          color=front?`rgba(${Math.round(42+57*light)},${Math.round(105+59*light)},${Math.round(140+47*light)},${.10+.11*light})`
            :`rgba(${Math.round(15+25*light)},${Math.round(48+38*light)},${Math.round(68+47*light)},.40)`;
        }else{
          color=front?`rgba(${Math.round(35+91*light)},${Math.round(65+73*light)},${Math.round(87+72*light)},.92)`:
            'rgba(19,46,62,.88)';
        }
        polygon([polar(a[0],a[1],p),polar(a[0],a[1],q),polar(b[0],b[1],q),polar(b[0],b[1],p)],color);
        if(type==='glass' && i%8===0)
          outline([polar(a[0],a[1],p),polar(b[0],b[1],p)],front?'rgba(151,204,216,.26)':'rgba(82,136,159,.18)',.8);
      }
    }
  }
  function band(r,y,thick=.08,inner=.045,bright=false) {
    // An annular metal rim: outer wall plus a hole in the top face.
    for(let i=0;i<n;i++){
      const a=i*tau/n,b=(i+1)*tau/n;
      if(Math.sin((a+b)/2)<0)continue;
      const l=.5+.5*Math.cos((a+b)/2+1.1);
      polygon([polar(r,y,a),polar(r,y,b),polar(r,y+thick,b),polar(r,y+thick,a)],
        `rgb(${Math.round(45+85*l)},${Math.round(79+78*l)},${Math.round(99+73*l)})`);
    }
    const outer=ring(r,y),inside=ring(Math.max(.02,r-inner),y).reverse();
    ctx.beginPath();
    for(const p of [outer,inside]){
      p.forEach((v,i)=>{const [x,Y]=project(v);i?ctx.lineTo(x,Y):ctx.moveTo(x,Y);});
      ctx.closePath();
    }
    ctx.fillStyle=bright?'#6babbb':'#52798c';ctx.fill('evenodd');
    outline(outer,bright?'#b5d8df':'#6f98aa',bright?1.5:1.05);
    outline(ring(Math.max(.02,r-inner),y),'rgba(145,211,210,.5)',.65);
  }
  // Model represented as a small, three-dimensional stack of computational plates.
  function computePlate(y,r,turn,active) {
    const top=ring(r,y,6,turn,turn+tau).slice(0,6);
    const bot=ring(r,y+.17,6,turn,turn+tau).slice(0,6);
    const faces=[];
    for(let i=0;i<6;i++){
      const j=(i+1)%6;
      const poly=[top[i],top[j],bot[j],bot[i]];
      faces.push({poly,d:poly.reduce((s,p)=>s+project(p)[2],0)/4});
    }
    faces.sort((a,b)=>a.d-b.d);
    faces.forEach(({poly,d})=>polygon(poly,d>.05?'#225763':'#163b4d','#4b8591',.9));
    polygon(top,active?'#285f69':'#214855',active?'#a8eee6':'#77b4b8',1.35);
    outline(ring(r*.60,y-.005,6,turn,turn+tau),'rgba(135,225,214,.65)',1.15,true);
    top.forEach(p=>dot(p,active?2.8:2,'#96e8dd',active?4:0));
    const mid=top.map(([x,yy,z])=>[x*.6,yy-.01,z*.6]);
    mid.forEach(p=>outline([p,[0,y-.01,0]],'rgba(130,217,207,.55)',.9));
    dot([0,y-.02,0],3.5,'#c9fff7',active?10:4);
  }
  const colors=['#7edbd7','#80bacd','#68d6bc','#86c3da','#6dc1d0','#a4e8d9'];
  const paths=Array.from({length:6},(_,i)=>{
    const x=(i-2.5)*1.24,z=[-.26,.65,-1.0,-1.0,.65,-.26][i];
    return [[x,-3.50,0],[x*.76,-2.85,z*.18],[x*.53,-2.25,z],
      [x*.37,-1.48,z*.68],[x*.23,-.82,z*.42],[x*.19,.10,z*.31],
      [x*.12,.94,z*.19],[x*.055,1.76,z*.055],[0,2.38,0],[0,2.74,0]];
  });
  const outPaths=Array.from({length:4},(_,i)=>[[0,2.38,0],[0,2.78,0],[(i-1.5)*.62,3.07,.03],[(i-1.5)*1.0,3.48,0]]);
  const p=clamp(progress);
  ctx.save();ctx.setTransform(width/W,0,0,height/H,0,0);
  ctx.clearRect(0,0,W,H);ctx.fillStyle='#102236';ctx.fillRect(0,0,W,H);
  // Faint central reference and a restrained teal light behind the glass.
  const light=ctx.createRadialGradient(W/2,270,15,W/2,270,205);
  light.addColorStop(0,'rgba(23,166,157,.13)');light.addColorStop(1,'rgba(23,166,157,0)');
  ctx.fillStyle=light;ctx.fillRect(0,0,W,H);
  ctx.setLineDash([4,7]);
  outline([[0,-3.55,0],[0,3.5,0]],'rgba(103,154,172,.19)',.8);
  ctx.setLineDash([]);
  shellFaces(false);
  for (let i=0;i<paths.length;i++){
    curve(paths[i], 'rgba(89,185,188,.34)',1.05);
    const t=clamp(p*1.45-i*.046-.06);
    dot(sample(paths[i],t),3.2,colors[i],6);
    if(t>.13)dot(sample(paths[i],clamp(t-.13)),1.8,colors[i],2);
  }
  // Structural seams and the internal compute stack, lightly rotating with scrolling.
  outline(ring(2.05,-1.22),'rgba(97,171,192,.65)',1.1);
  outline(ring(1.02,1.02),'rgba(97,171,192,.65)',1.1);
  const phase=.23+p*.52;
  for(let i=2;i>=0;i--)computePlate(-.87+i*.44,.82-i*.055,phase+i*.10,p>.24&&p<.76);
  shellFaces(true);
  // Polished collars make the chamber's actual circular depth legible.
  band(2.62,-2.28,.11,.075,true);
  band(2.09,-1.22,.055,.035,false);
  band(1.06,1.02,.065,.035,false);
  band(.40,1.78,.075,.05,false);
  band(.30,2.36,.08,.045,true);
  outline([[0,2.39,0],[0,2.82,0]],'#62c9c2',2);
  for(const out of outPaths)curve(out,'rgba(101,216,203,.70)',1.35);
  outPaths.forEach((out,i)=>{
    const t=clamp((p-.67)*3.5-i*.07);
    if(t>0)dot(sample(out,t),3.1,'#aefff1',5);
    dot(out.at(-1),2.6,'#81ddd2',0);
  });
  ctx.restore();
}

// Scroll is the sole animation clock. Static fallback stays visible on failure or reduced motion.
function initIntelligenceFlow(listenerOptions) {
  const flow=document.querySelector('[data-intelligence-flow]');
  if(!flow)return;
  const figure=flow.querySelector('[data-flow-figure]'),canvas=flow.querySelector('.flow-canvas');
  if(!figure||!canvas)return;
  const ctx=canvas.getContext('2d');
  if(!ctx)return;
  const reduced=matchMedia('(prefers-reduced-motion: reduce)');
  const stages=[...flow.querySelectorAll('[data-flow-stage]')];
  const clamp=t=>Math.max(0,Math.min(1,t));
  let frame=0,lastProgress=-1,lastW=0,lastH=0;
  function update(){
    frame=0;
    const rect=flow.getBoundingClientRect(),viewport=window.innerHeight;
    if(reduced.matches||rect.bottom<0||rect.top>viewport){
      flow.classList.remove('flow-motion');
      stages.forEach(s=>s.classList.remove('is-flow-active'));
      if(reduced.matches)figure.classList.remove('is-rendered');
      lastProgress=-1;
      return;
    }
    const r=figure.getBoundingClientRect();
    if(r.width<1||r.height<1)return;
    const ratio=Math.min(window.devicePixelRatio||1,2);
    const w=Math.round(r.width*ratio),h=Math.round(r.height*ratio);
    const p=clamp((viewport*.87-rect.top)/(rect.height+viewport*.60));
    if(w!==lastW||h!==lastH){canvas.width=w;canvas.height=h;lastW=w;lastH=h;lastProgress=-1;}
    if(Math.abs(p-lastProgress)>.001){
      try{drawFunnel3D(ctx,w,h,p);figure.classList.add('is-rendered');}
      catch(error){figure.classList.remove('is-rendered');return;}
      lastProgress=p;
    }
    flow.classList.add('flow-motion');
    const active=Math.min(stages.length-1,Math.floor(p*stages.length));
    stages.forEach((s,i)=>s.classList.toggle('is-flow-active',i===active));
  }
  function schedule(){if(!frame)frame=requestAnimationFrame(update);}
  window.addEventListener('scroll',schedule,{...listenerOptions,passive:true});
  window.addEventListener('resize',()=>{lastW=lastH=0;lastProgress=-1;schedule();},listenerOptions);
  reduced.addEventListener('change',schedule,listenerOptions);
  schedule();
  return ()=>{if(frame)cancelAnimationFrame(frame);flow.classList.remove('flow-motion');figure.classList.remove('is-rendered');};
}
if(document.readyState==='loading') document.addEventListener('DOMContentLoaded',initSite,{once:true});
else initSite();

