'use strict';
// Focused logic/state tests. The tiny DOM stub is NOT browser, layout, or keyboard QA.
// Run: node verify_exhibit.cjs
const fs = require('node:fs');
const vm = require('node:vm');
const assert = require('node:assert/strict');
const path = require('node:path');
const html = fs.readFileSync(path.join(__dirname, 'index.html'), 'utf8');
const source = html.match(/<script>([\s\S]*)<\/script>/)[1];
const elements = new Map(), handlers = new Map(), timers = new Map();
let now = 0, nextTimer = 0, checks = 0;
function element(id) {
  if (!elements.has(id)) {
    const e = {id, dataset:{}, hidden:false, checked:true, textContent:'', style:{},
      classList:{toggle(){}}, setAttribute(){}, focus(){}, closest(){return this;},
      showModal(){this.open=true;}, close(){this.open=false;}};
    Object.defineProperty(e,'innerHTML',{get(){return this.markup||'';},set(value){this.markup=value;if(id==='phase')element('chart').dataset={};}});
    elements.set(id,e);
  }
  return elements.get(id);
}
const document = {
  getElementById:element, querySelectorAll(){return [];},
  querySelector(selector){return element(selector);},
  addEventListener(type,handler){handlers.set(type,handler);},hidden:false
};
const context = vm.createContext({document,window:{},performance:{now:()=>now},
  setInterval(fn){const id=++nextTimer;timers.set(id,fn);return id;},
  clearInterval(id){timers.delete(id);},console});
