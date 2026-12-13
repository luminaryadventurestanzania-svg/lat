from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit
import json
root=Path('dist/client') if Path('dist/client').exists() else Path('dist');errors=[];links=[]
class Check(HTMLParser):
 def __init__(self):super().__init__();self.h1=0
 def handle_starttag(self,t,attrs):
  a=dict(attrs)
  if t=='h1':self.h1+=1
  if t=='img' and not a.get('alt'):errors.append(f'{f}: missing image alt')
  for key in ['href','src']:
   raw=a.get(key,'');p=urlsplit(raw).path
   if raw.startswith('/'):
    target=root/p.lstrip('/');target=target/'index.html' if p.endswith('/') else target
    if not target.exists():errors.append(f'{f}: missing {p}')
    links.append(p)
for s in json.loads(Path('routes.json').read_text()):
 f=root/s/'index.html';p=Check();p.feed(f.read_text())
 if p.h1!=1:errors.append(f'{f}: {p.h1} main headings')
print(json.dumps({'pages':len(json.loads(Path('routes.json').read_text())),'local_references':len(links),'errors':errors},indent=2))
assert not errors
