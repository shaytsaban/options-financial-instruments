/* Lesson 9: the payoff lab. A slider (or a drag on the chart) moves the stock price at expiry; bars show every component and the total;
   alternatives change a strike and its premium, and the floor, the ceiling and the break-even move with them. */
(function(){
const NS='http://www.w3.org/2000/svg';
const pay=(l,S)=>l.t==='S'?l.q*(S-l.k):l.q*(Math.max(l.t==='C'?S-l.k:l.k-S,0)-l.p);
const nf=v=>{v=Math.round(v*100)/100;return v===0?'0':(v<0?'−':'')+Math.abs(v).toLocaleString('en-US');};
const sg=v=>{const t=nf(v);return v>0?'+'+t:t;};
document.querySelectorAll('.plab').forEach(b=>{
 const C=JSON.parse(b.dataset.cfg),slide=b.closest('.slide');const W=620,H=C.h||372,ml=52,mr=16,mt=16,mb=46;const [x0,x1]=C.xr,[lo,hi]=C.yr;
 let S=C.start,alt=C.alt==null?-1:C.alt,raf=0;
 const base=JSON.stringify(C.series);let cur=JSON.parse(base);
 const setAlt=(k,src)=>{const t=JSON.parse(base);if(C.alts&&k>=0)C.alts[k].set.forEach(([i,j,o])=>Object.assign(t[i].legs[j],o));return t;};
 cur=setAlt(alt);
 const X=s=>ml+(s-x0)/(x1-x0)*(W-ml-mr),Y=v=>mt+(hi-Math.max(lo,Math.min(hi,v)))/(hi-lo)*(H-mt-mb);
 const val=(se,s)=>se.legs.reduce((a,l)=>a+pay(l,s),0),tot=(ser,s)=>ser.reduce((a,x)=>a+val(x,s),0);
 const uid='pl'+Math.random().toString(36).slice(2,7);
 const knots=ser=>{const k=new Set([x0,x1]);ser.forEach(x=>x.legs.forEach(l=>{if(l.t!=='S'&&l.k>x0&&l.k<x1)k.add(l.k);}));return [...k].sort((a,b)=>a-b);};
 const line=(f,ser)=>knots(ser).map(s=>X(s).toFixed(1)+','+Y(f(s)).toFixed(1)).join(' ');
 function chart(){let g=`<defs><clipPath id="${uid}u"><rect x="${ml}" y="${mt}" width="${W-ml-mr}" height="${Y(0)-mt}"/></clipPath><clipPath id="${uid}d"><rect x="${ml}" y="${Y(0)}" width="${W-ml-mr}" height="${H-mb-Y(0)}"/></clipPath></defs>`;
  for(let v=Math.ceil(lo/C.yt)*C.yt;v<=hi;v+=C.yt)g+=`<line x1="${ml}" x2="${W-mr}" y1="${Y(v)}" y2="${Y(v)}" class="${v===0?'z0':'zg'}"/><text x="${ml-7}" y="${Y(v)+5}" text-anchor="end" class="pk">${nf(v)}</text>`;
  for(let s=x0;s<=x1;s+=C.xt)g+=`<text x="${X(s)}" y="${H-mb+23}" text-anchor="middle" class="pk">${s}</text>`;
  g+=`<text x="${(ml+W-mr)/2}" y="${H-3}" text-anchor="middle" class="pa">מחיר המניה בפקיעה</text>`;
  if(C.sum){const p=line(s=>tot(cur,s),cur),poly=`${X(x0)},${Y(0)} ${p} ${X(x1)},${Y(0)}`;
   g+=`<polygon points="${poly}" fill="#2fae66" opacity=".17" clip-path="url(#${uid}u)"/><polygon points="${poly}" fill="#e0454f" opacity=".15" clip-path="url(#${uid}d)"/>`;
   cur.forEach(x=>{g+=`<polyline points="${line(s=>val(x,s),[x])}" fill="none" stroke="${x.col}" stroke-width="3" stroke-dasharray="7 6" opacity=".85"/>`;});
   g+=`<polyline points="${p}" fill="none" stroke="#16213a" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/>`;}
  else cur.forEach(x=>{g+=`<polyline points="${line(s=>val(x,s),[x])}" fill="none" stroke="${x.col}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>`;});
  g+=`<line x1="${X(S)}" x2="${X(S)}" y1="${mt}" y2="${H-mb}" stroke="#e63946" stroke-width="2.5" stroke-dasharray="5 5"/>`;
  (C.sum?[[ '#16213a',tot(cur,S)]]:cur.map(x=>[x.col,val(x,S)])).forEach(([c,v])=>{g+=`<circle cx="${X(S)}" cy="${Y(v)}" r="9" fill="#fff" stroke="${c}" stroke-width="5"/>`;});
  g+=`<g transform="translate(${Math.max(ml+34,Math.min(W-mr-34,X(S)))} ${mt+12})"><rect x="-32" y="-14" width="64" height="27" rx="8" fill="#e63946"/><text y="6" text-anchor="middle" class="ps">${Math.round(S)}</text></g>`;
  return g;}
 const words=(l,s)=>{s=Math.round(s);const k=nf(l.k),p=nf(l.p);if(l.t==='S')return `${s} − ${k}`;const itm=l.t==='C'?s>l.k:s<l.k,d=l.t==='C'?`${s} − ${k}`:`${k} − ${s}`;
  return l.q>0?(itm?`(${d}) − ${p}`:`0 − ${p}`):(itm?`${p} − (${d})`:`${p} − 0`);};
 const mx=Math.max(Math.abs(lo),Math.abs(hi));
 const bar=(v,col)=>{const w=Math.min(50,Math.abs(v)/mx*50);return `<div class="pb"><i style="${v<0?'right':'left'}:50%;width:${w}%;background:${col}"></i></div>`;};
 function keys(){const f=s=>tot(cur,s),far=1000;let bes=[];for(let s=1;s<=far;s++){const a=f(s-1),c=f(s);if(a===0)bes.push(s-1);else if(a*c<0)bes.push(s-1+a/(a-c));}bes=[...new Set(bes.map(v=>Math.round(v*100)/100))];
  const ks=[0,far];cur.forEach(x=>x.legs.forEach(l=>ks.push(l.k)));const vs=ks.map(f),mn=Math.min(...vs),mxv=Math.max(...vs);
  const cost=cur.reduce((a,x)=>a+x.legs.reduce((q,l)=>q+(l.t==='S'?0:l.q*l.p),0),0);
  const o=[];o.push(cost>=0?['עלות נטו',nf(cost)]:['מתקבל נטו',nf(-cost)]);
  o.push(['רצפה',f(0)===mn&&f(1)>f(0)?'אין':nf(mn)]);o.push(['תקרה',f(far)>f(far-1)?'אין':nf(mxv)]);const rg=[];bes.forEach(x=>{const l=rg[rg.length-1];if(l&&x-l[1]===1)l[1]=x;else rg.push([x,x]);});/* a floor of exactly 0: a whole range breaks even */
  o.push(['נקודת איזון',rg.map(([a,z])=>a===z?nf(a):a===0?'עד '+nf(z):nf(a)+' עד '+nf(z)).join(' · ')]);
  return o.map(([a,c])=>`<span><em>${a}</em><b dir="${/[א-ת]/.test(c)?'rtl':'ltr'}">${c}</b></span>`).join('');}
 b.innerHTML=`<div class="pl-c card"><svg viewBox="0 0 ${W} ${H}" dir="ltr" class="psvg"></svg><div class="pl-r" dir="ltr" style="padding-left:${ml-9}px;padding-right:${mr-9}px"><input type="range" min="${x0}" max="${x1}" step="1" value="${S}" aria-label="מחיר המניה בפקיעה"></div>
  <div class="pl-p">${(C.presets||[]).map(([v,t])=>`<button data-v="${v}">${t}</button>`).join('')}</div></div>
  <div class="pl-s">${C.alts?`<div class="pl-a"><b>${C.altq}</b><div>${C.alts.map((a,i)=>`<button data-k="${i}">${a.t}</button>`).join('')}</div></div>`:''}<div class="pl-rows"></div>${C.sum?'<div class="pl-k"></div>':''}<div class="pl-y"></div></div>`;
 const svg=b.querySelector('svg'),rg=b.querySelector('input'),R=b.querySelector('.pl-rows'),K=b.querySelector('.pl-k'),SY=b.querySelector('.pl-y');
 function draw(){svg.innerHTML=chart();rg.value=Math.round(S);const s=Math.round(S);let h='';
  const vs=cur.map(x=>val(x,s)),best=Math.max(...vs);
  cur.forEach((x,i)=>{const v=vs[i],win=!C.sum&&Math.abs(v-best)<1e-9;h+=`<div class="pr${win?' win':''}" style="--cc:${x.col}">${x.av?`<span class="pv">${x.av}</span>`:''}<span class="pn"><strong>${x.lab}</strong>${C.sum||x.legs.length===1?`<small dir="ltr">${words(x.legs[0],s)}</small>`:(x.sub?`<small>${x.sub}</small>`:'')}</span>${bar(v,x.col)}<b class="pq" dir="ltr">${sg(v)}</b>${win?'<i class="crown">👑</i>':''}</div>`;});
  if(C.sum){const t=tot(cur,s);h+=`<div class="pr tt"><span class="pn"><strong>סך הכול</strong><small dir="ltr">${vs.map((v,i)=>i?(v<0?'− '+nf(-v):'+ '+nf(v)):nf(v)).join(' ')}</small></span>${bar(t,t<0?'#e0454f':'#2fae66')}<b class="pq" dir="ltr">${sg(t)}</b></div>`;K.innerHTML=keys();}
  R.innerHTML=h;
  b.querySelectorAll('[data-k]').forEach(e=>e.classList.toggle('on',+e.dataset.k===alt));b.querySelectorAll('[data-v]').forEach(e=>e.classList.toggle('on',+e.dataset.v===s));
  SY.innerHTML=C.alts&&alt>=0?C.alts[alt].say:(C.say||'');SY.hidden=!SY.innerHTML;}
 const tween=(f,ms)=>{cancelAnimationFrame(raf);if(document.hidden||matchMedia('(prefers-reduced-motion: reduce)').matches){f(1);draw();return;}const t0=performance.now();const go=t=>{const u=Math.min(1,(t-t0)/ms);f(1-Math.pow(1-u,3));draw();if(u<1)raf=requestAnimationFrame(go);};raf=requestAnimationFrame(go);};
 const goS=v=>{const a=S;tween(u=>{S=a+(v-a)*u;if(u===1)S=v;},420);};
 rg.addEventListener('input',()=>{cancelAnimationFrame(raf);S=+rg.value;draw();});rg.addEventListener('pointerup',()=>setTimeout(()=>rg.blur(),0));
 b.addEventListener('click',e=>{const p=e.target.closest('[data-v]'),k=e.target.closest('[data-k]');if(p)goS(+p.dataset.v);if(k){alt=+k.dataset.k;const A=JSON.parse(JSON.stringify(cur)),Z=setAlt(alt);
   tween(u=>{cur=JSON.parse(JSON.stringify(Z));if(u<1)cur.forEach((x,i)=>x.legs.forEach((l,j)=>{l.k=A[i].legs[j].k+(l.k-A[i].legs[j].k)*u;l.p=A[i].legs[j].p+(l.p-A[i].legs[j].p)*u;}));},380);}});
 let drag=false;const at=e=>{const r=svg.getBoundingClientRect();cancelAnimationFrame(raf);S=Math.max(x0,Math.min(x1,Math.round(x0+((e.clientX-r.left)/r.width*W-ml)/(W-ml-mr)*(x1-x0))));draw();};
 svg.addEventListener('pointerdown',e=>{drag=true;try{svg.setPointerCapture(e.pointerId);}catch(_){ }at(e);});svg.addEventListener('pointermove',e=>{if(drag)at(e);});['pointerup','pointercancel'].forEach(t=>svg.addEventListener(t,()=>{drag=false;}));
 b.__lab={set:v=>{S=v;draw();},alt:k=>{alt=k;cur=setAlt(k);draw();},total:()=>tot(cur,Math.round(S)),vals:()=>cur.map(x=>val(x,Math.round(S))),keys:()=>K?K.textContent:''};
 slide.addEventListener('shown',()=>{cancelAnimationFrame(raf);S=C.start;alt=C.alt==null?-1:C.alt;cur=setAlt(alt);draw();});
 draw();
});
})();
