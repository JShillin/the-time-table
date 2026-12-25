/* Moments: the staged beats of the game. API used by the game: enter(phase,ctx), reveal(ctx) -> Promise, outcome(ctx). */
const Moments=(()=>{
function burst(){if(still)return;const R=($('line').hidden?$('game'):$('line')).getBoundingClientRect(),x=R.left+R.width/2,y=R.top+R.height/2;for(let i=0;i<26;i++){const e=document.createElement('div');e.className='spark';e.style.cssText=`left:${x}px;top:${y}px;background:${COL[i%6]};border-radius:${i%2?'50%':'2px'}`;document.body.append(e);const a=Math.random()*6.283,d=120+Math.random()*240;e.animate([{transform:'none',opacity:1},{transform:`translate(${Math.cos(a)*d}px,${Math.sin(a)*d}px) rotate(500deg)`,opacity:0}],{duration:1100,easing:'cubic-bezier(.1,.8,.3,1)'}).onfinish=()=>e.remove()}}
return{REVEAL_LIMIT:9000,
 enter(ph){if(ph=='deal')Sound.play('deal');if(ph=='over'){Sound.play('win');burst();setTimeout(burst,500)}},
 reveal(){return Promise.resolve()},
 outcome({S}){if(S.res?.ok||S.res?.st!=null){Sound.play('right');burst()}else Sound.play('wrong')}}})();
