import sys
from dealer import *
TOP=.78
def polar(pts,r0,rot=0): return [((r0+y)*sin(x+rot),(r0+y)*cos(x+rot)) for x,y in pts]   # clockwise from +y
def build_inlay(neon=('nP','nO','nA'),ink='inlay',yw=1.5,yh=2.15):
    """everything that turns: riff trough and tubes, two ring tubes, years, stars, brass lines. Names kept stable."""
    lh,r0,sw=.040,.020,2*pi/64*.86; out=[]
    def line(off):
        q=riff(RIFF*4,sw,lh,r0,off,7); return q
    c=line(0); seg=[max(1,int(math.dist(a,b)/.005)) for a,b in zip(c,c[1:])]
    def polarline(off,z):
        q=line(off); p=[]
        for (a,b),k in zip(zip(q,q[1:]),seg):
            for i in range(k): p.append((a[0]+(b[0]-a[0])*i/k,a[1]+(b[1]-a[1])*i/k))
        return [(x,y,z) for x,y in polar([(x/.86,y) for x,y in p],.735)]
    W=.0185; prof=[(-W,0),(-W+.0006,-.0085),(-W+.004,-.0115),(0,-.012),(W-.004,-.0115),(W-.0006,-.0085),(W,0)]
    P=np.array([polarline(o,TOP+z) for o,z in prof]).transpose(1,0,2); grid('trough',P,'trough',wu=True)
    for sgn in(-1,1): tube('trlip',polarline(sgn*(W+.0012),TOP+.0004),.0017,'brass',True,res=2)
    for off,n in zip((-.0118,0,.0118),neon): tube('griff',polarline(off,TOP-.0045),.0036,n,True,res=4)
    for rg,n,nm in((.63,neon[2],'g1'),(1.172,neon[0],'g2')):
        w=.0105; pr=[(rg-w,TOP),(rg-w+.0006,TOP-.008),(rg-w+.004,TOP-.0115),(rg+w-.004,TOP-.0115),(rg+w-.0006,TOP-.008),(rg+w,TOP)]; lathe('trough',pr,'trough',360)
        for q in(-1,1): ring('trlip',rg+q*(w+.0012),TOP+.0004,.0017,'brass',n=360)
        ring(nm,rg,TOP-.0045,.0052,n,n=360)
    ys=list(range(1955,2026,5))
    for i,y in enumerate(ys):
        a=2*pi*i/len(ys)+pi; o=text('yr',str(y),'Shrikhand-Regular',.088,ink,.0016,.0017,(1.045*sin(a),1.045*cos(a),TOP+.0012),(0,0,-a+pi)); o.scale=(yw,yh,1); o.data.resolution_u=24; o.data.space_character=1.03
        a2=a+pi/len(ys); plate('st',[star(.030,.0085)],.003,.0008,ink,(1.045*sin(a2),1.045*cos(a2),TOP+.001),(0,0,-a2))
    for r in(.952,1.138): ring('br',r,TOP+.0005,.0016,'brass',n=360)
