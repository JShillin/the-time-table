"""Sterling below the neck: a plum velvet dinner jacket with real drape. The sleeves are cut longer than the arm and dropped onto it with a cloth solve, so elbows fold and cuffs break.
Everything passes through a Stance, which leans, twists and shrugs the whole upper body as one piece."""
from d_head import *
from d_hand import *
def interp(t,xs,ys):
    xs=np.array(xs,float); ys=np.array(ys,float); m=np.gradient(ys,xs); i=np.clip(np.searchsorted(xs,t)-1,0,len(xs)-2); h=xs[i+1]-xs[i]; u=(t-xs[i])/h
    return (2*u**3-3*u**2+1)*ys[i]+(u**3-2*u**2+u)*h*m[i]+(-2*u**3+3*u**2)*ys[i+1]+(u**3-u**2)*h*m[i+1]
step=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
class Stance:
    """pitch leans toward the viewer, roll tips to the viewer's right, yaw turns the chest to the viewer's right (degrees); lift and fwd are (viewer's left, viewer's right) shoulders in metres"""
    def __init__(s,pitch=0,roll=0,yaw=0,lift=(0,0),fwd=(0,0)): s.pitch,s.roll,s.yaw,s.lift,s.fwd=pitch,roll,yaw,lift,fwd
    def key(s): return (s.pitch,s.roll,s.yaw,s.lift,s.fwd)
    def rot(s,t): return Matrix.Rotation(D(s.yaw)*t,3,'Z')@Matrix.Rotation(D(s.roll)*t,3,'Y')@Matrix.Rotation(D(s.pitch)*t,3,'X')
    def __call__(s,P):
        P=np.array(P,float); sh=P.shape; q=P.reshape(-1,3).copy(); x,z=q[:,0].copy(),q[:,2].copy(); hi=step(z,.20,.45)
        for i,sg in enumerate((-1,1)): w=step(sg*x,.07,.25)*hi; q[:,2]+=s.lift[i]*w; q[:,1]-=s.fwd[i]*w
        t=np.clip(z/.50,0,1.0)**1.25; piv=np.array((0,0,-.06)); q-=piv; a,b,c=D(s.pitch)*t,D(s.roll)*t,D(s.yaw)*t
        y_,z_=q[:,1]*np.cos(a)-q[:,2]*np.sin(a),q[:,1]*np.sin(a)+q[:,2]*np.cos(a); q[:,1],q[:,2]=y_,z_
        x_,z_=q[:,0]*np.cos(b)+q[:,2]*np.sin(b),-q[:,0]*np.sin(b)+q[:,2]*np.cos(b); q[:,0],q[:,2]=x_,z_
        x_,y_=q[:,0]*np.cos(c)-q[:,1]*np.sin(c),q[:,0]*np.sin(c)+q[:,1]*np.cos(c); q[:,0],q[:,1]=x_,y_
        return (q+piv).reshape(sh)
# ---------- jacket front
Zs=[-.12,0,.12,.25,.36,.42,.455,.482,.508,.535,.56,.585]; Wt=[.150,.140,.158,.204,.246,.270,.279,.262,.205,.135,.088,.068]; Dt=[.100,.098,.114,.134,.136,.126,.116,.104,.092,.080,.068,.060]; EX=2.45
def tw(z): return interp(z,Zs,Wt),interp(z,Zs,Dt)
def ridge(a,b,line,w,h,ta=0,tb=1):
    """one soft fold: a lies along it, b across it"""
    m=step(a,ta,ta+.25*(tb-ta))*(1-step(a,ta+.6*(tb-ta),tb)); return h*m*np.exp(-((b-line)/w)**2)
