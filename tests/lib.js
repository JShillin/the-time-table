// Serves the repo folder at two addresses: https://claude.test/ (like the copy inside Claude) and the real GitHub Pages address.
const {chromium,devices}=require('playwright'),fs=require('fs'),path=require('path'),ROOT=path.join(__dirname,'..');
const OUT=path.join(__dirname,'out');fs.mkdirSync(OUT,{recursive:true});
const CLAUDE='https://claude.test/',PAGES='https://jshillin.github.io/the-time-table/';
const TYPE={html:'text/html',js:'text/javascript',css:'text/css',json:'application/json',webp:'image/webp',jpg:'image/jpeg',png:'image/png',svg:'image/svg+xml',woff2:'font/woff2',mp3:'audio/mpeg'};
async function open(browser,{base=PAGES,fonts=true,extra,...opts}={}){const c=await browser.newContext({viewport:{width:390,height:844},...opts}),errors=[],missing=[];
 await c.route('**/*',async r=>{const u=r.request().url();if(extra&&await extra(r,u))return;const b=[CLAUDE,PAGES].find(x=>u.startsWith(x));
  if(b){const f=path.join(ROOT,decodeURIComponent(u.slice(b.length).split(/[?#]/)[0])||'index.html');if(!fs.existsSync(f)){missing.push(u);return r.fulfill({status:404,body:''})}return r.fulfill({body:fs.readFileSync(f),contentType:TYPE[f.split('.').pop()]||'application/octet-stream'})}
  if(fonts&&/fonts\.(googleapis|gstatic)\.com/.test(u))return r.continue();r.abort()});
 const p=await c.newPage();p.on('pageerror',e=>errors.push(e.message));p.errors=errors;p.missing=missing;await p.goto(base);return p}
// put a saved game into the page and resume it: patch(S, CARDS) edits the state
async function force(p,patch,arg){await p.evaluate(([f,arg])=>{const S=JSON.parse(localStorage.timeTable||'null')||{teams:[{name:'Team 1',chips:3,cards:[]},{name:'Team 2',chips:3,cards:[]}],target:10,turn:0,spin:0,used:[],cur:null,pos:0,bets:{},res:null,dc:false,room:null};(0,eval)('('+f+')')(S,CARDS,arg);localStorage.timeTable=JSON.stringify(S)},[patch.toString(),arg]);await p.reload();await p.click('#resume')}
module.exports={chromium,devices,open,force,OUT,CLAUDE,PAGES};
