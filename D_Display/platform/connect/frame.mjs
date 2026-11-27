import {validateConnect} from '../../../P_Process/platform/connect/contracts.mjs';
const node=(tag,cls,value='')=>{const item=document.createElement(tag);item.className=cls;item.textContent=value;return item};
export async function mount({slot,locale,emit,load}){
  let result;
  try{result=validateConnect(await load())}catch{result={ok:false,code:'CONNECT_UNAVAILABLE'}}
  if(!result.ok){slot.replaceChildren(node('p','module-failure',result.code));emit('load-connect','rejected',result.code);return}
  const model=result.value,links=node('div','connect-links');
  for(const link of model.links){const anchor=node('a',`connect-link connect-${link.id}`);anchor.href=link.url;anchor.target='_blank';anchor.rel='noopener noreferrer';anchor.dataset.connectId=link.id;const icon=document.createElement('img');icon.src=`/canvas/D_Display/platform/connect/icons/${link.id}.svg`;icon.alt='';icon.width=22;icon.height=22;anchor.append(icon);links.append(anchor)}
  slot.replaceChildren(links);
  locale.subscribe(language=>{slot.setAttribute('aria-label',language==='vi'?'Theo dõi tác giả':'Follow the author');[...links.children].forEach((anchor,index)=>{anchor.setAttribute('aria-label',model.links[index].label[language]);anchor.title=model.links[index].label[language]})});
  emit('load-connect','accepted');
}
