// One persistent Chrome, many screenshots. Usage: node snap.mjs deck.html outdir [every=N | id id ...] [step=all|none|K]
import {spawn} from 'child_process'; import fs from 'fs'; import os from 'os'; import path from 'path';
const CH='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const [,,deck,out,...rest]=process.argv; fs.mkdirSync(out,{recursive:true});
let every=1,ids=[],step='all',W=1280,Hh=764; for(const a of rest){if(a.startsWith('every='))every=+a.slice(6);else if(a.startsWith('step='))step=a.slice(5);else ids.push(a);}
const dir=fs.mkdtempSync(path.join(os.tmpdir(),'snap')); 
const p=spawn(CH,['--headless=new','--disable-gpu','--no-first-run','--disable-extensions','--disable-background-networking','--disable-component-update','--disable-default-apps','--disable-sync','--mute-audio','--disable-features=Translate,MediaRouter,OptimizationHints,PaintHolding','--hide-scrollbars','--remote-debugging-port=0',`--user-data-dir=${dir}`,`--window-size=${W},${Hh}`,'about:blank'],{stdio:['ignore','ignore','pipe']});
const ws=await new Promise((r,j)=>{let b='';p.stderr.on('data',d=>{b+=d;const m=b.match(/ws:\/\/[^\s]+/);if(m)r(m[0]);});setTimeout(()=>j('no chrome'),90000);});
const base='http://'+ws.split('/')[2];
async function tab(){const t=await (await fetch(base+'/json/new?about:blank',{method:'PUT'})).json();const s=new WebSocket(t.webSocketDebuggerUrl);await new Promise(r=>s.onopen=r);let n=0;const w=new Map(),ev=[];
 s.onmessage=m=>{const d=JSON.parse(m.data);if(d.id&&w.has(d.id)){w.get(d.id)(d.result||d);w.delete(d.id);}else if(d.method)ev.forEach(f=>f(d));};
 const c=(method,params={})=>new Promise(r=>{const id=++n;w.set(id,r);s.send(JSON.stringify({id,method,params}));});
 await c('Page.enable');await c('Runtime.enable');await c('Emulation.setDeviceMetricsOverride',{width:W,height:Hh,deviceScaleFactor:1,mobile:false});
 const ld=new Promise(r=>ev.push(d=>{if(d.method==='Page.loadEventFired')r();}));await c('Page.navigate',{url:'file://'+path.resolve(deck)});await Promise.race([ld,new Promise(r=>setTimeout(r,15000))]);
 const ex=async e=>{const r=await c('Runtime.evaluate',{expression:e,awaitPromise:true,returnByValue:true});if(r.exceptionDetails)return 'ERR '+(r.exceptionDetails.exception?.description||'').slice(0,200);return r.result?.value;};
 await ex(`(()=>{const s=document.createElement('style');s.textContent='*{transition:none!important;animation:none!important}';document.head.appendChild(s);})()`);return {c,ex};}
const t0=await tab(); const all=JSON.parse(await t0.ex(`JSON.stringify([...document.querySelectorAll('section.slide')].map(s=>s.id))`)); const use=ids.length?ids:all.filter((_,i)=>i%every===0);
const tabs=[t0,...await Promise.all(Array.from({length:Math.min(+(process.env.TABS||1),use.length)-1},tab))]; const q=[...use]; const errs=[];
await Promise.all(tabs.map(async t=>{while(q.length){const id=q.shift();const r=await t.ex(`(async()=>{const D=window.__deck,s=document.getElementById(${JSON.stringify(id)});D.go(s.id);const st=${JSON.stringify(step)};if(st==='all'){D.setAll&&D.setAll(s,true);}else if(st!=='none'){for(let i=0;i<+st;i++)D.next();}await new Promise(r=>setTimeout(r,180));return 'ok'})()`);if(r!=='ok')errs.push(id+': '+r);
 const im=await t.c('Page.captureScreenshot',{format:'jpeg',quality:80,clip:{x:0,y:0,width:W,height:Hh,scale:+(process.env.SC||.62)}});fs.writeFileSync(path.join(out,String(all.indexOf(id)+1).padStart(3,'0')+'-'+id+(step==='all'?'':'@'+step)+'.jpg'),Buffer.from(im.data,'base64'));}}));
console.log(deck.split('/').slice(-4).join('/'),'slides',all.length,'shot',use.length,errs.slice(0,5)); p.kill(); process.exit(0);
