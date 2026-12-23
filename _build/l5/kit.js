/* ===== lesson 5 shell: navigation, reveals, choices, glossary, flying figures ===== */
const $=(s,r=document)=>r.querySelector(s), $$=(s,r=document)=>[...r.querySelectorAll(s)];
const stage=$('#stage'), slides=$$('.slide');let cur=0;
function toast(t){const el=$('#toast');el.textContent=t;el.classList.add('show');clearTimeout(toast.t);toast.t=setTimeout(()=>el.classList.remove('show'),1600);}
function groups(s){if(s._g)return s._g;const m=new Map();$$('.st',s).forEach(e=>{const n=+e.dataset.n||0;if(!m.has(n))m.set(n,[]);m.get(n).push(e);});return s._g=[...m.keys()].sort((a,b)=>a-b).map(k=>m.get(k));}
const on=g=>g[0].classList.contains('show');
function pending(s){return groups(s).filter(g=>!on(g));}
function shown(s){return groups(s).filter(on);}
function stepInfo(){const s=slides[cur],left=pending(s).length;$('#stepn').textContent=left?(left===1?'נותר שלב אחד':'נותרו '+left+' שלבים'):'';
 /* judged claims mark their option; the closing line lands on the answer */
 const mc=$('.mc',s);if(mc){$$('.o',mc).forEach(o=>o.classList.remove('v0','v1','win'));$$('.cc.show',s).forEach(c=>{const o=mc.querySelectorAll('.o')[+c.dataset.o];if(o)o.classList.add(c.dataset.v==='1'?'v1':'v0');});if($('.land.show',s))mc.querySelectorAll('.o')[+mc.dataset.a].classList.add('v1','win');}}
function setAll(s,v){finish();stopLab();$$('.st',s).forEach(e=>e.classList.toggle('show',v));s.classList.toggle('all',!!v);syncMaps(s);labTo(s,true);if(s===slides[cur])stepInfo();}
/* ===== the board: axes, points, curves and formulas are drawn stroke after stroke, by a pen, the way a lecturer writes them.
   A click while the pen is moving completes the drawing and goes on. ?still turns the pen off. */
const STILL=/[?&]still/.test(location.search)||matchMedia('(prefers-reduced-motion: reduce)').matches;
const NS='http://www.w3.org/2000/svg';
const pen=document.createElement('div');pen.id='pen';pen.innerHTML='<svg viewBox="0 0 46 46" width="46" height="46"><path d="M2 44L6 31L33 4a5.6 5.6 0 0 1 8 0l1 1a5.6 5.6 0 0 1 0 8L15 40Z" fill="#ffd37a" stroke="#16213a" stroke-width="2.2" stroke-linejoin="round"/><path d="M28 9l9 9" stroke="#16213a" stroke-width="2.2"/><path d="M2 44l2-6.6 4.6 4.6Z" fill="#16213a"/></svg>';stage.appendChild(pen);
let job=null;const scl=()=>+getComputedStyle(stage).getPropertyValue('--sc')||1;
function penTo(x,y){const o=job.box,k=job.sc;pen.style.transform='translate('+(x-o.left)/k+'px,'+((y-o.top)/k-44)+'px)';}
const norm=t=>t.replace(/[%\s()₪]/g,''),isHeb=t=>/[֐-׿]/.test(t);
/* one stroke: hide before, tick(0..1) while drawing, done leaves no trace */
function sLine(el){const L=el.getTotalLength()||1,d0=el.getAttribute('stroke-dasharray'),da=d0?d0.split(/[ ,]+/).map(Number):null,cut=v=>{if(!da)return v+' '+(L+20);let a=[],s=0,i=0;while(s<v){const q=Math.min(da[i%da.length],v-s);a.push(q);s+=q;i++;}if(a.length%2)a.push(L+20);else{a.push(0,L+20);}return a.join(' ');};
 return {el,dur:Math.max(200,Math.min(1500,L*1.9)),hide(){el.style.strokeDasharray='0 '+(L+20);el.style.visibility='hidden';},tick(p){el.style.visibility='';const v=L*p;el.style.strokeDasharray=cut(v);const m=el.getScreenCTM(),q=el.getPointAtLength(v);if(m)penTo(m.a*q.x+m.c*q.y+m.e,m.b*q.x+m.d*q.y+m.f);},done(){el.style.strokeDasharray='';el.style.visibility='';}};}
function sText(el){const t=el.textContent.trim(),h=isHeb(t);let b=null;return {el,dur:Math.max(110,Math.min(900,t.length*42)),hide(){el.style.visibility='hidden';},tick(p){el.style.visibility='';b=b||el.getBoundingClientRect();const q=(1-p)*104+'%';el.style.clipPath=h?'inset(-40% -4% -40% '+q+')':'inset(-40% '+q+' -40% -4%)';penTo(h?b.right-b.width*p:b.left+b.width*p,b.top+b.height*.72);},done(){el.style.clipPath='';el.style.visibility='';}};}
function sPop(el){const r=+el.getAttribute('r')||8;return {el,dur:el.getAttribute('opacity')?90:260,hide(){el.style.visibility='hidden';},tick(p){el.style.visibility='';el.style.transformBox='fill-box';el.style.transformOrigin='center';el.style.transform='scale('+(p<.7?p/.7*1.25:1.25-(p-.7)/.3*.25)+')';if(r<30){const b=el.getBoundingClientRect();penTo(b.left+b.width/2,b.top+b.height/2);}},done(){['visibility','transform','transformBox','transformOrigin'].forEach(k=>el.style[k]='');}};}
function sFill(el){let b=null;return {el,dur:el.tagName==='rect'?420:200,hide(){el.style.visibility='hidden';},tick(p){el.style.visibility='';b=b||el.getBoundingClientRect();const q=(1-p)*100+'%';if(el.tagName==='rect'){const up=b.height>b.width*1.05;el.style.clipPath=up?'inset('+q+' -2% -2% -2%)':'inset(-2% '+q+' -2% -2%)';penTo(up?b.left+b.width/2:b.left+b.width*p,up?b.bottom-b.height*p:b.top+b.height/2);}else el.style.fillOpacity=p;},done(){el.style.visibility='';el.style.clipPath='';el.style.fillOpacity='';}};}
const sWait=ms=>({dur:ms,hide(){},tick(){},done(){}});
function svgStrokes(root){const o=[];(function w(e){if(e.namespaceURI!==NS||/^(defs|title|lineargradient)$/i.test(e.tagName))return;if(e!==root&&e.classList.contains('st'))return;
  if(e.tagName==='text'){o.push(sText(e));return;}if(e.tagName==='circle'){o.push(e.classList.contains('pulse')?{el:e,dur:1,hide(){e.style.visibility='hidden';},tick(){},done(){e.style.visibility='';}}:sPop(e));return;}
  if(/^(path|line|polyline)$/.test(e.tagName)){const f=e.getAttribute('fill'),s=e.getAttribute('stroke');o.push(s&&s!=='none'&&(!f||f==='none')?sLine(e):sFill(e));return;}if(/^(rect|ellipse|polygon)$/.test(e.tagName)){o.push(sFill(e));return;}
  if(e.classList.contains('grid')){o.push({el:e,dur:260,hide(){e.style.opacity=0;},tick(p){e.style.opacity=p;},done(){e.style.opacity='';}});return;}
  [...e.children].forEach(w);})(root);return o;}
