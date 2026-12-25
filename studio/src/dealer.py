from lib import *
from PIL import Image, ImageDraw
def visor_image():
    # LED meter: the sixteen beats of the riff, mirrored about a centre line
    W,H=1600,480; im=Image.new('RGB',(W,H),(5,2,4)); d=ImageDraw.Draw(im); bars=[2,3,5,4,3,6,7,4,2,3,4,8,6,5,3,2]
    n=16; x0=210; cw=(W-2*x0)/n
    for i,b in enumerate(bars):
        for j in range(8):
            for s in(-1,1):
                y=H/2+s*(6+j*22+8); on=j<b
                col=((255,82,16) if j<5 else (205,255,30)) if on else (26,9,9)
                d.rounded_rectangle([x0+i*cw+7,y-8,x0+(i+1)*cw-7,y+8],4,fill=col)
    im.save(A+'renders/visor.png')
def interp(t,xs,ys):
    # monotone-ish cubic through control points
    xs=np.array(xs,float); ys=np.array(ys,float); m=np.gradient(ys,xs); i=np.clip(np.searchsorted(xs,t)-1,0,len(xs)-2); h=xs[i+1]-xs[i]; u=(t-xs[i])/h
    return (2*u**3-3*u**2+1)*ys[i]+(u**3-2*u**2+u)*h*m[i]+(-2*u**3+3*u**2)*ys[i+1]+(u**3-u**2)*h*m[i+1]
HH=.285
T=[0,.05,.13,.26,.42,.6,.78,.9,.97,1]
Wd=[.030,.048,.066,.079,.0855,.088,.082,.062,.034,.004]
Fr=[.070,.090,.100,.100,.100,.102,.095,.070,.038,.004]
Bk=[.006,.020,.045,.075,.100,.114,.110,.084,.046,.004]
G=lambda x,s:np.exp(-(x/s)**2)
def head_pt(th,t,detail=True):
    """th: 0 = face front, + = viewer's right ; returns x,y,z arrays"""
    w,f,b=interp(t,T,Wd),interp(t,T,Fr),interp(t,T,Bk); s,c=np.sin(th),np.cos(th)
    e=2/ (2.0+.45*G(t-.2,.22)); d=np.where(c>0,f,b)
    x=w*np.sign(s)*np.abs(s)**e; y=-d*np.sign(c)*np.abs(c)**e; z=(t-.5)*HH
    if detail:
        r=np.zeros_like(t); a=np.abs(th)
        r+=.0065*G(a-.78,.36)*G(t-.40,.085)      # cheekbone
        r-=.0085*G(a-.92,.32)*G(t-.235,.085)      # hollow
        r+=.0060*G(th,.24)*G(t-.045,.045)         # chin
        r-=.0022*G(th,.24)*G(t-.095,.022)
        xm=x/.029; sm=.158+np.where(xm>0,.030,.010)*np.abs(xm)**2   # one corner of the mouth is up
        env=np.clip(1-np.abs(xm)**2.6,0,1)**.5*(c>0)
        r+=.0036*env*G(xm,.8)*G(t-(sm-.026),.024)+.0022*env*G(t-(sm+.018),.018)
        r-=.0022*np.clip(1.25-np.abs(xm)**4,0,1)*G(t-sm,.012)*(c>0)
        nr=np.interp(t,[.268,.285,.300,.322,.36,.47,.56],[0,.55,.95,1,.78,.30,0]); nw=np.interp(t,[.27,.31,.36,.5],[.150,.150,.112,.10])
        r+=.0215*nr*np.exp(-np.abs(th/nw)**2.3)*(c>0)+.0045*(G(a-.17,.06))*G(t-.300,.024)*(c>0)          # nose, clean as a hood ornament
        seam=1.62-.75*np.clip((.34-t)/.3,0,1)**1.4
        r-=.0020*G(a-seam,.012)*(t<.44)*(t>.02)
        n=np.stack([s,-c,(t-.5)*.6]); n/=np.linalg.norm(n,axis=0); x=x+r*n[0]; y=y+r*n[1]; z=z+r*n[2]*.4
    return np.stack([x,y,z],-1)
