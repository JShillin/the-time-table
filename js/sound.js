/* Sound: the house band two rooms away at 3 a.m., and everything you can touch. All of it is worked out here: no audio files.
   play(name,opts)  gives back the seconds until its accent. tap lift slide deal lock chip start visor roll land right wrong steal win, and burn spark fly breath
   scene(name,opts) lobby pick think tension hush win. Scenes change on the bar line; hush is at once, and leaving a hush starts a new bar at once.
                    opts {bars, then}: after that many bars move on to the scene `then`
   duck(on) music right out while a clip plays · mute(on), muted · on('step',fn) fn(step 0-15, level 0-4, audio time) · pad(on) for phones used as controllers
   How it works: bank() makes short recordings of each instrument (strings, struck metal, electric piano), rig() is the mixing desk, and a clock books notes a little ahead. */
const Sound=(()=>{
const SR=44100,TAU=Math.PI*2,STEP=60/Riff.BPM/4,SWING=Riff.SWING*STEP,RIFF=Riff.STEPS,{exp,sin,tanh,min,max,abs,PI}=Math;
let seed=9;const rnd=()=>(seed=seed*16807%2147483647)/2147483647,nz=()=>rnd()*2-1,hz=m=>440*2**((m-69)/12);

/* ---------- making sounds, sample by sample ---------- */
const wave=(sec,f)=>{const n=sec*SR|0,o=new Float32Array(n);for(let i=0;i<n;i++)o[i]=f(i/SR,i);return o};
const add=(a,b,g=1,at=0)=>{const s=at*SR|0;for(let i=0;i<b.length&&i+s<a.length;i++)a[i+s]+=b[i]*g;return a};
const long=(sec,...parts)=>{const o=new Float32Array(sec*SR|0);parts.forEach(([b,g,at])=>add(o,b,g,at));return o};
// finish: no offset, no click at either end, peak at `p`
function done(o,p=.9,fade=.012,rise=.0006){let dc=0,x1=0,m=0;const k=1-TAU*18/SR;for(let i=0;i<o.length;i++){const x=o[i];dc=x-x1+k*dc;x1=x;o[i]=dc}const F=min(o.length,fade*SR|0),A=rise*SR|0;for(let i=0;i<F;i++)o[o.length-1-i]*=.5-.5*Math.cos(PI*i/F);for(let i=0;i<A;i++)o[i]*=i/A;for(const v of o)m=max(m,abs(v));if(m)for(let i=0;i<o.length;i++)o[i]*=p/m;return o}
// a filter whose cutoff can move every sample
function filt(q=.7){let a=0,b=0;const r={lp:0,bp:0,hp:0},k=1/q;return(x,f)=>{const g=Math.tan(PI*min(f,SR*.45)/SR),h=(x-(g+k)*a-b)/(1+g*(g+k)),v=g*h+a,l=g*v+b;a=g*h+v;b=g*v+l;r.hp=h;r.bp=v*k;r.lp=l;return r}}
// struck things: a handful of ringing modes [hertz, decay seconds, loudness]
const modes=(sec,list,det=0)=>{const o=new Float32Array(sec*SR|0);for(const[f0,d,g]of list){const f=f0*(1+nz()*det),k=exp(-1/(d*SR)),c=2*Math.cos(TAU*f/SR)*k,k2=k*k;let y1=0,y2=-sin(TAU*f/SR)*g,y0;for(let i=0;i<o.length;i++){y0=c*y1-k2*y2;y2=y1;y1=y0;o[i]+=y0}}return o};
const puff=(sec,f,q,env,type='bp')=>{const F=filt(q),fn=typeof f=='function';return wave(sec,t=>F(nz(),fn?f(t):f)[type]*env(t))};
// a plucked string: a pulse goes round a loop of one wavelength, losing its top each time
function string(f,sec,{t60=1.4,bright=.5,pos=.18,grit=.2,glide=.006}={}){const n=sec*SR|0,o=new Float32Array(n),P=SR/f,D=P-(1-bright)/bright,L=Math.ceil(P)+8,z=new Float32Array(L),g=10**(-3/(f*t60));let lp=0,x=0;
 for(let i=0;i<n;i++){const d=max(2,D*(1-glide*exp(-i/(.028*SR)))),r=i-d,j=Math.floor(r),u=r-j;let s=0;if(j>=0)s=z[j%L]*(1-u)+z[(j+1)%L]*u;lp+=(s-lp)*bright;let v=lp*g;if(i<P){const p=i/P;x+=((p<pos?p/pos:(1-p)/(1-pos))-.5-x)*.6;v+=x+nz()*grit}z[i%L]=v;o[i]=v}return o}
const saw=(p,d)=>{let v=2*p-1;if(p<d){p/=d;v-=p+p-p*p-1}else if(p>1-d){p=(p-1)/d;v-=p*p+p+p+1}return v};

/* ---------- the instruments ---------- */
const BASS=[28,31,33,35,38],ROOT=[0,0,5,0,0,0,5,7];   // riff levels as notes over the root: E G A B D. Eight bars: E E A E, E E A B
function bass(m,how){const f=hz(m),pop=how=='pop',dead=how=='dead',len=dead?.12:pop?.75:1,s=string(f,len,{t60:dead?.07:pop?1.1:1.7,bright:dead?.3:pop?.62:.5,pos:pop?.1:.2,grit:pop?.34:dead?.5:.16,glide:pop?.012:.007}),F=filt(pop?1.3:.9),low=filt(.7),mid=filt(.9),slap=puff(.05,pop?3300:1500,pop?1.6:1.1,t=>exp(-t/(pop?.007:.009))),thud=modes(.09,[[pop?210:95,.02,1]]);
 return done(wave(len,(t,i)=>{const x=s[i]*1.5+(slap[i]||0)*(pop?1.3:dead?1.1:.8)+(thud[i]||0)*(dead?.5:.3)+sin(TAU*f*t)*exp(-t*(dead?40:2.6))*(dead?.1:.34);const y=F(x,(pop?1500:dead?620:760)+(pop?4200:2600)*exp(-t/(pop?.08:.07))).lp;return tanh((y-.78*low(y,88).lp+1.1*mid(y,620).bp)*2.6)}),.9,.05)}
function piano(notes,sec=2.6){return [0,1].map(ch=>{const o=new Float32Array(sec*SR|0);notes.forEach((m,k)=>{const w=TAU*hz(m)*(1+(ch?.0009:-.0009)*(1+k%2))/SR,d=1.5-k*.14,at=k*.0035*SR|0,p=.62+.38*(ch?k/3:1-k/3);for(let i=at;i<o.length;i++){const t=(i-at)/SR,a=w*(i-at);o[i]+=p*(sin(a+(1.35*exp(-t*7)+.32*exp(-t*1.1))*sin(a))*exp(-t/d)+.1*exp(-t*16)*sin(a*7.02)+.035*exp(-t*34)*sin(a*14.1))}});for(let i=0;i<o.length;i++)o[i]=tanh(o[i]*.55);return done(o,.8,.3,.0025)})}
function brass(notes,sec,{scoop=.045,cut=2600,fall=0}={}){return [0,1].map(ch=>{const o=new Float32Array(sec*SR|0),F=filt(.85),G=filt(.6),br=filt(1.2),v=notes.flatMap((m,k)=>[-1,1].map(s=>({f:hz(m)*(1+s*.0024+(ch?.0008:-.0008)*(k+1)),p:rnd(),g:.8+.2*(ch==k%2)}))),short=sec<.5;
 for(let i=0;i<o.length;i++){const t=i/SR,b=1-scoop*exp(-t/.022)-fall*max(0,t-sec*.5)**2/sec;let x=0;for(const y of v){const d=y.f*b/SR;y.p+=d;if(y.p>=1)y.p-=1;x+=saw(y.p,d)*y.g}const e=min(1,t/.014)*(short?exp(-max(0,t-.09)/.05):exp(-max(0,t-.25)/(sec*.32)));x=x/v.length+br(nz(),2200).bp*.05*exp(-t/.05);o[i]=tanh(G(F(x,420+cut*min(1,t/.03)*exp(-max(0,t-.03)/(short?.12:.5))).lp,6500).lp*2.1)*e}return done(o,.8,.05)})}
const clay=(p,g=1)=>add(modes(.1,[[1720*p,.011,.8],[2590*p,.009,1],[3870*p,.006,.7],[5460*p,.004,.45],[640*p,.014,.55]],.01),puff(.012,5200,.8,t=>exp(-t/.0018)),.5*g);
const wah=(notes,sec)=>{const F=filt(3.2),G=filt(.7);let p=0;return wave(sec,t=>{let n=notes[0];for(const x of notes)if(t>=x[0])n=x;const u=t-n[0],f=hz(n[1])*(1-.03*exp(-u/.03)+(n[3]?-.11*min(1,u/n[2])**2:0)+.006*sin(TAU*5.2*t)*min(1,u*4));p=(p+f/SR)%1;const e=min(1,u/.03)*(u>n[2]?exp(-(u-n[2])/.03):1),r=F(saw(p,f/SR),380+1050*sin(PI*min(1,u/n[2]))**1.5);return tanh((r.bp*.9+G(r.lp,1500).lp*.7)*1.5)*e})};
const crackle=(sec,rate,f,shape=()=>1)=>{const o=new Float32Array(sec*SR|0),n=sec*rate|0;for(let i=0;i<n;i++){const at=rnd();if(rnd()<shape(at))add(o,modes(.02,[[f*(.6+rnd()*1.6),.0012+rnd()*.0022,1]]),.15+rnd()**4,at*(sec-.03))}return o};
function hat(sec,d){const F=filt(.9),r=[205.3,304.4,369.6,522.7,540,800].map(f=>f*3.1),n=puff(sec,8600,.7,t=>exp(-t/d));return done(wave(sec,(t,i)=>{let x=0;for(const f of r)x+=(f*t%1)<.5?1:-1;return F(x/6,8200).hp*exp(-t/d)*.8+n[i]*.9}),.7,.01)}
const E9=[55,59,62,66],A13=[55,59,61,66],B7=[51,57,62,66];   // Em9, A13 (or Em6/9), B7#9, all without their root: the bass has it
const MAKE={
 kick:()=>{const F=filt(.8);return done(wave(.3,t=>tanh((sin(TAU*(54*t+2.6*(1-exp(-t/.02))))*exp(-t/.07)*.9+F(nz(),340).bp*2.2*exp(-t/.011))*1.7)),.95,.05)},
 rim:()=>done(add(modes(.16,[[415,.016,.9],[830,.022,.8],[1690,.012,1],[2480,.007,.5]]),puff(.03,2600,.9,t=>exp(-t/.003)),.8)),
 brush:()=>done(add(add(puff(.24,2300,.55,t=>min(1,t/.004)*exp(-t/.055)),puff(.24,5200,.6,t=>min(1,t/.012)*exp(-t/.08)*(.7+.3*sin(TAU*61*t))),.7),modes(.24,[[188,.03,.5],[331,.02,.3]]),.9),.85,.05),
 swish:()=>done(puff(.3,t=>3200+2600*sin(PI*t/.3),.7,t=>sin(PI*min(1,t/.26))**2),.6,.05),
 hatA:()=>hat(.055,.011),hatB:()=>hat(.05,.008),hatO:()=>hat(.34,.09),
 snap:()=>done(add(puff(.14,1900,2.2,t=>exp(-t/.011)),puff(.14,2700,1.6,t=>t>.009?exp(-(t-.009)/.018):0),.8),.8),
 tick:()=>done(modes(.12,[[hz(88),.012,1],[hz(88)*2.41,.006,.6],[520,.01,.5]]),.8),tock:()=>done(modes(.14,[[hz(83),.016,1],[hz(83)*2.37,.008,.45],[390,.014,.6]]),.8),
 e9:()=>piano(E9),a13:()=>piano(A13),b7:()=>piano(B7),high:()=>piano([76,83],3),
 horn:()=>brass([67,71,74,78],.34),hornA:()=>brass([67,71,73,78],.34),hornB:()=>brass([63,69,74,78],.34),hornL:()=>brass([64,71,74,78],1.15,{fall:.16}),
 crash:()=>done(add(puff(1.9,6200,.5,t=>exp(-t/.5),'hp'),modes(1.9,Array.from({length:14},()=>[2600+rnd()*7000,.2+rnd()*.5,.25])),.5),.7,.3),
 room:()=>{const F=filt(.6),o=wave(6,()=>F(nz(),380).lp*.5);add(o,crackle(5.9,4,2600),.32);const n=.4*SR|0;for(let i=0;i<n;i++){const u=i/n;o[i]=o[i]*u+o[o.length-n+i]*(1-u)}return done(o.slice(0,o.length-n),.5,0,0)},   // a needle in a quiet groove; the end is folded into the start so it loops
 hum:()=>wave(4,t=>.7*(.55*sin(TAU*82.5*t)+.34*sin(TAU*165*t)+.2*sin(TAU*247.5*t)+.1*sin(TAU*330.25*t)+.06*sin(TAU*495*t))),   // the neon transformer, in E; whole cycles, so it loops
 breath:()=>{const F=filt(1.1);return done(wave(1.15,t=>F(nz(),420+900*(t/1.15)**1.6).bp*sin(PI*min(1,t/1.15)**1.7)**1.3),.6,.1)},
 // things under your hand
 tap:()=>done(add(modes(.11,[[hz(64),.014,1],[hz(76),.009,.6],[1420,.005,.35]]),puff(.01,2600,.7,t=>exp(-t/.0014)),.35),.8),
 lift:()=>done(add(puff(.13,t=>1500+3800*t/.13,.8,t=>sin(PI*min(1,t/.12))**1.5),modes(.05,[[1900,.004,.6]]),.4),.7),
 slide:()=>{let g=1;return done(long(.24,[puff(.2,t=>2900-900*t/.2,.7,t=>{if(rnd()<.02)g=.55+rnd()*.6;return g*sin(PI*min(1,t/.19)**.6)}),.8],[modes(.07,[[hz(52),.014,1],[720,.006,.4]]),.5,.165]),.75)},
 flick:()=>done(long(.36,[modes(.04,[[2100,.004,1],[3400,.003,.8],[900,.007,.5]]),.7],[puff(.33,t=>900+2600*sin(PI*min(1,t/.33)),1,t=>sin(PI*min(1,t/.32)**.7)**2),1,.012]),.75),
 pat:()=>done(long(.2,[modes(.16,[[hz(52),.022,1],[hz(59),.014,.5],[880,.006,.3]]),1],[puff(.05,1700,.6,t=>exp(-t/.007)),.7]),.85),
 bolt:()=>done(long(.62,[puff(.07,t=>1700+1500*t/.07,2.2,t=>sin(PI*t/.07)*(.6+.4*sin(TAU*140*t))),.55],[modes(.1,[[1240,.012,.6],[2330,.009,.5],[3710,.006,.4]]),.6,.05],[modes(.5,[[hz(40),.055,1.5],[hz(52),.05,.9],[587,.05,.5],[1213,.085,.42],[1894,.07,.34],[2761,.05,.26],[4127,.03,.18]]),1,.082],[puff(.04,1500,.6,t=>exp(-t/.005)),.9,.082]),.92,.1),
 chipA:()=>done(clay(1),.85),chipB:()=>done(clay(.9),.85),chipC:()=>done(clay(1.12),.85),
 tube:()=>done(long(1.1,[modes(.06,[[310,.012,1],[1700,.004,.6]]),.55],[wave(1,t=>{const u=min(1,t/.42);return(.5*sin(TAU*82.4*t)+.32*sin(TAU*164.8*t)+.2*tanh(3*sin(TAU*247.2*t)))*u*u*exp(-max(0,t-.45)/.2)*min(1,(1-t)/.25)}),.6,.03],[wave(.9,t=>sin(TAU*(hz(76)*t-22*(1-exp(-t/.16))))*exp(-t/.22)*min(1,t/.05)),.16,.05],[crackle(.42,60,3000,a=>1-a),.4,.03]),.8,.2),
 ratchet:()=>done(add(modes(.09,[[hz(88),.007,.8],[2470,.006,1],[3990,.004,.6],[610,.009,.6]]),puff(.006,4200,.7,t=>exp(-t/.0012)),.5),.85),
 cog:()=>done(add(modes(.26,[[hz(76),.04,.9],[hz(83),.03,.6],[1890,.02,.6],[3120,.012,.4],[hz(52),.03,.9]]),puff(.01,3000,.7,t=>exp(-t/.002)),.5),.85),
 thunk:()=>done(long(1,[wave(.6,t=>sin(TAU*(41.2*t+1.6*(1-exp(-t/.03))))*exp(-t/.17)*min(1,(.6-t)/.25)),1.2],[modes(.7,[[hz(52),.09,.9],[hz(59),.08,.5],[587,.06,.4],[1213,.1,.3],[1894,.08,.22],[2761,.05,.18]]),.8],[puff(.05,1300,.6,t=>exp(-t/.007)),1]),.95,.2),
 bell:()=>[0,1].map(c=>done(modes(2.4,[[hz(76),.62,1],[hz(83),.5,.62],[hz(90),.4,.4],[hz(76)*(c?2.756:2.74),.2,.24],[hz(88)*(c?1.002:.998),.34,.34],[hz(95),.22,.16]]),.7,.5,.002)),
 womp:()=>done(wah([[0,57,.2],[.27,56,.2],[.54,55,.5,1]],1.25),.8,.12),
 sneak:()=>{const o=new Float32Array(.95*SR|0);[52,55,57,58,59].forEach((m,i)=>add(o,string(hz(m),.2,{t60:.22,bright:.7,pos:.12,grit:.3}),.6+.08*i,i*.085));add(o,string(hz(64),.45,{t60:.6,bright:.75,pos:.1,grit:.3}),1.1,.44);return done(o,.8,.1)},
 flare:()=>{const F=filt(.6),cr=crackle(1.35,130,2300,a=>1-a*.6);return done(wave(1.4,(t,i)=>F(nz(),500+2600*exp(-t/.4)).lp*min(1,t/.07)*exp(-max(0,t-.25)/.38)*.8*(.8+.2*sin(TAU*11*t+2*sin(TAU*3.1*t)))+(cr[i]||0)*.8),.75,.25)},
 glint:()=>[0,1].map(c=>{const o=new Float32Array(1.1*SR|0);[88,95,90,100].forEach((m,i)=>add(o,modes(.7,[[hz(m),.16,1],[hz(m)*2.76,.05,.25]]),(i%2==c?1:.45)*(1-i*.14),i*.045));return done(o,.6,.2,.001)}),
 air:()=>done(puff(.5,t=>500+1900*sin(PI*min(1,t/.5)),.9,t=>sin(PI*min(1,t/.48))**2),.7,.05),
 d0:()=>bass(33,'dead'),d1:()=>bass(28,'dead'),p40:()=>bass(40,'pop')};
for(const r of [0,5,7])BASS.forEach((m,l)=>{const n=m+r,pop=l>2;MAKE[(pop?'p':'t')+n]??=()=>bass(n,pop?'pop':'thumb')});
for(const m of [64,67,69,71,74,76])MAKE['c'+m]=()=>done(string(hz(m-12),.42,{t60:.5,bright:.8,pos:.07,grit:.22,glide:.003}),.8,.05);
const store={};
function bank(n){if(store[n])return store[n];if(!MAKE[n])return null;let v=MAKE[n]();if(!Array.isArray(v))v=[v];const b=new AudioBuffer({length:v[0].length,sampleRate:SR,numberOfChannels:v.length});v.forEach((c,i)=>b.copyToChannel(c,i));return store[n]=b}
// make the recordings while nobody is waiting, one at a time
const idle=window.requestIdleCallback||(f=>setTimeout(()=>f({timeRemaining:()=>8}),60));
function warm(){const q=Object.keys(MAKE),go=d=>{do{const n=q.shift();if(!n)return;try{bank(n)}catch{return}}while(d.timeRemaining()>14);idle(go)};idle(go)}

/* ---------- the arrangement ---------- */
// where each part plays: level by step. The bass follows Riff.STEPS: it speaks when the line moves, and brushes the strings when it rests
const HAT=[.9,.22,.5,.34,.8,.2,.55,.3,.9,.24,.5,.34,.8,.2,.62,.3],
 PEP=[{3:.55,6:1},{3:.6,10:.9,13:.45},{2:.5,6:1},{3:.5,6:.6,11:.9}],PCL=[{1:.35,3:.7,6:1,8:.3,10:.7,13:.9},{1:.3,6:.8,9:.35,10:1,13:.6,15:.4}],CLN=[64,71,69,67,74,69,71,76];
const VOICE=['e9','e9','a13','a13','e9','e9','a13','b7'],HORN=['horn','horn','hornA','hornA','horn','horn','hornA','hornB'],SLOT=[[0,3],[3,6],[0,3,6],[10,11]];
const SCENES={                // g loudness, lp how far the door is open (Hz), wet how much of it is room
 lobby:{g:.2,lp:2100,wet:.5,bass:.57,kick:.54,rim:.34,brush:.72,hat:1.9,ep:.72,clav:.62},
 pick:{g:.2,lp:2700,wet:.34,bass:.54,hat:2,snap:.37},
 think:{g:.2,lp:1900,wet:.55,tick:.56,sparse:.67,low:.46,hum:.5},
 tension:{g:.22,lp:900,to:2400,over:4,wet:.42,pulse:.95,heart:.6,shimmer:.4,rise:1.7,hum:.6},
 hush:{g:.3,lp:1500,wet:.6,hum:.8},
 win:{g:.4,lp:9500,wet:.3,bass:.58,kick:.67,brush:.95,rim:.3,hat:.7,ep:.6,clav:.6,horn:.62}};
const FX={tap:.28,lift:.24,slide:.24,deal:.4,lock:.55,chip:.46,start:.5,visor:.32,roll:.62,land:.85,right:.55,wrong:.2,steal:.45,win:.6,burn:.44,spark:.2,fly:.2,breath:.26};

/* ---------- the mixing desk: works the same live and in a test render ---------- */
function rig(ac){const N=(t,o={},to)=>{const n=ac['create'+t]();for(const k in o)n[k]instanceof AudioParam?n[k].value=o[k]:n[k]=o[k];if(to)n.connect(to);return n};
 const curve=new Float32Array(1025);for(let i=0;i<1025;i++){const x=i/512-1,a=abs(x);curve[i]=Math.sign(x)*(a<.7?a:.7+.27*tanh((a-.7)/.27))}
 const out=N('Gain',{},ac.destination),guard=N('WaveShaper',{curve},out),trim=N('Gain',{gain:.62},guard),lim=N('DynamicsCompressor',{threshold:-9,knee:6,ratio:12,attack:.002,release:.16},trim),main=N('Gain',{},lim);
 // the room itself, worked out as an echo: a few early bounces, then a tail that loses its top
 const echo=(sec,bounce,dark)=>{const sr=ac.sampleRate,b=new AudioBuffer({length:sec*sr|0,sampleRate:sr,numberOfChannels:2});for(let c=0;c<2;c++){const d=b.getChannelData(c);let l=0;for(let i=0;i<d.length;i++){const t=i/sr;l+=(nz()-l)*(dark+(1-dark)*exp(-t*7));d[i]=l*exp(-t*6.9/sec)*min(1,t/.012)*.5}for(let j=0;j<bounce;j++){const at=(.006+.05*rnd()*(j+1)/bounce+j*.004)*sr|0;if(at<d.length)d[at]+=nz()*.9*exp(-j*.28)}}return b};
 // the band: glue, less deep bass and more growl so a phone speaker still carries the line, then a door between them and us
 const duck=N('Gain',{},main),dip=N('Gain',{},duck),level=N('Gain',{gain:0},dip),door2=N('BiquadFilter',{type:'lowpass',frequency:2000,Q:.5},level),door=N('BiquadFilter',{type:'lowpass',frequency:2000,Q:.75},door2),lift=N('Gain',{gain:1.32},door),lean=N('BiquadFilter',{type:'lowshelf',frequency:105,gain:-6.5},lift),wall=N('BiquadFilter',{type:'peaking',frequency:210,Q:.7,gain:4.5},lean),dry=N('Gain',{gain:.8},wall),wet=N('Gain',{gain:.4},wall),hall=N('Convolver',{buffer:echo(1.5,9,.12)},wet),glue=N('DynamicsCompressor',{threshold:-22,knee:12,ratio:3,attack:.012,release:.19}),band=N('Gain',{gain:0},glue);glue.connect(dry);glue.connect(hall);
 // what you touch: here in the room with you
 const touch=N('Gain',{},main),near=N('Convolver',{buffer:echo(.5,7,.3)},N('Gain',{gain:.3},main)),send=N('Gain',{gain:.5},near);
 const live=new Set(),hums={};
 // one note. len seconds held, lp its own filter (number, or [from,to,seconds]), rate, pan
 function hit(name,t,g,{len,lp,q=.7,type='lowpass',rate=1,pan=0,to=band,fx=false,loop=false}={}){const b=bank(name);if(!b||!(g>0))return;t=max(t,ac.currentTime);const s=N('BufferSource',{buffer:b,loop}),v=N('Gain',{gain:g});s.playbackRate.value=rate;let n=s;
  if(lp){const f=N('BiquadFilter',{type,Q:q});if(lp[0]){f.frequency.setValueAtTime(lp[0],t);f.frequency.exponentialRampToValueAtTime(lp[1],t+lp[2])}else f.frequency.value=lp;n.connect(f);n=f}
  n.connect(v);n=v;if(pan&&ac.createStereoPanner){const p=N('StereoPanner',{pan});n.connect(p);n=p}n.connect(to);if(fx)n.connect(send);
  s.start(t);if(len!=null&&len<b.duration/rate){v.gain.setValueAtTime(g,t+len);v.gain.setTargetAtTime(0,t+len,.014);s.stop(t+len+.12)}
  const x={s,v,t};if(!fx&&!loop)live.add(x);s.onended=()=>{live.delete(x);try{n.disconnect()}catch{}};return x}
 function drone(name,g,t){if(!hums[name]){if(!g)return;hums[name]=hit(name,t,1e-4,{loop:true,to:glue})}hums[name]?.v.gain.setTargetAtTime(g,t,.5)}
 const R={ac,out,duck,
  scene(name,t,glide=.35){const c=SCENES[name];level.gain.setTargetAtTime(c.g,t,.09);for(const[d,k]of[[door,1],[door2,1.9]]){d.frequency.cancelScheduledValues(t);d.frequency.setTargetAtTime(c.lp*k,t,glide);if(c.to)d.frequency.setTargetAtTime(c.to*k,t+.5,c.over*16*STEP*.6)}dry.gain.setTargetAtTime(1-c.wet*.7,t,.2);wet.gain.setTargetAtTime(c.wet,t,.2);drone('hum',(c.hum||0)*.05,t);drone('room',name=='hush'?.012:.034,t)},
  // everything the band plays on one sixteenth
  step(c,bar,s,t,first){const S=SCENES[c],l=RIFF[s],b8=bar%8,root=ROOT[b8],hum=1+nz()*.06,late=t+abs(nz())*.004;let n=1;while(s+n<16&&RIFF[s+n]==l)n++;
   if(S.bass){if(s==0||RIFF[s-1]!=l){const oct=l==4&&bar%4==3&&!root,pop=l>2;hit((pop?'p':'t')+(oct?40:BASS[l]+root),t,S.bass*(s==0?.9:pop?.66:.76)*hum,{len:STEP*(n>1?n-.55:.72)})}else if((s+bar)%5!=3)hit(l>1?'d0':'d1',late,S.bass*(.2+.1*(s%4==3))*hum,{rate:1+nz()*.03})}
   if(S.kick&&(s==0||s==7||s==(bar%2?10:8)))hit('kick',t,S.kick*(s==0?.8:.52));
   if(S.rim&&(s==4||s==12))hit('rim',late,S.rim*1.75*hum,{pan:.16});
   if(S.brush){if(s==4||s==12)hit('brush',late,S.brush*.93*hum,{pan:-.08});else if(s==15||(s==9&&bar%2))hit('brush',late,S.brush*.22,{pan:-.08,lp:3000});if(s==0||s==8)hit('swish',t,S.brush*.17,{pan:-.25})}
   if(S.hat){const v=S.hat*HAT[s]*1.2*hum;s==14&&bar%2?hit('hatO',t,v*.8,{len:STEP*1.7,pan:.28}):hit(s%2?'hatB':'hatA',late,v,{pan:.28,rate:1+nz()*.02})}
   if(S.snap&&(s==4||s==12))hit('snap',late,S.snap*1.4*hum,{pan:-.2});
   if(S.ep){const v=PEP[bar%4][s];if(v)hit(VOICE[b8],late,S.ep*.36*v,{len:STEP*(v>.8?3.3:.95),lp:v>.8?2100:3000,pan:-.12})}
   if(S.clav){const v=PCL[bar%2][s];if(v)hit('c'+CLN[(s*3+bar)%8],late,S.clav*2.6*v*hum,{len:STEP*(v>.6?.8:.3),lp:[620+240*v,900+1500*v,.085],q:3.4,type:'bandpass',pan:.34})}
   if(S.horn){const a=SLOT[bar%4],i=a.indexOf(s);if(i>=0)i==2?hit('hornL',t,S.horn*.62,{pan:.05,lp:5200}):hit(HORN[b8],t,S.horn*.56,{pan:.05,lp:5200});if(first&&s==0)hit('crash',t,S.horn*.45,{pan:-.3})}
   // think: a clock that is in no hurry, and a bass player who is listening
   if(S.tick&&s%4==0)hit(s%8?'tock':'tick',t,S.tick*(s?1.1:1.4),{pan:s%8?.3:-.3});
   if(S.sparse){const v=(bar%2?{0:.7,11:.5}:{0:.85,7:.7,9:.45})[s];if(v)hit((l>2?'p':'t')+BASS[l],t,S.sparse*v*.85,{len:STEP*(s==7?2:1.3),lp:1300});if(s==14&&bar%2)hit('d0',late,.2)}
   if(S.low&&s==0&&bar%2==0)hit(bar%4?'a13':'e9',t,S.low*.34,{len:2.2,lp:900,pan:-.1});
   // tension: only a pulse, and something bright starting to shake
   if(S.pulse&&s%2==0)hit('t28',t,S.pulse*(s%8==0?.85:s%4==0?.55:.34)*hum,{len:STEP*.8,lp:600+min(bar,6)*70});
   if(S.heart&&(s==0||s==3))hit('kick',t,S.heart*(s?.38:.62),{lp:400});
   if(S.shimmer&&s%2==0)hit('high',t,S.shimmer*.25*(.55+.45*sin(s*.8)),{len:STEP*1.2,lp:2600,pan:s%4?.4:-.4});
   if(S.rise)hit('hatB',late,S.rise*1.2*(.3+.7*((bar%2)*16+s)/32),{pan:.2,rate:1.1})},
  // the band stops as one; the room rings on
  hush(t){band.gain.cancelScheduledValues(t);band.gain.setTargetAtTime(0,t,.014);for(const x of live)try{x.s.stop(x.t>t?t:t+.14)}catch{}live.clear()},
  open(t){band.gain.cancelScheduledValues(t-.004);band.gain.setTargetAtTime(.62,max(ac.currentTime,t-.004),.002)},
  // the band leans back for a moment when something big lands
  lean(t,to=.45,hold=.25){dip.gain.cancelScheduledValues(t);dip.gain.setTargetAtTime(to,t,.02);dip.gain.setTargetAtTime(1,t+hold,.28)},
  // o: v loudness 0-1, delay seconds, land seconds until the card arrives, speed 0-1, mark on a printed year; g(n) is the time of the nth sixteenth from now. Gives back the time of the accent
  play(name,t,o={},g=n=>t+n*STEP){const v=(FX[name]||.3)*(o.v??1),w=1+nz()*.03,pan=o.pan||0,f=(n,at,k=1,x={})=>hit(n,at,v*k,{to:touch,fx:true,pan,...x});
   switch(name){
   case'tap':case'lift':case'slide':case'breath':f(name,t,1,{rate:w});break;
   case'deal':f('flick',t,1,{rate:w});f('pat',t+(o.land??.5),1.05,{rate:w});break;
   case'lock':f('bolt',t,1,{rate:1+nz()*.012});break;
   case'chip':{const a=['chipA','chipB','chipC'],i=rnd()*3|0;f(a[i],t,1,{rate:w});f(a[(i+1)%3],t+.058+rnd()*.022,.72,{rate:w*.97});break}
   case'start':f('bolt',t,.6);f('tube',t+.05,.5);[52,59,62,66,71].forEach((m,i)=>f('high',t+.12+i*.075,.13+.02*i,{rate:2**((m-64)/12),len:.9,lp:2600,pan:-.3+i*.15}));break;
   case'visor':f('tube',t);break;
   case'roll':{const s=o.speed??.5;f(o.mark?'cog':'ratchet',t,(o.mark?1:.62)*(.5+.5*(1-s)),{rate:(1.12-.2*(1-s))*w,lp:2600+5200*(1-s*.6),pan:nz()*.12});break}
   case'land':R.lean(t,.62,.12);f('thunk',t);f('bell',t+.01,.5);break;
   case'right':R.lean(g(2),.6,.5);f('horn',g(2),.62);f('horn',g(3),.5);f('hornL',g(5),.8);f('glint',g(5),.45);return g(5);
   case'wrong':R.lean(t+.1,.5,1);f('womp',t+.16,1,{lp:2300});break;
   case'steal':R.lean(t+.05,.55,.6);f('sneak',t+.06);f('snap',t+.68,.9);return t+.68;
   case'win':R.lean(t,.5,1.6);f('crash',t,.42,{pan:-.2});[[0,'horn',.6],[2,'horn',.6],[3,'hornA',.65],[5,'hornA',.65],[6,'hornL',1]].forEach(([n,h,k])=>f(h,g(n),k));f('glint',g(6),.5);f('glint',g(9),.35,{rate:1.335});break;
   case'burn':f('flare',t);break;case'spark':f('glint',t,1,{rate:w});break;case'fly':f('air',t,1,{rate:w})}return t}};
 return R}

/* ---------- live: one clock, booked a little ahead ---------- */
const AHEAD=.16,EVERY=30,QUIET={tap:1,lift:1,slide:1,lock:1,chip:1};   // the only sounds a phone in the hand makes
let ac=null,R=null,muted=false,ducked=false,isPad=false,want='lobby',cur=null,after=null,timer=0,bar=0,step=0,next=0,first=true,gen=0,held=true,gone=0;const subs=[];   // held: the band is not playing
try{muted=localStorage.ttMute=='1'}catch{}
const running=()=>ac?.state=='running',lag=()=>.012+max(0,min(.25,ac.outputLatency||ac.baseLatency||0)),may=()=>running()&&!isPad&&!ducked&&want!='hush';   // .012: the two compressors look that far ahead
const padHash=()=>{if(typeof HOSTED!='undefined'&&HOSTED&&/^#[a-z]{4}$/i.test(location.hash))pad(true)};
// tell the lights, at the moment the note is heard and not when it is booked
function tell(s,t){const g=gen;setTimeout(()=>{if(g!=gen||document.hidden)return;const l=RIFF[s];try{Stage.beat?.(s,l)}catch{}for(const f of subs)try{f(s,l,t)}catch{}},max(0,(t+lag()-ac.currentTime)*1000))}
const move=()=>{next+=STEP;if(++step>15){step=0;bar++;first=false}};
function tick(){if(held||!may())return;const now=ac.currentTime;while(next<now-.004)move();   // the page was busy: miss notes, never the beat
 while(next<now+AHEAD){if(step==0){if(after&&cur==after.of&&bar>=after.bars){want=after.then;after=null}if(want!=cur){cur=want;bar=0;first=true;R.scene(cur,next)}}
  const t=next+(step%2?SWING:0);if(!muted)R.step(cur,bar,step,t,first);tell(step,t);move()}}
// begin a bar now
function downbeat(wait=.03){if(!R)return;gen++;held=false;step=bar=0;first=true;next=ac.currentTime+wait;cur=want;R.scene(cur,next,.05);R.open(next);if(!timer)timer=setInterval(tick,EVERY);tick()}
function stop(){gen++;held=true;R?.hush(ac.currentTime)}
function pad(on){isPad=!!on;if(isPad&&!held)stop()}
function wake(){try{if(!ac){const C=window.AudioContext||window.webkitAudioContext;if(!C)return false;ac=new C({latencyHint:'interactive'});R=rig(ac);R.out.gain.value=muted?0:1;ac.onstatechange=()=>{if(held&&may())downbeat(.12)}}
  if(!running()&&!document.hidden)ac.resume()?.catch?.(()=>{});if(held&&may())downbeat(.12);return true}catch{return false}}
['pointerup','touchend','click','keydown'].forEach(e=>addEventListener(e,wake,{capture:true,passive:true}));
document.addEventListener('visibilitychange',()=>{if(!ac)return;clearTimeout(gone);if(document.hidden){R.out.gain.setTargetAtTime(0,ac.currentTime,.015);gone=setTimeout(()=>ac.suspend().catch(()=>{}),90)}else{ac.resume().catch(()=>{});if(!muted)R.out.gain.setTargetAtTime(1,ac.currentTime+.05,.08)}});
padHash();addEventListener('hashchange',padHash);
if(typeof AudioBuffer=='function')warm();

return{get muted(){return muted},get current(){return held?want=='hush'?'hush':null:cur},pad,
 mute(on){muted=!!on;try{localStorage.ttMute=muted?'1':'0'}catch{}if(R)R.out.gain.setTargetAtTime(muted?0:1,ac.currentTime,.02);if(!muted)wake()},
 play(n,o={}){if(muted||!FX[n]||(isPad&&!QUIET[n])||document.hidden||!wake())return;try{const now=ac.currentTime,on=!held,k=on?Math.ceil((now-next)/STEP):0,base=on?next+k*STEP:now+.01,s0=on?((step+k)%16+16)%16:0;   // flourishes fall on the band's own sixteenths
   return max(0,R.play(n,now+.004+(o.delay||0),isPad?{...o,v:.6}:o,i=>base+i*STEP+(on&&(s0+i)%2?SWING:0))-now)}catch{}},   // seconds until its accent, so the picture can meet it
 scene(n,o={}){if(!SCENES[n]||isPad)return;after=o.then?{of:n,bars:o.bars||4,then:o.then}:null;const was=want;want=n;if(!R)return;
  if(n=='hush'){if(was=='hush')return;if(!held)stop();cur='hush';R.scene('hush',ac.currentTime,.08);if(!muted&&!ducked)R.play('breath',ac.currentTime+.05)}else if(held&&may())downbeat()},
 duck(on){on=!!on;if(on==ducked)return;ducked=on;if(!R)return;const t=ac.currentTime,g=R.duck.gain;g.cancelScheduledValues(t);if(on){if(!held)stop();g.setTargetAtTime(0,t,.05)}else{g.setTargetAtTime(1,t+.1,.3);if(may())downbeat(.12)}},
 on(e,f){if(e=='step'&&typeof f=='function')subs.push(f)},
 // test bench: the same desk and the same notes, faster than life. lab.scene('win',4) and lab.play('land') give an AudioBuffer
 lab:{SCENES,STEP,SWING,names:Object.keys(FX),scene(n,bars=4,o={}){const c=new OfflineAudioContext(2,(bars*16*STEP+(o.tail??1))*SR|0,SR),r=rig(c);r.scene(n,0,.01);r.open(.004);for(let b=0;b<bars;b++)for(let s=0;s<16;s++)r.step(n,b+(o.from||0),s,.05+(b*16+s)*STEP+(s%2?SWING:0),b==0&&!o.from);if(o.hush)c.suspend(o.hush).then(()=>{r.hush(o.hush);r.scene('hush',o.hush,.08);c.resume()});if(o.duck)r.duck.gain.setTargetAtTime(0,o.duck,.05);if(o.mute)r.out.gain.value=0;return c.startRendering()},
  play(n,sec=2.6,o){const c=new OfflineAudioContext(2,sec*SR|0,SR),r=rig(c);r.play(n,.05,o);return c.startRendering()}}}})();
