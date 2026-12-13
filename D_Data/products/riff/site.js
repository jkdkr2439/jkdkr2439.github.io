import {artwork} from './demo/art.js'
for (const slot of document.querySelectorAll('[data-art]')) slot.innerHTML=artwork(slot.dataset.art)
const toggle=document.querySelector('#lang')
function setLanguage(lang){
  const vi=lang==='vi'
  document.documentElement.lang=vi?'vi':'en'
  document.title=vi?'Riff — Mạng xã hội cho ứng dụng · Kevin T.N':'Riff — A social network for apps · Kevin T.N'
  toggle.textContent=vi?'EN':'VI'
  toggle.setAttribute('aria-label',vi?'Switch to English':'Chuyển sang tiếng Việt')
}
setLanguage(new URL(location.href).searchParams.get('lang')||(navigator.language.startsWith('vi')?'vi':'en'))
toggle.onclick=()=>{
  const next=document.documentElement.lang==='vi'?'en':'vi'
  setLanguage(next)
  const url=new URL(location.href)
  url.searchParams.set('lang',next)
  history.replaceState(null,'',url)
}
