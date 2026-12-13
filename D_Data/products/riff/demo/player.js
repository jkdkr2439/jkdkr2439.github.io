import {types,palettes} from './catalog.js'
import {icon} from './icons.js'
import {flower,birdPixels,birdColors,skyArt} from './art.js'
const list=(n,f)=>Array.from({length:n},(_,i)=>f(i)).join('')
const pick=(title,values,selected)=>`<label>${title}<select>${values.map(v=>'<option '+(v==selected?'selected':'')+'>'+v+'</option>').join('')}</select></label>`
const range=(title,key,min,max,v)=>`<label>${title}<input type="range" name="${key}" min="${min}" max="${max}" value="${v}"><output>${v}</output></label>`
const button=(action,t)=>'<button class="pill black" data-control="'+action+'">'+t+'</button>'
export function mount(el,kind,c,edited){
 const $=s=>el.querySelector(s)
 const $$=s=>Array.from(el.querySelectorAll(s))
 const cleanup=[]
 const timer=(fn,t)=>{const id=setInterval(fn,t);cleanup.push(()=>clearInterval(id))}
 const events=new AbortController()
 const listen=(elem,event,fn)=>elem.addEventListener(event,fn,{signal:events.signal})
 el.className='player '+kind
 el.style.background=types[kind].color
 function keyListen(fn){
   listen(document,'keydown',e=>{
     if(e.repeat||e.altKey||e.ctrlKey||e.metaKey||/INPUT|SELECT|TEXTAREA/.test(e.target.tagName))return
     fn(e)
   })
 }
 if(kind==='keys'||kind==='drums'){
   const keys=kind==='keys',names=keys?['G','E','D','C','A']:['Kick','Clap','Hat','Tom']
   let pos=-1,interval=null,ac,muted=false
   const noteNames=['A','C','D','E','G']
   const sound=(i)=>{
     if(muted||i===null||!window.AudioContext)return
     ac??=new AudioContext()
     if(ac.state==='suspended')ac.resume()
     const t=ac.currentTime,a=ac.createGain(),w=ac.createOscillator()
     w.type=keys?({Warm:'triangle',Glass:'sine',Neon:'square'}[c.tone]):['sine','triangle','square','sine'][i]
     const hz=keys?[440,523.25,587.33,659.25,784][i]:[155,360,5600,260][i]
     w.frequency.value=hz
     if(!keys)w.frequency.exponentialRampToValueAtTime(hz*.3,t+.09)
     const end=keys?.36:[.16,.1,.045,.23][i]
     a.gain.setValueAtTime(0,t);a.gain.linearRampToValueAtTime(w.type==='square'?.035:.155,t+.006)
     a.gain.exponentialRampToValueAtTime(.0001,t+end)
     w.connect(a);a.connect(ac.destination);w.start();w.stop(t+end+.01)
   }
   el.innerHTML='<div class="transport">'+button('play',icon('play')+'Play loop')+(keys?pick('Tone',['Glass','Warm','Neon'],c.tone):range('BPM','bpm',70,160,c.bpm))+'<button class="round" aria-label="Mute" data-control="mute">'+icon('volume')+'</button></div><div class="roll">'+names.map((name,row)=>'<span>'+name+'</span>'+list(8,i=>'<button aria-label="'+name+' step '+(i+1)+'" data-col="'+i+'" data-row="'+row+'"></button>')).join('')+'<span></span>'+list(8,i=>'<span data-step="'+i+'">'+(i+1)+'</span>')+'</div><p>Tap a cell to '+(keys?'place a note. Tap again for a rest.':'toggle a hit. Stack sounds to make a beat.')+'</p>'
   const play=$('[data-control=play]'),cells=$$('.roll button')
   function draw(){
     for(const b of cells){
       const {row,col}=b.dataset
       b.setAttribute('aria-pressed',keys?c.notes[col]===4-row:!!(c.rows[row]&(1<<col)))
       b.classList.toggle('now',+col===pos)
     }
     for(const b of $$('[data-step]'))b.classList.toggle('active',+b.dataset.step===pos)
   }
   const tick=()=>{
     pos=(pos+1)%8
     if(keys)sound(c.notes[pos]);else c.rows.forEach((bits,i)=>{if(bits&(1<<pos))sound(i)})
     draw()
   }
   const stop=()=>{clearInterval(interval);interval=null;pos=-1;draw();play.innerHTML=icon('play')+'Play loop'}
   const start=()=>{tick();interval=setInterval(tick,30000/(c.bpm||120));play.innerHTML=icon('pause')+'Pause'}
   play.onclick=()=>interval?stop():start()
   for(const b of cells)b.onclick=()=>{
     const row=+b.dataset.row,col=+b.dataset.col
     if(keys){c.notes[col]=c.notes[col]===4-row?null:4-row;sound(c.notes[col])}
     else{c.rows[row]^=(1<<col);if(c.rows[row]&(1<<col))sound(row)}
     draw();edited()
   }
   if(keys)$('select').onchange=e=>{c.tone=e.target.value;sound(2);edited()}
   else $('input').oninput=e=>{c.bpm=+e.target.value;$('output').value=c.bpm;if(interval){clearInterval(interval);interval=setInterval(tick,30000/c.bpm)}edited()}
   const mute=$('[data-control=mute]')
   mute.onclick=()=>{muted=!muted;mute.innerHTML=icon(muted?'mute':'volume');mute.setAttribute('aria-label',muted?'Unmute':'Mute')}
   listen(document,'visibilitychange',()=>{if(document.hidden)stop()})
   cleanup.push(()=>{stop();ac?.close()})
   draw()
 }else if(kind==='bloom'){
   el.innerHTML='<div class="poster"></div><div class="transport">'+pick('Palette',Object.keys(palettes),c.palette)+range('Petals','petals',6,28,c.petals)+range('Twist','twist',0,80,c.twist)+button('export','Save SVG')+'</div>'
   const draw=()=>{
     const bg=palettes[c.palette][0]
     el.style.background=bg
     $('.poster').innerHTML='<svg viewBox="60 -90 520 520" xmlns="http://www.w3.org/2000/svg"><rect x="60" y="-90" width="520" height="520" fill="'+bg+'"/>'+flower(c)+'</svg>'
   }
   for(const b of $$('input'))b.oninput=()=>{c[b.name]=+b.value;b.nextElementSibling.value=b.value;draw();edited()}
   $('select').onchange=e=>{c.palette=e.target.value;draw();edited()}
   $('button').onclick=()=>{
     const a=document.createElement('a')
     a.href=URL.createObjectURL(new Blob([$('.poster').innerHTML],{type:'image/svg+xml'}))
     a.download='Riff-flower.svg';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),3000)
   }
   draw()
 }else if(kind==='focus'){
   let end=0,left=c.minutes*60,rest=false
   el.innerHTML='<div class="clock"><div></div><strong></strong></div><div class="transport">'+button('start','Start')+button('next','Take a break')+button('reset',icon('reset')+'Reset')+'</div><div class="transport">'+range('Focus (min)','minutes',1,60,c.minutes)+range('Break (min)','rest',1,15,c.rest)+'</div>'
   function draw(){
    $('.clock div').textContent=rest?'Break time':'Focus time'
    $('.clock strong').textContent=String(Math.floor(left/60)).padStart(2,'0')+':'+String(left%60).padStart(2,'0')
    $('button').textContent=end?'Pause':'Start'
    $('[data-control=next]').textContent=rest?'Back to focus':'Take a break'
   }
   function reset(){end=0;left=(rest?c.rest:c.minutes)*60;draw()}
   $('button').onclick=()=>{end=end?0:Date.now()+left*1000;draw()}
   $('[data-control=next]').onclick=()=>{rest=!rest;reset()};$('[data-control=reset]').onclick=reset
   for(const b of $$('input'))b.oninput=()=>{c[b.name]=+b.value;b.nextElementSibling.value=b.value;reset();edited()}
   timer(()=>{if(end){left=Math.max(0,Math.ceil((end-Date.now())/1000));if(!left){rest=!rest;reset()}else draw()}},200)
   draw()
 }else if(kind==='pairs'){
   let time
   el.innerHTML='<div class="transport">'+pick('Deck',['Shapes','Fruit','Space'],c.theme)+pick('Pairs',[3,4,5,6,7,8],c.pairs)+button('again','New game')+'</div><div class="tiles"></div><p role="status"></p>'
   function restart(){
     clearTimeout(time)
     const faces={Shapes:['●','▲','◆','★','♥','✚','◒','☀'],Fruit:['🍋','🍉','🍇','🍏','🍒','🥥','🥭','🍑'],Space:['🚀','🌎','🪐','☀️','🌙','🛰️','☄️','⭐']}[c.theme]
     const cards=Array.from({length:c.pairs*2},(_,i)=>i%c.pairs)
     for(let i=cards.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[cards[i],cards[j]]=[cards[j],cards[i]]}
     let flips=0,open=[],done=0
     $('.tiles').innerHTML=list(cards.length,i=>'<button aria-label="Turn card '+(i+1)+'">?</button>')
     $('p').textContent='Find all '+c.pairs+' pairs.'
     $$('.tiles button').forEach((b,i)=>b.onclick=()=>{
       if(open.length===2||b.disabled)return
       flips++;b.textContent=faces[cards[i]];b.disabled=true;b.setAttribute('aria-label',b.textContent);open.push(i)
       if(open.length===2){
         if(cards[open[0]]===cards[i]){done++;open=[]}
         else time=setTimeout(()=>{open.forEach(index=>{const tile=$$('.tiles button')[index];tile.disabled=false;tile.textContent='?';tile.setAttribute('aria-label','Turn card '+(index+1))});open=[]},650)
       }
       $('p').textContent=(done===c.pairs?'You matched them all! ':done+' of '+c.pairs+' pairs · ')+flips+' flips'
     })
   }
   $$('select').forEach((s,i)=>s.onchange=()=>{if(i)c.pairs=+s.value;else c.theme=s.value;restart();edited()})
   $('button').onclick=restart;cleanup.push(()=>clearTimeout(time));restart()
 }else if(kind==='sky'){
   el.innerHTML='<canvas aria-label="Cloud Hop. Tap or press space to jump." tabindex="0" width="640" height="320"></canvas><div class="transport">'+button('jump','Start')+pick('Speed',[1,2,3,4],c.pace)+pick('Sky',['Sunset','Daylight','Twilight'],c.sky)+'</div><p aria-live="polite">Tap or press Space to jump over the crystals.</p>'
   const canvas=$('canvas'),ctx=canvas.getContext('2d'),btn=$('button')
   let y=0,dy=0,x=550,score=0,mode='ready',frame,last=0
   function draw(){
     const gradient=ctx.createLinearGradient(0,0,0,320)
     const colors={Sunset:['#ff928f','#fff4a3','#9a5571'],Daylight:['#7ddcfc','#fffddd','#55a692'],Twilight:['#775fdb','#ffc4db','#4f4077']}[c.sky]
     el.style.background=colors[1]
     gradient.addColorStop(0,colors[0]);gradient.addColorStop(1,colors[1])
     ctx.fillStyle=gradient;ctx.fillRect(0,0,640,320)
     ctx.fillStyle='#fff4c2';ctx.beginPath();ctx.arc(460,109,59,0,Math.PI*2);ctx.fill()
     ctx.fillStyle='#fffeef'
     for(let k=0;k<4;k++){const t=k*208-40,r=79+(k%3)*25;ctx.fillRect(t,r,99,13);ctx.fillRect(t+24,r-12,53,15)}
     ctx.fillStyle=colors[2];ctx.fillRect(0,261,640,60)
     for(let i=0;i<40;i++)ctx.fillRect(i*16,255+(i%3)*4,16,12)
     ctx.fillStyle='#302448'
     ctx.beginPath();ctx.moveTo(x,261);ctx.lineTo(x+14,207);ctx.lineTo(x+31,261);ctx.fill()
     ctx.fillStyle='#bc8dff';ctx.beginPath();ctx.moveTo(x+6,253);ctx.lineTo(x+14,220);ctx.lineTo(x+17,253);ctx.fill()
     birdPixels.forEach((row,j)=>[...row].forEach((v,i)=>{if(v!=='.'){ctx.fillStyle=birdColors[v];ctx.fillRect(100+i*5,209-y+j*5,5,5)}}))
     ctx.fillStyle='#211a2e';ctx.font='bold 22px Inter, sans-serif';ctx.fillText('Score  '+score,20,36)
     if(mode!=='play'){ctx.font='bold 28px Inter, sans-serif';ctx.fillText(mode==='over'?'Try again':'Tap to hop',235,155)}
   }
   function loop(t){
     const dt=last?Math.max(0,Math.min(0.04,(t-last)/1000)):0;last=t
     dy-=1500*dt;y=Math.max(0,y+dy*dt);x-=dt*(185+60*c.pace)
     if(x<151&&x+29>114&&y<42){mode='over';btn.textContent='Try again';$('p').textContent='You cleared '+score+' crystals. Try again.'}
     if(x< -35){x=600;score++}
     draw()
     if(mode==='play')frame=requestAnimationFrame(loop)
   }
   function jump(){
     if(mode!=='play'){mode='play';last=0;y=0;dy=0;x=550;score=0;btn.textContent='Jump';$('p').textContent='Tap or press Space to jump.';frame=requestAnimationFrame(loop)}
     else if(y===0)dy=580
   }
   btn.onclick=canvas.onclick=jump
   keyListen(e=>{if(e.code==='Space'&&e.target.tagName!=='BUTTON'){e.preventDefault();jump()}})
   $$('select').forEach((s,i)=>s.onchange=()=>{if(i)c.sky=s.value;else c.pace=+s.value;draw();edited()})
   cleanup.push(()=>cancelAnimationFrame(frame))
   draw()
 }
 return ()=>{for(const fn of cleanup)fn();events.abort();el.replaceChildren()}
}
