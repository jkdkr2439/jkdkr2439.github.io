import test from 'node:test';
import assert from 'node:assert/strict';
import {normalize,rank} from '../../../D_Display/platform/discovery/search.mjs';

const items=[
  {url:'/writing/a/',title:'Hiểu lầm lượng tử',title_en:'Quantum misconceptions',date:'2026-11-28',kind:'article',summary:'',text:'phép đo'},
  {url:'/papers/b/',title:'Thông tin và quyết định',title_en:'Information and decision',date:'2026-11-29',kind:'paper',summary:'',text:'quantum physics'},
];
test('Vietnamese accents and đ are equivalent; English title ranks above body',()=>{
  assert.equal(normalize('ĐO LƯỜNG'),'do luong');
  assert.equal(rank(items,'luong tu')[0].url,'/writing/a/');
  assert.deepEqual(rank(items,'quantum').map(x=>x.url),['/writing/a/','/papers/b/']);
});
test('AND terms, type filtering, empty search and hostile query remain literal',()=>{
  assert.equal(rank(items,'quantum','paper').length,1);
  assert.equal(rank(items,'quantum absent').length,0);
  assert.equal(rank(items,'<img onerror=alert(1)>').length,0);
  assert.equal(rank(items,'')[0].url,'/papers/b/');
});