def coat_folds(th,z):
    a=np.abs(th); r=.0030*np.sin(z*46+th*3)*np.exp(-((z-.08)/.12)**2)*np.abs(np.sin(th))
    for k,(z0,sl,h) in enumerate(((.035,.10,.0052),(.075,.17,.0046),(.125,.25,.0036),(.0,-.02,.0042))): r=r+ridge(a,z,z0+sl*(a-.2),.012+.003*k,h,.25,1.75)-ridge(a,z,z0+sl*(a-.2)+.024,.010,h*.7,.25,1.6)   # drag lines from the button
    for k,(z0,sl,h) in enumerate(((.36,-.16,.0045),(.325,-.20,.0040),(.29,-.22,.0030))): r=r+ridge(a,z,z0+sl*(1.45-a)*-1,.010,h,.85,1.75)                       # under the arm
    return r
def torso(th,z,off=0):
    w,d=tw(z); s,c=np.sin(th),np.cos(th); f=coat_folds(th,z)+off; return np.stack([(w+f)*np.sign(s)*np.abs(s)**(2/EX),-(d+f)*np.sign(c)*np.abs(c)**(2/EX),z],-1)
def front(x,z,off):
    w,d=tw(z); q=np.clip(np.abs(x)/w,0,.995); th=np.arcsin(q**(EX/2)); return np.stack([x,-(d*(1-q**EX)**(1/EX)+off+np.maximum(coat_folds(th,z),0)*.8),z],-1)
