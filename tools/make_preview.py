"""Create a self-contained local review HTML from the generated public pages."""
from pathlib import Path
import re, base64, mimetypes
from html import escape
ROOT=Path(__file__).resolve().parent.parent
SITE=ROOT/'site'
DEST=ROOT.parent/'IndusDatum_Website_Preview.html'
files=['index.html','platforms.html','fdip.html','mdip.html','research.html','applications.html','about.html','contact.html']
names={f:f.removesuffix('.html') for f in files}
def data_uri(name):
    p=SITE/name
    return 'data:'+mimetypes.guess_type(p.name)[0]+';base64,'+base64.b64encode(p.read_bytes()).decode()
def rewrite(page):
    text=(SITE/page).read_text()
    body=re.search(r'<body>(.*?)</body>',text,re.S).group(1)
    # Route internal pages within the review copy; keep ordinary external links unchanged.
    def transform(m):
        href=m.group(1)
        if href in names:
            return 'href="#page='+names[href]+'"'
        if href.startswith('#'):
            return 'href="#page='+names[page]+'&amp;anchor='+href[1:]+'"'
        if href.startswith('assets/img/'):
            # Maintain a normal link to the original source for the full-sized architecture diagram.
            return 'href="https://github.com/sreearravind/MDIP-Research-Showcase/blob/main/figures/MDIP_Distributed_Manufacturing_Intelligence_Framework_v1.png"'
        return m.group(0)
    body=re.sub(r'href="([^"]+)"',transform,body)
    body=re.sub(r'src="(assets/img/[^"]+)"',lambda m:'src="'+data_uri(m.group(1))+'"',body)
    return body
css=(SITE/'assets/css/site.css').read_text()
js=(SITE/'assets/js/site.js').read_text()
templates=''.join(f'<template id="page-{names[f]}">{rewrite(f)}</template>' for f in files)
routing="""
(function(){
  let current='index';
  const root=document.getElementById('preview-content');
  function render(){
    const params=new URLSearchParams(location.hash.slice(1));
    const next=params.get('page')||'index';
    const anchor=params.get('anchor');
    const template=document.getElementById('page-'+next);
    if(!template) return;
    if(next!==current){
      root.replaceChildren(template.content.cloneNode(true));
      current=next;
      initSite();
      document.title='IndusDatum — '+root.querySelector('h1').textContent.trim();
      if(!anchor) window.scrollTo({top:0,behavior:'instant'});
      root.querySelector('main')?.focus({preventScroll:true});
    }
    if(anchor){document.getElementById(anchor)?.scrollIntoView({behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'instant':'smooth'});}
  }
  window.addEventListener('hashchange',render);
  window.addEventListener('DOMContentLoaded',render);
})();
"""
doc=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>IndusDatum — Website Review Preview</title><link rel="icon" href="{data_uri("assets/img/favicon.png")}"><style>{css}
.review-strip{{background:#e5f0ef;color:#143b47;padding:8px 16px;text-align:center;font-weight:650;font-size:.78rem;letter-spacing:.02em}}
</style></head><body><div class="review-strip">Review copy · Not published · Navigate all eight pages using the website menu</div><div id="preview-content">{rewrite('index.html')}</div>{templates}<script>{js}\n{routing}</script></body></html>'''
DEST.write_text(doc,encoding='utf-8')
print(DEST,DEST.stat().st_size)
