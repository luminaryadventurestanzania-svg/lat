"""Run from repository root after npm install --prefix editorial."""
from pathlib import Path
import re,json,shutil
D=Path('dist')
E=Path('editorial')
N=E/'node_modules'
for file in ['maplibre-gl.js','maplibre-gl.css','LICENSE.txt']:
 shutil.copy(N/'maplibre-gl/dist'/file,D/file)
font=N/'@fontsource-variable/material-symbols-outlined'
import subprocess
subprocess.run(['pyftsubset',font/'files/material-symbols-outlined-latin-full-normal.woff2','--unicodes=F1E6,F1DF,E034,E5D2,E0C8,E5CD,E5C8,F1E1,E037','--flavor=woff2','--output-file=dist/symbols.woff2'],check=True)
shutil.copy(font/'LICENSE',D/'symbols-license.txt')
for f in ['journal.css','journal.js']:shutil.copy(E/f,D/f)
slots=json.loads((E/'slots.json').read_text())
def pic(key):
 n,alt=slots[key]
 src='george.jpg' if n==0 else f'photo-{n}.webp'
 sizes=f'srcset="/assets/photo-{n}-small.webp 700w, /assets/{src} 1920w"' if n else ''
 load='fetchpriority="high"' if key=='cover' else 'loading="lazy"'
 return f'<img data-slot="{key}" src="/assets/{src}" {sizes} {load} alt="{alt}">'
