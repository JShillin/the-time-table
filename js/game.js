/* The Time Table: state, rules, screens, the timeline, clips and phones. */
{
let clipOn=false;   // a clip is up on the big screen; the phones are told, so that they can close it
let role='local',me=null,peer=null,conns=[],up=null,drag=null,stealFor=null,seen='',shown='',keyed=false,inLobby=false;   // shown: the reveal whose answer is already out

let S={phase:'lobby',teams:[{name:'Team 1',chips:3,cards:[]},{name:'Team 2',chips:3,cards:[]}],target:10,turn:0,spin:0,used:[],cur:null,pos:0,bets:{},res:null,dc:false,room:null};

const snap=()=>{Sound.play('tap');try{navigator.vibrate?.(8)}catch{}};
let tt;const toast=m=>{$('toast').textContent=m;$('toast').hidden=false;clearTimeout(tt);tt=setTimeout(()=>$('toast').hidden=true,2800)};
const lim=(a,x,b)=>Math.max(a,Math.min(b,x)),rem=()=>parseFloat(getComputedStyle(document.documentElement).fontSize);
const paint=(el,h)=>el._h===h?false:(el._h=h,el.innerHTML=h,true),words=(el,t)=>{if(el.textContent!==t)el.textContent=t};   // touch the page only when something changed
const plural=(n,w)=>n+' '+w+(n==1?'':'s');

/* ---------- rules ---------- */
const card=id=>CARDS[id],T=()=>S.teams[S.turn];
const line=()=>T().cards.filter(i=>i!==S.cur).sort((a,b)=>card(a).y-card(b).y||a-b);
const DECK=CARDS.filter(k=>HOSTED||k.a);
const left=c=>DECK.filter(k=>k.c==c&&!S.used.includes(k.id));
const draw=c=>{const pool=c?left(c):DECK.filter(k=>!S.used.includes(k.id));if(!pool.length)return null;const k=pool[Math.random()*pool.length|0];S.used.push(k.id);return k.id};
const fits=(L,p,y)=>(p==0||card(L[p-1]).y<=y)&&(p==L.length||card(L[p]).y>=y);
const pickup=c=>{const id=draw(c);if(id==null)return false;S.cur=id;S.pos=Math.ceil(line().length/2);S.bets={};S.res=null;S.phase='deal';return true};
const rivals=()=>S.teams.map((t,i)=>i).filter(i=>i!==S.turn&&S.teams[i].chips>0&&S.bets[i]==null);   // who can still challenge
const best=()=>Math.max(...S.teams.map(t=>t.cards.length));
function apply(a,from=null){let after=null;
 const mine=from==null||from===S.turn;
 if(a.t=='name'&&S.phase=='lobby'&&S.teams[a.i])S.teams[a.i].name=String(a.v).slice(0,18)||S.teams[a.i].name;
 else if(a.t=='cat'&&S.phase=='pick'&&mine){let c=a.c;S.dc=c=='x';if(c=='x'){const o=Object.keys(CATS).filter(k=>left(k).length);c=o[Math.random()*o.length|0]}S.cat=c;pickup(c)}
 else if(a.t=='pos'&&S.phase=='deal'&&mine)S.pos=Math.max(0,Math.min(line().length,a.p|0));
 else if(a.t=='swap'&&S.phase=='deal'&&mine&&T().chips>0&&left(S.cat).length){T().chips--;pickup(S.cat)}
 else if(a.t=='lock'&&S.phase=='deal'&&mine){S.phase='steal';Sound.play('lock');if(S.teams.length<2)return apply({t:'show'})}
 else if(a.t=='bet'&&S.phase=='steal'){const i=from==null?a.i:from;if(i!==S.turn&&S.teams[i]?.chips>0&&S.bets[i]==null&&a.p!==S.pos&&a.p>=0&&a.p<=line().length&&!Object.values(S.bets).includes(a.p)){S.bets[i]=a.p;S.teams[i].chips--;Sound.play('chip');after=()=>Moments.bet?.({S,team:i,pos:a.p,pad:role=='pad'})}}
 else if(a.t=='show'&&S.phase=='steal'&&mine){const L=line(),y=card(S.cur).y,ok=fits(L,S.pos,y);let st=null;
  if(ok){T().cards.push(S.cur);if(S.dc)T().chips++}else{const w=Object.keys(S.bets).find(i=>fits(L,S.bets[i],y));if(w!=null){st=+w;S.teams[st].cards.push(S.cur)}}
  let at=S.pos;if(!ok){at=L.findIndex(i=>card(i).y>y);if(at<0)at=L.length}
  S.res={ok,st,at};S.phase='reveal'}
 else if(a.t=='next'&&S.phase=='reveal'&&mine){if(best()>=S.target||S.used.length>=DECK.length){S.phase='over'}else{S.turn=(S.turn+1)%S.teams.length;S.spin++;S.phase='pick'}S.cur=null;S.res=null;S.bets={}}
 else if(a.t=='play'&&mine&&S.cur!=null){openVideo();return}
 else if(a.t=='stop'&&mine){closeVideo();return}
 else return;
 if(/^(swap|lock|show|next)$/.test(a.t))closeVideo();   // the table has moved on, so the clip gives way to it
 stealFor=null;sync();after?.()}
function act(a){if(role=='pad'){if(a.t=='pos')S.pos=a.p;if(up?.open)up.send(a);else toast('Reconnecting to the table…');if(a.t=='pos')render()}else apply(a)}
let old=null;   // the unfinished game the lobby can resume
const store=()=>{try{localStorage.timeTable=JSON.stringify(S.phase=='lobby'&&old?old:S)}catch{}};
function toLobby(){closeVideo();if(S.phase!='over')old=JSON.parse(JSON.stringify(S));S.phase='lobby';sync()}
const tell=()=>conns.forEach(c=>c.open&&c.send({S,clip:clipOn}));
function sync(){store();tell();render()}

/* ---------- the timeline: shell cards in a brass rail ---------- */
const els=new Map(),bigMQ=matchMedia('(min-width:1000px) and (min-height:600px) and (orientation:landscape)');
const key=()=>S.phase+S.turn+S.cur,veiled=()=>S.phase=='reveal'&&shown!==key(),phase=()=>veiled()?'steal':S.phase;   // what players may see right now
const seats=()=>veiled()?S.teams.map((t,i)=>({...t,cards:t.cards.filter(c=>c!==S.cur),chips:t.chips-(S.res.ok&&S.dc&&i==S.turn?1:0)})):S.teams;   // scores, without giving the result away
const canPlay=()=>role!='pad'||me===S.turn,flat=()=>role!='pad'&&bigMQ.matches;
// the largest size at which a card name fits its space: one line if that stays readable, otherwise wrapped. Gives [size, lines]
const pen=document.createElement('canvas').getContext('2d'),wide=new Map();
const measure=w=>{if(!wide.has(w)){pen.font='700 100px "League Spartan",sans-serif';wide.set(w,pen.measureText(w).width/100)}return wide.get(w)};
function fit(txt,w,h,max,min){const one=Math.min(w/measure(txt)*.97,h/1.05,max),W=txt.replace(/-/g,'- ').split(' '),sp=measure(' ');if(one>=max*.86)return[one,1];
 for(let s=max;s>=min;s-=.5){let rows=1,x=0,ok=true;for(const q of W){const m=measure(q)*s;if(m>w){ok=false;break}if(x&&x+sp*s+m>w){rows++;x=m}else x+=(x?sp*s:0)+m}if(ok&&rows*s*1.1<=h)return s>one*1.06?[s,rows]:[one,1]}
 return h/min/1.1>=2?[min,Math.floor(h/min/1.1)]:[Math.max(one,min),1]}
// where everything stands. a: the running axis; step: one year card; size: the mystery card; gap(p): the middle of gap p
function geo(){const box=$('line'),R=rem(),F=flat(),n=line().length,has=S.cur!=null,duel=phase()=='steal'&&S.teams.length>1,at=!has?0:phase()=='reveal'?S.res.at:S.pos,W=box.clientWidth,H=box.clientHeight;
 if(F){const air=.45*R,few=n<7,size=has?lim(9*R,W*(few?.17:.135),lim(9*R,H*1.08,16*R)):0,room=W-(has?size+air:0),step=lim(3.4*R,room/Math.max(n,1),H*1.2+air),x0=Math.max(0,(W-n*step-(has?size+air:0)+air)/2),h=H*.9;
  return{F,R,n,has,at,W,H,step,size,air,off:i=>x0+i*step+(has&&i>=at?size+air:0),cur:x0+at*step,gap:p=>x0-air/2+p*step+(has&&p>at?size+air:has&&p==at?size/2+air/2:0),w:step-air,h}}
 const tall=role=='pad'?1.24:1,size=has?(duel?lim(3.3*R,H*.24,5.4*R):lim(3.7*R,H*.3,6.3*tall*R)):0,step=lim(1.25*R,(H-size)/Math.max(n,1),3.35*tall*R),pad=.95*R,lane=duel||(phase()=='reveal'&&Object.keys(S.bets).length)?2.75*R:0;   // beside the cards: a lane for chips
 return{F,R,n,has,at,W,H,step,size,lane,air:0,off:i=>i*step+(has&&i>=at?size:0),cur:at*step,gap:p=>p*step+(has&&p>at?size:has&&p==at?size/2:0),w:W-2*pad-lane,h:step+.8*R,pad}}
function face(e,id,isCur,G){const k=card(id),hide=isCur&&phase()!='reveal',f=e.firstChild,R=G.R;
 if(hide)f.innerHTML=`<span class="q" aria-hidden="true">?</span><span class="tx"><b class="n">${MYST[k.c]}</b><small class="t"></small></span>`;
 else f.innerHTML=`<b class="y">${k.y}</b><span class="n"><span>${esc(k.n)}</span></span><i class="sg ${k.c}">${ICON[k.c]}</i>${isCur?'<small class="t"></small>':''}`}
function dress(e,id,isCur,G){const R=G.R,big=isCur&&phase()=='reveal';if(isCur&&!big)return;let yf,nf,rows;const n=card(id).n;   // type sizes for this card at this size
 if(G.F){const w=isCur?G.size:G.w,h=isCur?G.H:G.h;yf=Math.min(w*(isCur?.33:.345),h*.4);[nf,rows]=fit(n,w-(isCur?1.500:1.200)*R,h-yf*1.02-(isCur?2.2:phase()=='steal'?2.900:1.300)*R,(isCur?2.1:1.75)*R,.74*R)}
 else{const h=isCur?G.size:G.step;yf=isCur?lim(1.7*R,h*.5,2.6*R):lim(1.08*R,h*.6,1.9*R);[nf,rows]=fit(n,isCur?G.W-5.200*R-yf*2.62:G.w-yf*2.62-(G.step<2*R?(G.lane?1.900:3.850):4.600)*R,h-(isCur?1.7:.5)*R,(isCur?1.2:1.08)*R,.74*R)}
 e.style.setProperty('--yf',yf.toFixed(1)+'px');e.style.setProperty('--nf',nf.toFixed(1)+'px');e.classList.toggle('one',rows==1);e.classList.toggle('plain',G.F&&!isCur&&yf*1.02+rows*nf*1.1>G.h-2.700*R)}
const lean=id=>((id*7)%5-2)*.14;
function layout(){const box=$('line'),n0=line().length,has0=S.cur!=null;$('tray').style.setProperty('--want',((n0*3.35+(has0?(phase()=='steal'&&S.teams.length>1?5.4/(role=='pad'?1.24:1):6.3):0))*(role=='pad'?1.24:1)).toFixed(2)+'rem');$('game').style.setProperty('--n',n0);
 const G=geo(),{F,step,size}=G,L=line(),cur=S.cur,ph=phase();box._G=G;box.classList.toggle('flat',F);$('tray').classList.toggle('flat',F);$('tray').classList.toggle('bets',ph=='reveal'&&Object.keys(S.bets).length>0);$('tray').classList.toggle('dense',!F&&step<2*G.R);$('tray').classList.toggle('lane',!!G.lane);
 const live=new Set(L);if(cur!=null)live.add(cur);
 for(const[id,e]of els)if(!live.has(id)){els.delete(id);e.style.opacity=0;e.style.pointerEvents='none';setTimeout(()=>e.remove(),300)}
 const put=(id,x,y,w,h,z,isCur)=>{let e=els.get(id),fresh=!e;if(!e){e=document.createElement('div');e.dataset.id=id;e.innerHTML='<div class="face"></div>';els.set(id,e);box.append(e)}
  const want=(isCur?'c':'')+(isCur&&ph!='reveal'?'h':'');
  if(fresh||e.dataset.f!==want){const flip=!fresh&&want=='c'&&!still;e.dataset.f=want;if(flip)e.firstChild.animate([{transform:'perspective(900px) rotateY(-92deg)'},{transform:'perspective(900px) rotateY(9deg)',offset:.68},{transform:'perspective(900px) rotateY(0deg)'}],{duration:420,easing:'cubic-bezier(.3,.7,.3,1)'});face(e,id,isCur,G)}
  const won=isCur&&ph=='reveal';
  e.className='pc'+(e.classList.contains('plain')?' plain':'')+(z==G.n&&!isCur?' last':'')+(isCur?' cur':'')+(isCur&&!won?' myst '+card(id).c:'')+(won?(S.res.ok?' good':S.res.st!=null?' stolen':' bad')+' still':isCur&&ph!='deal'?' still locked':'');
  e.style.width=w+'px';e.style.height=h+'px';if(isCur)e.style.setProperty('--mw',w+'px');dress(e,id,isCur,G);
  if(drag&&isCur){e.classList.add('drag');e.style.zIndex=99}else{e.style.zIndex=z;e.style.transform=`translate(${x.toFixed(1)}px,${y.toFixed(1)}px) rotate(${isCur?0:lean(id)}deg)`}
  if(isCur){e.tabIndex=ph=='deal'&&canPlay()?0:-1;e.setAttribute('role','slider');e.setAttribute('aria-orientation',F?'horizontal':'vertical');e.setAttribute('aria-label',(won?card(id).n:MYST[card(id).c])+', place in the timeline');e.setAttribute('aria-valuemin',0);e.setAttribute('aria-valuemax',G.n);e.setAttribute('aria-valuenow',G.at);e.setAttribute('aria-valuetext',between(G.at));
   words(e.querySelector('.t'),ph=='deal'?(canPlay()?'Slide me':''):ph=='steal'?'Locked':S.res.ok?'Keeps it':S.res.st!=null?'Stolen':'Burned')}
  else['tabindex','role','aria-label','aria-orientation','aria-valuemin','aria-valuemax','aria-valuenow','aria-valuetext'].forEach(a=>e.removeAttribute(a));
  if(fresh&&!isCur&&!still)e.animate([{translate:F?'0 2.500rem':'0 3rem',opacity:0},{translate:'0 0',opacity:1}],{duration:340,delay:Math.min(z,8)*28,fill:'backwards',easing:'cubic-bezier(.2,1,.4,1)'})};
 const o=.1*G.R;
 L.forEach((id,i)=>F?put(id,G.off(i),G.H-G.h,G.w,G.h,i+1,false):put(id,G.pad,G.off(i),G.w,i==G.n-1?step+.3*G.R:G.h,i+1,false));
 if(cur!=null)F?put(cur,G.cur,0,size,G.H,45,true):put(cur,.1*G.R,G.cur-o,G.W-.2*G.R,size-.08*G.R,45,true);
 chips(G);if(F)snug(box,'.tag',.8)}
const between=p=>{const L=line();return!L.length?'first card':p==0?'before '+card(L[0]).y:p==L.length?'after '+card(L[p-1]).y:`between ${card(L[p-1]).y} and ${card(L[p]).y}`};
// the spots where rivals can stake a chip
function chips(G){const box=$('line'),ph=phase();box.querySelectorAll('.slot,.peg').forEach(e=>e.remove());box.classList.remove('armed');if(ph!='steal'&&ph!='reveal')return;
 const pad=role=='pad',can=rivals(),who=ph!='steal'||veiled()?null:pad?(can.includes(me)?me:null):stealFor;box.classList.toggle('armed',who!=null);
 for(let p=0;p<=G.n;p++){const owner=Object.keys(S.bets).find(i=>S.bets[i]===p);if(p==S.pos&&ph=='steal')continue;if(owner==null&&(ph!='steal'||veiled()||(who==null&&(pad||!can.length))))continue;
  const b=document.createElement('button'),i=owner??who,at=G.F?lim(1.5*G.R,G.gap(p),G.W-1.5*G.R):lim(.25*G.R,G.gap(p),Math.max(G.H-.15*G.R,1.9*G.R));b.style[G.F?'left':'top']=at+'px';b.style.setProperty('--pitch',G.step+'px');b.dataset.p=p;
  if(owner==null&&who==null){b.className='peg';b.tabIndex=-1;b.setAttribute('aria-hidden','true');b.innerHTML='<span class="hole"></span>';b.onclick=()=>{if(can.length==1){stealFor=can[0];snap();render()}else toast('Who’s challenging? Pick a team first.')};box.append(b);continue}
  const won=ph=='reveal'&&S.res.st==owner;if(won&&G.F)b.style.left=G.cur+G.size-.3*G.R+'px';b.className='slot'+(owner!=null?' down':'')+(ph=='reveal'?(won?' won':' lost'):'');b.style.setProperty('--c',COL[i]);b.dataset.team=owner??'';
  const tag=owner!=null?own(S.teams[owner].name)+' chip':'Chip here';b.innerHTML=`<span class="tag">${esc(owner!=null?S.teams[owner].name:tag)}</span><span class="hole">${owner!=null?chip(+owner):SUIT[i]}</span>`;b.setAttribute('aria-label',tag+', '+between(p));b.disabled=owner!=null;b.onclick=()=>{snap();act({t:'bet',i:who,p})};box.append(b)}}

const own=n=>n+(/s$/i.test(n)?'’':'’s');
/* ---------- screens ---------- */
// on a big screen a run of the house neon leads in to the question from both sides: the category's colour once there is one, shell before
let runs=null;const TUBES={f:['#ff5a1f','#ff8a4a'],p:['#c6f21b','#e2ff6a'],e:['#b57bff','#d3aeff']};
const glow=(ph,c)=>{const on=flat()&&ph!='over';if(!on){runs?.forEach(m=>m?.destroy());runs=null;return}const cols=TUBES[c]||['#ffd9a0','#f6e8d3'];if(!runs)runs=[...document.querySelectorAll('#ask .rf')].map(e=>Riff.mount(e,{colors:cols,step:34}));else runs.forEach(m=>m?.colors(cols))};
// long names: a little smaller before they are cut short
const snug=(box,q,min)=>{const E=[...box.querySelectorAll(q)];E.forEach(e=>e.style.fontSize='');const k=Math.min(1,...E.map(e=>e.clientWidth&&e.scrollWidth>e.clientWidth?e.clientWidth/e.scrollWidth*.985:1));if(k<1)E.forEach(e=>e.style.fontSize=Math.max(min,k)+'em')};
// a row of keys that keeps its elements (and the keyboard focus) while nothing but its state changes
function keys(box,A){const sig=A.map(a=>a.cl+a.html+(a.label||'')).join('|');box._a=A;if(box._s!==sig){box._s=sig;box.replaceChildren(...A.map((a,i)=>{const b=document.createElement('button');b.className='key '+a.cl;b.innerHTML=a.html;if(a.label)b.setAttribute('aria-label',a.label);b.onclick=()=>box._a[i].fn();return b}))}[...box.children].forEach((b,i)=>{b.disabled=!!A[i].dis;if(A[i].on!=null)b.setAttribute('aria-pressed',A[i].on)})}
function bar(pad){const t0=seats(),one=t0.length<2,order=pad?[me,...t0.map((t,i)=>i).filter(i=>i!==me)]:t0.map((t,i)=>i);$('bar').className='n'+t0.length;const top=S.phase=='over'?t0.findIndex(t=>t.cards.length==best()):S.turn,wideOne=pad?me:top;
 if(paint($('bar'),order.map(i=>{const t=t0[i],on=S.phase=='over'?t.cards.length==best():i==S.turn;return`<div class="sc${on?' on':''}${pad&&i===me?' mine':''}${t0.length>3&&i!==wideOne?' sm':''}" data-team="${i}" style="--c:${COL[i]}" role="group" aria-label="${esc(t.name)}: ${t.cards.length} of ${S.target} cards, ${plural(t.chips,'chip')}${on&&!one&&S.phase!='over'?', playing now':''}">${chip(i)}<span class="nm${t.name.length>(t0.length>2?8:11)?' lg':''}">${esc(t.name)}</span><b class="ct">${t.cards.length}<small>/${S.target}</small></b><span class="ch"><i></i>${t.chips}<small>&nbsp;chip${t.chips==1?'':'s'}</small></span></div>`}).join('')))snug($('bar'),'.nm',.8);
 $('tools').hidden=pad;if(!pad)paint($('tools'),`<button class="key tool" id="quit" aria-label="Lobby">${cap('Lobby',IC.door)}</button><i></i><button class="key tool" id="mu" aria-label="${Sound.muted?'Sound on':'Mute'}">${cap(Sound.muted?'Sound on':'Mute',Sound.muted?IC.mute:IC.sound)}</button>${document.fullscreenEnabled?`<button class="key tool" id="fs" aria-label="Full screen">${cap('Full screen',IC.full)}</button>`:''}`)}
$('tools').onclick=e=>{const id=e.target.closest('button')?.id;if(id=='mu'){Sound.mute(!Sound.muted);render()}if(id=='fs')document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen().catch(()=>toast('Full screen isn’t available here'));if(id=='quit')S.phase=='over'?toLobby():$('leave').showModal()};
// the four treasures
const treasure=c=>`<span class="em ${c}"><img src="art/${document.documentElement.classList.contains('lite')?'s/':''}emblem-${PIC[c]}.webp" alt="" draggable="false" onload="this.parentNode.classList.add('on')" onerror="this.remove()"></span>`;
function pick(open){$('cats').hidden=!open;if(!open)return;
 paint($('cats'),Object.keys(CATS).map(c=>`<button class="niche ${c}" data-c="${c}" ${left(c).length?'':'disabled'}><span class="glass">${treasure(c)}</span><b>${CATS[c]}</b>${left(c).length?'':'<small>All played</small>'}</button>`).join('')+`<button class="niche x dc" data-c="x"><span class="glass">${treasure('x')}</span><b>Dealer’s choice</b><small>+1 chip if right</small></button>`)}
$('cats').onclick=e=>{const b=e.target.closest('button[data-c]');if(b&&!b.disabled){snap();act({t:'cat',c:b.dataset.c})}};
// a team's cards laid out to look at, not to touch
const rack=(i,title)=>{const L=[...seats()[i].cards].sort((a,b)=>card(a).y-card(b).y||a-b);return`<p>${title}</p><ol style="--n:${L.length}">${L.map(id=>`<li><b>${card(id).y}</b><span>${esc(card(id).n)}</span><i class="sg ${card(id).c}">${ICON[card(id).c]}</i></li>`).join('')}</ol>`};
// on a phone: your chips in the padded rail. When the challenge is on, pick one up and drop it on a gap (or just tap the gap)
function purse(open,duel){const B=$('purse');B.hidden=!open;if(!open)return;const n=seats()[me].chips,down=S.bets[me]!=null,lit=duel&&n>0&&!down;B.className=lit?'lit':'';
 paint(B,`<div class="slots" aria-hidden="true">${Array.from({length:lim(3,n,6)},(_,i)=>`<i>${i<n?chip(me):''}</i>`).join('')}</div><p>${lit?'Drag a chip to a gap, or tap one':n?plural(n,'chip')+(down?' left':''):'No chips left'}</p>`)}
$('purse').addEventListener('pointerdown',e=>{if(!$('purse').classList.contains('lit'))return;const from=[...$('purse').querySelectorAll('.tok')].pop(),R=rem();if(!from||e.clientY<$('purse').getBoundingClientRect().top)return;e.preventDefault();$('purse').setPointerCapture(e.pointerId);
 const c=document.createElement('div'),q=from.getBoundingClientRect(),x0=q.left+q.width/2,y0=q.top+q.height/2;c.id='fly';c.innerHTML=chip(me);document.body.append(c);from.style.opacity=0;Sound.play('lift');let near=null;
 const at=(x,y)=>{c.style.transform=`translate(${x}px,${y}px)`},to=ev=>{at(ev.clientX,ev.clientY-1.5*R);let d=4.5*R,b=null;document.querySelectorAll('#line .slot:not(:disabled)').forEach(o=>{const z=o.querySelector('.hole').getBoundingClientRect(),h=Math.abs(z.top+z.height/2-ev.clientY+1.5*R);if(h<d){d=h;b=o}});if(ev.clientY>$('purse').getBoundingClientRect().top)b=null;if(b!==near){near?.classList.remove('near');b?.classList.add('near');near=b;if(b)snap()}};
 const end=ok=>{$('purse').onpointermove=$('purse').onpointerup=$('purse').onpointercancel=null;const z=ok&&near?.isConnected?near:null;near?.classList.remove('near');const g=z?z.querySelector('.hole').getBoundingClientRect():q,gone=()=>{c.remove();from.style.opacity=''};
  if(z)act({t:'bet',i:me,p:+z.dataset.p});if(still)gone();else c.animate([{transform:c.style.transform},{transform:`translate(${g.left+g.width/2}px,${g.top+g.height/2}px)`}],{duration:z?130:240,easing:z?'cubic-bezier(.5,0,1,.6)':'cubic-bezier(.22,1.14,.36,1)'}).onfinish=gone};
 at(x0,y0);$('purse').onpointermove=to;$('purse').onpointerup=()=>end(true);$('purse').onpointercancel=()=>end(false)});
function ending(pad){const b=best(),win=S.teams.map((t,i)=>i).filter(i=>S.teams[i].cards.length==b),order=S.teams.map((t,i)=>i).sort((x,y)=>S.teams[y].cards.length-S.teams[x].cards.length||S.teams[y].chips-S.teams[x].chips);
 paint($('over'),`<div class="prize"><img src="art/prize.webp" alt=""></div><p class="speech">${S.teams.length<2&&b<S.target?'The dealer tips his halo.':win.length>1?'The clock has one missing hand. You’ll have to share it.':'The clock never had a hand. Now it’s '+(pad?(win.includes(me)?'yours.':'theirs.'):S.teams.length<2?'yours.':'theirs.')}</p>`+(win.length==1?`<ol class="fin" aria-label="The winning timeline" style="--n:${b}">${[...S.teams[win[0]].cards].sort((x,y)=>card(x).y-card(y).y).map(id=>`<li>${card(id).y}</li>`).join('')}</ol>`:'')+(S.teams.length>1?`<ol class="stand n${order.length}">${order.map(i=>`<li class="${win.includes(i)?'win':''}" style="--c:${COL[i]}">${chip(i)}<span class="nm">${esc(S.teams[i].name)}</span><span class="yrs">${[...S.teams[i].cards].sort((x,y)=>card(x).y-card(y).y).map(id=>`<i>${card(id).y}</i>`).join('')}</span><b>${S.teams[i].cards.length}</b></li>`).join('')}</ol>`:''));return win}
function render(){
 if(S.phase=='lobby'){$('game').hidden=true;seen=shown='';document.title='The Time Table';Stage.update({phase:'lobby',teams:S.teams,pad:role=='pad'});role=='pad'?joinView():lobbyView();if(!inLobby){inLobby=true;Moments.enter?.('lobby',{S,pad:role=='pad'})}return}
 inLobby=false;$('lobby').hidden=true;$('join').hidden=true;const G=$('game');G.hidden=false;const pad=role=='pad',ph=phase(),hush=veiled(),has=S.cur!=null,solo=S.teams.length<2,my=pad&&me===S.turn;
 G.className=(hush&&solo?'deal':ph)+(pad?' pad':'')+(hush?' hush':'')+(solo?' solo':'')+(my?' my':'');G.style.setProperty('--me',COL[pad?me:S.turn]);bar(pad);
 const nm=T().name,k=has?card(S.cur):null,can=rivals(),bets=Object.keys(S.bets).length,tight=!pad&&!flat()&&line().length>6&&innerHeight<760,brief=!pad&&!flat()&&innerHeight<720&&innerWidth<600,claims=bets>2||tight&&bets?`${plural(bets,'chip')} down.`:Object.keys(S.bets).map(i=>`${S.teams[i].name} says ${between(S.bets[i])}.`).join(' ');let say='',sub='';
 if(ph=='pick'){say=my||solo?'Your turn. Pick a category':pad?`${nm} is picking a category`:`${nm}, pick a category`}
 if(ph=='deal'){say=pad&&!my?`${nm} is thinking`:'When did it come out?';sub=pad&&!my?(S.teams[me].chips?'Get a chip ready.':''):S.spin<S.teams.length&&line().length<2?`Play the clip, then slide the card before or after ${line().length?card(line()[0]).y:'the others'}.`:''}
 if(ph=='deal'&&my&&clipOn)sub='The clip is on the big screen. Go back when you’re ready to guess.';
 if(ph=='steal'&&!hush){
  if(pad&&!my){const down=S.bets[me]!=null;say=down?'Your chip is down':S.teams[me].chips?'Think they’re wrong?':'You’re out of chips';sub=down?'Right spot, and the card is yours.':S.teams[me].chips?'Put a chip where it really goes. Get it right and you steal the card.':'Win one with dealer’s choice.'}
  else if(!pad&&stealFor!=null){say=`${S.teams[stealFor].name}, where does it go?`;sub='Tap a gap to stake your chip. It costs one.'}
  else{say='Any challengers?';sub=tight&&bets&&can.length?'':my?(bets?claims:'Reveal it when everyone’s ready.'):bets?claims+(can.length?' Anyone else?':''):can.length?brief?'Wrong spot? Stake a chip, steal the card.':`Think ${nm} has it wrong? Stake a chip on the right spot and steal the card.`:'Nobody has a chip to challenge with.'}}
 if(hush)say='Eyes on the big screen';
 if(ph=='reveal'){const r=S.res;say=r.ok?(my||solo?'You keep it':nm+' keeps it'):r.st!=null?(pad&&r.st===me?'You steal it':S.teams[r.st].name+' steals it'):'The card burns';sub=r.ok?(S.dc?'Dealer’s choice pays a chip.':''):r.st!=null?'Right spot. One chip well spent.':solo?'Wrong spot. Slide on.':bets?'Nobody had the right spot.':'Wrong spot, and nobody called it.'}
 if(ph=='over'){const w=ending(pad),b=best(),names=w.map(i=>S.teams[i].name);say=solo?(b>=S.target?`You filled your timeline in ${S.used.length-1} tries`:'That’s the whole deck'):pad&&w.length==1&&w[0]===me?'You win the table!':names.join(' and ')+(w.length>1?' tie!':' wins the table!')}
 // while the answer is on its way the desk is frozen: words and keys stay where they are, unseen, so nothing moves and nothing is given away
 if(hush&&!$('ask').style.minHeight)$('ask').style.minHeight=$('ask').offsetHeight+'px';if(!hush)$('ask').style.minHeight='';
 if(!hush||pad){paint($('say'),ph=='reveal'?`<b class="yr">${k.y}!</b> <span>${esc(say)}</span>`:esc(say));words($('sub'),sub);$('sub').hidden=!sub;$('ask').hidden=!say&&!sub}
 document.title=(ph=='over'?'':solo||my?'Your turn · ':own(nm)+' turn · ')+'The Time Table';
 pick(ph=='pick'&&canPlay());$('over').hidden=ph!='over';if(ph=='over')snug($('over'),'.nm',.8);$('tray').hidden=ph=='over'||ph=='pick';words($('whose'),(solo||my?'Your':own(nm))+' timeline');
 const wait=ph=='pick';$('rack').hidden=!wait;if(wait){const i=pad?me:S.turn;$('rack').className=(pad&&!my?'full':'')+(seats()[i].cards.length>7?' many':'');paint($('rack'),rack(i,pad||solo?'Your timeline':esc(own(nm))+' timeline'))}
 const A=[],add=(html,fn,cl='',o={})=>A.push({html,fn,cl,...o}),F=flat(),showing=pad&&clipOn,clipKey=showing?cap('Back to the table'):cap('Play the clip',IC.play),clip=()=>{if(showing)snap();act({t:showing?'stop':'play'})},move=d=>()=>{snap();act({t:'pos',p:lim(0,S.pos+d,line().length)})};
 if(canPlay()&&!hush){
  if(ph=='deal'){add(clipKey,clip,'play');add(cap('',F?IC.left:IC.up),move(-1),'sq',{label:'Move earlier'});add(cap('',F?IC.right:IC.down),move(1),'sq',{label:'Move later'});add(cap('Swap · 1 chip'),()=>{snap();act({t:'swap'})},'swap',{dis:T().chips<1||!left(S.cat).length});add(cap(solo?'Reveal it':'Lock it in'),()=>act({t:'lock'}),'hot chrome')}
  if(ph=='steal'){add(clipKey,clip,'clip');add(cap('Reveal the year'),()=>act({t:'show'}),'hot play')}
  if(ph=='reveal'){add(clipKey,clip,'clip');add(cap(best()>=S.target?'See the result':solo?'Next card':'Next team'),()=>act({t:'next'}),'hot play')}}
 if(ph=='over'&&!pad)add(cap('Play again'),()=>{S.phase='lobby';sync()},'hot play');
 if(!hush){const R=ph=='steal'&&!pad?can:[];$('dare').hidden=!R.length;$('dare').className='n'+R.length;keys($('dare'),R.map(i=>({label:S.teams[i].name+' challenges',html:cap(`<b>${esc(S.teams[i].name)}</b>${R.length>3?'':' <i>challenges</i>'}`,chip(i)),cl:'rival'+(stealFor==i?' armed':''),on:stealFor==i,fn:()=>{stealFor=stealFor==i?null:i;snap();render()}})));snug($('dare'),'.cap b',.76);
 keys($('acts'),A);$('acts').hidden=!A.length}
 purse(pad&&!my&&ph!='over',ph=='steal'&&!hush);
 if(!$('tray').hidden)layout();else{els.forEach(e=>e.remove());els.clear();$('line').querySelectorAll('.slot,.peg').forEach(e=>e.remove())}
 glow(ph,has?card(S.cur).c:null);
 Stage.update({phase:ph,hush,cat:has?card(S.cur).c:null,teams:seats(),turn:S.turn,spin:S.spin,target:S.target,res:ph=='reveal'?S.res:null,year:ph=='reveal'?card(S.cur).y:null,pad});
 if(keyed&&(document.activeElement==document.body||!document.activeElement))($('game').querySelector(ph=='pick'?'#cats button':ph=='deal'?'.pc.cur':'#acts .hot'))?.focus({preventScroll:true});   // keyboard players never lose their place
 const k2=key();if(k2!==seen){seen=k2;const ctx={S,pad,card:has?card(S.cur):null,line:$('line'),el:els.get(S.cur)||null};
  if(S.phase=='reveal'){let done=0;const out=()=>{if(done++||key()!==k2)return;shown=k2;render();Moments.outcome(ctx)};setTimeout(out,Moments.REVEAL_LIMIT);Moments.reveal(ctx).then(out,out)}
  else{if(S.phase=='pick')closeVideo();Moments.enter(S.phase,ctx)}}
}
addEventListener('keydown',()=>keyed=true,true);addEventListener('pointerdown',()=>keyed=false,true);

/* ---------- sliding the card: it has weight, so it follows your hand rather than sticking to it ---------- */
const place=()=>{const d=drag,G=$('line')._G;d.at+=(d.to-d.at)*.42;d.side+=(d.sideTo-d.side)*.3;d.v+=((d.to-d.at)-d.v)*.3;const tilt=lim(-5,d.v*(G.F?.09:.12),5);d.el.style.transform=G.F?`translate(${d.at.toFixed(1)}px,${(d.side-.5*G.R).toFixed(1)}px) scale(1.035) rotate(${tilt.toFixed(2)}deg)`:`translate(${(d.side+.1*G.R).toFixed(1)}px,${(d.at-.1*G.R).toFixed(1)}px) scale(1.025) rotate(${tilt.toFixed(2)}deg)`;d.raf=requestAnimationFrame(place)};
$('line').addEventListener('pointerdown',e=>{const c=e.target.closest('.pc.cur');if(!c||S.phase!='deal'||!canPlay()||drag)return;e.preventDefault();c.focus({preventScroll:true});c.setPointerCapture(e.pointerId);const G=geo(),o=G.cur;drag={p0:G.F?e.clientX:e.clientY,s0:G.F?e.clientY:e.clientX,o,at:o,to:o,side:0,sideTo:0,v:0,el:c};Sound.play('lift');try{navigator.vibrate?.(12)}catch{}layout();place()});
$('line').addEventListener('pointermove',e=>{if(!drag)return;const G=geo(),n=G.n,o=G.F?G.off(0)-(S.pos==0?G.size+G.air:0):0,a=G.F?e.clientX:e.clientY,s=G.F?e.clientY:e.clientX;drag.to=lim(o-.8*G.R,drag.o+a-drag.p0,o+n*G.step+.8*G.R);drag.sideTo=lim(-1.6*G.R,(s-drag.s0)*.25,G.F?.2*G.R:1.6*G.R);
 const p=lim(0,Math.round((drag.to-o)/G.step),n);if(p!==S.pos){snap();if(role=='pad')act({t:'pos',p});else{S.pos=p;conns.forEach(c=>c.open&&c.send({S}));layout()}}});
const drop=()=>{if(!drag)return;cancelAnimationFrame(drag.raf);drag=null;Sound.play('slide');layout();if(role!='pad')sync()};
$('line').addEventListener('pointerup',drop);$('line').addEventListener('pointercancel',drop);
$('line').addEventListener('keydown',e=>{const d={ArrowUp:-1,ArrowLeft:-1,ArrowDown:1,ArrowRight:1}[e.key];if(d&&S.phase=='deal'&&canPlay()){e.preventDefault();snap();act({t:'pos',p:lim(0,S.pos+d,line().length)});els.get(S.cur)?.focus()}});
const relay=()=>{if(!$('tray').hidden&&S.phase!='lobby'&&!drag)layout()};new ResizeObserver(relay).observe($('line'));
bigMQ.addEventListener('change',()=>{if(S.phase!='lobby')render()});document.fonts?.ready.then(()=>{wide.clear();if(S.phase!='lobby'){$('bar')._h=$('dare')._s=null;if(!drag&&!veiled())render()}else if(role=='pad')joinView()});

/* ---------- the clip: grows out of Sterling's visor into the house screen ---------- */
let vt,back=null;const tvAt=()=>{const R=Stage.visorRect()||{},q=$('tv').querySelector('.screen').getBoundingClientRect(),W=innerWidth,H=innerHeight,w=R.width>4?R.width:W*.2,h=R.width>4?R.height:W*.07,cx=R.width>4?R.left+w/2:W/2,cy=R.width>4?R.top+h/2:H*.3,s=w/q.width,qx=q.left+q.width/2,qy=q.top+q.height/2;
 return{transform:`translate(${cx-qx*s}px,${cy-qy*s}px) scale(${s})`,clipPath:`inset(${qy-h/s/2}px ${W-qx-w/s/2}px ${H-qy-h/s/2}px ${qx-w/s/2}px round ${h/s*.42}px)`}};
function closeVideo(){clearTimeout(vt);const tv=$('tv'),was=!tv.hidden,m=tv.querySelector('video');if(m){m.onerror=null;m.pause();m.removeAttribute('src');m.load()}
 if(was&&!still&&tv.classList.contains('full')){const g=document.createElement('div'),at=tvAt();g.id='tvgone';document.body.append(g);g.animate([{transform:'none',clipPath:'inset(0px 0px 0px 0px round 0px)',opacity:1},{...at,opacity:1,offset:.85},{...at,opacity:0}],{duration:360,easing:'cubic-bezier(.5,0,.3,1)'}).onfinish=()=>g.remove()}
 if(clipOn){clipOn=false;tell()}
 tv.hidden=true;tv.innerHTML='';tv.className='';Sound.duck(false);Stage.clip(false);if(was&&back?.isConnected)back.focus({preventScroll:true});back=null}
function openVideo(){const k=card(S.cur),tv=$('tv'),open=phase()!='reveal',url='https://www.youtube.com/watch?v='+k.v;closeVideo();back=document.activeElement;Stage.clip(true);
 const full=!k.a?url:k.a.includes('/')?'https://archive.org/download/'+k.a:'https://archive.org/embed/'+k.a+'?autoplay=1',title=open?MYST[k.c]:esc(k.n)+', '+k.y;
 const warn=open&&(k.sp||k.s)?`<p class="warn">${k.sp?'Spoiler: this clip’s web address gives away the year. '+(S.teams.length<2?'Look at the video, not the address bar.':'Have a rival open it and cover the address bar.'):'Spoiler: the YouTube page’s title gives away the year. Use it only if the clip won’t play.'}</p>`:'';
 tv.innerHTML=(HOSTED?`<div class="screen"><div class="vid"></div></div><div class="foot"><p class="ttl">${title}</p><button id="alt" class="key">${cap('Won’t play?')}</button><button id="tvx" class="key chrome">${cap('Back to the table')}</button></div>`
 :`<div class="screen"><div class="msg"><h2>${open?'Mystery clip':title}</h2><p>${open?'It opens as just the video. No sound? Tap the speaker. Then come back to place your card.':'It opens as just the video.'}</p>${warn}<a class="key play hot" href="${full}" target="_blank" rel="noopener">${cap('Watch the clip',IC.play)}</a><div class="row"><a class="key" href="${url}" target="_blank" rel="noopener">${cap('Won’t play? Try YouTube')}</a><button id="tvx" class="key">${cap('Back to the table')}</button></div></div></div>`)+'<i class="flash"></i>';
 tv.className=k.c+(HOSTED?'':' ask');tv.hidden=false;Sound.play('visor');Sound.duck(true);$('tvx').onclick=closeVideo;if(HOSTED)k.m?playFile(k,url):playYT(k,url);
 const wait=still?0:HOSTED?900:520,open2=()=>{tv.classList.add('full');$('tvx')?.focus({preventScroll:true})};
 if(!still){const at=tvAt(),end={transform:'none',clipPath:'inset(0px 0px 0px 0px round 0px)'};tv.animate([at,at],{duration:wait});tv.animate([at,end],{duration:620,delay:wait,easing:'cubic-bezier(.6,0,.15,1)',fill:'backwards'})}
 vt=setTimeout(open2,wait);clipOn=true;tell()}
// hosted: the browser's own player first, YouTube when that fails
function playFile(k,url){const box=$('tv').querySelector('.vid'),m=document.createElement('video'),note=(t,label,fn,sub='')=>{box.querySelector('.note')?.remove();const d=document.createElement('div');d.className='note'+(label?'':' load');d.innerHTML=`${label?'':'<span class="reel">'+IC.play+'</span>'}<h2>${t}</h2>${sub?`<p>${sub}</p>`:''}`+(label?`<button class="key play hot">${cap(label,IC.play)}</button>`:'');if(label)d.querySelector('button').onclick=fn;box.append(d)};
 m.controls=m.playsInline=m.autoplay=true;m.setAttribute('playsinline','');m.preload='auto';m.title='Clip';m.src='https://archive.org/download/'+k.m;box.replaceChildren(m);note('Loading the clip');
 m.onplaying=()=>box.querySelector('.note')?.remove();m.onerror=()=>note('This clip won’t load','Try YouTube',()=>playYT(k,url),'YouTube has the same one.');
 $('alt').onclick=()=>playYT(k,url);
 m.play()?.catch(e=>{if(e.name=='NotAllowedError')note('Ready when you are','Start the clip',()=>m.play())})}
function playYT(k,url){const box=$('tv').querySelector('.vid'),m=box.querySelector('video');if(m){m.onerror=null;m.pause();m.removeAttribute('src');m.load()}
 box.innerHTML=`<iframe title="Clip" referrerpolicy="strict-origin-when-cross-origin" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" src="https://www.youtube.com/embed/${k.v}?autoplay=1&playsinline=1&rel=0&controls=0&iv_load_policy=3"></iframe>`;
 const a=document.createElement('a');a.className='key';a.href=url;a.target='_blank';a.rel='noopener';a.innerHTML=cap('Open in YouTube');$('alt')?.replaceWith(a);
 if(k.s&&phase()!='reveal')$('tv').querySelector('.ttl').innerHTML='Careful: the YouTube page’s title gives away the year.'}
addEventListener('keydown',e=>{if(e.key=='Escape')closeVideo();if(e.key=='Tab'&&!$('tv').hidden){const f=[...$('tv').querySelectorAll('button,a,video,iframe')],i=f.indexOf(document.activeElement);if(f.length&&(i<0||(e.shiftKey?i==0:i==f.length-1))){e.preventDefault();f[e.shiftKey?f.length-1:0].focus()}}});

/* ---------- lobby ---------- */
const label=(id,html)=>$(id).innerHTML=html;
label('start',cap('Deal me in'));label('solo',cap('Play solo'));label('resume',cap('Resume the last game'));label('addTeam',cap('Add a team',IC.plus));label('rulesB',cap('How it plays'));label('phones',cap('Use phones as controllers',IC.phone));$('codef').querySelector('button').innerHTML=cap('Join a table');label('stay',cap('Keep playing'));label('go',cap('Go to lobby'));label('rulesX',cap('Got it'));
$('stay').onclick=()=>$('leave').close();$('go').onclick=()=>{$('leave').close();toLobby()};$('rulesB').onclick=()=>$('rules').showModal();$('rulesX').onclick=()=>$('rules').close();
['leave','rules'].forEach(i=>$(i).addEventListener('click',e=>{if(e.target==$(i))$(i).close()}));
function lobbyView(){$('join').hidden=true;$('lobby').hidden=false;$('resume').hidden=!old;
 if(!$('teams').contains(document.activeElement)||$('teams').children.length!=S.teams.length){$('teams').innerHTML=S.teams.map((t,i)=>`<div class="tm" style="--c:${COL[i]}">${chip(i)}<input id="tm${i}" value="${esc(t.name)}" maxlength="18" autocomplete="off" spellcheck="false" aria-label="Team ${i+1} name (${SUITNAME[i]})"><button ${S.teams.length<2?'disabled':''} aria-label="Remove ${esc(t.name)}">${IC.x}</button></div>`).join('');
 [...$('teams').children].forEach((d,i)=>{const f=d.querySelector('input');f.oninput=e=>{S.teams[i].name=e.target.value||'Team '+(i+1);tell()};f.onfocus=()=>{if(/^Team \d$/.test(f.value))f.select()};f.onkeydown=e=>{if(e.key=='Enter')f.blur()};d.querySelector('button').onclick=()=>{snap();S.teams.splice(i,1);sync()}})}
 $('addTeam').hidden=S.teams.length>5;$('teams').className='n'+S.teams.length;keys($('target'),[5,7,10].map(n=>({html:cap(n),cl:'num'+(S.target==n?' sel':''),on:S.target==n,label:n+' cards to win',fn:()=>{snap();S.target=n;sync()}})));
 $('phones').hidden=$('codef').hidden=!HOSTED||!!peer;$('room').hidden=!peer||!$('room')._h;words($('modeNote'),HOSTED?'':'Clips open full screen from the Internet Archive. Pass one phone around the table, or play solo.');$('modeNote').hidden=HOSTED}
$('addTeam').onclick=()=>{snap();S.teams.push({name:'Team '+(S.teams.length+1),chips:3,cards:[]});sync()};
$('solo').onclick=()=>{S.teams=[{name:'You',chips:3,cards:[]}];$('start').click()};
$('start').onclick=()=>{old=null;S.used=[];S.turn=0;S.spin=0;S.cur=null;S.res=null;S.bets={};S.teams.forEach(t=>{t.chips=3;t.cards=[draw()]});S.phase='pick';seen=shown='';Sound.play('start');sync()};
try{old=JSON.parse(localStorage.timeTable||'null')}catch{}
if(!old||old.phase=='lobby'||old.phase=='over'||!old.teams?.length)old=null;
$('resume').onclick=()=>{const g=old,rm=S.room;if(!g)return;old=null;S=g;S.room=rm||g.room;if(g.room&&!peer&&HOSTED)host(g.room);sync()};

/* ---------- phones ---------- */
const CDN='https://cdn.jsdelivr.net/npm/',lib=s=>new Promise((ok,no)=>{const e=document.createElement('script');e.src=s;e.onload=ok;e.onerror=no;document.head.append(e)});
const cfg=()=>window.PEER_CFG||{},pid=c=>'the-time-table-'+c.toLowerCase();
/* The direct link (PeerJS) needs a network that lets two devices talk to each other. Guest wifi, mobile data and many routers do not, so there is a way round:
   small messages through a public MQTT relay. The table listens on every relay; a phone tries one after another. Team names and the state of the game are all that passes. */
const RELAYS=()=>window.RELAYS||['wss://broker.hivemq.com:8884/mqtt','wss://broker.emqx.io:8084/mqtt'],road=c=>'the-time-table/1/'+c.toLowerCase();
const mq=()=>window.mqtt?Promise.resolve():lib(window.MQTT_JS||CDN+'mqtt@5.10.1/dist/mqtt.min.js');
const read=m=>{try{return JSON.parse(m.toString())}catch{return null}};
function relayHost(code,ready){mq().then(()=>RELAYS().forEach(url=>{const q=mqtt.connect(url,{reconnectPeriod:4000,connectTimeout:8000}),R=road(code),pads=new Map();
 q.on('connect',()=>q.subscribe(R+'/up',{qos:1},e=>e||ready()));q.on('error',()=>{});
 const drop=c=>{c.open=false;pads.delete(c.id);left_(c)};
 q.on('message',(t,m)=>{const d=read(m);if(!d||typeof d.id!='string'||!/^[a-z0-9]{6,20}$/.test(d.id))return;let c=pads.get(d.id);
  if(d.bye){c&&drop(c);return}
  if(!c){if(pads.size>23)return;c={id:d.id,open:true,send:o=>q.publish(R+'/down/'+d.id,JSON.stringify(o),{qos:1})};pads.set(d.id,c);seated(c)}
  c.seen=Date.now();if(d.ping)c.send({pong:1});if(d.a)heard(c,d.a)});
 setInterval(()=>pads.forEach(c=>Date.now()-c.seen>30000&&drop(c)),5000)}),()=>{})}
function relayJoin(code,url,{open,data,close}){const id=Math.random().toString(36).slice(2,12).padEnd(8,'0'),R=road(code),q=mqtt.connect(url,{reconnectPeriod:0,connectTimeout:6000});let seen=Date.now(),done=false,beat;
 const say=o=>q.publish(R+'/up',JSON.stringify({id,...o}),{qos:1}),end=()=>{if(done)return;done=true;c.open=false;clearInterval(beat);q.end(true);close()},c={open:false,send:a=>say({a}),close:()=>{if(q.connected)say({bye:1});end()}};
 q.on('connect',()=>q.subscribe(R+'/down/'+id,{qos:1},e=>{if(e)return end();say({ping:1});beat=setInterval(()=>{if(Date.now()-seen>(c.open?26000:7000))end();else say({ping:1})},c.open?8000:3500)}));
 q.on('message',(t,m)=>{seen=Date.now();const d=read(m);if(!d)return;if(!c.open){c.open=true;open(c)}if(d.S)data(d)});q.on('error',end);q.on('close',end);return c}
const seated=c=>{conns.push(c);c.send({S,clip:clipOn});cnt()},left_=c=>{conns=conns.filter(x=>x!=c);cnt()};
const heard=(c,a)=>{if(!a||typeof a!='object')return;if(a.t=='hi'){c.team=a.team;return}if(a.t=='name'?S.teams[a.i]:Number.isInteger(c.team))apply(a,c.team??-1)};
async function host(code){role='host';S.room=code||Array.from({length:4},()=>'BCDFGHJKLMNPQRSTVWXZ'[Math.random()*20|0]).join('');
 try{await Promise.all([lib(window.PEER_JS||CDN+'peerjs@1.5.4/dist/peerjs.min.js'),lib(window.QR_JS||CDN+'qrcode-generator@1.4.4/qrcode.js')])}catch{role='local';return toast('Couldn’t load phone linking. Check the internet connection.')}
 const shown_=()=>{const u=location.href.split('#')[0]+'#'+S.room,q=qrcode(0,'M');q.addData(u);q.make();$('room').hidden=false;paint($('room'),`<div class="qr">${q.createSvgTag({cellSize:4,margin:0,scalable:true})}</div><div class="tx"><p>Scan to join, or open this page and use code</p><b>${S.room}</b><span id="pc">No phones yet</span></div>`);cnt();render()};
 relayHost(S.room,()=>{if(!$('room')._h)shown_()});
 const go=()=>{peer=new Peer(pid(S.room),cfg());
  peer.on('open',shown_);
  peer.on('connection',c=>{c.on('open',()=>seated(c));c.on('data',a=>heard(c,a));c.on('close',()=>left_(c))});
  peer.on('disconnected',()=>setTimeout(()=>peer&&!peer.destroyed&&peer.reconnect(),1500));
  peer.on('error',e=>{if(e.type=='unavailable-id'){peer.destroy();setTimeout(go,2500)}else if(e.type!='peer-unavailable')toast('Phone link trouble: '+e.type)})};go()}
const cnt=()=>{if($('pc'))$('pc').textContent=conns.length?conns.length+(conns.length==1?' phone':' phones')+' connected':'No phones yet'};
$('phones').onclick=()=>{snap();host()};$('codef').onsubmit=e=>{e.preventDefault();const c=$('codei').value.trim().toUpperCase();if(!/^[A-Z]{4}$/.test(c))return toast('Room codes are four letters');location.hash=c;join(c)};
function joinView(){$('lobby').hidden=true;$('game').hidden=true;const j=$('join');j.hidden=false;j.style.setProperty('--c',me!=null?COL[me]:'#e0b071');
 if(me!=null&&S.teams[me]){if(j.contains(document.activeElement)&&document.activeElement.id=='jn')return;j.className='in';j.innerHTML=`<div class="big">${chip(me)}</div><h1>You’re in</h1><p>Name your team, then keep an eye on the big screen.</p><input id="jn" maxlength="18" autocomplete="off" spellcheck="false" aria-label="Team name" value="${esc(S.teams[me].name)}"><button class="key" id="sw">${cap('Switch teams')}</button>`;$('jn').onchange=e=>act({t:'name',i:me,v:e.target.value});$('jn').onkeydown=e=>{if(e.key=='Enter')e.target.blur()};$('sw').onclick=()=>{me=null;joinView()};return}
 j.className='pick';j.innerHTML=`<h1>Pick your team</h1><p>${up?.open?'Several phones can share one team.':'Finding the table…'}</p>`+(up?.open?`<div class="slabs">${S.teams.map((t,i)=>`<button class="slab" style="--c:${COL[i]}">${chip(i)}<b>${esc(t.name)}</b></button>`).join('')}</div>`:'<div class="seek" aria-hidden="true"><i></i></div>');snug(j,'.slab b',.7);j.querySelectorAll('button').forEach((b,i)=>b.onclick=()=>{me=i;try{sessionStorage.tt=S.room+i}catch{}up.send({t:'hi',team:i});snap();render()})}
async function join(code){role='pad';document.documentElement.classList.add('handset');S.room=code;joinView();try{await lib(window.PEER_JS||CDN+'peerjs@1.5.4/dist/peerjs.min.js')}catch{$('join').innerHTML='<h1>No connection</h1><p>Check the internet, then reload this page.</p>';return}
 // the direct link first; if it has not opened in four seconds, a relay as well, and whichever opens first is kept
 let p,busy,alt,via=null,turn=0,slow,round=0;const again=()=>{if(busy||up?.open)return;busy=setTimeout(()=>{busy=0;link()},1800)};
 const got=(c,how)=>{if(up?.open){if(up!==c)c.close();return}up=c;via=how;clearTimeout(slow);if(how=='direct'){alt?.close();alt=null}else if(p&&!p.destroyed)p.destroy();
  try{const s=sessionStorage.tt;if(me==null&&s?.startsWith(code))me=+s.slice(4)}catch{}if(me!=null)c.send({t:'hi',team:me})};
 const news=(c,d)=>{if(c!==up||!d?.S)return;clipOn=!!d.clip;if(drag)return;S=d.S;if(me!=null&&!S.teams[me])me=null;if(me==null&&S.phase!='lobby'){$('game').hidden=true;joinView()}else render()};
 const lost=c=>{if(up===c){up=null;via=null;if(me==null)joinView();again()}};
 const round_=async()=>{if(up?.open||alt)return;try{await mq()}catch{return}if(up?.open||alt)return;const url=RELAYS()[turn++%RELAYS().length],c=relayJoin(code,url,{open:c=>got(c,'relay'),data:d=>news(c,d),close:()=>{if(alt===c)alt=null;up===c?lost(c):setTimeout(round_,600)}});alt=c};
 const link=()=>{if(up?.open)return;if(p&&!p.destroyed)p.destroy();const n=++round;p=new Peer(cfg());p.on('open',()=>{const c=p.connect(pid(code),{reliable:true});if(!c)return;c.on('open',()=>got(c,'direct'));c.on('data',d=>news(c,d));c.on('close',()=>lost(c))});p.on('error',()=>{if(n==round&&via!='relay')again()});
  clearTimeout(slow);slow=setTimeout(()=>{round_();slow=setTimeout(()=>{const e=$('join').querySelector('p');if(!up?.open&&e&&me==null)e.textContent='Still looking. Check that the big screen is on and shows the code '+code+'.'},11000)},turn?0:4000)};link();
 addEventListener('visibilitychange',()=>{if(!document.hidden&&!up?.open)again()})}
const code=location.hash.slice(1).toUpperCase();
const soon=window.requestIdleCallback||(f=>setTimeout(f,900));addEventListener('load',()=>setTimeout(()=>soon(()=>['emblem-film','emblem-product','emblem-pop','emblem-house',...Object.keys(CATS).map(c=>'card-'+PIC[c]+(flat()?'-tall':''))].forEach(n=>{new Image().src='art/'+(/^emblem/.test(n)&&document.documentElement.classList.contains('lite')?'s/':'')+n+'.webp'})),1200));
window.claude?.hot?.snapshot?.(()=>S);
if(HOSTED&&/^[A-Z]{4}$/.test(code))join(code);else{const d=window.claude?.hot?.data;if(d?.teams){S=d}render()}
}
