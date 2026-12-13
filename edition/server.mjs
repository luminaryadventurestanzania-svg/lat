const privateHeaders={'cache-control':'no-store','x-robots-tag':'noindex, nofollow','x-content-type-options':'nosniff'}
const reply=(data,status=200)=>Response.json(data,{status,headers:privateHeaders})
const fail=(message,status=400)=>reply({error:message},status)
const visible=state=>Object.fromEntries(Object.entries(state.images).filter(([,v])=>v.current).map(([key,v])=>[key,v.current]))
const allowed=(req,env)=>!!req.headers.get('oai-authenticated-user-id')&&!!env.LAT_ADMIN_EMAIL&&req.headers.get('oai-authenticated-user-email')?.trim().toLowerCase()===env.LAT_ADMIN_EMAIL.toLowerCase().trim()
async function read(bucket){
 const object=await bucket.get('studio/state.json')
 return [object?await object.json():{images:{},revision:0},object?.etag]
}
function dimensions(b){
 if(b[0]!==255||b[1]!==216||b.at(-2)!==255||b.at(-1)!==217)return false
 let valid=false
 for(let i=2;i+9<b.length;){
 if(b[i]!==255)return false
 const marker=b[i+1],size=b[i+2]*256+b[i+3]
 if(size<2||i+size+2>b.length)return false
 if(marker===192||marker===194){
 const h=b[i+5]*256+b[i+6],w=b[i+7]*256+b[i+8]
 valid=w>=350&&h>=300&&Math.max(w,h)<=2600
 }
 if(marker===218)return valid
 i+=2+size
 }
 return false
}
async function handle(req,env){
 const url=new URL(req.url),p=url.pathname,admin=p==='/admin'||p==='/admin/',api=p==='/api/admin/media'
 if(p==='/director'||p==='/director/'||p==='/api/director')return insights(req,env,p)
 if(p==='/api/measure')return count(req,env)
 if(admin||api){
 if(!allowed(req,env)){
 if(admin&&!req.headers.get('oai-authenticated-user-id'))return new Response(null,{status:302,headers:{...privateHeaders,location:'/signin-with-chatgpt?return_to=%2Fadmin'}})
 return fail('Administrator access required.',403)
 }
 if(admin)return new Response(studio,{headers:{...privateHeaders,'content-type':'text/html; charset=utf-8','content-security-policy':"default-src 'self'; script-src 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' blob:; frame-ancestors 'none'; base-uri 'none'"}})
 }
 if(!api&&p!=='/api/photos'&&!p.startsWith('/media/'))return env.ASSETS?env.ASSETS.fetch(req):new Response('Not found',{status:404})
 if(!env.BUCKET)return fail('Media storage is not connected.',503)
 const bucket=env.BUCKET
 if(p.startsWith('/media/')){
 if(req.method!=='GET'||!/^\/media\/[a-f0-9-]{36}$/.test(p))return fail('Missing photo',404)
 const [state]=await read(bucket)
 if(!Object.values(visible(state)).some(photo=>p==='/media/'+photo.id))return fail('Missing photo',404)
 const file=await bucket.get('photos/'+p.slice(7))
 return file?new Response(file.body,{headers:{'content-type':'image/jpeg','x-content-type-options':'nosniff','cache-control':'private, max-age=300'}}):fail('Missing photo',404)
 }
 const [state,etag]=await read(bucket)
 if(p==='/api/photos')return reply(visible(state))
 if(req.method==='GET')return reply({slots,...state})
 if(req.method!=='POST'||req.headers.get('origin')!==url.origin||req.headers.get('x-lat-action')!=='edit')return fail('Request denied.',403)
 const length=Number(req.headers.get('content-length'))
 if(!length||length>5200000)return fail('Choose a smaller photograph.',413)
 const form=await req.formData(),key=form.get('key'),action=form.get('action')
 if(!Object.hasOwn(slots,key))return fail('Unknown image slot.')
 if(String(state.revision)!==form.get('revision'))return fail('Another editor changed the site. Refresh before retrying.',409)
 const entry=state.images[key]||{current:null}
 let uploaded
 if(action==='restore'){
 if(!Object.hasOwn(entry,'previous'))return fail('No previous version.')
 state.images[key]={current:entry.previous,previous:entry.current}
 }else if(action==='publish'){
 const alt=String(form.get('alt')||'').trim()
 const crop=JSON.parse(form.get('crop')||'null')
 if(!alt||alt.length>180||!Array.isArray(crop)||crop.length!==4||!crop.every(x=>Number.isInteger(x)&&x>=0&&x<=100))return fail('Check the description and crops.')
 const file=form.get('photo')
 if(!file||file.type!=='image/jpeg'||file.size>5000000)return fail('Use a JPEG below 5 MB.')
 const bytes=new Uint8Array(await file.arrayBuffer())
 if(!dimensions(bytes))return fail('Invalid photograph or unsupported dimensions.')
 uploaded=crypto.randomUUID()
 await bucket.put('photos/'+uploaded,bytes)
 state.images[key]={current:{id:uploaded,alt,desktop:crop.slice(0,2),mobile:crop.slice(2)},previous:entry.current}
 }else return fail('Unsupported action.')
 state.revision++
 const saved=await bucket.put('studio/state.json',JSON.stringify(state),{onlyIf:etag?{etagMatches:etag}:{etagDoesNotMatch:'*'}})
 if(!saved){
 if(uploaded)await bucket.delete('photos/'+uploaded)
 return fail('Another editor published first. Reload the page.',409)
 }
 return reply({slots,...state})
}
export default {async fetch(req,env){
 try{return await handle(req,env)}catch{return fail('Unable to complete this request. Check your file or refresh.',500)}
}}
