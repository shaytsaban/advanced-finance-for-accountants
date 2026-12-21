/* Lesson 8 on (Shay, 2026-12-21: ״תרגילי אקסל מוסברים יפה שלב שלב לפי התהליכים הרלוונטיים עם אקסל ברור לעין״).
   A strip above each sheet shows the process: one chip per step, named by the step's own note (״שלב 2, המשקלים: ...״). The current step is lit, the done
   ones are ticked, and a click on a chip fills the sheet up to that step. The row height and the type size come from the build (cfg.rh, cfg.fs). */
(function(){
 function bind(){document.querySelectorAll('.xlq.qx').forEach(b=>{const h=b.querySelector('.sheet');if(!h||!h.__api||b.__p8)return;b.__p8=1;
  let cfg={};try{cfg=JSON.parse(b.dataset.cfg);}catch(_){}
  if(cfg.rh){b.style.setProperty('--rh',cfg.rh+'px');b.style.setProperty('--fs',cfg.fs+'px');}
  /* the buttons stay in one line above the sheet; one explanation at a time beside it: the step's note, or the note of the cell that was clicked */
  const tl=b.querySelector('.xl-tools'),box=b.querySelector('.why7'),xf=b.querySelector('.xfbs');
  if(tl&&tl.__home){tl.classList.remove('side');tl.__home[0].insertBefore(tl,tl.__home[1]);}
  if(box&&xf){const f0=xf.querySelector('.xl-fb'),fit=()=>{const s=b.closest('.slide');if(s.classList.contains('on')&&window.__fitSheets)window.__fitSheets(s);};
   new MutationObserver(()=>{b.classList.toggle('noted',!!f0.textContent.trim());fit();}).observe(f0,{childList:true,subtree:true});
   h.addEventListener('pointerdown',e=>{if(e.target.closest('td')){b.classList.remove('noted');fit();}},true);}
  const api=h.__api,st=cfg.steps||[];if(!st.length)return;
  const bar=document.createElement('div');bar.className='proc8';let n=0;
  st.forEach((s,i)=>{const t=s.note.replace(/<[^>]+>/g,''),m=/^שלב \d+, ([^:,]{2,44})[:,]/.exec(t),c=document.createElement('button');
   c.innerHTML='<i>'+(m?++n:'✎')+'</i>'+(m?m[1]:'נתונים');c.onclick=()=>{api.reset();for(let k=0;k<=i;k++)api.stepNext();};bar.appendChild(c);});
  b.insertBefore(bar,b.firstChild);
  const upd=()=>{const k=api.stepCount();[...bar.children].forEach((c,i)=>{c.classList.toggle('done',i<k-1);c.classList.toggle('now',i===k-1);});};
  const fb=b.querySelector('.xl-fb');if(fb)new MutationObserver(upd).observe(fb,{childList:true,subtree:true});upd();
 });const s=document.querySelector('.slide.on');if(s&&window.__fitSheets)window.__fitSheets(s);}
 bind();addEventListener('load',()=>{bind();setTimeout(bind,300);});
})();
