// Fit and check every slide in one Chrome. node check.mjs deck.html [fit]  -> with "fit" writes fit.json (type size per slide)
import {spawn} from 'child_process'; import fs from 'fs'; import os from 'os'; import path from 'path';
const CH='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const [,,deck,mode,...only]=process.argv; const here=path.dirname(new URL(import.meta.url).pathname);
const dir=fs.mkdtempSync(path.join(os.tmpdir(),'chk'));
const p=spawn(CH,['--headless=new','--disable-gpu','--no-first-run','--disable-extensions','--disable-background-networking','--disable-component-update','--disable-default-apps','--disable-sync','--mute-audio','--disable-features=Translate,MediaRouter,OptimizationHints,PaintHolding','--remote-debugging-port=0',`--user-data-dir=${dir}`,'--window-size=1280,778','about:blank'],{stdio:['ignore','ignore','pipe']});
const ws=await new Promise((r,j)=>{let b='';p.stderr.on('data',d=>{b+=d;const m=b.match(/ws:\/\/[^\s]+/);if(m)r(m[0]);});setTimeout(()=>j('no chrome'),90000);});
const t=await (await fetch('http://'+ws.split('/')[2]+'/json/new?about:blank',{method:'PUT'})).json();
const s=new WebSocket(t.webSocketDebuggerUrl);await new Promise(r=>s.onopen=r);let n=0;const w=new Map(),log=[];let loaded;
s.onmessage=m=>{const d=JSON.parse(m.data);if(d.id&&w.has(d.id)){w.get(d.id)(d.result||d);w.delete(d.id);}else if(d.method==='Page.loadEventFired')loaded&&loaded();else if(d.method==='Runtime.exceptionThrown')log.push((d.params.exceptionDetails.exception?.description||d.params.exceptionDetails.text).slice(0,300));};
const c=(method,params={})=>new Promise(r=>{const id=++n;w.set(id,r);s.send(JSON.stringify({id,method,params}));});
await c('Page.enable');await c('Runtime.enable');await c('Emulation.setDeviceMetricsOverride',{width:1280,height:778,deviceScaleFactor:1,mobile:false});
const ld=new Promise(r=>loaded=r);await c('Page.navigate',{url:'file://'+path.resolve(deck)});await Promise.race([ld,new Promise(r=>setTimeout(r,20000))]);
const ex=async e=>{const r=await c('Runtime.evaluate',{expression:e,awaitPromise:true,returnByValue:true});if(r.exceptionDetails)return 'ERR '+(r.exceptionDetails.exception?.description||'').slice(0,400);return r.result?.value;};
await ex(`(()=>{const s=document.createElement('style');s.textContent='*{transition:none!important;animation:none!important}';document.head.appendChild(s);})();document.fonts.ready.then(()=>1)`);
const res=null;console.log(await ex(process.env.JS));p.kill();process.exit(0);
