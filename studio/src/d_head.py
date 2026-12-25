"""Sterling's head. Local space: metres, face toward -y, +x is the viewer's right, chin about z=-.135, crown about +.135.
The acting is all here: a mouth cut (upper and lower lip lines), a lacquer moustache that rides on it, and two brow blades."""
from lib import *
from d_sdf import *
def cr(pts,n=60):
    """smooth curve through control points, evenly walked"""
    return spline(pts,n)
# mouth: (x, upper lip z, lower lip z) from the viewer's left corner to the right corner. brow: per side (inner, middle, outer) lift in mm
FACES={
 'smirk':dict(m=[(-.027,-.0770,-.0780),(-.015,-.0765,-.0822),(.004,-.0755,-.0838),(.021,-.0700,-.0790),(.035,-.0595,-.0665),(.045,-.0465,-.0475)],bl=(0,0,-1),br=(3,9,4),cheek=(0,1),teeth=0),
 'invite':dict(m=[(-.040,-.0610,-.0620),(-.028,-.0680,-.0790),(-.010,-.0715,-.0885),(.010,-.0710,-.0890),(.029,-.0655,-.0790),(.043,-.0560,-.0570)],bl=(4,7,2),br=(5,9,3),cheek=(1,1),teeth=1),
 'sly':dict(m=[(-.043,-.0470,-.0480),(-.033,-.0600,-.0690),(-.017,-.0690,-.0830),(.002,-.0745,-.0850),(.017,-.0760,-.0820),(.028,-.0765,-.0775)],bl=(3,10,4),br=(-1,0,-1),cheek=(1,0),teeth=1),
 'tune':dict(m=[(-.018,-.0745,-.0755),(-.009,-.0735,-.0800),(.003,-.0730,-.0820),(.015,-.0705,-.0795),(.027,-.0640,-.0700),(.036,-.0550,-.0560)],bl=(-3,2,2),br=(-3,3,3),cheek=(0,1),teeth=0),
 'doubt':dict(m=[(-.035,-.0830,-.0840),(-.024,-.0770,-.0825),(-.008,-.0735,-.0800),(.008,-.0735,-.0795),(.021,-.0750,-.0805),(.031,-.0715,-.0725)],bl=(-3,-1,-1),br=(4,13,6),cheek=(0,0),teeth=0),
 'knowing':dict(m=[(-.045,-.0450,-.0460),(-.034,-.0590,-.0700),(-.017,-.0685,-.0860),(.004,-.0725,-.0890),(.021,-.0710,-.0840),(.034,-.0660,-.0670)],bl=(5,12,6),br=(3,6,1),cheek=(1,1),teeth=1),
 'grin':dict(m=[(-.049,-.0440,-.0450),(-.037,-.0560,-.0780),(-.014,-.0630,-.0985),(.014,-.0630,-.0985),(.037,-.0560,-.0780),(.049,-.0440,-.0450)],bl=(7,12,5),br=(7,12,5),cheek=(1,1),teeth=1),
 'sorry':dict(m=[(-.034,-.0800,-.0810),(-.022,-.0745,-.0795),(-.004,-.0725,-.0785),(.014,-.0715,-.0780),(.030,-.0650,-.0705),(.041,-.0560,-.0570)],bl=(11,5,-5),br=(12,7,-3),cheek=(0,1),teeth=0),
}
def surface_curve(C,pts,off=0,n=60):
    p=cr([(x,0,z) for x,z in pts],n); y=C.front(p[:,0],p[:,2]); p[:,1]=y+off; return p
def poly2(px,pz,X,Z):
    """signed distance to a closed outline in the x,z plane"""
    d=np.full(np.broadcast(X,Z).shape,1e9,F); s=np.ones_like(d); n=len(px)
    for i in range(n):
        j=(i-1)%n; ex,ez=px[j]-px[i],pz[j]-pz[i]; wx,wz=X-px[i],Z-pz[i]; t=np.clip((wx*ex+wz*ez)/(ex*ex+ez*ez+1e-12),0,1); d=np.minimum(d,(wx-ex*t)**2+(wz-ez*t)**2)
        a,b,c=Z>=pz[i],Z<pz[j],ex*wz>ez*wx; s=np.where((a&b&c)|(~a&~b&~c),-s,s)
    return s*np.sqrt(d)