/* formulas: symbol after symbol; the fraction bar comes after the numerator, the root sign before what it covers */
function inkStrokes(root,tiles){const o=[];(function w(n){[...n.childNodes].forEach(c=>{if(c.nodeType===3){if(!c.data.trim())return;const f=document.createDocumentFragment();c.data.split(/(\s+)/).forEach(q=>{if(!q)return;if(!q.trim()){f.append(q);return;}const s=document.createElement('span');s.className='ink';s.textContent=q;f.append(s);});const a=[...f.childNodes].filter(x=>x.className==='ink');c.replaceWith(f);a.forEach(tok);return;}
   if(c.nodeType!==1||c.classList.contains('st'))return;if(c.classList.contains('ink')){tok(c);return;}if(c.namespaceURI===NS){if(c.tagName==='svg')o.push(...svgStrokes(c));return;}
   if(c.classList.contains('fr')){w(c.children[0]);bar(c.children[0],'borderBottomColor');w(c.children[1]);return;}if(c.classList.contains('rt')){o.push(...svgStrokes(c.children[0]));bar(c.children[1],'borderTopColor');w(c.children[1]);return;}w(c);});})(root);
 function bar(e,k){let b=null;o.push({el:e,dur:150,hide(){e.style[k]='transparent';},tick(p){b=b||e.getBoundingClientRect();if(p>.5)e.style[k]='';penTo(b.left+b.width*p,k==='borderBottomColor'?b.bottom:b.top);},done(){e.style[k]='';}});}
 function tok(e){const t=e.textContent,h=isHeb(t);let b=null,fl=null;const c=[...e.parentElement.classList].find(y=>/^c[A-Z]$/.test(y)),tile=c&&tiles&&/\d/.test(t)&&tiles.find(v=>v.closest('.ti').classList.contains('t'+c[1])&&norm(v.textContent)===norm(t));
  o.push({el:e,dur:(tile?430:0)+Math.max(75,Math.min(420,t.length*(h?26:52))),hide(){e.style.opacity=0;},tick(p){b=b||e.getBoundingClientRect();
   if(tile){const a=tile.getBoundingClientRect(),k=job.sc,q=Math.min(1,p/.8),z=q*q*(3-2*q);if(!fl){fl=document.createElement('div');fl.className='fly '+c;fl.textContent=t;fl.style.fontSize=parseFloat(getComputedStyle(e).fontSize)+'px';fl.style.left=(a.left-job.box.left)/k+'px';fl.style.top=(a.top-job.box.top)/k+'px';stage.appendChild(fl);}fl.style.transform='translate('+(b.left-a.left)/k*z+'px,'+(b.top-a.top)/k*z+'px)';if(p>.8){fl.remove();e.style.opacity=(p-.8)*5;}penTo(a.left+(b.right-a.left)*z,a.top+(b.bottom-a.top)*z);return;}
   e.style.opacity=p;penTo(h?b.right-b.width*p:b.left+b.width*p,b.top+b.height*.8);},done(){e.style.opacity='';if(fl)fl.remove();}});}
 return o;}
function run(q,cap){finish();q=q.filter(Boolean);if(STILL||!q.length||document.hidden)return false;const T=q.reduce((a,x)=>a+x.dur,0),k=T>cap?cap/T:1;q.forEach(x=>{x.dur*=k;x.hide();});job={q,i:0,t0:performance.now(),box:stage.getBoundingClientRect(),sc:scl(),raf:0};pen.classList.add('on');frame(job.t0);return true;}
function frame(now){const j=job;if(!j)return;try{while(j.i<j.q.length){const x=j.q[j.i];if(x.begin&&!x.b){x.b=1;x.begin();}const p=(now-j.t0)/x.dur;if(p>=1){x.tick(1);x.done();j.t0+=x.dur;j.i++;continue;}x.tick(Math.max(0,p));break;}}catch(e){finish();return;}
 if(j.i>=j.q.length){finish();return;}j.raf=requestAnimationFrame(frame);}
function finish(){const j=job;if(!j)return;job=null;cancelAnimationFrame(j.raf);for(let i=j.i;i<j.q.length;i++){const x=j.q[i];if(x.begin&&!x.b)x.begin();x.done();}pen.classList.remove('on');}
/* the line of speech under a map, and the helper lines of its latest point */
function capOf(e){const w=e.closest('.mapw');return w&&w.querySelector('.ct');}
function begin(e){const m=e.closest('svg.map');if(m)$$('.lt',m).forEach(x=>{if(x.dataset.n!==e.dataset.n||e.querySelector('.gd'))x.classList.remove('lt');});e.classList.add('lt');if(e.dataset.cap){const c=capOf(e);if(c)c.innerHTML=e.dataset.cap;}}
const byDraw=(a,b)=>a.dataset.n-b.dataset.n||(a.dataset.o||0)-(b.dataset.o||0);
function syncMaps(s){$$('.mapw',s).forEach(w=>{const v=$$('g.st.show',w).sort(byDraw);$$('.lt',w).forEach(x=>x.classList.remove('lt'));if(v.length&&!s.classList.contains('all')){const L=v[v.length-1];L.classList.add('lt');const G=v.filter(x=>x.dataset.n===L.dataset.n&&x.querySelector('.gd')).pop();if(G)G.classList.add('lt');}const c=v.filter(x=>x.dataset.cap).pop();w.querySelector('.ct').innerHTML=c?c.dataset.cap:'';});}
const WRITE='.el,.eo,.et,.eu,.ev,.er,.lp,.lb,.fk,.fw';
function draw(s,g){const tiles=$$('.tv',s),q=[];const v=g.filter(e=>e.ownerSVGElement).sort(byDraw),h=g.filter(e=>!e.ownerSVGElement);
 h.forEach(e=>{if(e.querySelector('svg.map,svg.fig')){$$('svg.map,svg.fig',e).forEach(x=>q.push(...svgStrokes(x)));return;}
  if(e.matches(WRITE)||e.closest('.tb')){if(e.matches('.ev'))q.push(sWait(380));q.push(...inkStrokes(e,tiles));}});
 v.forEach(e=>{const a=svgStrokes(e);if(!a.length)return;const b=a[0];b.begin=()=>begin(e);q.push(...a,sWait(140));});
 return run(q,v.length?7500:5200);}
