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
const res=await ex(`(async()=>{const D=window.__deck,out={},rep=[];const FIT=${mode==='fit'},only=${JSON.stringify(only)};
const HS=${JSON.stringify(process.env.CHANGED?process.env.CHANGED.split(','):null)};const LIM=720-46,sc=()=>+getComputedStyle(document.getElementById('stage')).getPropertyValue('--sc')||1;
function meas(s){const o=s.getBoundingClientRect(),k=sc();let b=0,wide=[],small=[];
 s.querySelectorAll('.cols,.tp,.bt').forEach(e=>{b=Math.max(b,(e.getBoundingClientRect().bottom-o.top)/k);});
 s.querySelectorAll('.co>*,.ec,.lm,.tb,.ln,.lp,.fk,.fm,.ff,.ff1,.fw,.kd,.r7,.kr,.et,.o,.rw,.bd,.sp,.df').forEach(e=>{const r=e.getBoundingClientRect(),q=(e.closest('.co')||s).getBoundingClientRect();if(r.width&&(r.left<q.left-3||r.right>q.right+3||e.scrollWidth>e.clientWidth+3&&getComputedStyle(e).display!=='inline'))wide.push(e.className.slice(0,14)+':'+Math.round((q.left-r.left)/k)+'/'+Math.round((r.right-q.right)/k)+'/'+(e.scrollWidth-e.clientWidth));});
 s.querySelectorAll('.ec').forEach(e=>{const r=e.getBoundingClientRect();if(!r.width)return;let l=1e9,g=-1e9;e.querySelectorAll('.el,.et,.er,.eo').forEach(x=>{const q=x.getBoundingClientRect();if(q.width){l=Math.min(l,q.left);g=Math.max(g,q.right);}});if(l<r.left+7*k||g>r.right-7*k)wide.push('ec-in:'+Math.round((r.left-l)/k)+'/'+Math.round((g-r.right)/k));});
 s.querySelectorAll('.ln').forEach(e=>{const r=e.getBoundingClientRect();if(!r.width)return;e.querySelectorAll('.m,.lb').forEach(x=>{const q=x.getBoundingClientRect();if(q.width&&(q.left<r.left-1||q.right>r.right+1))wide.push('ln-in');});});
 s.querySelectorAll('.fms').forEach(e=>{const q=parseFloat(getComputedStyle(e).fontSize)/parseFloat(getComputedStyle(e.parentElement).fontSize);if(q<.8)wide.push('fms:'+q.toFixed(2));});
 return {b,wide};}
function small(s){let m=99,tx='';const wk=document.createTreeWalker(s,NodeFilter.SHOW_TEXT);while(wk.nextNode()){const x=wk.currentNode,t=x.textContent.trim();if(!t||t.length<2)continue;const e=x.parentElement;if(e.closest('sup,sub,tspan,.ft,.crumb,.kk'))continue;let f=parseFloat(getComputedStyle(e).fontSize);const g=e.closest('svg');if(g&&g.viewBox.baseVal.width)f*=g.getBoundingClientRect().width/sc()/g.viewBox.baseVal.width;if(f<m){m=f;tx=t.slice(0,18);}}return [m,tx];}
const PT=${JSON.stringify((process.env.PART||'0/1').split('/').map(Number))};let ix=0;for(const s of D.slides){if((ix++)%PT[1]!==PT[0])continue;if(s.classList.contains('dark')||only.length&&!only.includes(s.id)||HS&&!HS.includes(s.id))continue;D.go(s.id);D.setAll(s,true);
 if(FIT){const LM=LIM-(s.querySelector('.prac')?44:0);const ok=()=>{const q=meas(s);return q.b<=LM&&!q.wide.length;},K=v=>s.style.setProperty('--k',v.toFixed(2)),Gp=v=>s.style.setProperty('--g',v.toFixed(2)+'em');['--k0','--k1','--g0','--g1'].forEach(x=>s.style.removeProperty(x));
 Gp(.55);let lo=0,hi=20,best=.7;while(lo<=hi){const q=(lo+hi)>>1,v=.7+q*.03;K(v);if(ok()){best=v;lo=q+1;}else hi=q-1;}K(best);
 let g=.55;lo=1;hi=9;while(lo<=hi){const q=(lo+hi)>>1,v=.55+q*.1;Gp(v);if(ok()){g=+v.toFixed(2);lo=q+1;}else hi=q-1;}Gp(g);const o6=[+best.toFixed(2),g,0,0,0,0];
 /* two columns: the one with room to spare grows by up to a fifth, then opens its gaps */
 if(s.querySelector('.cols>.c1'))for(const c of [0,1]){const E=s.querySelector('.cols>.c'+c);if(!E||!E.children.length)continue;let a=1,z=7,kb=best;while(a<=z){const q=(a+z)>>1,v=Math.min(1.3,best+q*.03);s.style.setProperty('--k'+c,v.toFixed(2));if(ok()){kb=v;a=q+1;}else z=q-1;}
  if(kb>best){s.style.setProperty('--k'+c,kb.toFixed(2));o6[2+c]=+kb.toFixed(2);}else s.style.removeProperty('--k'+c);
  let gb=g;a=1;z=7;while(a<=z){const q=(a+z)>>1,v=g+q*.12;s.style.setProperty('--g'+c,v.toFixed(2)+'em');if(ok()&&v<1.3){gb=v;a=q+1;}else z=q-1;}
  if(gb>g){s.style.setProperty('--g'+c,gb.toFixed(2)+'em');o6[4+c]=+gb.toFixed(2);}else s.style.removeProperty('--g'+c);}
 out[s.id]=o6;}
 const LM=LIM-(s.querySelector('.prac')?44:0),m=meas(s),[f,tx]=small(s),h2=s.querySelector('.hd h2');const k=+s.style.getPropertyValue('--k');const fl=[];if(m.b>LM+1)fl.push('over '+Math.round(m.b-LM));if(h2&&h2.scrollWidth>h2.clientWidth+2)fl.push('title '+(h2.scrollWidth-h2.clientWidth));if(m.wide.length)fl.push('wide '+m.wide.slice(0,3).join(' '));if(f<14.4)fl.push('small '+f.toFixed(1)+' "'+tx+'"');if(m.b<520)fl.push('short '+Math.round(m.b));if(k<.92)fl.push('k '+k);if(fl.length)rep.push(s.id+': '+fl.join(' | '));}
return {out,rep,n:D.slides.length};})()`);
if(typeof res==='string'||!res)console.log('FAILED',res);else{if(mode==='fit'){const f=path.join(here,process.env.PART?'fit'+process.env.PART[0]+'.part':'fit.json');const old=!process.env.PART&&fs.existsSync(f)?JSON.parse(fs.readFileSync(f)):{};fs.writeFileSync(f,JSON.stringify({...old,...res.out},null,0));}console.log('slides',res.n,'flags',res.rep.length);res.rep.forEach(x=>console.log(' ',x));}
if(log.length)console.log('JS errors',log.slice(0,5));p.kill();process.exit(0);
