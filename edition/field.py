import re,json,ast,shutil
from pathlib import Path
E=Path('edition')
D=Path('dist/client')
slots=json.loads((E/'inventory.json').read_text())
routes=json.loads(Path('routes.json').read_text())
journal=(D/'journal.js').read_text()
places=ast.literal_eval(journal.split('const places=')[1].split('const coords')[0].strip())
slugs=[p[0].lower().replace(' ','-') for p in places]
# Only stops named by the original itineraries. No inferred roads or flight paths.
journeys={'northern-tanzania':[0,1,4,3],'migration-journey':[4],'safari-and-zanzibar':[0,1,4,3,6],'family-safari':[0,1,3,2]}
second={'serengeti':(63,'Wildebeest in golden grass'),'ngorongoro':(42,'Antelope in the evening light'),'tarangire':(56,'Two elephants touching trunks'),'lake-manyara':(3,'A monkey looking around a tree'),'kilimanjaro':(52,'Climber looking across the clouds'),'zanzibar':(51,'Beach chairs facing the sea'),'northern-tanzania':(44,'Elephant lifting its trunk'),'migration-journey':(62,'A wildebeest in profile'),'safari-and-zanzibar':(61,'Herds crossing open grassland'),'family-safari':(47,'A young baboon clinging to its mother')}
heroAlts={61:'Herds on open grassland',45:'Antelope in dry grass',44:'Elephant with its trunk raised',55:'Flamingos on the water',60:'Mountain slopes viewed from above',54:'Turquoise water and coastline',8:'Lion walking through golden grass',49:'Zebras crossing a river',50:'Palm trees lining a beach',56:'Two elephants touching trunks'}
pages=[]
for route in routes:
 f=D/route/'index.html'
 s=f.read_text().replace('</option value="serengeti">','</option><option value="serengeti">')
 name=re.search(r'<title>(.*?) \|',s)[1] if route else 'Home'
 if route.startswith(('safaris/','destinations/')):
  kind,slug=route.split('/')
  safari=kind=='safaris'
  ids=journeys[slug] if safari else [slugs.index(slug)]
  if not safari:
   name=places[ids[0]][0]
   s=s.replace('DISCOVER TANZANIA','Destinations &nbsp; / &nbsp; '+name)
  else:name=re.search('<h1>(.*?)</h1>',s)[1]
  s=s.replace('class="inner"','class="inner book field"').replace('</head>','<link rel="stylesheet" href="/maplibre-gl.css"><link rel="stylesheet" href="/field.css"><script defer src="/maplibre-gl.js"></script><script defer src="/field.js"></script></head>')
  hero=re.search('<section class="page-hero">(<img [^>]*>)',s)[1]
  n=int(re.search('photo-(\\d+).webp',hero)[1])
  key=slug+'-hero'
  slots[key]=dict(page=name,src=f'/assets/photo-{n}.webp',alt=heroAlts[n])
  s=s.replace(hero,re.sub('alt="[^"]*"','alt="'+heroAlts[n]+'"',hero).replace('<img ',f'<img data-slot="{key}" '),1)
  n,alt=second[slug]
  key=slug+'-field'
  slots[key]=dict(page=name,src=f'/assets/photo-{n}.webp',alt=alt)
  image=f'<img class="detail-shot" data-slot="{key}" src="/assets/photo-{n}.webp" alt="{alt}" loading="lazy">'
  if safari:
   s=s.replace('A starting point. <br>Never a fixed formula.','Day by day.').replace('Personalise this journey</a>','Personalise this journey</a>'+image)
   s=s.replace('<div class="itinerary">','<div class="itinerary"><button id="days" aria-expanded="false">Show all days</button>')
  else:
   s=s.replace('</h2></div></div><div><p>','</h2></div>'+image+'</div><div><p>',1)
  plan=re.search('href="(/plan-your-journey/[?][^"]+)"',s)[1]
  s=s.replace('<h2>Tanzania Awaits.</h2><p>Tell us what moves you. Let’s shape the journey around it.</p><a class="button" href="/plan-your-journey/">Plan your journey</a>',f'<h2>What would you change?</h2><p>Tell George your dates, who’s travelling and what you’d like to spend more time doing.</p><a class="button" href="{plan}">Discuss this journey</a>')
  labels=''.join(f'<button type="button" data-point="{i}">{places[i][0]}</button>' for i in ids)
  links=''.join(f'<a href="/destinations/{slugs[i]}/">{places[i][0]}</a>' for i in ids if i>0) if safari else ''.join(f'<a href="/safaris/{k}/">'+re.search('<h1>(.*?)</h1>',(D/'safaris'/k/'index.html').read_text())[1]+'</a>' for k,v in journeys.items() if ids[0] in v)
  if not links:links='<a href="/experiences/mountain-adventures/">Mountain adventures</a>'
  panel=f'''<section class="locator"><div><span class="eyebrow">Tanzania / Field atlas</span><h2>{'Places along the way.' if safari else name+'.'}</h2><div class="points">{labels}</div><div id="place" aria-live="polite"></div><button id="resetMap">View Tanzania</button></div><div><div id="locatorMap" aria-label="Tanzania location map"></div><small>Representative points only · Natural Earth · <a href="https://www.openstreetmap.org/copyright">© OpenStreetMap contributors</a></small></div></section><section class="related"><span class="eyebrow">{'Explore the destinations' if safari else 'Related journeys'}</span>{links}</section>'''
  s=s.replace('<section class="concierge">',panel+'<section class="concierge">')
 if route=='privacy-policy':
  s=s.replace('The website itself does not install advertising trackers or analytics scripts.','If you enable optional measurement in the footer, LAT counts page views and clicks on the planner, email and WhatsApp links for this tab. These totals contain no names, message text, full URLs or visitor identifiers. You can turn measurement off at any time.').replace('9 December','13 December')
 if route=='cookie-policy':
  s=s.replace('If optional tracking is introduced later, this policy and any required controls must be updated before that tracking is enabled.','When available, optional measurement is off by default. Enabling it stores your choice in this tab’s session storage. Turn it off in the footer or close the tab to clear it.').replace('9 December','13 December')
 pages.append(dict(path='/'+route+'/' if route else '/',title=name,mail='mailto:' in s,wa='https://wa.me/' in s,planner='href="/plan-your-journey/' in s))
 f.write_text(s)
(D/'field.js').write_text('const fieldPlaces='+json.dumps(places)+';\n'+(E/'field.js').read_text())
shutil.copy(E/'field.css',D/'field.css')
(D/'media.js').write_text((E/'media.js').read_text()+'\n'+(E/'measure.js').read_text())
(D/'robots.txt').write_text((D/'robots.txt').read_text().replace('Disallow: /admin','Disallow: /director\nDisallow: /api/director\nDisallow: /admin'))
(E/'inventory.json').write_text(json.dumps(slots,indent=2))
scope={}
exec((E/'finish.py').read_text(),scope)
for route in routes:
 f=D/route/'index.html'
 f.write_text(scope['finish'](route,f.read_text(),slots))
(E/'inventory.json').write_text(json.dumps(slots,indent=2))
Path('dist/server/index.js').write_text('const slots='+json.dumps(slots)+';\nconst studio='+json.dumps((E/'studio.html').read_text())+';\nconst directorPage='+json.dumps((E/'director.html').read_text())+';\nconst pages='+json.dumps(pages)+';\n'+(E/'insights.mjs').read_text()+'\n'+(E/'server.mjs').read_text())
print(len(slots),'total slots')
