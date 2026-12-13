from pathlib import Path
import re,json,xml.etree.ElementTree as et
from urllib.parse import urlsplit
root=Path('dist/client')
routes=json.load(open('routes.json'));paths=['/'+p+'/' if p else '/' for p in routes]
urls=set(x.text for x in et.parse(root/'sitemap.xml').iter() if x.tag.endswith('loc'))
inventory=json.load(open('edition/inventory.json'));keys=set();graph={}
for path in paths:
 s=(root/path.strip('/')/'index.html').read_text()
 canon=re.search('rel="canonical" href="([^"]+)"',s)[1]
 assert canon=='https://luminaryadventurestz.com'+path and canon in urls
 assert not re.search('href="/(admin|director)',s)
 assert 'branddevelopmentamaz.chatgpt.site' not in s
 graph[path]={urlsplit(u).path for u in re.findall('href="(/[^"]*)"',s) if urlsplit(u).path.endswith('/')}
 keys.update(re.findall('data-slot="([^"]+)"',s))
 assert s.count('<h1>')==1
seen={'/'}
for i in routes:seen|=set().union(*(graph[p] for p in seen))
print('Routes',len(paths),'sitemap',len(urls),'reachable',len(seen),'unreachable',set(paths)-seen,'slots',len(keys))
assert len(urls)==len(paths)==len(seen) and set(inventory)==keys
