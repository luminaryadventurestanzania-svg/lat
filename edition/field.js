(()=>{
const $=s=>document.querySelector(s),days=$('#days')
if(days)days.onclick=()=>{
 const expand=days.getAttribute('aria-expanded')!=='true'
 document.querySelectorAll('.itinerary details').forEach(d=>d.open=expand)
 days.setAttribute('aria-expanded',expand);days.textContent=expand?'Collapse all days':'Show all days'
}
const buttons=[...document.querySelectorAll('[data-point]')],markers=[],reduce=matchMedia('(prefers-reduced-motion:reduce)').matches
let map
function focusPlace(i,move){
 const [name,x,y,desc,id]=fieldPlaces[i]
 $('#place').innerHTML='<p>'+desc+'</p><a href="https://mapcarta.com/'+id+'">'+name+' · '+Math.abs(y)+'° S, '+x+'° E</a>'
 buttons.forEach(b=>b.setAttribute('aria-pressed',+b.dataset.point===i))
 markers.forEach(([k,b])=>{b.setAttribute('aria-pressed',i===k);b.querySelector('b').hidden=k!==i})
 if(move&&map)map.easeTo({center:[x,y],zoom:6.6,duration:reduce?0:650})
}
buttons.forEach(b=>b.onclick=()=>focusPlace(+b.dataset.point,true))
focusPlace(+buttons[0].dataset.point,false)
try{
 map=new maplibregl.Map({container:'locatorMap',style:{version:8,sources:{country:{type:'geojson',data:'/tanzania.json'}},layers:[{id:'land',type:'fill',source:'country',paint:{'fill-color':'#dc926a','fill-opacity':.65}},{id:'edge',type:'line',source:'country',paint:{'line-color':'#fff1d7','line-dasharray':[1,2],'line-width':1.6}}]},attributionControl:false,scrollZoom:false,dragRotate:false,renderWorldCopies:false,minZoom:3,maxZoom:9})
 const reset=()=>map.fitBounds([[29.3,-11.8],[40.6,-.9]],{padding:32,duration:0})
 reset();$('#resetMap').onclick=reset
 if(buttons.length>1){
 const bounds=new maplibregl.LngLatBounds()
 buttons.forEach(b=>bounds.extend(fieldPlaces[+b.dataset.point].slice(1,3)))
 map.fitBounds(bounds,{padding:60,duration:0,maxZoom:7.2})
 }
 buttons.forEach(b=>{
 const i=+b.dataset.point,[name,x,y]=fieldPlaces[i],el=document.createElement('button')
 el.className='pin'+(x>38?' left':'');el.setAttribute('aria-label',name);el.innerHTML='<span class="mi" aria-hidden="true">&#xe0c8;</span><b>'+name+'</b>'
 el.onclick=()=>focusPlace(i,true)
 new maplibregl.Marker({element:el}).setLngLat([x,y]).addTo(map);markers.push([i,el])
 })
 focusPlace(+buttons[0].dataset.point,false)
}catch{$('#locatorMap').hidden=true;$('#resetMap').hidden=true}
})()
