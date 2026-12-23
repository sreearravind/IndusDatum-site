/* Progressive navigation, subtle scroll entrances, and direct email copying. */
document.documentElement.classList.add('js-enabled');
let siteController;
let sectionObserver;
function initSite() {
  siteController?.abort();
  sectionObserver?.disconnect();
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
if(document.readyState==='loading') document.addEventListener('DOMContentLoaded',initSite,{once:true});
else initSite();
