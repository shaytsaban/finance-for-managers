// Every click of every slide as a small frame: PART=i/N node strip.mjs deck.html outdir   -> outdir/NNN-id-KK.jpg
import {spawn} from 'child_process'; import fs from 'fs'; import os from 'os'; import path from 'path';
const CH='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const [,,deck,out,...only]=process.argv; fs.mkdirSync(out,{recursive:true}); const [pi,pn]=(process.env.PART||'0/1').split('/').map(Number);
const dir=fs.mkdtempSync(path.join(os.tmpdir(),'strip'));
const p=spawn(CH,['--headless=new','--disable-gpu','--no-first-run','--disable-extensions','--disable-background-networking','--disable-component-update','--disable-default-apps','--disable-sync','--mute-audio','--hide-scrollbars','--remote-debugging-port=0',`--user-data-dir=${dir}`,'about:blank'],{stdio:['ignore','ignore','pipe']});
const ws=await new Promise((r,j)=>{let b='';p.stderr.on('data',d=>{b+=d;const m=b.match(/ws:\/\/[^\s]+/);if(m)r(m[0]);});setTimeout(()=>j('no chrome'),90000);});
const t=await (await fetch('http://'+ws.split('/')[2]+'/json/new?about:blank',{method:'PUT'})).json();
const s=new WebSocket(t.webSocketDebuggerUrl);await new Promise(r=>s.onopen=r);let n=0;const w=new Map();
s.onmessage=m=>{const d=JSON.parse(m.data);if(d.id&&w.has(d.id)){w.get(d.id)(d.result||d);w.delete(d.id);}};
const c=(method,params={})=>new Promise(r=>{const id=++n;w.set(id,r);s.send(JSON.stringify({id,method,params}));});
const ex=async e=>(await c('Runtime.evaluate',{expression:e,awaitPromise:true,returnByValue:true})).result?.value;
await c('Page.enable');await c('Runtime.enable');await c('Emulation.setDeviceMetricsOverride',{width:1280,height:720,deviceScaleFactor:1,mobile:false});
await c('Page.navigate',{url:'file://'+path.resolve(deck)});await new Promise(r=>setTimeout(r,2500));await ex('document.fonts.ready.then(()=>1)');
await ex(`(()=>{const s=document.createElement('style');s.textContent='*{transition:none!important;animation:none!important}';document.head.appendChild(s);})()`);
const all=JSON.parse(await ex(`JSON.stringify([...document.querySelectorAll('section.slide')].map(s=>s.id))`)); let shots=0;
for(let i=0;i<all.length;i++){const id=all[i];if(only.length?!only.includes(id):i%pn!==pi)continue;await ex(`__deck.go('${id}');__deck.finish&&__deck.finish();1`);
 for(let k=0;k<40;k++){await new Promise(r=>setTimeout(r,25));const im=await c('Page.captureScreenshot',{format:'jpeg',quality:72,clip:{x:0,y:0,width:1280,height:720,scale:.375}});
  fs.writeFileSync(path.join(out,`${String(i+1).padStart(3,'0')}-${id}-${String(k).padStart(2,'0')}.jpg`),Buffer.from(im.data,'base64'));shots++;
  const more=await ex(`(()=>{const D=__deck,s=D.slides[D.cur()];if(!D.pending(s).length)return false;D.next();D.finish();return true;})()`);if(!more)break;}}
console.log('frames',shots);p.kill();process.exit(0);
