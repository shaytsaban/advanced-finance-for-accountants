/* Lesson 8 on (Shay, 2026-12-22: a student should take a clear question, multiple choice included, and solve it in the sheet beside it in very clear steps).
   Beside each sheet: the question and its five answers, the stages of the solution in words (.plan8), and one box. The box shows the cell of the step, or the
   cell that was clicked: its formula, the same formula in numbers, and one sentence. An answer that is chosen shows its explanation in the same place. */
window.__box8=function(a,name,what,raw,val,txt,isT){
 const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
 const v=x=>{const t=txt(x)||'0',m=/^\((.*)\)$/.exec(t);return m?'(-'+m[1]+')':t;};
 let o='<span class="wa"><b dir="ltr">'+a+'</b> '+name+'</span>';
 if(val&&raw[0]==='='){o+='<span class="wfx"><code dir="ltr">'+esc(raw)+'</code></span>';
  if(/[A-Z]\$?\d/.test(raw)){let s=raw.slice(1),one=/^SUM\([^()]*\)$/.test(s);
   s=s.replace(/SUM\(\$?([A-Z])\$?(\d+):\$?([A-Z])\$?(\d+)\)/g,(m,c,r1,d,r2)=>{const L=[];for(let r=+r1;r<=+r2;r++)L.push(v(c+r));return one?L.join('+'):'('+L.join('+')+')';});
   s=s.replace(/\$?([A-Z]{1,2})\$?(\d+)/g,(m,c,r)=>v(c+r)).replace(/\*/g,' × ').replace(/\//g,' / ').replace(/([^(×/\s])([+-])(?=\S)/g,'$1 $2 ');
   o+='<span class="wnm">במספרים: <span dir="ltr">'+esc(s)+' = <b>'+esc(val)+'</b></span></span>';}}
 if(what&&(val||!isT))o+='<p>'+what+'</p>';
 if(!val&&isT)o+='<p>התא עוד ריק. נסו לבד לפי שלבי הפתרון, או לחצו ״הצעד הבא״.</p>';
 return o;};
(function(){
 function bind(){document.querySelectorAll('.xlq.qx').forEach(b=>{const h=b.querySelector('.sheet');if(!h||!h.__api||b.__p8)return;b.__p8=1;
  let cfg={};try{cfg=JSON.parse(b.dataset.cfg);}catch(_){}
  if(cfg.rh){b.style.setProperty('--rh',cfg.rh+'px');b.style.setProperty('--fs',cfg.fs+'px');}
  const tl=b.querySelector('.xl-tools'),xf=b.querySelector('.xfbs'),mc=b.querySelector('.mc'),plan=b.querySelector('.plan8'),api=h.__api;
  /* under the sheet: the box of the step or of the clicked cell, and the result of a check, in one place */
  const un=b.querySelector('.xfb'),why=b.querySelector('.why7');const ex=mc&&mc.querySelector('.w');if(un){if(why){un.appendChild(why);const wh=why.querySelector('.wh');if(wh)wh.textContent='כאן יופיע ההסבר: לחצו ״הצעד הבא״, או לחצו על תא בגיליון';}if(xf)un.appendChild(xf);if(ex)un.appendChild(ex);}
  if(tl){/* the order of work: next step, check, full solution, then the view of formulas and a fresh start */
   ['step','check','solve','formulas','reset'].forEach(k=>{const e=tl.querySelector('[data-x="'+k+'"]');if(e)tl.appendChild(e);});
   if(tl.__home){tl.classList.remove('side');tl.__home[0].insertBefore(tl,tl.__home[1]);}}
  const fit=()=>{const s=b.closest('.slide');if(s.classList.contains('on')&&window.__fitSheets)window.__fitSheets(s);};
  const only=m=>{b.classList.toggle('ans',m==='ans');b.classList.toggle('noted',m==='fb');fit();};
  const li=plan?[...plan.querySelectorAll('li')]:[];
  const upd=()=>{const k=api.stepCount();li.forEach((e,i)=>{e.classList.toggle('done',i<k);e.classList.toggle('now',i===k-1);});};
  li.forEach((e,i)=>e.addEventListener('click',()=>{api.reset();for(let k=0;k<=i;k++)api.stepNext();}));
  if(xf){const f0=xf.querySelector('.xl-fb');new MutationObserver(()=>{upd();only(f0.querySelector('.xl-ok,.xl-no')?'fb':'');}).observe(f0,{childList:true,subtree:true});}
  h.addEventListener('pointerdown',e=>{if(e.target.closest('td'))only('');},true);
  /* the chosen answer: what is wrong in it, and why the right one is right */
  if(mc)mc.addEventListener('click',e=>{const o=e.target.closest('.o');if(!o)return;const a=+mc.dataset.a,bad=mc.querySelector('.o.bad'),k=bad?+bad.dataset.i:a,L='אבגדה';
   if(ex)ex.querySelectorAll('[data-i]').forEach(d=>{const i=+d.dataset.i;d.style.display=i===a||i===k?'':'none';d.style.order=i===a?1:0;d.querySelector('b').textContent=i===a?(bad?'התשובה הנכונה: '+L[a]+'.':'נכון.'):'לא נכון.';});only('ans');});
  upd();});
  const s=document.querySelector('.slide.on');if(s&&window.__fitSheets)window.__fitSheets(s);}
 bind();addEventListener('load',()=>{bind();setTimeout(bind,300);});
})();
