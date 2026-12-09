'use strict';
// Confirm these in site-config.json before public release.
const configPromise=fetch('/site-config.json').then(r=>r.json()).catch(()=>({contactsVerified:false}));
const header=document.querySelector('#site-header');
function scrollHeader(){header?.classList.toggle('scrolled',window.scrollY>40)}
scrollHeader();addEventListener('scroll',scrollHeader,{passive:true});
const mobile=document.querySelector('#mobile-menu'),nav=document.querySelector('#main-nav'),toggle=document.querySelector('#explore-toggle'),mega=document.querySelector('#explore-menu');
function closeMenus(){if(mega)mega.hidden=true;toggle?.setAttribute('aria-expanded','false');nav?.classList.remove('open');mobile?.setAttribute('aria-expanded','false')}
mobile?.addEventListener('click',()=>{const open=mobile.getAttribute('aria-expanded')!=='true';mobile.setAttribute('aria-expanded',String(open));nav.classList.toggle('open',open)});
toggle?.addEventListener('click',()=>{const open=toggle.getAttribute('aria-expanded')!=='true';toggle.setAttribute('aria-expanded',String(open));mega.hidden=!open});
document.addEventListener('keydown',e=>{if(e.key==='Escape'){const wasMega=toggle?.getAttribute('aria-expanded')==='true';closeMenus();(wasMega?toggle:mobile)?.focus()}});
document.addEventListener('click',e=>{if(!header?.contains(e.target))closeMenus()});
const slides=[...document.querySelectorAll('.slide')],dots=[...document.querySelectorAll('[data-slide]')],pause=document.querySelector('#pause-slides');let current=0,paused=matchMedia('(prefers-reduced-motion: reduce)').matches;
function showSlide(i){current=i;slides.forEach((s,n)=>s.classList.toggle('active',n===i));dots.forEach((d,n)=>{d.classList.toggle('selected',n===i);d.setAttribute('aria-pressed',String(n===i))})}
dots.forEach(d=>d.addEventListener('click',()=>{showSlide(Number(d.dataset.slide));paused=true;if(pause)pause.textContent='Play'}));
if(pause){pause.textContent=paused?'Play':'Pause';pause.addEventListener('click',()=>{paused=!paused;pause.textContent=paused?'Play':'Pause'})}
if(slides.length)setInterval(()=>{if(!paused&&!document.hidden)showSlide((current+1)%slides.length)},6500);
const form=document.querySelector('#planner');
if(form){const params=new URLSearchParams(location.search);for(const name of ['destination','style']){if(params.has(name)&&[...form.elements[name].options].some(x=>x.value===params.get(name)))form.elements[name].value=params.get(name)}
if(params.has('appointment'))form.elements.appointment.checked=true;
const appointment=document.querySelector('#appointment'),time=document.querySelector('#appointment-time');function updateAppointment(){time.hidden=!appointment.checked}updateAppointment();appointment.addEventListener('change',updateAppointment);
const message=document.querySelector('#message');
form.addEventListener('submit',async e=>{e.preventDefault();if(!form.reportValidity())return;const data=new FormData(form),name=String(data.get('name')).trim();if(!name){form.elements.name.setCustomValidity('Please enter your name.');form.elements.name.reportValidity();return}const cfg=await configPromise;
message.value=['Hello Luminary Adventures Tanzania,','',`My name is ${name}. I would like to discuss a Tanzania journey.`, `Travel month: ${data.get('month')||'Flexible'}`,`Destination: ${data.get('destination')||'Please advise'}`,`Travellers: ${data.get('travellers')}`,`Duration: ${data.get('duration')}`,`Travel style: ${data.get('style')}`,`Interests: ${data.getAll('interests').join(', ')||'Open to suggestions'}`,params.has('safari')?`Journey inspiration: ${params.get('safari')}`:'',params.has('interest')?`Experience of interest: ${params.get('interest')}`:'',data.get('appointment')?`Appointment request: ${data.get('appointmentTime')||'Please suggest a suitable time.'}`:'',data.get('notes')?`Additional details: ${data.get('notes')}`:'','Please advise on suitable options, availability and next steps.'].filter(x=>x!=='').join('\n');
const actions=document.querySelector('#send-actions');actions.replaceChildren();if(cfg.contactsVerified){const mail=document.createElement('a'),wa=document.createElement('a');mail.className=wa.className='button';mail.textContent='Open email draft';wa.textContent='Open WhatsApp';wa.target='_blank';wa.rel='noopener';function updateLinks(){mail.href='mailto:'+cfg.email+'?subject='+encodeURIComponent('My Tanzania journey enquiry')+'&body='+encodeURIComponent(message.value);wa.href='https://wa.me/'+cfg.whatsapp+'?text='+encodeURIComponent(message.value)}updateLinks();message.oninput=updateLinks;actions.append(mail,wa)}else{const note=document.createElement('p');note.textContent='Email and WhatsApp handoffs will be enabled after LAT confirms its official contacts. You can copy your prepared message below.';actions.append(note)}
document.querySelector('#prepared').hidden=false;document.querySelector('#prepared').scrollIntoView({behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'instant':'smooth',block:'start'});});
form.elements.name.addEventListener('input',()=>form.elements.name.setCustomValidity(''));
document.querySelector('#copy-message').addEventListener('click',async()=>{try{await navigator.clipboard.writeText(message.value);document.querySelector('#copy-status').textContent='Copied. Your enquiry has not been sent.'}catch{message.focus();message.select();document.querySelector('#copy-status').textContent='Please copy the selected message using your device’s copy command.'}});
}
configPromise.then(c=>{if(!c.contactsVerified)return;for(const id of ['contact-details','footer-contact']){const box=document.getElementById(id);if(!box)continue;box.replaceChildren();const email=document.createElement('a');email.href='mailto:'+c.email;email.textContent=c.email;email.className='contact-link';const wa=document.createElement('a');wa.href='https://wa.me/'+c.whatsapp;wa.textContent='WhatsApp '+c.phoneDisplay;wa.className='contact-link';wa.target='_blank';wa.rel='noopener';box.append(email,wa)}});
