// node walk.mjs deck.html -> clicks everything: every step, every option, every slider, every term, every link. Reports script errors and bad numbers.
import {spawn} from 'child_process'; import fs from 'fs'; import os from 'os'; import path from 'path';
const deck=process.argv[2], dir=fs.mkdtempSync(path.join(os.tmpdir(),'wlk'));
const p=spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',['--headless=new','--disable-gpu','--no-first-run','--disable-extensions','--disable-background-networking','--disable-component-update','--disable-default-apps','--disable-sync','--mute-audio','--window-size=1280,778','--remote-debugging-port=0',`--user-data-dir=${dir}`,'about:blank'],{stdio:['ignore','ignore','pipe']});
setTimeout(()=>{console.log('timeout');p.kill();process.exit(1);},110000);
const ws=await new Promise(r=>{let b='';p.stderr.on('data',d=>{b+=d;const m=b.match(/ws:\/\/[^\s]+/);if(m)r(m[0]);});});
const t=await (await fetch('http://'+ws.split('/')[2]+'/json/new?about:blank',{method:'PUT'})).json();
const s=new WebSocket(t.webSocketDebuggerUrl);await new Promise(r=>s.onopen=r);let n=0;const w=new Map(),err=[];let ld;
s.onmessage=m=>{const d=JSON.parse(m.data);if(d.id&&w.has(d.id)){w.get(d.id)(d.result||d);w.delete(d.id);}else if(d.method==='Page.loadEventFired')ld&&ld();else if(d.method==='Runtime.exceptionThrown')err.push((d.params.exceptionDetails.exception?.description||d.params.exceptionDetails.text).slice(0,220));else if(d.method==='Runtime.consoleAPICalled'&&d.params.type==='error')err.push('console: '+JSON.stringify(d.params.args.map(a=>a.value)).slice(0,200));};
const c=(method,params={})=>new Promise(r=>{const id=++n;w.set(id,r);s.send(JSON.stringify({id,method,params}));});
await c('Page.enable');await c('Runtime.enable');const l=new Promise(r=>ld=r);await c('Page.navigate',{url:'file://'+path.resolve(deck)});await l;
const run=`(async()=>{const D=window.__deck,out=[],bad=/NaN|undefined|Infinity|\\[object/;let drawn=0,clicks=0,opts=0,labs=0,terms=0,links=0,fx=0;const say=(i,m)=>out.push(i+': '+m);const T=e=>e.innerText||e.textContent||'';
const PT=${JSON.stringify((process.env.PART||'0/1').split('/').map(Number))};let ix=0;for(const s of D.slides){if((ix++)%PT[1]!==PT[0])continue;D.go(s.id);if(!s.classList.contains('on'))say(s.id,'did not open');
 let seen=0,g=D.groups(s).length;while(D.pending(s).length){const b=D.pending(s).length;D.next();if(D.busy())drawn++;D.finish();clicks++;for(const x of s.querySelectorAll('[style*="opacity: 0"],[style*="visibility"],[style*="clip-path"],[style*="dasharray"],[style*="transparent"]'))if(!x.closest('.lab')){say(s.id,'left hidden after drawing: '+x.outerHTML.slice(0,70));break;}if(D.pending(s).length!==b-1){say(s.id,'step did not reveal exactly one group');break;}seen++;}
 if(D.slides[D.cur()]!==s)say(s.id,'left the slide early');if(bad.test(T(s)))say(s.id,'bad text '+T(s).match(bad)[0]);
 const nums=D.groups(s).map(x=>x[0]);
 const o=[...s.querySelectorAll('.mc .o')];if(o.length){D.setAll(s,false);let ok=0;for(const b of o){const m=b.closest('.mc');m.classList.remove('done');o.forEach(x=>x.classList.remove('ok','bad'));b.click();opts++;if(b.classList.contains('ok'))ok++;}if(o.length!==5)say(s.id,'options '+o.length);if(ok!==1)say(s.id,'correct options '+ok);}
 for(const L of s.querySelectorAll('.lab')){labs++;const rs=[...L.querySelectorAll('input[type=range]')];if(!L.querySelector('svg')&&!rs.length)say(s.id,'lab is empty');for(const r of rs){const v0=r.value,h0=L.innerHTML.length+T(L);const seen=new Set();for(const v of [r.min,r.max,(+r.min+ +r.max)/2]){r.value=v;r.dispatchEvent(new Event('input',{bubbles:true}));seen.add([...L.querySelectorAll('svg,.rd,.msg')].map(x=>x.innerHTML).join('')||L.innerHTML);if(bad.test(L.innerHTML))say(s.id,'lab gives '+L.innerHTML.match(bad)[0]+' at '+v);}if(seen.size<2)say(s.id,'slider '+(r.name||r.id||'')+' changes nothing');r.value=v0;r.dispatchEvent(new Event('input',{bubbles:true}));}
  for(const b of L.querySelectorAll('button')){b.click();if(bad.test(L.innerHTML))say(s.id,'lab button gives bad value');}}
 for(const k of s.querySelectorAll('[data-t]')){terms++;D.openTerm(k.dataset.t);if(!document.querySelector('#dh').textContent)say(s.id,'term '+k.dataset.t);}D.closeOverlays();
 for(const b of s.querySelectorAll('[data-fx]')){b.click();const f=document.querySelector('#fpan');if(!f.classList.contains('open')||f.querySelectorAll('.fi').length!==b.dataset.fx.split(' ').length)say(s.id,'formula panel '+b.dataset.fx);fx++;D.closeOverlays();}
 for(const a of s.querySelectorAll('[data-go]')){links++;if(!document.getElementById(a.dataset.go))say(s.id,'dead link '+a.dataset.go);}
}
/* a jump keeps the way back, with the same clicks open */
D.go('d-min');D.next();D.next();D.finish();const bg=document.querySelector('#d-min [data-go],#d-min [data-fx="flow"]');if(bg){bg.click();const bb=document.querySelector('#bBack');if(!bb.classList.contains('show'))say('d-min','no way back');else{bb.click();if(D.slides[D.cur()].id!=='d-min'||D.groups(D.slides[D.cur()]).length-D.pending(D.slides[D.cur()]).length!==2)say('d-min','the way back lost the clicks');}}
for(const b of document.querySelectorAll('#s-route [data-go]')){D.go('s-route');b.click();if(D.slides[D.cur()].id!==b.dataset.go)say('s-route','contents '+b.dataset.go);}
return JSON.stringify({slides:D.slides.length,clicks,drawn,fx,opts,labs,terms,links,problems:out});})()`;
const r=await c('Runtime.evaluate',{expression:run,awaitPromise:true,returnByValue:true});
console.log(r.result?.value||JSON.stringify(r).slice(0,600));console.log('script errors',err.length,err.slice(0,8).join('\n'));p.kill();process.exit(0);
