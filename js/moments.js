/* Moments: the staged beats. API used by the game: enter(phase,ctx), bet({S,team,pos}), reveal(ctx) -> Promise, outcome(ctx). ctx: {S,pad,card,line,el}, el is the mystery card.
   Everything here is decoration on top of a game that works without it: every call out is wrapped, and every beat cleans up after the one before. */
const Moments=(()=>{
const W=()=>innerWidth,H=()=>innerHeight,rnd=(a=1,b)=>b==null?Math.random()*a:a+Math.random()*(b-a),clamp=(v,a,b)=>Math.max(a,Math.min(b,v)),lerp=(a,b,t)=>a+(b-a)*t,pick=a=>a[Math.random()*a.length|0],TAU=Math.PI*2;
const BRASS='#ffc35c',SHELL='#f6e8d3',PERSIMMON='#ff5a1f',root=document.documentElement;
const stage=(m,...a)=>{try{return Stage[m]?.(...a)}catch{}},snd=(n,o)=>{try{return Sound.play(n,o)}catch{}},scene=(n,o)=>{try{Sound.scene(n,o)}catch{}},buzz=p=>{try{navigator.vibrate?.(p)}catch{}};
const mid=r=>({x:r.left+r.width/2,y:r.top+r.height/2,w:r.width,h:r.height}),box=e=>e?.isConnected?mid(e.getBoundingClientRect()):null,onScreen=p=>p&&p.x>-40&&p.x<W()+40&&p.y>-40&&p.y<H()+40;

/* ---------- housekeeping: one beat at a time ---------- */
const timers=new Set(),props=new Set(),moves=new Set();
const later=(ms,f)=>{const t=setTimeout(()=>{timers.delete(t);try{f()}catch{}},ms);timers.add(t);return t};
const centre=e=>{try{const m=new DOMMatrix(e.style.transform||'none');return`calc(50% + ${m.e.toFixed(1)}px) calc(50% + ${m.f.toFixed(1)}px)`}catch{return'50% 50%'}};
const anim=(e,k,o)=>{if(!e?.animate)return null;try{if(e.classList?.contains('pc')&&k.some(f=>f.scale||f.rotate)){const c=centre(e);k=k.map(f=>({transformOrigin:c,...f}))}const a=e.animate(k,o);moves.add(a);const off=()=>moves.delete(a);a.addEventListener('finish',()=>{if(o.fill!='forwards'&&o.fill!='both')off()});a.addEventListener('cancel',off);return a}catch{return null}};
const prop=(e,home)=>{e.setAttribute('aria-hidden','true');props.add(e);(home||layer()).append(e);return e},drop=e=>{props.delete(e);e.remove()};
function clear(){timers.forEach(clearTimeout);timers.clear();moves.forEach(a=>{try{a.cancel()}catch{}});moves.clear();props.forEach(e=>e.remove());props.clear();burning=null;letGo=null}
const veil=(...on)=>{for(const c of ['mo-hush','mo-land'])root.classList.toggle(c,on.includes(c))};   // set in one go, so nothing blinks between two looks
let lay;const layer=()=>{if(!lay){lay=document.createElement('div');lay.id='mo';lay.setAttribute('aria-hidden','true');document.body.append(lay)}return lay};
const pill=i=>document.querySelector(`#bar [data-team="${i}"]`),bounce=(e,k=1.09)=>anim(e,[{scale:1},{scale:k,offset:.3},{scale:.985,offset:.62},{scale:1}],{duration:460,easing:'ease-out'});
// where a team keeps its things: its seat at the table if we can see it, or its score plate
const home=(i,what)=>{const s=stage('seat',i),p=s?.[what]||s,m=$('scene')?.getBoundingClientRect();if(p&&onScreen(p)&&m?.height>60&&p.y>m.top-20&&p.y<m.bottom+30)return{x:p.x,y:p.y,w:(what=='cards'?64:46)*(s.s||.5)};const b=box(pill(i));return b?{x:b.x,y:b.y,w:26}:{x:W()/2,y:40,w:26}};

/* ---------- light and dust: one canvas for all of it ---------- */
let cv,g,dpr=1,raf=0,last=0,parts=[],burning=null;const CAP=(navigator.hardwareConcurrency||4)>4?340:220;
const sprite=(s,f)=>{const c=document.createElement('canvas');c.width=c.height=s;f(c.getContext('2d'),s/2);return c},cache={};
const glow=c=>cache['g'+c]??=sprite(64,(x,r)=>{const q=x.createRadialGradient(r,r,0,r,r,r);q.addColorStop(0,'#fff');q.addColorStop(.12,c);q.addColorStop(.4,c+'55');q.addColorStop(1,c+'00');x.fillStyle=q;x.fillRect(0,0,64,64)});
const coal=c=>cache['c'+c]??=sprite(48,(x,r)=>{const q=x.createRadialGradient(r,r,0,r,r,r);q.addColorStop(0,'#fff3c4');q.addColorStop(.16,'#ffc25a');q.addColorStop(.3,c);q.addColorStop(.42,c+'66');q.addColorStop(1,c+'00');x.fillStyle=q;x.fillRect(0,0,48,48)});
const smoke=()=>cache.s??=sprite(64,(x,r)=>{const q=x.createRadialGradient(r,r,0,r,r,r);q.addColorStop(0,'#6b4a4666');q.addColorStop(.5,'#4a303022');q.addColorStop(1,'#4a303000');x.fillStyle=q;x.fillRect(0,0,64,64)});
// the house star, cut from champagne foil: one face catches the lamps, the other does not
const foil=(a,b)=>cache[a+b]??=sprite(48,(x,r)=>{const p=new Path2D('M24 1.500 29.200 18.800 46.500 24 29.200 29.200 24 46.500 18.800 29.200 1.500 24 18.800 18.800Z'),q=x.createLinearGradient(8,4,40,44);q.addColorStop(0,a);q.addColorStop(.48,a);q.addColorStop(.52,b);q.addColorStop(1,b);x.fillStyle=q;x.fill(p)});
const FOIL=[['#fffaf0','#e9cf9f'],['#f8dfae','#c9964f'],['#e0b071','#94602c'],['#fff3dc','#d9b98a']];
function canvas(){if(!cv){cv=document.createElement('canvas');cv.id='fx';cv.setAttribute('aria-hidden','true');document.body.append(cv);g=cv.getContext('2d')}const d=Math.min(devicePixelRatio||1,W()*H()>1.2e6?1:1.75);if(cv.width!=Math.round(W()*d)||cv.height!=Math.round(H()*d)){dpr=d;cv.width=Math.round(W()*d);cv.height=Math.round(H()*d)}cv.style.display='block';return g}
function go(){if(raf||document.hidden)return;canvas();last=performance.now();raf=requestAnimationFrame(frame)}   // raf stays set while a frame runs, so there is only ever one loop
const spawn=p=>{if(still||document.hidden)return;if(parts.length>=CAP)parts.shift();parts.push({x:0,y:0,vx:0,vy:0,ax:0,ay:0,drag:1,t:0,life:.7,s:6,a:1,...p});go()};
const quit=()=>{cancelAnimationFrame(raf);raf=0;parts=[];if(cv){g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,cv.width,cv.height);cv.style.display='none'}};
function frame(now){const dt=clamp((now-last)/1000,0,.04);last=now;g.setTransform(dpr,0,0,dpr,0,0);g.globalCompositeOperation='source-over';g.globalAlpha=1;g.clearRect(0,0,W(),H());
 if(burning)try{burning(now)}catch{burning=null}
 let add=false;parts=parts.filter(p=>{p.t+=dt;if(p.t<0)return true;const u=p.t/p.life;if(u>=1||p.y>H()+60)return false;const k=Math.exp(-p.drag*dt);p.vx=p.vx*k+p.ax*dt;p.vy=p.vy*k+p.ay*dt;p.x+=p.vx*dt;p.y+=p.vy*dt;return true});
 for(const p of parts){if(p.t<0)continue;const u=p.t/p.life,want=p.k=='glow';if(want!=add){add=want;g.globalCompositeOperation=add?'lighter':'source-over'}
  if(p.k=='spark'){g.globalAlpha=p.a*(1-u)**1.4;g.strokeStyle=u<.55?p.c:'#ff8a2a';g.lineWidth=p.s*(1-u*.6);g.lineCap='round';g.beginPath();g.moveTo(p.x,p.y);g.lineTo(p.x-p.vx*.05,p.y-p.vy*.05);g.stroke()}
  else if(p.k=='star'){const f=Math.cos(p.f+=p.w*dt),s=p.s;p.x+=Math.sin(p.t*p.sw+p.f0)*p.sa*dt;g.globalAlpha=p.a*Math.min(1,(1-u)*5);g.save();g.translate(p.x,p.y);g.rotate(p.r+=p.vr*dt);g.scale(Math.max(.08,Math.abs(f)),1);g.drawImage(foil(...(f>0?p.c:[p.c[1],p.c[0]])),-s/2,-s/2,s,s);g.restore();if(f>.985){g.globalAlpha*=.5;g.drawImage(glow(BRASS),p.x-s,p.y-s,s*2,s*2)}}
  else if(p.k=='smoke'){const s=p.s*(1+u*2.2);g.globalAlpha=p.a*Math.sin(Math.PI*Math.min(1,u*1.1))*(1-u*.4);g.drawImage(smoke(),p.x-s/2,p.y-s/2,s,s)}
  else if(p.k=='ember'){const s=p.s*(1-u*.6)*(.8+.2*Math.sin(p.t*p.w));g.globalAlpha=p.a*Math.min(1,(1-u)*2);g.drawImage(coal(u>.55?'#b3240a':p.c),p.x-s,p.y-s,s*2,s*2)}
  else{const s=p.s*(1-u*.5);g.globalAlpha=p.a*Math.min(1,(1-u)*1.7);g.drawImage(glow(p.c),p.x-s,p.y-s,s*2,s*2)}}
 g.globalAlpha=1;if(parts.length||burning)raf=requestAnimationFrame(frame);else quit()}
document.addEventListener('visibilitychange',()=>{if(document.hidden){quit();burning=null}});

const sparks=(x,y,n=14,c=BRASS,{speed=320,dir,spread=TAU,s=2.2,up=0}={})=>{for(let i=0;i<n;i++){const a=(dir??0)+rnd(-.5,.5)*spread,v=speed*rnd(.35,1);spawn({k:'spark',x,y,vx:Math.cos(a)*v,vy:Math.sin(a)*v-up,ay:620,drag:2.2,life:rnd(.35,.9),s:rnd(.8,1.3)*s,c})}};
const dust=(x,y,w,n=10,c=BRASS)=>{for(let i=0;i<n;i++)spawn({k:'glow',x:x+rnd(-.5,.5)*w,y:y+rnd(-4,4),vx:rnd(-30,30),vy:rnd(-46,-8),drag:1.1,life:rnd(.5,1.2),s:rnd(2,4.5),a:.8,c})};
// sparks all the way round a plate's edge
const rimSparks=(r,c=BRASS,n=40)=>{for(let i=0;i<n;i++){const s=rnd(2*(r.w+r.h)),L=r.x-r.w/2,T=r.y-r.h/2,[x,y,a]=s<r.w?[L+s,T,-TAU/4]:s<r.w+r.h?[L+r.w,T+s-r.w,0]:s<2*r.w+r.h?[L+s-r.w-r.h,T+r.h,TAU/4]:[L,T+s-2*r.w-r.h,TAU/2],v=rnd(120,380),b=a+rnd(-.7,.7);spawn({k:i%4?'spark':'ember',w:20,x:x+Math.cos(a)*7,y:y+Math.sin(a)*7,vx:Math.cos(b)*v,vy:Math.sin(b)*v-30,ay:480,drag:2.6,life:rnd(.35,.85),s:i%4?rnd(1.3,2.6):rnd(4,8),c})}};
// a light on its way from one place to another, with a tail. Resolves when it arrives
function comet(a,b,c=BRASS,ms=460,lift=60){if(still||!a||!b)return Promise.resolve();return new Promise(ok=>{const t0=performance.now(),cx=(a.x+b.x)/2+rnd(-20,20),cy=Math.min(a.y,b.y)-lift;let n=0;const f=t=>{const u=clamp((t-t0)/ms,0,1),e=u*u*(3-2*u),i=1-e;for(let j=0;j<2;j++)spawn({k:'glow',x:i*i*a.x+2*i*e*cx+e*e*b.x+rnd(-2,2),y:i*i*a.y+2*i*e*cy+e*e*b.y+rnd(-2,2),vx:rnd(-14,14),vy:rnd(-14,14),drag:2,life:rnd(.18,.42),s:j?rnd(3,6):9,c});if(u<1&&!document.hidden&&n++<200)requestAnimationFrame(f);else ok()};requestAnimationFrame(f)})}
// a warm bloom over the whole room for a blink
const flash=(p,o=.55,ms=520)=>{if(still)return;const e=document.createElement('i');e.className='mo-flash';e.style.setProperty('--x',(p?.x??W()/2)+'px');e.style.setProperty('--y',(p?.y??H()*.4)+'px');prop(e);const a=anim(e,[{opacity:0},{opacity:o,offset:.09},{opacity:0}],{duration:ms,easing:'ease-out'});if(a)a.onfinish=()=>drop(e);else drop(e)};
const lights=(o)=>{try{Riff.run(o)}catch{}};

/* ---------- things that fly ---------- */
// a chip slides over lacquer: quick away, long slowing, turning as it goes
function slideChip(i,a,b,{ms=520,delay=0,arc=0,then}={}){if(still||!a||!b||typeof chip!='function'){later(delay,()=>then?.());return}
 const e=document.createElement('div'),w=Math.max(26,b.w||30);e.className='mo-chip';e.style.width=w+'px';e.innerHTML=chip(i);prop(e);const s0=clamp((a.w||20)/w,.35,2.2),turn=pick([-1,1])*rnd(300,520),put=(x,y,s,r)=>`translate(${x-w/2}px,${y-w/2}px) scale(${s}) rotate(${r}deg)`,k=[];
 for(let j=0;j<=12;j++){const u=j/12,m=1-(1-u)**2.6;k.push({offset:u,transform:put(lerp(a.x,b.x,m),lerp(a.y,b.y,m)-Math.sin(Math.PI*m)*arc,lerp(s0,1,m),turn*m)})}
 const v=anim(e,k,{duration:ms,delay,fill:'both',easing:'linear'}),end=()=>{drop(e);then?.()};if(v)v.onfinish=end;else end()}
// a copy of the card to throw about, laid exactly over the real one
function copy(el,cls=''){const c=el.cloneNode(true);c.className='pc cur mo-copy '+cls;['id','tabindex','role','aria-label','aria-valuemin','aria-valuemax','aria-valuenow','aria-valuetext','data-id'].forEach(a=>c.removeAttribute(a));c.style.zIndex=98;return prop(c,el.parentNode)}

/* ---------- fire ---------- */
// smooth noise, two sizes of it
const noise=seed=>{const h=(x,y)=>{const s=Math.sin(x*127.1+y*311.7+seed*17.3)*43758.5453;return s-Math.floor(s)},n=(x,y)=>{const i=Math.floor(x),j=Math.floor(y),u=x-i,v=y-j,a=u*u*(3-2*u),b=v*v*(3-2*v);return lerp(lerp(h(i,j),h(i+1,j),a),lerp(h(i,j+1),h(i+1,j+1),a),b)};return(x,y)=>n(x,y)*.62+n(x*2.7+9,y*2.7)*.28+n(x*6.1,y*6.1+4)*.1};
// the edge between burned and not: closed outlines of where the map f is still above t
function outline(f,nx,ny,c,ox,oy,t){const at=(i,j)=>i<0||j<0||i>=nx||j>=ny?-1:f[j*nx+i]-t,next=new Map(),pt={},E=(i,j,d)=>{const k=i+','+j+','+d;if(!pt[k]){const a=at(i,j),b=d?at(i,j+1):at(i+1,j),u=a/(a-b);pt[k]=[ox+(i+(d?0:u))*c,oy+(j+(d?u:0))*c,i<0||j<0||(d?j+1>=ny||i>=nx:i+1>=nx||j>=ny)]}return k};
 for(let j=-1;j<ny;j++)for(let i=-1;i<nx;i++){const m=(at(i,j)>0)|(at(i+1,j)>0)<<1|(at(i+1,j+1)>0)<<2|(at(i,j+1)>0)<<3;if(!m||m==15)continue;const T=()=>E(i,j,0),R=()=>E(i+1,j,1),B=()=>E(i,j+1,0),L=()=>E(i,j,1),go=(a,b)=>next.set(a,b);
  // each cell hands the line on, unburned side always on the right
  switch(m){case 1:go(T(),L());break;case 2:go(R(),T());break;case 3:go(R(),L());break;case 4:go(B(),R());break;case 5:go(T(),L());go(B(),R());break;case 6:go(B(),T());break;case 7:go(B(),L());break;case 8:go(L(),B());break;case 9:go(T(),B());break;case 10:go(R(),T());go(L(),B());break;case 11:go(R(),B());break;case 12:go(L(),R());break;case 13:go(T(),R());break;case 14:go(L(),T())}}
 const loops=[];while(next.size){let k=next.keys().next().value;const o=[];while(next.has(k)){const n=next.get(k);next.delete(k);o.push(pt[k]);k=n}if(o.length>2)loops.push(o)}return loops}
// burn a card away from one edge. The copy is really cut along the edge of the fire, and the canvas draws the fire
function burn(c,ms=1150,done){const w=c.offsetWidth,h=c.offsetHeight,M=10,s=Math.max(4.5,Math.sqrt((w+20)*(h+20)/2000)),nx=Math.ceil((w+2*M)/s)+1,ny=Math.ceil((h+2*M)/s)+1,f=new Float32Array(nx*ny),N=noise(rnd(99)),wide=w>h,side=rnd()<.5,skew=rnd(-.35,.35);let lo=9,hi=-9;
 for(let j=0;j<ny;j++)for(let i=0;i<nx;i++){const x=i/(nx-1),y=j/(ny-1);let d=wide?x+skew*(y-.5):y*-1+1+skew*(x-.5);if(wide&&side)d=1-d;const e=Math.min(x,1-x,y,1-y)*(wide?.5:.7),v=d*.62+e*.55+N(i*s/46,j*s/46)*.52;f[j*nx+i]=v;lo=Math.min(lo,v);hi=Math.max(hi,v)}
 for(let i=0;i<f.length;i++)f[i]=(f[i]-lo)/(hi-lo);
 const t0=performance.now();let ended=false;const end=()=>{if(ended)return;ended=true;burning=null;drop(c);done?.()};later(ms+400,end);
 burning=now=>{const u=clamp((now-t0)/ms,0,1),t=-.01+1.02*(u<.5?2*u*u*.5+.5*u:u*.85+.15*u*u),L=outline(f,nx,ny,s,-M,-M,t);if(u>=1||!L.length||!c.isConnected)return end();
  c.style.clipPath=`path(evenodd,"${L.map(o=>{const n=o.length,q=i=>{const a=o[i%n],b=o[(i+1)%n];return((a[0]+b[0])/2).toFixed(1)+' '+((a[1]+b[1])/2).toFixed(1)};let d='M'+q(n-1);for(let i=0;i<n;i++)d+=`Q${o[i][0].toFixed(1)} ${o[i][1].toFixed(1)} ${q(i)}`;return d+'Z'}).join('')}")`;
  const r=c.getBoundingClientRect(),k=r.width/w;g.save();g.translate(r.left,r.top);g.scale(k,k);g.beginPath();g.rect(-3,-3,w+6,h+6);g.clip();g.lineCap=g.lineJoin='round';
  const P=new Path2D(),hot=[];for(const o of L){const n=o.length;let on=false;for(let i=0;i<=n;i++){const a=o[i%n],b=o[(i+1)%n],mx=(a[0]+b[0])/2,my=(a[1]+b[1])/2;if(a[2]){on=false;continue}if(on)P.quadraticCurveTo(a[0],a[1],mx,my);else{P.moveTo(mx,my);on=true}if(i<n)hot.push(a)}}
  const line=(c,w,a,m='source-over')=>{g.globalCompositeOperation=m;g.globalAlpha=a;g.strokeStyle=c;g.lineWidth=w;g.stroke(P)};
  line('#5a2408',22,.16);line('#3a1408',13,.34);line('#120503',6,.94);line(PERSIMMON,9,.26,'lighter');line('#d8380c',3,.9);
  // the edge glows unevenly, and the hot places travel
  const run=(c,w,d,v)=>{g.setLineDash(d);g.lineDashOffset=-now*v;line(c,w,1)};run('#ff7a24',2.7,[26,15,9,21],.05);run('#ffd98a',1.5,[11,24,19,31,6,17],-.035);g.setLineDash([]);g.globalCompositeOperation='lighter';
  for(let i=0;i<Math.min(16,hot.length/3);i++){const p=pick(hot),z=rnd(8,24);g.globalAlpha=rnd(.25,.8);g.drawImage(glow(pick([PERSIMMON,'#ff8a2a','#ffb347'])),p[0]-z,p[1]-z,z*2,z*2)}
  g.restore();
  for(let i=0;i<4&&hot.length;i++){const p=pick(hot),x=r.left+p[0]*k,y=r.top+p[1]*k;if(p[0]<0||p[1]<0||p[0]>w||p[1]>h)continue;if(rnd()<.8)spawn({k:'ember',x,y,vx:rnd(-34,34),vy:rnd(-120,-30),ax:rnd(-50,50),ay:-46,drag:.9,life:rnd(.6,1.7),s:rnd(3,8.5),w:rnd(16,40),c:pick([PERSIMMON,'#ff7a2a','#ffb04a'])});if(rnd()<.24)spawn({k:'smoke',x,y,vx:rnd(-14,14),vy:rnd(-60,-26),drag:.5,life:rnd(.9,1.8),s:rnd(18,40),a:.5})}};go()}

/* ---------- the reveal ---------- */
// The ring runs through the decades, then the escapement takes hold: the last few years creep up and snap in one by one, and the last snap is the answer.
// Each list is the time in ms that each of those last years takes. One of three ways home, so that it stays a surprise.
const HOME=[()=>[95,120,155,205,275,390],()=>[100,130,170,225,640],()=>[110,160,235,120,85,85,105,380]];let lastHome=-1;   // slowing · one year short, and a doubt · a second wind
const MARKS=75;   // years round the ring: 1955 to 2029; 1951 to 1954 sit where 2026 to 2029 would
const nameOf=p=>{const y=1955+((Math.floor(p+.02)-1955)%MARKS+MARKS)%MARKS;return y>2025?y-MARKS:y};
function plan(year,from,close){let h;do h=rnd(HOME.length)|0;while(h==lastHome);lastHome=h;const tail=HOME[h]().map(d=>d*rnd(.94,1.06)*(close?1.12:1)),n=tail.length;let N=((year-from)%MARKS+MARKS)%MARKS;while(N<118)N+=MARKS;
 const run=N-n,T=1330,v1=1/tail[0],K=240,w=[],q=[0];let I=0;for(let i=1;i<=K;i++){const u=i/K,v=Math.min(1,u/.16)**1.6*(1-u)**1.9;w.push(v);I+=v/K}const A=(run-v1*T*.94)/(I*T);let s=0;for(let i=0;i<K;i++){s+=(A*w[i]+v1*Math.min(1,(i+1)/K/.12))*T/K;q.push(s)}const fix=run/s,ends=[T];tail.forEach(d=>ends.push(ends.at(-1)+d));const ms=ends.at(-1);
 const at=t=>{if(t<=0)return 0;if(t>=ms)return N;if(t<T){const x=t/T*K,i=x|0;return lerp(q[i],q[Math.min(K,i+1)],x-i)*fix}let k=0;while(t>=ends[k+1])k++;const x=(t-ends[k])/tail[k];return run+k+lerp(x,x**4.2,(k+1)/n)};
 const ticks=[];let p=from,when=-99;for(let t=4;t<ms-1;t+=4){const a=from+at(t),v=(a-p)/4*1000;for(let y=Math.floor(p)+1;y<=a;y++){const mark=y%5==0;if((mark||v<34)&&t-when>30){ticks.push({t,mark,speed:clamp(v/160,0,1),late:t>=T});when=t}}p=a}
 return{ms,N,turns:Math.floor(N/MARKS),at,ticks,T}}
let skip=null;
['pointerdown','keydown'].forEach(e=>addEventListener(e,ev=>{if(letGo)letGo();if(skip&&!(ev.type=='keydown'&&/^(Tab|Shift|Control|Alt|Meta)/.test(ev.key))&&skip())ev.preventDefault?.()},{capture:true}));

function reveal({S,pad,card,el}){clear();
 if(pad)return new Promise(ok=>{if(!still)anim(el,[{scale:1},{scale:1.015},{scale:1}],{duration:1600,iterations:2,easing:'ease-in-out'});setTimeout(ok,still?1300:3650)});   // a phone in the hand waits as long as the longest reveal, and says nothing
 return new Promise(ok=>{const began=performance.now(),y=card.y;let over=false,loop=0;
  const land=()=>{if(over)return;over=true;skip=null;cancelAnimationFrame(loop);timers.forEach(clearTimeout);timers.clear();stage('visor',{mode:'text',text:String(y),colour:'#ffc65c'});snd('land');buzz([14,30,26]);setTimeout(()=>{if(!root.classList.contains('mo-land'))veil()},1200);ok()};
  scene('hush');veil('mo-hush');stage('mood','dim');stage('camera','close');stage('pose','think');stage('visor',{mode:'off'});
  if(still){later(260,()=>{const p=stage('spinTo',y,420);Promise.resolve(p).catch(()=>{}).then(()=>later(p?0:420,land));later(1400,land)});return}
  const best=S.teams[S.turn].cards.filter(i=>i!==S.cur).length;let P=null,t0=0;
  // the card feels every click of the ring
  const nudge=k=>anim(el,[{scale:1},{scale:1+.006+.012*k,offset:.25},{scale:1}],{duration:170,easing:'ease-out'});
  later(430,()=>{const from=stage('ringYear')??1955;P=plan(y,from,best>=S.target-1);t0=performance.now();stage('visor',{mode:'text',text:String(nameOf(from))});const spun=stage('spinTo',y,P.ms,{turns:P.turns,ease:t=>P.at(t*P.ms)/P.N});
   later(P.ms-620,()=>stage('pose','reveal'));let i=0,shown='',said=0;
   const step=now=>{if(over)return;const t=now-t0;while(P.ticks[i]&&P.ticks[i].t<t+50){const k=P.ticks[i++],wait=Math.max(0,k.t-t);if(k.t>t-60)snd('roll',{speed:k.speed,mark:k.mark,delay:wait/1000,v:k.late?1:.8});if(k.late)later(wait,()=>{nudge(clamp((k.t-P.T)/(P.ms-P.T),0,1));buzz(4)})}
    const n=String(t<P.ms?nameOf(from+P.at(t)):y);if(n!=shown&&now-said>36&&t<P.ms-8){shown=n;said=now;stage('visor',{mode:'text',text:n})}loop=requestAnimationFrame(step)};loop=requestAnimationFrame(step);
   later(P.ms,land);Promise.resolve(spun).catch(()=>{}).then(()=>{if(performance.now()-t0>P.ms-40)land()})});
  // a tap goes straight to the end: the ring still comes home, only quickly
  skip=()=>{if(over||performance.now()-began<350)return false;skip=null;cancelAnimationFrame(loop);timers.forEach(clearTimeout);timers.clear();stage('pose','reveal');stage('spinTo',y,0);later(230,land);return true};
  later(6500,land)})}

/* ---------- after the answer ---------- */
const HOLD=980;let letGo=null;
// the lights are up, the card is turning, the year is in the air: stay there a moment before the desk comes back
function hold(){if(still)return veil();veil('mo-hush','mo-land');stage('camera','land');anim($('say'),[{scale:1.5,opacity:0},{scale:.97,opacity:1,offset:.55},{scale:1,opacity:1}],{duration:340,easing:'cubic-bezier(.2,.9,.3,1)'});anim($('sub'),[{opacity:0,translate:'0 6px'},{opacity:1,translate:'0 0'}],{duration:260,delay:300,easing:'ease-out',fill:'backwards'});const off=()=>{if(letGo!==off)return;letGo=null;veil();stage('camera','table')};letGo=off;later(HOLD,off)}
function outcome({S,pad,card,el}){clear();if(!S.res||pad)veil();else hold();if(!S.res)return;const{ok,st}=S.res,r=box(el),won=ok||st!=null,front=(()=>{const m=$('scene')?.getBoundingClientRect();return m?.height>40?{x:m.left+m.width/2,y:m.top+m.height*.82}:r})();
 if(pad){if(!still&&won)anim(el,[{scale:1},{scale:1.03,offset:.35},{scale:1}],{duration:420,easing:'ease-out'});return}
 if(ok){scene('win',{bars:4,then:'lobby'});const hit=(snd('right')??.8)*1000;flash(front,.6);if(still)return;
  stage('run',BRASS,1300);lights({ms:1100,color:BRASS});if(front)sparks(front.x,front.y,16,BRASS,{speed:300,dir:-TAU/4,spread:2.6});
  // up on the pickup, home on the accent
  const up=clamp(hit-300,440,HOLD-420);later(up,()=>anim(el,[{translate:'0 0',scale:1},{translate:'0 -10px',scale:1.045,offset:.5,easing:'cubic-bezier(.7,0,.9,.4)'},{translate:'0 2px',scale:.988,offset:.76},{translate:'0 0',scale:1}],{duration:420,easing:'cubic-bezier(.2,.7,.3,1)'}));
  later(up+300,()=>{const q=box(el);if(q)rimSparks(q);buzz(16)});
  if(S.dc)later(Math.max(up+640,HOLD+420),()=>{const h=stage('hand')||front,to=box(pill(S.turn))||home(S.turn,'chips');slideChip(S.turn,{...h,w:22},{...to,w:34},{ms:680,arc:46,then(){snd('chip');bounce(pill(S.turn));sparks(to.x,to.y,10,COL[S.turn],{speed:200})}})});else later(Math.max(up+320,HOLD+360),()=>bounce(pill(S.turn),1.06))}
 else if(st!=null){scene('win',{bars:4,then:'lobby'});flash(front,.42);const hit=(snd('steal')??.7)*1000;if(still)return;stage('run',COL[st],1300);lights({ms:1100,color:COL[st]});
  // a hand you do not see lifts it, and it is gone to their side of the table
  later(Math.max(HOLD+420,hit),()=>{if(!el?.isConnected)return;const a=box(el),b=home(st,'cards'),c=copy(el,'stolen'),k=clamp(b.w/Math.max(a.w,a.h*.7),.06,.4),dx=b.x-a.x,dy=b.y-a.y,s=dx>0?1:-1;snd('fly');
   anim(el,[{opacity:0},{opacity:0,offset:.5},{opacity:.52}],{duration:1300,easing:'ease-out',fill:'forwards'});   // what stays behind is only the mark it left
   const f=anim(c,[{translate:'0 0',scale:1,rotate:'0deg',easing:'cubic-bezier(.3,0,.3,1)'},{translate:`${-s*10}px -16px`,scale:1.05,rotate:`${-s*3}deg`,offset:.24,easing:'cubic-bezier(.6,0,.35,1)'},{translate:`${dx}px ${dy}px`,scale:k,rotate:`${s*14}deg`}],{duration:860,fill:'forwards'});
   const end=()=>{drop(c);snd('lock',{v:.6});bounce(pill(st),1.12);sparks(b.x,b.y,18,COL[st],{speed:260});dust(b.x,b.y,40,8,COL[st])};if(f)f.onfinish=end;else end()})}
 else{scene('lobby');snd('wrong');flash(front,.3,420);if(still||!el||!r)return;
  // the shell side comes round first; the fire then takes it, and the name stays branded in the lacquer underneath
  const c=copy(el,'bad mo-shell'),F=c.querySelector('.face')||c;anim(F,[{transform:'perspective(900px) rotateY(90deg)'},{transform:'perspective(900px) rotateY(0deg)'}],{duration:420,easing:'cubic-bezier(.2,.8,.3,1)'});
  const hide=anim(el,[{opacity:0},{opacity:0}],{duration:4000});later(HOLD+380,()=>{snd('burn');hide?.cancel();burn(c,1250)})}}

/* ---------- arrivals ---------- */
let turnWas=null;
function enter(ph,ctx={}){const{S,pad,el}=ctx;clear();veil();skip=null;try{Sound.pad?.(!!pad)}catch{}
 scene({lobby:'lobby',pick:'pick',deal:'think',steal:'tension',over:'win'}[ph]||'lobby',ph=='over'?{bars:8,then:'lobby'}:{});
 if(ph=='lobby'){turnWas=null;return}
 if(ph=='pick'){const was=turnWas;turnWas=S.turn;if(pad||still)return;
  // the lead passes from one plate to the next
  if(was!=null&&was!=S.turn){const a=box(pill(was)),b=box(pill(S.turn));if(a&&b)comet(a,b,COL[S.turn],430,-24).then(()=>{if(turnWas==S.turn){bounce(pill(S.turn));sparks(b.x,b.y+b.h/2,8,COL[S.turn],{speed:150,dir:TAU/4,spread:2.4})}})}else lights({ms:1000,color:BRASS})}
 else if(ph=='deal'){turnWas=S.turn;if(!el)return;if(pad||still){snd('deal',{land:.12});if(!still)anim(el,[{opacity:0,scale:.96},{opacity:1,scale:1}],{duration:240,easing:'ease-out'});return}
  // out of his hand, over the table, onto the timeline
  const r=box(el),h=stage('hand')||{x:W()/2,y:H()*.2},k=clamp(56/Math.max(r.w,r.h),.1,.34),dx=h.x-r.x,dy=h.y-r.y,s=dx>0?1:-1,ms=640;snd('deal',{land:ms*.80/1000});
  anim(el,[{translate:`${dx}px ${dy}px`,scale:k,rotate:`${s*16}deg`,opacity:0,easing:'cubic-bezier(.3,0,.7,.6)'},{translate:`${dx*.93}px ${dy-14}px`,scale:k*1.25,rotate:`${s*20}deg`,opacity:1,offset:.14,easing:'cubic-bezier(.35,.1,.5,1)'},{translate:`${-s*4}px 5px`,scale:1.035,rotate:`${-s*1.4}deg`,opacity:1,offset:.8,easing:'ease-out'},{translate:'0 0',scale:.994,rotate:'0deg',offset:.91},{translate:'0 0',scale:1,rotate:'0deg',opacity:1}],{duration:ms,fill:'backwards'});
  later(ms*.80,()=>{const q=box(el);if(q)dust(q.x,q.y+q.h/2,q.w*.9,9,NEON?.[ctx.card?.c]||BRASS)})}
 else if(ph=='steal'){if(pad||still||!el)return;anim(el,[{scale:1},{scale:.972,offset:.3},{scale:1.006,offset:.65},{scale:1}],{duration:300,easing:'ease-out'});buzz(18);
  later(90,()=>{const r=box(el);if(!r)return;const flat=r.h>r.w;(flat?[[r.x-r.w*.3,r.y+r.h/2,TAU/4],[r.x+r.w*.3,r.y+r.h/2,TAU/4]]:[[r.x-r.w/2,r.y,TAU/2],[r.x+r.w/2,r.y,0]]).forEach(([x,y,d])=>sparks(x,y,9,BRASS,{speed:210,dir:d,spread:1.7}));lights({ms:900,color:BRASS})})}
 else if(ph=='over')finale(ctx)}

// a bet: the chip leaves their side of the table and slides to the place they chose
function bet({S,team,pos,pad}={}){if(pad||still)return;const e=document.querySelector(`.slot[data-p="${pos}"]`),t=e?.querySelector('.tok')||e,b=box(t);if(!b)return;const a=home(team,'chips'),hold=anim(t,[{opacity:0},{opacity:0}],{duration:900});
 slideChip(team,a,b,{ms:480,then(){hold?.cancel();snd('chip',{v:.8});sparks(b.x,b.y,7,COL[team],{speed:130});anim(t,[{scale:1.12},{scale:.97,offset:.5},{scale:1}],{duration:220})}})}

/* ---------- the whole room ---------- */
function finale({S,pad}){snd('win');if(pad||still)return;const top=Math.max(...S.teams.map(t=>t.cards.length)),won=S.teams.findIndex(t=>t.cards.length==top),step=60000/96/4;flash({x:W()/2,y:H()*.35},.75,1100);buzz([20,60,20,60,40]);
 const big=W()>1000,star=(x,y,vx,vy,o={})=>spawn({k:'star',x,y,vx,vy,ay:rnd(150,230),drag:1.15,life:rnd(3.4,5.6),s:rnd()<.16?rnd(26,big?64:38):rnd(9,big?32:20),f:rnd(TAU),f0:rnd(TAU),w:rnd(3,8),r:rnd(TAU),vr:rnd(-1.6,1.6),sw:rnd(1,2.6),sa:rnd(16,54),c:pick(FOIL),...o});
 // thrown from both sides of the table on the band's stabs, the last one straight up from behind him, then a slow fall
 const throwIt=(n,p)=>{for(let i=0;i<n;i++){const L=i%2;star(L?-10:W()+10,H()*rnd(.45,.75),(L?1:-1)*rnd(.08,.62)*W()*1.15*p,-rnd(.45,1.1)*H()*p)}},m=$('scene')?.getBoundingClientRect(),cx=m?m.left+m.width/2:W()/2,cy=m?m.top+m.height*.5:H()*.3;
 const fountain=n=>{for(let i=0;i<n;i++){const a=-TAU/4+rnd(-1.15,1.15),v=rnd(.45,1.15)*H();star(cx+rnd(-30,30),cy,Math.cos(a)*v*(big?1.5:.8),Math.sin(a)*v)}};
 [0,3,6].forEach((n,i)=>later(60+n*step,()=>{i==2?fountain(big?90:60):throwIt(big?40:28,.85+i*.2);stage('run',i==2?BRASS:COL[won],1200);lights({ms:900,color:i==2?BRASS:COL[won]})}));
 for(let i=0;i<34;i++)later(1300+i*120,()=>star(rnd(W()),-24,rnd(-24,24),rnd(30,90),{ay:rnd(40,80),life:rnd(4,6)}));later(6*step+60,()=>bounce(pill(won),1.12))}

return{REVEAL_LIMIT:9000,enter,bet,reveal,outcome,plan}})();
