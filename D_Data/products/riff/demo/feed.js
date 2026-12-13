import {avatar,icon} from './icons.js'
import {artwork} from './art.js'
import {reactions} from './status.js'
import {api} from './preview.js'

const drafts=new Map()
const threads=new Set()
const replyDrafts=new Map()
let filter='All',previousActor
const stamp=p=>p.sample?'Sample post':Date.now()-p.time<60000?'Just now':new Date(p.time).toLocaleTimeString([],{hour:'2-digit',minute:'2-digit'})
const tabs=['All','Text only','With apps','Mine']
const prompts=['😂','🥲','🔥','✨','👀','💜','🙃','🍕']

export function feed({page,state,name,esc,requireAccount,toast,showError,query,clearSearch}){
 const {actor,posts,statuses}=state
 if(previousActor!==actor){filter='All';threads.clear();previousActor=actor}
 const app=id=>posts.find(p=>p.id===id)
 const draft=drafts.get(actor)||{text:'',app:''}
 drafts.set(actor,draft)
 if(!app(draft.app))draft.app=''
 const who=actor?name(actor).split(' ')[0]:'there'
 const appButton=(p,full=false)=>`<button class="feed-app ${full?'full':''}" data-action="open" data-id="${p.id}" aria-label="Open ${esc(p.title)}">
  <span class="feed-thumb">${artwork(p.kind,!!p.parent&&['keys','drums'].includes(p.kind),false,p.cover)}</span>
  <span class="app-label"><strong>${esc(p.title)}</strong><small>by ${esc(name(p.owner))}</small></span><span class="go-app">${icon('play',15)}${full?' Play':''}</span></button>`
 const picks=['petal-lab','tomato-time','flip-friends','pocket-keys'].map(app).filter(Boolean)
 const guest='<button class="pill black" data-action="accounts">Choose a demo profile</button>'
 const composer=actor?`<form id="composer" class="compose">
  <div class="write">${avatar(actor,43)}<textarea rows="2" maxlength="500" aria-label="Write a status" placeholder="What’s on your mind, ${esc(who)}?"></textarea></div>
  <div class="compose-actions"><div class="attach">${icon('plus',17)}<span>Attach app</span><select aria-label="Attach an app"><option value="">No app · text only</option>${posts.map(p=>`<option value="${p.id}">${esc(p.title)} · ${esc(name(p.owner))}</option>`).join('')}</select></div>
  <button type="button" class="smiles" aria-expanded="false" aria-label="Add an emoji" title="Add an emoji">☺</button>
  <small class="counter">0/500</small><button class="pill black send" type="submit" disabled>Post ${icon('right',16)}</button></div>
  <div class="picker" hidden>${prompts.map(x=>`<button type="button">${x}</button>`).join('')}</div></form>`:`<div class="compose">Want to post or join the conversation? ${guest}</div>`
 page.innerHTML=`<div class="feed-grid">
 <section class="stream"><h1>Feed <span aria-hidden="true">✳</span></h1>${composer}
 <div class="feed-tabs" aria-label="Filter posts">${tabs.map(x=>`<button data-tab="${x}">${x}</button>`).join('')}</div>
 <div class="timeline"></div></section>
 <aside class="feed-side">
 ${app('cloud-hop')?`<button class="spotlight" data-action="open" data-id="cloud-hop">${artwork('sky')}<span><strong>Cloud Hop</strong><b>Play ↗</b></span></button>`:''}
 <div class="picks"><h2>Apps to try</h2>${picks.map(p=>appButton(p)).join('')}<a href="#discover">Discover all apps →</a></div>
 <p>Try switching profiles to see both sides of a conversation. Posts and comments stay in this tab.</p></aside></div>`
 const form=page.querySelector('#composer'),timeline=page.querySelector('.timeline')
 function render(){
  for(const b of page.querySelectorAll('[data-tab]'))b.setAttribute('aria-pressed',String(b.dataset.tab===filter))
  const items=statuses.filter(p=>{
   if(filter==='Text only'&&p.app||filter==='With apps'&&!p.app||filter==='Mine'&&p.owner!==actor)return false
   return [p.text,name(p.owner),app(p.app)?.title].join(' ').toLowerCase().includes(query.trim().toLowerCase())
  })
  timeline.innerHTML=items.map(p=>{
   const open=threads.has(p.id),votes=Object.values(p.votes),attached=app(p.app)
   const replyKey=actor+':'+p.id
   return `<article class="status" data-post="${p.id}">
   <div class="author">${avatar(p.owner,41)}<div><strong>${esc(name(p.owner))}</strong><small>${esc(stamp(p))}${p.edited?' · Edited':''}</small></div>
   ${actor===p.owner?'<button data-op="edit">Edit</button><button data-op="removeStatus">Delete</button>':''}</div>
   <p class="status-text">${esc(p.text)}</p>
   ${attached?appButton(attached,true):p.app?'<small>App unavailable</small>':''}
   <div class="feedback">${reactions.map((emoji,i)=>{
    const n=votes.filter(x=>x===i).length
    return `<button data-op="react" data-index="${i}" aria-pressed="${p.votes[actor]===i}" aria-label="React ${emoji} (${n})">${emoji}${n?' '+n:''}</button>`
   }).join('')}<button data-op="thread" aria-expanded="${open}" aria-label="Comments (${p.replies.length})">${icon('comment',17)} ${p.replies.length||'Reply'}</button></div>
   ${open?`<section class="thread">${p.replies.map(r=>`<div class="comment">${avatar(r.owner,30)}<div><strong>${esc(name(r.owner))}</strong><p>${esc(r.text)}</p></div>${r.owner===actor?`<button data-op="removeReply" data-reply="${r.id}" aria-label="Delete reply">×</button>`:''}</div>`).join('')}
   ${actor?`<form class="respond"><input type="text" maxlength="280" required placeholder="Write a reply…" aria-label="Write a reply" value="${esc(replyDrafts.get(replyKey)||'')}"><button type="submit">Send</button></form>`:guest}</section>`:''}</article>`
  }).join('')||'<p class="no-posts">'+(query?'No matching posts.':filter==='Mine'?'Your posts will appear here.':'No posts here yet.')+'</p>'
 }
 render()
 function focusReply(id){timeline.querySelector('[data-post="'+id+'"] input')?.focus({preventScroll:true})}
 async function update(action,body){
   const id=await api('status',{...body,action})
   const next=await api('feed')
   statuses.splice(0,statuses.length,...next.statuses)
   return id
 }
 if(form){
  const box=form.querySelector('textarea'),pick=form.querySelector('select')
  box.value=draft.text;pick.value=draft.app
  function sync(){
   draft.text=box.value;draft.app=pick.value
   form.querySelector('.send').disabled=!draft.text.trim()
   form.querySelector('.counter').textContent=draft.text.length+'/500'
   form.querySelector('.attach span').textContent=app(pick.value)?.title||'Attach app'
  }
  box.oninput=pick.onchange=sync;sync()
  const toggle=form.querySelector('.smiles'),picker=form.querySelector('.picker')
  toggle.onclick=()=>{picker.hidden=!picker.hidden;toggle.setAttribute('aria-expanded',String(!picker.hidden))}
  picker.onclick=e=>{
   const b=e.target.closest('button')
   if(!b)return
   if(box.value.length+ b.textContent.length-(box.selectionEnd-box.selectionStart)<=500) box.setRangeText(b.textContent,box.selectionStart,box.selectionEnd,'end')
   sync();toggle.click();box.focus()
  }
  box.onkeydown=e=>{if(e.key==='Enter'&&(e.metaKey||e.ctrlKey)){e.preventDefault();form.requestSubmit()}}
  form.onsubmit=async e=>{
   e.preventDefault();if(!draft.text.trim())return
   try{
    await update('postStatus',draft)
    box.value='';pick.value='';sync();if(!picker.hidden)toggle.click()
    filter='All';query='';clearSearch();document.querySelector('header input').value='';render();toast('Posted in this demo tab')
   }catch(e){showError(e)}
  }
 }
 page.querySelector('.feed-tabs').onclick=e=>{const b=e.target.closest('button');if(b){filter=b.dataset.tab;render()}}
 timeline.oninput=e=>{
  if(e.target.matches('.respond input'))replyDrafts.set(actor+':'+e.target.closest('article').dataset.post,e.target.value)
 }
 timeline.onsubmit=async e=>{
  e.preventDefault()
  const id=e.target.closest('article').dataset.post,text=e.target.querySelector('input,textarea').value.trim()
  if(!text||!requireAccount())return
  try{
   const reply=e.target.classList.contains('respond')
   await update(reply?'reply':'editStatus',{id,text})
   if(reply)replyDrafts.delete(actor+':'+id)
   render();if(reply)focusReply(id)
  }catch(e){showError(e)}
 }
 timeline.onclick=async e=>{
  const b=e.target.closest('[data-op]')
  if(!b)return
  const article=b.closest('article'),id=article.dataset.post,op=b.dataset.op
  if(op==='thread'){
   if(threads.has(id))threads.delete(id);else threads.add(id)
   render();if(threads.has(id))focusReply(id);return
  }
  if(op==='cancel'){render();return}
  if(!requireAccount())return
  if(op==='edit'){
   const p=article.querySelector('.status-text')
   if(!p)return
   const editor=document.createElement('form');editor.className='revise'
   editor.innerHTML='<textarea maxlength="500" aria-label="Edit post" required></textarea><button type="button" data-op="cancel">Cancel</button><button type="submit">Save changes</button>'
   editor.querySelector('textarea').value=p.textContent;p.replaceWith(editor);editor.querySelector('textarea').focus();return
  }
  if(op.startsWith('remove')&&!confirm(op==='removeStatus'?'Delete this post and its replies?':'Delete this reply?'))return
  try{await update(op,{id,index:Number(b.dataset.index),replyId:b.dataset.reply});render()}catch(e){showError(e)}
 }
}
