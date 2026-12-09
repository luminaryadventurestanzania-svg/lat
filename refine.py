from pathlib import Path
import json,re,html
from urllib.parse import quote
D=Path('dist');cfg=json.loads((D/'site-config.json').read_text());cfg.update(contactsVerified=True,releaseStatus='public');(D/'site-config.json').write_text(json.dumps(cfg))
headlines={'safaris':'Extraordinary Journeys.','destinations':'Discover Tanzania.','experiences':'Beyond the Ordinary.','about':'Travel With Purpose.','meet-george':'Meet Your Guide.','destinations/serengeti':'Into the Wild.','destinations/ngorongoro':"Nature’s Masterpiece.",'destinations/tarangire':'Among Giants.','destinations/kilimanjaro':'Rise Above.','destinations/zanzibar':'Beyond the Horizon.','responsible-travel':'Travel That Matters.','contact':'Let’s Talk.','plan-your-journey':'Plan Your Journey.'}
for route in json.loads(Path('routes.json').read_text()):
 p=D/route/'index.html';s=p.read_text();title=html.unescape(re.search(r'<title>(.*?) \|',s)[1]);context='a Tanzania journey' if route=='' else title
 if route in headlines:s=re.sub(r'<h1>.*?</h1>','<h1>'+headlines[route]+'</h1>',s,count=1,flags=re.S)
 s=s.replace('noindex,nofollow','index,follow').replace('Staging version · 9 December 2026','Updated 9 December 2026')
 s=s.replace('Official enquiry contacts are being confirmed for this preview.','Speak directly with LAT by email or WhatsApp.').replace('You can prepare and copy your journey enquiry now.','<a class="contact-link" href="mailto:info@luminaryadventurestz.com">info@luminaryadventurestz.com</a><a class="contact-link" href="tel:+255747133654">+255 747 133 654</a>')
 s=s.replace('About this preview','About this website').replace('This privacy notice describes the website’s current functionality. LAT’s business contact and any additional retention details must be confirmed before public launch.','This notice describes the website’s current functionality. For privacy requests, email info@luminaryadventurestz.com. Enquiries received directly are used to respond to your request and discuss travel arrangements; ask LAT about retention or deletion of your correspondence.')
 s=s.replace('<h2>Publication status</h2><p>These are website-use terms for the staging build. Company legal details and the approved booking and cancellation terms remain subject to LAT review before public release.</p>','<h2>Contact and booking terms</h2><p>Contact info@luminaryadventurestz.com with questions. These website-use terms do not replace the specific terms in your travel proposal. Ask LAT for the applicable booking and cancellation terms before committing to a journey.</p>')
 s=s.replace('Every great journey begins <br>with a conversation.','Tanzania Awaits.').replace('Extraordinary journeys. <br>Entirely your own.','Extraordinary Journeys.').replace('A little inspiration <br>for the journey ahead.','From the Journal.').replace('Nature writes <br>the itinerary.','Nature in Motion.')
 msg=quote('Hello Luminary Adventures Tanzania, I would like to enquire about '+context+'. Please advise on options and availability.')
 wa='https://wa.me/255747133654?text='+msg
 mail='mailto:info@luminaryadventurestz.com?subject='+quote('LAT enquiry: '+context)+'&amp;body='+msg
 direct=f'<div class="direct-enquiry"><a href="{wa}" target="_blank" rel="noopener">WhatsApp LAT</a><a href="{mail}">Email LAT</a></div>'
 s=s.replace('</nav></header>',f'<a class="header-whatsapp" href="{wa}" target="_blank" rel="noopener" aria-label="Enquire with LAT on WhatsApp">WhatsApp</a></nav></header>')
 s=s.replace('</main>',direct+'</main>')
 s=s.replace('<span id="footer-contact"></span>','<span id="footer-contact"><a href="mailto:info@luminaryadventurestz.com">info@luminaryadventurestz.com</a><a href="https://wa.me/255747133654">WhatsApp +255 747 133 654</a></span>')
 s=s.replace('</body>',f'<div class="mobile-contact"><a href="{wa}" target="_blank" rel="noopener">WhatsApp</a><a href="/plan-your-journey/">Plan your journey</a></div></body>')
 p.write_text(s)
(D/'robots.txt').write_text('User-agent: *\nDisallow: /admin\nDisallow: /api/admin/\nSitemap: https://luminary-adventures-tanzania-v2.branddevelopmentamaz.chatgpt.site/sitemap.xml\n')