def body(root,st,h=.0014):
    g=lambda n,P,m,**k:grid(n,st(P),m,parent=root,**k); on=lambda x,z,o:st(front(np.array(float(x)),np.array(float(z)),o)); em=lambda n:(lambda o:(setattr(o,'parent',root),o)[1])(link(bpy.data.objects.new(n,None)))
    TH=np.linspace(-pi,pi,260,endpoint=False)[:,None]*np.ones((1,190)); ZZ=np.ones((260,1))*np.linspace(-.12,.585,190)[None]; g('coat',torso(TH,ZZ),'velvetjacket',wu=True)
    def ribbon(name,xa,xb,z0,z1,off,m,nx=30,nz=90,solid=.003,wave=0,xs=1,roll=0):
        z=np.linspace(z0,z1,nz)[None]*np.ones((nx,1)); u=np.linspace(0,1,nx)[:,None]*np.ones((1,nz)); x=xa(z)+(xb(z)-xa(z))*u; o_=off+(wave*np.abs(np.sin(x*pi/.013))**.6 if wave else 0)+roll*np.sin(u*pi)**.8
        o=g(name,front(x*xs,z,o_),m)
        if solid: s=o.modifiers.new('s','SOLIDIFY'); s.thickness=solid; s.offset=0; bv=o.modifiers.new('b','BEVEL'); bv.width=solid*.4; bv.segments=2; bv.angle_limit=1
        return o
    op=lambda z:interp(z,[-.02,.03,.15,.30,.43,.52,.58],[.0005,.006,.034,.064,.080,.070,.052])
    ribbon('shirt',lambda z:-op(z)-.006,lambda z:op(z)+.006,.014,.580,.0035,'pearl',nx=110,wave=.0034,solid=0); ribbon('placket',lambda z:0*z-.011,lambda z:0*z+.011,.02,.57,.0095,'pearl',nx=8)
    for z in(.11,.21,.31,.41): sphere('stud',.0078,tuple(on(0,z,.0125)),'ink',root,(1,.6,1),24); sphere('studr',.0095,tuple(on(0,z,.0112)),'brass',root,(1,.45,1),24)
    lap=lambda z:interp(z,[-.0,.05,.15,.28,.380,.4199],[.010,.044,.100,.146,.178,.204]); col=lambda z:interp(z,[.400,.445,.505,.578],[.142,.142,.118,.074])
    for sx in(-1,1):
        ribbon('lapel',op,lap,-.0,.4199,.0125,'satin',xs=sx,solid=.006,roll=.007); ribbon('collar',op,col,.402,.578,.0165,'satin',xs=sx,solid=.006,roll=.005)
        z=np.linspace(.0,.419,60); tube('pipe',st(front(sx*(lap(z)-.004),z,.0175)),.0019,'brass',parent=root)
        z=np.linspace(.4199,.4199,24); x=np.linspace(.146,.201,24); tube('pipe',st(front(sx*x,z,.0175)),.0019,'brass',parent=root)
    sphere('button',.0125,tuple(on(.003,.018,.017)),'brass',root,(1,.5,1),28)
    # wing collar and a proper bow: two pinched loops, two tails, one knot
    for sx in(-1,1):
        q=np.zeros((24,8,3))
        for i in range(24):
            a=sx*(.10+i/23*2.9)
            for j in range(8): r=.064-.003*j/7; q[i,j]=(r*1.05*sin(a),-r*cos(a)*1.02-.004,.560+.052*j/7)
        o=g('band',q,'pearl'); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.003
        o=mesh('wing',[tuple(p) for p in st(np.array([(sx*.004,-.0725,.602),(sx*.052,-.060,.602),(sx*.040,-.084,.568)]))],[(0,1,2)],'pearl',False,root); o.modifiers.new('s','SOLIDIFY').thickness=.004
        for lay,(L_,hh,dy,tz) in enumerate(((.094,.034,0,0),(.086,.031,.011,-.013))):
            n1,n2=56,44; Q=np.zeros((n1,n2,3))
            for i in range(n1):
                u=i/(n1-1); e=max(0,(u-.90)/.10); hu=(.0125+(hh-.0125)*step(u,.0,.78))*(1-.35*e**3); th_=(.0065+.0095*sin(min(1,u*1.02)*pi)**.7)*(1-e**3*.75)
                for j in range(n2):
                    a=2*pi*j/n2; ca,sa=cos(a),sin(a); pl=.0024*sin(sa*7.5+lay)*(1-u)**.8*(ca>0); Q[i,j]=(sx*(.006+L_*u+.004*e*(1-abs(sa))),-.0925+dy-(th_*np.sign(ca)*abs(ca)**.8+pl)+.020*u*u,.566+tz*u*1.4+hu*np.sign(sa)*abs(sa)**.75+.006*u*u)
            g('bow',Q,'absatin',wv=True,capv=True)
    o=box('knot',(.027,.028,.031),(0,0,0),'absatin',.009,parent=root); o.location=Vector(tuple(st(np.array((0.,-.0965,.565)))))
    # pin and pocket square
    e_=em('pin'); e_.location=tuple(on(.128,.372,.026)); e_.rotation_euler=(pi/2,0,D(24)); plate('pin',[star(.024,.0085)],.005,.0015,'brass',parent=e_); sphere('pinc',.0045,(0,0,.004),'halo',e_,seg=16)
    for i,(dx,dz,w_,tw_) in enumerate(((-.021,.036,.016,-.25),(.001,.054,.018,.05),(.022,.034,.015,.32))):
        x0,z0=.180,.276; n1,n2=16,12; P=np.zeros((n1,n2,3))
        for a in range(n1):
            u=a/(n1-1); wd=w_*(1-u)**.62
            for b in range(n2): v=b/(n2-1)*2-1; P[a,b]=front(np.array(x0+dx*(.55+.6*u)+v*wd+tw_*.02*u),np.array(z0-.004+dz*u),.009+.004*i+.007*(1-v*v)*(1-u*.6)-.004*u)
        o=g('sq',P,'absatin'); m_=o.modifiers.new('s','SOLIDIFY'); m_.thickness=.0035
    x=np.linspace(.143,.219,18); tube('welt',st(front(x,.276+(x-.180)*.12,.0085)),.0056,'satin',parent=root)
    z=np.linspace(.40,.415,4); return st