glyph=dict(zip('west east pause menu location_on close arrow_forward north_east play_arrow'.split(),map(chr,[0xf1e6,0xf1df,0xe034,0xe5d2,0xe0c8,0xe5cd,0xe5c8,0xf1e1,0xe037])))
def icon(name):return f'<span class="mi" aria-hidden="true">{glyph[name]}</span>'
links=''.join(f'<a href="/{path}">{label}</a>' for path,label in zip(['','safaris/','destinations/','meet-george/','stories/','contact/'],['Home','Safaris','Destinations','Meet George','Journal','Contact']))
logo='<a class="brand" href="/"><img src="/assets/logo.svg" alt="Luminary Adventures Tanzania"></a>'
plan='<a class="gold" href="/plan-your-journey/">Plan a Trip '+icon('north_east')+'</a>'
header=f'''<header id="site-header" class="lat">{logo}<nav aria-label="Primary">{links}</nav><div>{plan}<button id="openAtlas" aria-label="Open menu" aria-haspopup="dialog">{icon('menu')}</button></div></header>
<dialog id="contents" aria-label="Explore Luminary"><div><button aria-label="Close menu" autofocus>{icon('close')}</button><small>Explore Tanzania</small><nav>{links}</nav>{plan}</div><aside>{''.join(pic('menu'+str(i)) for i in range(6))}</aside></dialog>'''
footer=f'''<footer class="end"><h2>Tanzania Awaits.</h2><div>{logo}<nav>{links}</nav><section><a href="mailto:info@luminaryadventurestz.com">info@luminaryadventurestz.com</a><a href="https://wa.me/255747133654">WhatsApp +255 747 133 654</a><a href="/plan-your-journey/?appointment=1">Request an appointment</a></section></div><section><a href="/privacy-policy/">Privacy</a><a href="/terms-and-conditions/">Terms</a><a href="/cookie-policy/">Cookies</a><span>© Luminary Adventures Tanzania · One Marketing Agency</span></section></footer>'''
def link(path,label):return f'<a class="ink" href="/{path}/">{label} {icon("arrow_forward")}</a>'
trips=''.join(f'<article>{pic(key)}<small>{days} days · {place}</small><h3>{name}</h3><p>{copy}</p>{link("safaris/"+slug,"Explore Journey")}</article>' for key,days,place,name,copy,slug in [
('north',7,'Northern Tanzania','The Northern Explorer','Follow elephant tracks from the river to the shade of the trees.','northern-tanzania'),('migration',8,'Serengeti','In the Rhythm of the Herds','Leave time for the herds to come to you, with long days for photography.','migration-journey'),('sea',10,'Safari & Zanzibar','From Savannah to Sea','Trade the early start of a game drive for a barefoot morning by the Indian Ocean.','safari-and-zanzibar')])
home=f'''<main id="main" class="issue">
<section class="cover">{pic('cover')}{pic('peak')}{pic('coast')}
<div><small>Luminary Adventures Tanzania</small><h1>Tanzania,<br>Through Our Eyes.</h1><p>Personally crafted journeys through extraordinary Tanzania.</p><a class="gold" href="/safaris/">Explore Safaris {icon('north_east')}</a>{link('meet-george','Meet George')}</div>
<section class="pager"><button aria-label="Previous photograph">{icon('west')}</button><span>01 / 03</span><button aria-label="Next photograph">{icon('east')}</button><button aria-label="Pause slideshow">{icon('pause')}</button></section></section>
<div class="spread"><section><small>01 / Discover Luminary</small><h2>Stay a little longer.</h2><p>A lion slips into the grass. The engine goes quiet. Somewhere behind you, a bird gives the game away.</p><p>Tell us what you’d wait for. We’ll plan your days around it.</p>{link('about','Discover Luminary')}</section><aside>{pic('field')}{pic('lion')}</aside></div>
<div class="guide">{pic('guide')}<section><small>Meet your guide</small><h2>Meet George.</h2><p>What would you love to see on your first morning in Tanzania? Start there, with George, and build a journey around your answer.</p>{link('meet-george','Get to know George')}</section></div>
<div class="collection"><small>02 / The safari collection</small><h2>Extraordinary Journeys.</h2><div>{trips}</div>{link('safaris','All safaris')}</div>
<section id="atlas"><small>03 / A Land of Wonder</small><h2>Where will you go?</h2><div class="geo"><div id="paper"><div id="map"></div><button id="mode">Explorer Map</button></div><aside><div id="places"></div><div aria-live="polite" id="detail"></div></aside></div><p>Illustrative connections only · No road or flight paths shown · WGS84 points via <a href="https://mapcarta.com/">Mapcarta</a> / © <a href="https://www.openstreetmap.org/copyright">OpenStreetMap contributors</a></p></section>
<div class="spread"><section><small>04 / Beyond the Ordinary</small><h2>Life in the Wild.</h2><p>Look past the herd. A foal keeps pace with its mother. In the trees, a small face looks back.</p>{link('experiences','Explore experiences')}<h3>Travel With Purpose.</h3>{link('responsible-travel','Our approach')}</section><aside>{pic('river')}{pic('forest')}</aside></div>
<div class="stories"><small>The Journal</small><h2>Stories From the Wild.</h2>{pic('story')}{link('stories/a-slower-safari','A slower safari')}{link('stories/migration-without-a-script','Migration without a script')}{link('stories/safari-and-sea','Safari and sea')}</div>
<div class="begin"><h2>Your Journey Begins Here.</h2>{plan} {link('contact','Contact us')}</div></main>'''
for path in json.loads(Path('routes.json').read_text()):
 f=D/path/'index.html'
 s=f.read_text()
 if 'journal.css' in s: s=s.split('<!--edition-->')[0]+'</head>'+s.split('</head>',1)[1]
 extra='<link rel="stylesheet" href="/maplibre-gl.css"><script defer src="/maplibre-gl.js"></script>' if not path else ''
 s=s.replace('</head>',f'<!--edition-->{extra}<link rel="stylesheet" href="/journal.css"><script defer src="/journal.js"></script></head>')
 s=re.sub('<header .*?</header>.*?(?=<main)',header,s,flags=re.S)
 s=re.sub('<footer.*?</body>',footer+'</body>',s,flags=re.S)
 if not path:s=re.sub('<main.*?</main>',home,s,flags=re.S).replace('Tanzania, Personally Experienced','Tanzania, Through Our Eyes.')
 f.write_text(s)
h=D/'_headers'
h.write_text(h.read_text().replace("script-src 'self'; style-src","script-src 'self'; worker-src 'self' blob:; style-src"))
