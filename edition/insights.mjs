const events=['view','planner','whatsapp','email']
const dayKey=offset=>new Date(Date.now()+10800000-offset*86400000).toISOString().slice(0,10)
async function count(req,env){
 if(req.method!=='POST'||req.headers.get('origin')!==new URL(req.url).origin||req.headers.get('x-lat-measure')!=='opt-in'||req.headers.get('sec-gpc')==='1')return fail('Denied',403)
 const length=Number(req.headers.get('content-length'))
 if(!length||length>256)return fail('Invalid size')
 const {path,event}=await req.json()
 const index=pages.findIndex(item=>item.path===path)
 if(index<0||!events.includes(event))return fail('Invalid event')
 const key='counts/'+dayKey(0)+'.json'
 for(let n=0;n<3;n++){
 const record=await env.BUCKET.get(key),data=record?await record.json():{}
 data[index]??={}
 data[index][event]=(data[index][event]||0)+1
 const saved=await env.BUCKET.put(key,JSON.stringify(data),{onlyIf:record?{etagMatches:record.etag}:{etagDoesNotMatch:'*'}})
 if(saved)return new Response(null,{status:204})
 }
 return fail('Busy',503)
}
async function insights(req,env,p){
 const isPage=p==='/director'||p==='/director/'
 if(!req.headers.get('oai-authenticated-user-id')&&isPage)return new Response(null,{status:302,headers:{...privateHeaders,location:'/signin-with-chatgpt?return_to=%2Fdirector'}})
 if(!req.headers.get('oai-authenticated-user-id')||!env.LAT_DIRECTOR_EMAIL?.trim()||req.headers.get('oai-authenticated-user-email')?.trim().toLowerCase()!==env.LAT_DIRECTOR_EMAIL.trim().toLowerCase())return fail('Director access required.',403)
 if(req.method!=='GET')return fail('Read only',405)
 if(isPage)return new Response(directorPage,{headers:{...privateHeaders,'content-type':'text/html; charset=utf-8','content-security-policy':"default-src 'self'; script-src 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' blob:; frame-ancestors 'none'; base-uri 'none'"}})
 if(!env.BUCKET)return fail('Storage unavailable',503)
 const [state]=await read(env.BUCKET)
 const days=Number(new URL(req.url).searchParams.get('days')||7)
 if(![7,30].includes(days))return fail('Select 7 or 30 days')
 const rows=pages.map(page=>({...page,view:0,plannerClicks:0,whatsapp:0,email:0}))
 const daily=await Promise.all(Array.from({length:days},async(_,i)=>{
 const date=dayKey(i),file=await env.BUCKET.get('counts/'+date+'.json')
 return {date,counts:file?await file.json():{}}
 }))
 for(const {counts} of daily)for(const [index,entry] of Object.entries(counts)){
 if(!rows[index])continue
 for(const event of events)rows[index][event==='planner'?'plannerClicks':event]+=entry[event]||0
 }
 return reply({from:daily.at(-1).date,to:daily[0].date,rows,revision:state.revision,images:Object.entries(slots).map(([key,v])=>{
 const current=state.images[key]?.current
 return {key,page:v.page,src:current?'/media/'+current.id:v.src,alt:current?.alt||v.alt,changed:!!current}
 })})
}
