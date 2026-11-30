/* Lesson 5, slide x4: "the approach shown in class", the same question solved from an empty sheet, with slopes.
   A screen over the slide: a sheet that fills step by step, a chart, two calculation panels and the max loss block.
   Every step rebuilds the screen from the start, so "back" is exact. */
(function(){
const R=[70,80,90,100,110,120,130],PUT=[21.5,11.5,1.5,-3.5,-3.5,-3.5,-3.5],CALL=[-4,-4,-4,-4,-4,16,36],TOT=[17.5,7.5,-2.5,-7.5,-7.5,12.5,32.5];
const COLS=['A','B','C','D','E','F','G','H','I','J','K','L'],W=[44,62,72,84,94,62,130,130,130,130,130,130],RH=30,CH=22,NR=16,HEAD=34;
const nf=v=>{const s=(Math.abs(v)%1?String(Math.abs(v)):String(Math.abs(v)));return (v<0?'−':'')+s;};
const esc=s=>String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;');
const M=s=>`<span class="xs-m" dir="ltr">${s}</span>`;
const FR=(a,b,ca,cb)=>`<span class="xs-fr" dir="ltr"><b style="color:${ca||'#d4242b'}">${a}</b><i style="color:${cb||'#1f5fd6'}">${b}</i></span>`;
function colX(c){let x=HEAD;for(let i=0;i<c;i++)x+=W[i];return x;}          /* distance from the right edge */
function box(r0,c0,r1,c1){const right=colX(c0),left=colX(c1+1);return {right,width:left-right,top:CH+(r0-1)*RH,height:(r1-r0+1)*RH};}
const ci=a=>COLS.indexOf(a[0]),ri=a=>+a.slice(1);

function steps(){
 const S=[];
 const st=(t,b,f)=>S.push({t,b,f});
 /* 0 */ st('<b>מתחילים מגיליון ריק.</b> אותה שאלה כמו בשקף: Put אחד במחיר מימוש 95 בפרמיה 3.5, ושתי אופציות Call במחיר מימוש 110 בפרמיה 2. בונים טבלה, תרשים, ואז מוצאים את נקודות האיזון בעזרת שיפועים.',null,
   s=>{s.sel('B1');});
 /* 1 */ st('<b>שורת כותרות.</b> המחיר בפקיעה, טור לכל רכיב, וטור של סך הכול. יש שתי אופציות Call, ולכן הטור נקרא Call × 2.',['C1','טור לכל רכיב, וטור מסכם'],
   (s,a)=>{['St','Put','Call × 2','Total P&L'].forEach((h,i)=>s.set(COLS[i+1]+'1',h,{cls:'hd',d:a?i*160:0}));s.sel('E1');});
 /* 2 */ st('<b>המחירים.</b> בתא הראשון 70. בתא הבא נוסחה: התא שמעליו ועוד 10. גוררים עד 130.',['B3','=B2+10, וגוררים'],
   (s,a)=>{s.set('B2',70,{d:0});R.slice(1).forEach((v,i)=>s.set('B'+(i+3),v,{f:`=B${i+2}+10`,d:a?300+i*130:0}));s.sel('B3');s.drag('B3','B8',a);});
 /* 3 */ st(`<b>רכיב ה-Put, בפונקציית MAX.</b> כותבים ${M('=MAX(95-B2,0)-3.5')}: MAX בוחר את הגבוה מבין 95 פחות המחיר לבין 0, כלומר מממשים רק כשזה משתלם. אחר כך מורידים את הפרמיה. במחיר 70: 21.5. גוררים לכל השורות.`,['C2','=MAX(95-B2,0)-3.5'],
   (s,a)=>{R.forEach((v,i)=>s.set('C'+(i+2),PUT[i],{f:`=MAX(95-B${i+2},0)-3.5`,d:a?(i?400+i*130:0):0}));s.sel('C2');s.drag('C2','C8',a);});
 /* 4 */ st(`<b>רכיב ה-Call, פעמיים, בפונקציית MAX.</b> כותבים ${M('=2*(MAX(B2-110,0)-2)')}: MAX של המחיר פחות 110 לבין 0, פחות הפרמיה, וכל זה כפול 2. במחיר 70: 4−. גוררים.`,['D2','=2*(MAX(B2-110,0)-2)'],
   (s,a)=>{R.forEach((v,i)=>s.set('D'+(i+2),CALL[i],{f:`=2*(MAX(B${i+2}-110,0)-2)`,d:a?(i?400+i*130:0):0}));s.sel('D2');s.drag('D2','D8',a);});
 /* 5 */ st(`<b>סך הכול.</b> בכל שורה, Put ועוד Call. במחיר 70: ${M('21.5 + (−4) = 17.5')}.`,['E2','=C2+D2'],
   (s,a)=>{R.forEach((v,i)=>s.set('E'+(i+2),TOT[i],{f:`=C${i+2}+D${i+2}`,cls:'tot',d:a?(i?400+i*130:0):0}));s.sel('E2');s.drag('E2','E8',a);});
 /* 6 */ st('<b>התרשים.</b> מסמנים את הטבלה, הוספה, תרשים קו, ומשאירים את Total P&L. הקו יורד, שטוח בתחתית, ועולה. הוא חוצה את האפס פעמיים: <b>שתי נקודות איזון</b>. בין אילו מחירים?',null,
   (s,a)=>{s.chart(a);s.sel('E1');});
 /* lower break-even */
 /* 7 */ st('<b>נקודת האיזון התחתונה.</b> מחפשים בטור Total את המקום שבו הסימן מתחלף: מ-7.5 חיובי במחיר 80, ל-2.5− שלילי במחיר 90. מסמנים את שני הזוגות.',['E3','כאן הסימן מתחלף'],
   (s,a)=>{s.hl('B3:B4','y');s.hl('E3:E4','y');s.chartMark('band1',a);s.sel('E3');});
 /* 8 */ st('<b>כמה זז כל אחד?</b> המחיר עלה ב-10, מ-80 ל-90. הרווח ירד ב-10, מ-7.5 ל-2.5−.',null,
   (s,a)=>{s.br('B3:B4','+10','#1f5fd6',a);s.br('E3:E4','−10','#d4242b',a);});
 /* 9 */ st(`<b>השיפוע:</b> השינוי ברווח, חלקי השינוי במחיר. ${M('−10 ÷ 10 = −1')}: על כל שקל במחיר, הרווח יורד בשקל אחד.`,null,
   (s,a)=>{s.panel(1,a);s.line(1,1,'שיפוע',FR('−10','10')+M(' = −1'),a);});
 /* 10 */ st(`<b>השינוי הנדרש ברווח.</b> במחיר 80 הרווח הוא 7.5. כדי להגיע לאפס הוא צריך לרדת ב-7.5: שינוי של 7.5−.`,null,
   (s,a)=>{s.line(1,2,'שינוי נדרש ברווח',M('0 − 7.5 = −7.5'),a);});
 /* 11 */ st(`<b>כמה צריך המחיר לזוז?</b> השינוי הנדרש ברווח, חלקי השיפוע. ${M('−7.5 ÷ (−1) = +7.5')}. מינוס חלקי מינוס: המחיר זז קדימה.`,null,
   (s,a)=>{s.line(1,3,'חלקי השיפוע',FR('−7.5','−1')+M(' = +7.5'),a);s.link(1,a);});
 /* 12 */ st(`<b>נקודת האיזון התחתונה: 87.5.</b> יוצאים מ-80, המחיר שבו הרווח היה 7.5, ומוסיפים 7.5. ${M('80 + 7.5 = 87.5')}.`,null,
   (s,a)=>{s.line(1,4,'נקודת איזון תחתונה',M('80 + 7.5 = <u>87.5</u>'),a,'res');s.chartMark('be1',a);});
 /* upper break-even */
 /* 13 */ st('<b>נקודת האיזון העליונה.</b> שוב מחפשים החלפת סימן: מ-7.5− במחיר 110, ל-12.5 במחיר 120.',['E6','כאן הסימן מתחלף שוב'],
   (s,a)=>{s.hl('B6:B7','g');s.hl('E6:E7','g');s.chartMark('band2',a);s.sel('E6');});
 /* 14 */ st('<b>כמה זז כל אחד?</b> המחיר עלה ב-10. הרווח עלה ב-20, מ-7.5− ל-12.5.',null,
   (s,a)=>{s.br('B6:B7','+10','#1f5fd6',a);s.br('E6:E7','+20','#d4242b',a);});
 /* 15 */ st(`<b>השיפוע כאן: 2+.</b> ${M('20 ÷ 10 = +2')}. מעל 110 שתי אופציות ה-Call פועלות, ולכן כל שקל במחיר מוסיף שני שקלים.`,null,
   (s,a)=>{s.panel(2,a);s.line(2,1,'שיפוע',FR('+20','10')+M(' = +2'),a);});
 /* 16 */ st(`<b>השינוי הנדרש ברווח.</b> במחיר 110 הרווח הוא 7.5−. כדי להגיע לאפס הוא צריך לעלות ב-7.5.`,null,
   (s,a)=>{s.line(2,2,'שינוי נדרש ברווח',M('0 − (−7.5) = +7.5'),a);});
 /* 17 */ st(`<b>חלקי השיפוע.</b> ${M('7.5 ÷ 2 = 3.75')}. הרווח עולה בשני שקלים לכל שקל, ולכן מספיקה תנועה של 3.75.`,null,
   (s,a)=>{s.line(2,3,'חלקי השיפוע',FR('+7.5','2')+M(' = 3.75'),a);s.link(2,a);});
 /* 18 */ st(`<b>נקודת האיזון העליונה: 113.75.</b> יוצאים מ-110 ומוסיפים 3.75. ${M('110 + 3.75 = 113.75')}.`,null,
   (s,a)=>{s.line(2,4,'נקודת איזון עליונה',M('110 + 3.75 = <u>113.75</u>'),a,'res');s.chartMark('be2',a);});
 /* max loss */
 /* 19 */ st('<b>ההפסד המרבי.</b> בחלק השטוח של הקו. מתי ה-Put לא שווה דבר? כשהמחיר 95 ומעלה. מתי ה-Call לא שווה דבר? כשהמחיר 110 ומטה.',['E5','החלק השטוח'],
   (s,a)=>{s.hl('E5:E6','r');s.ml(1,a);s.ml(2,a);s.sel('E5');});
 /* 20 */ st(`<b>שני התנאים יחד:</b> ${M('95 ≤ St ≤ 110')}. בטווח הזה לא כדאי לממש אף אחת מהאופציות, ומפסידים את כל הפרמיות.`,null,
   (s,a)=>{s.ml(3,a);});
 /* 21 */ st(`<b>ההפסד המרבי: 7.5.</b> ${M('3.5 + 2 × 2 = 7.5')}: פרמיית ה-Put, ועוד שתי פרמיות של Call.`,null,
   (s,a)=>{s.ml(4,a);s.chartMark('ml',a);});
 /* 22 */ st('<b>בדיקה.</b> 87.5 נמצא בין 80 ל-90, ו-113.75 בין 110 ל-120: בדיוק במקומות שבהם הטבלה החליפה סימן. אלה אותן תשובות כמו בשקף, בדרך אחרת: שיפועים.',null,
   (s,a)=>{s.done(a);});
 return S;}

function play(slide){
 const old=slide.querySelector('.xsv');if(old)old.remove();
 const stg=slide.closest('.stage');if(stg)stg.scrollLeft=0;
 const ov=document.createElement('div');ov.className='xsv';window.__xsCur=ov;
 ov.innerHTML=`<div class="xs-h"><b>🎬 הגישה מהמפגש: פתרון באקסל ריק, עם שיפועים</b><span class="xs-dots"></span><button data-a="x">סגירה ✕</button></div>
 <div class="xs-w"><div class="xs-bar"><span class="xs-nb">A1</span><span class="xs-fx">fx</span><span class="xs-f" dir="ltr"></span></div><div class="xs-g"></div></div>
 <div class="xs-c"><div class="xs-t"></div><div class="xs-b"><button data-a="prev">▶ הקודם</button><button data-a="play" class="go">▶ הפעלה</button><button data-a="next">הבא ◀</button><button data-a="again">↻ מההתחלה</button></div></div>`;
 slide.appendChild(ov);
 const g=ov.querySelector('.xs-g'),T=ov.querySelector('.xs-t'),dots=ov.querySelector('.xs-dots'),nb=ov.querySelector('.xs-nb'),fx=ov.querySelector('.xs-f');
 const S=steps();dots.innerHTML=S.map(()=>'<i></i>').join('');
 let k=0,timer=null,auto=false,later=[];
 const L=(fn,ms)=>{const id=setTimeout(fn,ms);later.push(id);};
 function grid(){
  let h='';const tw=colX(COLS.length);
  h+=`<div class="xs-ch" style="width:${tw}px">`+COLS.map((c,i)=>`<span style="right:${colX(i)}px;width:${W[i]}px">${c}</span>`).join('')+'</div>';
  for(let r=1;r<=NR;r++){h+=`<span class="xs-rh" style="top:${CH+(r-1)*RH}px;height:${RH}px">${r}</span>`;
   COLS.forEach((c,i)=>{h+=`<div class="xs-cell" data-a="${c}${r}" style="right:${colX(i)}px;width:${W[i]}px;top:${CH+(r-1)*RH}px;height:${RH}px"></div>`;});}
  g.innerHTML=h+'<div class="xs-ov"></div>';g.style.width=colX(COLS.length)+'px';
 }
 const cell=a=>g.querySelector(`.xs-cell[data-a="${a}"]`),ovl=()=>g.querySelector('.xs-ov');
 const F={};
 const api={
  set(a,v,o){o=o||{};const c=cell(a);const put=()=>{c.textContent=typeof v==='number'?nf(v):v;c.className='xs-cell'+(o.cls?' '+o.cls:'')+(typeof v==='number'?' num':'')+(o.d!=null?' pop':'');};F[a]=o.f||(typeof v==='number'?String(v):v);if(o.d)L(put,o.d);else put();},
  sel(a){g.querySelectorAll('.xs-cell.sel').forEach(x=>x.classList.remove('sel'));const c=cell(a);if(c)c.classList.add('sel');nb.textContent=a;fx.textContent=F[a]||'';},
  drag(a,b,an){const r0=ri(a),r1=ri(b),c=ci(a),bx=box(r0,c,r0,c);const h=document.createElement('div');h.className='xs-fh';h.style.right=bx.right+'px';h.style.top=(bx.top+bx.height-5)+'px';ovl().appendChild(h);
   if(an){h.style.transition=`top ${0.13*(r1-r0)+0.2}s linear`;L(()=>{h.style.top=(CH+r1*RH-5)+'px';},380);L(()=>h.remove(),400+(r1-r0)*140+500);}else h.remove();},
  hl(rg,col){const [a,b]=rg.split(':');for(let r=ri(a);r<=ri(b);r++)cell(a[0]+r).classList.add('hl-'+col);},
  br(rg,lab,col,an){const [a,b]=rg.split(':');const bx=box(ri(a),ci(a),ri(b),ci(a)),rs=ci(a)===1;const d=document.createElement('div');d.className='xs-br'+(rs?' rs':'')+(an?' in':'');d.style.cssText=`right:${rs?bx.right+2:bx.right+bx.width-14}px;top:${bx.top+3}px;height:${bx.height-6}px;border-color:${col}`;
   d.innerHTML=`<em style="color:${col}">${lab}</em>`;ovl().appendChild(d);},
  panel(n,an){const c0=n===1?6:9,bx=box(1,c0,7,c0+2);const d=document.createElement('div');d.className='xs-p'+(an?' in':'');d.dataset.p=n;
   d.style.cssText=`right:${bx.right+4}px;top:${bx.top+3}px;width:${bx.width-8}px;height:${bx.height-6}px`;
   d.innerHTML=`<div class="xs-ph ${n===1?'y':'g'}">${n===1?'נקודת איזון תחתונה: בין 80 ל-90':'נקודת איזון עליונה: בין 110 ל-120'}</div><div class="xs-pl"></div>`;ovl().appendChild(d);},
  line(n,i,lab,html,an,cls){const p=ovl().querySelector(`.xs-p[data-p="${n}"] .xs-pl`);const d=document.createElement('div');d.className='xs-li'+(an?' in':'')+(cls?' '+cls:'');d.dataset.i=i;
   d.innerHTML=`<span class="xs-ll">${lab}</span><span class="xs-lv">${html}</span>`;p.appendChild(d);g.querySelectorAll('.xs-cell.sel').forEach(x=>x.classList.remove('sel'));nb.textContent=(n===1?'G':'J')+(i+1);fx.textContent=lab;},
  link(n,an){const p=ovl().querySelector(`.xs-p[data-p="${n}"]`);const a1=p.querySelector('.xs-li[data-i="1"]'),a2=p.querySelector('.xs-li[data-i="2"]'),a3=p.querySelector('.xs-li[data-i="3"]');
   [a1,a2,a3].forEach(x=>x&&x.classList.add('lk'));if(!an)return;
   L(()=>{[a1,a2].forEach(x=>x.classList.add('pulse'));},150);},
  chart(an){const bx=box(8,6,NR,11);const d=document.createElement('div');d.className='xs-chw'+(an?' in':'');d.style.cssText=`right:${bx.right+4}px;top:${bx.top+4}px;width:${bx.width-8}px;height:${bx.height-8}px`;
   const w=bx.width-8,h=bx.height-8,ml=44,mr=16,mt=30,mb=30,x=v=>ml+(v-70)/60*(w-ml-mr),y=v=>mt+(40-v)/50*(h-mt-mb);
   let s=`<svg class="xs-svg" viewBox="0 0 ${w} ${h}" width="${w}" height="${h}" dir="ltr"><text x="${w/2}" y="20" text-anchor="middle" class="ct">Total P&amp;L</text>`;
   for(let v=-10;v<=40;v+=10)s+=`<line x1="${ml}" x2="${w-mr}" y1="${y(v)}" y2="${y(v)}" class="${v===0?'z':'gl'}"/><text x="${ml-8}" y="${y(v)+4}" text-anchor="end" class="tk">${v<0?'−'+(-v):v}</text>`;
   R.forEach(v=>{s+=`<text x="${x(v)}" y="${h-10}" text-anchor="middle" class="tk">${v}</text>`;});
   s+=`<g class="mk"></g><polyline class="ln${an?' draw':''}" points="${R.map((v,i)=>x(v)+','+y(TOT[i])).join(' ')}"/>`+R.map((v,i)=>`<circle cx="${x(v)}" cy="${y(TOT[i])}" r="3.5" class="dt"/>`).join('')+'</svg>';
   d.innerHTML=s;d._x=x;d._y=y;d._h=h;ovl().appendChild(d);},
  chartMark(kind,an){const d=ovl().querySelector('.xs-chw');if(!d)return;const x=d._x,y=d._y,mk=d.querySelector('.mk');let s='';
   if(kind==='band1')s=`<rect x="${x(80)}" y="20" width="${x(90)-x(80)}" height="${d._h-46}" class="bd y"/>`;
   if(kind==='band2')s=`<rect x="${x(110)}" y="20" width="${x(120)-x(110)}" height="${d._h-46}" class="bd g"/>`;
   if(kind==='be1')s=`<circle cx="${x(87.5)}" cy="${y(0)}" r="7" class="be"/><g class="lb"><rect x="${x(87.5)-46}" y="${y(0)-38}" width="92" height="22" rx="5"/><text x="${x(87.5)}" y="${y(0)-22}" text-anchor="middle">איזון: 87.5</text></g>`;
   if(kind==='be2')s=`<circle cx="${x(113.75)}" cy="${y(0)}" r="7" class="be"/><g class="lb"><rect x="${x(113.75)-52}" y="${y(0)-38}" width="104" height="22" rx="5"/><text x="${x(113.75)}" y="${y(0)-22}" text-anchor="middle">איזון: 113.75</text></g>`;
   if(kind==='ml')s=`<line x1="${x(95)}" x2="${x(110)}" y1="${y(-7.5)}" y2="${y(-7.5)}" class="mlx"/><g class="lb r"><rect x="${x(102.5)-62}" y="${y(-7.5)+8}" width="124" height="22" rx="5"/><text x="${x(102.5)}" y="${y(-7.5)+24}" text-anchor="middle">הפסד מרבי: 7.5</text></g>`;
   const gg=document.createElementNS('http://www.w3.org/2000/svg','g');gg.innerHTML=s;if(an)gg.setAttribute('class','pop');mk.appendChild(gg);},
  ml(i,an){let p=ovl().querySelector('.xs-ml');if(!p){const bx=box(10,1,NR,5);p=document.createElement('div');p.className='xs-ml';p.style.cssText=`right:${bx.right+4}px;top:${bx.top+4}px;width:${bx.width-8}px;height:${bx.height-8}px`;p.innerHTML='<div class="xs-mh">ההפסד המרבי מתקיים כאשר:</div>';ovl().appendChild(p);}
   const L1={1:`<span>Put 95 לא שווה דבר כאשר</span>${M('St ≥ 95')}`,2:`<span>Call 110 לא שווה דבר כאשר</span>${M('St ≤ 110')}`,3:`<span>שני התנאים יחד: אין מימוש</span>${M('95 ≤ St ≤ 110')}`,4:`<span>מפסידים את כל הפרמיות</span>${M('3.5 + 2 × 2 = <u>7.5</u>')}`}[i];
   const d=document.createElement('div');d.className='xs-mi'+(an?' in':'')+(i===4?' res':'');d.innerHTML=L1;p.appendChild(d);},
  done(an){ovl().querySelectorAll('.xs-li.res,.xs-mi.res').forEach(x=>x.classList.add('fin'));ovl().querySelectorAll('.xs-chw .be').forEach(x=>x.classList.add('fin'));}
 };
 function bubble(b,an){if(!b)return;const [a,t]=b;const bx=box(ri(a),ci(a),ri(a),ci(a)),side=ri(a)>1;const d=document.createElement('div');d.className='xs-bub'+(side?' sd':'')+(an?' in':'');
  if(side){d.style.right=(bx.right+bx.width+10)+'px';d.style.top=(bx.top+2)+'px';}else{d.style.right=(bx.right+bx.width/2-22)+'px';d.style.top=(bx.top+bx.height+7)+'px';}d.textContent=t;if(!/[\u0590-\u05FF]/.test(t))d.dir='ltr';ovl().appendChild(d);}
 function show(n){later.forEach(clearTimeout);later=[];k=Math.max(0,Math.min(S.length-1,n));grid();Object.keys(F).forEach(x=>delete F[x]);
  for(let i=0;i<k;i++)S[i].f(api,false);S[k].f(api,true);bubble(S[k].b,true);T.innerHTML=S[k].t;
  dots.querySelectorAll('i').forEach((d,i)=>d.className=i<k?'done':(i===k?'on':''));
  ov.querySelector('[data-a="prev"]').disabled=k===0;ov.querySelector('[data-a="next"]').disabled=k===S.length-1;}
 function setAuto(on){auto=on;clearInterval(timer);ov.querySelector('[data-a="play"]').textContent=on?'⏸ השהיה':'▶ הפעלה';
  if(on)timer=setInterval(()=>{if(k>=S.length-1){setAuto(false);return;}show(k+1);},5200);}
 function close(){later.forEach(clearTimeout);clearInterval(timer);window.removeEventListener('keydown',key,true);ov.remove();}
 function key(e){if(e.key==='ArrowLeft'||e.key==='PageDown'||e.key===' '){show(k+1);}else if(e.key==='ArrowRight'||e.key==='PageUp'){show(k-1);}else if(e.key==='Escape'){close();}else return;e.preventDefault();e.stopImmediatePropagation();}
 window.addEventListener('keydown',key,true);
 ov.addEventListener('click',e=>{e.stopPropagation();const b=e.target.closest('[data-a]');if(!b)return;const a=b.dataset.a;
  if(a==='x')close();else if(a==='next'){setAuto(false);show(k+1);}else if(a==='prev'){setAuto(false);show(k-1);}else if(a==='again'){show(0);setAuto(true);}else if(a==='play')setAuto(!auto);});
 dots.addEventListener('click',e=>{const i=[...dots.children].indexOf(e.target);if(i>=0){setAuto(false);show(i);}});
 show(0);
 ov.__xs={show,close,get k(){return k;},n:S.length};
 return ov;}
window.__xsPlay=play;
function mount(){const sl=document.getElementById('x4');if(!sl||sl.querySelector('.xs-go'))return;
 const b=document.createElement('button');b.className='xs-go';b.innerHTML='🎬 <span>אם אתם רוצים לראות את הגישה שהוצגה במפגש לפתרון באקסל הריק, לחצו כאן</span>';
 b.addEventListener('click',e=>{e.stopPropagation();play(sl);});sl.appendChild(b);}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',mount);else mount();
})();