def build_dealer(root,card='nP',visor_strength=1.6,raise_arm=True,head_rot=(math.radians(-3),math.radians(5),math.radians(9))):
    visor_image(); E_=lambda n,p=None:(lambda o:(setattr(o,'parent',p),link(o))[1])(bpy.data.objects.new(n,None))
    # ---- head
    H=E_('head',root); H.location=(0,-.012,.825); H.rotation_euler=head_rot; H.scale=(1.42,)*3
    n,k=520,560; th=np.linspace(-pi,pi,n,endpoint=False)[:,None]*np.ones((1,k)); tt=np.ones((n,1))*np.linspace(0,1,k)[None]
    grid('skull',head_pt(th,tt),'chrome',wu=True,capv=True,parent=H)
    # visor: a wrap of smoked glass over an LED field, brass rim
    nu,nv=160,60; U=np.linspace(-1,1,nu)[:,None]*np.ones((1,nv)); V=np.ones((nu,1))*np.linspace(-1,1,nv)[None]
    hh=lambda u:.092*(1-np.abs(u)**4.5)**.42+.001
    mid=lambda u:.575+.012*np.abs(u)**2
    def vis(U,V,off):
        lo=1+.42*G(np.abs(U)-.50,.26)-.30*G(U,.17)  # aviator droop, nose notch
        t=mid(U)+V*hh(U)*np.where(V<0,lo,1.0+.12*G(np.abs(U)-.55,.4)); th=U*1.42; p=head_pt(th,t,False); nrm=np.stack([np.sin(th),-np.cos(th),0*th],-1)
        return p+nrm*(off+.006*np.clip(1-V**2,0,1)[...,None])
    vm=mat('visor',(.012,.005,.008),.05,0,Coat_Weight=1.,Coat_Roughness=.01); t_=vm.node_tree; im=t_.nodes.new('ShaderNodeTexImage'); im.image=bpy.data.images.load(A+'renders/visor.png',check_existing=False); im.extension='EXTEND'
    b=t_.nodes['Principled BSDF']; t_.links.new(im.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=visor_strength
    P=vis(U,V,.0125); o=grid('visor',P,vm,parent=H)
    l=o.data.uv_layers.new()
    for p in o.data.polygons:
        for li in p.loop_indices:
            vi=o.data.loops[li].vertex_index; q=P.reshape(-1,3)[vi]; u=(vi//nv)/(nu-1); tz=q[2]/HH+.5
            l.data[li].uv=(u,(tz-.575)/.21+.5)
    u=np.linspace(-1,1,140); top=vis(u[:,None],np.ones((140,1)),.0125)[:,0]; bot=vis(u[:,None],-np.ones((140,1)),.0125)[:,0]
    rim=np.vstack([top,bot[::-1]]); tube('rim',rim,.0042,'brass',True,parent=H); inner=rim*np.array([.985,.97,1]); tube('rim2',rim-np.array([0,.0,.0])+0,.0058,'chrome',True,parent=H,res=3).location=(0,.004,0)
    # brow bar and pencil moustache
    xm=np.linspace(-1.12,1.32,60); tm=.158+np.where(xm>0,.030,.010)*np.abs(xm)**2; q=head_pt(np.arcsin(np.clip(xm*.029/.072,-1,1))*.86,tm); q[:,1]-=.0004
    tube('smile',q,.0016,'rubber',radii=np.interp(np.linspace(0,1,60),[0,.15,.8,1],[.3,1,1.1,.3]),parent=H)
    for sx in(-1,1):
        a=np.linspace(.012,.42,40); v=(a-.012)/.408; tz=.232-.030*v**1.2+.016*np.clip((v-.7)/.3,0,1)**2+.010*max(sx,0)*v; pts=head_pt(sx*a,tz)+np.stack([.0016*np.sin(sx*a),-.0016*np.cos(a),0*a],-1)
        tube('tache',pts,.0027,'brass',radii=np.interp(v,[0,.08,.4,1],[.5,1.1,1.15,.15]),parent=H)
        # ear: a tuning dial
        ear=E_('ear',H); ear.location=(sx*.087,.016,.012); ear.rotation_euler=(0,sx*pi/2,0)
        lathe('dial',rnd([(0,.030),(.016,.030),(.018,.026),(.024,.026),(.024,.022),(.029,.020),(.033,.012),(.033,-.01)],.002),'brass',72,parent=ear,flute=lambda t,j:-.0012*(abs(math.sin(t*18))**6) if j>22 else 0)
        ring('dialn',.0208,.0268,.0016,'nP',parent=ear,n=60); sphere('dialc',.0075,(0,0,.031),'chrome',ear,(1,1,.5),24)
    # swept chrome hair: one poured pompadour, combed with grooves that swing to one side
    ns,nu=520,260; S=np.linspace(-1,1,ns)[:,None]*np.ones((1,nu)); U_=np.ones((ns,1))*np.linspace(0,1,nu)[None]
    path=np.array([(-.080,.056),(-.104,.066),(-.122,.094),(-.121,.128),(-.098,.158),(-.055,.176),(.0,.176),(.055,.158),(.098,.120),(.120,.070),(.122,.015),(.104,-.040),(.080,-.075)]); pp=spline(np.c_[path,np.zeros(len(path))],nu)[:,:2]
    a_=np.abs(S); yy=pp[None,:,0]*np.ones((ns,1)); zz=pp[None,:,1]*np.ones((ns,1))
    ang=S*1.50; half=np.interp(np.linspace(0,1,nu),[0,.12,.35,.7,1],[.080,.090,.099,.096,.050])[None]
    asym=1+.10*np.sin(S*1.6+.35)*np.sin(np.clip(U_*2.0,0,1)*pi)          # volume piled to one side
    X=half*np.sin(ang)*1.0; drop=(1-np.cos(ang)); cz=.030; cy=.012
    Y=cy+(yy-cy)*(1-.34*drop*np.clip(1-U_*1.6,0,1)-.10*drop); Z=cz+(zz-cz)*(1-.62*drop*np.clip((zz-cz)/.12,0,1))*asym
    ph=S*8.5+.75*np.sin(U_*3.0-.4)+.22*np.sin(U_*9+S*2); comb=np.abs(np.sin(ph*pi/1.0))**.55; fine=np.abs(np.sin(ph*pi*3))**.8
    amp=np.clip(U_/.05,0,1)*np.clip((1-U_)/.08,0,1); d=(.0068*comb+.0012*fine)*amp-.004
    Nn=np.stack([np.sin(ang)*.9,Y-cy,(Z-cz)],-1); Nn[...,1:]/=.12; Nn/=np.linalg.norm(Nn,axis=-1,keepdims=True); Q=np.stack([X,Y,Z],-1)+Nn*d[...,None]
    o=grid('hair',Q,'chromeclean',parent=H); so=o.modifiers.new('s','SOLIDIFY'); so.thickness=.006; so.offset=-1
    # one loose lock that never behaves
    for q,(x0,r_) in enumerate(((.012,.0042),(.022,.0030))):
        n_=60; p=spline([(x0,-.112,.150),(x0+.014,-.135,.135),(x0+.026,-.139,.108),(x0+.030,-.130,.086),(x0+.022,-.124,.076)],n_); tube('kiss',p,r_,'chromeclean',radii=np.interp(np.linspace(0,1,n_),[0,.4,1],[1.2,1,.25]),parent=H,res=6)
    # neck: turned chrome with brass bellows
    nk=[(.05,.50)]; 
    for i in range(7): z=.555+i*.0145; nk+=[(.052,z),(.0595,z+.003),(.0595,z+.0085),(.052,z+.0115)]
    lathe('neck',rnd(nk,.003,3),'brass',72,parent=root); lathe('neckc',[(.046,.5),(.046,.74)],'chrome',48,parent=root)
    # halo: the only clock in the room, and it has no hands
    h=E_('halo',root); h.location=(.0,.11,.985); h.rotation_euler=(math.radians(58),math.radians(-10),math.radians(6))
    R=.31; lathe('haloring',rnd([(R-.021,.006),(R-.021,-.006),(R-.009,-.009),(R-.007,-.003),(R+.007,-.003),(R+.009,-.009),(R+.021,-.006),(R+.021,.006),(R+.009,.009),(R+.007,.003),(R-.007,.003),(R-.009,.009),(R-.021,.006)],.002),'brass',200,parent=h)
    for z in(-.004,.004): ring('halon',R,z,.0045,'nP',parent=h)
    for i in range(12):
        a=2*pi*i/12; q=i%3==0; box('tick',(.052 if q else .036,.010 if q else .006,.024),((R)*cos(a),(R)*sin(a),0),'chrome' if q else 'brass',.0015,(0,0,a),h)
    # ---- torso
    Z=[-.12,0,.12,.25,.36,.43,.475,.505,.525,.545,.565]; Wt=[.142,.138,.160,.204,.244,.276,.292,.262,.165,.085,.062]; Dt=[.100,.098,.112,.130,.132,.120,.104,.090,.078,.064,.056]
    ex=2.5
    def tw(z): return interp(z,Z,Wt),interp(z,Z,Dt)
    def torso(th,z): 
        w,d=tw(z); s,c=np.sin(th),np.cos(th); return np.stack([w*np.sign(s)*np.abs(s)**(2/ex),-d*np.sign(c)*np.abs(c)**(2/ex),z],-1)
    TH=np.linspace(-pi,pi,200,endpoint=False)[:,None]*np.ones((1,120)); ZZ=np.ones((200,1))*np.linspace(-.12,.565,120)[None]; P=torso(TH,ZZ)
    fold=.0028*np.sin(ZZ*46+TH*3)*G(ZZ-.08,.12)*np.abs(np.sin(TH)); P[...,1]-=fold; grid('coat',P,'velvetjacket',wu=True,parent=root)
    def front(x,z,off):
        w,d=tw(z); q=np.clip(np.abs(x)/w,0,.995); return np.stack([x,-(d*(1-q**ex)**(1/ex)+off),z],-1)
    def ribbon(name,xa,xb,z0,z1,off,m,nx=30,nz=90,solid=.003,wave=0,xs=1):
        z=np.linspace(z0,z1,nz)[None]*np.ones((nx,1)); u=np.linspace(0,1,nx)[:,None]*np.ones((1,nz)); x=xa(z)+(xb(z)-xa(z))*u; o_=off+ (wave*np.abs(np.sin(x*pi/.013))**.6 if wave else 0)
        P=front(x*xs,z,o_); o=grid(name,P,m,parent=root)
        if solid: s=o.modifiers.new('s','SOLIDIFY'); s.thickness=solid; s.offset=0; bv=o.modifiers.new('b','BEVEL'); bv.width=solid*.4; bv.segments=2; bv.angle_limit=1
        return o
    op=lambda z:interp(z,[-.02,.03,.15,.30,.43,.52,.56],[.0005,.006,.030,.058,.074,.066,.05]) # shirt opening
    ribbon('shirt',lambda z:-op(z)-.006,lambda z:op(z)+.006,-.02,.555,.0035,'pearl',nx=110,wave=.0032,solid=0)
    ribbon('placket',lambda z:0*z-.010,lambda z:0*z+.010,.02,.55,.0095,'pearl',nx=8)
    for z in(.10,.19,.28,.37): 
        p=front(np.array(0.),np.array(z),.012); sphere('stud',.0062,tuple(p),'brass',root,(1,.6,1),24)
    lap=lambda z:interp(z,[-.0,.05,.15,.28,.375,.4149],[.010,.040,.092,.135,.163,.186])
    col=lambda z:interp(z,[.395,.44,.50,.555],[.128,.126,.104,.066])
    for sx in(-1,1):
        ribbon('lapel',op,lap,-.0,.4149,.0125,'satin',xs=sx,solid=.005)
        ribbon('collar',op,col,.397,.556,.0155,'satin',xs=sx,solid=.005)
        z=np.linspace(.0,.414,60); e=front(sx*(lap(z)-.004),z,.0165); tube('pipe',e,.0013,'brass',parent=root)
    # wing collar and bow
    for sx in(-1,1):
        q=np.zeros((24,8,3))
        for i in range(24):
            a=sx*(.10+i/23*2.9); 
            for j in range(8): r=.058-.003*j/7; q[i,j]=(r*1.05*sin(a),-r*cos(a)*1.02-.004,.548+.040*j/7)
        o=grid('band',q,'pearl',parent=root); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.003
        mesh('wing',[(sx*.004,-.0665,.578),(sx*.044,-.056,.578),(sx*.034,-.076,.551)],[(0,1,2)],'pearl',False,root).modifiers.new('s','SOLIDIFY').thickness=.003
        # bow loop: pinched pillow
        n1,n2=40,28; Q=np.zeros((n1,n2,3))
        for i in range(n1):
            u=i/(n1-1); h_=.010+.024*u**.7+.0025*sin(u*9); th_=.0085*(math.sin(min(1,u*1.05)*pi)**.5)+.0025
            for j in range(n2): a=2*pi*j/n2; Q[i,j]=(sx*(.004+.068*u-(.006*cos(a*2) if u>.95 else 0)),-.079-th_*cos(a)-.0022*sin(sin(a)*6)*(1-u)+.012*u*u,.541+h_*sin(a))
        grid('bow',Q,'absatin',wv=True,capv=True,parent=root)
    box('knot',(.020,.022,.024),(0,-.082,.541),'absatin',.006,parent=root)
    # pocket square and boutonniere star
    e_=E_('pin',root); pz=.352; e_.location=tuple(front(np.array(.112),np.array(pz),.0185)); e_.rotation_euler=(pi/2,0,math.radians(24)); plate('pin',[star(.019,.0065)],.004,.0012,'brass',parent=e_); sphere('pinc',.0036,(0,0,.003),'nA',e_,seg=16)
    for i,(dx,dz,w_) in enumerate(((-.022,.030,.022),(.0,.041,.024),(.022,.031,.020))):   # pocket square, three points
        x0,z0=.196,.262; tri=[(x0+dx-w_,z0),(x0+dx+w_,z0),(x0+dx*1.25,z0+dz)]; v=[tuple(front(np.array(x),np.array(z),.007+.002*i)) for x,z in tri]; o=mesh('sq',v,[(0,1,2)],'absatin',False,root); m_=o.modifiers.new('s','SOLIDIFY'); m_.thickness=.004
    q=[front(np.array(x),np.array(.262+(x-.196)*.12),.0075) for x in np.linspace(.156,.236,14)]; tube('welt',q,.0042,'satin',parent=root)
    # ---- arms
    def arm(sx,sh,el,wr,hrot,pose):
        p=spline([sh,(sh[0]*.55+el[0]*.45+sx*.022,sh[1]*.5+el[1]*.5,sh[2]*.5+el[2]*.5),el,tuple(np.array(el)*.45+np.array(wr)*.55),wr],70); u=np.linspace(0,1,70); R=np.interp(u,[0,.1,.5,.8,1],[.078,.072,.056,.046,.044]); R=R+.0030*np.sin(u*58+.8*np.sin(u*23))*G(u-.52,.15)+.0016*np.sin(u*90)*G(u-.95,.08)
        tube('sleeve',p,1,'velvetjacket',radii=R,parent=root,res=10)
        d=Vector(p[-1]-p[-4]).normalized(); 
        c=[p[-1]-np.array(d)*.02+np.array(d)*x for x in(0,.045)]; tube('cuff',c,.040,'pearl',parent=root,res=10); tube('wrist',[p[-1]+np.array(d)*x for x in(.0,.030,.034,.060)],1,'chrome',radii=[.024,.024,.028,.026],parent=root,res=8)
        ring_o=E_('cufr',root); ring_o.location=p[-1]+np.array(d)*.040; ring_o.rotation_euler=d.to_track_quat('Z','Y').to_euler(); ring('cr',.0285,0,.0032,'brass',parent=ring_o,n=50)
        he=E_('hand',root); he.location=p[-1]+np.array(d)*.056; he.rotation_euler=hrot if hrot else (d.to_track_quat('Y','Z').to_euler()); he.scale=(1.12,)*3; hand(he,sx,pose); return he
    def hand(he,sx,pose):
        """local: fingers +Y, back of hand +Z, thumb toward -sx*X"""
        o=box('palm',(.074,.078,.026),(0,.040,0),'chrome',.012,parent=he,seg=5); box('plate',(.050,.046,.006),(0,.040,.0135),'brass',.0028,parent=he)
        box('inlay',(.030,.004,.004),(0,.040,.0170),'nP',.0015,parent=he)
        ln=[(.040,.027,.021),(.045,.031,.023),(.042,.029,.022),(.033,.022,.019)]
        for f in range(4):
            x=(-sx)*(.028-.0187*f); y=.077-(.006 if f==3 else 0)+(.003 if f==1 else 0); curl,spread=pose['f'][f]; pos=Vector((x,y,0)); ang=0; pts=[pos.copy()]
            for s_ in range(3):
                ang+=curl[s_]; dv=Vector((math.sin(spread*(-sx)),cos(ang)*cos(spread),-sin(ang))); q=pos+dv*ln[f][s_]*1.05
                r=[.0092,.0085,.0077][s_]; g=dv*.0035
                tube('ph',[pos+g*.4,pos+g*1.4,q-g*1.4,q-g*.4] if s_<2 else [pos+g*.4,pos+g*1.4,q-g*2,q],r,'chromeclean',radii=[.78,1,.93,.72] if s_<2 else [.78,1,.95,.55],parent=he,res=6)
                sphere('jt',r*.86,tuple(pos),'brass',he,seg=20); pos=q
            he[f'tip{f}']=tuple(pos)
        pos=Vector((-sx*.034,.018,-.004)); 
        for s_,(L_,r,dv) in enumerate(pose['t']):
            dv=Vector((-sx*dv[0],dv[1],dv[2])).normalized(); q=pos+dv*L_; g=dv*.004; tube('th',[pos+g*.4,pos+g*1.4,q-g*1.4,q-g*.3],r,'chromeclean',radii=[.78,1,.95,.62],parent=he,res=6); sphere('jt',r*.86,tuple(pos),'brass',he,seg=20); pos=q
    rest={'f':[((.30,.32,.22),.10),((.26,.34,.25),.02),((.30,.36,.25),-.05),((.36,.38,.28),-.14)],'t':[(.036,.0105,(.75,.62,-.25)),(.030,.0095,(.35,.9,-.35)),(.024,.0085,(.05,1,-.42))]}
    hold={'f':[((.55,.95,.55),.02),((.50,.55,.25),.0),((1.0,1.1,.7),-.02),((1.15,1.15,.8),-.05)],'t':[(.036,.0105,(.6,.65,-.60)),(.030,.0095,(.05,.8,-.62)),(.026,.0085,(-.35,.8,-.42))]}
    # viewer's right: resting on the rail ; viewer's left: presenting the card
    arm(1,(.236,.004,.414),(.385,-.09,.135),(.265,-.335,.062),(math.radians(-6),0,math.radians(188)),rest)
    if raise_arm:
        he=arm(-1,(-.236,.004,.414),(-.385,-.085,.170),(-.330,-.265,.385),(math.radians(68),math.radians(-4),math.radians(150)),hold)
        bpy.context.view_layer.update(); return H,he
    arm(-1,(-.236,.004,.414),(-.375,-.10,.135),(-.265,-.335,.062),(math.radians(-6),0,math.radians(172)),rest); return H,None
def mystery_card(parent,cat='film',w=.115,h=.165):
    """a lacquer slab in a brass edge with the category sign cut in neon"""
    neon={'film':'nP','product':'nA','pop':'nO'}[cat]; r=.012
    plate('cb',[rrect(w,h,r),rrect(w-.009,h-.009,r-.004)[::-1]],.0065,.0012,'brass',parent=parent); plate('cf',[rrect(w-.008,h-.008,r-.004)],.0035,.0004,'lacquer',parent=parent)
    for s,off,m in((1,.013,neon),(1,.019,'brass')): 
        l=rrect(w-off*1.5,h-off*1.5,.008); tube('cl',[(x,y,.0022) for x,y in l],.0011 if m=='brass' else .0013,m,True,parent=parent)
    z=.003; R=.030
    if cat=='film':
        ring('i',R,z,.0021,neon,parent=parent,n=70)
        for i in range(5): a=pi/2+i*2*pi/5; ring('i',.0072,z,.0014,neon,parent=parent,n=30,c=(R*.58*cos(a),R*.58*sin(a)))
        ring('i',.003,z,.0014,neon,parent=parent,n=20)
    elif cat=='product':
        hx=[(R*1.08*cos(pi/6+i*pi/3),R*1.08*sin(pi/6+i*pi/3),z) for i in range(6)]; tube('i',hx,.0021,neon,True,parent=parent)
        for i in(0,2,4): tube('i',[(0,0,z),hx[i]],.0016,neon,parent=parent)
    else:
        s=[(x,y,z) for x,y in star(R*1.2,R*.46,4)]; tube('i',s,.0021,neon,True,parent=parent); ring('i',.005,z,.0015,neon,parent=parent,n=24)
    return parent
