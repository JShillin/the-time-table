"""Mystery card faces. p_cards.py [film,product,pop,film-tall,product-tall,pop-tall,back-tall|all] [draft|final]
The sign lies at the bottom of a stepped well carved in lacquer; its neon climbs the steps and dies before it reaches the words."""
from p_common import *
from p_export import load,bloom,save,grade
which,fin=args(); ALL=['film','product','pop','film-tall','product-tall','pop-tall','back-tall']; which=which or ALL
TINT=dict(film=(.190,.015,.011),product=(.044,.078,.011),pop=(.078,.022,.190),back=(.090,.011,.050))
BED=dict(film=(.52,.19,.085),product=(.26,.34,.055),pop=(.36,.18,.60),back=(.1,.02,.06))
def sign(cat,R):
    """outline that the well follows, tubes to light (closed flag, points, tube radius factor), hairlines"""
    if cat=='film':
        o=circ(R*1.13,n=200); t=[(1,circ(R,n=200),1)]+[(1,circ(R*.225,R*.585*cos(pi/2+i*2*pi/5),R*.585*sin(pi/2+i*2*pi/5),70),.82) for i in range(5)]+[(1,circ(R*.085,n=40),.82)]
    elif cat=='product':
        o=rpoly(hexa(R*1.21),R*.16); t=[(1,rpoly(hexa(R*1.06),R*.10),1)]+[(0,[(0,0),(R*.86*cos(a),R*.86*sin(a))],.9) for a in(-pi/2,pi/6,5*pi/6)]
    else:
        o=rpoly(star(R*1.48,R*.62),R*.10); t=[(1,rpoly(star(R*1.26,R*.475),R*.045),1),(1,rpoly(star(R*.62,R*.235),R*.03),.82)]
    return o,t
def card(name):
    tall=name.endswith('-tall'); cat=name.replace('-tall',''); s=begin(.035,.45)
    W,H=(.9,1.26) if tall else (1.38,.42); R=(.200 if tall else .126)*(.88 if cat=='pop' else 1); c=(0,.200) if tall else (.456,0)
    M['face']=wear(mat('face',TINT[cat],.09,0,Coat_Weight=1.,Coat_Roughness=.025,Specular_IOR_Level=.6),.07,.24,5)
    M['cut']=mat('cut',tuple(q*.5 for q in TINT[cat]),.22,0); M['bed']=mat('bed',BED[cat],.30,.25,Coat_Weight=.6,Coat_Roughness=.12)
    st=.0011 if fin else .0022; pad=.03; nx,ny=int((W+pad*2)/st),int((H+pad*2)/st); X,Y=np.meshgrid(np.linspace(-W/2-pad,W/2+pad,nx),np.linspace(-H/2-pad,H/2+pad,ny),indexing='ij'); Z=np.zeros_like(X)
    lx=np.clip((X+W/2)/W,0,1)
    if cat=='back': back(X,Y,Z,W,H); return finish(name,tall,W,H,s)
    out,tubes=sign(cat,R); D=sdf(move(out,*c),X,Y,1.2)
    sp,dp,n=(.034,.0205,5) if tall else (.0205,.0135,5)                              # the stepped well
    ed=[sp*i*(1+.06*i) for i in range(n)]; ed=[-9]+ed
    for i in range(1,n): Z-=dp*.42*(1-smooth(-.0045,.0045,D-ed[i+1]))+dp*.58*(1-np.clip((D-ed[i])/(ed[i+1]-ed[i]),0,1))   # riser, then a tread that tips toward the light
    base=-dp*(n-1); tr=.0076 if tall else .0055; cw=tr*1.95; allt=[seg_dense(move(p,*c),closed=bool(cl)) for cl,p,_ in tubes]; d=dist(allt,X,Y); Z+=groove(d,cw,tr*1.1)
    # the riff comes in along the foot of the card as three unlit cuts, and stops at the well
    if tall: q=[[(x,y-.575) for x,y in riff(RIFF,.0605,.026,.0129,(k-1)*.0115,8,x0=-.484)] for k in range(3)]
    else: q=[[(x,y-.176) for x,y in riff(RIFF+RIFF[:4],.0545,.0195,.0096,(k-1)*.0084,8,x0=-.72)] for k in range(3)]
    lim=sp*(n-1)*(1+.06*(n-1))+.012; g=dist([np.array(dense(l,.0015)) for l in q],X,Y); gw=.0040 if tall else .0030
    Z+=groove(g,gw,.0036 if tall else .0027,.8)*smooth(lim,lim+.02,D)*(1 if tall else 1-smooth(.235,.25,X))
    fgrid('face',np.stack([X,Y,Z],-1),'face',extra=[('bed',D<sp*(n-1)*(1+.06*(n-1))),('cut',d<cw*1.02)])
    nm=neon(cat,1.0,.62,coat=0.)
    for (cl,p,k),_ in zip(tubes,allt): tube('n',[(x+c[0],y+c[1],base+tr*.55) for x,y in dense(p+[p[0]] if cl else p,.004)][:-1 if cl else None],tr*k,nm,bool(cl),res=6)
    for i in range(1,n):                                                             # a brass thread on the lip of every step
        e=sp*i*(1+.06*i)+.0062; o2=offset(out,e); 
        for r in runs([(x+c[0],y+c[1]) for x,y in dense(o2+[o2[0]],.006)],W,H): tube('b',[(x,y,-dp*i*0-dp*0+zat(i,n,dp)) for x,y in r],.0017 if tall else .00115,'bright',res=2)
    finish(name,tall,W,H,s,c)
