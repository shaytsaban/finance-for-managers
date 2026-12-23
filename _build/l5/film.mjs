// The drawing as it happens: node film.mjs deck.html outdir slide clicks ms frames  -> frames of the click number `clicks` (0 = the opening of the slide)
import {spawn} from 'child_process'; import fs from 'fs'; import os from 'os'; import path from 'path';
const CH='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const [,,deck,out,...jobs]=process.argv; fs.mkdirSync(out,{recursive:true});
const dir=fs.mkdtempSync(path.join(os.tmpdir(),'film'));
const p=spawn(CH,['--headless=new','--disable-gpu','--no-first-run','--disable-extensions','--disable-background-networking','--disable-component-update','--disable-default-apps','--disable-sync','--mute-audio','--hide-scrollbars','--remote-debugging-port=0',`--user-data-dir=${dir}`,'--window-size=1280,764','about:blank'],{stdio:['ignore','ignore','pipe']});
const ws=await new Promise((r,j)=>{let b='';p.stderr.on('data',d=>{b+=d;const m=b.match(/ws:\/\/[^\s]+/);if(m)r(m[0]);});setTimeout(()=>j('no chrome'),90000);});
const t=await (await fetch('http://'+ws.split('/')[2]+'/json/new?about:blank',{method:'PUT'})).json();
const s=new WebSocket(t.webSocketDebuggerUrl);await new Promise(r=>s.onopen=r);let n=0;const w=new Map(),log=[];
s.onmessage=m=>{const d=JSON.parse(m.data);if(d.id&&w.has(d.id)){w.get(d.id)(d.result||d);w.delete(d.id);}else if(d.method==='Runtime.exceptionThrown')log.push((d.params.exceptionDetails.exception?.description||'').slice(0,300));};
const c=(method,params={})=>new Promise(r=>{const id=++n;w.set(id,r);s.send(JSON.stringify({id,method,params}));});
const ex=async e=>{const r=await c('Runtime.evaluate',{expression:e,awaitPromise:true,returnByValue:true});if(r.exceptionDetails)log.push(r.exceptionDetails.exception?.description);return r.result?.value;};
await c('Page.enable');await c('Runtime.enable');await c('Emulation.setDeviceMetricsOverride',{width:1280,height:764,deviceScaleFactor:1,mobile:false});
await c('Page.navigate',{url:'file://'+path.resolve(deck)});await new Promise(r=>setTimeout(r,2500));await ex('document.fonts.ready.then(()=>1)');
let k=0;
for(const j of jobs){const [id,cl,ms,fr]=j.split(':');await ex(`(()=>{const D=__deck;D.go('${id}');for(let i=0;i<${+cl-1};i++)D.next();})()`);await new Promise(r=>setTimeout(r,150));if(+cl)await ex('__deck.next()');else await ex(`__deck.go('${id}')`);const t0=Date.now();
 for(let i=0;i<+fr;i++){const wait=t0+(i+1)*ms-Date.now();if(wait>0)await new Promise(r=>setTimeout(r,wait));const x=await c('Page.captureScreenshot',{format:'jpeg',quality:70});fs.writeFileSync(path.join(out,String(k++).padStart(3,'0')+`-${id}-${cl}-${i}.jpg`),Buffer.from(x.data,'base64'));}
 console.log(id,cl,'busy after:',await ex('__deck.busy()'));}
if(log.length)console.log('ERR',log.slice(0,4));p.kill();process.exit(0);
