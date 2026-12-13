// Statuses and their replies belong to the same tab as the demo profiles.
export const reactions=['❤️','😂','🔥','👏']
const seeds=[
 ['linh','Có ai cũng mở tủ lạnh lần thứ ba với hy vọng lần này nó vừa cập nhật món mới không? 😭',null,{sam:1,mina:1,theo:0},[['sam','Tủ nhà mình cứ báo hết dung lượng.']]],
 ['sam','My high score is 8. My excuse is that the bird and I have different career goals. 🐥','cloud-hop',{theo:1,mina:2},[]],
 ['mina','Tonight’s plan was one quiet piano loop. Now the neighbours are suggesting chord changes. 🎹','pocket-keys',{linh:3},[]],
 ['theo','My cat has been sitting on the keyboard for ten minutes. Still a cleaner first draft than mine.',null,{sam:1,linh:0},[]],
 ['linh','Một bông hoa tặng những ai hôm nay vẫn chưa được ai tặng hoa 🌻','tidal-bloom',{mina:0,theo:3},[]]
]
export function sampleStatuses(){
 return seeds.map(([owner,text,app,votes,comments],i)=>({
  id:'sample-'+i,owner,text,app,votes:{...votes},sample:true,
  replies:comments.map(([owner,text],j)=>({owner,text,id:'reply-'+j}))
 }))
}
export function validStatuses(items,known,slug){
 const message=(m,max)=>m&&slug(m.id)&&known(m.owner)&&typeof m.text==='string'&&m.text.length<=max
 return Array.isArray(items)&&items.every(p=>message(p,500)&&(!p.app||slug(p.app))&&
  Array.isArray(p.replies)&&p.replies.every(r=>message(r,280))&&p.votes&&
  Object.entries(p.votes).every(([owner,i])=>known(owner)&&Number.isInteger(i)&&i>=0&&i<reactions.length))
}
export function updateStatus(data,a,available){
 const who=data.actor
 const own=p=>p&&p.owner===who
 const check=(ok,msg='This post is unavailable.')=>{if(!ok)throw Object.assign(new Error(msg),{status:400})}
 const message=limit=>{
  check(typeof a.text==='string'&&a.text.trim()&&a.text.length<=limit,'Write something first.')
  return a.text.trim()
 }
 check(who,'Choose a profile first.')
 const p=data.statuses.find(x=>x.id===a.id)
 if(a.action==='postStatus'){
  check(!a.app||available(a.app),'Choose an available app.')
  const entry={owner:who,id:crypto.randomUUID(),app:a.app||null,text:message(500),votes:{},replies:[],time:Date.now()}
  data.statuses.unshift(entry)
  return entry.id
 }
 check(p)
 switch(a.action){
  case 'editStatus':check(own(p));p.text=message(500);p.edited=true;break
  case 'removeStatus':check(own(p));data.statuses.splice(data.statuses.indexOf(p),1);break
  case 'react':
   check(Number.isInteger(a.index)&&a.index>=0&&a.index<reactions.length)
   if(p.votes[who]===a.index)delete p.votes[who]
   else p.votes[who]=a.index
   break
  case 'reply':
   p.replies.push({owner:who,id:crypto.randomUUID(),text:message(280)})
   break
  case 'removeReply':{
   const r=p.replies.find(x=>x.id===a.replyId)
   check(own(r));p.replies.splice(p.replies.indexOf(r),1);break
  }
  default:check(false)
 }
}
