/* Lesson 6: strategy family cards. A small payoff chart on the slide; a click opens a screen that builds the Excel sheet
   column by column (formula bar, values one row at a time), then the component lines, the total, and the key points. */
(function(){
const X=[70,75,80,85,90,95,100,105,110,115,120,125,130];
const val=(c,S)=>c.t==='S'?c.q*(S-c.k):c.q*((c.t==='C'?Math.max(S-c.k,0):Math.max(c.k-S,0))-c.p);
const tot=(sp,S)=>sp.comps.reduce((a,c)=>a+val(c,S),0);
const COL=['#1f5fd6','#e8960c','#8e44ad','#0f9d90'];
const nf=v=>(v<0?'−':'')+Math.abs(Math.round(v*100)/100);
function svg(sp,o){o=o||{};const W=o.w||340,H=o.h||200,ml=36,mr=10,mt=o.big?34:12,mb=26;
 let lo=Infinity,hi=-Infinity;X.forEach(S=>{const t=tot(sp,S);lo=Math.min(lo,t);hi=Math.max(hi,t);sp.comps.forEach(c=>{const v=val(c,S);if(Math.abs(v)<=45){lo=Math.min(lo,v);hi=Math.max(hi,v);}});});
 lo=Math.floor((Math.min(lo,0)-2)/10)*10;hi=Math.ceil((Math.max(hi,0)+2)/10)*10;
 const x=S=>ml+(S-70)/60*(W-ml-mr),y=v=>mt+(hi-Math.max(lo,Math.min(hi,v)))/(hi-lo)*(H-mt-mb);
 let s=`<svg viewBox="0 0 ${W} ${H}" dir="ltr" class="zsvg" style="width:100%;height:auto">`;
 if(o.big)s+=`<text x="${W/2}" y="22" text-anchor="middle" class="zt">${sp.en}: P&amp;L בפקיעה</text>`;
 for(let v=lo;v<=hi;v+=10)s+=`<line x1="${ml}" x2="${W-mr}" y1="${y(v)}" y2="${y(v)}" class="${v===0?'z0':'zg'}"/><text x="${ml-5}" y="${y(v)+4}" text-anchor="end" class="zk">${v<0?'−'+(-v):v}</text>`;
 [70,80,90,100,110,120,130].forEach(S=>{s+=`<text x="${x(S)}" y="${H-8}" text-anchor="middle" class="zk">${S}</text>`;});
 const show=o.show==null?99:o.show;
 sp.comps.forEach((c,i)=>{if(show<1)return;s+=`<polyline class="zc-l" stroke="${COL[i]}" points="${X.map(S=>x(S)+','+y(val(c,S))).join(' ')}"/>`;});
 if(show>=2)s+=`<polyline class="zc-t${o.draw?' dr':''}" points="${X.map(S=>x(S)+','+y(tot(sp,S))).join(' ')}"/>`;
 if(show>=3)sp.marks.forEach(m=>{s+=`<circle cx="${x(m.x)}" cy="${y(m.y)}" r="${o.big?6:4}" class="zm"/>`;if(o.big){const tw=m.t.length*8+16;s+=`<g class="zl"><rect x="${x(m.x)-tw/2}" y="${y(m.y)+(m.y>=0&&m.y>lo+5?-34:12)}" width="${tw}" height="22" rx="5"/><text x="${x(m.x)}" y="${y(m.y)+(m.y>=0&&m.y>lo+5?-18:28)}" text-anchor="middle">${m.t}</text></g>`;}});
 if(show>=1&&o.big){let lx=ml+6;s+='<g class="zlg">';sp.comps.forEach((c,i)=>{s+=`<line x1="${lx}" x2="${lx+14}" y1="${mt+6}" y2="${mt+6}" stroke="${COL[i]}" stroke-width="2.5" stroke-dasharray="5 3"/><text x="${lx+18}" y="${mt+10}" class="zk" direction="${/[֐-׿]/.test(c.lab)?'rtl':'ltr'}" ${/[֐-׿]/.test(c.lab)?'text-anchor="end" dx="'+(c.lab.length*7)+'"':''}>${c.lab}</text>`;lx+=c.lab.length*6.4+34;});if(show>=2)s+=`<line x1="${lx}" x2="${lx+14}" y1="${mt+6}" y2="${mt+6}" stroke="#16213a" stroke-width="3.5"/><text x="${lx+18}" y="${mt+10}" class="zk">Total</text>`;s+='</g>';}
 return s+'</svg>';}
function open(el){const sp=JSON.parse(el.dataset.spec),slide=el.closest('.slide');const old=slide.querySelector('.zov');if(old)old.remove();
 const stg=slide.closest('.stage');if(stg)stg.scrollLeft=0;
 const n=sp.comps.length,cols=['A'].concat(sp.comps.map((_,i)=>'BCDE'[i]),['BCDE'[n]]);
 const heads=['St'].concat(sp.comps.map(c=>c.lab),['Total']);
 const ov=document.createElement('div');ov.className='zov';
 ov.innerHTML=`<div class="zo-h"><b>🔍 ${sp.name} (<span dir="ltr">${sp.en}</span>): בונים באקסל, טור אחר טור</b><span class="zo-d"></span><button data-a="x">סגירה ✕</button></div>
 <div class="zo-b"><div class="zo-s"><div class="zo-bar"><span class="zo-nb">A1</span><i>fx</i><span class="zo-f" dir="ltr"></span></div><table class="zo-t"><tr><th></th>${cols.map(c=>`<th>${c}</th>`).join('')}</tr>
 <tr><th>1</th>${heads.map((h,j)=>`<td class="hd0" data-h="${j}"></td>`).join('')}</tr>${X.map((S,r)=>`<tr><th>${r+2}</th>${cols.map((c,j)=>`<td data-c="${j}" data-r="${r}"></td>`).join('')}</tr>`).join('')}</table></div><div class="zo-c"></div></div>
 <div class="zo-x"><div class="zo-tx"></div><div class="zo-bt"><button data-a="p">▶ הקודם</button><button data-a="n" class="go">הבא ◀</button></div></div>`;
 slide.appendChild(ov);
 const T=ov.querySelector('.zo-tx'),C=ov.querySelector('.zo-c'),fb=ov.querySelector('.zo-f'),nb=ov.querySelector('.zo-nb'),D=ov.querySelector('.zo-d');
 const data=sp.comps.map(c=>c.t==='S'?`מניה שנקנתה ב-${c.k}`:`${c.lab}: ${c.q<0?'כותבים':'קונים'}, מחיר מימוש ${c.k}, פרמיה ${c.p}`);
 const ST=[{t:`<b>מתחילים מגיליון ריק לגמרי.</b> תפיסת השוק: ${sp.view}. לפני כל נוסחה, אוספים את הנתונים מהשאלה.`,info:0},{t:'<b>ריכוז המידע.</b> כותבים בצד את כל מה שנתון: אילו אופציות, קנויות או כתובות, מחירי מימוש ופרמיות.',info:1},{t:'<b>שורת כותרות:</b> המחיר בפקיעה, טור לכל רכיב, וטור מסכם. כותבים אותה לפני הנוסחאות.',info:1,hd:1}];
 ST.push({t:'<b>טור A, המחירים.</b> 70 בתא הראשון, ובתא הבא ‎=A2+5. גוררים עד 130.',col:0,f:'=A2+5'});
 sp.comps.forEach((c,i)=>ST.push({t:`<b>טור ${'BCDE'[i]}: ${c.lab}.</b> ${c.t==='S'?'רכיב המניה: המחיר בפקיעה פחות המחיר היום.':(c.q<0?'רכיב כתוב: הנוסחה של הקונה, עם מינוס לפני הסוגריים.':'רכיב קנוי: MAX של התזרים לבין 0, פחות הפרמיה.')} כותבים בתא הראשון, וגוררים.`,col:i+1,f:c.f}));
 ST.push({t:'<b>טור הסך הכול:</b> בכל שורה, סכום הרכיבים. זה כל מה שצריך כדי לחשב כל אסטרטגיה.',col:n+1,f:sp.tot});
 ST.push({t:'<b>התרשים, שלב 1:</b> מסמנים את הטבלה, הוספה, תרשים קו. קודם רואים את הרכיבים, כל אחד בקו מקווקו.',ch:1});
 ST.push({t:'<b>התרשים, שלב 2:</b> הקו הכולל הוא סכום הקווים. זו הצורה של האסטרטגיה.',ch:2});
 ST.push({t:'<b>מספרי המפתח:</b> '+sp.keys.map(k=>k[0]).join(', ')+'. מסומנים על הקו.',ch:3});
 D.innerHTML=ST.map(()=>'<i></i>').join('');
 let k=0,tm=[];
 function fill(j,an,d0){X.forEach((S,r)=>{const td=ov.querySelector(`td[data-c="${j}"][data-r="${r}"]`);const v=j===0?S:(j<=n?val(sp.comps[j-1],S):tot(sp,S));const put=()=>{td.textContent=nf(v);td.className=(j===n+1?'tt ':'')+(an?'pop':'');};if(an)tm.push(setTimeout(put,(d0||0)+r*90));else put();});}
 function show(i){tm.forEach(clearTimeout);tm=[];k=Math.max(0,Math.min(ST.length-1,i));
  ov.querySelectorAll('td[data-c]').forEach(td=>{td.textContent='';td.className='';});ov.querySelectorAll('td.sel').forEach(x=>x.classList.remove('sel'));
  let chv=0,hd=0,inf=0;for(let q=0;q<=k;q++){const s=ST[q];if(s.col!=null)fill(s.col,q===k,0);if(s.ch)chv=s.ch;if(s.hd)hd=1;if(s.info)inf=1;}
  ov.querySelectorAll('td[data-h]').forEach((td,j)=>{td.className=hd?'hd'+(ST[k].hd?' pop':''):'hd0';td.textContent=hd?heads[j]:'';});
  const s=ST[k];if(s.col!=null){fb.textContent=s.f;nb.textContent=cols[s.col]+'2';ov.querySelectorAll('td[data-c="'+s.col+'"]').forEach((td,r)=>{if(r===0)td.classList.add('sel');});}else{fb.textContent='';nb.textContent='A1';}
  C.innerHTML=chv?svg(sp,{w:520,h:380,big:1,show:chv,draw:ST[k].ch===2}):(inf?'<div class="zo-i"><b>ריכוז המידע</b>'+data.map((d,q)=>`<div class="${ST[k].info&&!ST[k].hd?'pop':''}" style="animation-delay:${q*0.35}s"><bdi>${d}</bdi></div>`).join('')+'<em>התרשים ייבנה אחרי הטבלה</em></div>':'<div class="zo-e">גיליון ריק</div>');
  if(chv>=3)C.insertAdjacentHTML('beforeend','<div class="zo-k">'+sp.keys.map(a=>`<div><b>${a[0]}</b><span dir="ltr">${a[1].replace(/\$/g,'')}</span></div>`).join('')+'</div>');
  T.innerHTML=s.t;D.querySelectorAll('i').forEach((d,q)=>d.className=q<k?'done':(q===k?'on':''));
  ov.querySelector('[data-a="p"]').disabled=k===0;ov.querySelector('[data-a="n"]').disabled=k===ST.length-1;}
 function close(){tm.forEach(clearTimeout);window.removeEventListener('keydown',key,true);ov.remove();}
 function key(e){if(e.key==='ArrowLeft'||e.key==='PageDown'||e.key===' ')show(k+1);else if(e.key==='ArrowRight'||e.key==='PageUp')show(k-1);else if(e.key==='Escape')close();else return;e.preventDefault();e.stopImmediatePropagation();}
 window.addEventListener('keydown',key,true);
 ov.addEventListener('click',e=>{e.stopPropagation();const b=e.target.closest('[data-a]');if(!b)return;if(b.dataset.a==='x')close();else if(b.dataset.a==='n')show(k+1);else if(b.dataset.a==='p')show(k-1);});
 D.addEventListener('click',e=>{const q=[...D.children].indexOf(e.target);if(q>=0)show(q);});
 show(0);ov.__z={show,close,n:ST.length};window.__zCur=ov;return ov;}
function mount(){document.addEventListener('click',e=>{const t=e.target.closest('.ztip');document.querySelectorAll('.ztip.open').forEach(x=>{if(x!==t)x.classList.remove('open');});if(t){e.stopPropagation();t.classList.toggle('open');}},true);
 document.querySelectorAll('.zc[data-spec]').forEach(el=>{if(el.dataset.done)return;el.dataset.done=1;if(el.dataset.static){el.insertAdjacentHTML('beforeend','<span class="zc-go">🔍 בונים באקסל</span>');el.addEventListener('click',e=>{e.stopPropagation();open(el);});return;}const sp=JSON.parse(el.dataset.spec);
  const w=el.closest('.zrow.n3')?340:470;const lg='<div class="zlg2">'+sp.comps.map((c,i)=>`<span><i style="border-color:${COL[i]}"></i><bdi>${c.lab}</bdi></span>`).join('')+'<span><i class="t"></i>Total</span></div>';el.innerHTML=svg(sp,{w,h:w===340?165:200})+lg+'<span class="zc-go">🔍 בונים באקסל</span>';
  el.addEventListener('click',e=>{e.stopPropagation();open(el);});});}
window.__zOpen=open;
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',mount);else mount();
})();
