const data=require('world-atlas/countries-10m.json')
const t=require('topojson-client')
const tz=t.feature(data,data.objects.countries.geometries.find(g=>g.id==='834'))
require('fs').writeFileSync('dist/client/tanzania.json',JSON.stringify(tz,(k,v)=>typeof v==='number'?+v.toFixed(5):v))
// Retain complete lake polygons intersecting the East African map window.
const lakeSet=require('@geo-maps/earth-lakes-1km')().geometries[0].coordinates
const water=lakeSet.filter(rings=>rings[0].some(([x,y])=>x>=28&&x<=42&&y>=-13&&y<=1))
const fs=require('fs')
fs.writeFileSync('dist/client/lakes.json',JSON.stringify({type:'Feature',properties:{source:'OpenStreetMap contributors via @geo-maps/earth-lakes-1km 0.6.0',license:'https://opendatacommons.org/licenses/odbl/1.0/'},geometry:{type:'MultiPolygon',coordinates:water}}))
fs.copyFileSync(require.resolve('@geo-maps/earth-lakes-1km/LICENSE'),'dist/client/geo-maps-LICENSE.txt')
