/* ---------- a blank sheet for free practice (Shay, 2026-12-08; lesson 6 on) ----------
   Every question with a live sheet gets a button. It opens the same question on a sheet that is completely empty: the student builds the
   template, types the data and writes the formulas. Each stage offers a tip (what to do, in words), a hint (the formulas) and a skip
   (the sheet fills that stage). A stage that is done is ticked by its result, never by its formula. */
(function(){
const XLA=window.__XL,stage=document.getElementById('stage');if(!XLA||!stage)return;
const txt=h=>{const d=document.createElement('div');d.innerHTML=h;return d.textContent;};
const ov=document.createElement('div');ov.id='lab';ov.className='lab act';ov.setAttribute('role','dialog');ov.setAttribute('aria-label','גיליון ריק להתנסות');stage.appendChild(ov);
let api=null;
function close(){ov.classList.remove('open');ov.innerHTML='';api=null;}
function open(b){
 const C=JSON.parse(b.dataset.cfg),labels={...C.data,...(C.bdata||{})};
 const sol=new XLA.Sheet(C.rows,C.cols);Object.entries(labels).forEach(([a,v])=>sol.set(a,v));Object.entries(C.solution).forEach(([a,v])=>sol.set(a,v));sol.recalc();
 const vin=new Set(C.vin||[]);
 const stages=[{title:'הכנה: בונים את התבנית',tip:'גיליון ריק הוא כמו דף ריק: קודם כותבים את התוויות ואת כותרות הטבלה, כל אחת בתא שלה, ורק אחר כך מספרים ונוסחאות. המיקום חשוב: הבדיקה קוראת כל תוצאה בתא שבו היא אמורה להיות. המיקומים מופיעים ברמז.',cells:labels,kind:'lab'}];
 (C.steps||[]).forEach((st,i)=>{const t=txt(st.note),ks=Object.keys(st.cells);const isIn=ks.every(a=>vin.has(a));
  const m=/^([^:]{3,70}):/.exec(t);const title=isIn?'הכנה: מזינים את נתוני השאלה':(m?m[1]:t.split(/[.,]/)[0]);
  const d=document.createElement('div');d.innerHTML=st.note;d.querySelectorAll('.xlf').forEach(x=>{const s=document.createElement('i');s.className='lab-mask';s.textContent='הנוסחה ברמז';x.replaceWith(s);});
  stages.push({title,tip:isIn?'כתבו כל נתון של השאלה בתא שליד התווית שלו. אחוזים כותבים עם סימן האחוז, למשל 5%.':d.innerHTML,cells:st.cells,kind:isIn?'in':'f'});});
 const stem=b.querySelector('.qstem')?b.querySelector('.qstem').innerHTML:(b.querySelector('.mc .q')?b.querySelector('.mc .q').innerHTML:'');
 const first=cells=>{const seen={},out=[];Object.keys(cells).forEach(a=>{const c=a.replace(/\d+/,'');if(!seen[c]){seen[c]=1;out.push(a);}});return out;};
 const hintOf=s=>s.kind==='lab'?'<div class="lab-lbl">'+Object.entries(s.cells).map(([a,v])=>`<span><code dir="ltr">${a}</code> ${v}</span>`).join('')+'</div>'
  :(s.kind==='in'?Object.entries(s.cells):first(s.cells).map(a=>[a,s.cells[a]])).map(([a,v])=>`<span class="lab-f"><code dir="ltr">${a}</code><code dir="ltr">${String(v).replace(/</g,'&lt;')}</code></span>`).join('')+(s.kind==='f'&&Object.keys(s.cells).length>first(s.cells).length?'<div class="lab-note">כותבים בתא הראשון, וגוררים את ידית המילוי אל שאר התאים.</div>':'');
 ov.innerHTML=`<div class="lab-side"><div class="lab-hd"><b>📄 גיליון ריק להתנסות</b><button class="lab-x" type="button">✕ חזרה למצגת</button></div>
  <div class="lab-intro">גיליון ריק לגמרי: בונים את הפתרון מאפס. בכל שלב אפשר לבקש <b>טיפ</b>, לראות <b>רמז</b>, או <b>לדלג</b>, והגיליון ימלא את השלב. שלב שהושלם מסומן ב-✔.</div>
  ${stem?`<details class="lab-q" open><summary>השאלה</summary><div>${stem}</div></details>`:''}
  <div class="lab-prog" aria-live="polite"></div>
  <ol class="lab-st">${stages.map((s,i)=>`<li class="lab-s" data-i="${i}"><div class="lab-row"><span class="lab-ck" aria-hidden="true"></span><b class="lab-t">${s.title}</b></div><div class="lab-bt"><button type="button" data-a="tip">💡 טיפ</button><button type="button" data-a="hint">🔎 רמז</button><button type="button" data-a="skip">⏭ דלגו על השלב</button></div><div class="lab-out"></div></li>`).join('')}</ol></div>
  <div class="lab-main"><div class="lab-sheet"></div></div>`;
 const near=(x,w)=>typeof w==='number'?typeof x==='number'&&Math.abs(x-w)<=Math.max(1e-6,1e-6*Math.abs(w)):String(x==null?'':x).trim()===String(w==null?'':w).trim();
 const done=s=>Object.keys(s.cells).every(a=>s.kind==='lab'?String(api.raw(a)||'').trim()!=='':near(api.sheet.val[a],sol.val[a]));
 function update(){if(!api)return;api.sheet.recalc();let k=0;ov.querySelectorAll('.lab-s').forEach((li,i)=>{const ok=done(stages[i]);li.classList.toggle('ok',ok);li.querySelector('.lab-ck').textContent=ok?'✔':String(i+1);if(ok)k++;});
  ov.querySelector('.lab-prog').innerHTML=k===stages.length?'<b>כל השלבים הושלמו.</b> לחצו ״בדיקה״ לבדיקה מלאה של הגיליון.':`הושלמו <b>${k}</b> מתוך <b>${stages.length}</b> שלבים`;}
 const cfg={rows:C.rows,cols:C.cols,widths:C.widths,data:{},targets:C.targets,solution:{...labels,...C.solution},headRows:C.headRows,inputs:[],fmt:C.fmt,solFmt:C.solFmt,remind:C.remind,values:C.values,done:C.done,
  traps:C.traps,allow:C.allow,r0:C.r0,tol:C.tol,signMsg:C.signMsg,vin:C.vin,soft:C.soft,need:C.need,needMsg:C.needMsg,maxh:470,onChange:update};
 Object.keys(cfg).forEach(k=>{if(cfg[k]===undefined)delete cfg[k];});
 api=XLA.mount(ov.querySelector('.lab-sheet'),cfg);
 ov.querySelector('.lab-x').addEventListener('click',close);
 ov.querySelector('.lab-st').addEventListener('click',e=>{const bt=e.target.closest('button');if(!bt)return;const li=bt.closest('.lab-s'),s=stages[+li.dataset.i],out=li.querySelector('.lab-out');
  if(bt.dataset.a==='tip')out.innerHTML='<div class="lab-tip"><b>טיפ:</b> '+s.tip+'</div>';
  if(bt.dataset.a==='hint')out.innerHTML='<div class="lab-hint"><b>רמז:</b> '+hintOf(s)+'</div>';
  if(bt.dataset.a==='skip'){api.putMany(s.cells);api.render();out.innerHTML='<div class="lab-tip">השלב מולא בגיליון. עברו על התאים שנכתבו.</div>';update();}});
 ov.querySelector('.lab-sheet').addEventListener('click',e=>{if(e.target.closest('[data-x]'))setTimeout(update,0);});
 ov.classList.add('open');update();}
document.querySelectorAll('.xlq.qx').forEach(b=>{const sl=b.closest('.slide');if(!sl||!b.dataset.cfg)return;const bt=document.createElement('button');bt.type='button';bt.className='labbtn';bt.innerHTML='📄 גיליון ריק להתנסות';bt.title='אותה שאלה, על גיליון ריק לגמרי: עם טיפים, רמזים ואפשרות לדלג על שלבים';
 bt.addEventListener('click',e=>{e.stopPropagation();open(b);});sl.appendChild(bt);});
/* while the blank sheet is open, the keys of the deck do not move the slides behind it; Escape closes it */
document.addEventListener('keydown',e=>{if(!ov.classList.contains('open'))return;const t=e.target,ty=t&&(t.tagName==='INPUT'||t.tagName==='SELECT'||t.tagName==='TEXTAREA');
 if(e.key==='Escape'&&!ty){e.stopPropagation();close();return;}
 if(!ty&&['ArrowLeft','ArrowRight','PageDown','PageUp',' ','Home','End'].includes(e.key)&&!(t&&t.closest&&t.closest('.xl')))e.stopPropagation();},true);
window.__lab={open,close};
})();
