import assert from 'node:assert/strict'
import {test} from 'node:test'
import {sampleStatuses,updateStatus,validStatuses} from '../../../D_Data/products/riff/demo/status.js'

const fixture=()=>({actor:'kevin', statuses:sampleStatuses()})
const run=(data,action,extra={})=>updateStatus(data,{action,...extra},id=>id==='cloud-hop')

test('Riff accepts text alone, limits length and only links available apps',()=>{
 const d=fixture()
 const id=run(d,'postStatus',{text:'  Hello / Xin chào 😄 '})
 assert.equal(d.statuses[0].id,id)
 assert.equal(d.statuses[0].text,'Hello / Xin chào 😄')
 assert.equal(d.statuses[0].app,null)
 for(const text of [' ','x'.repeat(501)])assert.throws(()=>run(d,'postStatus',{text}))
 assert.throws(()=>run(d,'postStatus',{text:'Hey',app:'hidden'}))
 run(d,'postStatus',{text:'Play!',app:'cloud-hop'})
 assert.equal(d.statuses[0].app,'cloud-hop')
 assert.ok(validStatuses(d.statuses,Boolean,Boolean))
 d.actor=null
 assert.throws(()=>run(d,'postStatus',{text:'Guest'}))
})
test('Riff profiles own their posts and replies, with one reversible reaction per person',()=>{
 const d=fixture()
 const id=run(d,'postStatus',{text:'Hey'})
 run(d,'editStatus',{id,text:'Hi'})
 const p=d.statuses[0]
 assert.equal(p.text,'Hi')
 d.actor='mina'
 assert.throws(()=>run(d,'removeStatus',{id}))
 assert.throws(()=>run(d,'editStatus',{id,text:'Changed'}))
 run(d,'reply',{id,text:'Hey!'})
 const replyId=p.replies[0].id
 for(const index of [0,2])run(d,'react',{id,index})
 assert.deepEqual(p.votes,{mina:2})
 run(d,'react',{id,index:2})
 assert.deepEqual(p.votes,{})
 d.actor='kevin'
 assert.throws(()=>run(d,'removeReply',{id,replyId}))
 d.actor='mina'
 run(d,'removeReply',{id,replyId})
 assert.equal(p.replies.length,0)
 d.actor='kevin'
 run(d,'removeStatus',{id})
 assert.ok(!d.statuses.includes(p))
})
