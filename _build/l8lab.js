/* Lesson 8 (Shay, 2026-12-15): ״תמצא דרך יצירתית לייצר פדגוגיה מושלמת״. The balance lab: a slider moves 1,000 between X and Y; the boxes grow and shrink
   on the beam, the fulcrum (the portfolio's duration) slides along the time axis, and the surplus against the liability is repriced in three yields.
   Students find the mix (about a third in X, the fulcrum on 6) before they meet the two requirements and the lever.
   The slider moves like the picture: its value is the money in Y, so dragging right moves money to Y and the fulcrum right, toward 8. */
(function(){
 const fmt=(v,d)=>{const t=Math.abs(v).toLocaleString('en-US',{minimumFractionDigits:d,maximumFractionDigits:d});return v<0&&/[1-9]/.test(t)?'('+t+')':t;};
 const N=t=>'<span class="n">'+t+'</span>';
 document.querySelectorAll('.lab8').forEach(L=>{
  const c=JSON.parse(L.dataset.c),q=s=>L.querySelector(s),inp=q('input[type=range]');
  const fv=c.tot*Math.pow(1+c.y0,c.dl),px=d=>c.x0+d*c.sc;
  function box(sel,d,w,amt){const h=c.hmin+c.hmax*w;const r=q(sel+' rect'),t=q(sel+' .amt');
   r.setAttribute('y',(c.beam-h).toFixed(1));r.setAttribute('height',h.toFixed(1));t.setAttribute('y',(c.beam-h-9).toFixed(1));t.textContent=fmt(amt,0)+' ש״ח';}
  function upd(){const x=c.tot-Math.max(0,Math.min(c.tot,+inp.value)),wx=x/c.tot,wy=1-wx,D=wx*c.dx+wy*c.dy;
   const s=c.ys.map(y=>{const v=x*Math.pow(1+c.y0,c.dx)/Math.pow(1+y,c.dx)+(c.tot-x)*Math.pow(1+c.y0,c.dy)/Math.pow(1+y,c.dy)-fv/Math.pow(1+y,c.dl);return Math.abs(v)<.005?0:v;});
   box('.bx',c.dx,wx,x);box('.by',c.dy,wy,c.tot-x);
   const f=px(D);q('.ful').setAttribute('points',f.toFixed(1)+','+(c.beam+4)+' '+(f-24).toFixed(1)+','+c.axis+' '+(f+24).toFixed(1)+','+c.axis);
   q('.l8-x').innerHTML=N(fmt(x,2));q('.l8-y').innerHTML=N(fmt(c.tot-x,2));q('.l8-d').innerHTML=N(fmt(D,2));
   s.forEach((v,i)=>{const e=q('.l8-s'+i);e.innerHTML=N(fmt(v,2));e.classList.toggle('ok',i!==1&&Math.abs(v)<1);e.classList.toggle('bad',i!==1&&v<=-1);});
   const ok=Math.abs(s[0])<1&&Math.abs(s[2])<1;L.classList.toggle('found',ok);
   q('.l8-msg').innerHTML=ok?'מצאתם: בערך שליש ב-X, ונקודת האיזון של התיק על '+N('6')+', בדיוק מתחת להתחייבות. העודף כמעט אפס, גם בתשואה נמוכה וגם בתשואה גבוהה.'
    :D>c.dl?'מח״מ התיק '+N(fmt(D,2))+': ארוך מההתחייבות. בתשואה גבוהה חסר כסף. העבירו כסף ל-X.'
    :'מח״מ התיק '+N(fmt(D,2))+': קצר מההתחייבות. בתשואה נמוכה חסר כסף. העבירו כסף ל-Y.';}
  inp.addEventListener('input',upd);inp.addEventListener('keydown',e=>e.stopPropagation());
  L.querySelectorAll('[data-v]').forEach(b=>b.onclick=()=>{inp.value=b.dataset.v;upd();});
  upd();
 });
})();
