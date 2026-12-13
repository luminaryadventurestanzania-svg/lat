(()=>{
 const form=document.getElementById('planner'),params=new URLSearchParams(location.search)
 const journeys={'northern-tanzania':'The Northern Explorer','migration-journey':'In the Rhythm of the Herds','safari-and-zanzibar':'From Savannah to Sea','family-safari':'Wild Wonder, Together'}
 const interests={'coastal-escapes':'Coast','photography':'Photography','mountain-adventures':'Mountains','wildlife-safaris':'Wildlife'}
 const box=document.getElementById('context')
 const safari=journeys[params.get('safari')],interest=interests[params.get('interest')]
 if(typeof safari==='string'||typeof interest==='string'){
 box.hidden=false;box.textContent='Your inspiration · '+(typeof safari==='string'?safari:interest)
 }
 for(const check of form.querySelectorAll('[name=interests]'))if(check.value===interest)check.checked=true
 form.addEventListener('input',e=>{
 if(!e.target.closest('#prepared')){
 document.querySelector('#prepared').hidden=true
 document.querySelector('#send-actions').replaceChildren()
 document.getElementById('copy-status').textContent=''
 }
 })
})()
