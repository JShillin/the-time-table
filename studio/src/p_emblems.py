"""Category emblems: objects on alpha, three-quarter view, lit from the upper left.  p_emblems.py [film,product,pop,house|all] [draft|final]"""
from p_common import *
from p_export import load,bloom,save,grade
from p_cards import facet_star,setup_threads
from mathutils import Matrix
which,fin=args(); which=which or ['film','product','pop','house']; RES=900
def rig(dist=6,lens=100,k=1.,loc=(0,-6,0)):
    """soft key upper left, long strip on the right for a clean metal edge, low warm floor bounce. Subject about 1 unit across, facing -y"""
    area('key',(-2.2,-2.6,2.6),(0,0,0),1.5,95*k,(1,.88,.74),1.8); area('strip',(2.3,-1.4,.9),(0,0,0),.35,34*k,(1,.80,.62),2.4); area('top',(-.4,.6,3),(0,0,0),1.6,46*k,(1,.92,.84),.9)
    area('front',(-.5,-4.4,.6),(0,0,0),1.8,15*k,(1,.82,.70),2.6); area('under',(.3,-1.5,-2.4),(0,0,0),2.0,14*k,(1,.62,.44),1.); area('back',(1.6,2.4,1.6),(0,0,0),.7,40*k,(1,.72,.5),1.8)
    c=camera(loc,(0,0,0),lens); return c
def tilt(name='obj',yaw=0,pitch=0,roll=0):
    o=empty(name); o.rotation_euler=(math.radians(pitch),math.radians(roll),math.radians(yaw)); return o