def zat(i,n,dp): return -dp*(n-1-i)
def runs(l,W,H):
    out=[];cur=[]
    for p in l:
        if abs(p[0])<W/2+.02 and abs(p[1])<H/2+.02: cur.append(p)
        elif cur: out.append(cur); cur=[]
    if cur: out.append(cur)
    return [r for r in out if len(r)>3]
def back(X,Y,Z,W,H):
    """house back: the table's own ring of bassline around a brass star. The same either way up."""
    from room import polar
    sw=2*pi/64; q=[]
    for k in range(3): l=dense(riff(RIFF*2,sw*2*.30,.0190,.0094,(k-1)*.0088,8),.0022); q.append([((.268+y)*sin(x/.30),(.268+y)*cos(x/.30)) for x,y in l][:-1])
    g=dist([np.array(l) for l in q],X,Y); Z+=groove(g,.0045,.0050,.7)
    for r in(.246,.360):
        d=np.abs(np.hypot(X,Y)-r); Z+=groove(d,.0042,.004,.8)
    fr=[rrect(W-.09-i*.026,H-.09-i*.026,.075-i*.012,16) for i in range(3)]; g=dist([seg_dense(l,closed=True) for l in fr],X,Y); Z+=groove(g,.0046,.0045,.8)
    fgrid('face',np.stack([X,Y,Z],-1),'face')
    for k,l in enumerate(q): tube('r',[(x,y,-.0022) for x,y in l],.0024,'thread' if k!=1 else 'bright',True,res=4)
    for r in(.246,.360): ring('r',r,-.0018,.0024,'thread',n=300)
    for i,l in enumerate(fr): tube('f',[(x,y,-.0018) for x,y in dense(l+[l[0]],.004)[:-1]],.0026 if i!=1 else .0034,'thread' if i!=1 else 'bright',True)
    facet_star(.208,.066,.042,'bright')
    for sx in(-1,1):
        for sy in(-1,1): facet_star(.050,.0145,.012,'thread',(sx*(W/2-.150),sy*(H/2-.150),0))
    for a in range(16):
        t=2*pi*a/16+pi/16; plate('pip',[circ(.0045,n=20)],.004,.0014,'thread',(.226*sin(t),.226*cos(t),.001))
def facet_star(R,r,h,m,loc=(0,0,0),rot=0,parent=None,n=4):
    """a cut star: ridges up the points, valleys between"""
    p=star(R,r,n,pi/2+rot); v=[(x,y,0) for x,y in p]+[(0,0,h)]+[(x,y,-h*.2) for x,y in p]; k=2*n; f=[(i,(i+1)%k,k) for i in range(k)]+[(k+1+i,k+1+(i+1)%k,(i+1)%k,i) for i in range(k)]
    o=mesh('fst',v,f,m,False,parent); o.location=loc; return o
def finish(name,tall,W,H,s,c=(0,0)):
    k=1.0
    area('key',(-W*.75-.75,H*.5+.95,1.5),(0,0,0),.55,15*k,(1,.86,.72),1.4); area('rim',(W*.5+1.6,-.5,.55),(W*.2,0,0),.3,5*k,(1,.74,.55),1.4)
    area('sheen',(-W*.30,H*.5+.42,1.25),(-W*.2,.1,0),1.3 if not tall else .9,1.1,(1,.80,.72),.16)
    
    for a in(area('left',(-2.7,.5,1.5),(0,0,0),1.1,16,(1,.80,.60),1.6),area('top',(.5,2.7,1.5),(0,0,0),1.6,9,(1,.88,.76),1.1)): a.visible_diffuse=name=='back-tall'
    D=3.0; cm=camera((0,0,D),(0,0,0),50); cm.rotation_euler=(0,0,0); cm.data.lens=36*D/max(W,H); cm.data.sensor_width=36
    w,h=(900,1260) if tall else (1380,420); p=f'{REN}card-{name}_{"final" if fin else "draft"}.png'; shoot(p,w,h,56 if fin else 20,pct=100 if fin else 50)
    rgb,_=load(p); rgb=bloom(grade(rgb),amt=.26); save(rgb,None,'card-'+name,90,(w,h),86)
def setup_threads():
    # champagne, not copper
    M['brass']=wear(mat('brassc',(.90,.69,.34),.16,1),.12,.28,9)
    M['thread']=mat('thread',(.64,.43,.21),.30,1); M['bright']=mat('bright',(.95,.75,.40),.22,1)
_m=materials
def materials():
    r=_m(); setup_threads(); return r
import p_common; p_common.materials=materials
if __name__=='__main__':
    for n in which: card(n)
