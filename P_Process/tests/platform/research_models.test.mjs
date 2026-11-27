import test from 'node:test';
import assert from 'node:assert/strict';
import {decision,parity,conflicts,certificate,timing,intervals} from '../../../D_Display/platform/papers/models.mjs';
test('one-bit decoder succeeds for every declared state',()=>{for(let i=0;i<3;i++){const d=decision(i);assert.equal(d.state[d.action],1);assert.ok([0,1].includes(d.message));}});
test('reset reveals a distinction lost by parity',()=>{assert.equal(parity([1,1,0]),parity([0,1,1]));assert.notEqual(parity([0,1,0]),parity([0,1,1]));});
test('pairwise compatibility does not imply common action',()=>{for(const pair of [[0,1],[0,2],[1,2]])assert.equal(conflicts(pair).length,1);assert.equal(conflicts([0,1,2]).length,0);});
test('certificate agrees with independent enumeration of all full-box corners',()=>{
 for(const epsilon of [0,.1,.4,.45,.5,1])for(const tau of [0,.05,.2]){
  const c=certificate([3,1,5],2.5,[epsilon,epsilon,epsilon],tau,{a:2,b:2});let valid=true;
  for(let mask=0;mask<16;mask++){
   const x=[3,1,5].map((v,i)=>v+((mask>>i)&1?epsilon:-epsilon)),a=2.5+((mask>>3)&1?tau:-tau);
   const options=intervals(x,a),fixed=options.find(I=>I.a===2&&I.b===2);
   if(options.some(I=>I.score>fixed.score+1e-10))valid=false;
  }assert.equal(c.valid,valid,`epsilon=${epsilon}, tau=${tau}`);
 }
});
test('data age includes the weak-optimal tie boundary',()=>{assert.ok(certificate([3,1,5],2.5,[.45,.45,.45],.05,{a:2,b:2}).valid);assert.ok(!certificate([3,1,5],2.5,[.46,.46,.46],.05,{a:2,b:2}).valid);});
test('timing comparison matches exact fractions in the manuscript',()=>{assert.ok(Math.abs(timing(11).upper-(96733/307200+1/100))<1e-12);assert.ok(Math.abs(timing(20).lower-113/300)<1e-12);assert.ok(timing(11).upper<timing(20).lower);assert.equal(timing(11).finish,2.2);assert.equal(timing(20).finish,3.1);});
