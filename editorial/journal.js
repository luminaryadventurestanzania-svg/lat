(()=>{
const $=s=>document.querySelector(s), all=s=>Array.from(document.querySelectorAll(s))
const dialog=$('#contents')
$('#openAtlas').onclick=()=>dialog.showModal()
dialog.querySelector('button').onclick=()=>dialog.close()
all('#contents nav a').forEach((a,i)=>{
 a.onfocus=a.onmouseenter=()=>all('#contents img').forEach((im,j)=>im.classList.toggle('on',i===j))
})
if(!$('.cover'))return
const reduced=matchMedia('(prefers-reduced-motion: reduce)').matches
let index=0,playing=!reduced
const [prev,next,pause]=$('.pager').querySelectorAll('button')
function playback(on){
 playing=on
 pause.firstElementChild.textContent=on?'\ue034':'\ue037'
 pause.setAttribute('aria-label',on?'Pause slideshow':'Play slideshow')
}
function move(dir){
 index=(index+dir+3)%3
 all('.cover img').forEach((el,i)=>{el.classList.toggle('on',index===i);el.setAttribute('aria-hidden',index!==i)})
 $('.pager>span').textContent='0'+(index+1)+' / 03'
}
move(0);playback(playing)
prev.onclick=()=>{playback(false);move(-1)}
next.onclick=()=>{playback(false);move(1)}
pause.onclick=()=>playback(!playing)
setInterval(()=>{if(playing&&!document.hidden&&!dialog.open)move(1)},8000)
// WGS84 representative points. The Manyara point is South Gate, Zanzibar is Stone Town.
const places=[
 ['Arusha',36.678,-3.4411,'Start here to plan a northern safari with George.','32341684'],
 ['Tarangire',36.0802,-4.1247,'Watch for elephants along the Tarangire River.','Tarangire_National_Park'],
 ['Lake Manyara',35.79037,-3.48121,'South Gate marks the southern end of this lakeside park.','N8504192417'],
 ['Ngorongoro',35.58333,-3.16667,'Look down into the crater before descending to the grasslands.','12648894'],
 ['Serengeti',34.5667,-2.3328,'Plan a long morning on the plains with time to follow the herds.','Serengeti_National_Park'],
 ['Kilimanjaro',37.3585,-3.0643,'Explore the mountain from forest trails to the high slopes.','Mount_Kilimanjaro'],
 ['Zanzibar',39.19,-6.1627,'Start in Stone Town before heading to the beach.','Stone_Town']]
const coords=i=>places[i].slice(1,3)
let map,explore=false
function select(i,focus=true){
 const [name,x,y,copy,source]=places[i]
 all('[data-place],.pin').forEach(b=>b.setAttribute('aria-pressed',b.title===name))
 $('#detail').innerHTML='<h3>'+name+'</h3><p>'+copy+'</p><small><a href="https://mapcarta.com/'+source+'">'+Math.abs(y)+'° S · '+x+'° E</a></small><a class="ink" href="'+(i?'/destinations/'+name.toLowerCase().replace(' ','-')+'/':'/safaris/northern-tanzania/')+'">Explore '+(i?name:'northern safaris')+'</a><a class="ink" href="https://wa.me/255747133654?text='+encodeURIComponent('Hello LAT, I would like to plan a journey including '+name+'.')+'">Enquire</a>'
 const slot=['field','north','forest','lion','migration','peak','coast'][i]
 const photo=$('[data-slot="'+slot+'"]').cloneNode()
 photo.removeAttribute('aria-hidden')
 photo.removeAttribute('data-slot')
 const figure=document.createElement('figure')
 figure.innerHTML='<figcaption>LAT collection · '+photo.alt+'</figcaption>'
 figure.prepend(photo)
 $('#detail').append(figure)
 if(map&&focus){mode(true);map.flyTo({center:[x,y],zoom:8,duration:reduced?0:750})}
}
places.forEach(([name],i)=>{
 const b=document.createElement('button');b.dataset.place=i;b.textContent=b.title=name;b.onclick=()=>select(i);$('#places').append(b)
})
select(0,false)
function mode(on){
 explore=on
 $('#mode').textContent=on?'Editorial Map':'Explorer Map'
 for(const k of ['dragPan','scrollZoom','touchZoomRotate','doubleClickZoom','keyboard'])map[k][on?'enable':'disable']()
 if(!on)map.fitBounds([coords(4),coords(6)],{padding:56,duration:0})
}
function init(){
 try{
 map=new maplibregl.Map({container:'map',style:{version:8,sources:{},layers:[]},attributionControl:false,renderWorldCopies:false,dragRotate:false})
 mode(false)
 $('#mode').onclick=()=>mode(!explore)
 places.forEach(([name],i)=>{
 const b=document.createElement('button');b.className='pin '+['','down','left','up','','up','left'][i];b.title=name;b.setAttribute('aria-label',name);b.innerHTML='<span class="mi" aria-hidden="true">&#xe0c8;</span><b>'+name+'</b>';b.onclick=()=>select(i)
 new maplibregl.Marker({element:b}).setLngLat(coords(i)).addTo(map)
 })
 select(0,false)
 map.on('load',()=>{
 for(const [id,ids] of [['north',[0,1,2,3,4]],['east',[5,0,6]]]){
 map.addSource(id,{type:'geojson',data:{type:'Feature',properties:{},geometry:{type:'LineString',coordinates:ids.map(coords)}}})
 map.addLayer({id,type:'line',source:id,layout:{'line-cap':'round','line-join':'round'},paint:{'line-color':'#fff4dc','line-width':2,...(id==='east'?{'line-dasharray':[0.1,3]}:{})}})
 }
 })
 map.on('resize',()=>{if(!explore)mode(false)})
 }catch{map=null;$('#paper').hidden=true;$('.geo').style.display='block'}
}
init()
})()
