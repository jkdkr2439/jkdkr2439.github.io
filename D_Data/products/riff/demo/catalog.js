// Only these built-in renderers can receive data from the catalog.
export const types={
 keys:{name:'Pocket Keys',category:'Music',desc:'Make a melody on a tiny eight-step synth.',color:'#c2adff',defaults:{notes:[0,2,4,3,2,null,1,2],tone:'Glass'}},
 sky:{name:'Cloud Hop',category:'Games',desc:'Time your jumps through a sky of floating islands.',color:'#ffbd95',defaults:{pace:2,sky:'Sunset'}},
 drums:{name:'Beat Blocks',category:'Music',desc:'Build an eight-step groove with four drum pads.',color:'#d2f77b',defaults:{rows:[17,68,170,8],bpm:110}},
 bloom:{name:'Petal Lab',category:'Art',desc:'Grow a geometric flower and save it as a poster.',color:'#ffc4d9',defaults:{petals:16,twist:32,palette:'Candy'}},
 focus:{name:'Tomato Time',category:'Tools',desc:'A playful focus timer with a little break built in.',color:'#ff9178',defaults:{minutes:25,rest:5}},
 pairs:{name:'Flip Friends',category:'Games',desc:'Flip the tiles and match every illustrated pair.',color:'#98e2d2',defaults:{pairs:6,theme:'Shapes'}}
}
export const palettes={Candy:['#ffb9d5','#ff5529','#632cd7','#ffd441'],Ocean:['#b7f7f0','#4261f6','#171883','#a4f599'],Citrus:['#fff3aa','#ff7439','#19865e','#eeff91']}
export const allowed=(k)=>Object.hasOwn(types,k)
export const integer=(v,min,max)=>Number.isInteger(v)&&v>=min&&v<=max
const checks={
 keys:c=>Array.isArray(c.notes)&&c.notes.length===8&&c.notes.every(n=>n===null||integer(n,0,4))&&['Glass','Warm','Neon'].includes(c.tone),
 sky:c=>integer(c.pace,1,4)&&['Sunset','Daylight','Twilight'].includes(c.sky),
 drums:c=>Array.isArray(c.rows)&&c.rows.length===4&&c.rows.every(n=>integer(n,0,255))&&integer(c.bpm,70,160),
 bloom:c=>integer(c.petals,6,28)&&integer(c.twist,0,80)&&Object.hasOwn(palettes,c.palette)&&typeof c.palette==='string',
 focus:c=>integer(c.minutes,1,60)&&integer(c.rest,1,15),
 pairs:c=>integer(c.pairs,3,8)&&['Shapes','Fruit','Space'].includes(c.theme)
}
export function valid(kind,c){
 if(!allowed(kind)||!c||typeof c!=='object'||Array.isArray(c))return false
 const fields=Object.keys(types[kind].defaults)
 return fields.length===Object.keys(c).length&&fields.every(f=>Object.hasOwn(c,f))&&checks[kind](c)
}
