// The public preview uses a per-tab store and a fixed set of renderers.
// No account credentials, network requests or third-party programs.
import {types,valid} from './catalog.js'
import {sampleStatuses,validStatuses,updateStatus} from './status.js'

const key='dnh.riff.preview.1'
const people=[['kevin','Kevin T.N'],['mina','Mina Chen'],['linh','Linh Nguyen'],['sam','Sam Rivera'],['theo','Theo Park']].map(([id,name])=>({id,name}))
const known=id=>people.some(p=>p.id===id)
const slug=id=>typeof id==='string'&&/^[a-z0-9-]{1,64}$/.test(id)
const check=(ok,msg='This demo item is unavailable.')=>{if(!ok)throw Object.assign(new Error(msg),{status:400})}
const seed=[
 ['tidal-bloom','theo','bloom','Tidal Bloom',{petals:22,twist:32,palette:'Ocean'},'petal-lab'],
 ['pocket-disco','mina','drums','Pocket Disco',{bpm:128,rows:[17,76,170,8]},'beat-blocks'],
 ['cloud-hop','sam','sky'],['beat-blocks','theo','drums'],['petal-lab','linh','bloom'],
 ['tomato-time','mina','focus'],['flip-friends','sam','pairs'],
 ['midnight-loop','linh','keys','Midnight Loop',{notes:[4,2,1,0,null,1,3,1],tone:'Neon'},'pocket-keys'],
 ['pocket-keys','mina','keys']
].map(([id,owner,kind,title,config,parent])=>({id,owner,kind,title:title||types[kind].name,config:config||types[kind].defaults,parent,description:types[kind].desc,terms:1,remix:true}))
function restore(){
 try{
  const data=JSON.parse(sessionStorage.getItem(key))
  if(data && (data.actor===null||known(data.actor)) && Array.isArray(data.links) &&
    [data.posts,data.drafts].every(list=>Array.isArray(list)&&list.every(p=>slug(p.id)&&(!p.parent||slug(p.parent))&&
    (known(p.owner)||p.owner===null)&&typeof p.kind==='string'&&valid(p.kind,p.config)&&
    typeof p.title==='string'&&typeof p.description==='string'&&Number.isSafeInteger(p.rev??0))))return data
 }catch{}
 return {actor:'kevin',posts:structuredClone(seed),drafts:[],links:[]}
}
let data=restore()
if(!validStatuses(data.statuses,known,slug))data.statuses=sampleStatuses()
function persist(){try{sessionStorage.setItem(key,JSON.stringify(data))}catch{
 document.querySelector('.preview-strip span').textContent='Demo only · Refresh clears edits'
}}
document.querySelector('#reset-demo').onclick=()=>{
 if(!confirm('Clear the changes in this demo tab?'))return
 try{sessionStorage.removeItem(key)}catch{}
 history.replaceState(null,'',location.pathname)
 location.reload()
}
const get=id=>data.posts.find(p=>p.id===id)
const active=p=>{
 const seen=new Set()
 while(p&&!p.hidden&&!seen.has(p.id)){
  if(!p.parent)return true
  seen.add(p.id)
  p=get(p.parent)
 }
 return false
}
function present(p){
 const likes=data.links.filter(l=>l.id===p.id&&l.action==='like')
 const own=action=>data.links.some(l=>l.actor===data.actor&&l.id===p.id&&l.action===action)
 const parent=get(p.parent)
 return {...p,source:parent&&{title:parent.title,owner:parent.owner},cover:p.config,
  children:data.posts.filter(k=>k.parent===p.id&&!k.hidden).map(k=>k.id),
  likes:likes.length,liked:own('like'),saved:own('save')}
}
const snapshot=()=>({actor:data.actor,people,statuses:data.statuses,posts:data.posts.filter(active).map(present),
 drafts:data.drafts.filter(d=>d.owner===data.actor),hidden:data.posts.filter(p=>p.hidden&&p.owner===data.actor)})
function change(a){
 const {actor}=data
 check(known(actor),'Select a demo profile first.')
 const p=get(a.id),d=data.drafts.find(d=>d.id===a.id&&d.owner===actor)
 switch(a.action){
 case 'like':case 'save':
  check(active(p))
  data.links=data.links.filter(l=>l.actor!==actor||l.action!==a.action||l.id!==p.id)
  if(a.on)data.links.push({actor,action:a.action,id:p.id})
  return
 case 'saveDraft':{
  check(!a.id||(d&&a.rev===d.rev))
  check(valid(a.kind,a.config)&&a.title.trim()&&a.title.length<=50&&a.description.length<=180)
  const record={id:d?.id||crypto.randomUUID(),rev:(d?.rev||0)+1,owner:actor,kind:a.kind,
   title:a.title,description:a.description,config:a.config,remix:!!a.remix,parent:a.parent,terms:a.terms}
  if(d)Object.assign(d,record)
  else data.drafts.unshift(record)
  return {id:record.id,rev:record.rev}
 }
 case 'discard':
  check(d);data.drafts=data.drafts.filter(x=>x!==d);return
 case 'publish':{
  check(d&&d.rev===a.rev)
  if(d.parent){
   const parent=get(d.parent)
   check(active(parent)&&parent.remix&&parent.terms===d.terms,'The original has changed. Start a new remix.')
  }
  const id=crypto.randomUUID()
  data.posts.unshift({...d,id,terms:1,custom:true})
  updateStatus(data,{action:'postStatus',app:id,text:(d.parent?'I remixed ':'I made ')+d.title+'. Give it a try!'},id=>active(get(id)))
  data.drafts=data.drafts.filter(x=>x!==d)
  return {id}
 }
 case 'rights':
  check(p&&p.owner===actor&&a.terms===p.terms)
  p.hidden=!!a.hidden;p.remix=!!a.remix;p.terms++;return
 default:check(false)
 }
}
// Custom links carry validated template settings only. No user text or profile data.
export function linkFor(post){
 const root=location.origin+location.pathname
 if(!post.custom)return root+'#app/'+post.id
 const p=get(post.id)
 return root+'#try/'+encodeURIComponent(JSON.stringify([p.kind,p.config]))
}
function receive(payload){
 let tuple
 try{if(payload.length<1050)tuple=JSON.parse(decodeURIComponent(payload))}catch{}
 const [kind,config]=Array.isArray(tuple)?tuple:[]
 check(typeof kind==='string'&&valid(kind,config),'This link does not contain valid app settings.')
 const found=data.posts.find(p=>p.owner===null&&p.kind===kind&&JSON.stringify(p.config)===JSON.stringify(config))
 if(found)return found.id
 const id=crypto.randomUUID()
 data.posts.unshift({id,kind,config,owner:null,custom:true,terms:1,remix:true,
  title:types[kind].name+' · Shared settings',description:'Shared demo settings. The original title and profile stay private.'})
 return id
}
export async function api(route,a={}){
 let result
 switch(route){
 case 'feed':return structuredClone(snapshot())
 case 'open':{
  const p=get(a.id);check(active(p));return structuredClone(present(p))
 }
 case 'switch':check(a.actor===null||known(a.actor));data.actor=a.actor;break
 case 'draft':{
  const d=data.drafts.find(d=>d.owner===data.actor&&d.id===a.id);check(d);return structuredClone(d)
 }
 case 'command':result=change(structuredClone(a));break
 case 'status':result=updateStatus(data,a,id=>active(get(id)));break
 case 'import':result=receive(a.payload);break
 default:check(false)
 }
 persist()
 return result
}