/* pictures that are not split into clicks draw themselves when the slide opens */
function autoDraw(s){const q=[];$$('svg.map,svg.fig,.mm svg',s).forEach(x=>{if(x.closest('.st'))return;q.push(...svgStrokes(x));});if(q.length)run([sWait(420),...q],s.classList.contains('dark')?6500:7500);}
$$('.mc').forEach(m=>{const a=+m.dataset.a;m.addEventListener('click',e=>{const o=e.target.closest('.o');if(!o||m.classList.contains('done'))return;const i=+o.dataset.i;m.classList.add('done');o.classList.add(i===a?'ok':'bad');toast(i===a?'נכון. עכשיו הנימוק, שלב אחר שלב':'לא. נעבור על הטענות אחת אחת');});});
document.addEventListener('click',e=>{const b=e.target.closest('.cb');if(!b)return;e.stopPropagation();const r=b.closest('.rw');if(r.classList.contains('done'))return;const ok=r.dataset.ok===b.dataset.v;b.classList.add(ok?'ok':'bad');if(!ok)$$('.cb',r).find(x=>x.dataset.v===r.dataset.ok).classList.add('ok');r.classList.add('done');},true);
/* glossary */
const gk=Object.keys(G);const dr=$('#drawer');let dkey=null;
function openTerm(k){const g=G[k];if(!g)return;dkey=k;$('#dh').textContent=g.h;$('#den').textContent=g.en||'';$('#dex').innerHTML='<b>דוגמה: </b>'+g.ex;$('#dtr').innerHTML='<b>שימו לב: </b>'+g.tr;let fb=$('#dfx');if(!fb){fb=document.createElement('div');fb.id='dfx';$('#dex').before(fb);}fb.innerHTML=g.fx&&FORMS[g.fx]?FORMS[g.fx].f:'';fb.style.display=g.fx?'':'none';$('#drel').innerHTML=g.go?'<button data-go="'+g.go+'">לשקף שבו המושג נלמד</button>':'';setMode('p');dr.classList.add('open');fitW(dr);closeOverlays(true);}
function setMode(m){$('#dp').innerHTML=m==='p'?G[dkey].p:G[dkey].f;$$('#drawer .tabs button').forEach(b=>b.classList.toggle('on',b.dataset.k===m));}
$$('#drawer .tabs button').forEach(b=>b.onclick=()=>setMode(b.dataset.k));$('#dx').onclick=()=>dr.classList.remove('open');
$('#gwrap').innerHTML=gk.map(k=>`<button class="gitem" data-t="${k}">${G[k].h}<div class="gen">${G[k].en}</div></button>`).join('');
$('#gpl').innerHTML=gk.map(k=>`<div class="gp"><b>${G[k].h}</b> (${G[k].en})<br>${G[k].p}<br>דוגמה: ${G[k].ex}</div>`).join('');
/* navigation */
/* the natural width of a formula, in its own letters: the style sheet shrinks it only when its box is narrower */
function fitW(r){$$('.fms',r).forEach(e=>{if(e.dataset.w)return;const w=e.scrollWidth;if(!w)return;e.dataset.w=1;e.style.setProperty('--w',(w/parseFloat(getComputedStyle(e).fontSize)*1.01).toFixed(2));});}
function show(i,reveal){if(i<0||i>=slides.length)return;finish();slides[cur].classList.remove('on');cur=i;const s=slides[cur];s.classList.add('on');$$('.lab',s).forEach(bootLab);setAll(s,!!reveal);fitW(s);
 $('#cnt').textContent=(cur+1)+' / '+slides.length;$('#progi').style.width=((cur+1)/slides.length*100)+'%';try{history.replaceState(null,'','#'+s.id);}catch(e){}
 $$('.mcell').forEach((c,j)=>c.classList.toggle('cur',j===cur));stepInfo();if(!reveal)autoDraw(s);}
function go(id){const i=slides.findIndex(s=>s.id===id);if(i>=0){closeOverlays();show(i);}}
/* main contents, formulas on a click, and the way back after a jump */
const bh=document.createElement('button');bh.id='bToc';bh.textContent='🧭 תוכן עניינים';bh.dataset.go='s-route';$('#bMenu').before(bh);$('#bMenu').textContent='☰ כל השקפים';
const bf=document.createElement('button');bf.id='bForm';bf.textContent='🧮 נוסחאות';$('#bGloss').before(bf);
const bb=document.createElement('button');bb.id='bBack';document.body.appendChild(bb);let back=null;
function setBack(b){back=b;bb.classList.toggle('show',!!b);if(b)bb.innerHTML='↩ חזרה לשקף <span class="n">'+(b.i+1)+'</span>';}
bb.onclick=e=>{e.stopPropagation();const b=back;setBack(null);if(!b)return;closeOverlays();show(b.i);finish();groups(slides[b.i]).slice(0,b.n).forEach(g=>g.forEach(x=>x.classList.add('show')));syncMaps(slides[b.i]);labTo(slides[b.i],true);stepInfo();};
const fp=document.createElement('aside');fp.id='fpan';document.body.appendChild(fp);
const fcard=k=>{const f=FORMS[k];return `<div class="fi"><h5>${f.n}</h5><div class="ff fbx">${f.f}</div><p>${f.w}</p><p class="ex"><b>דוגמה:</b> ${f.e}</p><button data-go="${f.go}">לשקף שבו לומדים אותה</button></div>`;};
function openForm(ks,all){const mine=(ks||[]).filter(k=>FORMS[k]);all=all||!mine.length;fp.innerHTML='<button class="x" title="סגירה">×</button><h4>'+(all?'כל הנוסחאות':'הנוסחאות של השקף הזה')+'</h4><div class="ftabs">'+(mine.length?`<button data-m="0" class="${all?'':'on'}">של השקף הזה</button>`:'')+`<button data-m="1" class="${all?'on':''}">כל הנוסחאות</button></div>`+(all?Object.keys(FGN).map(g=>`<h6>${FGN[g]}</h6>`+Object.keys(FORMS).filter(k=>FORMS[k].g==g).map(fcard).join('')).join(''):mine.map(fcard).join(''));
 fp.scrollTop=0;fp.classList.add('open');fitW(fp);dr.classList.remove('open');$('.x',fp).onclick=()=>fp.classList.remove('open');$$('[data-m]',fp).forEach(b=>b.onclick=e=>{e.stopPropagation();openForm(mine,b.dataset.m==='1');});}
