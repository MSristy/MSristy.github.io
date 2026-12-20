/* Full-page background: a soft lavender 3D neural network (thin synapses,
   glossy neuron spheres, glowing sparks). It does not follow the cursor;
   it only drifts and turns very slowly on its own. Plain 2D canvas. */
(()=>{
const cv=document.getElementById('bg3d');if(!cv)return;
const ctx=cv.getContext('2d');if(!ctx){cv.remove();return}
const root=document.documentElement;
const still=matchMedia('(prefers-reduced-motion: reduce)').matches;
let W=0,H=0,dpr=1;
function size(){dpr=Math.min(devicePixelRatio||1,2);W=innerWidth;H=innerHeight;cv.width=W*dpr;cv.height=H*dpr;ctx.setTransform(dpr,0,0,dpr,0,0)}
size();addEventListener('resize',size);

/* seeded random so the network looks the same on every visit */
let seed=7;const rnd=()=>(seed=(seed*16807)%2147483647)/2147483647;
const narrow=innerWidth<760;
const N=narrow?34:62,nodes=[];
for(let i=0;i<N;i++){
  const x=-1.25+2.5*(i+rnd()*.8)/N;
  nodes.push({x,y:(rnd()-.5)*.62+Math.sin(x*2.2)*.08,z:(rnd()-.5)*1.1,
    big:rnd()<.22,ph:rnd()*6.28,sp:.4+rnd()*.6});
}
const edges=[];
nodes.forEach((a,i)=>{nodes.map((b,j)=>[j,(a.x-b.x)**2+(a.y-b.y)**2*1.4+(a.z-b.z)**2*.5]).filter(([j])=>j>i)
  .sort((p,q)=>p[1]-q[1]).slice(0,3).forEach(([j])=>edges.push([i,j]))});
const sparks=[];for(let i=0;i<(narrow?22:46);i++)sparks.push({x:(rnd()-.5)*2.6,y:(rnd()-.5)*.9,z:(rnd()-.5)*1.2,ph:rnd()*6.28,s:.5+rnd()});
const motes=[];for(let i=0;i<30;i++)motes.push({x:rnd(),y:rnd(),ph:rnd()*6.28});

let run=true;document.addEventListener('visibilitychange',()=>{run=!document.hidden;if(run)requestAnimationFrame(frame)});
const t0=performance.now();
function frame(now){
  if(!run)return;
  const t=still?0:(now-t0)/1000,dark=root.classList.contains('dark');
  const L=dark?'150,135,255':'92,84,214',S1=dark?'#a99bff':'#8c84ec',S2=dark?'#5b4fc9':'#5d56c9';
  ctx.clearRect(0,0,W,H);
  /* slow sway around the vertical axis + gentle float */
  const ay=Math.sin(t*.06)*.32,ax=.12+Math.sin(t*.045)*.05,ca=Math.cos(ay),sa=Math.sin(ay),cb=Math.cos(ax),sb=Math.sin(ax);
  const Sx=W*(narrow?.62:.5),Sy=Math.min(H,W*.75)*.62,cx=W/2,cy=H*.5;
  const P=p=>{let x=p.x*ca-p.z*sa,z=p.x*sa+p.z*ca;const y=p.y*cb-z*sb;z=p.y*sb+z*cb;
    const k=2.4/(2.4+z);return[cx+x*Sx*k,cy+y*Sy*k+Math.sin(t*.4+p.x*2)*4,k,(1-z)/2]};
  nodes.forEach(n=>{const y0=n.y;n.y+=Math.sin(t*.3*n.sp+n.ph)*.012;[n.px,n.py,n.k,n.d]=P(n);n.y=y0});

  /* synapses */
  for(const[i,j]of edges){const a=nodes[i],b=nodes[j];
    const al=(.22+.33*Math.min(a.d,b.d))*(dark?.9:1);
    ctx.strokeStyle=`rgba(${L},${al.toFixed(3)})`;ctx.lineWidth=.6+.8*Math.min(a.k,b.k)*Math.min(a.d,b.d);
    ctx.beginPath();ctx.moveTo(a.px,a.py);ctx.lineTo(b.px,b.py);ctx.stroke()}

  /* sparks (glow points floating inside the network) */
  for(const s of sparks){const[x,y,k]=P(s);const tw=.5+.5*Math.sin(t*1.2*s.s+s.ph),r=(5+6*tw)*k;
    const g=ctx.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,`rgba(255,248,236,${(.75*tw+.2).toFixed(3)})`);g.addColorStop(.25,`rgba(255,236,214,${(.35*tw).toFixed(3)})`);g.addColorStop(1,'rgba(255,236,214,0)');
    ctx.fillStyle=g;ctx.beginPath();ctx.arc(x,y,r,0,6.283);ctx.fill()}

  /* neurons, back to front; the big ones are glossy spheres */
  [...nodes].sort((a,b)=>a.d-b.d).forEach(n=>{
    if(n.big){const r=(narrow?9:13)*n.k*(.75+.4*n.d),x=n.px,y=n.py;
      const g=ctx.createRadialGradient(x-r*.35,y-r*.4,r*.1,x,y,r);
      g.addColorStop(0,'rgba(255,255,255,.95)');g.addColorStop(.25,S1);g.addColorStop(1,S2);
      ctx.globalAlpha=.55+.45*n.d;ctx.fillStyle=g;ctx.beginPath();ctx.arc(x,y,r,0,6.283);ctx.fill();
      /* soft rim light */
      ctx.strokeStyle='rgba(255,255,255,.7)';ctx.lineWidth=1.2;ctx.beginPath();ctx.arc(x,y,r*.92,.2,1.9);ctx.stroke();
      ctx.globalAlpha=1}
    else{const r=(2+1.6*n.d)*n.k;ctx.fillStyle=`rgba(${L},${(.5+.45*n.d).toFixed(3)})`;ctx.beginPath();ctx.arc(n.px,n.py,r,0,6.283);ctx.fill()}
  });

  /* tiny dust in the air */
  for(const m of motes){const a=.25+.25*Math.sin(t*.8+m.ph);ctx.fillStyle=`rgba(255,255,255,${a.toFixed(3)})`;
    ctx.beginPath();ctx.arc(m.x*W,(m.y*H+t*4)%H,1.2,0,6.283);ctx.fill()}

  if(!still)requestAnimationFrame(frame);
}
requestAnimationFrame(frame);
})();
