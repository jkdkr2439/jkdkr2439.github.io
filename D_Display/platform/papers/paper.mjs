import {decision,parity,conflicts,certificate,timing} from './models.mjs';
const vi=document.documentElement.lang==='vi',T=(a,b)=>vi?a:b;
const placement=document.querySelector('#placement');
if(placement){try{placement.value=localStorage.getItem('research-placement')||'side';}catch{}document.body.dataset.placement=placement.value;placement.onchange=()=>{document.body.dataset.placement=placement.value;try{localStorage.setItem('research-placement',placement.value);}catch{}};}
document.querySelectorAll('.toc a').forEach(a=>a.addEventListener('click',()=>a.closest('details').open=false));
// Language switches preserve the nearest matching manuscript anchor.
document.querySelectorAll('a.locale').forEach(a=>a.addEventListener('click',()=>{if(location.hash)a.href+=location.hash;}));
const text=(x,y,s,cls='')=>`<text x="${x}" y="${y}" class="${cls}">${s}</text>`;
const rect=(x,y,w,h,fill)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="4" fill="${fill}"/>`;
const line=(x,y,xx,yy,color='#b7b2a7')=>`<line x1="${x}" y1="${y}" x2="${xx}" y2="${yy}" stroke="${color}" stroke-width="2"/>`;
const num=x=>Number(x).toFixed(3).replace(/0+$/,'').replace(/\.$/,'');
const titles={decision:T('Một bit để chọn đúng','One bit to act correctly'),parity:T('Cùng mã, khác tương lai','Same code, different futures'),conflict:T('Từng cặp chưa đủ','Pairs are not enough'),robust:T('Quyết định còn bền không?','Is this decision robust?'),age:T('Thông tin có tuổi','Information has an age'),timing:T('Bit và thời điểm','Bits and timing')};
function slider(root,key,label,min,max,step,value){const row=document.createElement('label');row.innerHTML=`<span>${label}</span><output>${value}</output><input type="range" min="${min}" max="${max}" step="${step}" value="${value}" aria-label="${label}" data-key="${key}">`;root.append(row);return row.querySelector('input');}
function mount(root){
 const kind=root.dataset.lab;let tick=0,timer=null;const inputs={};
 root.innerHTML=`<p class="lab-kicker">${T('Thí nghiệm tương tác','Interactive companion')}</p><h3>${titles[kind]}</h3><div class="inputs"></div><div class="figure"></div><div class="result" role="status" aria-live="polite"></div><div class="lab-controls"><button data-do="play">${T('Chạy','Play')}</button><button data-do="step">${T('Từng bước','Step')}</button><button data-do="reset">${T('Đặt lại','Reset')}</button></div><p class="assumption"></p>`;
 const panel=root.querySelector('.inputs'),figure=root.querySelector('.figure'),result=root.querySelector('.result'),note=root.querySelector('.assumption');
 const add=(key,label,min,max,step,value)=>inputs[key]=slider(panel,key,label,min,max,step,value);
 if(kind==='decision')add('i',T('Trạng thái nguồn','Source state'),1,3,1,1);
 if(kind==='parity'){add('i',T('Vị trí reset về 0','Position to reset to 0'),1,3,1,1);add('phase',T('Trước / sau can thiệp','Before / after intervention'),0,1,1,0);}
 if(kind==='conflict'){add('count',T('Số trạng thái cùng mã','States sharing one message'),1,3,1,2);}
 if(kind==='robust'){add('epsilon',T('Sai số mỗi tọa độ ε','Coordinate error ε'),0,1,.05,.1);add('tau',T('Sai số tham số τ','Offset error τ'),0,.5,.05,.05);}
 if(kind==='age'){add('time',T('Thời gian từ lúc đo','Time since measurement'),0,8,.1,0);add('speed',T('Cận tốc độ biến đổi v','Drift speed bound v'),0,.3,.01,.1);}
 if(kind==='timing')add('q',T('Số bit câu hỏi bắt buộc q','Required query bits q'),4,24,1,11);
 const defaults=Object.fromEntries(Object.entries(inputs).map(([k,v])=>[k,v.value]));
 function draw(){
  const v=Object.fromEntries(Object.entries(inputs).map(([k,i])=>{i.previousElementSibling.textContent=i.value;return [k,Number(i.value)];}));let s='',r='',warning=false;
  if(kind==='decision'){
   const d=decision(v.i-1);d.state.forEach((b,i)=>{s+=rect(25+i*88,28,65,55,i===d.action?'#27756a':'#ddd8ca');s+=text(51+i*88,61,b);s+=text(45+i*88,104,`x${i+1}`);});
   s+=text(20,145,T('Mã gửi','Message')+`: ${d.message} → `+T('chọn','choose')+` x${d.action+1}`);s+=text(20,179,T('3 trạng thái · 2 thông điệp','3 states · 2 messages'));
   r=`<strong>${T('Một bit là đủ cho nhiệm vụ này.','One bit is enough for this task.')}</strong>${T('Giải mã chọn một vị trí bằng 1. Tái dựng chính xác một trong 3 trạng thái cần 2 bit cố định.','The decoder selects a position equal to 1. Exact reconstruction of one of 3 states needs 2 fixed-length bits.')}`;
   note.textContent=T('Nguồn biết trạng thái. Hai phía cùng biết họ bài toán; vị trí đếm từ 1.','The source knows the state. Both parties know the task family; positions start at 1.');
  }else if(kind==='parity'){
   const original=[[1,1,0],[0,1,1]];const after=original.map(a=>a.map((x,i)=>v.phase&&i===v.i-1?0:x));
   after.forEach((a,j)=>{s+=text(6,55+j*72,j?'B':'A');a.forEach((b,i)=>{s+=rect(27+i*57,25+j*72,44,43,v.phase&&i===v.i-1?'#e9c994':'#ddd8ca');s+=text(44+i*57,52+j*72,b);});s+=text(211,53+j*72,`→ ${parity(a)}`);});
   s+=text(24,188,T('Parity = số bit 1, modulo 2','Parity = number of 1s, modulo 2'),'tiny');const same=parity(after[0])===parity(after[1]);
   r=`<strong>${same?T('Hai đầu ra vẫn giống nhau.','The outputs still agree.'):T('Một mã cũ, hai đáp án mới.','One old code, two new answers.')}</strong>${T('Thử reset vị trí 1 hoặc 3. Reset vị trí 2 là đối chứng: cặp này chưa tách.','Reset position 1 or 3. Position 2 is a control: this pair does not separate.')}`;
   note.textContent=T('Đây là một cặp minh họa. Kết quả toàn bộ họ trạng thái được chứng minh trong bài.','This pair illustrates the mechanism. The manuscript proves the result for the whole state family.');
  }else if(kind==='conflict'){
   const chosen=Array.from({length:v.count},(_,i)=>i),common=conflicts(chosen);
   [[2,3],[1,3],[1,2]].forEach((a,i)=>{s+=rect(15,15+i*53,270,41,i<v.count?'#e0e9e1':'#eeece5');s+=text(30,42+i*53,`${String.fromCharCode(65+i)} → {${a.join(', ')}}`);});
   s+=text(20,195,T('Giao chung','Intersection')+`: ${common.length?'{'+common.map(i=>i+1).join(', ')+'}':'∅'}`);warning=!common.length;
   r=`<strong>${common.length?T('Có hành động dùng chung.','A common action exists.'):T('Không có hành động cho cả ba.','No action works for all three.')}</strong>${T('A ∩ B = {3}; A ∩ C = {2}; B ∩ C = {1}. Mọi cặp đều có giao, nhưng giao cả ba rỗng.','A ∩ B = {3}; A ∩ C = {2}; B ∩ C = {1}. Every pair intersects, but all three do not.')}`;
   note.textContent=T('Các hành động là vị trí đơn; không cho phép đoạn rỗng, đúng giả thiết của ví dụ.','Actions are singleton positions; the empty interval is excluded, as in the example.');
  }else if(kind==='robust'){
   const c=certificate([3,1,5],2.5,[v.epsilon,v.epsilon,v.epsilon],v.tau,{a:2,b:2});
   [3,1,5].forEach((x,i)=>{const xx=25+i*88,yy=177-x*25;s+=rect(xx,yy,50,x*25,i===2?'#27756a':'#b6b9aa');s+=line(xx+25,yy-v.epsilon*25,xx+25,yy+v.epsilon*25,'#a33a2b');s+=line(xx+14,yy-v.epsilon*25,xx+36,yy-v.epsilon*25,'#a33a2b');s+=line(xx+14,yy+v.epsilon*25,xx+36,yy+v.epsilon*25,'#a33a2b');s+=text(xx+20,199,x);});warning=!c.valid;
   r=`<strong>${c.valid?T('Đoạn [3] được bảo đảm.','Interval [3] is certified.'):T('Đoạn [3] mất bảo đảm.','Interval [3] is not certified.')}</strong>${T('Đối thủ sát nhất','Tightest competitor')}: [${c.worst.a+1}, ${c.worst.b+1}]<br>${T('Chênh lệch − ngân sách nhiễu','Gap − perturbation budget')} = ${num(c.worst.gap)} − ${num(c.worst.risk)} = ${num(c.worst.margin)}`;
   note.textContent=T('x = (3, 1, 5), α = 2,5. Toàn hộp sai số độc lập. Mất bảo đảm không có nghĩa mọi trạng thái thật đều làm quyết định sai.','x = (3, 1, 5), α = 2.5. Full independent error box. Loss of certification does not mean the decision is wrong for every true state.');
  }else if(kind==='age'){
   const delta=.1+v.speed*v.time;const c=certificate([3,1,5],2.5,[delta,delta,delta],.05,{a:2,b:2});warning=!c.valid;
   const scale=40,mid=150,y=62;s+=text(20,22,T('Giá trị mẫu: 3','Sample value: 3'));s+=rect(Math.max(10,mid-delta*scale),y,Math.min(280,2*delta*scale),45,'#d7e7df');s+=line(12,85,288,85);s+=line(mid,50,mid,120,'#27756a');s+=text(20,148,`δ(t) = 0.1 + ${num(v.speed)} × ${num(v.time)}`);s+=text(20,182,`δ(t) = ${num(delta)}`);
   r=`<strong>${c.valid?T('Chứng chỉ quyết định còn hiệu lực.','The decision is still certified.'):T('Chứng chỉ quyết định đã hết hiệu lực.','The decision certificate has expired.')}</strong>${T('Cận sai số mở rộng theo thời gian. Đây là tập khả dĩ, không phải quỹ đạo đã đo.','The error bound expands over time. This is a set of possibilities, not a measured trajectory.')}`;
   note.textContent=T('Dùng lại ví dụ (3, 1, 5), α = 2,5; η = 0,1, τ = 0,05. Cận v phải hợp lệ trong khoảng thời gian đang xét.','Uses (3, 1, 5), α = 2.5; η = 0.1, τ = 0.05. The speed bound must hold over the time interval shown.');
  }else if(kind==='timing'){
   const points=Array.from({length:21},(_,i)=>({q:i+4,...timing(i+4)}));const max=Math.max(...points.map(p=>p.upper));const X=q=>30+(q-4)*12,Y=x=>170-x/max*135;
   s+=line(30,25,30,170)+line(30,170,275,170);for(const key of ['upper','lower'])s+=`<polyline fill="none" stroke="${key==='upper'?'#27756a':'#a33a2b'}" stroke-width="2" points="${points.map(p=>`${X(p.q)},${Y(p[key])}`).join(' ')}"/>`;
   const current=timing(v.q);s+=line(X(v.q),25,X(v.q),170,'#aaa59a');s+=`<circle cx="${X(v.q)}" cy="${Y(current.upper)}" r="5" fill="#27756a"/>`;s+=text(28,190,'4')+text(260,190,'24 q')+text(36,20,T('Cận sai số','Error bounds'),'tiny');
   r=`<strong>q = ${v.q} · t = ${num(current.finish)}</strong>${T('Cận dưới','Lower bound')}: ${num(current.lower)}<br>${T('Cận trên đạt được','Achievable upper bound')}: ${num(current.upper)}<br>U(11) = ${num(timing(11).upper)} &lt; L(20) = ${num(timing(20).lower)}`;
   note.textContent=T('Xanh: cận trên; đỏ: cận dưới. Các lịch bắt buộc hoàn tất khác thời điểm. Đây không phải sai số tối ưu chính xác cho từng q.','Green: upper bound; red: lower bound. Required schedules finish at different times. These are not exact optimum errors for each q.');
  }
  figure.innerHTML=`<svg viewBox="0 0 300 210" role="img" aria-label="${titles[kind]}">${s}</svg>`;result.innerHTML=r;result.classList.toggle('warning',warning);
 }
 function stop(){clearInterval(timer);timer=null;root.querySelector('[data-do=play]').textContent=T('Chạy','Play');root.querySelector('[data-do=play]').setAttribute('aria-pressed','false');}
 function step(){const key=kind==='parity'?'phase':Object.keys(inputs)[0],i=inputs[key];let value=Number(i.value)+Number(i.step)*(kind==='age'?5:1);if(value>Number(i.max)+1e-8)value=Number(i.min);i.value=value;tick++;draw();}
 root.querySelector('[data-do=step]').onclick=()=>{stop();step();};root.querySelector('[data-do=reset]').onclick=()=>{stop();for(const [k,v] of Object.entries(defaults))inputs[k].value=v;tick=0;draw();};
 root.querySelector('[data-do=play]').onclick=()=>{if(timer){stop();return;}root.querySelector('[data-do=play]').textContent=T('Dừng','Pause');root.querySelector('[data-do=play]').setAttribute('aria-pressed','true');timer=setInterval(step,matchMedia('(prefers-reduced-motion: reduce)').matches?1500:850);};
 Object.values(inputs).forEach(i=>i.addEventListener('input',()=>{stop();draw();}));
 new IntersectionObserver(entries=>{if(!entries[0].isIntersecting)stop();}).observe(root);
 document.addEventListener('visibilitychange',()=>{if(document.hidden)stop();});draw();root.dataset.ready='true';
}
document.querySelectorAll('[data-lab]').forEach(mount);

// Editorial worked example for the institutional paper; no empirical claim.
import {survivalPath} from './survival-model.mjs';
document.querySelectorAll('[data-survival]').forEach(root=>{
 const inputs=[...root.querySelectorAll('input[data-year]')];
 const result=root.querySelector('.survival-result');
 function update(){
  const values=inputs.map(input=>Number(input.value)/100);
  inputs.forEach(input=>input.parentElement.querySelector('output').textContent=`${input.value}%`);
  const path=survivalPath(values),last=path.at(-1);
  result.textContent=`3-year survival: ${(last.survival*100).toFixed(3)}% · cumulative exit risk: ${(last.exitRisk*100).toFixed(3)}%. ${last.exitRisk>.2?'Above':'At or below'} the illustrative 20% warning threshold.`;
 }
 inputs.forEach(input=>input.addEventListener('input',update));
 root.querySelector('[data-reset-survival]').addEventListener('click',()=>{inputs.forEach((input,i)=>input.value=[5,8,12][i]);update();});
 update();root.dataset.ready='true';
});