const slideForms=()=>{const b=$('.tl[data-fx]',slides[cur]);return b?b.dataset.fx.split(' '):[];};
bf.onclick=e=>{e.stopPropagation();if(fp.classList.contains('open')){fp.classList.remove('open');return;}openForm(slideForms());};
fp.addEventListener('click',e=>{if(!e.target.closest('[data-go]'))e.stopPropagation();});
function next(){const s=slides[cur],p=pending(s);finish();if(p.length){p[0].forEach(e=>e.classList.add('show'));stepInfo();if(!draw(s,p[0]))syncMaps(s);if(p[0].some(e=>e.dataset.do))labTo(s);return;}show(cur+1);}
function prev(){finish();const s=shown(slides[cur]);slides[cur].classList.remove('all');if(s.length){s[s.length-1].forEach(e=>e.classList.remove('show'));syncMaps(slides[cur]);labTo(slides[cur],true);stepInfo();return;}show(cur-1,true);}
$('#bNext').onclick=next;$('#bPrev').onclick=prev;
$('#prog').onclick=e=>{const r=e.currentTarget.getBoundingClientRect();show(Math.min(slides.length-1,Math.floor((r.right-e.clientX)/r.width*slides.length)));};
function closeOverlays(k){$('#menu').classList.remove('open');$('#gloss').classList.remove('open');if(!k){dr.classList.remove('open');}fp.classList.remove('open');}
$('#closex').onclick=()=>closeOverlays();$('#bMenu').onclick=()=>{closeOverlays();$('#menu').classList.add('open');};$('#bGloss').onclick=()=>{closeOverlays();$('#gloss').classList.add('open');};
$('#mgrid').innerHTML=slides.map((s,i)=>`<button class="mcell${s.classList.contains('op')?' mh1':''}" data-go="${s.id}"><small>${i+1}</small>${s.dataset.title}</button>`).join('');
$('#bPrint').onclick=()=>{closeOverlays();setTimeout(()=>window.print(),150);};
$('#bFull').onclick=()=>{if(!document.fullscreenElement)document.documentElement.requestFullscreen&&document.documentElement.requestFullscreen();else document.exitFullscreen();};
const typing=e=>{const t=e.target;return t&&['INPUT','SELECT','TEXTAREA'].includes(t.tagName)&&t.type!=='range';};
document.addEventListener('keydown',e=>{if(typing(e)){if(e.key==='Escape')e.target.blur();return;}
 const rng=e.target.type==='range';if(rng&&/Arrow/.test(e.key))return;
 if(e.key==='ArrowLeft'||e.key==='PageDown'||e.key===' '){if(e.target.tagName==='BUTTON'&&e.key===' ')return;e.preventDefault();next();}
 else if(e.key==='ArrowRight'||e.key==='PageUp'){e.preventDefault();prev();}
 else if(e.key==='Escape')closeOverlays();else if(e.key==='f'||e.key==='כ')bf.click();else if(e.key==='Home')show(0);else if(e.key==='End')show(slides.length-1);});
function fit(){stage.style.setProperty('--sc',Math.min(innerWidth/1280,(innerHeight-58)/720));}
addEventListener('resize',fit);fit();
document.addEventListener('click',e=>{const t=e.target.closest('[data-t]');if(t&&G[t.dataset.t]){e.stopPropagation();openTerm(t.dataset.t);return;}
 const x=e.target.closest('[data-fx]');if(x){e.stopPropagation();openForm(x.dataset.fx.split(' '));return;}
 const g=e.target.closest('[data-go]');if(g){const from=cur,n=shown(slides[cur]).length,skip=g.closest('#menu')||g.id==='bToc'||/^(s-|p-)/.test(slides[cur].id);go(g.dataset.go);if(skip)setBack(null);else if(cur!==from)setBack({i:from,n});return;}
 if(fp.classList.contains('open')&&!e.target.closest('#fpan,#bar')){fp.classList.remove('open');return;}if(!e.target.closest('#drawer'))dr.classList.remove('open');
 if(e.target.closest('#stage')&&!e.target.closest('button,a,input,select,label,.mc:not(.mw),.lab,.term,.rw')&&!document.getSelection().toString())next();});
slides.forEach((s,i)=>{if(s.classList.contains('dark'))return;const f=document.createElement('div');f.className='ft';f.innerHTML='<span>'+COURSE+' · שיעור '+LESSONN+'</span><span><b>ד״ר שי צבאן</b> · <span class="n">'+(i+1)+'</span></span>';s.appendChild(f);});

