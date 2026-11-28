export const normalize = value => String(value).normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[đĐ]/g,'d').toLowerCase().replace(/\s+/g,' ').trim();
const searchable=new WeakMap();
export function rank(items, query, kind='all') {
  const terms=normalize(query).slice(0,160).split(' ').filter(Boolean);
  return items.filter(item=>kind==='all'||item.kind===kind).map(item=>{
    if(!searchable.has(item))searchable.set(item,{title:normalize(item.title+' '+item.title_en),summary:normalize(item.summary),body:normalize(item.text)});
    const {title,summary,body}=searchable.get(item);
    if(!terms.every(term=>title.includes(term)||summary.includes(term)||body.includes(term)))return null;
    return {item,score:terms.reduce((sum,term)=>sum+(title.includes(term)?10:summary.includes(term)?3:1),0)};
  }).filter(Boolean).sort((a,b)=>b.score-a.score||b.item.date.localeCompare(a.item.date)||a.item.url.localeCompare(b.item.url)).map(x=>x.item);
}

async function boot(){
  const form=document.querySelector('.discovery-form'),input=document.querySelector('#site-query'),filter=document.querySelector('#search-kind'),status=document.querySelector('#search-status'),list=document.querySelector('#search-results');
  const params=new URLSearchParams(location.search);input.value=(params.get('q')||'').slice(0,160);
  const selected=params.get('type');if(['article','paper'].includes(selected))filter.value=selected;
  let items;
  try{const response=await fetch('/search/index.json');if(!response.ok)throw Error('index');items=await response.json();}
  catch{status.textContent='Chưa tải được chỉ mục tìm kiếm. Bạn vẫn có thể mở các bài bên dưới.';return;}
  const nodes=new Map([...list.children].map(el=>[el.dataset.url,el]));
  function update(){
    const matches=rank(items,input.value,filter.value),urls=new Set(matches.map(x=>x.url));
    for(const [url,node] of nodes)node.hidden=!urls.has(url);
    for(const item of matches){const node=nodes.get(item.url);if(node)list.append(node);}
    status.textContent=matches.length?`${matches.length} kết quả / results`:'Không tìm thấy bài phù hợp. Thử từ khóa ngắn hơn hoặc bỏ bộ lọc.';
    const params=new URLSearchParams();if(input.value.trim())params.set('q',input.value.trim());if(filter.value!=='all')params.set('type',filter.value);
    history.replaceState(null,'',location.pathname+(params.size?'?'+params:''));
  }
  let timer;input.addEventListener('input',()=>{clearTimeout(timer);timer=setTimeout(update,120)});filter.addEventListener('change',update);form.addEventListener('submit',event=>{event.preventDefault();clearTimeout(timer);update()});update();
}
if(typeof document!=='undefined')boot();