def emblem_film():
    """a reel you could thread: two lacquer flanges in brass tyres, film between them, neon let into the front rim"""
    r=tilt('reel',0,0,0); g=empty('g',r,rot=(pi/2,0,0))                                 # local z faces the camera (-y)
    R=.375; T=.068; g2=g
    M['film']=wear(mat('filmstock',(.050,.020,.018),.22,0,Coat_Weight=.6,Coat_Roughness=.1),.15,.35,30); M['lac']=mat('lac',(.016,.005,.013),.08,0,Coat_Weight=1.,Coat_Roughness=.02,Specular_IOR_Level=.7)
    hole=lambda q,k=.108:[(.222*cos(pi/2+i*2*pi/5)+k*cos(t),.222*sin(pi/2+i*2*pi/5)+k*sin(t)) for i in [q] for t in np.linspace(0,2*pi,64,endpoint=False)]
    for sgn in(1,-1):                                                                  # flanges
        plate('fl',[circ(R-.004,n=200)]+[hole(i)[::-1] for i in range(5)],.020,.004,'lac',(0,0,sgn*T),parent=g)
        lathe('tyre',rnd([(R-.012,-.014),(R+.006,-.017),(R+.022,-.012),(R+.022,.012),(R+.006,.017),(R-.012,.014),(R-.012,-.014)],.004),'brass',220,(0,0,sgn*T),parent=g)
        for i in range(5):
            a=pi/2+i*2*pi/5; lathe('eye',rnd([(.098,.012),(.110,.0145),(.119,.012),(.119,-.012),(.110,-.0145),(.098,-.012),(.098,.012)],.003),'brass',80,(.222*cos(a),.222*sin(a),sgn*T),parent=g)
    lathe('wound',[(.075,-T+.012),(.300,-T+.012)]+[(.300+.0022*(k%2),-T+.012+(2*T-.024)*k/28) for k in range(29)]+[(.300,T-.012),(.075,T-.012)],'film',200,parent=g)
    for k in range(9): ring('lay',.115+k*.0215,T-.0115,.0013,'thread',parent=g,n=160)      # edges of the wound film, seen through the eyes
    # neon in a brass-lipped channel on the front flange
    for q in(.336,.362): ring('lip',q,T+.0115,.0030,'bright',parent=g,n=220)
    ring('n',.349,T+.0160,.0092,neon('film',1.,.8),parent=g,n=220)
    # hub: turned brass, a chrome star for the spindle
    lathe('hub',rnd([(0,T+.030),(.030,T+.030),(.034,T+.026),(.052,T+.026),(.058,T+.020),(.078,T+.018),(.086,T+.010),(.086,-T-.010),(0,-T-.02)],.003),'brass',120,parent=g); lathe('hubin',rnd([(0,T+.0315),(.024,T+.0315),(.026,T+.029)],.001),'lac',60,parent=g)
    s=facet_star(.022,.008,.007,'chromeclean',(0,0,T+.032),pi/4,g)
    for i in range(5): a=pi/2+pi/5+i*2*pi/5; lathe('scr',rnd([(0,.0165),(.009,.0165),(.012,.013),(.012,.010)],.001),'bright',30,(.300*cos(a),.300*sin(a),T),parent=g)
    # the loose end: comes off the bottom of the reel, runs out to the right and lifts
    w=2*T-.028; n=170
    path=spline([(-.10,-.292),(.04,-.300),(.16,-.322),(.27,-.364),(.37,-.386),(.460,-.364),(.515,-.300),(.530,-.222)],n)
    d=np.r_[0,np.cumsum(np.hypot(*np.diff(path[:,:2],axis=0).T))]; L_=d[-1]
    tan=np.gradient(path[:,:2],axis=0); tan/=np.linalg.norm(tan,axis=1,keepdims=True); nor=np.c_[-tan[:,1],tan[:,0]]; tw=np.radians(74)*smooth(.16,.80,d/L_)      # it turns to show its pictures
    at=lambda s_,A_:np.array([np.interp(s_,d,A_[:,i]) for i in range(A_.shape[1])])
    def on(s_,z,up=0): 
        c,nn,t=at(s_,path[:,:2]),at(s_,nor),np.interp(s_,d,tw); q=np.r_[c,0]+z*np.r_[nn*sin(t),cos(t)]; return q+up*np.r_[-nn*cos(t),sin(t)]
    pitch=.036; hw,hh=.011,.0095; zs=[-w/2,-w/2+.008,-w/2+.008+2*hh,w/2-.008-2*hh,w/2-.008,w/2]                                     # strip as quads, sprocket holes left open
    v=[];f=[]; m=int(L_/pitch); ss=[]
    for i in range(m): ss+=[i*pitch+ (pitch-2*hw)/2, i*pitch+(pitch+2*hw)/2]
    ss=[0]+ss+[m*pitch]
    sub=[]
    for a,b in zip(ss,ss[1:]): sub+=[(a+(b-a)*q/3) for q in range(3)]
    sub.append(ss[-1]); hole_=lambda i:(i//3)%2==1
    for s_ in sub:
        for z in zs: v.append(on(s_,z))
    for i in range(len(sub)-1):
        for j in range(5):
            if j in(1,3) and hole_(i): continue
            f.append((i*6+j,(i+1)*6+j,(i+1)*6+j+1,i*6+j+1))
    o=mesh('strip',v,f,'film',True,g); so=o.modifiers.new('s','SOLIDIFY'); so.thickness=.004; so.offset=0; bv=o.modifiers.new('b','BEVEL'); bv.width=.001; bv.segments=2; bv.angle_limit=1
    M['frame']=mat('frame',(.95,.42,.10),.25,0,Coat_Weight=1.,Emission_Color=(1,.20,.02),Emission_Strength=.55)
    k=0; fp=pitch*2
    while (k+1)*fp<m*pitch:                                                               # picture windows, each a warm still
        P=np.array([[on(k*fp+.008+(fp-.016)*u,z,.0032) for z in np.linspace(zs[2]+.004,zs[3]-.004,3)] for u in np.linspace(0,1,6)]); grid('pic',P,'frame',parent=g); k+=1
    for z in(-w/2,w/2): tube('edge',[on(s_,z) for s_ in np.linspace(0,m*pitch,120)],.0022,'thread',parent=g)
    r.rotation_euler=(math.radians(12),0,math.radians(-31)); r.location=(-.07,0,.03)
    rig(); return 1.07
def emblem_product():
    """a crate that is also the hexagon: black lacquer boards, brass straps and corner shoes, absinthe light in every seam, lid just lifted"""
    S_=.50; h=S_/2; M['lac']=mat('lac',(.020,.007,.017),.10,0,Coat_Weight=1.,Coat_Roughness=.03,Specular_IOR_Level=.7); M['inside']=mat('inside',(.30,.40,.06),.5,0,Emission_Color=(.60,1.,.02),Emission_Strength=9.); M['liner']=mat('liner',(.62,.70,.25),.45,.2)
    r=empty('crate'); nm=neon('product',1.,1.6); nl=neon('product',1.,5.,name='inner')
    def panel(par,c,ax,up,wd,ht,boards=4):
        """one face: boards with a V gap, neon in the seam all round, brass strap frame. ax x up = outward normal"""
        ax,up=Vector(ax),Vector(up); nn=ax.cross(up); e=empty('pf',par); e.matrix_local=Matrix.Translation(c)@Matrix((ax,up,nn)).transposed().to_4x4()
        bw=(wd-.085)/boards
        for i in range(boards): box('bd',(bw-.004,ht-.085,.022),(-wd/2+.0425+bw*(i+.5),0,-.012),'lac',.0045,parent=e,seg=3)
        q=rrect(wd-.072,ht-.072,.010,6); tube('seam',[(x,y,-.004) for x,y in q],.0066,nm,True,parent=e)
        plate('strap',[rrect(wd-.004,ht-.004,.010,6),rrect(wd-.056,ht-.056,.012,6)[::-1]],.018,.004,'brass',(0,0,-.001),parent=e)
        return e
    def shoes(par,zs,z0):
        for sx in(-1,1):
            for sy in(-1,1):
                for z in zs:
                    s=box('shoe',(.092,.092,.092),(sx*(h-.034),sy*(h-.034),z0+z),'bright',.016,parent=par,seg=4)
                    for ax,o_ in((0,(sx*.047,0,0)),(1,(0,sy*.047,0))):
                        q=lathe('riv',rnd([(0,.0085),(.008,.0075),(.013,.002),(.013,-.004)],.002),'chrome',24,parent=par); q.location=(sx*(h-.034)+o_[0],sy*(h-.034)+o_[1],z0+z); q.rotation_euler=(0,sx*pi/2,0) if ax==0 else (-sy*pi/2,0,0)
    lidh=.115; bh=S_-lidh; body=empty('body',r,(0,0,-h+bh/2))
    panel(body,(0,-h,0),(1,0,0),(0,0,1),S_,bh); panel(body,(h,0,0),(0,1,0),(0,0,1),S_,bh); panel(body,(-h,0,0),(0,-1,0),(0,0,1),S_,bh); panel(body,(0,h,0),(-1,0,0),(0,0,1),S_,bh)
    shoes(body,(-bh/2+.040,),0); box('floor',(S_-.03,S_-.03,.02),(0,0,-bh/2+.01),'lac',.002,parent=body); box('glow',(S_-.24,S_-.24,.01),(0,0,-bh/2+.10),'inside',.002,parent=body); [box('liner',(S_-.05,.006,bh-.05),((0,q*(h-.034),0) if ax_ else (q*(h-.034),0,0)),'liner',.001,(0,0,0 if ax_ else pi/2),body) for q in(-1,1) for ax_ in(0,1)]
    plate('rim',[rrect(S_,S_,.014,6),rrect(S_-.07,S_-.07,.01,6)[::-1]],.016,.005,'bright',(0,0,bh/2),parent=body)
    lid=empty('lid',r,(0,h,-h+bh+.004)); lid.rotation_euler=(math.radians(-10.5),0,0); L=empty('l',lid,(0,-h,lidh/2))   # hinged along the back edge
    panel(L,(0,0,lidh/2),(1,0,0),(0,1,0),S_,S_)
    for c,a in(((0,-h,0),(1,0,0)),((h,0,0),(0,1,0)),((-h,0,0),(0,-1,0)),((0,h,0),(-1,0,0))): 
        ax=Vector(a); up=Vector((0,0,1)); e=empty('pf',L); e.matrix_local=Matrix.Translation(c)@Matrix((ax,up,ax.cross(up))).transposed().to_4x4(); box('side',(S_-.02,lidh-.012,.018),(0,0,-.010),'brass',.004,parent=e); box('sidel',(S_-.17,lidh-.050,.018),(0,0,-.006),'lac',.003,parent=e)
    shoes(L,(lidh/2-.040,),0); plate('rim2',[rrect(S_-.01,S_-.01,.014,6),rrect(S_-.09,S_-.09,.01,6)[::-1]],.010,.003,'bright',(0,0,-lidh/2+.002),parent=L)
    box('under',(S_-.08,S_-.08,.004),(0,0,-lidh/2+.012),'lac',.001,parent=L)
    for sx in(-1,1): tube('strapv',[(sx*.0,-h-.0,0),(sx*.0,-h,.01)],.001,'brass',parent=body)
    lock=empty('lock',L,(0,-h-.004,-lidh/2+.018),(pi/2,0,0)); plate('hasp',[rrect(.090,.105,.018,8)],.016,.005,'bright',(0,0,.006),parent=lock); facet_star(.034,.012,.011,'chromeclean',(0,.004,.0145),0,lock)
    r.rotation_euler=(0,0,math.radians(-45)); r.location=(0,0,-.015)
    rig(k=.9); area('fl',(-3.2,-.6,-2.2),(-.2,-.2,0),1.0,5,(1,.80,.66),.6); area('fr',(3.2,-.6,-2.2),(.2,-.2,0),.8,3,(1,.66,.48),.6); c=bpy.context.scene.camera; el=math.radians(33); c.location=(0,-6*cos(el),6*sin(el)); c.rotation_euler=(Vector((0,0,.03))-c.location).to_track_quat('-Z','Y').to_euler(); return .93
def emblem_pop():
    """a mirror ball that was asked to be a star"""
    r=tilt('star'); g=empty('g',r,rot=(pi/2,0,0)); R,rr=.47,.185; tp=.135; rs=random.Random(3)
    M['tile']=mat('tile',(.93,.90,.95),.035,1); M['tile2']=mat('tile2',(.70,.55,.92),.05,1); M['grout']=mat('grout',(.05,.03,.07),.35,.6)
    nt=Vector((rr*cos(pi/4),rr*sin(pi/4)))
    def half(t): return t if t<nt.y else nt.y*(R-t)/(R-nt.y)                              # half width of the kite at distance t along a point
    def z(t,u):                                                                          # pillow: a soft ridge, thinner to the tip
        w=max(half(t),1e-5); v=min(abs(u)/w,1); edge=(1-t/R)**.75; return .012+tp*edge*(1-v**2.2)**.60*(1-.10*v)
    for face in(1,-1):
        G_=empty('f',g,rot=(0,0 if face>0 else pi,0))
        for a in range(4):
            e=empty('arm',G_,rot=(0,0,a*pi/2)); rows=17; vs=[];fs=[];mi=[]
            for i in range(rows):
                t0,t1=R*.985*i/rows,R*.985*(i+1)/rows; tm=(t0+t1)/2; w=half(tm); n=max(1,int(round(2*w/(R/rows*1.02))))
                for j in range(n):
                    u=[-1+2*j/n,-1+2*(j+1)/n]; gp=.0022; q=[]
                    for t,uu in((t0,u[0]),(t1,u[0]),(t1,u[1]),(t0,u[1])): q.append(Vector((t,uu*half(t),0)))
                    c=sum(q,Vector())/4
                    if (q[0]-q[2]).length<.008: continue
                    q=[c+(p-c)*max(.1,1-2*gp/max((p-c).length,1e-4)) for p in q]; q=[Vector((p.x,p.y,z(p.x,p.y))) for p in q]; c=sum(q,Vector())/4; nn=(q[2]-q[0]).cross(q[3]-q[1]).normalized()
                    if nn.z<0: nn=-nn
                    nn=(nn+Vector((rs.gauss(0,.05),rs.gauss(0,.05),0))).normalized(); q=[p-nn*(p-c).dot(nn) for p in q]; b=len(vs); vs+=[p+nn*.0055 for p in q]+[c+(p-c)*1.06-nn*.004 for p in q]
                    fs+=[(b,b+1,b+2,b+3)]+[(b+k,b+4+k,b+4+(k+1)%4,b+(k+1)%4) for k in range(4)]; mi+=[int(rs.random()<.16)]*5
            o=mesh('tiles',vs,fs,'tile',False,e); o.data.materials.append(M['tile2']); o.data.polygons.foreach_set('material_index',mi); bv=o.modifiers.new('b','BEVEL'); bv.width=.0012; bv.segments=1
            n1,n2=60,31; P=np.array([[(t:=R*.99*i/(n1-1),(u:=-1+2*j/(n2-1))*half(t),z(t,u*half(t))-.002) for j in range(n2)] for i in range(n1)]); grid('body',P,'grout',parent=e)
    out=rpoly(star(R+.030,rr+.030),.012,6); q=[(x,y) for x,y in dense(out+[out[0]],.01)[:-1]]
    band=lambda o1,o2:[offset(out,o1),offset(out,o2)[::-1]]
    plate('rail',band(.0,-.022),.052,.006,'brass',parent=g)
    for sg in(1,-1): plate('lip',band(.030,.022),.0,.006,'bright',(0,0,sg*.022),parent=g)
    plate('web',band(.026,-.01),.034,.004,'brass',parent=g)
    tube('n',[(x,y,0) for x,y in dense(offset(out,.034)+[offset(out,.034)[0]],.008)[:-1]],.0125,neon('pop',.66,2.6),True,parent=g,res=6)
    cap=empty('cap',r,(0,0,R+.050)); lathe('c',rnd([(0,.052),(.018,.052),(.022,.046),(.030,.020),(.032,-.012),(.0,-.012)],.003),'bright',60,parent=cap); e=empty('lo',cap,(0,0,.066),(pi/2,0,0)); ring('loop',.017,0,.0052,'chrome',parent=e,n=40)
    r.rotation_euler=(math.radians(9),math.radians(-7),math.radians(-29)); r.location=(0,0,-.03)
    # a few hard little lamps so the tiles have something to argue about
    rig(k=.75); rl=random.Random(8)
    for i in range(12): a=rl.uniform(-2.6,-.5); el=rl.uniform(-.2,1.1); area('spot',(4*cos(a)*cos(el),4*sin(a)*cos(el),4*sin(el)),(0,0,0),rl.uniform(.12,.4),rl.uniform(8,20),rl.choice([(1,.92,.82),(.75,.50,1),(1,.62,.42),(1,1,1)]))
    return 1.16
def chrome_form(name,groups,m,parent=None,step=.0032,k=.020):
    """smooth-union solid from chains of round cones: [(blend, [(point, radius), ...]), ...]. Poured metal, no joints to clean up"""
    from skimage.measure import marching_cubes
    pts=np.array([p for _,ch in groups for p,_ in ch],float); rm=max(r for _,ch in groups for _,r in ch)+.03; lo=pts.min(0)-rm; hi=pts.max(0)+rm; ax=[np.arange(a,b,step,dtype=np.float32) for a,b in zip(lo,hi)]; X,Y,Z=np.meshgrid(*ax,indexing='ij'); F=None
    for kk,ch in groups:
        G_=None
        for (p,r),(q,s) in zip(ch,ch[1:]) if len(ch)>1 else [(ch[0],ch[0])]:
            p,q=np.array(p,np.float32),np.array(q,np.float32); d=q-p; t=np.clip(((X-p[0])*d[0]+(Y-p[1])*d[1]+(Z-p[2])*d[2])/max(float(d@d),1e-9),0,1); e=np.sqrt((X-p[0]-t*d[0])**2+(Y-p[1]-t*d[1])**2+(Z-p[2]-t*d[2])**2)-(r+(s-r)*t); G_=e if G_ is None else smin(G_,e,.012)
        F=G_ if F is None else smin(F,G_,kk)
    v,f,_,_=marching_cubes(F,0.,spacing=(step,)*3); v=v+lo; me=bpy.data.meshes.new(name); me.from_pydata(v.tolist(),[],f[:,::-1].tolist()); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.materials.append(M[m]); o=link(bpy.data.objects.new(name,me)); mo=o.modifiers.new('s','SMOOTH'); mo.factor=.5; mo.iterations=int(.075/step)
    if parent: o.parent=parent
    return o
def smin(a,b,k): h=np.maximum(k-np.abs(a-b),0)/k; return np.minimum(a,b)-h*h*k*.25
def playing_card(par,cat,w=.285,h=.52,R=.080,t=.016,sy=.135):
    """same object as the card faces, built thicker. Local z is the face"""
    M.setdefault('clac',mat('clac',(.016,.005,.014),.09,0,Coat_Weight=1.,Coat_Roughness=.02,Specular_IOR_Level=.7)); nm=neon(cat,1.,.7)
    plate('ce',[rrect(w,h,.030,10),rrect(w-.022,h-.022,.020,10)[::-1]],t,.004,'bright',parent=par); plate('cf',[rrect(w-.018,h-.018,.022,10)],t*.6,.001,'clac',parent=par); z=t*.3
    tube('ci',[(x,y,z+.0008) for x,y in rrect(w-.052,h-.052,.012,8)],.0018,'thread',True,parent=par)
    from p_cards import sign
    o,ts=sign(cat,R*(.94 if cat=='pop' else 1))
    for e in((.004,.017) if cat!='pop' else (.004,)): p=offset(o,e*1.2-.004); tube('cw',[(x,y+sy,z+.0008) for x,y in p],.0017,'thread',True,parent=par)
    for cl,p,k in ts: tube('cn',[(x,y+sy,z+.0035) for x,y in p],.0064*k,nm,bool(cl),parent=par,res=5)
    q=[[(x,y-.185) for x,y in riff(RIFF,.0152,.0100,.0049,(i-1)*.0046,6,x0=-.1216)] for i in range(3)]
    for i,l in enumerate(q): tube('cr',[(x,y,z+.0004) for x,y in l],.0013,'thread',parent=par,res=2)
def emblem_house():
    """dealer's choice: all three, face up, in a poured chrome hand"""
    r=tilt('fan'); g=empty('g',r,(0,0,.135)); P0=(0,0,-.20)
    for i,(cat,a,y) in enumerate((('film',35,.026),('product',-35,.013),('pop',0,-.006))):
        e=empty('c',g,(P0[0],y,P0[2])); e.rotation_euler=(0,math.radians(-a),0); e2=empty('c2',e,(0,0,.24),(pi/2,0,0)); playing_card(e2,cat)
    # palm to us, thumb across the front, two fingers out of sight behind the cards, two out to the side because he is showing off
    grp=[(.03,[((-.02,.085,-.52),.050),((-.03,.085,-.40),.054),((-.040,.090,-.285),.044)]),(.05,[((.0,.085,-.42),.050),((.025,.095,-.29),.043)]),(.05,[((.01,.085,-.43),.046),((.074,.088,-.325),.036)]),
         (.045,[((-.035,.060,-.42),.052),((-.108,.010,-.345),.045),((-.110,-.052,-.268),.036),((-.060,-.074,-.198),.0335),((-.004,-.068,-.146),.0255)]),
         (.018,[((-.03,.095,-.27),.030),((.01,.10,-.12),.027),((.03,.095,.02),.022)])]
    ringf=[((.052,.090,-.316),.0345),((.165,.058,-.345),.0310),((.252,.016,-.300),.0275),((.296,-.014,-.226),.0205)]; pink=[((.066,.085,-.375),.0320),((.165,.046,-.446),.0280),((.248,.004,-.436),.0245),((.304,-.024,-.380),.0180)]
    M['hand']=mat('hand',(.90,.88,.90),.09,1); grp+=[(.016,ringf),(.016,pink)]; chrome_form('hand',grp,'hand',g,.0026 if fin else .005)
    for ch in(ringf,pink,[((-.108,.010,-.345),.045),((-.110,-.052,-.268),.036),((-.060,-.074,-.198),.0335),((-.004,-.068,-.146),.0255)]):      # brass at the knuckles, as on the rest of him
        for q in(1,2):
            p,rad=ch[q]; d=(Vector(ch[q+1][0])-Vector(ch[q-1][0])).normalized(); e=empty('kn',g,p); e.rotation_euler=d.to_track_quat('Z','Y').to_euler(); lathe('kb',rnd([(rad*.9,-.0065),(rad*1.13,-.0065),(rad*1.13,.0065),(rad*.9,.0065)],.0025),'bright',50,parent=e)
    w=empty('w',g,(-.0175,.085,-.50),(math.radians(0),math.radians(2),0))
    for k in range(3): lathe('bell',rnd([(.050,-.006),(.061,-.006),(.061,.006),(.050,.006)],.003),'bright',80,(0,0,-.004-k*.014),parent=w)
    lathe('cuff',rnd([(.058,-.040),(.084,-.040),(.090,-.046),(.092,-.104),(.060,-.104)],.004),'pearl',90,parent=w); lathe('slv',rnd([(.080,-.066),(.104,-.066),(.112,-.074),(.115,-.122),(.060,-.124),(.0,-.124)],.006),'velvetjacket',120,parent=w)
    lathe('pip',rnd([(.100,-.063),(.108,-.063),(.110,-.070),(.100,-.071)],.002),'brass',90,parent=w); e=empty('lk',w,(.0,-.0925,-.056),(pi/2,0,0)); facet_star(.017,.0062,.008,'bright',(0,0,0),0,e)
    r.rotation_euler=(math.radians(9),0,math.radians(-20)); r.location=(-.02,0,.02); rig(k=.8); area('pal',(-1.6,-3.0,-1.7),(0,0,-.3),1.5,34,(1,.90,.84),1.5); area('lo',(2.4,-2.2,-1.2),(0,0,-.3),.7,22,(1,.82,.66),1.6); return 1.09
def fit(rgb,a,m=.022):
    """centre the object and fill the square, whatever the camera did"""
    ys,xs=np.where(a>.02); x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1; h,w=a.shape
    if min(x0,y0,w-x1,h-y1)<2: print('  WARNING: object touches the frame')
    q=int(max(x1-x0,y1-y0)*(1+2*m)); cx,cy=(x0+x1)//2,(y0+y1)//2; R_=np.zeros((q,q,3)); A_=np.zeros((q,q)); ox,oy=q//2-cx,q//2-cy
    sx0,sx1,sy0,sy1=max(0,-ox),min(w,q-ox),max(0,-oy),min(h,q-oy); R_[sy0+oy:sy1+oy,sx0+ox:sx1+ox]=rgb[sy0:sy1,sx0:sx1]; A_[sy0+oy:sy1+oy,sx0+ox:sx1+ox]=a[sy0:sy1,sx0:sx1]; return R_,A_
def go(cat):
    s=begin(.03,.9); setup_threads(); fr=globals()['emblem_'+cat](); s.cycles.max_bounces=8
    c=s.camera; c.data.lens=36*6/fr/1.0; c.data.sensor_width=36
    p=f'{REN}emblem-{cat}_{"final" if fin else "draft"}.png'; shoot(p,RES,RES,56 if fin else 20,True,112 if fin else 50); rgb,a=load(p); rgb=bloom(grade(rgb,1.08,.14),a,amt=.30); rgb,a=fit(rgb,a); save(rgb,a,'emblem-'+cat,110,(RES,RES),86)
if __name__=='__main__':
    for n in which: go(n)