/* ===== labs ===== */
const K={A:'#2563eb',B:'#d4481f',C:'#7c3aed',M:'#96610f',F:'#0b7459',P:'#16213a',R:'#be185d',X:'#475569',G:'#15803d',N:'#c81e1e'};
const f1=(x,d=1)=>{const t=(Math.round(x*10**d)/10**d).toFixed(d).replace(/\.0+$/,'').replace(/(\.\d*?)0+$/,'$1');return (t==='-0'?'0':t).replace('-','−');};
const pc=(x,d)=>f1(x,d)+'%';
function plot(o){o=Object.assign({w:600,h:380,x0:0,x1:26,y0:0,y1:20,xt:5,yt:4,xl:'סיכון, σ',yl:'תוחלת תשואה, E',xu:'%',yu:'%'},o);const L=64,R=20,T=30,B=46,X=v=>L+(v-o.x0)/(o.x1-o.x0)*(o.w-L-R-14),Y=v=>o.h-B-(v-o.y0)/(o.y1-o.y0)*(o.h-B-T-12);
 const heb=t=>/[֐-׿]/.test(t),tx=(x,y,t,c='#334155',a='middle',fs=17,w=700,halo=1)=>{const r=heb(t);if(r)a={start:'end',end:'start'}[a]||a;return `<text x="${x}" y="${y}" font-size="${fs}" text-anchor="${a}" fill="${c}" font-weight="${w}" ${r?'direction="rtl"':''} ${halo?'paint-order="stroke" stroke="#fff" stroke-width="5" stroke-linejoin="round"':''}>${t}</text>`;};
 let gr='',s=`<path d="M${L} ${Y(o.y0)}H${o.w-R+6}" fill="none" stroke="#334155" stroke-width="2.6"/><path d="M${o.w-R+4} ${Y(o.y0)-6}l11 6l-11 6Z" fill="#334155"/>`+tx(o.w-R,o.h-5,o.xl,'#334155','end',16,700,0);for(let v=o.x0;v<=o.x1+1e-9;v+=o.xt){if(v>o.x0)gr+=`<path d="M${X(v)} ${Y(o.y0)-2}V${T}" stroke="#ece5d8"/>`;s+=tx(X(v),Y(o.y0)+21,f1(v)+o.xu,'#475569','middle',15,500,0);}
 s+=`<path d="M${L} ${Y(o.y0)}V${T-6}" fill="none" stroke="#334155" stroke-width="2.6"/><path d="M${L-6} ${T-3}l6 -11l6 11Z" fill="#334155"/>`+tx(L+12,T-10,o.yl,'#334155','start',16,700,0);
 for(let v=o.y0;v<=o.y1+1e-9;v+=o.yt){if(v>o.y0)gr+=`<path d="M${L+2} ${Y(v)}H${o.w-R}" stroke="#ece5d8"/>`;s+=tx(L-19,Y(v)+6,f1(v)+o.yu,'#475569','end',15,500,0);}
 s+='<g class="grid">'+gr+'</g>';
 return {X,Y,T:tx,o,s,add(q){this.s+=q;return this;},line(p,c,w=4,d='',op=1){return this.add(`<path d="M${p.map(q=>X(q[0]).toFixed(1)+' '+Y(q[1]).toFixed(1)).join('L')}" fill="none" stroke="${c}" stroke-width="${w}" stroke-dasharray="${d}" opacity="${op}" stroke-linecap="round" stroke-linejoin="round"/>`);},
  dot(x,y,c,t='',dx=13,dy=-11,a='start',r=8){return this.add(`<circle cx="${X(x)}" cy="${Y(y)}" r="${r+5}" fill="${c}" opacity=".18"/><circle cx="${X(x)}" cy="${Y(y)}" r="${r}" fill="${c}" stroke="#fff" stroke-width="2.4"/>`+(t?tx(X(x)+dx,Y(y)+dy,t,c,a,18,800):''));},
  svg(){return `<svg class="map" dir="ltr" viewBox="0 0 ${o.w} ${o.h}">${this.s}</svg>`;}};}