def sculpt_head(face,h):
    f=FACES[face]; C=Clay((-.105,-.150,-.150),(.105,.130,.150),h)
    C.ell((0,.016,.040),(.083,.104,.098),0)                                   # cranium
    C.ell((0,-.012,-.030),(.0655,.082,.082),.03)                               # the face
    for s in(-1,1):
        C.chain(cr([(s*.0500,.012,-.040),(s*.0490,-.010,-.076),(s*.0350,-.046,-.099),(s*.013,-.070,-.1125)],24),.0195,.022,inner=.004)   # jaw, square enough to trust
        C.ell((s*.050,-.057,-.012),(.026,.025,.014),.024)                     # cheekbone
        ck=f['cheek'][(s+1)//2]
        if ck: C.ell((s*.046,-.066,-.036+.004*ck),(.017,.014,.013),.020)      # the cheek the smile pushes up
    C.ell((0,-.0815,-.115),(.0265,.0200,.0180),.014)                              # chin
    C.ell((0,-.079,-.062),(.036,.020,.024),.022); C.ell((0,-.0710,-.0935),(.018,.0180,.014),.012)                              # muzzle
    C.chain([(0,-.086,.040),(0,-.095,.010),(0,-.1125,-.029)],[.0100,.0098,.0112],.010); C.ell((0,-.1085,-.0335),(.0175,.0135,.0088),.008)   # nose, clean as a hood ornament
    base=C.d.copy()
    q=cr(f['m'],70); up=q[:,[0,1]]; lo=q[:,[0,2]]; t=np.linspace(0,1,70); env=np.sin(pi*np.clip(t*.94+.03,0,1))**.55
    U=np.c_[up[:,0],C.front(up[:,0],up[:,1]+.005),up[:,1]+.0050]; L=np.c_[lo[:,0],C.front(lo[:,0],lo[:,1]-.0062),lo[:,1]-.0062]
    C.chain(U+np.array([0,.0046,0]),.0052*env+.001,.012); C.chain(L+np.array([0,.0036,0]),.0082*env**1.5+.001,.014)   # lips
    for s,e in((-1,0),(1,-1)):                                                  # dimples hook round the corners of the mouth
        c=up[e]; k=f['cheek'][(s+1)//2]
        if k: d=[(c[0]+s*.0025,c[1]+.0085),(c[0]+s*.0065,c[1]+.0015),(c[0]+s*.0050,c[1]-.0075)]; p=surface_curve(C,d,-.0008,16); C.chain(p,np.interp(np.linspace(0,1,16),[0,.5,1],[.0012,.0030,.0012]),.004,'-')
    lipped=C.d.copy()
    X,Z=C.ax[0][:,None],C.ax[2][None,:]; cut=poly2(np.r_[up[:,0],lo[::-1,0]],np.r_[up[:,1],lo[::-1,1]],X,Z)[:,None,:]
    front=(C.ax[1]<-.03)[None,:,None]; C.d=np.where(front,smax(C.d,-np.maximum(cut,-(lipped+.014)),.0022),C.d).astype(F)
    v,fc,n=C.skin(.7); inside=C.at(v,lipped)<-.0024; dark=inside[fc].sum(1)>=2
    # where things sit on the finished face
    G_=Clay(C.lo,C.lo+C.h*(C.n-1),C.h); G_.d=lipped; ml=[]
    zu=lambda x:np.interp(x,up[:,0],up[:,1]); c0=(up[0,1]+up[-1,1])/2
    for s in(-1,1):
        rise=f.get('tl',0) if s<0 else f.get('tr',0); g=lambda x:.55*(zu(np.clip(x,up[0,0],up[-1,0]))-zu(.0))
        xs=np.array([.0030,.012,.024,.036,.0475]); zs=np.array([-.0510,-.0540,-.0560,-.0535,-.0470]); pts=[(s*x,z+g(s*x)*x/.036+rise*.001*(x/.0475)**2) for x,z in zip(xs,zs)]
        ml.append(surface_curve(G_,pts,-.0008,40))
    tz=None
    if f['teeth']:
        tz=[]
        w=.0094; x0,x1=up[0,0],up[-1,0]; n_=int((x1-x0)/w)+1; mid=(0+(x0+x1)/2)/2
        for i in range(-n_,n_+1):
            x=(i+.5)*w; 
            if x0+.002<x<x1-.002: z=np.interp(x,up[:,0],up[:,1]); tz.append((x,float(G_.front(x,z)),z))
        tz=np.array(tz)
    return [v,fc,n,dark.astype(np.int32),np.array(ml),tz if tz is not None else np.zeros((0,3))]
def sculpt_tache(ml,h):
    lo=ml.reshape(-1,3).min(0)-.014; hi=ml.reshape(-1,3).max(0)+.014; C=Clay(lo,hi,h)
    for p in ml: C.chain(p,np.interp(np.linspace(0,1,len(p)),[0,.10,.35,.7,1],[.0030,.0052,.0060,.0040,.0008]),.0005)
    return C.skin(.7)
def sculpt_hair(h):
    """a pompadour poured in one go: a rolled quiff that overhangs the brow, combed up and across from a parting, sides slicked back"""
    C=Clay((-.125,-.165,-.040),(.150,.150,.250),h); rad=math.radians
    # skull cap, only where hair grows
    x,y,z=C.ax[0][:,None,None],C.ax[1][None,:,None],C.ax[2][None,None,:]; C.ell((0,.018,.044),(.0855,.106,.098),0); C.d=smax(C.d,(.098-np.clip((y+.056)*1.9,0,.14)-z).astype(F),.006)
    c=np.array((.006,-.036,.124)); R=lambda al:np.array((.090,.090,.066*(1+.20*sin(al*1.3+.25))))
    def on(al,be,out=0): r=R(al)+out; return c+np.array((r[0]*sin(al),-r[1]*cos(al)*cos(be),r[2]*(cos(al)**.6 if cos(al)>0 else 0)*sin(be)+.004*sin(al)))
    C.ell(c+np.array((0,.004,.0)),(.080,.080,.056),.012)
    n=8
    for i in range(n):
        u=i/(n-1)*2-1; a0=rad(-62+112*(i/(n-1))); pts=[]; B=np.radians(np.linspace(-26,168,26))
        for j,be in enumerate(B): t=j/25; al=a0*(1-.30*t*t)+rad(30)*sin(min(1,t*1.5)*pi/2)*(1-.35*abs(u)); al=min(al,rad(80)); pts.append(on(al,be,-.006))
        C.chain(pts,np.interp(np.linspace(0,1,26),[0,.12,.45,.8,1],[.0085,.0140,.0185,.0165,.010]),.0035)
    # the end of the wave rolls over at the viewer's right, and one lock never behaves
    q=cr([(.052,-.094,.172),(.080,-.078,.190),(.107,-.062,.186),(.119,-.056,.165),(.109,-.060,.149),(.097,-.066,.155)],40); C.chain(q,np.interp(np.linspace(0,1,40),[0,.35,.75,1],[.013,.0135,.0085,.0022]),.006)
    for s in(-1,1):
        for j in range(5):
            e0=rad(40-13*j); p=[]
            for k in range(20):
                t=k/19; az=rad(52+118*t); el=e0*(1-.45*t)+rad(5)*sin(t*pi); p.append((s*.0835*cos(el)*sin(az),.016-.104*cos(el)*cos(az),.040+.098*sin(el)))
            C.chain(p,np.interp(np.linspace(0,1,20),[0,.15,.6,1],[.0035,.0085,.0105,.008]),.0035)
        C.chain([(s*.0800,-.036,.070),(s*.0815,-.032,.034),(s*.0790,-.032,.000)],[.0070,.0070,.0020],.004)    # sideburn, cut to a point
    return C.skin(.8)
def visor_xyz(U,V,off=0):
    """U,V in -1..1 over the glass; an aviator sheet wrapped round the face"""
    zt=.0545-.004*np.abs(U)**2.2-.0035*G(U,.16); zb=-.0225+.0305*G(U,.17)+.006*G(np.abs(U)-1,.30)
    e=(1-np.abs(U)**7)**.5; zm=(zt+zb)/2; hh=(zt-zb)/2; zm=zm*e+(.018)*(1-e)
    z=zm+V*hh*e; th=U*1.34; s,c=np.sin(th),np.cos(th); q=2/2.45
    x=(.0925+off)*np.sign(s)*np.abs(s)**q; y=.000-(.1085+off)*np.abs(c)**q*np.sign(c)-.0045*(1-V**2)*e
    return np.stack([x,y,z],-1)
G=lambda x,s:np.exp(-(x/s)**2)
def brow_pts(side,lift):
    xs=np.array([.0125,.026,.042,.058,.0715]); z=np.array([.0675,.0735,.0760,.0720,.0625])+np.interp(np.arange(5),[0,2,4],lift)*.001
    p=cr([(side*x,0,q) for x,q in zip(xs,z)],40); a=np.abs(p[:,0]); th=np.arcsin(np.clip((a/.0905)**(2.45/2),0,1)); p[:,1]=-(.1065)*np.cos(th)**(2/2.45)-.001; return p
def build_head(H,face='smirk',h=.0014,visor_strength=0,visor_image=None):
    f=FACES[face]; v,fc,n,dark,ml,tz=cached(('head10',f,h),lambda:sculpt_head(face,h))
    solid('skull',(v,fc,n),[M['face'],M['mouth']],H,dark)
    solid('tache',cached(('tache5',f,h),lambda:sculpt_tache(ml,h*.45)),[M['ink']],H)
    solid('hair',cached(('hair7',h),lambda:sculpt_hair(h)),[M['hair']],H)
    for i,(x,y,z) in enumerate(tz):                                             # real teeth, set behind the lip
        o=box('tooth',(.00935,.007,.0150),(x,y+.0072,z-.0034+.0008*(abs(x)>.012)),'tooth',.0017,(0,x*2.2,x*7),H,4)
    # visor: black glass, no picture; the game lays its own light on it
    nu,nv=160,60; U=np.linspace(-1,1,nu)[:,None]*np.ones((1,nv)); V=np.ones((nu,1))*np.linspace(-1,1,nv)[None]; P=visor_xyz(U,V)
    if visor_strength and visor_image:
        t=M['visor'].node_tree; im=t.nodes.new('ShaderNodeTexImage'); im.image=bpy.data.images.load(visor_image,check_existing=False); im.extension='EXTEND'; b=t.nodes['Principled BSDF']; t.links.new(im.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=visor_strength
    o=grid('visor',P,'visor',parent=H,uv=True); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.004; s.offset=-1
    u=np.linspace(-1,1,160); e=visor_xyz(np.r_[u,u[::-1]],np.r_[np.ones(160),-np.ones(160)]); e=e[np.r_[True,np.linalg.norm(np.diff(e,axis=0),axis=1)>1e-6]]
    tube('rim',e,.0044,'brass',True,parent=H,res=6)
    for s,l in((-1,f['bl']),(1,f['br'])):
        p=brow_pts(s,l); C=Clay(p.min(0)-.014,p.max(0)+.014,h*.5); C.chain(p,np.interp(np.linspace(0,1,40),[0,.08,.4,.8,1],[.0044,.0072,.0070,.0046,.0014]),.001); solid('brow',C.skin(.7),[M['ink']],H)
        ear=link(bpy.data.objects.new('ear',None)); ear.parent=H; ear.location=(s*.082,.014,.006); ear.rotation_euler=(0,s*pi/2,0)
        lathe('dial',rnd([(0,.034),(.018,.034),(.020,.030),(.027,.030),(.027,.025),(.033,.023),(.037,.014),(.037,-.02)],.002),'brass',72,parent=ear,flute=lambda t,j:-.0013*(abs(math.sin(t*18))**6) if j>22 else 0)
        ring('dialn',.0232,.0308,.0016,'halo',parent=ear,n=60); sphere('dialc',.0085,(0,0,.035),'chromeclean',ear,(1,1,.5),24)
    return H
