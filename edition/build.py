from pathlib import Path
import re,json,shutil,subprocess
E=Path('edition')
D=Path('dist/client')
if not D.exists():
 Path('dist').rename('public301')
 D.parent.mkdir(exist_ok=True)
shutil.copytree('public301',D,dirs_exist_ok=True)
subprocess.run(['node','edition/map.cjs'],check=True)
manifest=json.loads(Path('.openai/hosting.json').read_text())
manifest.pop('static',None)
manifest.update(d1=None,r2='BUCKET')
for folder in ['.openai','dist/.openai']:
 Path(folder).mkdir(exist_ok=True)
 Path(folder,'hosting.json').write_text(json.dumps(manifest,indent=2))
slots={}
alts={0:'George beside his safari vehicle',2:'A lion beside an open safari vehicle',3:'A monkey watching from behind a tree',8:'A lion striding across grassland',41:'Hiker looking across a blanket of clouds',42:'Antelopes grazing in late light',44:'Elephant with its trunk raised',45:'Antelope standing in dry grass',46:'Volcanic peaks above the clouds',47:'A young baboon clinging to its mother',49:'Zebras crossing a river',50:'Palm trees beside the Indian Ocean',51:'Chairs on the beach',52:'Climber above the clouds',53:'A line of trees in dusty light',54:'Aerial view of the coast',55:'Flamingos on the water',56:'Two elephants meeting trunk to trunk',60:'Mountain slopes viewed from the air',61:'Wildebeest scattered across the savannah',62:'Wildebeest in evening light',63:'Wildebeest on the open plains'}
def slot(m):
 tag=m[0]
 if '/assets/logo' in tag:return tag
 k=re.search('data-slot="([^"]+)"',tag)
 if not k and not principal:return tag
 n=re.search('photo-([0-9]+)',tag)
 num=int(n[1]) if n else 0
 if k:
  key=k[1]
  if key in slots:return tag
 else:
  count[0]+=1
  key=route+'-'+str(count[0])
  tag=tag.replace('<img','<img data-slot="'+key+'"',1)
 group='Navigation' if key.startswith('menu') else (route.title().replace('-',' ') or 'Home')
 if group=='Stories':group='Journal'
 alt=alts.get(num,'Tanzania on safari')
 slots[key]=dict(page=group,src=re.search('src="([^"]+)"',tag)[1],alt=alt)
 return re.sub('alt="[^"]*"','alt="'+alt+'"',tag)
for route in json.loads(Path('routes.json').read_text()):
 f=D/route/'index.html'
 s=f.read_text()
 principal=route in ['','safaris','stories','destinations','meet-george','contact']
 count=[0]
 if principal and route:
  s=s.replace('class="inner"',f'class="inner book {route}"')
  if route in ['safaris','destinations','stories']:
   s=s.replace('<div class="cards','<div class="cards',1)
   i=[0]
   def card(m):
    i[0]+=1
    path=re.search('href="([^"]+)"',m[0])[1]
    label={'safaris':'Explore journey','destinations':'Explore destination','stories':'Read the story'}[route]
    return m[0].replace('<span>Explore</span>','').replace('<div class="card-copy">',f'<div class="card-copy"><em>0{i[0]}</em>').replace('</p></div>',f'</p><a class="ink" href="{path}">{label} <span class="mi" aria-hidden="true">&#xe5c8;</span></a></div>')
   s=re.sub('<article class="card">.*?</article>',card,s,flags=re.S)
   s=s.replace('A little closer <br>to Tanzania.','Stories From the Wild.').replace('Ideas, perspectives and room to dream.','Field notes for curious travellers.')
  if route=='meet-george':
   s=s.replace('Meet Your Guide.','Meet George.').replace('A personal conversation is a good place to begin.','What would make you stop the vehicle?').replace('<section class="concierge">','''<div class="fieldnote"><img src="/assets/photo-2.webp" alt="Lions viewed from a vehicle"><div><span class="eyebrow">A conversation with George</span><h2>Time in the field.</h2><p>A photographer might spend the whole morning at one river crossing. A family might prefer a shorter drive with time to swim after lunch. Tell George what a good day looks like for you.</p><a class="ink" href="https://wa.me/255747133654?text=Hello%20George%2C%20may%20we%20discuss%20my%20Tanzania%20journey%3F">Message George</a></div></div><section class="concierge">''')
  if route=='contact':
   s=s.replace('<section class="plain-title">','<section class="plain-title"><img src="/assets/photo-41.webp" alt="Climber"><div>').replace('</p></section><section class="contact-grid">','</p></div></section><section class="contact-grid">').replace('<div class="direct-enquiry">','<div class="direct-enquiry">')
   s=re.sub('<div class="direct-enquiry">.*?</div>','',s)
   s=s.replace('id="contact-details"','id="lat-contacts"').replace('href="tel:+255747133654"','href="https://wa.me/255747133654?text=Hello%20LAT%2C%20I%20would%20like%20to%20discuss%20a%20journey."').replace('>+255 747 133 654<','>WhatsApp +255 747 133 654<')
 if not route:s=s.replace('WGS84 points via','Country outline from Natural Earth · WGS84 points via')
 s=re.sub('<img [^>]+>',slot,s)
 s=s.replace('</head>','<link rel="stylesheet" href="/edition.css"><script defer src="/media.js"></script></head>')
 f.write_text(s)
for file in ['edition.css','media.js']:shutil.copy(E/file,D/file)
js=(D/'journal.js').read_text().replace("map.on('load',()=>{","""map.on('load',()=>{
 map.addSource('country',{type:'geojson',data:'/tanzania.json'})
 map.addLayer({id:'paper',type:'fill',source:'country',paint:{'fill-color':'#e59969','fill-opacity':0.35}})
 map.addLayer({id:'margin',type:'line',source:'country',paint:{'line-color':'#ffedcd','line-opacity':0.8,'line-width':1.2,'line-dasharray':[1,3]}})
 """).replace("zoom:8","zoom:7").replace("photo.removeAttribute('data-slot')","photo.dataset.copy=slot;photo.removeAttribute('data-slot')").replace("map.fitBounds([coords(4),coords(6)],{padding:56","map.fitBounds([coords(4),coords(6)],{padding:map.getContainer().clientWidth<450?52:77")
(D/'journal.js').write_text(js)
Path('dist/server').mkdir(exist_ok=True)
Path('dist/server/index.js').write_text('const slots='+json.dumps(slots)+';\nconst studio='+json.dumps((E/'studio.html').read_text())+';\n'+(E/'server.mjs').read_text())
(E/'inventory.json').write_text(json.dumps(slots,indent=2))
print(len(slots),'image slots')
js=js.replace("figure.innerHTML='<figcaption>LAT collection · '+photo.alt+'</figcaption>'","const caption=document.createElement('figcaption');caption.textContent='LAT collection · '+photo.alt;figure.append(caption)")
(D/'journal.js').write_text(js)
exec((E/'field.py').read_text(),{})