def build_table(cards=True,inlay=True):
    """a clock with years where the hours go; the dealer stands where the hands would be. inlay=False leaves the top bare for the spinning ring"""
    lathe('tabletop',[(.50,TOP),(1.22,TOP)],'lacquer',240)
    if inlay: build_inlay()
    lathe('lift',[(0,TOP-.13),(.505,TOP-.13)],'rubber',90); ring('lr',.40,TOP-.128,.005,'nP',n=120); lathe('lc',rnd([(.20,TOP-.13),(.20,TOP-.115),(.17,TOP-.115)],.004),'brass',60)
    lathe('bri',rnd([(.555,TOP+.001),(.555,TOP+.007),(.50,TOP+.007),(.50,TOP-.2),(.51,TOP-.2)],.003),'brass',160)
    lathe('bro',rnd([(1.215,TOP-.01),(1.215,TOP+.008),(1.245,TOP+.008),(1.245,TOP-.02)],.003),'brass',200)
    # channel-tufted velvet rail
    n=72; prof=[]
    for i in range(26): a=pi*.92-(pi*1.25)*i/25; prof.append((1.335+.098*cos(a),TOP-.022+.062*sin(a)))
    lathe('rail',prof,'velvet',n*12,flute=lambda t,j:-.024*(1-abs(math.sin(t*n/2))**.5)*sin(pi*j/25)**.4)
    lathe('apron',rnd([(1.40,TOP-.06),(1.425,TOP-.072),(1.425,TOP-.105),(1.36,TOP-.13),(1.36,TOP-.20),(1.33,TOP-.22),(.5,TOP-.22)],.006),'brass',200)
    ring('un',1.385,TOP-.165,.009,'nA',n=240)
    # fluted chrome trumpet
    pr=spline([(1.10,TOP-.215),(.92,TOP-.25),(.72,TOP-.36),(.62,TOP-.52),(.66,TOP-.66),(.86,TOP-.755),(.90,.0)],50); lathe('trumpet',[tuple(p) for p in pr],'chrome',720,flute=lambda t,j:.022*abs(math.sin(t*30))**.7*sin(pi*min(1,j/45)))
    ring('base',.95,.02,.022,'brass')
def chip(loc,neon='persatin',rot=0,tilt=(0,0),parent=None,R=.036):
    e=link(bpy.data.objects.new('chip',None)); e.location=loc; e.rotation_euler=(tilt[0],tilt[1],rot)
    if parent: e.parent=parent
    h=.0052
    lathe('cb',rnd([(0,h*.7),(R*.60,h*.7),(R*.62,h),(R*.985,h),(R,h*.8),(R,-h*.8),(R*.985,-h),(R*.62,-h),(R*.60,-h*.7),(0,-h*.7)],.0008,3),'lacquer',72,parent=e)
    for z in(h*.72,-h*.72): plate('c',[star(R*.36,R*.14)],.0012,.0002,'brass',(0,0,z),parent=e); ring('c1',R*.56,z,.0010,'brass',parent=e,n=50)
    for i in range(8): a=2*pi*i/8; box('ce',(R*.30,R*.34,h*2.12),(R*.86*cos(a),R*.86*sin(a),0),neon,.0012,(0,0,a),e,2)
    return e
def stack(x,y,z,n,neon,seed=0):
    r=random.Random(seed)
    for i in range(n): chip((x+r.uniform(-.0016,.0016),y+r.uniform(-.0016,.0016),z+.0054+i*.0107),neon,r.uniform(0,6))
def year_card(parent,yr,name,w=.115,h=.165):
    plate('yc',[rrect(w,h,.012)],.004,.0012,'ivory',parent=parent); tube('yl',[(x,y,.0021) for x,y in rrect(w-.014,h-.014,.007)],.0006,'brass',True,parent=parent)
    text('yt',yr,'Shrikhand-Regular',.044,'plumink',.0003,0,(0,.034,.0021),parent=parent); text('yn',name,'LeagueSpartan',.0125,'plumink',.0002,0,(0,-.012,.0021),parent=parent)
    plate('ys',[star(.014,.005)],.001,.0002,'brass',(0,-.050,.0021),parent=parent)
def coupe(loc,liq='amberglass',s=1.):
    x,y,z=loc
    lathe('coupe',[(0,z+.002),(.036*s,z+.003),(.037*s,z+.0045),(.008*s,z+.008),(.0035*s,z+.02),(.003*s,z+.085*s),(.008*s,z+.094*s),(.035*s,z+.108*s),(.050*s,z+.130*s),(.053*s,z+.150*s),(.0522*s,z+.1505*s),(.0490*s,z+.131*s),(.034*s,z+.1100*s),(0,z+.098*s)],'glass',64,(x,y,0))
    lathe('liq',[(0,z+.0985*s),(.034*s,z+.1105*s),(.0482*s,z+.1315*s),(.0502*s,z+.139*s),(0,z+.139*s)],liq,64,(x,y,0)); sphere('cherry',.010*s,(x+.012*s,y,z+.134*s),'persatin')