# ---------- sleeves
def elbow_path(S,E,W,side,n):
    """out of the armhole, over the shoulder, down to the elbow, on to the wrist"""
    v=lambda q:Vector([float(c) for c in q]); S=v(S); K=[S+Vector((-side*.062,0,-.004)),S+Vector((side*.016,0,.0)),v(E),v(W)]; rr=[.055,.062]; pts=[tuple(K[0])]; cur=K[0]
    for i in(1,2):
        d1=(K[i]-K[i-1]).normalized(); d2=(K[i+1]-K[i]).normalized(); r=min(rr[i-1],(K[i]-K[i-1]).length*.62,(K[i+1]-K[i]).length*.45); a,b=K[i]-d1*r,K[i]+d2*r
        pts+=[tuple(cur+(a-cur)*j/20) for j in range(1,21)]+[tuple(a*(1-t)**2+K[i]*2*t*(1-t)+b*t*t) for t in np.linspace(0,1,17)[1:]]; cur=b
    pts+=[tuple(cur+(K[3]-cur)*j/24) for j in range(1,25)]; P=np.array(pts); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; q=np.linspace(0,s[-1],n); return np.stack([np.interp(q,s,P[:,i]) for i in range(3)],-1),s[-1]
def frames(P,up):
    T_=np.gradient(P,axis=0); T_/=np.linalg.norm(T_,axis=1,keepdims=True); n=np.array(up,float); N_=[]
    for t in T_: n=n-t*(n@t); n/=np.linalg.norm(n); N_.append(n.copy())
    N_=np.array(N_); return T_,N_,np.cross(T_,N_)
def drape(S,E,W,side,up,extra=1.15,frames_=30,na=34,nl=52,seed=0,bend=9.,ten=18.,slim=.80,quality=5,press=.35):
    """solve one sleeve: starts smooth on the posed arm, remembers being cut long and straight"""
    from scipy.ndimage import gaussian_filter1d
    P,L=elbow_path(S,E,W,side,nl); P=gaussian_filter1d(P,1.2,axis=0,mode='nearest'); T_,N_,B_=frames(P,up); u=np.linspace(0,1,nl); R=np.interp(u,[0,.16,.36,.58,.84,1],[.080,.085,.074,.064,.0545,.0510]); a=np.linspace(0,2*pi,na,endpoint=False)
    tube_=lambda c,n,b,r:c[None]+r[None,:,None]*(np.cos(a)[:,None,None]*n[None]+np.sin(a)[:,None,None]*b[None])
    V=tube_(P,N_,B_,R); rs=np.random.RandomState(seed); V=V+rs.normal(0,.0006,V.shape); line=P[0][None]+np.stack([0*u,0*u,-u*L*extra],-1); rest=tube_(line,np.tile((1.,0,0),(nl,1)),np.tile((0,1.,0),(nl,1)),R*1.045)
    sc=bpy.context.scene; o=grid('cloth',V,None,wu=True); o.shape_key_add(name='Basis'); k=o.shape_key_add(name='Rest'); k.data.foreach_set('co',rest.reshape(-1,3).ravel()); k.value=0
    vg=o.vertex_groups.new(name='pin'); idx=lambda j:[i*nl+j for i in range(na)]
    for j,w in((0,1.),(1,1.),(2,1.),(3,.8),(4,.6),(5,.4),(6,.2),(nl-1,1.),(nl-2,1.)): vg.add(idx(j),w,'REPLACE')
    r_in=np.interp(u,[0,.18,.55,1],[.074,.070,.050,.044])*slim; arm=tube('armc',P,1,'rubber',radii=list(r_in),res=5); dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(arm.evaluated_get(dg)); col=link(bpy.data.objects.new('armm',me)); bpy.data.objects.remove(arm)
    c=col.modifiers.new('c','COLLISION'); col.collision.thickness_outer=.003; col.collision.cloth_friction=8
    m=o.modifiers.new('cloth','CLOTH'); q=m.settings; q.vertex_group_mass='pin'; q.rest_shape_key=k; q.quality=quality; q.mass=.35; q.tension_stiffness=ten; q.compression_stiffness=ten; q.shear_stiffness=9; q.bending_stiffness=bend; q.tension_damping=12; q.compression_damping=12; q.shear_damping=8; q.bending_damping=1.2; q.air_damping=4; q.use_pressure=True; q.uniform_pressure_force=press
    h=m.collision_settings; h.collision_quality=2; h.distance_min=.003; h.use_self_collision=True; h.self_distance_min=.006; h.self_friction=6
    m.point_cache.frame_start=1; m.point_cache.frame_end=frames_
    for f in range(1,frames_+1): sc.frame_set(f)
    dg=bpy.context.evaluated_depsgraph_get(); ev=o.evaluated_get(dg).to_mesh(); out=np.zeros(len(ev.vertices)*3,np.float32); ev.vertices.foreach_get('co',out); out=out.reshape(na,nl,3); sc.frame_set(1)
    bpy.data.objects.remove(o); bpy.data.objects.remove(col); return [out,P,T_,N_,B_]
