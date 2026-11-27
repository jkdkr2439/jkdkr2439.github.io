// Pure companions to the manuscript's declared finite examples.
export function decision(i){const states=[[0,1,1],[1,0,1],[1,1,0]];return {state:states[i],message:i===0?0:1,action:i===0?1:0};}
export function parity(bits){return bits.reduce((a,b)=>a^b,0);}
export function conflicts(selected){return [0,1,2].filter(a=>selected.every(i=>i!==a));}
export function intervals(x,alpha){const out=[];for(let a=0;a<x.length;a++)for(let b=a;b<x.length;b++)out.push({a,b,score:x.slice(a,b+1).reduce((u,v)=>u+v,0)-alpha*(b-a+1)});return out;}
export function certificate(x,alpha,delta,tau,fixed=null){
  const all=intervals(x,alpha);const I=fixed?all.find(v=>v.a===fixed.a&&v.b===fixed.b):all.reduce((a,b)=>a.score>=b.score?a:b);
  const rivals=all.filter(J=>J!==I).map(J=>{let risk=0;for(let k=0;k<x.length;k++)if((k>=I.a&&k<=I.b)!==(k>=J.a&&k<=J.b))risk+=delta[k];risk+=tau*Math.abs((I.b-I.a)-(J.b-J.a));return {...J,gap:I.score-J.score,risk,margin:I.score-J.score-risk};});
  const worst=rivals.reduce((a,b)=>a.margin<b.margin?a:b);return {I,all,worst,valid:worst.margin>=-1e-10};
}
export function error(L,b,d,k){return Math.min(d/2+L/(4*k),d/2+b/(4*(k-1)),(b+2*k*d)/(2*(2*k-1)));}
export function timing(q){const d=.1*(1+q/10);return {lower:error(100,1,d,2)+.01,upper:error(100,1+101*2**(-q),d,2)+.01,finish:1+q/10+.1};}
