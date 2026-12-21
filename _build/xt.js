/* chart parts with data-tip: a click opens a floating explanation next to the part, and does not advance the slide */
(function(){
const tip=document.createElement('div');tip.className='xtip';tip.hidden=true;document.body.appendChild(tip);
document.querySelectorAll('svg.zsvg').forEach(v=>{if(v.querySelector('[data-tip]')&&!v.nextElementSibling?.classList.contains('xthint')){const d=document.createElement('div');d.className='xthint';d.textContent='👆 לחצו על קו או על נקודה בגרף להסבר';v.after(d);}});
const hide=()=>{tip.hidden=true;document.querySelectorAll('.tp.on').forEach(e=>e.classList.remove('on'));};
document.addEventListener('click',e=>{
 const t=e.target.closest&&e.target.closest('svg.zsvg [data-tip]');
 if(t){e.stopPropagation();e.preventDefault();const was=t.classList.contains('on');hide();if(was)return;
  t.classList.add('on');tip.innerHTML='<b>'+(t.closest('svg').closest('.card')&&'')+'</b>'+t.getAttribute('data-tip').replace(/</g,'&lt;');tip.hidden=false;
  const r=t.getBoundingClientRect(),W=window.innerWidth,H=window.innerHeight;tip.style.maxWidth='360px';
  let x=r.left+r.width/2-tip.offsetWidth/2,y=r.top-tip.offsetHeight-12;if(y<8)y=r.bottom+12;x=Math.max(8,Math.min(W-tip.offsetWidth-8,x));if(y+tip.offsetHeight>H-8)y=Math.max(8,H-tip.offsetHeight-8);
  tip.style.left=x+'px';tip.style.top=y+'px';return;}
 if(!tip.hidden&&!e.target.closest('.xtip')){hide();}
 if(e.target.closest&&e.target.closest('.xtip')){e.stopPropagation();}
},true);
document.addEventListener('keydown',e=>{if(e.key==='Escape')hide();});
window.addEventListener('hashchange',hide);
document.addEventListener('step',hide,true);
/* the 'step by step' button keeps working after the first click: while the guided panel is open it advances one step */
document.addEventListener('click',e=>{const P=e.composedPath?e.composedPath():[];const b=P.find(x=>x.matches&&x.matches('button[data-x="steps"]'));if(!b)return;
 const root=b.getRootNode();const n=root.querySelector&&root.querySelector('.xl-stp:not([hidden]) button[data-s="next"]');
 if(n){e.stopPropagation();e.preventDefault();n.click();}},true);
})();
