/* Riff: the sixteen-step bassline that draws every groove of neon. What you hear (sound.js) and what you see are the same sixteen steps.
   Riff.mount(el,{colors,height,step,tube,clips,bead,vertical}) cuts a run of it into `el` and walks a light along it on the beat.
   It returns {el, colors(list), run(opts), redraw(), destroy()}. Riff.run({ms,color}) sends one bright light along every run on screen. */
const Riff=(()=>{const STEPS=[0,0,2,2,1,3,3,0,0,1,1,4,2,2,1,0],BPM=96,BAR=240000/BPM,SWING=.14;   // SWING: how late every second sixteenth falls, in steps
// one line of the riff as an SVG path with concentric rounded corners. sw step width, lh level height, r0 corner, off sideways offset, y0 baseline
function path(levels,sw,lh,r0,off=0,x0=0,y0=0){const v=[[x0,levels[0]*lh]];for(let i=1;i<levels.length;i++)if(levels[i]!=levels[i-1])v.push([x0+i*sw,levels[i-1]*lh],[x0+i*sw,levels[i]*lh]);v.push([x0+levels.length*sw,levels.at(-1)*lh]);
 const S=Math.sign,f=n=>n.toFixed(1);let d=`M${f(v[0][0])} ${f(y0-v[0][1]-off)}`;for(let i=1;i<v.length-1;i++){const[a,b,c]=[v[i-1],v[i],v[i+1]],d1=[S(b[0]-a[0]),S(b[1]-a[1])],d2=[S(c[0]-b[0]),S(c[1]-b[1])],n1=[-d1[1],d1[0]],n2=[-d2[1],d2[0]],t=d1[0]*d2[1]-d1[1]*d2[0],q=[b[0]+(n1[0]+n2[0])*off,b[1]+(n1[1]+n2[1])*off],jog=Math.max(Math.abs(a[1]-b[1]),Math.abs(b[1]-c[1])),rj=Math.min(r0,jog/2),r=Math.min(Math.max(rj-off*t,.1),jog-.1);
  d+=`L${f(q[0]-d1[0]*r)} ${f(y0-(q[1]-d1[1]*r))}Q${f(q[0])} ${f(y0-q[1])} ${f(q[0]+d2[0]*r)} ${f(y0-(q[1]+d2[1]*r))}`}
 return d+`L${f(v.at(-1)[0])} ${f(y0-v.at(-1)[1]-off)}`}

const HOUSE=['#ff5a1f','#ff5a1f','#c6f21b'],calm=matchMedia('(prefers-reduced-motion:reduce)').matches,all=new Set();let uid=0,wired=false,anchor=0;   // anchor: page time of the last bar line heard
const clamp=(v,a,b)=>Math.max(a,Math.min(b,v)),now=()=>document.timeline?.currentTime??performance.now();
// when the light passes each step: swung like the band, with a little push into every note
const KEYS=STEPS.concat(0).map((_,i)=>({at:(i+(i%2?SWING:0))/16,x:i/16}));
const walk=(px,dir)=>KEYS.map(k=>({offset:Math.min(1,k.at),transform:`translate3d(${(dir*(k.x-1)*px).toFixed(2)}px,0,0)`,easing:'cubic-bezier(.35,.35,.45,.9)'}));
const see=typeof IntersectionObserver=='function'?new IntersectionObserver(es=>es.forEach(e=>{const m=e.target._riff;if(m){m.seen=e.isIntersecting;m.pace()}})):null;
const fit=typeof ResizeObserver=='function'?new ResizeObserver(es=>es.forEach(e=>e.target._riff?.fit())):null;
// follow the band: when a bar starts, every light starts with it
function wire(){if(wired)return;try{Sound.on('step',s=>{if(s==0){anchor=now();all.forEach(m=>m.sync())}});wired=true}catch{}}

function mount(el,o={}){if(!el)return null;el._riff?.destroy();const id='rf'+ ++uid,root=document.createElement('div');root.className='riff'+(o.vertical?' riff-v':'');root.setAttribute('aria-hidden','true');
 if(o.height)el.style.height=typeof o.height=='number'?o.height+'px':o.height;if(getComputedStyle(el).position=='static')el.style.position='relative';el.append(root);
 let cols=o.colors||HOUSE,W=0,H=0,g=null,anims=[];
 const svg=(cls,body)=>`<svg class="${cls}" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}" fill="none" stroke-linecap="butt" stroke-linejoin="round">${body}</svg>`;
 function plan(){const n=cols.length;let cw=o.tube||clamp(H*.092,3.2,12);const want=o.step||clamp(H*.46,24,64),bars=o.bars||Math.max(1,Math.round(W/(16*want))),sw=W/(16*bars);
  let gap=cw*1.46;const room=sw*.94;if((n-1)*gap+cw>room){const k=room/((n-1)*gap+cw);cw*=k;gap*=k}
  const pad=cw*.5+Math.max(2,cw*.55),full=(H-2*pad-(n-1)*gap)/4,lh=clamp(full,1,sw*.72),base=H-pad-(full-lh)*2,lv=[];for(let i=0;i<bars;i++)lv.push(...STEPS);
  const d=cols.map((_,k)=>path(lv,sw,lh,Math.min(sw*.42,lh*.62+2),(((n-1)/2)-k)*gap,0,base-(n-1)/2*gap));return{n,cw,gap,bars,sw,base,d,bar:sw*16}}
 const each=f=>g.d.map((d,k)=>f(d,cols[k],k)).join(''),ln=(d,c,w,op=1,x='')=>`<path d="${d}" style="stroke:${c}" stroke-width="${w.toFixed(2)}" stroke-opacity="${op}"${x}/>`;
 function draw(){g=plan();const{cw,n,gap,bars,sw,base}=g,blur=(i,s)=>`<filter id="${id+i}" x="-5%" y="-60%" width="110%" height="220%"><feGaussianBlur stdDeviation="${s.toFixed(2)}"/></filter>`;
  // small brass clips hold the glass where the line rests: every bar line, and halfway where the bass comes home
  const clip=o.clips===false||cw<4?'':Array.from({length:bars*2+1},(_,i)=>each((d,c,k)=>{const w=cw*.62,y=base-(n-1)*gap+k*gap,x=i*8*sw;return `<rect x="${(x-w/2).toFixed(1)}" y="${(y-cw*.44).toFixed(1)}" width="${w.toFixed(1)}" height="${(cw*.88).toFixed(1)}" rx="${(cw*.12).toFixed(1)}" fill="url(#${id}b)" stroke="#0a0408" stroke-width=".8"/>`})).join('');
  const cut=each(d=>ln(d,'#ffe9c6',cw+1.6,.3,' transform="translate(0 .9)"')+ln(d,'#000',cw+1.6,.55,' transform="translate(0 -.8)"'))+each(d=>ln(d,'#050205',cw));   // the lip catches the lamps, the cut does not
  const tube=`<defs>${blur('s',cw*.85)}</defs><g filter="url(#${id}s)">${each((d,c)=>ln(d,c,cw*1.1,.34))}</g>`+each((d,c)=>ln(d,'#050205',cw*.98,.5)+ln(d,c,cw*.86,.3)+ln(d,c,cw*.26,.42,` transform="translate(0 ${(cw*.3).toFixed(2)})"`)+ln(d,c,cw*.42)+ln(d,'#fff',Math.max(cw*.12,.7),.62,` transform="translate(0 ${(-cw*.05).toFixed(2)})"`));
  const lit=`<defs>${blur('l',cw*.8)}</defs><g filter="url(#${id}l)">${each((d,c)=>ln(d,c,cw*1.5,.95))}</g>`+each((d,c)=>ln(d,c,cw*.9,.6)+ln(d,c,cw*.5)+ln(d,'#fff',cw*.34,.94));
  root.innerHTML=`<div class="riff-in" style="width:${W}px;height:${H}px">${svg('riff-cut',cut)}${svg('riff-tube',tube)}<div class="riff-win" style="left:${-g.bar}px;width:${W+g.bar*2}px;-webkit-mask-size:${g.bar}px 100%;mask-size:${g.bar}px 100%"><div class="riff-lit" style="left:${g.bar}px">${svg('riff-hot',lit)}</div></div>${clip?svg('riff-clip',`<defs><linearGradient id="${id}b" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#7a4a1f"/><stop offset=".3" stop-color="#fff0cf"/><stop offset=".6" stop-color="#d79f5a"/><stop offset="1" stop-color="#5a3010"/></linearGradient></defs>${clip}`):''}</div>`;
  anims.forEach(a=>a.cancel());anims=[];if(o.bead===false)root.querySelector('.riff-win').remove();
  else if(!calm&&root.animate){const w=root.querySelector('.riff-win'),l=root.querySelector('.riff-lit'),t={duration:BAR,iterations:Infinity};anims=[w.animate(walk(g.bar,1),t),l.animate(walk(g.bar,-1),t)];m.pace()}}
 const m={el:root,seen:true,
  fit(){const b=el.getBoundingClientRect(),cw=el.clientWidth||b.width,ch=el.clientHeight||b.height,w=Math.round(o.vertical?ch:cw),h=Math.round(o.vertical?cw:ch);if(w<8||h<6||(w==W&&h==H))return;W=w;H=h;draw()},
  sync(){if(!anims.length)return;const at=((now()-anchor)%BAR+BAR)%BAR,cur=(anims[0].currentTime||0)%BAR,off=Math.abs(cur-at);if(off<24||BAR-off<24)return;anims.forEach(a=>{try{a.currentTime=at}catch{}})},
  pace(){const go=m.seen&&!document.hidden;anims.forEach(a=>{try{go?a.play():a.pause()}catch{}});if(go)m.sync()},
  colors(c){if(!c||String(c)==String(cols))return;cols=c;if(W)draw()},redraw(){W=H=0;m.fit()},
  // one bright light from end to end, once
  run({ms=900,color,delay=0}={}){if(calm||!W||!m.seen||!root.animate)return;const w=document.createElement('div'),span=Math.min(W*.7,Math.max(150,W*.38)),keep=cols;w.className='riff-win riff-run';if(color)cols=cols.map(()=>color);
   const body=each((d,c)=>ln(d,c,g.cw*1.7,.55)+ln(d,c,g.cw*.7)+ln(d,'#fff',g.cw*.42,.96));cols=keep;w.style.cssText=`left:0;width:${span}px`;w.innerHTML=`<div class="riff-lit" style="left:0">${svg('riff-hot',body)}</div>`;root.firstChild?.append(w);
   const t={duration:ms,delay,fill:'both',easing:'cubic-bezier(.45,.05,.4,1)'},a=w.animate([{transform:`translate3d(${-span}px,0,0)`},{transform:`translate3d(${W}px,0,0)`}],t);w.firstChild.animate([{transform:`translate3d(${span}px,0,0)`},{transform:`translate3d(${-W}px,0,0)`}],t);a.onfinish=a.oncancel=()=>w.remove()},
  destroy(){anims.forEach(a=>a.cancel());all.delete(m);see?.unobserve(el);fit?.unobserve(el);delete el._riff;root.remove()}};
 el._riff=m;all.add(m);wire();m.fit();see?.observe(el);fit?.observe(el);return m}
document.addEventListener('visibilitychange',()=>all.forEach(m=>m.pace()));
return{STEPS,BPM,SWING,path,mount,run(o){all.forEach(m=>{try{m.run(o)}catch{}})}}})();
