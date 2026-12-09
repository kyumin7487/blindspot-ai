import assert from 'node:assert/strict';
import {createRequire} from 'node:module';
import {extract,pdfPages} from './document-ai.mjs';
const require=createRequire(import.meta.url),D=require('./document-engine.js'),E=require('./engine.js');
const sample=D.samples[1],pages=D.blocks([{label:'PDF p.2',text:sample.text}]);
const raw={blockId:'1',part:'교각 P-03',type:'보수',date:'2024-03-05',quote:sample.events[0][2]};
const result=D.validate([raw,{...raw,quote:'존재하지 않는 문장'},{...raw,blockId:'2'},raw],pages);
assert.equal(result.events.length,1);assert.equal(result.rejected.length,3);assert.equal(result.events[0].lineStart,2);assert.equal(result.events[0].label,'PDF p.2');
assert.equal(D.validate([{...raw,part:'환각 부재',date:'2024-04-05'}],pages).events[0].part,'');assert.equal(D.validate([{...raw,date:'2024-04-05'}],pages).events[0].date,'');
assert.equal(D.date('2025년 2월 30일'),'');assert.equal(D.date('2024년 2월 29일'),'2024-02-29');assert.throws(()=>D.blocks([{text:'a'.repeat(15001)}]));
const ambiguous=D.blocks([{label:'본문',text:raw.quote+'\n'+raw.quote}]);assert.equal(D.validate([raw],ambiguous).events.length,0);
const ev={...result.events[0],method:'테스트'},doc={id:'D1',name:sample.name,pages,demo:true};const fields={facility:'DEMO-A',part:'교각 P-03',date:'2024-03-05',type:'보수',note:'첫 줄 시설물 ID 확인',confirmed:true};
assert.throws(()=>D.confirmEvent(ev,doc,{...fields,confirmed:false}));assert.throws(()=>D.confirmEvent(ev,doc,{...fields,note:''}));assert.throws(()=>D.confirmEvent(ev,doc,{...fields,date:'2025-02-30'}));assert.throws(()=>D.confirmEvent({...ev,offset:0},doc,fields));assert.equal(D.confirmEvent(ev,doc,fields).original.lineStart,2);
const rows=[];for(const [i,s] of D.samples.entries()){const ps=D.blocks([{label:'본문',text:s.text}]);for(const e of D.sampleEvents(i,ps)){if(!e.date)continue;rows.push(D.confirmEvent({...e,method:'가상'}, {id:`D${i}`,name:s.name,pages:ps,demo:true},{facility:'DEMO-A',part:e.part,date:e.date,type:e.type,note:'시설물 ID 확인',confirmed:true}))}}
assert.equal(rows.length,4);assert.equal(rows.filter(r=>r.type==='보수').length,1);assert.equal(E.analyze(rows)[0].kind,'보수 후 검증 근거 미확인');
const neg=D.blocks([{text:'2025년 5월 1일 교각 P-03 재측정 기록 없음.'}]);const bad=D.validate([{blockId:'1',quote:neg[0].text,type:'검증',date:'2025-05-01',part:'교각 P-03'}],neg).events[0];assert(bad.flags.some(f=>f.includes('부정')));
const mock=await extract(pages,'test',async(url,opts)=>{assert.equal(url,'http://127.0.0.1:11434/api/generate');assert.equal(JSON.parse(opts.body).format,'json');return {ok:true,json:async()=>({response:JSON.stringify({events:[raw,{...raw,quote:'환각 인용입니다.'}]})})}});assert.equal(mock.events.length,1);assert.equal(mock.rejected.length,1);await assert.rejects(()=>extract(pages,'test',async()=>({ok:true,json:async()=>({response:'{}'})})));await assert.rejects(()=>pdfPages('bad'));
console.log('Document tests passed: exact evidence, line and page provenance, duplicate rejection, explicit date, approval guard, mock model response, cross-document rules and invalid PDF.');
