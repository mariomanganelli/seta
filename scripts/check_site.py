"""Check internal links, anchors, image assets and product coverage."""
from pathlib import Path
from urllib.parse import urlsplit,unquote
from html.parser import HTMLParser
from PIL import Image
import json

ROOT=Path(__file__).resolve().parents[1]
class Page(HTMLParser):
    def __init__(self,text):
        super().__init__(); self.links=[]; self.ids=[]; self.h1=0; self.errors=[]; self.feed(text)
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a:self.ids.append(a['id'])
        if tag=='h1':self.h1+=1
        for key in ('href','src'):
            if a.get(key):self.links.append(a[key])
        if tag=='img' and 'alt' not in a:self.errors.append('Missing image alternative text')
        if 'srcset' in a:
            self.links.extend(part.strip().split()[0] for part in a['srcset'].split(','))

files=list(ROOT.glob('*.html'))+list((ROOT/'prodotti').glob('*.html'))
pages={p:Page(p.read_text(encoding='utf-8')) for p in files}
errors=[]; refs=0
for file,parsed in pages.items():
    if parsed.h1!=1:errors.append(f'{file.name}: expected one H1, got {parsed.h1}')
    if len(parsed.ids)!=len(set(parsed.ids)):errors.append(f'{file.name}: duplicate IDs')
    errors.extend(f'{file.name}: {msg}' for msg in parsed.errors)
    for link in parsed.links:
        u=urlsplit(link)
        if u.scheme or u.netloc:continue
        target=(file.parent/unquote(u.path)).resolve() if u.path else file
        refs+=1
        if not target.is_file():errors.append(f'{file.name}: missing {link}')
        elif u.fragment and target in pages and unquote(u.fragment) not in pages[target].ids:errors.append(f'{file.name}: missing anchor {link}')

data=json.loads((ROOT/'content/products.json').read_text(encoding='utf-8'))
for p in data:
    if not (ROOT/'prodotti'/f'{p["slug"]}.html').exists():errors.append(f'Missing product page: {p["name"]}')
    for im in p['images']:
        if not (ROOT/'Starseduti-pictures'/im['source']).exists():errors.append(f'Missing original {im["source"]}')
for p in (ROOT/'assets/images').glob('*.webp'):
    with Image.open(p) as im:im.verify()
summary={'pages':len(pages),'models':len(data),'photographs':sum(len(p['images']) for p in data),'internal_references':refs,'errors':errors,'result':'PASS' if not errors else 'FAIL'}
(ROOT/'qa').mkdir(exist_ok=True)
(ROOT/'qa/static-checks.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(summary,ensure_ascii=False,indent=2))
raise SystemExit(bool(errors))