def sleeve(root,side,S,E,W,hand,M4,cuff_len=.040):
    """jacket sleeve, shirt cuff, link, wrist, hand. S,E,W already posed; the hand's matrix is given, the cuff meets it"""
    k=lambda q:tuple(round(float(v),4) for v in q); C_,P,T_,N_,B_=cached(('sleeve5',k(S),k(E),k(W),side),lambda:drape(k(S),k(E),k(W),side,(0,-1,.3),seed=3 if side>0 else 5))
    na,nl,_=C_.shape; o=grid('sleeve',C_.astype(float),'velvetjacket',wu=True,parent=root); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.006; s.offset=-1; b=o.modifiers.new('ss','SUBSURF'); b.levels=b.render_levels=2
    d=Vector(T_[-1]); w=Vector(P[-1]); e=link(bpy.data.objects.new('cuff',None)); e.parent=root; e.matrix_local=aim(w,d,N_[-1])@Matrix.Rotation(-pi/2,4,'X')   # local z runs out of the sleeve
    lathe('shirtcuff',rnd([(.030,-.022),(.0385,-.018),(.0430,-.004),(.0465,.012),(.0470,cuff_len-.004),(.0460,cuff_len),(.0415,cuff_len),(.0400,cuff_len-.004),(.0390,cuff_len-.014),(.020,cuff_len-.016)],.002),'pearl',72,parent=e)
    for i in range(3):                                                          # sleeve buttons, and a brass link where the shirt cuff meets
        j=int(round(nl*(.945-.040*i))); q=C_[:,j]; c=q.mean(0); dr=(q-c)@np.array((side*.75,-.62,.05)); m=int(np.argmax(dr)); n_=(q[m]-c)/np.linalg.norm(q[m]-c); bt=link(bpy.data.objects.new('sb',None)); bt.parent=root; bt.location=Vector([float(v) for v in q[m]+n_*.0035]); bt.rotation_euler=Vector([float(v) for v in n_]).to_track_quat('Z','Y').to_euler(); lathe('sbtn',rnd([(0,.0035),(.0050,.0035),(.0060,.0048),(.0070,.002),(.0070,-.002)],.001),'brass',32,parent=bt)
    g=e.matrix_local.to_3x3().inverted()@Vector((side*.35,-1,.35)); g.z=0; g.normalize(); lk=link(bpy.data.objects.new('lk',None)); lk.parent=e; lk.location=(g.x*.0470,g.y*.0470,cuff_len*.52); lk.rotation_euler=g.to_track_quat('Z','Y').to_euler(); lathe('link',rnd([(0,.0065),(.0078,.0065),(.0100,.004),(.0100,-.002)],.002),'brass',36,parent=lk); plate('lks',[star(.0072,.0028)],.003,.0006,'ink',(0,0,.0066),parent=lk)
    return e
