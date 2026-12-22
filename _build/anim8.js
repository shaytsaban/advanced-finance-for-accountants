
/* Lessons 8 and 9 (Shay, 2026-12-22). 1. ״למה כופלים?״: a panel beside the exercise, and a jump to the illustrated appendix with a way back.
   2. ״מה לומדים מהתרגיל״: his notes from class, opened by a click, by the last step or by an answer. 3. The formula player of the summary.
   4. The animated practice: each formula is typed in its cell, its cells light up, and the drawing follows the steps. 5. The yield slider of the appendix. */
(function(){
 const RM=matchMedia('(prefers-reduced-motion: reduce)').matches||/[?&]still/.test(location.search);
 const PAL=['#2563eb','#c2338f','#b86e00','#1f8a4c','#6d4df2','#0f766e'];
 const wait=(ms,ok)=>new Promise(r=>setTimeout(()=>r(ok()),RM?0:ms));
 const all=(s,r=document)=>[...r.querySelectorAll(s)];
 const esc=s=>String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;');
 /* the addresses of a formula, each with a colour of its own */
 const parts=f=>{const m={};let n=0;return f.split(/(\$?[A-Z]{1,2}\$?\d+(?::\$?[A-Z]{1,2}\$?\d+)?)/).map(t=>{if(!/^\$?[A-Z]{1,2}\$?\d/.test(t))return{t};const k=t.replace(/\$/g,'');if(!(k in m))m[k]=PAL[n++%PAL.length];return{t,k,c:m[k]};});};
 const cellsOf=k=>{const p=k.split(':');if(p.length<2)return p;const a=/([A-Z]+)(\d+)/.exec(p[0]),b=/([A-Z]+)(\d+)/.exec(p[1]),o=[];for(let c=a[1].charCodeAt(0);c<=b[1].charCodeAt(0);c++)for(let r=+a[2];r<=+b[2];r++)o.push(String.fromCharCode(c)+r);return o;};
 const paint=(ps,n)=>{let o='',k=0;for(const p of ps){if(k>=n)break;const t=p.t.slice(0,n-k);k+=p.t.length;o+=p.c?'<span style="color:'+p.c+'">'+esc(t)+'</span>':esc(t);}return o;};
 const total=ps=>ps.reduce((a,p)=>a+p.t.length,0);

 /* ---- 1. why we multiply */
 let from=null,story=false;
 document.addEventListener('click',e=>{const s=document.querySelector('.slide.on');
  const b=e.target.closest('.wmb');if(b){e.stopPropagation();const w=b.closest('.slide').querySelector('.wm8'),o=w.classList.toggle('open');b.setAttribute('aria-expanded',o);if(o&&!RM)all('.wmc',w).forEach((c,i)=>c.animate([{opacity:0,transform:'translateY(16px)'},{opacity:1,transform:'none'}],{duration:380,delay:i*420,fill:'backwards',easing:'ease-out'}));return;}
  if(e.target.closest('.wmx')){const w=e.target.closest('.wm8');w.classList.remove('open');w.closest('.slide').querySelector('.wmb').setAttribute('aria-expanded',false);e.stopPropagation();return;}
  const g=e.target.closest('[data-go]');if(g&&/^nx-/.test(g.dataset.go)&&s&&!/^nx-/.test(s.id)){from=s.id;story=!!e.target.closest('.wm8');all('.wm8.open').forEach(w=>w.classList.remove('open'));}
  if(e.target.closest('.wm8')&&!g)e.stopPropagation();},true);
 all('.slide[id^="nx-"]').forEach(s=>{const b=document.createElement('button');b.type='button';b.className='labbtn bk8';b.textContent='חזרה לתרגיל';b.addEventListener('click',e=>{e.stopPropagation();window.__deck.go(from||'q-im1');});s.appendChild(b);});

 /* who arrives from an exercise sees the story play by itself; a click or a key hands it back */
 {const s=document.getElementById('nx-1');if(s)on(s,async()=>{if(!story)return;story=false;const D=window.__deck;if(RM){D.setAll(s,true);return;}let go=true;const halt=e=>{if(e.isTrusted)go=false;};
  await wait(350,()=>1);addEventListener('keydown',halt,true);addEventListener('pointerdown',halt,true);
  while(go&&s.classList.contains('on')&&D.pending(s).length){D.next();await wait(2600,()=>1);}
  removeEventListener('keydown',halt,true);removeEventListener('pointerdown',halt,true);});}

 /* ---- 2. what the exercise teaches */
 all('.ln8').forEach(l=>{const b=l.querySelector('.lnb');b.addEventListener('click',()=>{const o=l.classList.toggle('open');b.setAttribute('aria-expanded',o);});});
 const learned=x=>{const l=x.querySelector('.ln8');if(l&&!l.classList.contains('open')){l.classList.add('open');l.querySelector('.lnb').setAttribute('aria-expanded',true);}};

 /* ---- 3. the player: one small sheet, one formula */
 all('.fp8').forEach(b=>{const L=JSON.parse(b.dataset.fp),q=s=>b.querySelector(s),btn=all('.fpl button',b);let i=0,run=0,auto=false;
  const draw=()=>{const x=L[i];btn.forEach((e,k)=>e.classList.toggle('on',k===i));q('.fph').innerHTML='<b>'+x.h+'</b><span>מתי: '+x.w+'</span>';
   const n=x.g[0].length;q('.fps').innerHTML='<table><tr><th></th>'+[...Array(n)].map((_,c)=>'<th>'+String.fromCharCode(65+c)+'</th>').join('')+'</tr>'+x.g.map((r,k)=>'<tr><th>'+(k+1)+'</th>'+r.map((v,c)=>{const a=String.fromCharCode(65+c)+(k+1);return '<td data-a="'+a+'" class="'+(/^[(\d]/.test(v)||a===x.at?'nu':'')+(a===x.at?' at':'')+'">'+(v?'<span dir="'+(/^[(\d]/.test(v)?'ltr':'rtl')+'">'+v+'</span>':'')+'</td>';}).join('')+'</tr>').join('')+'</table>';
   q('.fpb code').innerHTML='';q('.fpn').innerHTML='';q('.fpt').innerHTML='';};
  const play=async()=>{const me=++run,ok=()=>me===run;draw();const x=L[i],ps=parts(x.f),N=total(ps),td=a=>q('.fps td[data-a="'+a+'"]'),at=td(x.at);
   if(!await wait(350,ok))return false;
   for(let n=1;n<=N;n++){const h=paint(ps,n);q('.fpb code').innerHTML=h;at.innerHTML='<code dir="ltr">'+h+'</code>';let k=0;for(const p of ps){k+=p.t.length;if(p.k&&k<=n)cellsOf(p.k).forEach(c=>{const d=td(c);if(d)d.style.boxShadow='inset 0 0 0 3px '+p.c;});}if(!await wait(55,ok))return false;}
   if(!await wait(450,ok))return false;
   q('.fpn').innerHTML='<span>במספרים:</span> <b dir="ltr">'+esc(x.n)+' = '+x.r+'</b>';if(!RM)q('.fpn').animate([{opacity:0,transform:'translateY(10px)'},{opacity:1,transform:'none'}],{duration:350});
   if(!await wait(700,ok))return false;
   at.innerHTML='<b dir="ltr">'+x.r+'</b>';at.classList.add('ok');if(!RM)at.firstChild.animate([{transform:'scale(.3)',opacity:0},{transform:'scale(1.25)',opacity:1},{transform:'scale(1)'}],{duration:450,easing:'ease-out'});
   q('.fpt').textContent=x.s;btn[i].classList.add('seen');return ok();};
  const all_=async()=>{auto=true;q('[data-x="all"]').textContent='עצירה';for(i=0;i<L.length&&auto;i++){if(!await play())break;const me=run;if(!await wait(2600,()=>me===run))break;}auto=false;if(i>=L.length)i=L.length-1;q('[data-x="all"]').textContent='הריצו את כולן';};
  btn.forEach((e,k)=>e.addEventListener('click',()=>{auto=false;i=k;play();}));
  q('.fpk').addEventListener('click',e=>{const x=e.target.dataset&&e.target.dataset.x;if(!x)return;if(x==='all'){if(auto){auto=false;run++;e.target.textContent='הריצו את כולן';}else all_();return;}auto=false;if(x==='next')i=(i+1)%L.length;play();});
  draw();on(b.closest('.slide'),()=>{if(!btn.some(e=>e.classList.contains('seen')))play();},()=>{auto=false;run++;});});

 /* a slide that opens, and a slide that closes */
 function on(s,f,g){let was=s.classList.contains('on');if(was)setTimeout(f,300);new MutationObserver(()=>{const n=s.classList.contains('on');if(n&&!was)f();if(!n&&was&&g)g();was=n;}).observe(s,{attributes:true,attributeFilter:['class']});}

 /* ---- 4. the animated practice */
 function bind(){all('.xlq.qx').forEach(b=>{const h=b.querySelector('.sheet');if(!h||!h.__api||b.__an8)return;b.__an8=1;const api=h.__api,cfg=JSON.parse(b.dataset.cfg),N=cfg.steps.length,fb=b.querySelector('.xl-fb'),sv=b.querySelector('.sc8'),mc=b.querySelector('.mc');
  const scene=k=>{if(!sv)return;all('[data-r]',sv).forEach(e=>e.classList.toggle('on',k>=+e.dataset.r));all('[data-h]',sv).forEach(e=>e.classList.toggle('off',k>=+e.dataset.h));};
  let last=0,run=0,auto=false,pb=null;const stop=()=>{auto=false;run++;all('.gh8',b).forEach(e=>e.remove());if(pb)pb.textContent='הריצו את הפתרון';};
  if(mc)mc.addEventListener('click',e=>{if(e.target.closest('.o'))setTimeout(()=>{learned(b);if(window.__fitSheets&&b.closest('.slide').classList.contains('on'))window.__fitSheets(b.closest('.slide'));},0);});
  const wrap=h.querySelector('.xl-wrap'),ghost=(a,html)=>{const t=h.querySelector('td[data-a="'+a+'"]');if(!t)return null;const w=wrap.getBoundingClientRect(),r=t.getBoundingClientRect(),k=(w.width/wrap.offsetWidth)||1,g=document.createElement('div');g.className='gh8';g.style.cssText='left:'+((r.left-w.left)/k-wrap.clientLeft+wrap.scrollLeft)+'px;top:'+((r.top-w.top)/k-wrap.clientTop+wrap.scrollTop)+'px;width:'+r.width/k+'px;height:'+r.height/k+'px';g.innerHTML=html||'';wrap.appendChild(g);return g;};
  /* one step: the first formula is typed, the cells it reads light up, and the rest of the column fills after it */
  async function show(k){const me=++run,ok=()=>me===run;all('.gh8',b).forEach(e=>e.remove());if(RM||!sv)return true;const C=cfg.steps[k-1].cells,ks=Object.keys(C),first=k===1&&cfg.vin;
   const cov=ks.map(a=>ghost(a)).filter(Boolean),rest=async(j,ms)=>{for(;j<cov.length;j++){cov[j].remove();const t=h.querySelector('td[data-a="'+ks[j]+'"]');if(t)t.animate([{background:'#ffd84d'},{background:'#fff4c2'}],{duration:500});if(!await wait(ms,ok))return false;}return true;};
   if(first)return rest(0,150);
   const ps=parts(C[ks[0]]),T=total(ps),g=cov[0],rings=[];if(!g)return true;g.classList.add('ty8');
   for(let n=1;n<=T;n++){g.innerHTML='<code dir="ltr">'+paint(ps,n)+'</code>';let c=0;for(const p of ps){c+=p.t.length;if(p.k&&c<=n&&!p.done){p.done=1;cellsOf(p.k).forEach(a=>{const r=ghost(a);if(r){r.classList.add('rg8');r.style.setProperty('--c',p.c);rings.push(r);}});}}if(!await wait(42,ok))return false;}
   if(!await wait(520,ok))return false;rings.forEach(r=>r.remove());if(!await rest(0,170))return false;return true;}
  const upd=()=>{const k=api.stepCount();if(k===last)return;const fw=k===last+1;last=k;scene(k);if(k===N)learned(b);if(sv){if(fw)show(k);else{run++;all('.gh8',b).forEach(e=>e.remove());}}};
  if(fb)new MutationObserver(upd).observe(fb,{childList:true,subtree:true});
  if(!sv)return;
  const tl=b.querySelector('.xl-tools');pb=document.createElement('button');pb.type='button';pb.className='pl8';pb.textContent='הריצו את הפתרון';tl.insertBefore(pb,tl.firstChild);
  pb.addEventListener('click',async e=>{e.stopPropagation();if(auto){stop();return;}if(api.stepCount()>=N||api.stepCount()===0)api.reset();auto=true;pb.textContent='עצירה';last=api.stepCount();
   while(auto&&api.stepCount()<N){const k=api.stepCount()+1;last=k;api.stepNext();scene(k);const fine=await show(k);if(!fine||!auto)break;if(k===N)learned(b);const me=run;if(!await wait(k===1?900:1500+28*cfg.steps[k-1].note.length,()=>me===run))break;}
   auto=false;pb.textContent='הריצו את הפתרון';});
  tl.addEventListener('click',e=>{if(!e.target.closest('.pl8')&&auto)stop();});
  on(b.closest('.slide'),()=>{if(RM)return;all('[data-in]',sv).forEach(e=>e.animate([{opacity:0,transform:'translateY(10px)'},{opacity:1,transform:'none'}],{duration:450,delay:200+ +e.dataset.in*260,fill:'backwards',easing:'ease-out'}));},stop);});}
 bind();addEventListener('load',()=>{bind();setTimeout(bind,300);});

 /* ---- 5. the yield slider */
 all('.sl8').forEach(b=>{const r=b.querySelector('input'),bar=b.querySelector('.slb'),tx=b.querySelector('.slx');
  const f=()=>{const y=+r.value/100,p=110/(1+y),h=200*(p-60)/50;b.querySelector('.slv').textContent=b.querySelector('.sl4').textContent=r.value+'%';bar.setAttribute('height',h.toFixed(1));bar.setAttribute('y',(262-h).toFixed(1));bar.setAttribute('fill',y<.1?'#bfe6d9':y>.1?'#ffd6cc':'#c9d3ea');tx.setAttribute('y',(262-h/2+10).toFixed(1));tx.textContent=b.querySelector('.sl5').textContent=p.toFixed(2);
   b.querySelector('.sls').textContent=y<.1?'הריבית ירדה, והמחיר היום עלה. במעטפה עדיין 110.':y>.1?'הריבית עלתה, והמחיר היום ירד. במעטפה עדיין 110.':'הריבית לא השתנתה, והמחיר היום נשאר 100. במעטפה כתוב 110.';};
  r.addEventListener('input',f);f();});
})();