const sld=(id,l,a,b,st,v)=>`<div class="sl"><label>${l}</label><input type="range" data-i="${id}" min="${a}" max="${b}" step="${st}" value="${v}"><output></output></div>`;
const rd=a=>'<div class="rd">'+a.map(([l,v])=>`<div><small>${l}</small><b>${v}</b></div>`).join('')+'</div>';
const spx=(w,sa,sb,r)=>Math.sqrt(Math.max(0,(w*sa)**2+((1-w)*sb)**2+2*w*(1-w)*r*sa*sb));
const curve=(sa,ea,sb,eb,r,a=0,b=1)=>Array.from({length:61},(_,i)=>{const w=a+(b-a)*i/60;return [spx(w,sa,sb,r),w*ea+(1-w)*eb];});
const wmin=(sa,sb,r)=>{const c=r*sa*sb,d=sa*sa+sb*sb-2*c;return d<1e-9?0:Math.min(1,Math.max(0,(sb*sb-c)/d));};
const Z1=[1.1,-.6,.4,-1.5,.9,1.6,-.8,-.2,-1.2,.5,1.0,-1.2],Z2r=[-.3,1.2,-1.1,.4,1.5,-.6,-1.4,.9,-.2,1.3,-1.0,-.7];
const std=a=>{const m=a.reduce((x,y)=>x+y)/a.length,b=a.map(x=>x-m),s=Math.sqrt(b.reduce((x,y)=>x+y*y,0)/a.length);return b.map(x=>x/s);};
const z1=std(Z1),z2=(()=>{const b=std(Z2r),k=b.reduce((x,y,i)=>x+y*z1[i],0)/b.length;return std(b.map((y,i)=>y-k*z1[i]));})();
const LABS={
 spread:{t:'הזיזו: אותה תוחלת, מרחק אחר',c:()=>sld('d','מרחק מהתוחלת',0,30,1,15),r(v,p){const d=v.d,e=8,X=x=>40+(x+30)/80*620;const T=(x,y,t,c,s=17)=>`<text x="${X(x)}" y="${y}" text-anchor="middle" font-size="${s}" font-weight="800" fill="${c}">${t}</text>`;
  let s=`<path d="M30 120H670" stroke="#334155" stroke-width="3"/>`;for(let x=-30;x<=50;x+=10)s+=`<path d="M${X(x)} 114v12" stroke="#334155" stroke-width="2"/>`+T(x,148,f1(x)+'%','#475569',15);
  s+=`<path d="M${X(e)} 120l-13 26h26z" fill="${K.P}" transform="translate(0,34)"/><path d="M${X(e)} 60V152" stroke="${K.P}" stroke-width="2" stroke-dasharray="4 5"/>`+T(e,50,'8%',K.P,20);
  s+=[[-1,K.N],[1,K.G]].map(([k,c])=>`<circle cx="${X(e+k*d)}" cy="102" r="17" fill="${c}"/>`+T(e+k*d,76,f1(e+k*d)+'%',c,19)+(d>3?`<path d="M${X(e)} 102H${X(e+k*d)-k*20}" stroke="${c}" stroke-width="3"/>`:'')).join('');
  return `<svg class="map" viewBox="0 0 700 196">${s}</svg>`+rd([['שנה טובה<br><bdi>p = 0.5</bdi>',pc(8+d)],['שנה חלשה<br><bdi>p = 0.5</bdi>',pc(8-d)],['תוחלת E','8%'],['סטיית תקן σ',pc(d)]])+`<div class="sayl">${d===0?'כל התוצאות זהות, ולכן אין סיכון: זה פיקדון שמשלם 8% בוודאות.':d<10?'מרחק קטן: גם השנה החלשה קרובה לתוחלת.':d<=20?'אותה תוחלת, אבל השנה החלשה כבר '+(8-d<0?'שלילית.':'נמוכה.'):'אותה תוחלת בדיוק, ומרחק גדול מאוד משני הצדדים.'}</div>`;}},
 mv:{t:'לחצו על נקודה: מי עדיפה, X או הנקודה?',c:()=>'',r(v,p,el){const P=plot({x1:24,y1:20}),x0=12,y0=10,pts=[[6,15],[18,15],[6,5],[18,5],[12,16],[12,4],[5,10],[19,10]];const S=el._s;
  if(el._z>0)P.add(`<rect x="${P.X(0)}" y="${P.Y(20)}" width="${P.X(12)-P.X(0)}" height="${P.Y(10)-P.Y(20)}" fill="${K.G}" opacity=".14"/>`);if(el._z>1)P.add(`<rect x="${P.X(12)}" y="${P.Y(10)}" width="${P.X(24)-P.X(12)}" height="${P.Y(0)-P.Y(10)}" fill="${K.N}" opacity=".12"/>`);if(el._z>2)P.add(P.T(P.X(18),P.Y(17.6),'אין הכרעה',K.X)+P.T(P.X(5),P.Y(2),'אין הכרעה',K.X));
  P.dot(x0,y0,K.P,'X',12,-12);pts.forEach(([a,b],i)=>P.add(`<g data-pt="${i}" style="cursor:pointer"><circle cx="${P.X(a)}" cy="${P.Y(b)}" r="17" fill="${S===i?K.R:'#fff'}" stroke="${K.R}" stroke-width="3.5"/><text x="${P.X(a)}" y="${P.Y(b)+6}" text-anchor="middle" font-size="17" font-weight="900" fill="${S===i?'#fff':K.R}">${i+1}</text></g>`));
  let m='בחרו אחת משמונה הנקודות סביב X.',c='';if(S!=null){const [a,b]=pts[S],e=b-y0,q=a-x0;const ew=e>0?'תוחלת גבוהה יותר':e<0?'תוחלת נמוכה יותר':'אותה תוחלת',sw=q>0?'סיכון גבוה יותר':q<0?'סיכון נמוך יותר':'אותו סיכון';if(e>=0&&q<=0){m=`נקודה ${S+1}: ${ew}, ${sw}. עדיפה על X.`;c='g';}else if(e<=0&&q>=0){m=`נקודה ${S+1}: ${ew}, ${sw}. X עדיפה.`;c='r';}else m=`נקודה ${S+1}: ${ew}, אבל ${sw}. הכלל אינו מכריע.`;}
  return P.svg()+`<div class="sayl ${c}">${m}</div>`;},on(el,e){const g=e.target.closest('[data-pt]');if(g){el._s=+g.dataset.pt;return true;}}},
 time:{t:'הזיזו את ρ וראו את התיק משתטח',c:()=>sld('r','מקדם המתאם, ρ',-1,1,.1,0),r(v){const r=v.r,a=z1.map(z=>8+15*z),b=z1.map((z,i)=>16+20*(r*z+Math.sqrt(1-r*r)*z2[i])),q=a.map((x,i)=>(x+b[i])/2);const P=plot({w:640,h:330,x0:1,x1:12,xt:1,y0:-40,y1:60,yt:20,xl:'שנה',yl:'תשואה',xu:''});
  P.line([[1,0],[12,0]],'#94a3b8',2);const L=(y,c,w,o)=>P.line(y.map((t,i)=>[i+1,t]),c,w,'',o);L(a,K.A,3,.6);L(b,K.B,3,.6);L(q,K.P,6,1);const s=spx(.5,15,20,r);P.add([['אגם',K.A],['ברק',K.B],['התיק',K.P]].map(([t,c],i)=>`<path d="M${440+i*66} 20h18" stroke="${c}" stroke-width="${i>1?6:3}"/>`+P.T(463+i*66,26,t,c,'start',16,800)).join(''));
  return P.svg()+rd([['אגם, σ','15%'],['ברק, σ','20%'],['התיק, חצי וחצי, σ',pc(s)]])+`<div class="sayl">${r>.95?'שתי המניות זזות יחד תמיד. התיק הוא בדיוק הממוצע: '+pc(s)+'.':r>.05?'המניות זזות לרוב יחד. חלק מהתנודות מתקזז.':r>-.05?'אין קשר בין המניות. הסיכון כבר נמוך משל כל אחת מהן.':r>-.95?'כשאחת יורדת, השנייה עולה לרוב. התיק נרגע.':'תנועה הפוכה לגמרי. התיק כמעט שטוח: '+pc(s)+'.'}</div>`;}},
 front:{t:'הזיזו את המשקל ואת המתאם',c:p=>sld('w','כמה באגם',0,100,1,p.w??50)+sld('r','מתאם, ρ',-1,1,.05,p.r??0),r(v){const w=v.w/100,r=v.r,m=wmin(15,20,r),P=plot({h:290});P.line(curve(15,8,20,16,r,m,1),K.X,4,'7 8');P.line(curve(15,8,20,16,r,0,m),K.G,6);P.dot(15,8,K.A,'אגם',12,24).dot(20,16,K.B,'ברק');const s=spx(w,15,20,r),e=w*8+(1-w)*16;P.dot(spx(m,15,20,r),m*8+(1-m)*16,K.G,'',0,0,'start',6);P.dot(s,e,K.P,'התיק',-13,-12,'end',10);const ok=w<=m+.005;
  return P.svg()+rd([['במניית אגם',f1(w*100)+'%'],['במניית ברק',f1(100-w*100)+'%'],['תוחלת',pc(e)],['סטיית תקן',pc(s)]])+`<div class="sayl ${ok?'g':'r'}">${Math.abs(w-m)<.006?'זה התיק עם הסיכון המינימלי: '+pc(s)+'.':ok?'תיק יעיל: אין תיק אחר עם אותו סיכון ותוחלת גבוהה יותר.':'תיק לא יעיל: על הקו הירוק יש תיק עם אותו סיכון ותוחלת גבוהה יותר.'}</div>`;}},
 cml:{t:'הזיזו את הסרגל, או לחצו על אחד הכפתורים',c:()=>sld('w','כמה בתיק השוק',0,200,5,0),r(v){const w=v.w/100,P=plot({w:720,h:300,x1:22,y1:22});P.line([[0,4],[20,20]],K.M,5);P.dot(0,4,K.F,'פיקדון 4%',16,22).dot(10,12,K.M,'השוק',12,24).dot(15,8,K.A,'אגם',12,22).dot(20,16,K.B,'ברק',-6,30,'end');if(w>0){P.line([[10*w,0],[10*w,4+8*w]],K.P,1.8,'4 5');P.line([[0,4+8*w],[10*w,4+8*w]],K.P,1.8,'4 5');P.add(P.T(P.X(10*w)+8,P.Y(0)-9,'סיכון '+pc(10*w),K.P,'start',16,800)+P.T(P.X(0)+8,P.Y(4+8*w)-8,pc(4+8*w),K.P,'start',16,800));}P.dot(10*w,4+8*w,K.P,'נועה',w<1?-12:-14,-16,'end',11);const a=100000*w,d=100000-a;
  const n=x=>Math.round(Math.abs(x)).toLocaleString('en-US'),k=580/200000,T=(x,y,t,c)=>`<text x="${x}" y="${y}" text-anchor="middle" direction="rtl" font-size="17" font-weight="800" fill="${c}">${t}</text>`,W=x=>x*k>90;
  return P.svg()+`<svg viewBox="0 0 620 84" style="width:100%;direction:ltr"><rect x="20" y="4" width="${a*k}" height="40" rx="7" fill="${K.M}"/>${W(a)?T(20+a*k/2,30,'בשוק '+n(a),'#fff'):''}${d>0?`<rect x="${20+a*k}" y="4" width="${d*k}" height="40" rx="7" fill="${K.F}"/>`+(W(d)?T(20+a*k+d*k/2,30,'בפיקדון '+n(d),'#fff'):''):d<0?`<path d="M${20+100000*k} 50H${20+a*k}" stroke="${K.N}" stroke-width="6"/>`+T(20+100000*k-d*k/2,76,'הלוואה '+n(d),K.N):''}<path d="M${20+100000*k} 0V52" stroke="${K.P}" stroke-width="4"/>${T(20+50000*k,70,'ההון של נועה: 100,000 ש״ח',K.P)}</svg><div class="sayl">${w<1?'מלווה: חלק מהכסף בפיקדון, והיא משמאל לתיק השוק.':w===1?'כל ההון בתיק השוק.':'לווה: היא מוסיפה הלוואה להון שלה, והיא מימין לתיק השוק.'}${w===.5?' <b>אותה תוחלת כמו אגם, שליש מהסיכון.</b>':w===1.5?' <b>אותה תוחלת כמו ברק, ב-15% סיכון במקום 20%.</b>':''}</div>`;}},
 ndiv:{t:'הוסיפו מניות לתיק',c:()=>sld('n','מספר המניות בתיק',1,40,1,1),r(v,p,el){const n=v.n,s=Math.sqrt(100+300/n),P=plot({w:620,h:350,x0:0,x1:40,xt:5,y1:24,yt:4,xl:'מספר המניות בתיק',yl:'סטיית התקן של התיק',xu:''});const c=Array.from({length:40},(_,i)=>[i+1,Math.sqrt(100+300/(i+1))]);
  if(el._z>0){P.add(`<rect x="${P.X(0)}" y="${P.Y(10)}" width="${P.X(40)-P.X(0)}" height="${P.Y(0)-P.Y(10)}" fill="${K.M}" opacity=".16"/>`);P.line([[0,10],[40,10]],K.M,3,'8 7');P.add(P.T(P.X(20),P.Y(4.4),'הסיכון שנשאר תמיד',K.M));}P.line(c.slice(0,n),K.P,6);P.dot(n,s,K.P,pc(s),n>33?-8:10,-16,n>33?'end':'start',10);
  return P.svg()+`<div class="sayl">${n===1?'מניה אחת: כל הסיכון עליכם, גם של החברה וגם של השוק.':n<8?'כל מניה נוספת מוחקת עוד חלק מהסיכון של חברה בודדת.':n<25?'הירידה מאטה: רוב הסיכון המיוחד כבר נעלם.':'מכאן כמעט אין שיפור. נשאר רק מה שמזיז את כל השוק יחד.'}</div>`;}},
 beta:{t:'השוק זז. כמה המניה זזה, בממוצע?',c:()=>sld('m','השינוי בשוק',-20,20,1,10)+sld('b','ביטא של המניה',-1,2,.1,1),r(v){const m=v.m,b=v.b,y=m*b,P=plot({w:600,h:285,x0:-20,x1:20,xt:10,y0:-40,y1:40,yt:20,xl:'שינוי בשוק',yl:'שינוי במניה, בממוצע'});P.line([[-20,0],[20,0]],'#94a3b8',2);P.line([[0,-40],[0,40]],'#94a3b8',2);P.line([[-20,-20],[20,20]],K.M,3,'7 7');P.line([[-20,-20*b],[20,20*b]],K.B,5);P.line([[m,0],[m,y]],K.P,3,'4 5');P.dot(m,y,K.P,pc(y),m>=0?-14:14,m>=0?-12:24,m>=0?'end':'start');
  return P.svg()+rd([['השוק',pc(m)],['ביטא',f1(b)],['המניה, בממוצע',pc(y)]])+`<div class="sayl">${b<0?'ביטא שלילית: המניה זזה בממוצע נגד השוק.':b===0?'ביטא 0: תנועות השוק אינן משפיעות על הנכס.':b<1?'ביטא קטנה מ-1: המניה זזה פחות מהשוק. מניה הגנתית.':b===1?'ביטא 1: המניה זזה כמו השוק.':'ביטא גדולה מ-1: המניה מגבירה את תנועת השוק. מניה אגרסיבית.'}</div>`;}},
 sml:{t:'הזיזו את הביטא וקראו את המחיר של הסיכון',c:()=>sld('b','ביטא, β',0,2,.05,.5),r(v){const b=v.b,e=4+8*b,P=plot({h:280,x1:2.2,xt:.5,y1:22,yt:4,xl:'ביטא, β',xu:''});P.line([[0,4],[2.1,20.8]],K.M,5);P.line([[b,0],[b,e],[0,e]],K.P,2,'4 6');P.dot(0,4,K.F).dot(1,12,K.M,'השוק',12,24).dot(b,e,K.P,pc(e),-13,-12,'end',11);const W=30;
  return P.svg()+`<svg viewBox="0 0 660 44" style="width:100%;direction:ltr"><rect x="10" y="6" width="${4*W}" height="32" rx="7" fill="${K.F}"/><text x="${10+2*W}" y="28" text-anchor="middle" fill="#fff" font-weight="800" font-size="17">4%</text><rect x="${12+4*W}" y="6" width="${8*b*W}" height="32" rx="7" fill="${K.M}"/>${b>.2?`<text x="${12+4*W+4*b*W}" y="28" text-anchor="middle" fill="#fff" font-weight="800" font-size="17">${f1(b,2)} × 8% = ${pc(8*b)}</text>`:''}</svg>`+rd([['ריבית חסרת סיכון','4%'],['פרמיית הסיכון של הנכס',pc(8*b)],['התשואה הנדרשת',pc(e)]]);}},
 price:{t:'הזיזו את המחיר היום עד שהמניה נופלת על הקו',c:()=>sld('p','מחיר המניה היום',94,112,.1,100),r(v){const p=v.p,r=(115/p-1)*100,P=plot({h:320,x1:2.2,xt:.5,y1:24,yt:4,xl:'ביטא, β',xu:''});P.line([[0,4],[2.1,20.8]],K.M,5);P.line([[1,12],[1,r]],K.R,4,'5 6');P.dot(1,12,K.M,'נדרש 12%',14,18).dot(1,r,K.P,'צפוי '+pc(r),-14,-8,'end',11);const d=r-12;
  return P.svg()+rd([['המחיר היום',f1(p)],['המחיר הצפוי בעוד שנה','115'],['התשואה הצפויה',pc(r)],['התשואה הנדרשת','12%']])+`<div class="sayl ${Math.abs(d)<.12?'':d>0?'g':'r'}">${Math.abs(d)<.12?'שיווי משקל: מה שצפוי שווה למה שנדרש. אין סיבה לקנות או למכור.':d>0?'מעל הקו: התשואה גבוהה מהנדרש, המחיר נמוך מדי. כולם קונים, והמחיר עולה.':'מתחת לקו: התשואה נמוכה מהנדרש, המחיר גבוה מדי. כולם מוכרים, והמחיר יורד.'}</div>`;}},
 quad:{t:'ארבעה מצבים, מתאם אחד לבחירתכם',c:()=>'<div>'+['1','2','3','4'].map(k=>`<button data-k="${k}">מצב ${k}</button>`).join('')+'</div>'+sld('r','מתאם, ρ',-1,1,.1,-.4),r(v,p,el){const S=el._s||1,D={1:[[9,7],[19,16],'סיכון ותוחלת גבוהים יותר ב-<bdi>D</bdi>'],2:[[9,12],[19,12],'אותה תוחלת, סיכון שונה'],3:[[14,7],[14,16],'אותו סיכון, תוחלת שונה'],4:[[19,7],[9,16],'<bdi>D</bdi> עדיפה בשני הממדים']}[S];const [c,d]=D,r=v.r,m=wmin(c[0],d[0],r),P=plot({h:310});$$('button',el).forEach(b=>b.classList.toggle('on',+b.dataset.k===S));
  const same=c[1]===d[1],dn=d[1]>=c[1];P.line(curve(c[0],c[1],d[0],d[1],r,m,1),K.X,4,'7 8');if(!same)P.line(curve(c[0],c[1],d[0],d[1],r,0,m),K.G,6);P.dot(c[0],c[1],K.A,'C',12,24).dot(d[0],d[1],K.B,'D',12,-10);const s=spx(m,c[0],d[0],r);P.dot(s,m*c[1]+(1-m)*d[1],K.G,'סיכון מינימלי',-13,same?-14:8,'end',8);
  const lim=Math.min(c[0],d[0])/Math.max(c[0],d[0]);return P.svg()+`<div class="sayl ${r<lim?'g':'r'}">${D[2]}<br>${r<lim?`<bdi>ρ</bdi> קטן מ-${f1(lim,2)}, ולכן פיזור מקטין את הסיכון עד ${pc(s)}.`:`<bdi>ρ</bdi> אינו קטן מ-${f1(lim,2)}, ולכן בלי מכירה בחסר אי אפשר לרדת מתחת לנכס הפחות מסוכן מהשניים.`} ${same?'כל משקיע שונא סיכון יבחר בתיק עם הסיכון המינימלי.':'הקו הירוק הוא הקטע היעיל.'}</div>`;},on(el,e){const b=e.target.closest('[data-k]');if(b){el._s=+b.dataset.k;return true;}}}
};
function bootLab(el){const L=LABS[el.dataset.lab];if(!L||el._on)return;el._on=1;const p=JSON.parse(el.dataset.p||'{}');el.innerHTML=`<div class="lh">${p.t||L.t}</div><div class="lbd"><div class="lc">${L.c(p)}</div><div class="lo"></div></div>`;
 const draw=()=>{const v={};$$('input',el).forEach(i=>{v[i.dataset.i]=+i.value;const u=i.dataset.i==='w'||i.dataset.i==='m'?'%':'';i.nextElementSibling.textContent=f1(+i.value,2)+u;});$('.lo',el).innerHTML=L.r(v,p,el);};
 el._draw=draw;el.addEventListener('input',()=>{finish();stopLab();draw();});el.addEventListener('click',e=>{if(L.on&&L.on(el,e)){e.stopPropagation();draw();}});draw();}
