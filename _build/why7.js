/* Lesson 7 (Shay, 2026-12-15): ״יותר שאלות שפותרים באקסל צעד צעד עם אפשרות ללחוץ על כל תא ולקבל הסברים ברורים בצד״.
   A click on any cell of a sheet writes, in the box beside it, what the cell is, how it is computed, and its number in the sheet's own values.
   cfg.why: cell -> [what, calc]. what is words only; calc holds {B7}-style places that take the live value of that cell, and shows once the cell is filled.
   A cell with no written note falls back to its step's note, an input cell to the input note, a label to the note of the cell it names. */
(function(){
 const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
 const rc=a=>{const m=/^([A-Z]+)(\d+)$/.exec(a);return m?[m[1],+m[2]]:null;};
 const cmp=(x,y)=>x.length-y.length||(x<y?-1:x>y?1:0);
 function bind(){document.querySelectorAll('.xlq.qx').forEach(b=>{const h=b.querySelector('.sheet'),box=b.querySelector('.why7 .wt');if(!h||!h.__api||!box||b.__w7)return;b.__w7=1;
  let cfg={};try{cfg=JSON.parse(b.dataset.cfg);}catch(_){}
  const api=h.__api,W=cfg.why||{},D=cfg.data||{},T=cfg.targets||[],V=cfg.vin||[],HR=cfg.headRows||[];
  const txt=a=>{const e=h.querySelector('td[data-a="'+a+'"]');return e?e.textContent.trim():'';};
  const known=a=>!!(W[a]||T.includes(a)||V.includes(a));
  /* the name of a cell: its row (the label in column A, or the period number under the head of column A) and its column head.
     A row with its own label (מחיר, מח״מ) under a table keeps only the group head (אג״ח ב), not the head of the column above it */
  function name(a){const [c,r]=rc(a);const hs=HR.filter(x=>x<r);let row='',num=false;
   if(c!=='A'){row=txt('A'+r);num=/^[\d.,%()−-]+$/.test(row);if(num){const hA=hs.length?D['A'+hs[hs.length-1]]:'';row=hA?hA+' '+row:'';}}
   const col=[];hs.forEach((x,i)=>{const grp=i<hs.length-1;if(!grp&&row&&!num)return;let v=D[c+x];if(!v&&grp){for(let k=c.charCodeAt(0)-1;k>65&&!v;k--)v=D[String.fromCharCode(k)+x];}if(v)col.push(v);});
   return [row,...col].filter(Boolean).map(esc).join(' · ');}
  /* a label stands for the cell it names: a row label for the first cell of its row, a column head for the first cell under it */
  function target(a){if(known(a))return a;const [c,r]=rc(a);const all=[...new Set([...Object.keys(W),...T,...V])];
   if(D[a]==null)return null;
   const inRow=all.filter(x=>rc(x)[1]===r&&x!==a).sort(cmp);if(c==='A'&&inRow.length)return inRow[0];
   const inCol=all.filter(x=>rc(x)[0]===c&&rc(x)[1]>r).sort((x,y)=>rc(x)[1]-rc(y)[1]);if(HR.includes(r)&&inCol.length)return inCol[0];
   return inRow[0]||null;}
  const fill=s=>{let miss=false;const o=s.replace(/\{([A-Z]+\d+)\}/g,(m,x)=>{const v=txt(x);if(!v)miss=true;return '<b class="wv" dir="ltr">'+esc(v)+'</b>';});return miss?'':o;};
  let last='',lastA='';
  /* the box takes the height the question column has left: the step notes under it shrink first (as in __fitSheets), then the box itself */
  const fit=c=>{const sl=b.closest('.slide');if(!sl||!sl.classList.contains('on'))return;c.style.maxHeight='';if(window.__fitSheets)window.__fitSheets(sl);
   const st=document.getElementById('stage'),sr=st.getBoundingClientRect(),k=sr.width/1280||1,limit=sl.querySelector('.ft')?674:706;
   const bot=Math.max(...[...c.parentElement.children].filter(x=>x.offsetParent).map(x=>x.getBoundingClientRect().bottom)),over=(bot-sr.top)/k-limit;
   if(over>0)c.style.maxHeight=Math.max(64,Math.floor(c.getBoundingClientRect().height/k-over))+'px';};
  function show(sel){const a0=String(sel).split(':')[0];if(!rc(a0))return;const a=target(a0);
   if(!a){box.innerHTML='<div class="wa"><b dir="ltr">'+a0+'</b> '+name(a0)+'</div><p>תא שאין בו צורך בשאלה הזו.</p>';return;}
   const w=W[a]||[],val=txt(a),raw=api.raw(a)||'';let what=w[0]||'';
   if(!what&&V.includes(a))what='נתון מהשאלה. מקלידים אותו כפי שהוא כתוב בשאלה'+(/%$/.test(val)||/^pct/.test((cfg.fmt||{})[a]||'')?', עם סימן האחוז':'')+'.';
   if(!what){const st=(cfg.steps||[]).find(s=>a in s.cells);if(st)what=st.note;}
   /* an anchored address (B$1, $B4) inside Hebrew words is shown left to right, or the dollar sign jumps to the other side (its digits may come wrapped as a number) */
  {const A='\\$?[A-Z]{1,2}\\$?(?:<span class="n">)?\\d+(?:</span>)?';what=what.replace(new RegExp(A+'(?::'+A+')?','g'),m=>/\$/.test(m)?'<span dir="ltr" style="unicode-bidi:isolate">'+m.replace(/<\/?span[^>]*>/g,'')+'</span>':m);}
  let o='<div class="wa"><b dir="ltr">'+a+'</b> '+name(a)+'</div>'+(what?'<p>'+what+'</p>':'');
   if(val){const n=w[1]?fill(w[1]):'';if(n)o+='<p class="wn">'+n+'</p>';
    if(raw[0]==='=')o+='<p class="wf">בתא: <code dir="ltr">'+esc(raw)+'</code></p>';}
   else if(T.includes(a))o+='<p class="wf">התא עוד ריק. נסו לבד, או לחצו ״הצעד הבא״.</p>';
   if(o===last)return;box.innerHTML=o;const c=box.closest('.why7');c.classList.add('on');fit(c);if(a!==lastA){c.classList.remove('pulse');void c.offsetWidth;c.classList.add('pulse');}last=o;lastA=a;}
  api.onSel(show);});}
 bind();addEventListener('load',()=>{bind();setTimeout(bind,500);});
})();