vm.runInContext(source,context);
const api=context.window.HomeExhibit;
const plain=x=>JSON.parse(JSON.stringify(x));
function test(name,fn){fn();checks++;console.log('PASS '+name);}
function click(id,dataset={}){handlers.get('click')({target:{id,dataset,closest(){return this;}}});}
function change(name,value,checked=true){handlers.get('change')({target:{id:name,name,value:String(value),checked}});}
function complete(){for(let i=0;i<6;i++)api.nextEvent();}
function tick(ms){now+=ms;for(const fn of [...timers.values()])fn();}
function stateAt(id,time,revealed=false,shared=true,day='compare'){
 return {...api.getState(),investigationId:id,simulatedTimeSeconds:time,contextRevealed:revealed,wearableShared:shared,selectedDay:day};
}
test('standalone script parses and initializes the title screen',()=>assert.equal(api.getState().screen,'landing'));
test('both HTML files have no remote scripts, fonts, images, imports, or fetches',()=>{
 for(const file of ['index.html','exhibit.html']){
  const text=fs.readFileSync(path.join(__dirname,file),'utf8');
  assert(!/<(?:script|link|img|iframe)[^>]+(?:src|href)=["']https?:/i.test(text));
  assert(!/\bfetch\s*\(|@import|url\s*\(\s*["']?https?:|type=["']module/i.test(text));
 }
});
test('no localStorage, sessionStorage, cookies, randomness, or network integration',()=>assert(!/localStorage|sessionStorage|document\.cookie|Math\.random|XMLHttpRequest|WebSocket|sendBeacon/.test(source)));
test('quiet-evening event times and labels match the specification',()=>{
 assert.deepEqual(plain(api.CASES.evening.homeEvents.map(e=>e.t)),[0,5,10,20,80]);
 assert.equal(api.CASES.evening.homeEvents[0].text,'Front door opened');
 assert.equal(api.CASES.evening.homeEvents[1].text,'Front door closed');
});
test('walking events and non-sensor endpoint match the specification',()=>{
 assert.deepEqual(plain(api.CASES.walk.homeEvents.map(e=>[e.t,e.room])),[[0,'living'],[12,'hall'],[24,'kitchen'],[36,'hall'],[48,'living']]);
 assert.equal(api.CASES.walk.homeEvents.some(e=>e.t===60),false);
 assert.equal(api.CASES.evening.homeEvents.some(e=>e.t===600),false);
});
test('no future home events at every whole simulated second',()=>{
 for(const id of ['evening','walk'])for(let t=-1;t<=api.CASES[id].duration;t++){
  const events=api.getVisibleEvents(api.CASES[id],t);
  assert(events.every(e=>e.t<=t));
  assert.equal(events.length,api.CASES[id].homeEvents.filter(e=>e.t<=t).length);
 }
});
test('no future heart-rate samples at every whole simulated second',()=>{
 for(const day of ['A','B'])for(let t=-1;t<=60;t++){
  const samples=api.getVisibleWearableSamples(api.CASES.walk,day,t);
  assert(samples.every(s=>s.t<=t));assert.equal(samples.length,t<0?0:Math.floor(t/12)+1);
 }
});
test('the six-sample means are 90 and 118 bpm, with a 28 bpm difference',()=>{
 const a=api.mean(api.CASES.walk.wearable.A.samples.map(s=>s.value));
 const b=api.mean(api.CASES.walk.wearable.B.samples.map(s=>s.value));
 assert.equal(a,90);assert.equal(b,118);assert.equal(b-a,28);
});
test('partial means use only available samples',()=>{
 const e=api.deriveEvidence(api.CASES.walk,stateAt('walk',12,true));
 assert.equal(api.mean(e.wearable.A.samples.map(s=>s.value)),89);
 assert.equal(api.mean(e.wearable.B.samples.map(s=>s.value)),117);
 assert(!api.deriveInterpretation(e).supported.includes('same scripted task.'));
});
test('wearable data are absent before reveal, even when sharing is selected',()=>{
 for(const id of ['evening','walk'])assert.equal(api.deriveEvidence(api.CASES[id],stateAt(id,api.CASES[id].duration)).wearable,null);
});
test('unshared wearable data are absent after reveal',()=>{
 for(const id of ['evening','walk']){
  const e=api.deriveEvidence(api.CASES[id],stateAt(id,api.CASES[id].duration,true,false));
  assert.equal(e.wearable,null);assert(!/1,800|12,800|90 bpm|118 bpm|28 bpm/.test(JSON.stringify(api.deriveInterpretation(e))));
 }
});
test('Day A, Day B, Compare, reveal and unshare preserve identical home evidence',()=>{
 for(const id of ['evening','walk'])for(const t of [-1,0,12,48,api.CASES[id].duration]){
  const expected=plain(api.getVisibleEvents(api.CASES[id],t));
  for(const day of ['A','B','compare'])for(const revealed of [true,false])for(const shared of [true,false]){
   assert.deepEqual(plain(api.deriveEvidence(api.CASES[id],stateAt(id,t,revealed,shared,day)).home),expected);
  }
 }
});
test('single-day evidence contains only the selected wearable day',()=>{
 for(const id of ['evening','walk'])for(const day of ['A','B'])assert.deepEqual(Object.keys(api.deriveEvidence(api.CASES[id],stateAt(id,60,true,true,day)).wearable),[day]);
});
test('quiet-evening final interpretation is withheld during replay',()=>{
 const e=api.deriveEvidence(api.CASES.evening,stateAt('evening',80,true));
 assert.match(api.deriveInterpretation(e).supported,/still in progress/);
});
test('start clears answers, context and time',()=>{
 click('start');const s=api.getState();assert.equal(s.screen,'investigation');assert.equal(s.simulatedTimeSeconds,-1);assert.equal(s.contextRevealed,false);assert.equal(s.selectedInitialAnswer,null);
});
test('Next event reaches 80 seconds before the final quiet-window checkpoint',()=>{
 for(let i=0;i<5;i++)api.nextEvent();assert.equal(api.getState().simulatedTimeSeconds,80);assert.equal(element('absence').textContent,'');
 api.nextEvent();assert.equal(api.getState().simulatedTimeSeconds,600);assert.match(element('absence').textContent,/8 min 40 sec/);assert.match(element('absence').textContent,/End of observation window/);
 assert.equal(api.getVisibleEvents(api.CASES.evening,600).length,5);
});
test('an unsupported initial choice receives explanation and permits another choice',()=>{
 change('initial',0);assert.match(element('phase').innerHTML,/Look again/);change('initial',2);assert.match(element('phase').innerHTML,/Supported/);assert.match(element('phase').innerHTML,/Reveal wearable clues/);
});
test('evening reveal displays exact step values',()=>{
 click('reveal');assert.equal(api.getState().contextRevealed,true);assert.match(element('chart').innerHTML,/1,800/);assert.match(element('chart').innerHTML,/12,800/);
});
test('unsharing removes chart numbers and dependent displayed conclusions',()=>{
 change('wearable-shared',0,false);assert.equal(api.getState().wearableShared,false);
 assert(!/1,800|12,800/.test(element('chart').innerHTML+element('supported').textContent+element('recorded').textContent+element('takeaway').innerHTML));
 assert.match(element('chart').innerHTML,/not shared/);assert.equal(api.getState().selectedTakeawayAnswer,null);
});
test('day switching while unshared cannot reveal values',()=>{
 click('',{day:'B'});assert(!/1,800|12,800/.test(element('chart').innerHTML));assert.equal(api.getState().selectedDay,'B');
});
test('re-sharing restores only the selected day; Compare restores both',()=>{
 change('wearable-shared',0,true);assert(!/1,800/.test(element('chart').innerHTML));assert.match(element('chart').innerHTML,/12,800/);assert.match(element('takeaway').innerHTML,/Choose Compare/);
 click('',{day:'compare'});assert.match(element('chart').innerHTML,/1,800/);
});
test('takeaway feedback permits retry and a correct answer enables continuation',()=>{
 change('takeaway',1);assert.match(element('takeaway').innerHTML,/Consider the evidence/);assert(!/id="continue"/.test(element('takeaway').innerHTML));
 change('takeaway',0);assert.match(element('takeaway').innerHTML,/Next investigation/);
});
test('Next investigation clears previous responses and wearable context',()=>{
 click('continue');const s=api.getState();assert.equal(s.investigationId,'walk');assert.equal(s.simulatedTimeSeconds,-1);assert.equal(s.selectedInitialAnswer,null);assert.equal(s.contextRevealed,false);assert.equal(s.selectedTakeawayAnswer,null);
});
test('walking path reaches the final sample with no fabricated home event',()=>{
 complete();assert.equal(api.getState().simulatedTimeSeconds,60);assert.equal(api.getVisibleEvents(api.CASES.walk,60).length,5);change('initial',1);click('reveal');assert.match(element('chart').innerHTML,/Mean of six simulated estimates/);assert.match(element('chart').innerHTML,/Difference: 28 bpm/);
});
test('walk privacy toggle removes numbers, cause question and previous answer',()=>{
 change('takeaway',1);change('wearable-shared',0,false);
 assert(!/90|118|28 bpm|poor sleep|higher heart/.test(element('chart').innerHTML+element('supported').textContent+element('takeaway').innerHTML));
 assert.equal(api.getState().selectedTakeawayAnswer,null);
});
test('missing-data takeaway and finishing the exhibit work',()=>{
 change('takeaway',0);click('continue');assert.equal(api.getState().screen,'finish');assert.equal(timers.size,0);
});
test('reset returns to the title and clears both state and rendered question content',()=>{
 click('finish-reset');const s=api.getState();assert.equal(s.screen,'landing');assert.equal(s.selectedInitialAnswer,null);assert.equal(s.selectedTakeawayAnswer,null);assert.equal(s.contextRevealed,false);assert.equal(s.selectedDay,'compare');assert(!/1,800|12,800|118|checked/.test(element('phase').innerHTML+element('takeaway').innerHTML));
});
test('repeated play calls keep exactly one timer',()=>{
 api.startInvestigation('walk');api.play();api.play();api.play();assert.equal(timers.size,1);assert.equal(api.getState().playing,true);
});
test('pause freezes time and derived output',()=>{
 tick(1200);const t=api.getState().simulatedTimeSeconds;assert.equal(t,6);api.stop();assert.equal(timers.size,0);tick(2000);assert.equal(api.getState().simulatedTimeSeconds,t);
});
test('Next event cancels playback rather than adding another loop',()=>{
 api.play();api.nextEvent();assert.equal(timers.size,0);assert.equal(api.getState().playing,false);assert.equal(api.getState().simulatedTimeSeconds,12);
});
test('switching investigations cancels the active timer',()=>{
 api.play();api.startInvestigation('evening');assert.equal(timers.size,0);assert.equal(api.getState().simulatedTimeSeconds,-1);
});
test('quiet replay gives the opening contact event time to be seen',()=>{
 api.play();tick(1200);assert.equal(api.getState().simulatedTimeSeconds,2.5);assert.equal(api.getVisibleEvents(api.CASES.evening,2.5).length,1);api.startInvestigation('evening');
});
test('automatic replay ends cleanly at the endpoint',()=>{
 api.play();tick(12000);assert.equal(api.getState().simulatedTimeSeconds,600);assert.equal(timers.size,0);assert.equal(api.getState().playing,false);
});
test('Replay removes later events and final statistics',()=>{
 api.startInvestigation('walk');complete();change('initial',1);click('reveal');click('play');assert.equal(api.getState().simulatedTimeSeconds,-1);assert(!/Mean of six|118|90/.test(element('chart').innerHTML));tick(2400);assert.equal(api.getState().simulatedTimeSeconds,12);assert.match(element('chart').innerHTML,/Mean of 2 available/);api.stop();
});
test('restart resets the current investigation and its answers',()=>{
 click('restart');const s=api.getState();assert.equal(s.investigationId,'walk');assert.equal(s.simulatedTimeSeconds,-1);assert.equal(s.contextRevealed,false);assert.equal(s.selectedInitialAnswer,null);assert.equal(s.selectedTakeawayAnswer,null);
});
test('opening the explanation pauses active playback',()=>{
 api.play();click('how-open');assert.equal(timers.size,0);assert.equal(element('how-dialog').open,true);click('how-close');assert.equal(element('how-dialog').open,false);
});
test('reset while playing clears the timer and no answer is retained',()=>{
 api.play();api.resetExhibit();assert.equal(timers.size,0);assert.equal(api.getState().screen,'landing');assert.equal(api.getState().selectedInitialAnswer,null);
});
test('all three panel bodies meet the 90–140 word target',()=>{
 assert.equal(api.PANEL_COPY.length,3);for(const p of api.PANEL_COPY){const words=p.text.join(' ').split(/\s+/).length;assert(words>=90&&words<=140);}
});
test('printable HTML contains the same explanatory copy as the app',()=>{
 const panels=fs.readFileSync(path.join(__dirname,'exhibit.html'),'utf8');
 for(const panel of api.PANEL_COPY){assert(panels.includes(panel.title));for(const p of panel.text)assert(panels.includes(p.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;').replace(/'/g,'&#x27;')));}
});
test('budget arithmetic is correct',()=>{
 const subtotal=3*9.95+19.95+3.95+25+15+15;assert.equal(Number(subtotal.toFixed(2)),108.75);assert.equal(Number((subtotal*.2).toFixed(2)),21.75);assert.equal(Number((subtotal*1.2).toFixed(2)),130.5);assert.equal(5*150,750);
});
console.log(`\n${checks} focused checks passed. Browser layout, real keyboard use, and offline browser launch still require a manual check.`);
