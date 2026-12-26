"""Sterling's head. Local space: metres, face toward -y, +x is the viewer's right, chin about z=-.135, crown about +.135.
The acting is all here: a mouth cut (upper and lower lip lines), a lacquer moustache that rides on it, and two brow blades."""
from lib import *
from d_sdf import *
def cr(pts,n=60):
    """smooth curve through control points, evenly walked"""
    return spline(pts,n)
# mouth: a closed line of lip points (x,z) from the viewer's left corner to the right, with how far it parts; or, for a laugh, (x, upper lip z, lower lip z).
# brow: per side (inner, middle, outer) lift in mm. cheek: which side the smile pushes up. He never shows teeth.
def shut(pts,g=.0030): return [(x,z+g*w*.35,z-g*w*.65) for (x,z),w in zip(pts,(0,.75,1,1.05,.9,0) if pts[-1][1]>pts[0][1] else (0,.9,1.05,1,.75,0))]
FACES={
 'smirk':dict(m=shut([(-.029,-.0790),(-.015,-.0782),(.003,-.0768),(.020,-.0715),(.035,-.0600),(.0465,-.0455)]),bl=(0,1,0),br=(4,9,5),cheek=(0,1)),
 'invite':dict(m=shut([(-.040,-.0655),(-.025,-.0735),(-.005,-.0765),(.018,-.0730),(.035,-.0620),(.0475,-.0475)]),bl=(5,7,3),br=(6,9,4),cheek=(.6,1)),
 'sly':dict(m=shut([(-.0465,-.0455),(-.035,-.0600),(-.020,-.0715),(-.003,-.0768),(.015,-.0782),(.029,-.0790)]),bl=(4,10,5),br=(0,1,0),cheek=(1,0)),
 'tune':dict(m=shut([(-.022,-.0775),(-.011,-.0768),(.003,-.0758),(.017,-.0722),(.029,-.0640),(.0385,-.0530)]),bl=(-1,3,2),br=(-1,4,3),cheek=(0,1)),
 'doubt':dict(m=shut([(-.034,-.0850),(-.022,-.0795),(-.007,-.0762),(.009,-.0752),(.023,-.0725),(.036,-.0635)]),bl=(-1,0,0),br=(5,13,7),cheek=(0,0)),
 'knowing':dict(m=shut([(-.0490,-.0430),(-.037,-.0585),(-.021,-.0708),(-.002,-.0765),(.017,-.0768),(.032,-.0735)]),bl=(5,12,6),br=(4,6,2),cheek=(1,.4)),
 'laugh':dict(m=[(-.0385,-.0560,-.0570),(-.028,-.0620,-.0745),(-.009,-.0655,-.0870),(.014,-.0635,-.0880),(.034,-.0550,-.0735),(.0465,-.0425,-.0435)],bl=(7,11,5),br=(7,12,6),cheek=(1,1),open=1),
 'sorry':dict(m=shut([(-.034,-.0810),(-.021,-.0775),(-.005,-.0762),(.012,-.0755),(.028,-.0700),(.041,-.0585)]),bl=(11,6,-3),br=(12,8,-1),cheek=(0,.8)),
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
    f=FACES[face]; C=Clay((-.110,-.150,-.150),(.110,.130,.150),h)
    C.ell((0,.016,.040),(.083,.104,.098),0)                                   # cranium
    C.ell((0,-.010,-.030),(.0725,.086,.084),.036)                             # the face, one long full curve like a car bonnet
    for s in(-1,1):
        C.chain(cr([(s*.0535,.014,-.036),(s*.0525,-.010,-.070),(s*.0380,-.044,-.0965),(s*.013,-.068,-.1110)],24),.0205,.034,inner=.004)   # jaw
        C.ell((s*.041,-.053,-.036),(.033,.034,.040),.044)                     # cheeks: full, no hollows
        ck=f['cheek'][(s+1)//2]
        if ck: C.ell((s*.047,-.066,-.033+.004*ck),(.018*ck**.4,.0135,.013),.026)   # the cheek the smile pushes up
    C.ell((0,-.0770,-.108),(.0290,.0205,.0230),.026)                          # chin
    C.ell((0,-.0770,-.070),(.040,.021,.036),.026)                             # muzzle runs into the chin without a step
    C.chain([(0,-.086,.040),(0,-.095,.010),(0,-.1125,-.029)],[.0100,.0098,.0112],.010); C.ell((0,-.1085,-.0335),(.0175,.0135,.0088),.010)   # nose, clean as a hood ornament
    q=cr(f['m'],70); up=q[:,[0,1]]; lo=q[:,[0,2]]; t=np.linspace(0,1,70); env=np.sin(pi*np.clip(t*.94+.03,0,1))**.6; mx=(up[0,0]+up[-1,0])*.42; bow=np.exp(-((np.abs(up[:,0]-mx)-.0085)/.0065)**2)
    U=np.c_[up[:,0],C.front(up[:,0],up[:,1]+.0040),up[:,1]+.0040+.0014*bow]; L=np.c_[lo[:,0],C.front(lo[:,0],lo[:,1]-.0066),lo[:,1]-.0066]
    C.chain(U+np.array([0,.0026,0]),.0056*env+.0010,.0050); C.chain(L+np.array([0,.0032,0]),.0086*env**1.3+.0010,.0070)   # sculpted lips, the lower one fuller
    crease=[]
    for s,e in((-1,0),(1,-1)):                                                  # one soft dimple at a raised corner
        c=up[e]; k=f['cheek'][(s+1)//2]
        if k>=.8: d=[(c[0]+s*.0040,c[1]+.0085),(c[0]+s*.0085,c[1]+.0010),(c[0]+s*.0070,c[1]-.0090)]; p=surface_curve(C,d,-.0004,16); C.chain(p,np.interp(np.linspace(0,1,16),[0,.5,1],[.0010,.0030,.0010]),.0060,'-'); crease.append(p)
    lipped=C.d.copy()
    X,Z=C.ax[0][:,None],C.ax[2][None,:]; cut=poly2(np.r_[up[:,0],lo[::-1,0]],np.r_[up[:,1],lo[::-1,1]],X,Z)[:,None,:]
    front=(C.ax[1]<-.03)[None,:,None]; C.d=np.where(front,smax(C.d,-np.maximum(cut,-(lipped+(.014 if f.get('open') else .0045))),.0026),C.d).astype(F)
    v,fc,n=C.skin(.7); inside=C.at(v,lipped)<-.0022; dark=inside[fc].sum(1)>=2
    # where things sit on the finished face
    G_=Clay(C.lo,C.lo+C.h*(C.n-1),C.h); G_.d=lipped; ml=[]; zu=lambda x:np.interp(x,up[:,0],up[:,1])
    for s in(-1,1):
        g=lambda x:.55*(zu(np.clip(x,up[0,0],up[-1,0]))-zu(.0))
        xs=np.array([.0030,.012,.024,.036,.0475]); zs=np.array([-.0528,-.0560,-.0580,-.0552,-.0476]); ml.append(surface_curve(G_,[(s*x,z+g(s*x)*x/.036) for x,z in zip(xs,zs)],-.0008,40))
    # paint, judged from the front: neutral satin chrome lips, a black line where they meet, and a soft shade round the mouth, deepest where the moustache would throw it. Nothing between moustache and chin may outshine the cheeks, or it reads as teeth on a phone
    S=lambda D,a,b:(lambda e:e*e*(3-2*e))(np.clip((b-D)/(b-a),0,1)); fr=v[:,1]<-.03; P=v[:,[0,2]]
    seg=lambda A,rad:np.min(np.stack([np.hypot(P[:,0]-q[0],P[:,1]-q[-1])-w for q,w in zip(A,np.broadcast_to(rad,len(A)))]),0)
    inx=(P[:,0]>up[0,0])&(P[:,0]<up[-1,0]); zu_=np.interp(P[:,0],up[:,0],up[:,1]); zl_=np.interp(P[:,0],lo[:,0],lo[:,1]); gap=inx&(P[:,1]<zu_+.0006)&(P[:,1]>zl_-.0006)
    lip=S(np.minimum(seg(U,.0056*env),seg(L,.0084*env**1.3)),-.0008,.0010); lip=np.where(gap,1,lip); mid=np.c_[up[:,0],(up[:,1]+lo[:,1])/2]; line=np.maximum(S(seg(mid,.0011*env+.0004),-.0002,.0010),gap)
    for p in crease: line=np.maximum(line,.75*S(seg(p,np.interp(np.linspace(0,1,16),[0,.5,1],[.0002,.0012,.0002])),-.0004,.0018))
    under=np.concatenate(ml); under=under[np.argsort(under[:,0])]; tuck=np.maximum(np.maximum(P[:,1]-np.interp(P[:,0],under[:,0],under[:,2]),zu_-.004-P[:,1]),np.abs(P[:,0])-.040); lip=np.maximum(lip,.85*S(tuck,-.001,.004)); chin=(np.hypot(P[:,0]/.036,(P[:,1]+.100)/.022)-1)*.022; shade=np.maximum(S(np.minimum(np.minimum(seg(U,.0095),seg(L,.0120)),tuck),-.002,.010),.9*S(chin,-.006,.018)); paint=np.stack([lip,line,shade],-1)*fr[:,None]
    return [v,fc,n,dark.astype(np.int32),np.array(ml),paint.astype(np.float32)]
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
    xs=np.array([.0125,.026,.042,.058,.0715]); z=np.array([.0700,.0745,.0755,.0715,.0625])+np.interp(np.arange(5),[0,2,4],lift)*.001
    p=cr([(side*x,0,q) for x,q in zip(xs,z)],40); a=np.abs(p[:,0]); th=np.arcsin(np.clip((a/.0905)**(2.45/2),0,1)); p[:,1]=-(.1065)*np.cos(th)**(2/2.45)-.001; return p
def build_head(H,face='smirk',h=.0014,visor_strength=0,visor_image=None):
    f=FACES[face]; v,fc,n,dark,ml,paint=cached(('head32',f,h),lambda:sculpt_head(face,h))
    o=solid('skull',(v,fc,n),[M['face'],M['mouth']],H,dark); o.data.attributes.new('paint','FLOAT_VECTOR','POINT').data.foreach_set('vector',np.asarray(paint,np.float32).ravel())
    solid('tache',cached(('tache8',f,h),lambda:sculpt_tache(ml,h*.45)),[M['ink']],H)
    solid('hair',cached(('hair7',h),lambda:sculpt_hair(h)),[M['hair']],H)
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