def banquette(R,a0,a1,z0,n):
    """curved bench: channel-tufted back and seat"""
    for nm,prof in(('back',[(R,z0),(R+.02,z0+.42),(R+.06,z0+.80),(R+.14,z0+.94),(R+.24,z0+.95),(R+.30,z0+.85),(R+.30,z0)]),('seat',[(R-.02,z0+.02),(R-.62,z0+.02),(R-.66,z0+.10),(R-.66,z0+.34),(R-.58,z0+.44),(R-.2,z0+.44),(R+.03,z0+.42)])):
        pr=spline(prof,40); na=n*10; P=np.zeros((na+1,40,3))
        for i in range(na+1):
            t=a0+(a1-a0)*i/na; fl=.030*(1-abs(sin(pi*i/10))**.55)
            for j in range(40):
                e=min(1,j/4,(39-j)/4); r,z=pr[j]; 
                if nm=='back': r+=fl*e*(1 if j<24 else -1)
                else: r+=fl*e*(j<20); z-=fl*e*(j>=20)*.6
                P[i,j]=(r*sin(t),r*cos(t),z)
        grid(nm,P,'velvet',capv=True)
    pts=lambda r,z,k=140:[(r*sin(a0+(a1-a0)*i/k),r*cos(a0+(a1-a0)*i/k),z) for i in range(k+1)]
    tube('plinth',pts(R-.60,z0+.03),.035,'brass'); tube('bn',pts(R-.55,z0-.01),.018,'nP')
