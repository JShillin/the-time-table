/* Stage: the room, the table and Sterling, behind everything.
   One world in "plate space" (2880x1440, see studio/DESIGN.md) under one camera transform, so every layer stays registered.
   From BUILD.md: update(view) mood(name) pose(name) visor(opts) spinTo(year,ms,opts) camera(name,ms) beat(step,level) visorRect() clip(on) seat(i) hand()
   Added: ringYear() year() skip() run(colour,ms) on('year',fn) ready has(file) visor modes 'years' and eyes. */
const Stage=(()=>{
const W=2880,H=1440,T=2*Math.PI,root=$('stage'),CATHUE={f:'#ff5a1f',p:'#c6f21b',e:'#b57bff'},MOODCAT={film:'f',product:'p',pop:'e'},CATMOOD={f:'film',p:'product',e:'pop'};
const TICKS=false;      // stand-in year ticks on the ring: set to false once table-ring.webp has its own
const clamp=(v,a,b)=>Math.max(a,Math.min(b,v)),lerp=(a,b,t)=>a+(b-a)*t,wait=ms=>new Promise(r=>setTimeout(r,ms)),now=()=>performance.now();
const el=(cls,parent,tag='div')=>{const e=document.createElement(tag);if(cls)e.className=cls;parent?.append(e);return e};
const canvas=(cls,parent,w,h)=>{const c=el(cls,parent,'canvas');c.width=w;c.height=h;return c};

/* ---------- where things are, in plate pixels. art/*.json replaces these numbers when it loads ---------- */
let GEO={table:{half:1.25,corners:[[975.06,863.75],[1904.94,863.75],[2327.04,1324.28],[552.96,1324.28]]},riffRadius:.735,yearRadius:1.045,galaxy:{x:-357,y:-17,w:3594,h:1498}};
let POSES={idle:{crop:[940,220,1940,1180],visor:{outline:[[1361,537],[1366,524],[1381,518],[1411,520],[1466,527],[1511,527],[1525,531],[1526,539],[1524,564],[1515,580],[1505,584],[1485,578],[1459,567],[1429,572],[1402,577],[1380,569],[1365,555]],quad:[[1378.83,523.72],[1523.64,534.55],[1521.19,570.43],[1375.88,560.04]]}}};
// what art/ held when this was written, for the day list.txt does not load
const KNOWN='card-back-tall.webp card-film-tall.webp card-pop-tall.webp card-product-tall.webp chip-0.webp chip-1.webp chip-2.webp chip-3.webp chip-4.webp chip-5.webp galaxy.jpg lobby-tall.webp lobby.webp prize.webp room-dim.webp room-film.webp room-house.webp room-pop.webp room-product.webp room-win.webp stage.json sterling-burn.webp sterling-clip.webp sterling-idle.webp sterling-offer.webp sterling-pick.webp sterling-reveal.webp sterling-think.webp sterling-win.webp sterling.json table-ring-dim.webp table-ring-film.webp table-ring-pop.webp table-ring-product.webp table-ring.webp';
let have=new Set(KNOWN.split(' '));
const grab=(f,how)=>fetch('art/'+f).then(r=>r.ok?r[how]():null).catch(()=>null);
const ready=grab('list.txt','text').then(async t=>{const names=(t||'').split(/\s+/).filter(n=>n&&n!='list.txt');if(names.length)have=new Set(names);
 const[g,s]=await Promise.all([grab('stage.json','json'),grab('sterling.json','json')]);if(g?.table?.corners)GEO=g;if(s?.idle?.crop)POSES=s;solveTable()});

/* ---------- pictures: asked for only when listed, decoded before they are shown ---------- */
// phones, tablets and televisions get smaller pictures and fewer layers: at full size the room alone fills more memory than a phone gives one page
const LITE=/[?&]lite\b/.test(location.search)||!matchMedia('(hover:hover) and (pointer:fine)').matches,SMALL=/^(room|table-ring|galaxy|lobby|card-\w+-tall|sterling-(?!face))/;
// WebKit keeps every layer at its laid-out size times the screen's density, whatever the camera does: so on a phone the plate is laid out at a quarter and the camera makes up for it
const ZOOM=LITE?+(location.search.match(/zoom=([.\d]+)/)||[,.25])[1]:1;
root.classList.toggle('lite',LITE);document.documentElement.classList.toggle('lite',LITE);
const pool=new Map(),where=name=>(LITE&&SMALL.test(name)?'art/s/':'art/')+name;
function fetchPic(name){if(!pool.has(name)){const i=new Image();i.alt='';i.draggable=false;i.decoding='async';pool.set(name,new Promise(ok=>{i.onload=()=>ok(i);i.onerror=()=>ok(null)}));i.src=where(name)}const got=pool.get(name);if(LITE&&!/^chip/.test(name))got.then(()=>pool.delete(name));return got}      // a phone keeps no picture it is not showing
const pic=name=>name&&have.has(name)?fetchPic(name).then(i=>i?i.decode().then(()=>i,()=>i):null):Promise.resolve(null);
// taken off the stage: a phone hands the memory back now, not when the browser next tidies up
const blank=c=>{c.width=c.height=0},scrap=e=>{if(!e)return;e.remove();if(!LITE)return;e.vis&&blank(e.vis.soft);for(const c of[e,...e.querySelectorAll('canvas,img')])c.localName=='canvas'?blank(c):c.localName=='img'&&c.removeAttribute('src')};
const first=(...names)=>names.find(n=>have.has(n));

/* ---------- perspective: any flat rectangle onto any four corners ---------- */
function homography(q){const[[x0,y0],[x1,y1],[x2,y2],[x3,y3]]=q,dx1=x1-x2,dx2=x3-x2,sx=x0-x1+x2-x3,dy1=y1-y2,dy2=y3-y2,sy=y0-y1+y2-y3,d=dx1*dy2-dx2*dy1,g=(sx*dy2-dx2*sy)/d,h=(dx1*sy-sx*dy1)/d;
 return{a:x1-x0+g*x1,b:x3-x0+h*x3,c:x0,d:y1-y0+g*y1,e:y3-y0+h*y3,f:y0,g,h}}
const through=(m,u,v)=>{const w=m.g*u+m.h*v+1;return[(m.a*u+m.b*v+m.c)/w,(m.d*u+m.e*v+m.f)/w]};
const css3d=(m,w,h)=>`matrix3d(${[m.a/w,m.d/w,0,m.g/w,m.b/h,m.e/h,0,m.h/h,0,0,1,0,m.c,m.f,0,1].map(n=>+n.toFixed(9)).join()})`;
let TM;                 // tabletop: metres, x right, y away from us, centre at 0
function solveTable(){TM=homography(GEO.table.corners)}solveTable();
const onTable=(x,y)=>through(TM,(x+GEO.table.half)/(2*GEO.table.half),(GEO.table.half-y)/(2*GEO.table.half));
const perMetre=(x,y)=>(onTable(x+.01,y)[0]-onTable(x-.01,y)[0])/.02;
const polar=(r,deg)=>[-r*Math.sin(deg*T/360),-r*Math.cos(deg*T/360)];       // degrees from the front of the table, clockwise from above (toward our left)

/* ---------- the layers ---------- */
root.replaceChildren();
const world=el('s-world',root),lobby=el('s-lobby',root),lobbyIn=el('s-lobbyin',lobby),veil=el('s-veil',lobby),cam=el('s-cam',world),sway=el('s-sway',cam);if(ZOOM!=1)sway.style.zoom=ZOOM;
const gal=el('s-par',sway),galIn=el('s-gal',gal),life=el('s-life',galIn),night=el('s-night',gal);
const room=el('s-par',sway),plates=el('s-plates',room),glow=canvas('s-glow',room,360,180),edges=['l','r'].map(d=>canvas('',el('s-edge s-e'+d,room),800,480)),dark=canvas('s-dark',room,234,146);
// the ring is drawn in two halves: at the far side it is squashed fourteen times over, which sparkles unless that half is a small, well filtered copy
const plane=el('s-plane',room),rots=['s-far','s-near',''].map(c=>el('s-rot',c?el(c,plane):plane)),ringsFar=el('s-ringbox',rots[0]),rings=el('s-ringbox',rots[1]),rot=rots[2],pool1=canvas('s-pool',room,410,150),fixed=el('s-par',room);
const cast=el('s-par s-cast',sway),dealer=el('s-dealer',cast),breath=el('s-breath',dealer);
const fore=el('s-par s-fore',sway),shade=el('s-shade',root);
const P=1000;           // css size of the square that is mapped onto the tabletop

/* ---------- camera ---------- */
let landT=0;           // when the ring last landed; the lights hit fast just after it
const hit=()=>landT&&now()-landT<900;
let view={phase:'lobby',teams:[]},camName='wide',C={s:.5,x:0,y:0},boxed=null,full=false,shown=false;
function sceneBox(){const v={x:0,y:0,w:innerWidth,h:innerHeight};if(full||view.phase=='lobby'||view.pad)return v;const r=$('scene')?.getBoundingClientRect();return r&&r.width>40&&r.height>40?{x:r.left,y:r.top,w:r.width,h:r.height}:v}
// the part of the plate each camera name must show: [left, top, right, bottom]
function subject(name,b){const tall=b.w<b.h*1.7,small=clamp((230-b.h)/130,0,1);
 if(full)return b.w<b.h?[1120,400,1760,1360]:[830,186,2050,1484];      // on a wide window: the whole halo and the whole year plate, with room for the push-in and the punch
 if(name=='close')return tall||b.h<330?[1190,lerp(292,430,small),1690,lerp(745,655,small)]:[1100,285,1780,900];
 if(name=='table')return tall?[1010,306,1870,1412]:[900,248,1980,1412];
 if(name=='lean')return tall?[1000,285,1880,1130]:[1000,244,1880,1080];
 return tall?[770,256,2110,1412]:[620,246,2260,1412]}
function frame(name,push=1){const b=sceneBox(),[l,t,r,d]=subject(name,b),VW=innerWidth,VH=!full&&b.y+b.h<innerHeight-30&&b.w>innerWidth*.8?b.y+b.h:innerHeight,m=14;let s=Math.min(b.w/(r-l),b.h/(d-t));      // VH: where the desk starts, or the bottom of the window
 const lid=b.y>20?b.y-12:-m,mb=VH<innerHeight?4:m,need=(VH+mb-lid)/H;if(s<need&&(need/s<1.22||full))s=need;                 // a touch closer rather than run out of room at the bottom
 s*=push;let x=b.x+b.w/2-(l+r)/2*s,y=b.y+b.h/2-(t+d)/2*s;
 if(y>lid)y=lid;if(y+H*s<VH+mb&&H*s>=VH+mb-lid)y=VH+mb-H*s;
 if(x>-m&&W*s>=VW+2*m)x=-m;if(x+W*s<VW+m&&W*s>=VW+2*m)x=VW+m-W*s;
 return{s,x,y,b}}
const css2=c=>`translate(${c.x.toFixed(2)}px,${c.y.toFixed(2)}px) scale(${(c.s/ZOOM).toFixed(5)})`;
let camAnim=null;
function aim(name,ms=1200,ease='cubic-bezier(.6,.02,.18,1)',push=1){camName=name;const to=frame(name,push),same=Math.abs(to.s-C.s)<.0004&&Math.abs(to.x-C.x)<.6&&Math.abs(to.y-C.y)<.6;C=to;boxed=JSON.stringify(to.b)+innerWidth+innerHeight;cover(to);
 if(same)return;const from=getComputedStyle(cam).transform;cam.style.transform=css2(to);camAnim?.cancel();camAnim=null;
 if(ms&&!still&&shown&&from!='none'){camAnim=cam.animate([{transform:from},{transform:css2(to)}],{duration:ms,easing:ease});camAnim.onfinish=()=>camAnim=null}}
// past the plate: curtains at the sides of very wide windows, a mirrored floor below on tall ones, a mirrored ceiling behind the team strip
function cover(c){const x0=c.x,x1=c.x+W*c.s;const wide=x0>-90||x1<innerWidth+90;room.classList.toggle('sides',wide);if(wide)hang();room.classList.toggle('below',c.y+H*c.s<innerHeight+40);room.classList.toggle('above',c.y>-40);
 const b=c.b,desk=!full&&view.phase!='lobby';shade.style.opacity=desk?1:0;if(desk)shade.style.background=b.y+b.h<innerHeight-30&&b.w>innerWidth*.8?`linear-gradient(180deg,#12081100 ${b.y+b.h-8}px,#120811c4 ${b.y+b.h+30}px,#120811e0)`:b.x+b.w<innerWidth-30?`linear-gradient(90deg,#12081100 ${b.x+b.w-60}px,#120811c4 ${b.x+b.w+40}px,#120811d4)`:'none'}
const toWindow=([x,y])=>[C.x+x*C.s,C.y+y*C.s];
function look(){const b=sceneBox();if(JSON.stringify(b)+innerWidth+innerHeight!==boxed)aim(camName,boxed&&shown?700:0)}
function camera(name,ms){
 if(name=='land'){const at=new DOMMatrix(getComputedStyle(cam).transform).a*ZOOM;full=true;aim('close',ms??160,'ease-out',at/frame('close').s*1.04);return}      // a punch-in from wherever the push had got to, then hold
 const f=!!view.hush&&name=='close',changed=f!==full;full=f;if(f){aim('close',changed?700:0,undefined,.94);wait(720).then(()=>full&&view.hush&&!landT&&aim('close',ms??2600,'cubic-bezier(.45,0,.3,1)',1.05))}else aim(name,ms??(changed?900:1200))}

/* ---------- a little depth: the galaxy, the room, Sterling and the foreground slide by different amounts ---------- */
let px=0,py=0,tx=0,ty=0,parOn=false;
const DEPTH=[[gal,-15],[room,5],[cast,6.5],[fore,30],[lobbyIn,8]];
function parallax(){px+=(tx-px)*.07;py+=(ty-py)*.07;const k=1/(shown?C.s:1),a=clamp(innerWidth/1400,.6,1.3);for(const[e,d]of DEPTH){const q=d*a*(e==lobbyIn?1:k);e.style.transform=`translate(${(-px*q).toFixed(2)}px,${(-py*q*.6).toFixed(2)}px)`}if(Math.abs(tx-px)+Math.abs(ty-py)>.003)return true;return parOn=false}
function tiltTo(x,y){if(still)return;tx=clamp(x,-1,1);ty=clamp(y,-1,1);if(!parOn){parOn=true;task(parallax)}}
addEventListener('pointermove',e=>{if(e.pointerType!='touch')tiltTo(e.clientX/innerWidth*2-1,e.clientY/innerHeight*2-1)},{passive:true});
let g0=null;addEventListener('deviceorientation',e=>{if(e.gamma==null)return;g0??=[e.gamma,e.beta];g0[0]+=(e.gamma-g0[0])*.01;g0[1]+=(e.beta-g0[1])*.01;tiltTo((e.gamma-g0[0])/22,(e.beta-g0[1])/22)},{passive:true});

/* ---------- one clock for everything drawn by script; it stops when there is nothing to do ---------- */
const tasks=new Set();let raf=0,asleep=false,covered=false;
function task(fn){tasks.add(fn);wake()}
function wake(){if(!raf&&tasks.size&&!asleep)raf=requestAnimationFrame(runTasks)}
function runTasks(){raf=0;const t=now();for(const f of[...tasks])if(!f(t))tasks.delete(f);wake()}
function nap(){const off=document.hidden||covered||!!view.pad;if(off==asleep)return;asleep=off;root.classList.toggle('off',off);idleAnim&&(off?idleAnim.pause():idleAnim.play());if(!off){wake();redrawVisor()}}
document.addEventListener('visibilitychange',()=>nap());

/* ---------- rooms: two frames at most, crossfaded. A mood with no picture yet is lit from the house picture ---------- */
let moodName='house',moodShown=null,plate=null,fading=false;
function mood(name){moodName=name;if(world.dataset.on){changeRoom();changeRing()}}
function makePlate(img){const p=el('s-plate');img.className='s-main';p.append(img);for(const side of['d','u']){const i=img.cloneNode();i.className='s-m'+side;p.append(i)}el('s-fall',p);return p}
async function changeRoom(){if(fading)return;const want=moodName,file=first(`room-${want}.webp`,'room-house.webp');if(want===moodShown)return;dimmer(want);
 if(plate?.dataset.file===file){moodShown=want;bloom(file);return}
 fading=true;const img=await pic(file);if(img){const p=makePlate(img),old=plate;p.dataset.file=file;plate=p;plates.append(p);
  if(old&&!still)await p.animate([{opacity:0},{opacity:1}],{duration:hit()?200:want=='dim'?700:900,easing:hit()?'ease-out':'ease-in-out'}).finished.catch(()=>{});scrap(old);bloom(file)}
 moodShown=want;fading=false;if(moodName!==want)changeRoom()}
function dimmer(want){root.dataset.mood=want;dark.style.opacity=want=='dim'&&!have.has('room-dim.webp')?1:0;}
/* the neon of the plate, blurred into a glow that breathes with the band */
async function bloom(file){const img=await pic(file);if(!img)return;try{const w=360,h=180,c=glow.getContext('2d',{willReadFrequently:true}),cat=MOODCAT[moodName],tint=cat&&!have.has(`room-${moodName}.webp`)?CATHUE[cat]:null,rgb=tint&&[1,3,5].map(i=>parseInt(tint.slice(i,i+2),16));
 c.globalCompositeOperation='source-over';c.clearRect(0,0,w,h);c.drawImage(img,0,0,w,h);const d=c.getImageData(0,0,w,h),a=d.data;
 for(let i=0;i<a.length;i+=4){const M=Math.max(a[i],a[i+1],a[i+2]),m=Math.min(a[i],a[i+1],a[i+2]),v=a[i+3]>200&&M>150&&M-m>90?(M-150)/105:0;if(rgb){a[i]=rgb[0];a[i+1]=rgb[1];a[i+2]=rgb[2]}a[i+3]=v*255}
 c.putImageData(d,0,0);const s=document.createElement('canvas');s.width=w/4;s.height=h/4;const k=s.getContext('2d');k.imageSmoothingQuality='high';k.drawImage(glow,0,0,s.width,s.height);const t=document.createElement('canvas');t.width=w/10;t.height=h/10;const q=t.getContext('2d');q.drawImage(s,0,0,t.width,t.height);
 c.clearRect(0,0,w,h);c.imageSmoothingQuality='high';c.globalCompositeOperation='lighter';c.drawImage(s,0,0,w,h);c.drawImage(t,0,0,w,h);c.drawImage(t,0,0,w,h);blank(s);blank(t);if(LITE)img.removeAttribute('src')}catch{}}

/* ---------- the year ring ---------- */
const DEG=4.8,angleOf=y=>-(y-1955)*DEG,yearAt=a=>1955+((-a/DEG)%75+75)%75;     // 1955 to 2030; 1952 shares the place of 2027
let A=0,spin=null,idleAnim=null,target=null;const heard={year:[]};
const ringBlur=canvas('s-ring s-blur',rot,512,512),chaser=canvas('s-ring s-chase',rot,512,512),ticks=TICKS?canvas('s-ring',rot,1400,1400):null;
const setRing=a=>{A=a;for(const r of rots)r.style.transform=`rotate(${a.toFixed(3)}deg)`};
const together=l=>({effect:l[0].effect,pause:()=>l.forEach(a=>a.pause()),play:()=>l.forEach(a=>a.play()),cancel:()=>l.forEach(a=>a.cancel())});
function ringNow(){if(spin)return spin.at(now());if(idleAnim)return A-360*(idleAnim.effect.getComputedTiming().progress||0);return A}
function idleRing(){if(still||LITE||idleAnim||spin||!shown||view.phase=='lobby')return;idleAnim=together(rots.map(r=>r.animate([{transform:`rotate(${A}deg)`},{transform:`rotate(${A-360}deg)`}],{duration:300000,iterations:Infinity})))}
function holdRing(){const a=ringNow();idleAnim?.cancel();idleAnim=null;setRing(a);return a}
/* one ring picture at rest, two while they change over: dark tubes for the held breath, lit as it lands, the category's colour while they think */
let ringShown=null,ringBusy=false,lamps=false;     // lamps: the ring has landed, so it is lit whatever the mood
const ringFile=()=>first(moodName=='dim'?(lamps?'table-ring.webp':'table-ring-dim.webp'):`table-ring-${moodName}.webp`,'table-ring.webp');
async function changeRing(){if(ringBusy)return;const f=ringFile();if(!f||f===ringShown)return;ringBusy=true;const img=await pic(f);if(img){img.className='s-ring';const far=canvas('s-ring',null,420,420),k=far.getContext('2d');k.imageSmoothingQuality='high';k.drawImage(img,0,0,420,420);const old=[...rings.children,...ringsFar.children].filter(o=>o!==img),fade=old.length&&!still;rings.append(img);ringsFar.append(far);if(fade)await Promise.all([img,far].map(e=>e.animate([{opacity:0},{opacity:1}],{duration:hit()?180:700,easing:'ease-out'}).finished.catch(()=>{})));old.forEach(scrap)}ringShown=f;ringBusy=false;if(ringFile()!==f)changeRing()}
// from rest to full speed in a breath, a long slowing, a hair past, and back
const ownEase=(()=>{const n=400,v=[0];let s=0;for(let i=1;i<=n;i++){const t=i/n;s+=Math.min(1,t/.14)**1.5*Math.max(0,1-t)**2.1;v.push(s)}const main=t=>{const x=clamp(t,0,1)*n,i=Math.min(n-1,x|0);return lerp(v[i],v[i+1],x-i)/s};
 return(t,hair)=>t<.86?main(t/.86)*(1+hair):1+hair*(Math.cos((t-.86)/.14*Math.PI)*.5+.5)})();
function spinTo(year,ms=3000,o={}){spin?.stop();const from=holdRing(),to=angleOf(year);target=year;lamps=false;landT=0;halo(0);root.classList.remove('hit');if(ms>600)['room-win.webp','room-house.webp','table-ring.webp','table-ring-win.webp'].forEach(pic);plaque(null);notch.classList.remove('lit');changeRing();
 if(still){ms=clamp(ms,200,500);return new Promise(ok=>{let done=0;const end=()=>{if(done++)return;setRing(to);spin=null;landed(year);ok()};spin={at:()=>from,stop:end,skip:end};plane.animate([{opacity:1},{opacity:0,offset:.5},{opacity:1}],{duration:ms});setTimeout(()=>done||setRing(to),ms/2);setTimeout(end,ms)})}
 let gap=((from-to)%360+360)%360,laps=o.turns??(ms>1800?2:ms>600?1:0);if(!laps&&gap>180)gap-=360;if(ms<=0){ms=220;if(gap>180)gap-=360;laps=0}
 const D=gap+360*laps,hair=Math.min(.02,2/Math.max(20,Math.abs(D))),ease=o.ease||(t=>ownEase(t,hair)),t0=now(),at=t=>from-D*ease(clamp((t-t0)/ms,0,1));
 return new Promise(ok=>{let done=0,last=Math.floor(yearAt(from)+.5);const N=clamp(Math.round(ms/22),12,140),keys=[],smear=[];for(let i=0;i<=N;i++){const t=i/N;keys.push({transform:`rotate(${(from-D*ease(t)).toFixed(3)}deg)`,offset:t});const v=Math.abs(ease(Math.min(1,t+.004))-ease(Math.max(0,t-.004)))*Math.abs(D)/(.008*ms)*1000;smear.push(clamp((v-150)/420,0,1))}
  const T0={duration:ms,fill:'both'},fade=f=>smear.map((v,i)=>({opacity:f(v),offset:i/N})),anims=[...rots.map(r=>r.animate(keys,T0)),ringBlur.animate(fade(v=>v*.95),T0),...[rings,ringsFar].map(r=>r.animate(fade(v=>1-v*.88),T0))];if(ticks)anims.push(ticks.animate(fade(v=>1-v),T0));
  try{anims.forEach(a=>a.startTime=t0)}catch{}
  const end=land=>{if(done++)return;clearTimeout(timer);const a=at(now());spin=null;setRing(land?to:a);anims.forEach(x=>x.cancel());if(land)landed(year);ok()};
  const timer=setTimeout(()=>end(true),ms);
  spin={at,stop:()=>end(false),skip:()=>{end(false);return spinTo(year,240,{turns:0})}};
  let lastCall=0,lastHalo=0;task(t=>{if(done)return false;if(ms>900&&t-lastHalo>30){lastHalo=t;halo(clamp((t-t0)/ms,.001,1))}const y=Math.floor(yearAt(at(t))+.5);if(y!==last){last=y;if(t-lastCall>38){lastCall=t;const v=clamp(Math.abs(at(t+8)-at(t-8))/16*1000/700,0,1);heard.year.forEach(f=>{try{f(named(y),v)}catch{}})}if(vis.mode=='years')redrawVisor()}return true})})}
const named=y=>{y=y>2029.5?1955:y;return y>2027&&(target??2000)<1955?y-75:y};
// the one lamp left on for the held breath
function drawShadows(){const c=dark.getContext('2d'),k=234/4680,cx=(1440+900)*k,cy=(1235+300)*k;c.clearRect(0,0,234,146);c.fillStyle='#060205';c.globalAlpha=.93;c.fillRect(0,0,234,146);c.globalAlpha=1;c.globalCompositeOperation='destination-out';c.save();c.translate(cx,cy);c.scale(1,.42);const g=c.createRadialGradient(0,0,8,0,0,46);g.addColorStop(0,'#000000f0');g.addColorStop(.42,'#000000b0');g.addColorStop(1,'#00000000');c.fillStyle=g;c.fillRect(-117,-300,234,600);c.restore();c.globalCompositeOperation='source-over';
 // the same lamp on the ring itself, which is a layer of its own: x 620 to 2260, y 840 to 1440 on the plate
 const q=pool1.getContext('2d'),z=.25;q.clearRect(0,0,410,150);q.save();q.beginPath();for(let d=0;d<360;d+=6){const[x,y]=onTable(...polar(1.215,d));q[d?'lineTo':'moveTo']((x-620)*z,(y-840)*z)}for(let d=360;d>=0;d-=6){const[x,y]=onTable(...polar(.56,d));q[d==360?'moveTo':'lineTo']((x-620)*z,(y-840)*z)}q.clip();q.fillStyle='#060205';q.globalAlpha=.9;q.fillRect(0,0,410,150);q.globalAlpha=1;q.globalCompositeOperation='destination-out';q.translate(820*z,(1262-840)*z);q.scale(1,.36);const h=q.createRadialGradient(0,0,20,0,0,118);h.addColorStop(0,'#000');h.addColorStop(.5,'#000000e0');h.addColorStop(1,'#00000000');q.fillStyle=h;q.fillRect(-205,-420,410,840);q.globalCompositeOperation='source-over';const w=q.createRadialGradient(0,0,0,0,0,105);w.addColorStop(0,'#ffbe6a3c');w.addColorStop(1,'#ff9a3a00');q.fillStyle=w;q.fillRect(-205,-420,410,840);q.restore();}
/* very wide windows see past the ends of the plate: velvet curtains, tied back, hang there */
let hung=false;function hang(){if(hung)return;hung=true;const n=800,m=480,c=edges[0].getContext('2d'),I=c.createImageData(n,m),a=I.data;
 for(let j=0;j<m;j++){const t=(-60+j/m*1620)/1440,g=Math.exp(-(((t-.6)/.2)**2)),edge=112-88*g+26*Math.max(0,t-.6),tight=1-.34*g,v=(.5+.5*clamp(t/.32,0,1))*(1-.45*clamp((t-.72)/.28,0,1));
  for(let i=0;i<n;i++){const o=(j*n+i)*4,u=(edge-(-1480+i*2))/tight;if(u<0){a[o+3]=150*Math.exp(u/38);continue}
   const p=u/27+1.1*Math.sin(u/210)+.6*Math.sin(u/93+1.3)+.35*Math.sin(t*4+u/120),f=.5+.5*Math.cos(p),l=(.1+.5*f**1.7+.42*Math.max(0,Math.sin(p))**4)*Math.exp(-u/620)*v*(1-.3*g);
   a[o]=16+l*190;a[o+1]=5+l*26;a[o+2]=10+l*92;a[o+3]=255*clamp(u/3,0,1)}}
 c.putImageData(I,0,0);
 // the brass cord that holds it
 const cy=y=>(y+60)/1620*m,cord=(w,k,dash)=>{c.strokeStyle=k;c.lineWidth=w;c.setLineDash(dash||[]);c.beginPath();c.moveTo(n,cy(868));c.quadraticCurveTo(n-120,cy(1010),n-460,cy(640));c.stroke()};c.save();c.globalCompositeOperation='source-atop';c.shadowColor='#000';c.shadowBlur=8;c.shadowOffsetY=4;cord(8,'#2a160a');c.shadowColor='#0000';cord(6.5,'#b9803f');cord(2.6,'#ffe3ae');cord(6.5,'#6b432088',[1.6,3.4]);c.restore();
 const r=edges[1].getContext('2d');r.translate(n,0);r.scale(-1,1);r.drawImage(edges[0],0,0)}
function landed(year){lamps=true;landT=now();root.classList.add('hit');halo(1);setTimeout(()=>{root.classList.remove('hit','hush')},700);if(!still)glow.animate([{opacity:.95},{opacity:.2}],{duration:1100,easing:'ease-out'});changeRing();notch.classList.add('lit');plaque(year);if(vis.mode=='years')redrawVisor()}
const settleOn=y=>{holdRing();setRing(angleOf(y));target=y;landed(y)};

/* the riff on the table lights up step by step, four places at once, as the band plays it */
const RIFF=(typeof Riff!='undefined'&&Riff.STEPS)||[0,0,2,2,1,3,3,0,0,1,1,4,2,2,1,0];let lastBeat=-1e9;
function beat(step,level=0){if(asleep||still||!shown)return;lastBeat=now();vis.kick(step,level);
 chaser.style.transform=`rotate(${(step*360/64).toFixed(2)}deg)`;const strong=step%4==0;
 chaser.animate([{opacity:Math.min(1,.62+level*.12)},{opacity:.14}],{duration:260,easing:'ease-out'});
 if(strong||level>2)glow.animate([{opacity:strong?.62:.48},{opacity:.2}],{duration:strong?420:260,easing:'ease-out'})}
/* one bright light, once round the groove */
function groove(u){const k=u*64,i=Math.floor(k)%64,f=k-Math.floor(k);return[k/64*360,GEO.riffRadius+lerp(RIFF[i%16],RIFF[(i+1)%16],clamp((f-.8)/.2,0,1))*.04]}
function run(colour='#fff1d8',ms=1200){if(still||asleep||!shown||view.phase=='lobby')return Promise.resolve();return new Promise(ok=>{const n=24,dots=Array.from({length:n},(_,i)=>{const c=canvas('s-dot',fixed,64,64),g=c.getContext('2d'),r=g.createRadialGradient(32,32,0,32,32,32);if(i){r.addColorStop(0,mix(colour,'#ffffff',.75));r.addColorStop(.13,mix(colour,'#ffffff',.4));r.addColorStop(.24,colour+'50');r.addColorStop(1,colour+'00')}else{r.addColorStop(0,'#fff');r.addColorStop(.2,'#fffaf0');r.addColorStop(.34,colour+'a0');r.addColorStop(1,colour+'00')}g.fillStyle=r;g.fillRect(0,0,64,64);c.style.opacity=(1-i/n)**1.4;return c}),t0=now();
  task(t=>{const p=(t-t0)/ms;if(p>=1.06){dots.forEach(d=>d.remove());ok();return false}const e=p<.5?2*p*p:1-(2-2*p)**2/2,a=ringNow(),u0=((180-a)%360+360)%360/360;dots.forEach((d,i)=>{const[deg,r]=groove((u0+clamp(e-i*.0036,0,1))%1),[x,y]=polar(r,deg+180+a),[X,Y]=onTable(x,y),k=perMetre(x,y)/560*(1-i/n*.55);d.style.transform=`translate(${(X-32).toFixed(1)}px,${(Y-32).toFixed(1)}px) scale(${(k*(i?1.7:2.3)).toFixed(3)},${(k*(i?1.1:1.5)).toFixed(3)})`;if(p>1)d.style.opacity=0});return true})})}

/* ---------- the notch at the front of the table, and the year plate on its rail ---------- */
const brass=(c,x0,y0,x1,y1)=>{const g=c.createLinearGradient(x0,y0,x1,y1);[[0,'#6b4320'],[.18,'#f8dba6'],[.4,'#c98f4e'],[.62,'#ffe9bd'],[.82,'#a86a2c'],[1,'#5c3616']].forEach(([o,k])=>g.addColorStop(o,k));return g};
const notch=el('s-notch',fixed),NW=760,NH=440,NX=.40,NY0=-.90,NY1=-1.34;
const notchOff=canvas('',notch,NW,NH),notchOn=canvas('s-lit',notch,NW,NH),flag=canvas('s-flag',cast,720,264);
function drawNotch(){const k=NW/(2*NX),c=notchOff.getContext('2d'),q=notchOn.getContext('2d'),at=(r,deg)=>[NW/2-r*k*Math.sin(deg*T/360),(r*Math.cos(deg*T/360)+NY0)*k],S=10.4;
 const win=(g,r0,r1,s)=>{const cx=NW/2,cy=NY0*k,a=d=>Math.PI/2+d*T/360;g.beginPath();g.arc(cx,cy,r1*k,a(-s),a(s));g.arc(cx,cy,r0*k,a(s),a(-s),true);g.closePath();g.lineJoin='round'};
 for(const g of[c,q])g.clearRect(0,0,NW,NH);
 c.save();c.shadowColor='#000a';c.shadowBlur=12;c.shadowOffsetY=7;c.lineWidth=.017*k;win(c,.966,1.128,S);c.strokeStyle='#2a160a';c.stroke();c.restore();
 c.lineWidth=.0125*k;win(c,.966,1.128,S);c.strokeStyle=brass(c,0,.9*k,NW,1.2*k);c.stroke();c.lineWidth=1.6;c.strokeStyle='#fff3d6';c.globalAlpha=.7;win(c,.9695,1.1245,S-.2);c.stroke();c.globalAlpha=1;
 const tip=(g,f)=>{const[x,y]=at(1.146,0);g.beginPath();g.moveTo(x,y);g.lineTo(x-.034*k,y+.085*k);g.quadraticCurveTo(x,y+.066*k,x+.034*k,y+.085*k);g.closePath();g.fillStyle=f;g.fill()};
 c.save();c.shadowColor='#000c';c.shadowBlur=8;c.shadowOffsetY=5;tip(c,brass(c,NW/2-.034*k,0,NW/2+.034*k,0));c.restore();
 const[lx,ly]=at(1.047,0),r=q.createRadialGradient(lx,ly,0,lx,ly,.21*k);r.addColorStop(0,'#fff0cf70');r.addColorStop(.6,'#ffcf8a38');r.addColorStop(1,'#ffb96000');win(q,.966,1.128,S);q.save();q.clip();q.fillStyle=r;q.fillRect(0,0,NW,NH);q.restore();
 q.shadowColor='#ffc67a';q.shadowBlur=26;q.lineWidth=.008*k;q.strokeStyle='#fff1d2';win(q,.966,1.128,S);q.stroke();q.stroke();tip(q,'#fff4da')}
function plaque(year){flag.getAnimations().forEach(a=>a.cancel());if(year==null){flag.style.opacity=0;return}const c=flag.getContext('2d'),w=720,h=264;c.clearRect(0,0,w,h);const box=(i,r)=>{c.beginPath();c.roundRect(i+24,i+10,w-48-2*i,h-60-2*i,r)};
 c.save();c.shadowColor='#000c';c.shadowBlur=26;c.shadowOffsetY=16;box(0,34);c.fillStyle='#3a2210';c.fill();c.restore();box(0,34);c.fillStyle=brass(c,0,0,w*.7,h);c.fill();box(9,26);c.fillStyle='#4a2a14';c.fill();
 box(12,24);const g=c.createLinearGradient(0,0,0,h);g.addColorStop(0,'#fffaf0');g.addColorStop(.5,'#f6e8d3');g.addColorStop(1,'#dcc4a4');c.fillStyle=g;c.fill();
 c.font='400 158px Shrikhand,Georgia,serif';c.textAlign='center';c.textBaseline='alphabetic';c.fillStyle='#fffdf6';c.fillText(year,w/2,163);c.fillStyle='#5a1440';c.fillText(year,w/2,160);
 flag.style.opacity=1;if(!still)flag.animate([{transform:'translateY(46px) scaleY(.05)',opacity:0},{transform:'translateY(0) scaleY(1.1)',opacity:1,offset:.5},{transform:'scaleY(.97)',offset:.75},{transform:'none'}],{duration:460,easing:'ease-out'})}

/* ---------- seats: each team's chips and cards, standing on the table ---------- */
const seatEls=[],SW=440,SH=250,SQ=2,ENAMEL=typeof COL!='undefined'?COL:['#ff9db8','#8fdcf7','#f6d26b','#4cc9a0','#efe3d6','#7c9df2'];
const SUITP=(typeof SUIT!='undefined'?SUIT:[]).map(s=>new Path2D((/ d="([^"]+)"/.exec(s)||[])[1]||''));
const SLOTS={1:[0],2:[0,122],3:[0,104,256],4:[0,84,132,276],5:[0,68,118,242,292],6:[0,58,94,130,250,300]};
const mix=(hex,to,t)=>'#'+[1,3,5].map(i=>Math.round(lerp(parseInt(hex.slice(i,i+2),16),parseInt(to.slice(i,i+2),16),t)).toString(16).padStart(2,'0')).join('');
const chipPic=[],chipAsked=[];      // the rendered chip per team; the drawn one below stands in until it is here
function askChip(i){if(chipAsked[i])return;chipAsked[i]=true;ready.then(()=>pic(`chip-${i}.webp`)).then(im=>{if(!im)return;chipPic[i]=im;const s=seatEls[i];if(s?.data)drawSeat(s.el,...s.data)})}
function drawChip(c,x,y,w,i,top){const im=chipPic[i];if(im){const h=w*im.naturalHeight/im.naturalWidth;c.drawImage(im,x-w/2,y-h*.57,w,h);return}const ry=w*.205,th=w*.15,e=ENAMEL[i],R=w/2,lo=mix(e,'#120811',.45);c.save();c.translate(x,y);
 c.beginPath();c.ellipse(0,0,R,ry,0,0,Math.PI);c.lineTo(-R,-th);c.ellipse(0,-th,R,ry,0,Math.PI,0,true);c.closePath();const g=c.createLinearGradient(-R,0,R,0);g.addColorStop(0,mix(e,'#120811',.55));g.addColorStop(.28,mix(e,'#ffffff',.18));g.addColorStop(.6,e);g.addColorStop(1,mix(e,'#120811',.62));c.fillStyle=g;c.fill();
 c.save();c.clip();c.fillStyle='#fff3df';for(let a=-1.9;a<2;a+=.62){const x0=Math.sin(a)*R,x1=Math.sin(a+.24)*R;if(Math.cos(a)>-.2){c.beginPath();c.moveTo(x0,-th+ry*Math.cos(a));c.lineTo(x1,-th+ry*Math.cos(a+.24));c.lineTo(x1,ry*Math.cos(a+.24)+1);c.lineTo(x0,ry*Math.cos(a)+1);c.fill()}}c.fillStyle='#12081140';c.fillRect(-R,ry*.45,w,ry);c.restore();
 c.translate(0,-th);c.beginPath();c.ellipse(0,0,R,ry,0,0,T);c.fillStyle=top?mix(e,'#ffffff',.12):e;c.fill();
 if(top){c.lineWidth=ry*.3;c.setLineDash([R*.30,R*.34]);c.strokeStyle='#fff3df';c.beginPath();c.ellipse(0,0,R*.88,ry*.88,0,0,T);c.stroke();c.setLineDash([]);c.beginPath();c.ellipse(0,0,R*.68,ry*.68,0,0,T);c.fillStyle=lo;c.fill();c.lineWidth=2;c.strokeStyle='#ffdfa6';c.stroke();
  c.save();c.scale(1,ry/R);c.scale(R*.045,R*.045);c.translate(-12,-12);c.fillStyle='#ffe3ae';SUITP[i]&&c.fill(SUITP[i]);c.restore()}
 c.beginPath();c.ellipse(0,0,R-.8,ry-.8,0,Math.PI*1.05,Math.PI*1.75);c.lineWidth=1.6;c.strokeStyle='#ffffffb0';c.stroke();c.restore()}
function drawSeat(cv,t,i,on,short){const c=cv.getContext('2d'),n=t.cards.length,e=ENAMEL[i];c.setTransform(SQ,0,0,SQ,0,0);c.clearRect(0,0,SW,SH);const base=214;
 const sh=c.createRadialGradient(0,0,0,0,0,1);sh.addColorStop(0,'#000000cc');sh.addColorStop(.6,'#00000070');sh.addColorStop(1,'#00000000');c.save();c.translate(SW/2,base-6);c.scale(SW*.47,24);c.fillStyle=sh;c.beginPath();c.arc(0,0,1,0,T);c.fill();c.restore();
 // the year cards, fanned in a brass stand
 const cw=70,chh=100,m=Math.min(n,10),spread=Math.min(46,m*8);c.save();c.translate(128,base-26);
 for(let k=0;k<Math.max(1,m);k++){const a=m>1?(k/(m-1)-.5)*spread:-3;c.save();c.translate(0,62);c.rotate(a*T/360);c.translate(0,-62);c.beginPath();c.roundRect(-cw/2,-chh,cw,chh,8);
  if(!n){c.setLineDash([7,6]);c.strokeStyle='#e0b07199';c.lineWidth=2;c.stroke();c.setLineDash([]);c.restore();continue}
  c.save();c.shadowColor='#0009';c.shadowBlur=7*SQ;c.shadowOffsetX=-3*SQ;const g=c.createLinearGradient(-cw/2,-chh,cw/2,0);g.addColorStop(0,'#fffaf0');g.addColorStop(1,'#dfcaae');c.fillStyle=g;c.fill();c.restore();c.lineWidth=1.8;c.strokeStyle='#c48d4e';c.stroke();c.beginPath();c.roundRect(-cw/2+5,-chh+5,cw-10,chh-10,5);c.lineWidth=1;c.strokeStyle='#c48d4e88';c.stroke();
  if(k==m-1){c.fillStyle='#5a1440';c.textAlign='center';c.textBaseline='middle';c.font=`400 ${n>9?46:56}px Shrikhand,Georgia,serif`;c.fillText(n,-1,-chh/2-6)}c.restore()}c.restore();
 // chips
 const chips=t.chips,w=104,per=6,st=chipPic[i]?w*.0667:w*.155,piles=Math.max(1,Math.ceil(Math.min(chips,18)/per));for(let p=piles-1;p>=0;p--){const cnt=clamp(chips-p*per,0,per),x=306+(p==1?64:p==2?-34:0)-(piles>1?16:0),y=base-36-(p?26:0);for(let k=0;k<cnt;k++)drawChip(c,x+((k*7)%3-1)*1.3,y-k*st,w,i,k==cnt-1)}
 if(!chips){c.beginPath();c.ellipse(306,base-36,w*.4,w*.17,0,0,T);c.setLineDash([7,6]);c.strokeStyle='#e0b07199';c.lineWidth=2;c.stroke();c.setLineDash([])}
 // name plate
 c.font='700 26px "League Spartan",system-ui,sans-serif';const name=short?'':t.name;let tw=c.measureText(name).width;if(tw>320){c.font=`700 ${26*320/tw}px "League Spartan",system-ui,sans-serif`;tw=320}
 const pw=tw+(short?50:74),x=(SW-pw)/2,y=base-22,ph=42;c.save();c.shadowColor='#000c';c.shadowBlur=9*SQ;c.shadowOffsetY=5*SQ;c.beginPath();c.roundRect(x,y,pw,ph,12);c.fillStyle='#1a0c14';c.fill();c.restore();c.beginPath();c.roundRect(x,y,pw,ph,12);c.fillStyle=brass(c,x,y,x+pw,y+ph);c.fill();c.beginPath();c.roundRect(x+3,y+3,pw-6,ph-6,9);
 const f=c.createLinearGradient(0,y,0,y+ph);if(on){f.addColorStop(0,mix(e,'#ffffff',.35));f.addColorStop(.5,e);f.addColorStop(1,mix(e,'#120811',.22))}else{f.addColorStop(0,'#3a2530');f.addColorStop(1,'#170b13')}c.fillStyle=f;c.fill();
 c.save();c.translate(x+12,y+8);c.scale(26/24,26/24);c.fillStyle=on?'#1c0a16':e;SUITP[i]&&c.fill(SUITP[i]);c.restore();c.fillStyle=on?'#1c0a16':'#f6e8d3';c.textAlign='left';c.textBaseline='middle';c.fillText(name,x+48,y+ph/2+3)}
const grow=()=>clamp(.62/Math.max(.2,C.s),1,innerWidth<1000?1.7:1.25);
function seatAt(deg){const f=Math.cos(deg*T/360),p=polar(lerp(.93,.80,(f+1)/2),deg),[x,y]=onTable(...p);return{x,y,k:perMetre(...p)/617*(f>.98?1:.92)*grow()}}
function putSeat(s){const p=seatAt(s.deg);s.el.style.transform=`translate(${(p.x-SW/2).toFixed(1)}px,${(p.y-214).toFixed(1)}px) scale(${(p.k*(s.small||1)).toFixed(4)})`;s.el.style.zIndex=Math.round(p.y);s.el.style.opacity=clamp(1.25-Math.max(0,-Math.cos(s.deg*T/360)-.55)*1.4,0,1)}
function seats(V){const N=V.teams.length;while(seatEls.length>N)seatEls.pop().el.remove();
 V.teams.forEach((t,i)=>{let s=seatEls[i];const k=((i-(V.turn||0))%N+N)%N,want=(SLOTS[N]||SLOTS[6])[k]||0;if(!s){s=seatEls[i]={el:canvas('s-seat',cast,SW*SQ,SH*SQ),deg:want,to:want,sig:''};putSeat(s);askChip(i)}
  const short=N>3&&k>0,sig=[t.name,t.chips,t.cards.length,k==0,short].join('|');s.small=short?.86:1;if(sig!==s.sig){s.sig=sig;s.data=[t,i,k==0,short];drawSeat(s.el,...s.data)}
  let to=want;while(to>s.to+.01)to-=360;while(to<s.to-359.9)to+=360;if(Math.abs(to-s.to)>.01){s.from=s.deg;s.to=to;s.t0=now();s.ms=still?0:900+Math.min(700,Math.abs(to-s.from)*3);
   task(t=>{if(s.to!==to)return false;const p=s.ms?clamp((t-s.t0)/s.ms,0,1):1,e=p<.5?4*p*p*p:1-(2-2*p)**3/2;s.deg=lerp(s.from,s.to,e);if(p>=1)s.deg=s.to=((s.to%360)+360)%360;putSeat(s);return p<1})}
  else putSeat(s)})}
function seat(i){const s=seatEls[i],p=seatAt(s?s.to:0),[x,y]=toWindow([p.x,p.y-30*p.k]),[cx,cy]=toWindow([p.x+80*p.k,p.y-70*p.k]),[kx,ky]=toWindow([p.x-92*p.k,p.y-80*p.k]);return{x,y,s:p.k*C.s,chips:{x:cx,y:cy},cards:{x:kx,y:ky}}}

/* ---------- Sterling ---------- */
let poseName='idle',poseShown=null,cur=null,changing=false;
const poseFile=n=>POSES[n]&&have.has(`sterling-${n}.webp`)?n:'idle',box=o=>{const xs=o.map(p=>p[0]),ys=o.map(p=>p[1]);return[Math.min(...xs),Math.min(...ys),Math.max(...xs),Math.max(...ys)]};
function pose(name){poseName=name;if(world.dataset.on)changePose()}
function makePose(img,n){const J=POSES[n],[x0,y0,x1,y1]=J.crop,p=el('s-pose');Object.assign(p.style,{left:x0+'px',top:y0+'px',width:x1-x0+'px',height:y1-y0+'px'});img.className='s-main';p.append(img);p.dataset.pose=n;
 if(J.card&&(n=='offer'||n=='reveal')){const c=canvas('s-card',p,300,420);c.style.transform=css3d(homography(J.card.map(([x,y])=>[x-x0,y-y0])),300,420);p.card=c}
 if(J.visor?.outline){const f=canvas('s-dusk',p,700,Math.round(700*(y1-y0)/(x1-x0))),k=f.getContext('2d'),z=700/(x1-x0),[a,b,c,d]=box(J.visor.outline);k.drawImage(img,0,0,f.width,f.height);k.globalCompositeOperation='source-in';k.fillStyle='#0a0409';k.fillRect(0,0,f.width,f.height);
  k.globalCompositeOperation='destination-out';k.translate(((a+c)/2-x0)*z,((b+d)/2-y0+26)*z);k.scale(1,1.3);const R=(c-a)*z,g=k.createRadialGradient(0,0,0,0,0,R);g.addColorStop(0,'#000000c8');g.addColorStop(.38,'#00000090');g.addColorStop(.7,'#00000030');g.addColorStop(1,'#00000000');k.fillStyle=g;k.fillRect(-R,-R,2*R,2*R);p.halo=J.halo&&makeHalo(p,J);p.vis=makeVisor(p,J)}return p}
/* his halo counts you down: light runs once round it while the ring spins, and closes the circle as the year lands */
function makeHalo(p,J){const[x0,y0]=J.crop,[cx,cy]=J.halo.centre,[a,b,c,d]=box(J.visor.outline),R=270,k=canvas('s-halo',p,R*2,R*2);Object.assign(k.style,{left:cx-R-x0+'px',top:cy-R-y0+'px'});return{c:k,g:k.getContext('2d'),R,h:J.halo,hx:(a+c)/2-cx+R+4,hy:(b+d)/2-cy+R-12}}
let haloAt=0;function drawHalo(p,f){const o=p.halo;if(!o)return;const{g,R,h}=o,[rx,ry]=h.radii,tilt=(h.angle||0)*T/360,a0=-T/4,end=a0+f*T;g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,R*2,R*2);if(f<=0)return;g.save();g.translate(R,R);g.rotate(tilt);g.lineCap='round';
 for(const[w,c]of[[46,'#ffb45c14'],[30,'#ffb45c30'],[17,'#ffcb86'],[8,'#fff4dc']]){g.beginPath();g.ellipse(0,0,rx,ry,0,a0,end);g.lineWidth=w;g.strokeStyle=c;g.stroke()}
 if(f<1){const x=rx*Math.cos(end),y=ry*Math.sin(end),q=g.createRadialGradient(x,y,0,x,y,44);q.addColorStop(0,'#fff');q.addColorStop(.25,'#ffeccb');q.addColorStop(1,'#ffb45c00');g.fillStyle=q;g.fillRect(x-44,y-44,88,88)}
 g.restore();g.globalCompositeOperation='destination-out';g.beginPath();g.ellipse(o.hx,o.hy,92,158,0,0,T);g.fill();g.globalCompositeOperation='source-over'}      // it passes behind his head
function halo(f){haloAt=f;for(const p of breath.children)drawHalo(p,f)}
async function changePose(){if(changing)return;const want=poseName,n=poseFile(want);if(want===poseShown)return;
 if(cur?.dataset.pose===n){poseShown=want;nod(want);drawHand();return}
 changing=true;const img=await pic(`sterling-${n}.webp`);if(img){const p=makePose(img,n),old=cur;cur=p;breath.append(p);drawHalo(p,haloAt);drawHand();redrawVisor();
  if(old){if(still)scrap(old);else{dealer.classList.add('xf');nod(want);const o={duration:hit()?150:300,easing:'ease-in-out',fill:'both'},a=p.animate([{opacity:0},{opacity:1}],o),b=old.animate([{opacity:1},{opacity:0}],o);await b.finished.catch(()=>{});scrap(old);a.cancel();dealer.classList.remove('xf')}}}
 poseShown=want;changing=false;if(poseName!==want)changePose()}
// weight: he drops into every new pose and settles
const NOD={win:[-14,1.02],burn:[8,.988],think:[4,.994],offer:[-6,1.008],pick:[-5,1.006],reveal:[-9,1.012],clip:[6,1.012]};
function nod(n){if(still)return;const[y,s]=NOD[n]||[3,.996];dealer.animate([{transform:'none'},{transform:`translateY(${y}px) scale(${s})`,offset:.32,easing:'ease-in-out'},{transform:`translateY(${-y*.22}px) scale(${1+(1-s)*.25})`,offset:.68,easing:'ease-in-out'},{transform:'none'}],{duration:760,easing:'cubic-bezier(.2,.8,.4,1)'})}
async function drawHand(){const c=cur?.card;if(!c)return;const k=c.getContext('2d'),n=view.cat&&view.phase!='reveal'&&`card-${CATMOOD[view.cat]}-tall.webp`,img=n?await pic(n):null;k.clearRect(0,0,300,420);if(img)k.drawImage(img,0,0,300,420)}
function hand(){const J=POSES[poseFile(poseName)],q=J?.card,p=q?[(q[0][0]+q[2][0])/2,(q[0][1]+q[2][1])/2]:[1226,742],[x,y]=toWindow(p);return{x,y}}
function visorRect(){const J=POSES[poseFile(poseName)]||POSES.idle,[a,b,c,d]=box(J.visor.outline),[x,y]=toWindow([a,b]);return new DOMRect(x,y,(c-a)*C.s,(d-b)*C.s)}

/* ---------- light in the visor: an LED panel behind the glass, mapped to its shape ---------- */
const FONT={};` 0000000000|!00005F0000|?0201510906|03E4141413E|100427F4000|24261514946|32141454B31|41814127F10|52745454539|63C4A494930|70171090503|83649494936|9064949291E|A7E1111117E|B7F49494936|C3E41414122|D7F4141221C|E7F49494941|F7F09090901|G3E4149497A|H7F0808087F|I00417F4100|J2040413F01|K7F08142241|L7F40404040|M7F020C027F|N7F0408107F|O3E4141413E|P7F09090906|Q3E4151215E|R7F09192946|S4649494931|T01017F0101|U3F4040403F|V1F2040201F|W3F4038403F|X6314081463|Y0708700807|Z6151494543|.0060600000|-0808080808|+08083E0808|:0036360000|'0005030000|*2A1C7F1C2A`.split('|').forEach(s=>FONT[s[0]]=s.slice(1).match(/../g).map(h=>parseInt(h,16)));
const COLS=25,ROWS=7,VQ=3;      // four digits across; the seven rows sit between the brow and the notch for his nose, so no digit loses its foot
function makeVisor(p,J){const[x0,y0]=J.crop,b=box(J.visor.outline),pad=26,X=b[0]-pad,Y=b[1]-pad,w=b[2]-b[0]+2*pad,h=b[3]-b[1]+2*pad,c=canvas('s-visor',p,Math.round(w*VQ),Math.round(h*VQ));Object.assign(c.style,{left:X-x0+'px',top:Y-y0+'px',width:w+'px',height:h+'px'});
 const path=new Path2D();J.visor.outline.forEach(([x,y],i)=>path[i?'lineTo':'moveTo']((x-X)*VQ,(y-Y)*VQ));path.closePath();
 const m=homography(J.visor.quad),k=c.getContext('2d'),cells=new Map(),uv=J.visor.outline.map(([x,y])=>{const A=m.a-m.g*x,B=m.b-m.h*x,D=m.d-m.g*y,E=m.e-m.h*y,q=A*E-B*D;return[((x-m.c)*E-(y-m.f)*B)/q,((y-m.f)*A-(x-m.c)*D)/q]}),mid=uv.filter(([u])=>u>.12&&u<.88);
 let top=Math.max(...mid.filter(q=>q[1]<.4).map(q=>q[1]),-.2)+.035,low=Math.min(...mid.filter(q=>q[1]>.4).map(q=>q[1]),1.1)-.045;if(!(low-top>.35)){top=0;low=1}const rh=(low-top)/ROWS;
 for(let r=-2;r<ROWS+6;r++)for(let q=-6;q<COLS+6;q++){const u=(q+.5)/COLS,v=top+(r+.5)*rh,[x,y]=through(m,u,v),[x2,y2]=through(m,u+1/COLS,v),[x3,y3]=through(m,u,v+rh),cx=(x-X)*VQ,cy=(y-Y)*VQ,cw=Math.hypot(x2-x,y2-y)*VQ,ch=Math.hypot(x3-x,y3-y)*VQ;
  if([[0,0],[-.5,-.5],[.5,-.5],[.5,.5],[-.5,.5]].every(([a,b])=>k.isPointInPath(path,cx+a*cw*1.0,cy+b*ch*1.0)))cells.set(q+','+r,[cx,cy,cw,ch])}
 const s=document.createElement('canvas');s.width=Math.ceil(c.width/5);s.height=Math.ceil(c.height/5);return{c,k,path,cells,soft:s,sk:s.getContext('2d')}}
const vis={mode:'off',text:'',old:'',swap:0,since:0,colour:null,look:0,lookY:0,toX:0,toY:0,eyes:'open',shut:0,bars:new Float32Array(COLS+12),
 kick(step,level){const at=(step+.5)/16*COLS+6;for(let i=0;i<this.bars.length;i++){const d=Math.abs(i-at);this.bars[i]=Math.max(this.bars[i],(1.1+level*.75)*Math.exp(-d*d/5)+(step%4==0?.9:.35)*Math.exp(-((i-this.bars.length/2)**2)/60))}}};
const visHue=()=>vis.colour||(view.cat&&view.phase!='pick'?CATHUE[view.cat]:'#ffa13d');
function lit(t){const on=new Map(),put=(q,r,v=1)=>{const k=q+','+r;if(!(on.get(k)>v))on.set(k,v)};
 if(vis.mode=='meter'){const quiet=t-lastBeat>700;for(let i=0;i<vis.bars.length;i++){let v=vis.bars[i]*=.80;const idle=.45+.5*Math.sin(t*.0021+i*.55)*Math.sin(t*.0013-i*.31);v=Math.max(v,quiet?idle*1.2:idle*.7);const q=i-6,n=clamp(v,0,3.4);for(let r=0;r<=3;r++){const f=clamp(n-r+.35,0,1);if(f>.05){put(q,3-r,f);put(q,3+r,f)}}}}
 else if(vis.mode=='text'||vis.mode=='years'){const str=vis.mode=='years'?String(spin?named(Math.floor(yearAt(spin.at(t))+.5)):target??'?'):vis.text,len=str.length*6-1,run=len>COLS+1,x0=run?COLS-Math.floor((t-vis.since)/62)%(len+COLS+4):Math.floor((COLS-len)/2),p=vis.mode=='years'?1:clamp((t-vis.swap)/150,0,1);
  const word=(w,dy)=>[...w].forEach((ch,i)=>{const same=vis.old.length==str.length&&vis.old[i]===str[i];if(same&&dy>0)return;const off=same?0:dy,f=FONT[ch.toUpperCase()]||FONT[' '];f.forEach((bits,q)=>{for(let r=0;r<7;r++)if(bits>>r&1){const y=r+Math.round(off);if(y>=-1&&y<=7)put(x0+i*6+q,y)}})});
  if(run||p>=1||vis.quick)word(str,0);else{word(str,-(1-p)*9);if(vis.old.length==str.length)word(vis.old,p*9)}}
 else if(vis.mode=='eyes'){const shut=t<vis.shut,e=vis.eyes,lx=Math.round(vis.look),ly=Math.round(vis.lookY);for(const side of[-1,1]){const cx=12+side*7+lx,w=e=='wide'?4:3,wink=e=='wink'&&side>0;for(let q=-w;q<=w;q++)for(let r=0;r<9;r++){const y=r-4+ly,ax=Math.abs(q)/(w+.4);let v=0;
   if(shut||e=='shut'||wink)v=y==0;else if(e=='happy')v=Math.abs(y-(Math.abs(q)*.95-1.6))<.95;else{v=ax**2.6+(Math.abs(y)/(e=='wide'?4.4:3.4))**2.6<=1.02;if(e=='narrow')v=v&&y>=-.4-side*q*.55}      // narrow: a lid that slants down toward the nose
   if(v)put(cx+q,r)}}}
 return on}
function redrawVisor(){for(const p of breath.children)if(p.vis)drawVisor(p.vis,now())}
const tints={},tintOf=h=>tints[h]??=[mix(h,'#ffffff',.62),h];
function drawVisor(v,t){const{c,k,cells}=v,[hot,col]=tintOf(visHue());k.clearRect(0,0,c.width,c.height);if(vis.mode=='off')return;const on=lit(t);
 k.fillStyle=col;k.globalAlpha=.085;for(const[x,y,w,q]of cells.values())k.fillRect(x-w*.33,y-q*.33,w*.66,q*.66);
 for(const[key,a]of on){const b=cells.get(key);if(!b)continue;const[x,y,w,q]=b;k.globalAlpha=a;k.fillStyle=col;k.fillRect(x-w*.43,y-q*.43,w*.86,q*.86);k.globalAlpha=a*.92;k.fillStyle=hot;k.fillRect(x-w*.27,y-q*.27,w*.54,q*.54)}
 k.globalAlpha=1;const s=v.sk,S=v.soft,g=9;s.globalCompositeOperation='copy';s.imageSmoothingQuality='high';s.drawImage(c,0,0,S.width,S.height);k.save();k.globalCompositeOperation='lighter';k.imageSmoothingQuality='high';k.globalAlpha=.75;k.drawImage(S,0,0,c.width,c.height);k.globalAlpha=.35;k.drawImage(S,-g,-g,c.width+2*g,c.height+2*g);k.restore()}
let visT=0,visOn=false;
function visorLoop(t){if(vis.mode=='eyes'&&vis.moving){vis.look+=(vis.toX-vis.look)*.3;vis.lookY+=(vis.toY-vis.lookY)*.3;if(Math.abs(vis.toX-vis.look)+Math.abs(vis.toY-vis.lookY)<.2){vis.look=vis.toX;vis.lookY=vis.toY;vis.moving=false}}
 const live=!still&&(vis.mode=='meter'||(vis.mode=='text'&&(vis.text.length>4||t-vis.swap<220))||(vis.mode=='eyes'&&(vis.moving||t<vis.shut+80)));
 if(!live){visOn=false;redrawVisor();return false}if(t-visT>(vis.mode=='meter'?48:30)){visT=t;redrawVisor()}return true}
const stir=()=>{if(!visOn){visOn=true;task(visorLoop)}};
const LOOK={left:[-3,0],right:[3,0],up:[0,1],down:[0,-1],centre:[0,0],center:[0,0]};let blinkT=0;
function glance(d){const[x,y]=LOOK[d]||LOOK.centre;vis.toX=x;vis.toY=y;if(still){vis.look=x;vis.lookY=y}else vis.moving=true;stir()}
function blink(){clearTimeout(blinkT);if(still)return;blinkT=setTimeout(()=>{if(vis.mode!='eyes')return;vis.shut=now()+120;stir();if(!vis.held&&Math.random()<.55){const d=['left','right','centre','up'][Math.random()*4|0];glance(d);if(d!='centre')setTimeout(()=>vis.mode=='eyes'&&!vis.held&&glance('centre'),900)}blink()},1800+Math.random()*3400)}
function visor(o={}){if(typeof o=='string')o={mode:o};const m=o.mode||'text',was=vis.mode;if(o.colour!==undefined)vis.colour=o.colour;else if(m!=was)vis.colour=null;
 if(m=='text'){let s=String(o.text??'');if(s=='?')s='???';if(s!==vis.text||was!='text'){vis.quick=now()-vis.swap<120;vis.old=was=='text'?vis.text:'';vis.swap=vis.since=now();vis.text=s}}
 vis.mode=m;if(m=='eyes'){vis.eyes=o.eyes||'open';vis.held=!!o.look;glance(o.look||'centre');blink()}stir()}

/* ---------- outside the windows ---------- */
const SHIP='<svg viewBox="-10 0 250 110" width="250" height="110"><defs><linearGradient id="sh1" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#fff6e6"/><stop offset=".38" stop-color="#d9b88f"/><stop offset=".5" stop-color="#4a2433"/><stop offset=".62" stop-color="#e8b87a"/><stop offset="1" stop-color="#6d3b22"/></linearGradient><linearGradient id="sh2" x1="1" y1="0" x2="0" y2="0"><stop stop-color="#ffcf7a"/><stop offset="1" stop-color="#ffcf7a" stop-opacity="0"/></linearGradient></defs><path class="s-flame" d="M52 62L-4 54V74L52 70z" fill="url(#sh2)"/><path d="M58 52L34 22 66 30 96 48zM58 74L40 94 78 80z" fill="#a34a2a"/><path d="M50 56Q92 34 150 40Q206 46 232 64Q200 82 140 84Q88 84 50 74z" fill="url(#sh1)"/><path d="M112 42Q126 18 156 24Q178 30 184 48Q150 38 112 42z" fill="#2b1c3a"/><path d="M122 38Q134 24 154 28" stroke="#fff" stroke-opacity=".6" stroke-width="3" fill="none"/><rect x="128" y="6" width="34" height="14" rx="4" fill="#ffd98f"/><circle cx="92" cy="62" r="5" fill="#ffe7b0"/><circle cx="112" cy="61" r="5" fill="#ffe7b0"/><circle cx="132" cy="61" r="5" fill="#ffe7b0"/><circle cx="222" cy="64" r="5" fill="#fff7dc"/></svg>';
let wonderT=0;function wonder(){clearTimeout(wonderT);if(still)return;wonderT=setTimeout(()=>{if(!asleep&&shown&&view.phase!='lobby')Math.random()<.68?comet():ship();wonder()},16000+Math.random()*26000)}
function comet(){const e=el('s-comet',life),y=170+Math.random()*170,x=-100+Math.random()*1200,d=Math.random()<.5?1:-1,a=8+Math.random()*16;e.animate([{transform:`translate(${x+1300*(d<0)}px,${y-120}px) rotate(${d>0?a:180-a}deg) scale(.4)`,opacity:0},{opacity:1,offset:.2},{opacity:1,offset:.6},{transform:`translate(${x+(d>0?1700:-400)}px,${y+210}px) rotate(${d>0?a:180-a}deg) scale(1)`,opacity:0}],{duration:3200+Math.random()*1800,easing:'cubic-bezier(.3,.1,.6,1)'}).onfinish=()=>e.remove()}
function ship(){const e=el('s-ship',life);e.innerHTML=SHIP;const y=330+Math.random()*150,d=Math.random()<.5?1:-1;e.animate([{transform:`translate(${d>0?-260:3140}px,${y}px) scale(${d*.72},.72) rotate(-4deg)`},{transform:`translate(${d>0?3140:-260}px,${y-110}px) scale(${d*.72},.72) rotate(-4deg)`}],{duration:30000}).onfinish=()=>e.remove()}

/* ---------- putting the picture up ---------- */
let lobbyFile=null,building=null;
async function lobbyArt(){const tall=innerWidth/innerHeight<.8,f=tall?first('lobby-tall.webp','lobby.webp'):first('lobby.webp','lobby-tall.webp');if(!f||f===lobbyFile)return;lobbyFile=f;const i=await pic(f);if(!i||f!==lobbyFile)return;const p=el('s-key'),old=[...lobbyIn.children];p.append(i);p.dataset.file=f;lobbyIn.append(p);fitLobby();if(!still)await p.animate([{opacity:0},{opacity:1}],{duration:700,easing:'ease-out'}).finished.catch(()=>{});old.forEach(o=>o.remove())}
// where he is in each lobby picture, as fractions of it: [middle, top of the halo, lowest part that matters, width of him]
const LOBBY={'lobby.webp':[.7,.375,1,.3],'lobby-tall.webp':[.5,.268,.79,.4]};
// he stands in whatever room the wordmark and the form leave: between them on a phone, beside them on a wide window
function fitLobby(){const p=lobbyIn.lastChild,i=p?.firstChild;if(!i)return;const w=i.naturalWidth,h=i.naturalHeight,VW=innerWidth,VH=innerHeight,m=clamp(VW*.03,10,26),L=$('lobby'),up=L?.scrollTop||0,rect=q=>{const r=L?.querySelector(q)?.getBoundingClientRect();return r&&r.width>9?r:null},wm=rect('.wordmark'),fm=rect('.form'),[cx,top,foot,wide]=GEO.lobby?.[p.dataset.file]||LOBBY[p.dataset.file];
 let F=[0,0,VW,VH],kind='full';if(wm&&fm){const T=wm.bottom+up,ft=fm.top+up;if(ft>VH*.33)F=[-VW*.06,T+4,VW*1.06,Math.max(ft-10,T+90)],kind='above';else if(fm.left>VW*.3)F=[0,Math.max(T+6,VH*.36),fm.left,VH*.92],kind='left';else F=[fm.right,VH*.24,VW,VH*.93],kind='right'}
 let s=Math.min((F[3]-F[1])/((foot-top)*h),(F[2]-F[0])/(wide*w)),X=(F[0]+F[2])/2,Y=(F[1]+F[3])/2;if(kind=='right'||kind=='full')s=Math.max(s,(VW+2*m)/w,(VH+2*m)/h);else s=kind=='above'?Math.max(s,(VW+2*m)/w):(VH+m-F[1])/((1-top)*h);
 let x=X-cx*w*s,y=Y-(top+foot)/2*h*s;if(kind!='right'&&kind!='full')y=F[1]-top*h*s;if(y>-m)y=-m;if(x>-m)x=-m;if(kind=='right'||kind=='full'){x=Math.max(x,VW+m-w*s);y=Math.max(y,VH+m-h*s)}
 Object.assign(p.style,{width:w+'px',height:h+'px',transform:`translate(${x.toFixed(1)}px,${y.toFixed(1)}px) scale(${s.toFixed(5)})`});
 const R=x+w*s,B=y+h*s,g=[];if(B<VH+m)g.push(`linear-gradient(180deg,#12081100 ${Math.min(F[3]-6,B-90)}px,#120811 ${B-16}px)`);if(R<VW+m)g.push(`linear-gradient(90deg,#12081100 ${Math.min(F[2],R-120)}px,#120811 ${R-16}px)`);veil.style.background=g.join()||'none'}
function build(){return building??=ready.then(async()=>{world.dataset.on='1';const[g]=await Promise.all([pic('galaxy.jpg'),changeRoom(),changeRing(),changePose()]);
 if(g){const G=GEO.galaxy||{x:-357,y:-17,w:3594,h:1498};g.className='s-galaxy';Object.assign(g.style,{left:G.x+'px',top:G.y+'px',width:G.w+'px',height:G.h+'px'});galIn.prepend(g)}plane.style.transform=css3d(TM,P,P);drawShadows();drawChase();drawTicks();placeNotch();
 pic(first('table-ring-dim.webp','table-ring.webp')).then(i=>i&&smearRing(i));pic('fore.webp').then(i=>i&&fore.append(i));
 if(document.fonts?.load)Promise.all([document.fonts.load('400 40px Shrikhand','1984'),document.fonts.load('700 26px "League Spartan"','Team')]).then(()=>{seatEls.forEach(s=>s.data&&drawSeat(s.el,...s.data));if(+flag.style.opacity&&target!=null)plaque(target)},()=>{});
 wonder();later()})}
function placeNotch(){drawNotch();notch.style.transform=css3d(homography([[-NX,NY0],[NX,NY0],[NX,NY1],[-NX,NY1]].map(p=>onTable(...p))),NW,NH);Object.assign(flag.style,{left:onTable(0,-1.2)[0]-160+'px',top:'1290px'})}
function smearRing(img){const c=ringBlur.getContext('2d'),n=30;c.clearRect(0,0,512,512);c.translate(256,256);c.globalAlpha=1.5/n;c.globalCompositeOperation='lighter';for(let i=0;i<n;i++){c.save();c.rotate((i/n-.5)*.62);c.drawImage(img,-256,-256,512,512);c.restore()}c.setTransform(1,0,0,1,0,0)}
function drawTicks(){if(!ticks)return;const c=ticks.getContext('2d'),S=1400,k=S/2.5;c.clearRect(0,0,S,S);c.translate(S/2,S/2);c.strokeStyle='#e6bd83';c.lineCap='round';for(let i=0;i<75;i++){const five=i%5==0;c.save();c.rotate(i*DEG*T/360);c.lineWidth=five?5:2.6;c.beginPath();c.moveTo(0,1.122*k);c.lineTo(0,(five?1.152:1.14)*k);c.stroke();c.restore()}c.setTransform(1,0,0,1,0,0)}
function drawChase(){const c=chaser.getContext('2d'),k=512/2.5;c.clearRect(0,0,512,512);c.translate(256,256);for(let i=0;i<4;i++){c.save();c.rotate(i*T/4+T/128);const g=c.createRadialGradient(0,-.80*k,0,0,-.80*k,.19*k);g.addColorStop(0,'#fff6e8');g.addColorStop(.22,'#ffd2a0d8');g.addColorStop(.5,'#ff9a5470');g.addColorStop(1,'#ff7a3000');c.fillStyle=g;c.fillRect(-.2*k,-1*k,.4*k,.4*k);c.restore()}c.setTransform(1,0,0,1,0,0)}
// everything else is fetched when the browser is idle, one at a time
const idle=f=>window.requestIdleCallback?requestIdleCallback(f,{timeout:3000}):setTimeout(f,400);let queued=false;
function later(){if(queued)return;queued=true;const M=['film','product','pop'],L=['sterling-offer.webp','room-dim.webp','sterling-think.webp','sterling-pick.webp',...M.map(m=>`room-${m}.webp`),'sterling-reveal.webp','sterling-win.webp','sterling-burn.webp','room-win.webp','sterling-clip.webp',...M.map(m=>`card-${m}-tall.webp`),...M.map(m=>`table-ring-${m}.webp`)].filter(n=>have.has(n));const next=()=>{const n=L.shift();if(n)(LITE?fetch(where(n)).then(r=>r.blob()).catch(()=>{}):fetchPic(n)).then(()=>idle(next))};idle(next)}
function showLobby(){if(root.dataset.view!='lobby'){root.dataset.view='lobby';shown=false;idleAnim?.cancel();idleAnim=null;setTimeout(()=>{if(root.dataset.view=='lobby')world.style.visibility='hidden'},900)}ready.then(lobbyArt).then(()=>idle(build))}
async function showWorld(){if(root.dataset.view=='world')return;root.dataset.view='world';world.style.visibility='';await build();if(root.dataset.view!='world')return;aim(camName,0);shown=true;root.classList.add('up');
 if(!still)cam.animate([{transform:css2({s:C.s*.93,x:lerp(C.x,innerWidth/2,.07),y:lerp(C.y,innerHeight/2,.07)})},{transform:css2(C)}],{duration:1500,easing:'cubic-bezier(.16,.7,.2,1)'});
 if(target==null)idleRing();setTimeout(()=>{if(root.dataset.view=='world'){[...lobbyIn.children].forEach(scrap);lobbyFile=null}},1100)}

/* ---------- what the game tells us ---------- */
let state='',offerT=0,clipT=0,rz=0;
function update(V){view=V;nap();if(V.pad){root.dataset.view='pad';world.style.visibility='hidden';return}
 if(V.phase=='lobby'){state='';full=false;root.classList.remove('up');shade.style.opacity=0;fitLobby();showLobby();return}
 if(V.hush)landT||root.classList.add('hush');else if(V.phase!='reveal')root.classList.remove('hush');
 const k=[V.phase,!!V.hush,V.cat,V.turn,V.spin,V.res?[V.res.ok,V.res.st]:''].join('|');if(k!==state){state=k;byDefault(V)}else look();seats(V);showWorld()}
// what each moment looks like unless Moments says otherwise; applied once, when the moment begins
function byDefault(V){clearTimeout(offerT);const small=innerWidth<1000||innerHeight<600;if(V.hush){camera('table');return}full=false;
 if(V.phase!='reveal'&&V.phase!='over'){landT=0;halo(0);plaque(null);notch.classList.remove('lit');target=null;lamps=false;if(!spin)idleRing()}
 if(V.phase=='pick'){mood('house');pose('pick');visor({mode:'eyes'});camera('wide')}
 else if(V.phase=='deal'){mood(CATMOOD[V.cat]||'house');pose('offer');visor({mode:'text',text:'?'});camera(small?'close':'lean');offerT=setTimeout(()=>{if(view.phase=='deal'&&poseName=='offer'){pose('idle');visor({mode:'meter'})}},3200)}
 else if(V.phase=='steal'){mood(CATMOOD[V.cat]||'house');pose('think');visor({mode:'eyes',eyes:'narrow'});camera('table')}
 else if(V.phase=='reveal'&&V.res){const good=V.res.ok||V.res.st!=null;if(V.year!=null&&(target!==V.year||!+flag.style.opacity)&&!spin)settleOn(V.year);mood(good?'win':'house');pose(good?'win':'burn');visor({mode:'text',text:String(V.year??''),colour:good?'#ffc65c':null});camera('table')}
 else if(V.phase=='over'){mood('win');pose('win');visor({mode:'eyes',eyes:'happy'});camera('wide')}}
let before=null;function clip(on){clearTimeout(clipT);if(on){before=[poseName,vis.mode,vis.text,vis.colour];pose('clip');visor({mode:'meter'});clipT=setTimeout(()=>{covered=true;nap()},2600);return}
 covered=false;nap();if(before){const[p,m,x,c]=before;before=null;if(poseName=='clip'){pose(p=='offer'?'idle':p);visor({mode:m,text:x,colour:c})}}}
addEventListener('resize',()=>{cancelAnimationFrame(rz);rz=requestAnimationFrame(()=>{if(view.phase=='lobby'){lobbyArt();fitLobby();return}aim(camName,0);seatEls.forEach(putSeat)})});
if(window.ResizeObserver){if($('scene'))new ResizeObserver(()=>{if(shown)look()}).observe($('scene'));const f=document.querySelector('#lobby .form'),o=new ResizeObserver(()=>view.phase=='lobby'&&fitLobby());f&&o.observe(f);document.fonts?.ready.then(()=>view.phase=='lobby'&&fitLobby())}
return{update,mood,pose,visor,spinTo,camera,beat,visorRect,clip,seat,hand,run,ringYear:()=>yearAt(ringNow()),year:()=>Math.round(yearAt(ringNow())),skip:()=>spin?.skip(),ready,has:n=>have.has(n),on:(n,f)=>{(heard[n]??=[]).push(f)},
 _debug:{comet,ship,vis,settleOn,get C(){return C}}}})();
