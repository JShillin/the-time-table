# mystery card faces: category sign cut as concentric neon grooves in lacquer, plus the riff leading in
import sys; from room import *
which,q=sys.argv[1],sys.argv[2]; fin=q=='final'; cat,fmt=which.split('_')
s=reset(); materials(); chromeworld(.5); s.cycles.adaptive_threshold=.04
W,Hh=(1.2,.40) if fmt=='l' else (.62,.88)
cx,cy,R=((.375,.0,.150) if fmt=='l' else (0,.075,.215))
neon={'film':'nP','product':'nA','pop':'nO'}[cat]; dim={'film':'nPs','product':'nAs','pop':'nOs'}[cat]
M['nOs']=emit('nOs',ORC,1.6); M['plum2']=wear(mat('plum2',{'film':(.16,.016,.010),'product':(.045,.075,.010),'pop':(.060,.018,.16)}[cat],.08,0,Coat_Weight=1.,Coat_Roughness=.02),.05,.22,4)
def close(p): return p+[p[0]]
def circ(r,x=0,y=0,n=140): return [(cx+x+r*cos(2*pi*i/n),cy+y+r*sin(2*pi*i/n)) for i in range(n+1)]
def rpoly(pts,r,n=8):
    out=[]; k=len(pts)
    for i in range(k):
        A_,B,C=Vector(pts[i-1]),Vector(pts[i]),Vector(pts[(i+1)%k]); p,q_=B+(A_-B).normalized()*r,B+(C-B).normalized()*r
        for j in range(n+1): t=j/n; w=(1-t)**2*p+2*t*(1-t)*B+t*t*q_; out.append((cx+w.x,cy+w.y))
    return close(out)
main,side=[],[]
sp=.024 if fmt=='l' else .030
if cat=='film':
    main+=[circ(R)]; side+=[circ(R+sp*(i+1)) for i in range(5)]
    main+=[circ(R*.235,R*.60*cos(pi/2+i*2*pi/5),R*.60*sin(pi/2+i*2*pi/5),60) for i in range(5)]+[circ(R*.10,0,0,40)]
elif cat=='product':
    hx=lambda r:[(r*cos(pi/2+i*pi/3),r*sin(pi/2+i*pi/3)) for i in range(6)]
    main+=[rpoly(hx(R*1.06),R*.10)]; side+=[rpoly(hx(R*1.06+sp*1.155*(i+1)),R*.10+sp*.4*(i+1)) for i in range(5)]
    main+=[[(cx,cy),(cx+R*.88*cos(a),cy+R*.88*sin(a))] for a in(-pi/2,pi/6,5*pi/6)]
else:
    main+=[rpoly(star(R*1.22,R*.46),R*.05)]; side+=[rpoly(star(R*1.22+sp*1.75*(i+1),R*.46+sp*1.12*(i+1)),R*.05+.012*(i+1)) for i in range(5)]
    main+=[rpoly(star(R*.62,R*.23),R*.03)]
# the bassline runs in from the edge and stops short of the sign
rf=[]
for k in range(3):
    if fmt=='l': p=riff(RIFF[3:14],.056,.021,.012,(k-1)*.0125,8,x0=-.62); p=[(x,y-.150) for x,y in p]
    else: p=riff(RIFF,.040,.026,.014,(k-1)*.0135,8,x0=-.32); p=[(x,y-.375) for x,y in p]
    rf.append(p)
al=[dense(l,.0025) for l in main+side+rf]; al=[[p for p in l if abs(p[0])<W/2+.02 and abs(p[1])<Hh/2+.02] for l in al]; al=[l for l in al if l]
kd=KDTree(sum(map(len,al))); i=0
for l in al:
    for x,y in l: kd.insert((x,y,0),i); i+=1
kd.balance(); st=.0017 if fin else .003; nx,ny=int(W/st),int(Hh/st); P=np.zeros((nx,ny,3)); wid,dep=.0078,.010
for a in range(nx):
    for b in range(ny):
        x,y=-W/2+W*a/(nx-1),-Hh/2+Hh*b/(ny-1); d=kd.find((x,y,0))[2]; P[a,b]=(x,y,-dep*(1-(d/wid)**4)**.5 if d<wid else 0)
grid('face',P,'plum2')
def runs(l):
    out=[];cur=[]
    for p in l:
        if abs(p[0])<W/2+.01 and abs(p[1])<Hh/2+.01: cur.append(p)
        elif cur: out.append(cur); cur=[]
    if cur: out.append(cur)
    return [r for r in out if len(r)>2]
for l in main:
    for r in runs(dense(l,.004)): tube('m',[(x,y,-.0035) for x,y in r],.0046,neon)
for l in side:
    for r in runs(dense(l,.004)): tube('s',[(x,y,-.0036) for x,y in r],.0026,'brass')
for k,l in enumerate(rf):
    for r in runs(dense(l,.004)): tube('r',[(x,y,-.0045) for x,y in r],.0034,neon if k==1 else dim)
rs=random.Random(4)
for i in range(16 if fmt=='l' else 20):
    x,y=rs.uniform(-W/2+.04,W/2-.04),rs.uniform(-Hh/2+.05,Hh/2-.05)
    if kd.find((x,y,0))[2]>.022 and math.hypot(x-cx,y-cy)>R*1.05: S_=rs.choice([.006,.009,.014]); plate('st',[star(S_,S_*.25)],.0015,.0003,'inlay',(x,y,.0005))
area('soft',(-.9,.9,1.4),(0,0,0),.5,11,(1,.85,.7),1.6); area('edge',(1.2,-.3,.5),(.2,0,0),.2,2.5,(1,.8,.6),1.0)
c=camera((0,0,3),(0,0,0),50); c.data.type='ORTHO'; c.data.ortho_scale=max(W,Hh)-.012
render(A+f'renders/card_{which}_{q}.png',*(((1140,380) if fmt=='l' else (620,880)) if fin else ((570,190) if fmt=='l' else (310,440))),44 if fin else 20)
