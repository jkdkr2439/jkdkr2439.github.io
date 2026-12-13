import {feed} from './feed.js'
import {types,valid} from './catalog.js'
import {icon,avatar} from './icons.js'
import {artwork} from './art.js'
import {mount} from './player.js'
const $=s=>document.querySelector(s)
const header=$('header'),page=$('#page'),modal=$('#modal')
const esc=t=>String(t??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]))
let state,category='All apps',query='',sort='Newest',slide=0,view='feed',ticket=0,cleanup,playing,editor,edited=false,busy=false,noticeTimer
const categories={'All apps':'grid',Music:'music',Games:'game',Art:'art',Tools:'tools'}
const act=(a,label,body,cls='',id='')=>`<button type="button" class="${cls}" data-action="${a}" data-id="${id}" aria-label="${esc(label)}" title="${esc(label)}">${body}</button>`
const pill=(a,label,ic,cls='pale',id='')=>act(a,label,(ic?icon(ic):'')+esc(label),'pill '+cls,id)
const round=(a,label,ic,id='',on=false)=>act(a,label,icon(ic,19,on),'round '+(on?'on':''),id)
const name=id=>state.people.find(p=>p.id===id)?.name||'Guest'
const by=(id,s=24)=>'<span class="by">'+avatar(id,s)+esc(name(id))+'</span>'
const post=id=>state.posts.find(p=>p.id===id)
const closeBtn=()=>round('close','Close','close')
function toast(msg){
 const n=$('#notice');clearTimeout(noticeTimer);n.textContent=msg;n.classList.add('show')
 noticeTimer=setTimeout(()=>n.classList.remove('show'),3500)
}
import {api,linkFor} from './preview.js'
const command=(action,body)=>api('command',{...body,action})
function stop(){
 ticket++;cleanup?.();cleanup=null;playing=null
}
function close(){
 stop();editor=null;edited=false;modal.close();modal.innerHTML=''
}
function overlay(content,style=''){
 stop();modal.className=style;modal.innerHTML=content
 if(!modal.open)modal.showModal()
 modal.scrollTop=0
}
function askClose(){
 if(busy)return
 if(editor&&edited&&!confirm('Close without saving your latest edits?'))return
 if(/^#(app|try)\//.test(location.hash))location.hash=view
 else close()
}
function showError(e){
 const msg=e.status?e.message:e instanceof TypeError?'Could not open this demo. Reload and try again.':e.message
 if(modal.open){
  let error=modal.querySelector('[role=alert]')
  if(!error){error=document.createElement('div');error.setAttribute('role','alert');modal.prepend(error)}
  error.textContent=msg;modal.scrollTop=0
 }else toast(msg)
}
function drawHeader(){
 header.innerHTML=`<div class="shell top"><a class="brand" href="#feed" aria-label="Riff home"><svg width="40" height="40" viewBox="0 0 46 44" fill="currentColor"><g transform="translate(6 0) skewX(-13)"><rect x="1" y="11" width="10" height="25" rx="5"/><rect x="14" y="3" width="10" height="38" rx="5"/><rect x="27" y="9" width="10" height="26" rx="5"/></g></svg>riff</a>
  <nav aria-label="Main">${[['feed','Feed','comment'],['discover','Discover','discover'],['saved','Saved','bookmark'],['mine','My apps','grid']].map(([id,text,ic])=>'<a class="'+(view===id?'selected':'')+'" href="#'+id+'">'+icon(ic)+text+'</a>').join('')}</nav>
  <div class="actions"><label class="search">${icon('search',19)}<input type="search" aria-label="Search" placeholder="Search ${view==='feed'?'posts':'apps'}" value="${esc(query)}"><kbd>/</kbd></label>
  ${pill('create','Create','plus','black create')}${act('accounts','Switch demo account',avatar(state.actor,39)+icon('down',15),'profile')}</div></div>`
 $('header input').oninput=e=>{query=e.target.value;render()}
}
function heroHTML(){
 const featured=['keys','sky','bloom'].map(k=>state.posts.findLast(p=>p.owner&&p.kind===k&&!p.parent)).filter(Boolean)
 if(!featured.length)return ''
 slide%=featured.length
 const p=featured[slide]
 return `<section class="hero hero-${p.kind}" style="--bg:${types[p.kind].color}">
 <div class="hero-copy"><div class="featured">${icon('star',16)} Featured app</div>
 <h1>${esc(p.title)}</h1>${by(p.owner,26)}
 <p>${esc(p.description||types[p.kind].desc)}</p>
 <div class="row">${pill('open','Play app','play','black large',p.id)}${p.remix?pill('remix','Remix','remix','pale large',p.id):''}</div></div>
 <button aria-label="Open featured app" class="hero-art" data-action="open" data-id="${p.id}">${artwork(p.kind,false,true)}</button>
 <div class="hero-controls">${round('prev','Previous featured app','left')}<span class="dots">${featured.map((_,i)=>act('slide','Featured app '+(i+1),'',i===slide?'chosen':'',i)).join('')}</span>${round('next','Next featured app','right')}</div></section>`
}
function choose(){
 return '<div class="filters"><div class="tabs">'+Object.entries(categories).map(([cat,ic])=>act('category',cat,icon(ic,17)+cat,'tab '+(cat===category?'active':''),cat)).join('')+'</div><label class="sort">'+icon('sort',19)+'<select aria-label="Sort apps">'+['Newest','Most liked','Most remixed','A–Z'].map(x=>'<option '+(sort===x?'selected':'')+'>'+x+'</option>').join('')+'</select>'+icon('down',15)+'</label></div>'
}
function card(p){
 return `<article class="card"><div class="cover">
 <button class="launch" data-action="open" data-id="${p.id}" aria-label="Play ${esc(p.title)}">${artwork(p.kind,['keys','drums'].includes(p.kind)&&!!p.parent,false,p.cover)}<span class="cover-play">${icon('play',23)}</span></button>
 ${round('save',p.saved?'Unsave':'Save','bookmark',p.id,p.saved)}</div>
 <div class="card-info"><div><button class="card-title" data-action="open" data-id="${p.id}">${esc(p.title)}</button>${by(p.owner,21)}</div>
 <div class="stats">${act('like',p.liked?'Unlike':'Like',icon('heart',18,p.liked)+p.likes,p.liked?'liked':'',p.id)}${act('branches','View remixes',icon('remix',17)+p.children.length,'',p.id)}</div></div></article>`
}
function render(){
 if(view==='feed')return feed({page,state,name,esc,requireAccount,toast,showError,query,clearSearch:()=>{query=''}})
 const discover=view==='discover',mine=view==='mine'
 const search=query.trim().toLowerCase()
 let arr=state.posts.filter(p=>(discover||(mine?p.owner===state.actor:p.saved))&&(category==='All apps'||category===types[p.kind].category)&&[p.title,p.description,name(p.owner),p.owner].join(' ').toLowerCase().includes(search))
 if(sort==='Most liked')arr.sort((a,b)=>b.likes-a.likes)
 if(sort==='Most remixed')arr.sort((a,b)=>b.children.length-a.children.length)
 if(sort==='A–Z')arr.sort((a,b)=>a.title.localeCompare(b.title))
 const extra=mine&&!search?privateItems():''
 const lead=search?'<h1 class="heading">Results for “'+esc(query)+'”</h1>':discover?heroHTML():'<h1 class="heading">'+(mine?'My apps':'Saved')+'</h1>'
 page.innerHTML='<div class="shell">'+lead+extra+choose()+(arr.length?'<div class="cards">'+arr.map(card).join('')+'</div>':'<div class="empty"><h2>'+(search||category!=='All apps'?'No matching apps':mine?'Publish your first app':'Keep your favorites here')+'</h2>'+pill('clear',search||category!=='All apps'?'Clear filters':'Discover apps',null,'black')+'</div>')+'</div>'
 $('.sort select').onchange=e=>{sort=e.target.value;render()}
}
function privateItems(){
 const {drafts,hidden}=state
 if(!drafts.length&&!hidden.length)return ''
 return '<div class="private">'+drafts.map(d=>'<div><span><small>Demo draft · rev '+d.rev+'</small><b>'+esc(d.title)+'</b></span>'+pill('edit','Edit',null,'pale',d.id)+pill('discard','Discard',null,'plain',d.id)+'</div>').join('')+hidden.map(p=>'<div><span><small>Hidden app</small><b>'+esc(p.title)+'</b></span>'+pill('restore','Restore',null,'pale',p.id)+'</div>').join('')+'</div>'
}
async function reload(){
 state=await api('feed');drawHeader();render()
}
function accounts(){
 overlay('<div class="dialog-head"><h2 id="dialogTitle">Switch account</h2>'+closeBtn()+'</div><p>Local demo profiles. Anyone using this preview can switch between them.</p><div class="people">'+[...state.people,{id:null}].map(p=>act('switch','Use '+name(p.id),by(p.id,40)+(p.id===state.actor?icon('check',22):''),'person',p.id||'')).join('')+'</div>','compact')
}
function requireAccount(){
 if(state.actor)return true
 accounts();return false
}
function create(){
 if(!requireAccount())return
 overlay('<div class="dialog-head"><h2 id="dialogTitle">Create an app</h2>'+closeBtn()+'</div><p>Choose a starting point. Play it, change it, then publish your version.</p><div class="templates">'+Object.entries(types).map(([k,t])=>act('template',t.name,artwork(k)+'<b>'+t.name+'</b>','',k)).join('')+'</div>','medium')
}
function openId(id){
 if(location.hash==='#app/'+id)return openApp(id)
 location.hash='app/'+id
}
const loadPost=id=>api('open',{id})
async function openApp(id,remix=false){
 editor=null
 overlay('<div class="dialog-head"><h2 id="dialogTitle">Opening app…</h2>'+closeBtn()+'</div>','compact')
 const t=ticket
 try{
  const p=await loadPost(id)
  if(t!==ticket)return
  if(remix){if(!p.remix)throw new Error('Remixing is turned off.');return startRemix(p)}
  showPlayer(p)
 }catch(e){if(t===ticket){overlay('<div class="dialog-head"><h2 id="dialogTitle">App unavailable</h2>'+closeBtn()+'</div><p>'+esc(e.message)+'</p>','compact')}}
}
function showPlayer(p){
 const owner=state.actor===p.owner
 overlay(`<div class="dialog-head"><div><h2 id="dialogTitle">${esc(p.title)}</h2>${by(p.owner,24)}</div>${closeBtn()}</div>
 <div id="runtime"></div><p class="description">${esc(p.description)}</p>
 ${p.source?'<div class="source">Remixed from '+act('open',p.source.title,esc(p.source.title)+' by '+esc(name(p.source.owner)),'link',p.parent)+'</div>':''}
 <div class="detail-actions"><div id="social"></div>${owner?round('settings','Manage app','tools',p.id):''}${round('share','Copy link','share',p.id)}${p.remix?pill('fork','Remix','remix','black',p.id):''}</div><div id="lineage"></div>`)
 playing=p;social()
 cleanup=mount($('#runtime'),p.kind,p.config,()=>{})
}
function social(){
 const p=post(playing.id)||playing
 $('#social').innerHTML=round('like',p.liked?'Unlike':'Like','heart',p.id,p.liked)+round('save',p.saved?'Unsave':'Save','bookmark',p.id,p.saved)+pill('branches',p.children.length+(p.children.length===1?' remix':' remixes'),'remix','plain',p.id)
 $('#lineage').innerHTML=''
}
function startRemix(p){
 if(!requireAccount())return
 edit({kind:p.kind,config:structuredClone(p.config),title:(p.title+' Remix').slice(0,50),description:'My take on '+p.title+'.',remix:true,parent:p.id,terms:p.terms})
}
function edit(d){
 overlay(`<div class="dialog-head"><h2 id="dialogTitle">${d.parent?'Remix app':'Studio'}</h2>${closeBtn()}</div>
 <form id="editor"><label>App name<input name="title" required maxlength="50" value="${esc(d.title)}"></label>
 <div id="runtime"></div>
 <label>Description<input name="description" maxlength="180" value="${esc(d.description)}"></label>
 <label class="allow"><input type="checkbox" name="remix" ${d.remix?'checked':''}>Allow others to remix this app</label>
 ${d.parent?'<small>Based on '+esc(post(d.parent)?.title||'a previous version')+' · Original creator credited automatically.</small>':''}
 <div class="editor-actions">${pill('saveDraft','Save draft',null,'pale')}<button class="black pill" type="submit">Publish in demo ${icon('share')}</button></div></form>`)
 editor={...d,remix:!!d.remix};edited=!d.id
 const form=$('#editor')
 form.oninput=()=>edited=true
 form.onsubmit=e=>{e.preventDefault();perform(()=>save(true))}
 cleanup=mount($('#runtime'),d.kind,editor.config,()=>edited=true)
}
async function save(publish){
 const form=$('#editor')
 if(!form.reportValidity())return
 const d=editor
 d.title=form.elements.title.value.trim()
 d.description=form.elements.description.value.trim()
 d.remix=form.elements.remix.checked
 if(!d.title||!valid(d.kind,d.config))throw new Error('Check the title and settings.')
 const record={id:d.id,rev:d.rev,title:d.title,description:d.description,kind:d.kind,config:d.config,parent:d.parent,terms:d.terms,remix:d.remix}
 const encoded=JSON.stringify(record)
 if(d.snapshot!==encoded){d.snapshot=encoded;d.key=crypto.randomUUID()}
 const saved=d.pending||await command('saveDraft',{...record,key:d.key})
 if(editor!==d)return
 Object.assign(d,saved)
 edited=false
 if(publish){
  d.pending=saved
  d.publishKey??=crypto.randomUUID()
  let posted
  try{posted=await command('publish',{...saved,key:d.publishKey})}
  catch(e){
   if(e.status){delete d.pending;delete d.publishKey}
   else{
    for(const input of form.querySelectorAll('input,select,button:not([type=submit])'))input.disabled=true
    form.querySelector('[type=submit]').textContent='Check publication'
    throw new Error('No confirmation yet. Check the same publication again.')
   }
   throw e
  }
  if(editor!==d)return
  close();await reload();openId(posted.id);toast('Published in this demo tab only')
 }else{
  close();await reload();location.hash='mine';toast('Draft saved in this tab')
 }
}
function manage(p){
 overlay('<div class="dialog-head"><h2 id="dialogTitle">Manage app</h2>'+closeBtn()+'</div><h3>'+esc(p.title)+'</h3><p>Changing remix permissions affects new remixes. Already published versions stay available.</p>'+pill('rights',p.remix?'Turn remixing off':'Allow remixes',null,'black',p.id)+'<p>Hiding also pauses access to every remix of this app. Restore it in My apps.</p>'+pill('hide','Hide app and remixes',null,'danger',p.id),'compact')
}
async function perform(fn){
 if(busy)return
 busy=true
 try{await fn()}catch(e){showError(e)}finally{busy=false}
}
async function action(a,id){
 const p=post(id)
 switch(a){
 case 'accounts':accounts();break
 case 'switch':
    await api('switch',{actor:id||null});close()
    view=view==='feed'?'feed':'discover';location.hash=view;query='';category='All apps';await reload();toast('Viewing as '+name(state.actor));break
 case 'category':category=id;render();break
 case 'clear':query='';category='All apps';if(view!=='discover')location.hash='discover';drawHeader();render();break
 case 'prev':case 'next':case 'slide':{
   const step=a==='prev'?-1:1
   const n=document.querySelectorAll('.dots button').length
   slide=a==='slide'?+id:(slide+step+n)%n;render();break
 }
 case 'open':return openId(id)
 case 'remix':if(requireAccount())await openApp(id,true);break
 case 'fork':startRemix(playing);break
 case 'close':break
 case 'create':create();break
 case 'template':edit({kind:id,title:types[id].name,description:types[id].desc,config:structuredClone(types[id].defaults),remix:true});break
 case 'edit':edit(await api('draft',{id}));break
 case 'discard':if(confirm('Delete this demo draft?')){await command('discard',{id});await reload()}break
 case 'saveDraft':await save(false);break
 case 'like':case 'save':{
    if(!requireAccount())return
    const on=!(a==='like'?p.liked:p.saved)
    await command(a,{id,on});await reload()
    if(playing)social()
    if(a==='save')toast(on?'Added to Saved':'Removed from Saved')
    break
 }
 case 'settings':manage(p);break
 case 'hide':case 'restore':case 'rights':{
    const target=p||state.hidden.find(x=>x.id===id)
    if(a==='hide'&&!confirm('Pause this app and its remixes?'))return
    await command('rights',{id,terms:target.terms,hidden:a==='hide',remix:a==='rights'?!target.remix:!!target.remix})
    close();await reload()
    if(a==='rights')await openApp(id)
    else{location.hash='mine';toast(a==='hide'?'App hidden':'App restored')}
    break
 }
 case 'share':{
    const link=linkFor(playing)
    try{await navigator.clipboard.writeText(link);const b=modal.querySelector('[data-action=share]');if(b){b.innerHTML=icon('check');setTimeout(()=>b.innerHTML=icon('share'),1800)}toast(playing.custom?'Settings link copied. Your text stays here.':'App link copied')}
    catch{prompt('Copy this demo link',link)}
    break
 }
 case 'branches':{
    if(!playing||playing.id!==id){location.hash='app/'+id+'?remixes';break}
    const box=$('#lineage')
    box.innerHTML=box.innerHTML?'':p.children.length?p.children.map(cid=>{const kid=post(cid);return kid?act('open',kid.title,by(kid.owner)+esc(kid.title)+icon('right'),'child',cid):''}).join(''):'<p>No remixes yet.</p>'
    box.scrollIntoView({block:'nearest'});break
 }
 }
}
let changing=0
async function route(){
 const change=++changing
 const hash=location.hash.slice(1)
 close()
 if(!state)await reload()
 if(change!==changing)return
 if(hash.startsWith('try/')){
    const id=await api('import',{payload:hash.slice(4)})
    await reload()
    await openApp(id)
 }else if(hash.startsWith('app/')){
    const id=hash.slice(4).split('?')[0]
    await openApp(id)
    if(playing&&hash.endsWith('?remixes'))await action('branches',id)
 }else{
    view=['saved','mine','discover'].includes(hash)?hash:'feed'
    category='All apps';query=''
    await reload()
    if(change!==changing)return
    scrollTo(0,0)
 }
}
document.addEventListener('click',e=>{
 const b=e.target.closest('[data-action]')
 if(!b)return
 const {action:a,id}=b.dataset
 if(a==='close'){askClose();return}
 perform(()=>action(a,id))
})
header.addEventListener('click',e=>{
 const a=e.target.closest('a')
 if(a?.hash===location.hash){e.preventDefault();route().catch(showError)}
})
modal.addEventListener('cancel',e=>{e.preventDefault();askClose()})
modal.addEventListener('click',e=>{
 if(e.target!==modal)return
 const r=modal.getBoundingClientRect()
 if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)askClose()
})
document.addEventListener('keydown',e=>{
 if(e.key==='/'&&!modal.open&&!['INPUT','TEXTAREA'].includes(e.target.tagName)){e.preventDefault();$('header input')?.focus()}
})
window.addEventListener('hashchange',()=>route().catch(e=>{showError(e);location.hash='discover'}))
window.addEventListener('pagehide',()=>stop())
window.addEventListener('pageshow',e=>{if(e.persisted)route().catch(showError)})
route().catch(e=>{showError(e);location.hash='discover'})
