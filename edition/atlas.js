function addWater(map){
 map.addSource('lakes',{type:'geojson',data:'/lakes.json'})
 map.addLayer({id:'water',source:'lakes',type:'fill',paint:{'fill-color':'#607f79','fill-opacity':.9,'fill-outline-color':'#e2d4b5'}})
 const markZoom=()=>map.getContainer().classList.toggle("wideArea",map.getZoom()<5.6)
 markZoom();map.on("zoom",markZoom)
 map.addControl(new maplibregl.ScaleControl({maxWidth:88,unit:'metric'}),'bottom-right')
 const element=map.getContainer()
 const tools=document.createElement('div')
 tools.className='zoomTools'
 for(const [label,sign,step] of [['Zoom in','+',1],['Zoom out','−',-1]]){
 const button=document.createElement('button')
 button.type='button';button.setAttribute('aria-label',label);button.textContent=sign
 button.onclick=()=>map.zoomTo(map.getZoom()+step,{duration:matchMedia('(prefers-reduced-motion:reduce)').matches?0:230})
 tools.append(button)
 }
 element.parentElement.append(tools)
}
