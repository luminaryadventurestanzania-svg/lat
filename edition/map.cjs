const data=require('world-atlas/countries-10m.json')
const t=require('topojson-client')
const tz=t.feature(data,data.objects.countries.geometries.find(g=>g.id==='834'))
require('fs').writeFileSync('dist/client/tanzania.json',JSON.stringify(tz,(k,v)=>typeof v==='number'?+v.toFixed(5):v))
