from pathlib import Path
import json, re, shutil
D=Path('dist/client')
E=Path('edition')
origin='https://luminaryadventurestz.com'
old='https://luminary-adventures-tanzania-v2.branddevelopmentamaz.chatgpt.site'
for filename in ['sitemap.xml','robots.txt']:
 f=D/filename
 f.write_text(f.read_text().replace(old,origin))
for name in ['finish.css','atlas.js','planner.js']:shutil.copy(E/name,D/name)
for name in ['journal.js','field.js']:
 f=D/name
 js=f.read_text()
 if name=='journal.js':
  js=js.replace('for(const [id,ids]',"addWater(map)\n for(const [id,ids]").replace("mode(false)\n $('#mode')","mode(false)\n $('#country').onclick=()=>{mode(true);map.fitBounds([[29.3,-11.8],[40.6,-.9]],{padding:36,duration:0})}\n $('#mode')")
 else:
  js=js.replace(" const reset=()=>"," map.on('load',()=>addWater(map))\n const reset=()=>")
  js=js.replace("if(move&&map)map.easeTo", "if(move&&map)map.easeTo")
 f.write_text(js)
photos={2:'Watching lions from an open vehicle',3:'A monkey looking around a tree',7:'Wildebeest on open grassland',8:'Lion walking through grassland',41:'Hiker above a cloudbank',42:'Antelopes in late sunlight',44:'An elephant lifts its trunk',46:'Volcanic ridges above the clouds',47:'A young baboon clings to its mother',48:'A lion rests beside an open vehicle',49:'Zebras crossing a river',50:'Palm trees beside the Indian Ocean',51:'Beach chairs at the water’s edge',52:'Climber looking over clouds',53:'Trees in a veil of dust',54:'Clear shallows along the coastline',55:'Flamingos on the water',56:'Elephants meeting trunk to trunk',60:'Aerial view of mountain slopes',61:'A herd crossing the plains',62:'Wildebeest in warm light',63:'A lone wildebeest in front of the herd'}
pairs={'wildlife-safaris':(47,'safaris/northern-tanzania','The Northern Explorer'),'photography':(53,'stories/a-slower-safari','The art of a slower safari'),'coastal-escapes':(50,'destinations/zanzibar','Zanzibar'),'mountain-adventures':(41,'destinations/kilimanjaro','Kilimanjaro'),'about':(56,'responsible-travel','Travel with purpose'),'a-slower-safari':(3,'stories/migration-without-a-script','The migration has no script'),'migration-without-a-script':(49,'stories/safari-and-sea','Two rhythms, one journey'),'safari-and-sea':(51,'stories/a-slower-safari','The art of a slower safari'),'responsible-travel':(42,'about','About Luminary'),'travel-information':(46,'contact','Ask a question')}
legal={'cookie-policy','privacy-policy','terms-and-conditions'}
additional={'experiences','plan-your-journey',*legal,*pairs}
def finish(route,s,slots):
 s=s.replace(old,origin).replace('</head>','<link rel="stylesheet" href="/finish.css"></head>')
 s=s.replace('<footer class="end">','<footer class="end">').replace('</nav><section><a href="mailto:','</nav><nav aria-label="Travel resources"><a href="/about/">About Luminary</a><a href="/experiences/">Experiences</a><a href="/travel-information/">Travel information</a><a href="/responsible-travel/">Responsible travel</a></nav><section><a href="mailto:')
 if '/maplibre-gl.js' in s:
  s=s.replace('<script defer src="/maplibre-gl.js">','<script defer src="/atlas.js"></script><script defer src="/maplibre-gl.js">')
  s=s.replace('<div id="locatorMap"','<div class="mapSurface"><div id="locatorMap"').replace('</div><small>Representative points','</div></div><small>Representative points')
  s=s.replace('<button id="mode">','<button id="country">View Tanzania</button><button id="mode">')
  s=s.replace('OpenStreetMap contributors</a>','OpenStreetMap contributors</a> · <a href="/lakes.json" download>Lake outlines</a> (1 km, <a href="https://opendatacommons.org/licenses/odbl/1.0/">ODbL</a>)')
 slug=route.split('/')[-1]
 if slug in additional:
  page=re.search('<title>(.*?) [|]',s)[1]
  typ='policy' if slug in legal else 'plan' if slug=='plan-your-journey' else 'essay' if 'class="reading"' in s else 'feature'
  s=s.replace('class="inner"',f'class="inner book final {typ}"')
  if slug=='plan-your-journey':
   s=s.replace('</head>','<script defer src="/planner.js"></script></head>').replace('<h2>Tell us what <br>moves you.</h2>','<h2>Where to first?</h2><img src="/assets/photo-63.webp" alt="Wildebeest">').replace('<form id="planner">','<form id="planner"><p id="context" hidden></p><h2>Travel details</h2>').replace('Personal plans. Real conversations.','Prepare a message for George and choose how to send it.')
  if slug in legal:
   titles=re.findall('<h2>(.*?)</h2>',s)
   indices=iter(range(len(titles)))
   s=re.sub('<h2>',lambda m:f'<h2 id="topic-{next(indices)}">',s)
   menu=''.join(f'<a href="#topic-{i}">{title}</a>' for i,title in enumerate(titles))
   s=s.replace('<article class="reading">',f'<div class="policyGrid"><nav aria-label="On this page"><span class="eyebrow">On this page</span>{menu}</nav><article class="reading">').replace('</article>','</article></div>')
  if slug in pairs:
   n,path,label=pairs[slug]
   im=f'<img class="folio" src="/assets/photo-{n}.webp" alt="{photos[n]}" loading="lazy">'
   if typ=='feature':s=s.replace('</h2></div></div><div>',f'</h2></div>{im}</div><div>',1)
   elif slug!='travel-information':s=s.replace('</p><h2>','</p>'+im+'<h2>',1)
   section=f'<section class="continue"><span class="eyebrow">Continue exploring</span><a href="/{path}/">{label} <span class="mi" aria-hidden="true">&#xe5c8;</span></a></section>'
   s=re.sub('<section class="concierge">.*?</section>',section,s,flags=re.S)
  if slug=='experiences':
   s=s.replace('<span>Explore</span>','').replace('<h2>Tanzania Awaits.</h2>','<h2>What draws you here?</h2>')
  numbers=[0]
  def img(m):
   tag=m[0]
   if 'data-slot' in tag or 'photo-' not in tag:return tag
   n=int(re.search('photo-([0-9]+)',tag)[1]);numbers[0]+=1
   key='lat-'+slug+'-'+str(numbers[0])
   slots[key]=dict(page=page,src=f'/assets/photo-{n}.webp',alt=photos[n])
   return re.sub('alt="[^"]*"','alt="'+photos[n]+'"',tag).replace('<img ',f'<img data-slot="{key}" ')
  s=re.sub('<img [^>]*>',img,s)
 cover=re.search('<main.*?<img [^>]*src="(/assets/[^"]+)"',s,re.S)
 if cover:s=re.sub('<meta property="og:image" content="[^"]*">',f'<meta property="og:image" content="{origin}{cover[1]}">',s)
 return s
