/* Riff: the sixteen-step bassline that draws every groove of neon. */
const Riff=(()=>{const STEPS=[0,0,2,2,1,3,3,0,0,1,1,4,2,2,1,0];
// one line of the riff as an SVG path with concentric rounded corners. sw step width, lh level height, r0 corner, off sideways offset, y0 baseline
function path(levels,sw,lh,r0,off=0,x0=0,y0=0){const v=[[x0,levels[0]*lh]];for(let i=1;i<levels.length;i++)if(levels[i]!=levels[i-1])v.push([x0+i*sw,levels[i-1]*lh],[x0+i*sw,levels[i]*lh]);v.push([x0+levels.length*sw,levels.at(-1)*lh]);
 const S=Math.sign,f=n=>n.toFixed(1);let d=`M${f(v[0][0])} ${f(y0-v[0][1]-off)}`;for(let i=1;i<v.length-1;i++){const[a,b,c]=[v[i-1],v[i],v[i+1]],d1=[S(b[0]-a[0]),S(b[1]-a[1])],d2=[S(c[0]-b[0]),S(c[1]-b[1])],n1=[-d1[1],d1[0]],n2=[-d2[1],d2[0]],t=d1[0]*d2[1]-d1[1]*d2[0],q=[b[0]+(n1[0]+n2[0])*off,b[1]+(n1[1]+n2[1])*off],jog=Math.max(Math.abs(a[1]-b[1]),Math.abs(b[1]-c[1])),rj=Math.min(r0,jog/2),r=Math.min(Math.max(rj-off*t,.1),jog-.1);
  d+=`L${f(q[0]-d1[0]*r)} ${f(y0-(q[1]-d1[1]*r))}Q${f(q[0])} ${f(y0-q[1])} ${f(q[0]+d2[0]*r)} ${f(y0-(q[1]+d2[1]*r))}`}
 return d+`L${f(v.at(-1)[0])} ${f(y0-v.at(-1)[1]-off)}`}
return{STEPS,path}})();
