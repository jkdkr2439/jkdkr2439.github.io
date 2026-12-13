import {types,palettes} from './catalog.js'
const repeat=(n,f)=>Array.from({length:n},(_,i)=>f(i)).join('')
const ink='#191720',white='#fffdf2',yellow='#ffdc55',orange='#ff683c'
const r=(x,y,w,h,c,rx=10,sw=3)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${rx}" fill="${c}" stroke="${ink}" stroke-width="${sw}"/>`
const circ=(x,y,m,c,sw=3)=>`<circle cx="${x}" cy="${y}" r="${m}" fill="${c}" stroke="${ink}" stroke-width="${sw}"/>`
const path=(d,c=ink,s=0,b=ink)=>`<path d="${d}" fill="${c}" stroke="${b}" stroke-width="${s}" stroke-linejoin="round" stroke-linecap="round"/>`
const g=(x,y,body,angle=0,size=1)=>`<g transform="translate(${x} ${y}) rotate(${angle}) scale(${size})">${body}</g>`
const spark=(x,y,size=1,c=white)=>g(x,y,path('M0 -26Q3 -2 22 0Q3 2 0 26Q-3 2 -22 0Q-3 -2 0 -26Z',c,2.6),10,size)
function star(x,y,s){
 const d=repeat(10,i=>{let a=i*Math.PI/5-Math.PI/2,r=i%2?23:41;return (i?' L':'M')+Math.cos(a)*r+' '+Math.sin(a)*r})+'Z'
 return g(x,y,path(d,yellow,3)+path('M-8 -5v5M7 -5v5M-7 7Q0 14 7 7','none',3.2),15,s)
}
const logo=(x,y)=>g(x,y,repeat(3,i=>r(i*10,i===1?-5:0,7,i===1?28:18,ink,4,0)),12,1.1)
const note=(x,y,a,s)=>g(x,y,path('M0 0V-40L34 -47V-10H28V-35L6 -30V0Z')+'<ellipse rx="12" ry="8.8" cx="-5" cy="0"/><ellipse rx="12" ry="8.8" cx="22" cy="-9"/>',a,s)
const knob=(x,y,col,a)=>g(x,y,circ(0,5,15,ink)+circ(0,0,15,col)+g(0,0,path('M0 -12v8','none',3),a))
function keyboard(night){
 let c=night?'#9289fd':'#ff784f',side=night?'#625de7':'#de4933'
 const cable=path('M346 107C393 -9 555 0 517 65C488 116 428 33 553 29Q619 30 663 -45','none',11)+path('M202 252C100 365 72 244 28 377','none',9)
 const panel=r(4,18,354,190,ink,24)+r(0,14,354,190,side,22)+r(0,0,354,190,c,22,4)+
 r(17,66,320,107,ink,9)+repeat(12,i=>r(20+i*26.2,70,25.8,98,'#d7ceee',5,2.4)+r(20+i*26.2,69,25.8,91,i===7?'#ffe380':white,5,2.4))+
 [1,2,4,5,6,8,9,11].map(i=>r(12+i*26.2,69,16.5,58,ink,3)+r(14+i*26.2,72,10.5,45,'#3c3748',3,0)).join('')+
 logo(24,27)+knob(95,33,white,-44)+knob(136,33,yellow,21)+r(170,15,84,38,ink,6)+repeat(13,i=>{const t=[5,10,18,8,12,25,18,7,12,21,10,6,4][i];return r(180+i*5,34-t/2,2.9,t,'#d9fc84',2,0)})+
 repeat(6,i=>repeat(3,j=>circ(279+i*8,22+j*10,2.1,ink,0)))
 return cable+g(114,101,panel,-10,1.11)+star(516,244,1.12)+note(91,134,-16,1.04)+note(560,164,17,.72)+spark(234,36,.72)+spark(85,216,.6,'#daff6e')+spark(572,218,.46)+spark(477,288,.46)+g(77,60,path('M0 0l-13 -14M-9 12l-21 -3M14 -7l1 -17','none',4),12,.8)
}
function drums(night){
 const colors=night?['#81fadd','#cb94fc','#ff8caa','#e8fb74']:['#ff785a','#ffcc58','#c4acff','#f6f7e2']
 let panel=r(2,12,301,222,ink,24)+r(0,0,300,220,'#353548',24,4)+r(19,17,118,31,'#14141c',7)+
 repeat(14,i=>r(26+i*7,39-((i*17)%15),5,4+((i*17)%15),'#c9fa70',1,0))+
 knob(170,32,'#ffbd46',25)+knob(212,32,white,-35)+knob(254,32,'#ceaeff',45)+
 repeat(12,i=>g(19+(i%4)*67,63+Math.floor(i/4)*50,r(0,4,60,41,ink,8)+r(0,0,60,41,colors[[0,1,2,3,2,0,1,2,3,2,0,1][i]],8)+r(6,5,48,4,'#ffffff80',2,0)))
 return path('M357 68 C433 -57 526 172 662 12','none',10)+g(165,24,panel,8,1.08)+spark(107,165,1.05)+spark(525,220,.65)+note(510,125,18,.9)+g(90,75,path('M-20 -3L-6 -34L-1 -16L19 -23L-5 9L-6 -6Z',orange,3),-12,1.2)
}
export function flower(c){
 const [bg,a,b,d]=palettes[c.palette],n=c.petals
 const layer=(rx,ry,offset,color,alt,angle)=>repeat(n,i=>`<ellipse cx="0" cy="-${offset}" rx="${rx}" ry="${ry}" transform="rotate(${i*360/n+angle})" fill="${i%2?alt:color}"/>`)
 return g(320,170,layer(39,106,105,b,b,c.twist)+layer(30,96,90,a,d,c.twist*1.4)+layer(25,79,69,b,b,c.twist*.5)+layer(18,62,53,bg,bg,c.twist*2)+layer(13,49,42,a,a,c.twist)+layer(10,31,28,d,d,c.twist/2)+circ(0,0,27,b,0),0,1.11)
}
export const birdPixels=['....kkkkk.....','..kkwwwwwk....','.kyyyykwkwk...','kyyyyykwwwk...','kwwwwyykkkko..','kwwwkykoooook.','.kkkyyykkkkk..','..kooooyyk....','...kkkkkk.....']
export const birdColors={k:'#291f36',y:'#ffe74d',o:'#ff663b',w:'#fffde5'}
export function skyArt(sky='Sunset'){
 const cols=sky==='Sunset'?['#ff9c97','#ffdb93','#e88c99','#b76891']:sky==='Daylight'?['#78cfff','#b6efee','#6ecbc6','#418d99']:['#6855bc','#fd92bf','#7054b2','#513684']
 let out=repeat(34,i=>r(0,i*10,640,11,mix(cols[0],cols[1],i/30),0,0))+circ(448,130,75,'#fff2ba',0)
 const cloud=(x,y,z)=>g(x,y,path('M0 0V-16H15V-33H37V-45H67V-34H84V-18H105V-10H126V0Z','#fff5dc')+r(-16,7,46,7,'#fff5dc',0,0),0,z)
 out+=cloud(2,124,1.1)+cloud(371,170,.7)+cloud(525,80,.9)+cloud(94,204,.58)
 for(let k=0;k<2;k++)out+=repeat(64,i=>{let h=Math.round((3.1+Math.sin(i*.21+k)*1.7+Math.cos(i*.49)*1.1)*12)+k*47;return r(i*10,225+h,11,172,cols[k+2],0,0)})
 out+=g(221,83,birdPixels.map((row,j)=>[...row].map((c,i)=>c==='.'?'':r(i*13,j*13,13.2,13.2,birdColors[c],0,0)).join('')).join(''),-6)+repeat(3,i=>r(159-i*20,110+i*22,45,8,white,0,0))+repeat(3,i=>g(475+i*61,223-i*20,r(-16,-20,32,41,'#ffdb4e',9,4)+r(-5,-12,9,24,'#f89b36',2,0)))
 return out
}
function mix(a,b,f){return 'rgb('+[1,3,5].map(i=>Math.round(parseInt(a.slice(i,i+2),16)*(1-f)+parseInt(b.slice(i,i+2),16)*f)).join(',')+')'}
function tomato(){
return g(314,180,circ(5,6,115,ink)+circ(0,0,115,'#ff4e35',5)+path('M0 -69Q-25 -102 -85 -90L-43 -115L-64 -135L-7 -126L10 -155L19 -125L71 -132L48 -110L77 -91Q42 -99 0 -69','#7cdc6a',4)+circ(0,6,85,white,4)+repeat(12,i=>g(0,6,path('M0 -75v9','none',4),i*30))+path('M-33 -24L0 6L44 -13','none',8)+circ(0,6,9,yellow),-9)+spark(112,130)+spark(485,60,.6)+star(517,218,.9)
}
function cards(){
 const card=(x,y,a,c)=>g(x,y,r(4,6,169,214,ink,21)+r(0,0,169,214,c,21,4)+circ(84,103,57,yellow,4)+path('M64 86v12m40 -12v12M61 117Q85 148 107 117','none',7)+circ(17,18,4,ink)+circ(151,195,4,ink),a)
 return card(99,98,-16,white)+card(332,35,16,'#cdb6ff')+spark(86,68,.73,yellow)+spark(537,203)+spark(308,283,.61)
}
export function artwork(kind,night=false,hero=false,cover=null){
 const bg=kind==='bloom'?palettes[cover?.palette||'Candy'][0]:night?(kind==='drums'?'#8bbbff':'#9084ed'):types[kind].color
 const drawing=kind==='keys'?keyboard(night):kind==='sky'?skyArt(cover?.sky):kind==='bloom'?flower(cover||types.bloom.defaults):kind==='drums'?drums(night):kind==='focus'?tomato():cards()
 return `<svg class="art" aria-hidden="true" viewBox="0 0 640 340" preserveAspectRatio="xMidYMid ${hero?'meet':'slice'}"><rect width="640" height="340" fill="${bg}"/>${drawing}</svg>`
}
