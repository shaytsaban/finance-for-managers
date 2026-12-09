/* lesson 4 on: rows to classify, each answered by a click with instant feedback and the reason */
document.addEventListener('click',e=>{const b=e.target.closest('.cbt');if(!b)return;e.stopPropagation();const r=b.closest('.clr');if(r.classList.contains('done'))return;
 const ok=r.dataset.ok===b.dataset.v;b.classList.add(ok?'ok':'bad');if(!ok)r.querySelector('.cbt[data-v="'+r.dataset.ok+'"]').classList.add('ok');r.classList.add('done');},true);
