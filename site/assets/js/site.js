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
// Scroll-linked animation: one scheduled update per scroll/resize, no autoplay or scroll interception.
function initIntelligenceFlow(listenerOptions) {
  const flow = document.querySelector('[data-intelligence-flow]');
  if (!flow) return;
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  const stages = [...flow.querySelectorAll('[data-flow-stage]')];
  const feed = flow.querySelector('[data-flow-feed]');
  const packets = [...flow.querySelectorAll('.flow-packet')];
  const junctions = [...flow.querySelectorAll('.flow-throat, .flow-outlet')];
  const clamp = x => Math.max(0, Math.min(1, x));
  let frame = 0;
  function progress(el) {
    const rect = el.getBoundingClientRect();
    // Move packets down as their junction passes the central viewport region.
    return clamp((window.innerHeight * .90 - rect.top) / (window.innerHeight * .60 + rect.height));
  }
  function update() {
    frame = 0;
    const bounds = flow.getBoundingClientRect();
    if (reduced.matches || bounds.bottom < 0 || bounds.top > window.innerHeight) {
      flow.classList.remove('flow-motion');
      stages.forEach(stage => stage.classList.remove('is-flow-active'));
      return;
    }
    flow.classList.add('flow-motion');
    const viewportFocus = window.innerHeight * .52;
    let nearest = null, distance = Infinity;
    for (const stage of stages) {
      const rect = stage.getBoundingClientRect();
      const gap = Math.abs(rect.top + rect.height / 2 - viewportFocus);
      if (gap < distance) { nearest = stage; distance = gap; }
    }
    stages.forEach(stage => stage.classList.toggle('is-flow-active', stage === nearest));
    const t = progress(feed);
    packets.forEach((packet, i) => {
      const step = clamp(t * 1.18 - i * .035);
      const origin = Number(packet.dataset.origin);
      packet.style.left = (origin + (50 - origin) * step) + '%';
      packet.style.top = (step * 100) + '%';
    });
    junctions.forEach(junction => {
      const packet = junction.querySelector('i');
      if (packet) packet.style.top = (progress(junction) * 100) + '%';
    });
  }
  function schedule() { if (!frame) frame = requestAnimationFrame(update); }
  window.addEventListener('scroll', schedule, {...listenerOptions, passive:true});
  window.addEventListener('resize', schedule, listenerOptions);
  reduced.addEventListener('change', schedule, listenerOptions);
  schedule();
  return () => {
    if (frame) cancelAnimationFrame(frame);
    flow.classList.remove('flow-motion');
  };
}
if(document.readyState==='loading') document.addEventListener('DOMContentLoaded',initSite,{once:true});
else initSite();

