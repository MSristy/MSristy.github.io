{
const $=id=>document.getElementById(id),root=document.documentElement;
const still=matchMedia('(prefers-reduced-motion: reduce)').matches;

/* loader: counts 0 to 100, then slides away */
if(!still){const t0=performance.now(),D=1500;const step=t=>{const p=Math.min(1,(t-t0)/D);$('cnt').textContent=Math.round(100*(1-(1-p)**3));if(p<1)requestAnimationFrame(step);else setTimeout(()=>{$('ld').classList.add('out');setTimeout(()=>$('ld').remove(),1100)},250)};requestAnimationFrame(step)}

/* light / dark toggle, white by default */
$('mode').addEventListener('click',()=>{const d=root.classList.toggle('dark');try{localStorage.setItem('ms-theme',d?'dark':'light')}catch(e){}});

/* full-screen menu */
const setMenu=o=>{document.body.classList.toggle('open',o);$('burg').setAttribute('aria-expanded',o)};
$('burg').addEventListener('click',()=>setMenu(!document.body.classList.contains('open')));
$('mnav').addEventListener('click',e=>{if(e.target.closest('a'))setMenu(false)});

/* floating pill shows the section in view */
const worlds=[...document.querySelectorAll('.world')];
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){$('pn').textContent=e.target.dataset.n;$('pt').style.setProperty('--t',getComputedStyle(e.target).getPropertyValue('--t'))}}),{rootMargin:'-45% 0px -45% 0px'});
worlds.forEach(w=>io.observe(w));

/* floating shapes follow the pointer */
const bits=[...document.querySelectorAll('.bit')];
$('home').addEventListener('pointermove',e=>{const x=e.clientX/innerWidth-.5,y=e.clientY/innerHeight-.5;bits.forEach((b,i)=>{const k=(i+1)*14;b.style.transform=`translate(${x*k}px,${y*k}px)${i==2?' rotate(30deg)':''}`})});

/* paper filter and slider */
$('fil').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const k=b.dataset.k;
 $('fil').querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x===b));
 document.querySelectorAll('.pub').forEach(p=>p.classList.toggle('hide',k!=='all'&&!p.dataset.a.split(' ').includes(k)));});


/* photo lightbox for achievements */
let set=[],at=0;
const show=()=>{const im=set[at];$('lbi').src=im.src;$('lbi').alt=im.alt;$('lbc').textContent=im.alt+(set.length>1?`  (${at+1}/${set.length})`:'')};
document.querySelectorAll('.stack3').forEach(b=>b.addEventListener('click',()=>{set=[...b.querySelectorAll('img')].reverse();at=0;show();$('lb').classList.add('on');$('lbx').focus()}));
const close=()=>$('lb').classList.remove('on');
$('lbx').addEventListener('click',close);
$('lbp').addEventListener('click',()=>{at=(at-1+set.length)%set.length;show()});
$('lbn').addEventListener('click',()=>{at=(at+1)%set.length;show()});
$('lb').addEventListener('click',e=>{if(e.target===$('lb'))close()});
addEventListener('keydown',e=>{if(e.key==='Escape'){close();setMenu(false)}if($('lb').classList.contains('on')){if(e.key==='ArrowRight')$('lbn').click();if(e.key==='ArrowLeft')$('lbp').click()}});
}
{
/* live Dhaka clock, height unit toggle, flower colours */
const t=document.getElementById('dhaka-time');
const tick=()=>{try{t.textContent=new Intl.DateTimeFormat('en-US',{timeZone:'Asia/Dhaka',hour:'numeric',minute:'2-digit',weekday:'long'}).format(new Date())}catch(e){t.textContent='Asia/Dhaka time'}};
if(t){tick();setInterval(tick,30000)}
const h=document.getElementById('hbtn');
if(h)h.addEventListener('click',()=>{const cm=h.dataset.cm+' cm';h.textContent=h.textContent===cm?h.dataset.ft:cm});
const g=document.getElementById('garden'),cols=['#ff9fc4','#ffb36b','#c89bff','#ff6b6b','#ffe066','#8fd3ff'];let ci=0;
if(g)g.querySelector('.flower').addEventListener('click',()=>{ci=(ci+1)%cols.length;g.style.setProperty('--petal',cols[ci])});
}
{
/* highlight the current section in the top nav */
const links=[...document.querySelectorAll('#topnav a')];
const spy=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting)links.forEach(a=>a.classList.toggle('on',a.getAttribute('href')==='#'+e.target.id))}),{rootMargin:'-40% 0px -55% 0px'});
document.querySelectorAll('.world').forEach(w=>spy.observe(w));
}
