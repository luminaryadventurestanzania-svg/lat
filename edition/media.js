(async()=>{
 try{
 const res=await fetch('/api/photos',{cache:'no-store'})
 if(!res.ok)return
 const photos=await res.json(),small=matchMedia('(max-width:700px)')
 function update(){
 for(const img of document.querySelectorAll('img[data-slot],img[data-copy]')){
 const photo=photos[img.dataset.slot||img.dataset.copy]
 if(!photo)continue
 img.removeAttribute('srcset')
 img.src='/media/'+photo.id
 img.alt=photo.alt
 img.style.objectPosition=(small.matches?photo.mobile:photo.desktop).map(x=>x+'%').join(' ')
 if(img.dataset.copy)img.nextElementSibling.textContent='LAT collection · '+photo.alt
 }}
 update()
 small.addEventListener('change',update)
 }catch{}
})()
