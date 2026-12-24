"""Validate generated HTML, all local targets and metadata without external dependencies."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
import re
ROOT=Path(__file__).resolve().parent.parent
SITE=ROOT/"site"
class Page(HTMLParser):
    def __init__(self):
        super().__init__(); self.ids=set(); self.links=[]; self.h1=0; self.errors=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a:
            if a['id'] in self.ids: self.errors.append('duplicate id '+a['id'])
            self.ids.add(a['id'])
        if tag=='h1': self.h1+=1
        if tag=='img' and not a.get('alt'): self.errors.append('missing image alt')
        for key in ['href','src']:
            if key in a:self.links.append(a[key])
pages={}
for path in SITE.glob('*.html'):
    p=Page();p.feed(path.read_text());pages[path.name]=p
    assert p.h1==1,(path,p.h1)
    assert not p.errors,(path,p.errors)
    assert 'name="description"' in path.read_text()
    assert 'rel="canonical"' in path.read_text()
for name,p in pages.items():
    for ref in p.links:
        u=urlsplit(ref)
        if u.scheme or u.netloc:continue
        target=unquote(u.path) or name
        assert not target.startswith('/'),(name,ref,'absolute local path')
        assert (SITE/target).exists(),(name,ref,'missing file')
        if u.fragment and target in pages:assert u.fragment in pages[target].ids,(name,ref,'missing fragment')
assert len(pages)==8
# Do not permit the private ID or private repository reference in public-facing site.
for f in SITE.rglob('*'):
    if f.suffix in ['.html','.js','.css','.txt','.xml']:
        value=f.read_text()
        assert 'IN-1226-' not in value and 'MDIP_V1.0' not in value, f
home=(SITE/'index.html').read_text()
assert home.index('id="challenge"') < home.index('id="architecture"') < home.index('id="platforms"')
assert home.count('data-intelligence-flow') == 1
assert home.count('data-flow-stage=') == 5
assert home.count('flow-source-icon') == 6
assert home.count('class="flow-canvas"') == 1
assert 'assets/img/funnel-3d.webp' in home
assert (SITE/'assets/img/funnel-3d.webp').is_file()
assert 'Research-stage technology vision' in home and 'proposed directions' in home
assert 'Decision support, not autonomous decision-making.' in home
print('PASS: 8 pages; local links, fragments, image alt attributes, metadata, conceptual flow and publication boundaries.')

