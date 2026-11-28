import test from 'node:test';
import assert from 'node:assert/strict';
import {survivalPath} from '../../../D_Display/platform/papers/survival-model.mjs';
test('conditional hazards reproduce the manuscript worked example',()=>{
 const path=survivalPath([.05,.08,.12]);
 assert.ok(Math.abs(path[0].survival-.95)<1e-12);
 assert.ok(Math.abs(path[1].survival-.874)<1e-12);
 assert.ok(Math.abs(path[2].survival-.76912)<1e-12);
 assert.ok(Math.abs(path[2].exitRisk-.23088)<1e-12);
});
test('zero hazards, certain exit and input boundaries',()=>{
 assert.deepEqual(survivalPath([0,0,0]).map(x=>x.survival),[1,1,1]);
 assert.deepEqual(survivalPath([.1,1,.5]).map(x=>x.survival),[.9,0,0]);
 for(const hazard of [-.1,1.01,NaN,Infinity])assert.throws(()=>survivalPath([hazard]),RangeError);
});
