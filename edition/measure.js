;(()=>{
 const footer=document.querySelector('.end')
 if(!footer||location.protocol==='file:'||navigator.globalPrivacyControl||navigator.doNotTrack==='1')return
 const toggle=document.createElement('button')
 toggle.className='measure-choice'
 footer.append(toggle)
 let enabled=false
 try{enabled=sessionStorage.getItem('lat-count')==='yes'}catch{return}
 function label(){
 toggle.textContent=enabled?'Stop counting my page views and link clicks':'Allow anonymous page and link counts for this tab'
 toggle.setAttribute('aria-pressed',String(enabled))
 }
 function record(event){
 if(!enabled)return
 const path=location.pathname.replace(/\/index\.html$/,'/').replace(/\/?$/,'/')
 fetch('/api/measure',{method:'POST',headers:{'X-LAT-Measure':'opt-in','Content-Type':'application/json'},body:JSON.stringify({event,path}),keepalive:true,credentials:'omit',referrerPolicy:'no-referrer'}).catch(()=>{})
 }
 toggle.onclick=()=>{
 enabled=!enabled
 if(enabled)sessionStorage.setItem('lat-count','yes')
 else sessionStorage.removeItem('lat-count')
 label();if(enabled)record('view')
 }
 document.addEventListener('click',e=>{
 const a=e.target.closest('a')
 if(!a||!enabled)return
 if(a.hostname==='wa.me')record('whatsapp')
 else if(a.protocol==='mailto:')record('email')
 else if(a.pathname==='/plan-your-journey/')record('planner')
 })
 label();record('view')
})()
