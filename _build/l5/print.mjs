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
await c('Page.enable');await c('Emulation.setDeviceMetricsOverride',{width:688,height:1017,deviceScaleFactor:1,mobile:false});await c('Emulation.setEmulatedMedia',{media:'print'}); // 688px = the text width of an A4 page with 14mm margins
for(let i=0;i<J.length;i+=2){const l=new Promise(r=>ld=r);await c('Page.navigate',{url:'file://'+path.resolve(J[i])});await l;
 await c('Runtime.evaluate',{expression:'document.fonts.ready.then(()=>1)',awaitPromise:true});
 // whatever is wider than the page gets a smaller type size, and what still sticks out is reported
 const wide=await c('Runtime.evaluate',{returnByValue:true,expression:`(()=>{const W=document.documentElement.clientWidth,out=[];const over=e=>{let l=1e9,r=-1e9;for(const x of [e,...e.querySelectorAll('td,th,.m,.lb')]){const q=x.getBoundingClientRect();if(q.width){l=Math.min(l,q.left);r=Math.max(r,q.right);}}return Math.max(-l,r-W);};
 document.querySelectorAll('table,.ec,.ln,.bd').forEach(e=>{let f=parseFloat(getComputedStyle(e).fontSize),k=0;const o=over(e);while(over(e)>1&&k<14){f*=.97;e.style.fontSize=f+'px';k++;if(e.tagName==='TABLE')e.querySelectorAll('th').forEach(h=>h.style.fontSize=f*.93+'px');}if(o>1)out.push(e.tagName+'.'+e.className+' '+o.toFixed(0)+'>'+over(e).toFixed(0)+' '+e.textContent.slice(0,40));});return out;})()`});
 if((wide.result?.value||[]).length)console.log('page',i/2,wide.result.value);
 const r=await c('Page.printToPDF',{preferCSSPageSize:true,printBackground:true,displayHeaderFooter:false});fs.writeFileSync(J[i+1],Buffer.from(r.data,'base64'));}
clearTimeout(kill);p.kill();process.exit(0);