def build_room(H=4.2,R=7.0,nstools=6):
    M['plumink']=mat('plumink',(.09,.008,.05),.35); D=-.36
    # floor, two brass-lipped steps, star inlays
    lathe('floor',[(0,D),(14,D)],'terrazzo',64)
    lathe('dais',rnd([(0,0),(2.55,0),(2.62,-.0),(2.62,-.055)],.01),'terrazzo',200); lathe('lip',rnd([(2.60,.004),(2.66,.004),(2.66,-.05),(2.60,-.05)],.008),'brass',200); lathe('risr',[(2.56,-.05),(2.56,-.18)],'lacquer',200)
    lathe('step',rnd([(2.5,-.18),(3.12,-.18),(3.14,-.235)],.01),'terrazzo',200); lathe('lip2',rnd([(3.10,-.176),(3.17,-.176),(3.17,-.225),(3.10,-.225)],.008),'brass',200); lathe('risr2',[(3.07,-.225),(3.07,D)],'lacquer',200)
    ring('dn',2.60,-.085,.016,'nP',n=260); ring('dn2',3.11,-.262,.016,'nA',n=260)
    rs=random.Random(11)
    for i in range(210):
        a=rs.uniform(0,2*pi); r=3.25+rs.random()**.7*7; S_=rs.choice([.05,.07,.07,.12,.2]); plate('fs',[star(S_,S_*.24,4)],.004,.0008,'brass',(r*sin(a),r*cos(a),D+.0005),(0,0,rs.uniform(0,.2)))
    for i in range(60): a=rs.uniform(0,2*pi); r=rs.uniform(1.0,2.5); S_=rs.choice([.035,.06]); plate('fs',[star(S_,S_*.24,4)],.004,.0008,'brass',(r*sin(a),r*cos(a),.0005),(0,0,0))
    # bays: lacquer walls with tall porthole windows on the galactic centre
    nb=9; st=math.radians(22); 
    for i in range(nb):
        a=(i-(nb-1)/2)*st; wd=2*R*math.tan(st/2); e=link(bpy.data.objects.new('bay',None)); e.location=(R*sin(a),R*cos(a),0); e.rotation_euler=(pi/2,0,-a)
        z0,z1=D,H; hc=(z0+z1)/2; ww,wh,wc=wd-.62,2.45,2.42
        plate('wall',[rrect(wd+.02,z1-z0,.001,2,(0,hc)),rrect(ww,wh,.72,20,(0,wc))[::-1]],.16,.02,'lacquer',parent=e)
        for off,rad,m,zz in((.05,.032,'brass',.09),(.17,.013,'nP',.095),(.225,.013,'nP',.095),(-.02,.020,'chrome',.03)): tube('wf',[(x,y,zz) for x,y in rrect(ww+off,wh+off,.72+off/2,20,(0,wc))],rad,m,True,parent=e)
        for sx in(-1,1): tube('wm',[(sx*ww*.17,wc-wh/2,-.02),(sx*ww*.17,wc+wh/2,-.02)],.013,'brass',parent=e)
    for i in range(nb+1):
        a=(i-nb/2)*st; x,y=(R-.10)*sin(a),(R-.10)*cos(a)   # ribbed velvet pilasters with chrome shoes
        lathe('pil',[(.21,D),(.21,H)],'velvet',180,(x,y,0),flute=lambda t,j:-.022*(1-abs(math.sin(t*9))**.6))
        for z,h in((D,.22),(H-.16,.16)): lathe('shoe',rnd([(.235,z),(.235,z+h-.03),(.215,z+h)],.01),'brass',60,(x,y,0))
    # the riff, running round the cornice
    for k,(m,rad) in enumerate((('nA',.016),('nA',.016),('nP',.016))):
        q=dense(riff(RIFF*5,.20,.072,.05,(k-1)*.052),.05); L_=.20*80; tube('cor',[((R-.25)*sin((x-L_/2)/(R-.25)),(R-.25)*cos((x-L_/2)/(R-.25)),H-.42+y) for x,y in q],rad,m,res=2)
    # mirrored ceiling, brass seams, and the well that never ends
    W=2.35; lathe('ceil',[(W,H),(R+1.5,H)],'smoke',128)
    for i in range(24): a=2*pi*i/24; box('seam',(R-W,.018,.012),((R+W)/2*sin(a),(R+W)/2*cos(a),H-.004),'brass',.003,(0,0,pi/2-a))
    for r in(3.6,5.0): ring('cs',r,H-.004,.009,'brass',n=160)
    lathe('wlip',rnd([(W+.16,H),(W+.16,H-.07),(W-.02,H-.07),(W-.02,H+.1)],.02),'brass',200)
    ring('wl',W+.23,H-.02,.014,'nA',n=200)
    lathe('well',[(W,H),(W,H+9)],'darkmirror',160)
    for k in range(20):
        f=.88**k; c=[PER,PER,ABS][k%3]; m=emit(f'w{k}',c,(3.2 if c is PER else 1.9)*f); ring('wr',W-.05,H+.10+k*.33,.022,m,n=200)
    lathe('wcap',[(0,H+8.5),(W,H+8.5)],'rubber',40)
    # outside
    g=mat('gal',(0,0,0),1); t=g.node_tree; im=t.nodes.new('ShaderNodeTexImage'); im.image=bpy.data.images.load(A+'textures/galaxy.png'); b=t.nodes['Principled BSDF']; t.links.new(im.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=.68; b.inputs['Specular IOR Level'].default_value=0
    P=np.array([[(x,30-abs(x)*.12,z) for z in(-10,20)] for x in(-37,37)],float); o=grid('galaxy',P,g,uv=True); 
    banquette(R-.62,-1.52,1.52,D,58)
    # liquid chrome, poured from the ceiling and still pouring
    for sx,yy,sd in((-1,1.9,1.3),(1,1.9,4.1)):
        x=sx*3.75; pr=[]; n=150; prof=[]
        for j in range(n):
            u=j/(n-1); z=H-u*(H-D); r=.215+.42*math.exp(-u*15)+.62*max(0,(u-.86)/.14)**3.2+.035*sin(u*10+sd)+.012*sin(u*21+sd*2); prof.append((r,z))
        prof.append((1.0,D+.012)); prof.append((1.03,D)); P=np.zeros((160,len(prof),3))
        for i in range(160):
            t=2*pi*i/160
            for j,(r,z) in enumerate(prof):
                u=j/len(prof); w=1+.15*sin(2*t+u*8+sd)+.05*sin(3*t-u*9)+(.10*sin(5*t+sd)+.07*sin(3*t+sd))*max(0,(u-.9)/.1); P[i,j]=(x+.05*sin(u*9+sd)+r*w*cos(t),yy+.05*cos(u*8)+r*w*sin(t),z)
        grid('pour',P,'chromeclean',wu=True)
    # stools
    for i in range(nstools):
        a=pi+(i-(nstools-1)/2)*math.radians(48); x,y=1.98*sin(a),1.98*cos(a); n=28
        pr=spline([(0,.565),(.16,.57),(.225,.545),(.245,.49),(.235,.43),(.20,.40)],26); lathe('stool',[tuple(p) for p in pr],'velvet',n*10,(x,y,0),flute=lambda t,j:-.012*(1-abs(math.sin(t*n/2))**.55)*min(1,j/8))
        lathe('sb',rnd([(.21,.405),(.225,.385),(.21,.365),(.05,.34),(.035,.30),(.035,.08),(.06,.04),(.20,.02),(.205,0)],.012),'brass',72,(x,y,0))
    # cocktail tables with lamps, on the banquette
    for a in(-1.15,-.62,.62,1.15):
        x,y=5.15*sin(a),5.15*cos(a); z=D+.60
        lathe('ct',rnd([(0,z),(.27,z),(.285,z-.012),(.27,z-.03),(.03,z-.04),(.022,z-.1),(.022,D+.05),(.20,D+.015),(.21,D)],.006),'brass',72,(x,y,0)); lathe('cg',[(0,z+.002),(.262,z+.002)],'lacquer',60,(x,y,0))
        sphere('globe',.085,(x,y,z+.20),emit('lamp',(1,.60,.27),5)); lathe('gs',rnd([(.05,z),(.05,z+.02),(.014,z+.04),(.014,z+.10),(.05,z+.125),(.055,z+.15)],.004),'brass',40,(x,y,0)); coupe((x+.13,y-.1,z+.002))
def lights():
    area('table',(0,-.2,6.5),(0,0,.78),1.2,85,(1,.80,.58),spread=.62).visible_glossy=False
    area('fillL',(-5,-6,3.6),(0,0,.8),2.4,70,(1,.50,.30)); area('fillR',(5,-6,3.6),(0,0,.8),2.4,45,(1,.72,.5))
    area('dealer',(-1.3,-2.6,3.0),(0,0,1.4),.8,20,(1,.86,.7),spread=.6); area('hair',(1.0,2.2,3.4),(0,0,1.5),.5,40,(.8,1,.3),spread=.7)
    area('hand',(.1,-1.75,3.9),(0,-.95,.78),.35,9,(1,.84,.62),spread=.55).visible_glossy=False
    for sx in(-1,1): area('cove',(sx*5.4,3.4,.0),(sx*6.4,4.4,2.4),1.4,55,PER)
def dress():
    """a hand in progress"""
    M['orc']=M['orchid']; e=lambda *a,**k:link(bpy.data.objects.new('c',None))
    import itertools
    row=[('1964','Mary Poppins'),('1984','Macintosh'),None,('2020','PlayStation 5')]
    for i,c in enumerate(row):
        a=pi-(i-1.5)*.215; r=.835; o=e(); o.location=(r*sin(a),r*cos(a),TOP+.004+(.02 if c is None else 0)); o.rotation_euler=(0.12 if c is None else 0,0,-a+pi+.0)
        o.scale=(1.42,)*3; mystery_card(o,'pop') if c is None else year_card(o,*c)
    for x,y,n,m,sd in((.66,-.76,7,'persatin',1),(.74,-.69,4,'absatin',2),(.72,-.80,2,'orchid',3),(-.69,-.76,6,'absatin',4),(-.77,-.69,3,'persatin',5),(-.95,.2,5,'orchid',6),(.95,.15,6,'persatin',7),(.86,.34,3,'absatin',8)): stack(x,y,TOP,n,m,sd)
    chip((.62,-.85,TOP+.006),'persatin',1); chip((-.60,-.86,TOP+.006),'absatin',2.)
    coupe((.86,-.60,TOP)); coupe((-.93,-.42,TOP)); coupe((.72,.80,TOP))
