{
let role='local',me=null,peer=null,conns=[],up=null,drag=null,stealFor=null,seen='',shown='';   // shown: the reveal whose answer is already out

let S={phase:'lobby',teams:[{name:'Team 1',chips:3,cards:[]},{name:'Team 2',chips:3,cards:[]}],target:10,turn:0,spin:0,used:[],cur:null,pos:0,bets:{},res:null,dc:false,room:null};

const snap=()=>{Sound.play('tap');try{navigator.vibrate?.(8)}catch{}};
let tt;const toast=m=>{$('toast').textContent=m;$('toast').hidden=false;clearTimeout(tt);tt=setTimeout(()=>$('toast').hidden=true,2800)};

/* ---------- rules ---------- */
const card=id=>CARDS[id],T=()=>S.teams[S.turn];
const line=()=>T().cards.filter(i=>i!==S.cur).sort((a,b)=>card(a).y-card(b).y||a-b);
const DECK=CARDS.filter(k=>HOSTED||k.a);
const left=c=>DECK.filter(k=>k.c==c&&!S.used.includes(k.id));
const draw=c=>{const pool=c?left(c):DECK.filter(k=>!S.used.includes(k.id));if(!pool.length)return null;const k=pool[Math.random()*pool.length|0];S.used.push(k.id);return k.id};
const fits=(L,p,y)=>(p==0||card(L[p-1]).y<=y)&&(p==L.length||card(L[p]).y>=y);
const pickup=c=>{const id=draw(c);if(id==null)return false;S.cur=id;S.pos=Math.ceil(line().length/2);S.bets={};S.res=null;S.phase='deal';return true};
function apply(a,from=null){
 const mine=from==null||from===S.turn;
 if(a.t=='name'&&S.phase=='lobby'&&S.teams[a.i])S.teams[a.i].name=String(a.v).slice(0,18)||S.teams[a.i].name;
 else if(a.t=='cat'&&S.phase=='pick'&&mine){let c=a.c;S.dc=c=='x';if(c=='x'){const o=Object.keys(CATS).filter(k=>left(k).length);c=o[Math.random()*o.length|0]}S.cat=c;pickup(c)}
 else if(a.t=='pos'&&S.phase=='deal'&&mine)S.pos=Math.max(0,Math.min(line().length,a.p|0));
 else if(a.t=='swap'&&S.phase=='deal'&&mine&&T().chips>0&&left(S.cat).length){T().chips--;pickup(S.cat)}
 else if(a.t=='lock'&&S.phase=='deal'&&mine){S.phase='steal';Sound.play('lock');if(S.teams.length<2)return apply({t:'show'})}
 else if(a.t=='bet'&&S.phase=='steal'){const i=from==null?a.i:from;if(i!==S.turn&&S.teams[i]?.chips>0&&S.bets[i]==null&&a.p!==S.pos&&a.p>=0&&a.p<=line().length&&!Object.values(S.bets).includes(a.p)){S.bets[i]=a.p;S.teams[i].chips--;Sound.play('chip')}}
 else if(a.t=='show'&&S.phase=='steal'&&mine){const L=line(),y=card(S.cur).y,ok=fits(L,S.pos,y);let st=null;
  if(ok){T().cards.push(S.cur);if(S.dc)T().chips++}else{const w=Object.keys(S.bets).find(i=>fits(L,S.bets[i],y));if(w!=null){st=+w;S.teams[st].cards.push(S.cur)}}
  let at=S.pos;if(!ok){at=L.findIndex(i=>card(i).y>y);if(at<0)at=L.length}
  S.res={ok,st,at};S.phase='reveal'}
 else if(a.t=='next'&&S.phase=='reveal'&&mine){const best=Math.max(...S.teams.map(t=>t.cards.length));if(best>=S.target||S.used.length>=DECK.length){S.phase='over'}else{S.turn=(S.turn+1)%S.teams.length;S.spin++;S.phase='pick'}S.cur=null;S.res=null;S.bets={}}
 else if(a.t=='play'&&mine&&S.cur!=null){openVideo();return}
 else return;
 stealFor=null;sync()}
function act(a){if(role=='pad'){if(a.t=='pos')S.pos=a.p;if(up?.open)up.send(a);else toast('Reconnecting to the table…');if(a.t=='pos')render()}else apply(a)}
let old=null;   // the unfinished game the lobby can resume
const store=()=>{try{localStorage.timeTable=JSON.stringify(S.phase=='lobby'&&old?old:S)}catch{}};
function toLobby(){closeVideo();if(S.phase!='over')old=JSON.parse(JSON.stringify(S));S.phase='lobby';sync()}
$('stay').onclick=()=>$('leave').close();$('go').onclick=()=>{$('leave').close();toLobby()};
function sync(){store();conns.forEach(c=>c.open&&c.send({S}));render()}

/* ---------- render ---------- */
const els=new Map();
const key=()=>S.phase+S.turn+S.cur,veiled=()=>S.phase=='reveal'&&shown!==key(),phase=()=>veiled()?'steal':S.phase;   // what players may see right now
const seats=()=>veiled()?S.teams.map((t,i)=>({...t,cards:t.cards.filter(c=>c!==S.cur),chips:t.chips-(S.res.ok&&S.dc&&i==S.turn?1:0)})):S.teams;   // scores, without giving the result away
function face(el,id,cur){const k=card(id),hide=cur&&phase()!='reveal';el.innerHTML=`${hide?art(k.c):''}<div class="h"><span class="y">${hide?'?':k.y}</span><span class="n">${hide?MYST[k.c]:esc(k.n)}</span>${hide?'':ICON[k.c]}</div><div class="b"><span>${hide?'':CATS[k.c]}</span><span class="t"></span></div>`;el.dataset.f=(cur?'c':'')+(hide?'h':'')}
const canPlay=()=>role!='pad'||me===S.turn;
function layout(){const box=$('line'),H=box.clientHeight,L=line(),n=L.length,cur=S.cur,at=phase()=='reveal'?S.res.at:S.pos,ex=cur!=null?30:0,m=Math.max(0,n-1+(cur!=null?1:0)),ch=Math.max(58,Math.min(116,H-ex-m*32));box.style.setProperty('--ch',ch+'px');
 const st=Math.max(16,Math.min(54,(H-ch-ex)/Math.max(1,m)));box.style.setProperty('--st',st+'px');box._st=st;
 const live=new Set(L);if(cur!=null)live.add(cur);
 for(const[id,e]of els)if(!live.has(id)){els.delete(id);e.style.opacity=0;setTimeout(()=>e.remove(),300)}
 const put=(id,y,z,isCur)=>{let e=els.get(id),fresh=!e;if(!e){e=document.createElement('div');els.set(id,e);box.append(e)}
  const want=(isCur?'c':'')+(isCur&&phase()!='reveal'?'h':'');if(e.dataset.f!==want||fresh){const flip=!fresh&&want=='c';face(e,id,isCur);if(flip&&!still)e.animate([{rotate:'y 90deg'},{rotate:'y 0deg'}],{duration:380,easing:'ease-out'})}
  e.className='pc'+(isCur?' cur':'')+(isCur&&phase()!='reveal'?' myst '+card(id).c:'')+(isCur&&phase()=='reveal'?(S.res.ok?' good still':' bad still'):isCur&&phase()!='deal'?' still':'');e.style.zIndex=z;
  if(drag&&isCur){e.classList.add('drag');e.style.zIndex=99}else e.style.transform=`translateY(${y}px) rotate(${((id*7)%5-2)*.35}deg)`;
  if(isCur){e.tabIndex=0;e.setAttribute('role','slider');e.setAttribute('aria-label',(phase()=='reveal'?card(id).n:'Mystery card')+', position in timeline');e.setAttribute('aria-valuemin',0);e.setAttribute('aria-valuemax',n);e.setAttribute('aria-valuenow',at);
   e.querySelector('.t').textContent=phase()=='deal'?(canPlay()?'Slide me':''):phase()=='steal'?'Locked':S.res.ok?'Keeps it':S.res.st!=null?'Stolen':'Burned'}
  else['tabindex','role','aria-label','aria-valuemin','aria-valuemax','aria-valuenow'].forEach(a=>e.removeAttribute(a));
  if(fresh&&!still)e.animate([{transform:`translateY(${isCur?-H:y+60}px) rotate(${isCur?-24:0}deg)`,opacity:isCur?1:0},{transform:e.style.transform,opacity:1}],{duration:isCur?620:300,easing:'cubic-bezier(.2,1.1,.4,1)'})};
 L.forEach((id,i)=>put(id,(cur!=null&&i>=at?i+1:i)*st+(cur!=null&&i>=at?ex:0),i>=at&&cur!=null?i+2:i+1,false));
 if(cur!=null)put(cur,at*st,at+1,true);
 box.querySelectorAll('.slot').forEach(e=>e.remove());
 if(phase()=='steal'){const who=veiled()?null:role=='pad'?(me!==S.turn&&S.teams[me]?.chips>0&&S.bets[me]==null?me:null):stealFor;
  for(let p=0;p<=n;p++){if(p==S.pos)continue;const owner=Object.keys(S.bets).find(i=>S.bets[i]===p);if(owner==null&&who==null)continue;
   const b=document.createElement('button');b.className='slot';b.style.background=COL[owner??who];b.style.top=Math.max(0,Math.min(H-30,(p<S.pos?p*st:p==n?n*st+ex+ch-20:(p+1)*st+ex)-15))+'px';b.textContent=owner!=null?S.teams[owner].name+'’s chip':'Chip here';b.disabled=owner!=null;b.style.opacity=1;b.onclick=()=>act({t:'bet',i:who,p});box.append(b)}}
}
function render(){
 if(S.phase=='lobby'){$('game').hidden=true;seen=shown='';Stage.update({phase:'lobby',teams:S.teams,pad:role=='pad'});role=='pad'?joinView():lobbyView();return}
 $('lobby').hidden=true;$('join').hidden=true;const G=$('game');G.hidden=false;const pad=role=='pad';
 const ph=phase(),hush=veiled(),has=S.cur!=null;G.className=(has?'deal ':'')+(pad?'pad':'');
 $('bar').innerHTML=seats().map((t,i)=>`<span class="sc ${i==S.turn?'on':''}" style="--c:${COL[i]}"><i></i>${esc(t.name)}<b>${t.cards.length}/${S.target}</b><small>${t.chips} chip${t.chips==1?'':'s'}</small></span>`).join('')+(pad?'':`<button class="q" id="mu">${Sound.muted?'Sound on':'Mute'}</button>${document.fullscreenEnabled?'<button class="q" id="fs">Full screen</button>':''}<button class="q" id="quit">Lobby</button>`);
 if(!pad){$('mu').onclick=()=>{Sound.mute(!Sound.muted);render()};if($('fs'))$('fs').onclick=()=>document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen().catch(()=>toast('Full screen isn’t available here'));$('quit').onclick=()=>S.phase=='over'?toLobby():$('leave').showModal()}
 const nm=T().name,k=has?card(S.cur):null;let say='';
 if(ph=='pick')say=pad&&me===S.turn||S.teams.length<2?'Your turn. Pick a category':`${nm}, pick a category`;
 if(ph=='deal')say=pad&&me!==S.turn?`${nm} is thinking`:'When did it come out?';
 if(ph=='steal')say=pad&&me!==S.turn?(S.bets[me]!=null?'Your chip is down':S.teams[me].chips?'Think they’re wrong?':'You’re out of chips'):'Any challengers?';
 if(hush)say='';if(ph=='reveal')say=S.res.ok?`${k.y}! ${S.teams.length<2?'You keep':nm+' keeps'} it`:S.res.st!=null?`${k.y}! ${S.teams[S.res.st].name} steals it`:`${k.y}! The card burns`;
 if(ph=='over'){const b=Math.max(...S.teams.map(t=>t.cards.length)),w=S.teams.filter(t=>t.cards.length==b).map(t=>t.name);say=S.teams.length<2?(b>=S.target?`You filled your timeline in ${S.used.length-1} tries`:'That’s the whole deck'):w.join(' and ')+(w.length>1?' tie!':' wins the table!')}
 $('say').textContent=pad?'':say;$('padsay').hidden=!pad;$('padsay').textContent=say;
 $('cats').hidden=!(ph=='pick'&&canPlay());$('line').hidden=ph=='over'||(ph=='pick'&&!pad&&innerHeight<700&&innerWidth<900);$('whose').textContent=`${S.teams.length<2?'Your':nm+'’s'} timeline, latest at the bottom`;$('ends').hidden=$('line').hidden;
 if(!$('cats').hidden){$('cats').innerHTML=Object.keys(CATS).map(c=>`<button data-c="${c}" ${left(c).length?'':'disabled'}>${ICON[c]}${CATS[c]}</button>`).join('')+'<button class="dc" data-c="x">Dealer’s choice<small>+1 chip if right</small></button>';$('cats').querySelectorAll('button').forEach(b=>b.onclick=()=>{snap();act({t:'cat',c:b.dataset.c})})}
 const A=[],add=(txt,fn,cl='',dis=false)=>A.push({txt,fn,cl,dis});
 if(canPlay()&&!hush){
  if(ph=='deal'){add('Play the clip',()=>act({t:'play'}),'play');add('↑',()=>act({t:'pos',p:Math.max(0,S.pos-1)}),'q');add('↓',()=>act({t:'pos',p:Math.min(line().length,S.pos+1)}),'q');add('Swap · 1 chip',()=>act({t:'swap'}),'q',T().chips<1||!left(S.cat).length);add(S.teams.length<2?'Lock and reveal':'Lock it in',()=>act({t:'lock'}),'hot')}
  if(ph=='steal'){if(!pad)S.teams.forEach((t,i)=>{if(i!=S.turn&&t.chips>0&&S.bets[i]==null)add(t.name+' challenges',()=>{stealFor=stealFor==i?null:i;render()},stealFor==i?'':'q')});add('Play the clip',()=>act({t:'play'}),'q play');add('Reveal the year',()=>act({t:'show'}),'hot')}
  if(ph=='reveal'){add('Play the clip',()=>act({t:'play'}),'q play');add(Math.max(...S.teams.map(t=>t.cards.length))>=S.target?'See the result':S.teams.length<2?'Next card':'Next team','','hot');A[A.length-1].fn=()=>act({t:'next'})}}
 if(ph=='over'&&!pad)add('Play again',()=>{S.phase='lobby';sync()},'hot');
 $('acts').replaceChildren(...A.map(a=>{const b=document.createElement('button');b.textContent=a.txt;b.className=a.cl;if(/play/.test(a.cl))b.insertAdjacentHTML('afterbegin','<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6 3.500v17a1 1 0 0 0 1.500.900l14-8.500a1 1 0 0 0 0-1.800l-14-8.500A1 1 0 0 0 6 3.500z"/></svg>');b.disabled=a.dis;b.onclick=a.fn;if(a.txt=='↑')b.ariaLabel='Move earlier';if(a.txt=='↓')b.ariaLabel='Move later';return b}));
 if(!$('line').hidden)layout();else{els.forEach(e=>e.remove());els.clear()}
 Stage.update({phase:ph,hush,cat:has?card(S.cur).c:null,teams:seats(),turn:S.turn,spin:S.spin,target:S.target,res:ph=='reveal'?S.res:null,year:ph=='reveal'?card(S.cur).y:null,pad});
 const k2=key();if(k2!==seen){seen=k2;const ctx={S,pad,card:has?card(S.cur):null,line:$('line'),el:els.get(S.cur)||null};
  if(S.phase=='reveal'){let done=0;const out=()=>{if(done++||key()!==k2)return;shown=k2;render();Moments.outcome(ctx)};setTimeout(out,Moments.REVEAL_LIMIT);Moments.reveal(ctx).then(out,out)}
  else{if(S.phase=='pick')closeVideo();Moments.enter(S.phase,ctx)}}
}
/* ---------- drag ---------- */
$('line').addEventListener('pointerdown',e=>{const c=e.target.closest('.pc.cur');if(!c||S.phase!='deal'||!canPlay())return;e.preventDefault();c.setPointerCapture(e.pointerId);const st=$('line')._st;drag={y0:e.clientY,x0:e.clientX,b:S.pos*st,ly:e.clientY,el:c};c.style.transform=`translateY(${drag.b}px) scale(1.04) rotate(-1.500deg)`;Sound.play('lift');layout()});
$('line').addEventListener('pointermove',e=>{if(!drag)return;const st=$('line')._st,n=line().length,y=Math.max(-20,Math.min(n*st+30,drag.b+e.clientY-drag.y0)),x=(e.clientX-drag.x0)*.35,v=Math.max(-7,Math.min(7,(e.clientY-drag.ly)*.6));drag.ly=e.clientY;drag.el.style.transform=`translate(${x}px,${y}px) scale(1.04) rotate(${v+x*.03}deg)`;const p=Math.max(0,Math.min(n,Math.round(y/st)));if(p!==S.pos){snap();if(role=='pad')act({t:'pos',p});else{S.pos=p;conns.forEach(c=>c.open&&c.send({S}));layout()}}});
const drop=()=>{if(!drag)return;drag=null;snap();layout();if(role!='pad')sync()};
$('line').addEventListener('pointerup',drop);$('line').addEventListener('pointercancel',drop);
$('line').addEventListener('keydown',e=>{const d={ArrowUp:-1,ArrowDown:1}[e.key];if(d&&S.phase=='deal'&&canPlay()){e.preventDefault();snap();act({t:'pos',p:Math.max(0,Math.min(line().length,S.pos+d))});els.get(S.cur)?.focus()}});
const ro=new ResizeObserver(()=>{if(!$('line').hidden&&S.phase!='lobby'&&!drag)layout()});ro.observe($('line'));

/* ---------- the visor screen ---------- */
let vt;function closeVideo(){clearTimeout(vt);const m=$('tv').querySelector('video');if(m){m.onerror=null;m.pause();m.removeAttribute('src');m.load()}$('tv').hidden=true;$('tv').innerHTML='';$('tv').className='';Sound.duck(false);Stage.clip(false)}
function openVideo(){const k=card(S.cur),tv=$('tv'),open=S.phase!='reveal',url='https://www.youtube.com/watch?v='+k.v,R=Stage.visorRect();closeVideo();
 const full=!k.a?url:k.a.includes('/')?'https://archive.org/download/'+k.a:'https://archive.org/embed/'+k.a+'?autoplay=1';
 const yt=HOSTED?`<button id="alt" class="q">Won’t play?</button>`
 :`<a class="btn hot" style="min-height:64px;font-size:21px;padding:0 28px" href="${full}" target="_blank" rel="noopener">Watch the clip</a><a class="btn q" href="${url}" target="_blank" rel="noopener">Won’t play? Try YouTube</a>`;
 const warn=open&&(k.sp||k.s)?`<p class="warn">${k.sp?'Spoiler: this clip’s web address gives away the year. '+(S.teams.length<2?'Look at the video, not the address bar.':'Have a rival open it and cover the address bar.'):'Spoiler: the YouTube page’s title gives away the year. Use it only if the clip won’t play.'}</p>`:'';
 tv.innerHTML=HOSTED?`<div class="vid"></div><div class="foot">${yt}<button id="tvx">Back to the table</button></div>`
 :`<div class="scan"></div><div class="msg"><div class="big">${open?'Mystery clip':esc(k.n)}</div><p style="max-width:34ch;margin:0">${open?'It opens as just the video. No sound? Tap the speaker. Then come back to place your card.':'It opens as just the video.'}</p>${warn}${yt}<button id="tvx" class="q">Back to the table</button></div>`;
 Object.assign(tv.style,{left:R.left+'px',top:R.top+'px',width:R.width+'px',height:R.height+'px',borderRadius:R.height*.36+'px'});tv.hidden=false;Sound.play('visor');Sound.duck(true);Stage.clip(true);$('tvx').onclick=closeVideo;if(HOSTED)k.m?playFile(k,url):playYT(k,url);
 vt=setTimeout(()=>{tv.classList.add('full');Object.assign(tv.style,{left:0,top:0,width:'100%',height:'100%',borderRadius:0})},still?0:HOSTED?1900:750)}
// hosted: the browser's own player first, YouTube when that fails
function playFile(k,url){const box=$('tv').querySelector('.vid'),m=document.createElement('video'),note=(t,label,fn)=>{box.querySelector('.note')?.remove();const d=document.createElement('div');d.className='note';d.innerHTML=`<div class="big">${t}</div>`+(label?`<button class="hot">${label}</button>`:'');if(label)d.querySelector('button').onclick=fn;box.append(d)};
 m.controls=m.playsInline=m.autoplay=true;m.setAttribute('playsinline','');m.preload='auto';m.title='Clip';m.src='https://archive.org/download/'+k.m;box.replaceChildren(m);note('Loading the clip');
 m.onplaying=()=>box.querySelector('.note')?.remove();m.onerror=()=>note('This clip won’t load','Try YouTube',()=>playYT(k,url));
 $('alt').onclick=()=>playYT(k,url);
 m.play()?.catch(e=>{if(e.name=='NotAllowedError')note('Ready when you are','Start the clip',()=>m.play())})}
function playYT(k,url){const box=$('tv').querySelector('.vid'),m=box.querySelector('video');if(m){m.onerror=null;m.pause();m.removeAttribute('src');m.load()}
 box.innerHTML=`<iframe title="Clip" referrerpolicy="strict-origin-when-cross-origin" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" src="https://www.youtube.com/embed/${k.v}?autoplay=1&playsinline=1&rel=0&controls=0&iv_load_policy=3"></iframe>`;
 const a=document.createElement('a');a.className='btn q';a.href=url;a.target='_blank';a.rel='noopener';a.textContent='Open in YouTube';$('alt').replaceWith(a)}
addEventListener('keydown',e=>{if(e.key=='Escape')closeVideo()});

/* ---------- lobby ---------- */
function lobbyView(){$('join').hidden=true;$('lobby').hidden=false;$('resume').hidden=!old;
 if(!$('teams').contains(document.activeElement)||$('teams').children.length!=S.teams.length){$('teams').innerHTML=S.teams.map((t,i)=>`<div class="tm" style="--c:${COL[i]}"><span class="dot"></span><input id="tm${i}" value="${esc(t.name)}" maxlength="18" aria-label="Team ${i+1} name"><button class="q" ${S.teams.length<2?'disabled':''} aria-label="Remove ${esc(t.name)}">✕</button></div>`).join('');
 [...$('teams').children].forEach((d,i)=>{d.querySelector('input').oninput=e=>{S.teams[i].name=e.target.value||'Team '+(i+1);conns.forEach(c=>c.open&&c.send({S}))};d.querySelector('button').onclick=()=>{S.teams.splice(i,1);sync()}})}
 $('addTeam').hidden=S.teams.length>5;$('target').innerHTML=[5,7,10].map(n=>`<button aria-pressed="${S.target==n}">${n}</button>`).join('');[...$('target').children].forEach((b,i)=>b.onclick=()=>{S.target=[5,7,10][i];sync()});
 $('phones').hidden=$('codef').hidden=!HOSTED||!!peer;$('modeNote').textContent=HOSTED?'Clips play right in the dealer’s visor.':'Clips open full screen from the Internet Archive. Pass one phone around the table, or play solo.'}
$('addTeam').onclick=()=>{S.teams.push({name:'Team '+(S.teams.length+1),chips:3,cards:[]});sync()};
$('solo').onclick=()=>{S.teams=[{name:'You',chips:3,cards:[]}];$('start').click()};
$('start').onclick=()=>{old=null;S.used=[];S.turn=0;S.spin=0;S.cur=null;S.res=null;S.bets={};S.teams.forEach(t=>{t.chips=3;t.cards=[draw()]});S.phase='pick';seen=shown='';Sound.play('start');sync()};
try{old=JSON.parse(localStorage.timeTable||'null')}catch{}
if(!old||old.phase=='lobby'||old.phase=='over'||!old.teams?.length)old=null;
$('resume').onclick=()=>{const g=old,rm=S.room;if(!g)return;old=null;S=g;S.room=rm||g.room;if(g.room&&!peer&&HOSTED)host(g.room);sync()};

/* ---------- phones ---------- */
const CDN='https://cdn.jsdelivr.net/npm/',lib=s=>new Promise((ok,no)=>{const e=document.createElement('script');e.src=s;e.onload=ok;e.onerror=no;document.head.append(e)});
const cfg=()=>window.PEER_CFG||{},pid=c=>'the-time-table-'+c.toLowerCase();
async function host(code){role='host';S.room=code||Array.from({length:4},()=>'BCDFGHJKLMNPQRSTVWXZ'[Math.random()*20|0]).join('');
 try{await Promise.all([lib(window.PEER_JS||CDN+'peerjs@1.5.4/dist/peerjs.min.js'),lib(window.QR_JS||CDN+'qrcode-generator@1.4.4/qrcode.js')])}catch{role='local';return toast('Couldn’t load phone linking. Check the internet connection.')}
 const go=()=>{peer=new Peer(pid(S.room),cfg());
  peer.on('open',()=>{const u=location.href.split('#')[0]+'#'+S.room,q=qrcode(0,'M');q.addData(u);q.make();$('room').hidden=false;$('room').innerHTML=`<div class="qr">${q.createSvgTag({cellSize:4,margin:0,scalable:true})}</div><div>Scan to join, or open this page and use code<div class="big">${S.room}</div><span id="pc">No phones yet</span></div>`;render()});
  peer.on('connection',c=>{c.on('open',()=>{conns.push(c);c.send({S});cnt()});c.on('data',a=>{if(!a||typeof a!='object')return;if(a.t=='hi'){c.team=a.team;return}if(a.t=='name'?S.teams[a.i]:Number.isInteger(c.team))apply(a,c.team??-1)});c.on('close',()=>{conns=conns.filter(x=>x!=c);cnt()})});
  peer.on('disconnected',()=>setTimeout(()=>peer&&!peer.destroyed&&peer.reconnect(),1500));
  peer.on('error',e=>{if(e.type=='unavailable-id'){peer.destroy();setTimeout(go,2500)}else if(e.type!='peer-unavailable')toast('Phone link trouble: '+e.type)})};go()}
const cnt=()=>{if($('pc'))$('pc').textContent=conns.length?conns.length+(conns.length==1?' phone':' phones')+' connected':'No phones yet'};
$('phones').onclick=()=>host();$('codef').onsubmit=e=>{e.preventDefault();const c=$('codei').value.trim().toUpperCase();if(!/^[A-Z]{4}$/.test(c))return toast('Room codes are four letters');location.hash=c;join(c)};
function joinView(){$('lobby').hidden=true;const j=$('join');j.hidden=false;
 if(me!=null&&S.teams[me]){if(j.contains(document.activeElement)&&document.activeElement.id=='jn')return;j.innerHTML=`<h1 style="font-size:42px;color:${COL[me]}">You’re in</h1><p>Name your team, then watch the big screen.</p><input id="jn" maxlength="18" aria-label="Team name" value="${esc(S.teams[me].name)}"><button class="q" id="sw" style="--c:#ffffff1c">Switch teams</button>`;$('jn').onchange=e=>act({t:'name',i:me,v:e.target.value});$('sw').onclick=()=>{me=null;joinView()};return}
 j.innerHTML=`<h1 style="font-size:42px;color:var(--brass)">Pick your team</h1><p>${up?.open?'Several phones can share one team.':'Finding the table…'}</p>`+(up?.open?S.teams.map((t,i)=>`<button style="--c:${COL[i]}">${esc(t.name)}</button>`).join(''):'');j.querySelectorAll('button').forEach((b,i)=>b.onclick=()=>{me=i;try{sessionStorage.tt=S.room+i}catch{}up.send({t:'hi',team:i});snap();render()})}
async function join(code){role='pad';S.room=code;joinView();try{await lib(window.PEER_JS||CDN+'peerjs@1.5.4/dist/peerjs.min.js')}catch{$('join').innerHTML='<h2>No connection</h2><p>Check the internet, then reload this page.</p>';return}
 let p,busy;const again=()=>{if(busy)return;busy=setTimeout(()=>{busy=0;link()},1800)};
 const link=()=>{if(p&&!p.destroyed)p.destroy();p=new Peer(cfg());p.on('open',()=>{const c=p.connect(pid(code),{reliable:true});c.on('open',()=>{up=c;try{const s=sessionStorage.tt;if(me==null&&s?.startsWith(code))me=+s.slice(4)}catch{}if(me!=null)c.send({t:'hi',team:me})});c.on('data',d=>{if(d?.S&&!drag){S=d.S;if(me!=null&&!S.teams[me])me=null;if(me==null&&S.phase!='lobby'){$('game').hidden=true;joinView()}else render()}});c.on('close',()=>{up=null;again()})});p.on('error',again)};link();
 addEventListener('visibilitychange',()=>{if(!document.hidden&&!up?.open)again()})}
const code=location.hash.slice(1).toUpperCase();
window.claude?.hot?.snapshot?.(()=>S);
if(HOSTED&&/^[A-Z]{4}$/.test(code))join(code);else{const d=window.claude?.hot?.data;if(d?.teams){S=d}render()}
}
