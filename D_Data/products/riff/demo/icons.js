const paths={
 comment:'<path d="M21 11.5a9 9 0 0 1-9 9 9.4 9.4 0 0 1-4-.9L3 21l1.5-4.8A9 9 0 1 1 21 11.5Z"/><path d="M8 10h8m-8 4h5"/>',
 discover:'<circle cx="12" cy="12" r="9.3"/><path d="m16 8-2.5 5.5L8 16l2.5-5.5z"/>',
 bookmark:'<path d="M6 3.5h12a1 1 0 0 1 1 1v16.2l-7-4.5-7 4.5V4.5a1 1 0 0 1 1-1Z"/>',
 grid:'<rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/>',
 search:'<circle cx="10.8" cy="10.8" r="7.4"/><path d="m16.4 16.4 4.4 4.4"/>',
 plus:'<path d="M5 12h14M12 5v14"/>',close:'<path d="M6 6l12 12M18 6 6 18"/>',
 down:'<path d="m6 9 6 6 6-6"/>',left:'<path d="m15 6-6 6 6 6"/>',right:'<path d="m9 6 6 6-6 6"/>',
 play:'<path d="M6.8 4.5v15L19 12z" fill="currentColor" stroke-width="2.3"/>',pause:'<path d="M8 5v14M16 5v14" stroke-width="5"/>',
 remix:'<path d="M3 6h2.7c5.4 0 6.5 12 12 12H21m-3.5-3.5L21 18l-3.5 3.5M3 18h2.8c1.6 0 3-1.5 4-3M14 9c1.1-1.9 2-3 4-3h3m-3.5-3.5L21 6l-3.5 3.5"/>',
 heart:'<path d="M12 20.7S2.5 15.4 2.5 8.6c0-5.4 6.3-7.1 9.5-2.5 3.2-4.6 9.5-2.9 9.5 2.5 0 6.8-9.5 12.1-9.5 12.1Z"/>',
 share:'<path d="M12 15V2m-5 5 5-5 5 5M5 10H3.5v10.5h17V10H19"/>',
 check:'<path d="m4 12 5 5L20 6"/>',more:'<path d="M5 12h.1M12 12h.1M19 12h.1" stroke-width="4"/>',
 sort:'<path d="M3 6h18M3 12h12M3 18h6"/>',
 star:'<path d="M12 2Q13 11 22 12Q13 13 12 22Q11 13 2 12Q11 11 12 2Z" fill="currentColor"/>',
 music:'<path d="M8 16V6l12-3v10M8 9l12-3"/><ellipse cx="5" cy="17" rx="3" ry="2.6"/><ellipse cx="17" cy="14" rx="3" ry="2.6"/>',
 game:'<path d="M8 6h8q4 0 5 6l1 5q-.7 5-6-1H8q-5 6-6 1l1-5q1-6 5-6M6 11h4m-2-2v4m7-1h.1m2-2h.1"/>',
 art:'<path d="M12 3a9 9 0 1 0 0 18c3 0-1-5 3-5 9 0 8-13-3-13Z"/><path d="M7 10h.1m3-3h.1m5 1h.1m2 4h.1M7 14h.1" stroke-width="2.5"/>',
 tools:'<path d="M3 7h4m4 0h10M3 17h10m4 0h4"/><circle cx="9" cy="7" r="2.4"/><circle cx="15" cy="17" r="2.4"/>',
 reset:'<path d="M4 11a8 8 0 1 1 1 5M4 5v6h6"/>',volume:'<path d="M3 9v6h4l5 4V5L7 9H3m13-1q4 4 0 8m3-11q7 7 0 14"/>',mute:'<path d="M3 9v6h4l5 4V5L7 9H3m13 0 6 6m-6 0 6-6"/>'
}
export function icon(name,size=18,fill=false){
 return '<svg aria-hidden="true" width="'+size+'" height="'+size+'" viewBox="0 0 24 24" fill="'+(fill?'currentColor':'none')+'" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">'+paths[name]+'</svg>'
}
export function avatar(id,size=32){
 const [bg,skin,hair,shirt,fringe,glasses]=({
  kevin:['#c3adff','#fbb489','#211d2c','#393045','M16 28Q10 14 22 13Q19 6 32 10Q45 7 47 17Q56 17 49 30L44 23L37 24L42 19Q33 24 22 21Z',true],
  mina:['#ffd776','#ffc999','#302031','#ff6f51','M11 38Q6 3 32 6Q56 5 53 40L46 38L41 20L38 25L32 18L30 25H18L17 38Z',false],
  sam:['#b6e8fa','#9b593d','#2b202b','#5153db','M15 30Q8 29 11 20Q9 12 19 12Q26 3 34 10Q45 4 49 15Q59 18 49 30L44 25L39 20Q30 25 23 20L20 28Z',false],
  linh:['#ffaab9','#f3ad75','#261f23','#546de4','M13 34Q5 12 19 13Q23 3 38 8Q55 11 50 32L44 28L42 17Q37 28 20 25L18 34Z',true],
  theo:['#caf381','#e59768','#783e25','#37363c','M14 33Q8 29 12 22Q5 13 18 13Q17 2 30 9Q41 2 44 12Q58 11 50 31L45 28L42 20Q37 27 27 21L22 24L18 30Z',false]
 })[id]||['#ddd','#ddd','#888','#888','',false]
 return `<svg class="avatar" aria-hidden="true" viewBox="0 0 64 64" width="${size}" height="${size}"><rect width="64" height="64" fill="${bg}"/><path d="M6 65Q7 48 32 48Q57 48 58 65" fill="${shirt}"/><path d="M26 43v10q6 7 12 0V43" fill="${skin}"/><circle cx="17" cy="34" r="5" fill="${skin}"/><circle cx="47" cy="34" r="5" fill="${skin}"/><rect x="16" y="12" width="32" height="38" rx="15" fill="${skin}"/><path d="${fringe}" fill="${hair}"/><g stroke="#251e24" fill="none" stroke-width="2.2" stroke-linecap="round"><path d="M25 31v2m14-2v2m-11 8q4 3 8 0"/>${glasses?'<circle cx="25" cy="32" r="6"/><circle cx="39" cy="32" r="6"/><path d="M31 32h2"/>':''}</g></svg>`
}