/* a click of the lesson moves the slider of the lab, slowly, the way a hand would */
let labRun=0;function stopLab(){labRun++;}
function labTo(s,jump){const el=$('.lab',s);if(!el||!el._on||!$('[data-do]',s))return;stopLab();const id=labRun,L=$$('.st.show[data-do]',s).sort((a,b)=>a.dataset.n-b.dataset.n).pop(),want={};$$('input',el).forEach(i=>want[i.dataset.i]=+i.defaultValue);let k=null,z=0;
 if(L)L.dataset.do.split(' ').forEach(q=>{const [a,v]=q.split(':');if(a==='k')k=+v;else if(a==='z')z=+v;else want[a]=+v;});
 if(LABS[el.dataset.lab].on)el._s=k;el._z=z;$$('[data-set]',s).forEach(q=>q.classList.toggle('on',!!L&&q.dataset.set===L.dataset.do));
 const I=$$('input',el),from=I.map(i=>+i.value),put=p=>{I.forEach((i,j)=>{i.value=from[j]+(want[i.dataset.i]-from[j])*p;});el._draw();};
 if(jump||STILL||document.hidden||I.every((i,j)=>from[j]===want[i.dataset.i])){put(1);return;}
 const t0=performance.now(),f=t=>{if(id!==labRun)return;const p=Math.min(1,(t-t0)/1100);put(p*p*(3-2*p));if(p<1)requestAnimationFrame(f);};requestAnimationFrame(f);}
/* large buttons beside a widget move its slider */
document.addEventListener('click',e=>{const b=e.target.closest('[data-set]');if(!b)return;const [i,v]=b.dataset.set.split(':'),x=$('.lab input[data-i="'+i+'"]',b.closest('.slide'));if(x){x.value=v;x.dispatchEvent(new Event('input',{bubbles:true}));}$$('[data-set]',b.closest('.slide')).forEach(q=>q.classList.toggle('on',q===b));});
(function(){const h=location.hash.slice(1);const hi=slides.findIndex(s=>s.id===h);show(hi>=0?hi:0);})();
window.__deck={finish,busy:()=>!!job,openForm,show,next,prev,go,slides,groups,pending,setAll,openTerm,closeOverlays,cur:()=>cur,LABS};
