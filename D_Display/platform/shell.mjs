const node = (tag,cls,value='') => { const item=document.createElement(tag); item.className=cls; item.textContent=value; return item; };
export function createShell(root,identity,locale) {
  const discovery=document.getElementById('site-discovery');
  root.replaceChildren(); const page=node('div','site-ground'); const header=node('header','identity');
  const eyebrow=node('p','eyebrow'), name=node('h1','name',identity.name), credit=node('p','identity-credit',identity.credit || 'Kevin T.N'), statement=node('p','statement');
  const language=node('div','language-switch'); language.setAttribute('role','group'); language.setAttribute('aria-label','Language');
  const vi=node('button','language-option','VI'), en=node('button','language-option','EN'); vi.type=en.type='button'; vi.onclick=()=>locale.set('vi'); en.onclick=()=>locale.set('en'); language.append(vi,en); header.append(eyebrow,name,credit,statement,language);
  const main=node('main',''); const destinations=node('nav','destinations'); destinations.setAttribute('aria-label','Destinations');
  const connect=node('nav','social-links'); connect.id='social'; connect.setAttribute('aria-label','Social links');
  const banner=node('header','site-banner');
  const tools=node('div','identity-tools'); tools.append(connect,language);banner.append(tools);
  main.append(destinations); if(discovery)main.append(discovery);
  const books=node('aside','books-rail'); books.id='books'; books.hidden=true; books.setAttribute('aria-live','polite');
  const footer=node('footer',''); page.append(banner,header,main,books,footer); root.append(page);
  locale.subscribe(value=>{ document.documentElement.lang=value; eyebrow.textContent=identity.eyebrow[value]; statement.textContent=identity.statement[value]; discovery?.querySelectorAll('[data-vi][data-en]').forEach(el=>{el.textContent=el.dataset[value]}); const query=discovery?.querySelector('input');if(query)query.placeholder=value==='vi'?'Tên bài, chủ đề, từ khóa…':'Title, topic, keyword…'; vi.setAttribute('aria-pressed',String(value==='vi')); en.setAttribute('aria-pressed',String(value==='en')); });
  return {slot:name=>{if(name==='destinations')return destinations;if(name==='connect')return connect;if(name==='books')return books;throw new Error('UNKNOWN_SLOT')},showFailure:(code,id)=>footer.append(node('p','module-failure',`${id}: ${code}`)),setStatus:()=>{},navigate:route=>window.location.assign(route)};
}
