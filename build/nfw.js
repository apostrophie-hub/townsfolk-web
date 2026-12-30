{const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
/* big words are measured with the visitor's own text size, so they never leave the screen */
const F=()=>{const h=$('.open h1'),ph=matchMedia('(max-width:700px)').matches;h.style.fontSize='';h.style.whiteSpace='nowrap';$$('.open h1 span').forEach(s=>s.style.fontSize='');const cs=getComputedStyle(h),w=h.clientWidth-parseFloat(cs.paddingLeft)*2;
if(ph)$$('.open h1 span').forEach(s=>{s.style.display='inline-block';const k=w/s.getBoundingClientRect().width;s.style.fontSize=k.toFixed(4)+'em';const r=s.getBoundingClientRect().width;s.style.fontSize=(k*w/r*.992).toFixed(4)+'em';s.style.display=''});
else{const a=$$('.open h1 span'),r=a[2].getBoundingClientRect().right-a[0].getBoundingClientRect().left;h.style.fontSize=(parseFloat(cs.fontSize)*w/r*.992)+'px';const q=a[2].getBoundingClientRect().right-a[0].getBoundingClientRect().left;if(q>w)h.style.fontSize=(parseFloat(h.style.fontSize)*w/q*.992)+'px'}h.style.whiteSpace=''};
F();document.fonts&&document.fonts.ready.then(F);let W0=innerWidth;addEventListener('resize',()=>{if(innerWidth!==W0){W0=innerWidth;F()}});
/* calendar */
const c=$('.ctl'),A=$('#area'),K=$('#kind'),n=$('.count'),no=$('.none');c.hidden=false;
const lab=()=>$$('.day li:not([hidden]) .t').forEach(t=>{const s=t.querySelector('span');s.classList.remove('back');const l=parseFloat(t.style.getPropertyValue('--l'))/100*t.clientWidth;if(l+s.offsetWidth>t.clientWidth)s.classList.add('back')});
const show=()=>{const d=c.querySelector('[name=day]:checked').value;let k=0;$$('.day').forEach(s=>{let m=0;const on=d==='all'||s.id==='d-'+d;s.querySelectorAll('li').forEach(li=>{const ok=on&&(!A.value||li.dataset.a.includes(A.value)||li.dataset.a==='All over the city')&&(!K.value||li.dataset.k===K.value);li.hidden=!ok;if(ok){li.style.setProperty('--i',m++);k++}});s.hidden=!m;s.querySelector('h3').classList.toggle('vh',d!=='all');s.classList.remove('go');void s.offsetWidth;s.classList.add('go')});
const h=d==='all'?'the whole week':$('#dh-'+d).textContent;n.textContent=(k===1?'1 listing':k+' listings')+' for '+h+(A.value?', '+A.value:'');no.hidden=k>0;lab()};
c.onchange=show;show();addEventListener('resize',lab);document.fonts&&document.fonts.ready.then(lab);
/* chairs */
const y=$('.yrs'),o=$('.over');y.hidden=false;y.onclick=e=>{const b=e.target.closest('button');if(!b)return;y.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x===b));$('.num').textContent=b.dataset.n;$('.yr').textContent=b.dataset.y;o.classList.toggle('more',b.dataset.y==='2013')};
}
