// node print.mjs in.html out.pdf [in.html out.pdf ...]  -> prints through a DevTools connection (a plain --print-to-pdf run can hang on a busy machine)
import {spawn} from 'child_process'; import fs from 'fs'; import os from 'os'; import path from 'path';
const J=process.argv.slice(2), dir=fs.mkdtempSync(path.join(os.tmpdir(),'prt'));
const p=spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',['--headless=new','--disable-gpu','--no-first-run','--disable-extensions','--disable-background-networking','--disable-component-update','--disable-default-apps','--disable-sync','--mute-audio','--disable-features=Translate,MediaRouter,OptimizationHints,PaintHolding','--remote-debugging-port=0',`--user-data-dir=${dir}`,'about:blank'],{stdio:['ignore','ignore','pipe']});
const kill=setTimeout(()=>{console.log('timeout');p.kill();process.exit(1);},280000);
const ws=await new Promise(r=>{let b='';p.stderr.on('data',d=>{b+=d;const m=b.match(/ws:\/\/[^\s]+/);if(m)r(m[0]);});});
const t=await (await fetch('http://'+ws.split('/')[2]+'/json/new?about:blank',{method:'PUT'})).json();
const s=new WebSocket(t.webSocketDebuggerUrl);await new Promise(r=>s.onopen=r);let n=0;const w=new Map();let ld;
s.onmessage=m=>{const d=JSON.parse(m.data);if(d.id&&w.has(d.id)){w.get(d.id)(d.result||d);w.delete(d.id);}else if(d.method==='Page.loadEventFired')ld&&ld();};
const c=(method,params={})=>new Promise(r=>{const id=++n;w.set(id,r);s.send(JSON.stringify({id,method,params}));});
await c('Page.enable');for(let i=0;i<J.length;i+=2){const l=new Promise(r=>ld=r);await c('Page.navigate',{url:'file://'+path.resolve(J[i])});await l;
 await c('Runtime.evaluate',{expression:'document.fonts.ready.then(()=>1)',awaitPromise:true});
 const r=await c('Page.printToPDF',{preferCSSPageSize:true,printBackground:true,displayHeaderFooter:false});fs.writeFileSync(J[i+1],Buffer.from(r.data,'base64'));}
clearTimeout(kill);p.kill();process.exit(0);
