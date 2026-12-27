// Behaviour that must survive the redesign. node tests/regress.js   (exit code 1 on any failure)
const {chromium,devices,open,force,OUT,CLAUDE,PAGES}=require('./lib'),fs=require('fs');let bad=0;const ok=(n,v,x='')=>{if(!v)bad++;console.log(v?'ok  ':'FAIL',n,v?'':x)};
(async()=>{const b=await chromium.launch(),jobs=[];
// lobby, leaving, saving, resuming
jobs.push((async()=>{const p=await open(b,{base:CLAUDE,fonts:false}),v=s=>p.locator(s).isVisible(),st=()=>p.evaluate(()=>localStorage.timeTable);
 ok('no resume at first',!await v('#resume'));ok('phones hidden inside Claude',!await v('#phones'));await p.click('#start');await p.click('#cats button[data-c=f]');const before=await st();
 await p.click('#quit');ok('leave asks first',await v('#leave'));await p.click('#stay');ok('stay keeps the game',await v('#game')&&await st()===before);
 await p.click('#quit');await p.click('#go');ok('lobby offers resume',await v('#lobby')&&await v('#resume'));await p.fill('#tm0','Zed');await p.click('#addTeam');ok('lobby edits keep the save',await st()===before);
 await p.reload();ok('resume after reload',await v('#resume'));await p.click('#resume');ok('restored exactly',await st()===before&&await v('#game'));
 for(const [id,re] of [[4,null],[52,/web address gives away/]]){const i=re?await p.evaluate(()=>CARDS.findIndex(k=>k.sp)):id;await force(p,(S,C,i)=>{S.phase='deal';S.cur=i;S.pos=0;S.used.push(i);S.teams.forEach(t=>t.cards=[i==20?21:20])},i);await p.locator('#acts .play').click();await p.waitForTimeout(1500);const w=(await p.locator('#tv .warn').allTextContents()).join();ok('spoiler warning card '+i,re?re.test(w):true,w);ok('clip link present '+i,await p.locator('#tv a').count()>=1);await p.click('#tvx')}
 await p.click('#quit');await p.click('#go');await p.click('#solo');ok('new solo game replaces save',JSON.parse(await st()).teams.length==1);
 await force(p,S=>{S.phase='reveal';S.cur=9;S.teams[0].cards=[9];S.res={ok:true,st:null,at:0};S.target=1});await p.locator('#acts .hot').click({timeout:15000});await p.click('#quit');ok('finished game goes straight to lobby',await v('#lobby')&&!await v('#resume'));
 ok('no page errors (lobby)',!p.errors.length,p.errors);ok('no missing files (lobby)',!p.missing.length,p.missing)})());
// a full two-team round with a steal
jobs.push((async()=>{const p=await open(b,{fonts:false});await p.click('#start');await force(p,(S,C)=>{const i=n=>C.findIndex(k=>k.y==n);S.phase='deal';S.cat='f';S.dc=false;S.turn=0;S.teams[0].cards=[i(1964),i(1995)];S.teams[1].cards=[i(1977)];S.cur=C.findIndex(k=>k.y==1984);S.pos=0;S.bets={}});
 ok('year stays hidden while placing',!/1984/.test(await p.locator('#game').innerText()));
 await p.locator('.pc.cur').focus();await p.keyboard.press('ArrowDown');ok('arrow keys move the card',await p.locator('.pc.cur').getAttribute('aria-valuenow')=='1');await p.keyboard.press('ArrowUp');
 await p.waitForTimeout(800);const h=await p.locator('.pc.cur').boundingBox();await p.mouse.move(h.x+120,h.y+20);await p.mouse.down();await p.mouse.move(h.x+120,h.y+400,{steps:8});await p.mouse.up();ok('dragging moves the card',+await p.locator('.pc.cur').getAttribute('aria-valuenow')>0);
 for(let i=0;i<3;i++)await p.getByLabel('Move earlier').click();
 await p.locator('#acts .hot').click();await p.getByText('Team 2 challenges').click();await p.locator('.slot:not([disabled])').first().click();const chips=()=>p.evaluate(()=>JSON.parse(localStorage.timeTable).teams[1].chips);ok('a bet costs one chip',await chips()==2);
 await p.locator('#acts .hot').click();await p.waitForTimeout(150);const early=await p.locator('#game').innerText();await p.waitForFunction(()=>/1984/.test(document.getElementById('say').textContent),null,{timeout:15000});ok('steal is announced',/Team 2 steals/.test(await p.locator('#say').innerText()));
 const r=await p.evaluate(()=>JSON.parse(localStorage.timeTable));ok('stolen card changes hands',r.teams[1].cards.length==2&&r.res.st==1);await p.locator('#acts .hot').click();ok('turn passes',(await p.evaluate(()=>JSON.parse(localStorage.timeTable).turn))==1);
 ok('no page errors (round)',!p.errors.length,p.errors);if(/1984/.test(early))console.log('note: the answer showed within 150 ms (no staged reveal yet)')})());
// clips on the hosted site
jobs.push((async()=>{const c0=await b.newContext({recordVideo:{dir:OUT}}),q=await c0.newPage();await q.setContent('<body style="background:teal"><h1>sample');await q.waitForTimeout(1200);await c0.close();const webm=fs.readFileSync(await q.video().path());let fail=false,reqs=[];
 const p=await open(b,{...devices['iPhone 13'],fonts:false,extra:async(r,u)=>{if(u.includes('archive.org')){reqs.push(u);fail?await r.abort():await r.fulfill({body:webm,contentType:'video/webm',headers:{'accept-ranges':'bytes'}});return true}if(u.includes('youtube')){await r.fulfill({body:'yt',contentType:'text/html'});return true}}});
 ok('phones offered on the site',await p.locator('#phones').isVisible()&&await p.locator('#codef').isVisible());ok('300 cards',await p.evaluate(()=>CARDS.length)==300);await p.click('#start');
 const go=async id=>{await force(p,(S,C,id)=>{S.phase='deal';S.cat=C[id].c;S.cur=id;S.pos=0;S.teams.forEach(t=>t.cards=[id==20?21:20])},id);await p.locator('#acts .play').click();await p.waitForTimeout(3200)};
 await go(8);ok('clip plays in the page',await p.evaluate(()=>{const v=document.querySelector('#tv video');return v&&v.currentTime>0&&!v.error&&!document.querySelector('#tv .note')}));ok('clip asks for a video file',/archive\.org\/download\/.+\.mp4/.test(reqs[0]),reqs[0]);await p.click('#tvx');ok('clip closes',!await p.locator('#tv').isVisible());
 fail=true;await go(9);ok('failed clip offers YouTube',/won.t load/i.test(await p.locator('#tv .note').innerText()));await p.locator('#tv .note button').click();ok('YouTube fallback opens',/youtube\.com\/embed/.test(await p.locator('#tv iframe').getAttribute('src')));await p.click('#tvx');
 fail=false;await go(5);ok('card with no file uses YouTube',await p.locator('#tv iframe').count()==1);ok('no page errors (clips)',!p.errors.length,p.errors)})());
const res=await Promise.allSettled(jobs);res.forEach(r=>{if(r.status=='rejected'){bad++;console.log('FAIL (stopped)',r.reason.message.split('\n').slice(0,4).join(' | '))}});await b.close();console.log(bad?bad+' failed':'all passed');process.exit(bad?1:0)})();
