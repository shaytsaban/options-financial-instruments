/* Lesson 6: "רוצים להתחיל מאקסל ריק?" on every Excel question slide.
   A screen opens with the question data at the top and an empty sheet. Each step types into the sheet, slowly:
   the data, the headers, then every formula character by character, its value, and the drag down. The logic of the step stands beside it. */
(function(){
const esc=s=>String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;');
const L=c=>c.charCodeAt(0)-65,A=(r,c)=>String.fromCharCode(65+c)+r;
const REFC=['#1f5fd6','#d4242b','#7a3fb5','#0b7a70','#c27400','#2a8f3a'];
function evalAll(cfg){const v={};const raw=Object.assign({},cfg.data,cfg.solution);
 const get=a=>{if(a in v)return v[a];const x=raw[a];if(x==null||x==='')return v[a]=0;if(typeof x==='string'&&x[0]==='='){v[a]=NaN;
   const js=x.slice(1).replace(/MAX\(/g,'Math.max(').replace(/MIN\(/g,'Math.min(').replace(/ABS\(/g,'Math.abs(').replace(/\$?([A-Z])\$?(\d+)/g,(m,c,r)=>`get("${c}${r}")`);
   try{v[a]=Function('get','return ('+js+')')(get);}catch(e){v[a]=NaN;}return v[a];}
  const n=parseFloat(String(x).replace(/,/g,''));return v[a]=(isNaN(n)||!/^[-−]?[\d.,]+%?$/.test(String(x).trim()))?x:(String(x).trim().endsWith('%')?n/100:n);};
 Object.keys(raw).forEach(get);return v;}
function fmt(cfg,a,x){if(typeof x!=='number')return esc(x);const f=(cfg.fmt||{})[a];
 if(f==='pct2')return (x*100).toFixed(2)+'%';if(f==='pct1')return (x*100).toFixed(1)+'%';
 let d=f==='num1'?1:f==='num2'?2:f==='com0'?0:(Math.abs(x-Math.round(x))<1e-9?0:(Math.abs(x*10-Math.round(x*10))<1e-9?1:2));
 const s=Math.abs(x).toLocaleString('en-US',{minimumFractionDigits:f==='com0'?0:(f?d:0),maximumFractionDigits:d});return (x<0?'−':'')+s;}
function open(slide,box){const cfg=JSON.parse(box.dataset.cfg);const V=evalAll(cfg);const old=slide.querySelector('.xev');if(old)old.remove();
 const stg=slide.closest('.stage');if(stg)stg.scrollLeft=0;
 const q=box.querySelector('.xe-q');const story=q?[...q.querySelectorAll('p')].map(p=>p.innerHTML):[];const reqs=q?[...q.querySelectorAll('.xq-r li')].map(li=>li.innerHTML):[];
 const opt=q&&q.querySelector('.xq-t')?q.querySelector('.xq-t').outerHTML:'';
 const R=cfg.rows,C=cfg.cols,W=(cfg.widths||[]).slice(0,C);while(W.length<C)W.push(80);
 const sol=cfg.solution||{},data=cfg.data||{},heads=cfg.headRows||[];
 const typed={};(cfg.steps||[]).forEach(s=>{if(s.formula)Object.entries(s.formula).forEach(([a,t])=>{if(!(a in sol))typed[a]=t;});});
 /* the steps: data block, table headers and first column, then the solution steps */
 const S=[];const firstTable=heads.length>1?heads[1]:R+1;
 const dataCells=Object.keys(data).filter(a=>+a.slice(1)<firstTable).sort((a,b)=>(+a.slice(1)-+b.slice(1))||(L(b)-L(a)));
 const tabCells=Object.keys(data).filter(a=>+a.slice(1)>=firstTable).sort((a,b)=>(+a.slice(1)-+b.slice(1))||(L(a)-L(b)));
 S.push({t:'<b>גיליון ריק לגמרי.</b> למעלה: הנתונים של השאלה. לפני כל נוסחה, מעתיקים לגיליון את כל מה שנתון. כל מספר בתא משלו, ליד תווית שמסבירה אותו.',cells:[]});
 if(dataCells.length)S.push({t:'<b>ריכוז המידע.</b> מקלידים את הנתונים: בטור A מה זה, ובטור B המספר. כך כל נוסחה תפנה לתא, ולא למספר.',type:dataCells});
 if(tabCells.length)S.push({t:'<b>שלד הטבלה.</b> שורת כותרות: טור לכל מה שמחשבים. ובטור הראשון, הערכים שהשאלה נותנת.',type:tabCells});
 (cfg.steps||[]).forEach(st=>{if(st.ch){if(st.ch==='insert')S.push({t:'<b>התרשים.</b> מסמנים את הטבלה, הוספה, תרשימים מומלצים, קו. בשקף עצמו רואים את כל הדרך, כולל מחיקת קווים עודפים.',cells:[]});return;}
  const cells=(st.cells||[]).filter(a=>a in sol||a in typed);S.push({t:st.text,cells,items:st.items||[]});});
 S.push({t:'<b>סיימנו.</b> כל תא צהוב הוא נוסחה שמפנה לנתונים. משנים נתון למעלה, וכל התשובות מתעדכנות.',cells:[],end:1});
 const ov=document.createElement('div');ov.className='xev';
 ov.innerHTML=`<div class="xv-h"><b>📄 מתחילים מאקסל ריק</b><span class="xv-d">${S.map(()=>'<i></i>').join('')}</span><button data-a="x">סגירה ✕</button></div>
 <div class="xv-q"><div class="xv-st">${story.map(p=>`<p>${p}</p>`).join('')}</div>${opt?`<div class="xv-o">${opt}</div>`:''}${reqs.length?`<ol class="xv-r">${reqs.map(r=>`<li>${r.replace(/^<b>\(\d+\)<\/b>\s*/,'')}</li>`).join('')}</ol>`:''}</div>
 <div class="xv-b"><div class="xv-s"><div class="xv-bar"><span class="xv-nb">A1</span><i>fx</i><span class="xv-f" dir="ltr"></span></div><div class="xv-gw"><table class="xv-t"><tr><th></th>${W.map((w,c)=>`<th style="width:${w}px">${String.fromCharCode(65+c)}</th>`).join('')}</tr>
 ${Array.from({length:R},(_,r)=>`<tr><th>${r+1}</th>${W.map((w,c)=>`<td data-a="${A(r+1,c)}" class="${heads.includes(r+1)?'h':''}"></td>`).join('')}</tr>`).join('')}</table></div></div>
 <div class="xv-l"><b class="xv-lt">ההיגיון של השלב</b><div class="xv-tx"></div><div class="xv-it"></div></div></div>
 <div class="xv-c"><button data-a="p">▶ הקודם</button><button data-a="play" class="go">▶ הפעלה</button><button data-a="n">הבא ◀</button></div>`;
 slide.appendChild(ov);
 const td=a=>ov.querySelector(`td[data-a="${a}"]`),fb=ov.querySelector('.xv-f'),nb=ov.querySelector('.xv-nb'),TX=ov.querySelector('.xv-tx'),IT=ov.querySelector('.xv-it'),D=ov.querySelector('.xv-d');
 let k=0,tm=[],auto=null;const later=(f,ms)=>tm.push(setTimeout(f,ms));
 const show=(a,txt,cls)=>{const c=td(a);if(!c)return;c.innerHTML=txt;c.className=(c.className.replace(/\b(f|n|t|pop|sel)\b/g,'').trim()+' '+(cls||'')).trim();};
 const val=a=>a in sol?fmt(cfg,a,V[a]):(a in typed?esc(typed[a]):(a in data?fmt(cfg,a,V[a]!==undefined?V[a]:data[a]):''));
 function put(a,instant){if(a in sol)show(a,val(a),'f'+(instant?'':' pop'));else if(a in typed)show(a,val(a),'t'+(instant?'':' pop'));else show(a,val(a),(typeof V[a]==='number'?'n':'')+(instant?'':' pop'));}
 function sel(a,text){ov.querySelectorAll('td.sel').forEach(x=>x.classList.remove('sel'));const c=td(a);if(c)c.classList.add('sel');nb.textContent=a;fb.textContent=text||'';}
 function typeInto(a,text,t0,speed){const c=td(a);for(let i=1;i<=text.length;i++)later(()=>{sel(a,text.slice(0,i));if(c){c.innerHTML='<span class="ty">'+esc(text.slice(0,i))+'</span>';}},t0+i*speed);return t0+text.length*speed;}
 function refs(text){const out=[];(text.match(/\$?[A-Z]\$?\d+/g)||[]).forEach(m=>{const a=m.replace(/\$/g,'');if(!out.includes(a))out.push(a);});return out;}
 function play(st,instant){
  if(st.type){let t=200;st.type.forEach(a=>{const raw=String(data[a]);if(instant){put(a,1);return;}t=typeInto(a,raw,t,raw.length>14?18:32)+120;later(()=>put(a,0),t);});return;}
  if(!st.cells||!st.cells.length)return;
  const first=st.cells[0];const fx=first in sol?sol[first]:(first in typed?typed[first]:'');
  if(instant){st.cells.forEach(a=>put(a,1));return;}
  const rs=refs(fx);rs.forEach((a,i)=>{const c=td(a);if(c){c.style.outline=`2.5px solid ${REFC[i%REFC.length]}`;c.style.outlineOffset='-2px';}});
  let t=typeInto(first,fx,250,fx.length>18?55:80)+250;
  later(()=>{put(first,0);sel(first,fx);rs.forEach(a=>{const c=td(a);if(c)c.style.outline='';});},t);
  st.cells.slice(1).forEach((a,i)=>later(()=>{put(a,0);sel(a,a in sol?sol[a]:'');},t+500+i*260));
 }
 function go(n){tm.forEach(clearTimeout);tm=[];k=Math.max(0,Math.min(S.length-1,n));
  ov.querySelectorAll('td[data-a]').forEach(c=>{c.innerHTML='';c.className=c.className.includes('h')&&!c.className.includes('hd')?'h':'';c.style.outline='';});
  for(let i=0;i<k;i++)play(S[i],true);play(S[k],false);
  TX.innerHTML=S[k].t;IT.innerHTML=(S[k].items||[]).map((x,i)=>`<span style="border-color:${REFC[i%REFC.length]}"><b dir="ltr">${x[0]}</b> ${x[1]}</span>`).join('');
  if(!S[k].cells||!S[k].cells.length){if(!S[k].type)sel('A1','');}
  D.querySelectorAll('i').forEach((d,i)=>d.className=i<k?'done':(i===k?'on':''));ov.querySelector('[data-a="p"]').disabled=k===0;ov.querySelector('[data-a="n"]').disabled=k===S.length-1;}
 function setAuto(on){clearInterval(auto);auto=null;ov.querySelector('[data-a="play"]').textContent=on?'⏸ השהיה':'▶ הפעלה';if(on)auto=setInterval(()=>{if(k>=S.length-1){setAuto(false);return;}go(k+1);},6500);}
 function close(){tm.forEach(clearTimeout);setAuto(false);window.removeEventListener('keydown',key,true);ov.remove();}
 function key(e){if(e.key==='ArrowLeft'||e.key==='PageDown'||e.key===' ')go(k+1);else if(e.key==='ArrowRight'||e.key==='PageUp')go(k-1);else if(e.key==='Escape')close();else return;e.preventDefault();e.stopImmediatePropagation();}
 window.addEventListener('keydown',key,true);
 ov.addEventListener('click',e=>{e.stopPropagation();const b=e.target.closest('[data-a]');if(!b||b.tagName==='TD')return;const a=b.dataset.a;if(a==='x')close();else if(a==='n'){setAuto(false);go(k+1);}else if(a==='p'){setAuto(false);go(k-1);}else if(a==='play')setAuto(!auto);});
 D.addEventListener('click',e=>{const i=[...D.children].indexOf(e.target);if(i>=0){setAuto(false);go(i);}});
 go(0);ov.__xe={go,close,n:S.length};window.__xeCur=ov;return ov;}
function mount(){document.querySelectorAll('.slide .xlq.xe[data-cfg]').forEach(box=>{const sl=box.closest('.slide');if(sl.querySelector('.xe-empty'))return;
 const b=document.createElement('button');b.className='xe-empty';b.innerHTML='📄 רוצים להתחיל מאקסל ריק? בבקשה לחצו כאן';b.addEventListener('click',e=>{e.stopPropagation();open(sl,box);});sl.appendChild(b);});}
window.__xeOpen=open;
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',mount);else mount();
})();
