"""Hardware for CSS border-image: frames, keys, year card.  p_frames.py [frame-house,...,key-main,...,yearcard|all] [draft|final|post]
post: export the last final renders again without rendering.
One profile swept round a rounded rectangle, lit only by lamps at infinity, so every straight run is identical along its length. level() then makes that exact."""
from p_common import *
from p_export import load,bloom,save,grade
from p_cards import facet_star,setup_threads
which,fin=args(); POST=sys.argv[-1]=='post'; fin=fin or POST
if POST: shoot=lambda *a,**k:None
FR=['frame-'+k for k in('house','film','product','pop','off')]; KEY=[f'key-{k}{d}' for k in('main','chrome','dark') for d in('','-down')]; which=which or FR+KEY+['yearcard']
SLICE=dict(frame=150,key=(110,110),yearcard=(90,90))
def sweep(name,W,H,R,prof,m,parent=None,loc=(0,0,0),n=22,fill=False,rmin=.004,mats=None):
    """prof: [(inset, z)] from the outside in"""
    P=np.array([[(x,y,z) for x,y in rrect(W-2*o,H-2*o,max(R-o,rmin),n)] for o,z in prof]).transpose(1,0,2); o=grid(name,P,m,wu=True,parent=parent); o.location=loc
    if fill: q=[tuple(p) for p in P[:,-1]]; f=mesh(name+'f',q,[tuple(range(len(q)))],m,False,parent); f.location=loc
    return o
def arc(o0,z0,o1,z1,bulge,n=8):
    """a bowed run between two profile points; bulge > 0 rises"""
    return [(o0+(o1-o0)*t,z0+(z1-z0)*t+bulge*(1-(2*t-1)**2)) for t in np.linspace(0,1,n)]
def bull(o0,o1,z0,h,n=14): return [(o0+(o1-o0)*(1-cos(pi*i/(n-1)))/2,z0+h*sin(pi*i/(n-1))**.75) for i in range(n)]
def skylamps(base,lamps):
    """softboxes at infinity: (direction, half-angle, softness, colour, strength)"""
    w=bpy.context.scene.world; t=w.node_tree; t.nodes.clear(); N=t.nodes.new; L=t.links.new; g=N('ShaderNodeTexCoord'); out=None
    for d,ang,soft,col,st in lamps:
        dp=N('ShaderNodeVectorMath'); dp.operation='DOT_PRODUCT'; L(g.outputs['Generated'],dp.inputs[0]); dp.inputs[1].default_value=Vector(d).normalized()
        mr=N('ShaderNodeMapRange'); mr.interpolation_type='SMOOTHSTEP'; mr.inputs[1].default_value=cos(math.radians(min(179,ang+soft))); mr.inputs[2].default_value=cos(math.radians(max(0,ang-soft))); L(dp.outputs['Value'],mr.inputs[0])
        ml=N('ShaderNodeVectorMath'); ml.operation='SCALE'; ml.inputs[0].default_value=tuple(c*st for c in col); L(mr.outputs[0],ml.inputs['Scale'])
        if out is None: out=ml.outputs[0]
        else: ad=N('ShaderNodeVectorMath'); L(out,ad.inputs[0]); L(ml.outputs[0],ad.inputs[1]); out=ad.outputs[0]
    ad=N('ShaderNodeVectorMath'); L(out,ad.inputs[0]); ad.inputs[1].default_value=base; b=N('ShaderNodeBackground'); L(ad.outputs[0],b.inputs[0]); o=N('ShaderNodeOutputWorld'); L(b.outputs[0],o.inputs[0])
def clean():
    """no noise in these metals: a print or a polish mark would smear when the edge stretches"""
    M['br']=mat('br',(.91,.70,.37),.17,1); M['brs']=mat('brs',(.95,.75,.42),.24,1); M['chr']=mat('chr',(.88,.86,.88),.10,1); M['lac']=mat('lac',(.022,.008,.019),.13,0,Coat_Weight=1.,Coat_Roughness=.04,Specular_IOR_Level=.6)
    M['gap']=mat('gap',(.006,.003,.006),.6); M['chan']=mat('chan',(.13,.12,.13),.42,.3)
SKY=[((-.55,.70,.46),26,10,(1,.92,.80),4.2),((-.90,.05,.42),16,8,(1,.86,.68),2.6),((-.26,.34,.9),3.5,1.5,(1,.96,.90),16.),((-.2,.5,.85),20,14,(1,.88,.76),.9),((.75,-.45,.5),16,9,(1,.74,.50),2.3),((.1,-.9,.35),18,10,(1,.60,.42),.7)]
def frame(kind):
    W=H=.888; R=.112; begin_(); clean(); skylamps((.018,.010,.014),SKY); e=empty()
    sweep('bezel',W,H,R,[(0,-.04)]+[(o,z) for o,z in bull(0,.0215,.004,.026)]+[(.0215,-.02)],'br',e)
    sweep('gap',W,H,R,[(.0205,.0),(.0255,.0)],'gap',e)
    def land(o0,o1): return [(o0,-.02),(o0,.010),(o0+.0012,.0122),(o0+.0030,.013),(o1-.0040,.013),(o1-.0018,.0120),(o1,.0100)]
    sweep('land1',W,H,R,land(.0240,.0360),'lac',e); sweep('land2',W,H,R,[(o,z) for o,z in reversed([(.1080-o,z) for o,z in land(.0240,.0360)])],'lac',e)   # .069 to .082
    sweep('lipA',W,H,R,[(.0350,.0080)]+bull(.0350,.0378,.0100,.0036,8)+[(.0378,.006)],'brs',e); sweep('lipB',W,H,R,[(.0702,.006)]+bull(.0702,.0730,.0100,.0036,8)+[(.0730,.006)],'brs',e)
    sweep('chan',W,H,R,[(.0372,.011),(.0398,-.002),(.0428,-.012),(.0470,-.0185),(.0540,-.0205),(.0610,-.0185),(.0652,-.012),(.0682,-.002),(.0708,.011)],'chan',e)
    sweep('lip',W,H,R,[(.0835,.0),(.0835,.0125)]+arc(.0845,.0150,.0975,.0060,.0022,9)+[(.0980,.002),(.0980,-.04)],'chr',e,rmin=.0140)
    if kind=='off': M['tube']=mat('tube',(.075,.062,.070),.08,0,Coat_Weight=1.,Coat_Roughness=.03,Specular_IOR_Level=.9)
    else: M['tube']=neon(kind,dict(film=1.05,product=1.05,pop=.72,house=.90)[kind],.36,core=.20)
    o=.0540; pts=rrect(W-2*o,H-2*o,R-o,24); q=[]; 
    for a,b in zip(pts,pts[1:]+pts[:1]): 
        k=max(1,int(math.dist(a,b)/.02)); q+=[(a[0]+(b[0]-a[0])*i/k,a[1]+(b[1]-a[1])*i/k,-.0035) for i in range(k)]
    tube('n',q,.0092,'tube',True,parent=e,res=7)
    for sx,sy,a in((1,1,pi/4),(-1,1,3*pi/4),(-1,-1,5*pi/4),(1,-1,7*pi/4)):                    # corner hardware: a saddle over the bend, a ferrule either side of it
        c=(sx*(W/2-R),sy*(H/2-R)); rr=R-o; s=empty('sad',e,(c[0]+rr*cos(a),c[1]+rr*sin(a),0),(0,0,a))
        n1=26; P=np.array([[(x,y,z) for x,z in [(-.0215,.010)]+[(-.0215+.043*t,.0150+.0035*sin(pi*t)**.6) for t in np.linspace(0,1,17)]+[(.0215,.010)]] for y in np.linspace(-.0095,.0095,5)]); 
        plate('sd',[rrect(.050,.022,.0085,8)],.0075,.0028,'brs',(0,0,.0135),parent=s)
        for k in(-1,1): lathe('sc',rnd([(0,.0195),(.0042,.0190),(.0056,.0172)],.0008),'chr',24,(k*.0148,0,0),parent=s); box('sl',(.0070,.0013,.001),(k*.0148,0,.0196),'gap',0,(0,0,.6*k),s)
        lathe('ds',[(0,.0178),(.0050,.0178)],'gap',4,(0,0,0),parent=s) if 0 else facet_star(.0066,.0024,.0026,'chr',(0,0,.0172),0,s)
        for (px,py,rot) in((c[0]-sx*.004,c[1]+sy*rr,0),(c[0]+sx*rr,c[1]-sy*.004,pi/2)):
            f=empty('fe',e,(px,py,-.0035),(0,pi/2,0) if rot==0 else (-pi/2,0,0)); lathe('fr',rnd([(.0092,-.0095),(.0118,-.0095),(.0118,-.0062),(.0106,-.0050),(.0106,.0050),(.0118,.0062),(.0118,.0095),(.0092,.0095)],.0012,3),'brs',40,parent=f)
    # the brass runs to within 2 px of the image edge, so no panel colour can peek out round it
    ortho(.891); w=h=900; p=path('frame-'+kind); shoot(p,w,h,56 if fin else 20,True,111.2 if fin else 50); rgb,a=load(p); rgb=grade(rgb,1.10,.14); rgb=bloom(rgb,a,amt=.34 if kind!='off' else .1)
    rgb,a=resize(rgb,a,(w,h)); rgb,a=level(rgb,a,150,150)
    yy,xx=np.mgrid[0:h,0:w]; X=((xx+.5)/900-.5)*.891; Y=(.5-(yy+.5)/900)*.891; from_in=lambda dx,dy:-rr_sdf(X-dx,Y-dy,W/2-.0965,H/2-.0965,.0155)                     # the frame's own shadow on whatever it holds
    sh=.62*(1-smooth(.0,.034,from_in(.004,-.009)))+.0; near=.40*(1-smooth(0,.010,from_in(0,0))); inn=from_in(0,0)>-.004; al=np.clip(1-(1-sh)*(1-near),0,.8)*inn
    ao=a+al*(1-a); rgb=rgb*(a/np.maximum(ao,1e-5))[...,None]; save(rgb,ao,'frame-'+kind,60,None,86)
def rr_sdf(X,Y,hw,hh,r): qx=np.abs(X)-hw+r; qy=np.abs(Y)-hh+r; return np.hypot(np.maximum(qx,0),np.maximum(qy,0))+np.minimum(np.maximum(qx,qy),0)-r
def seat(rgb,a,W,H,R,phi,z0,z1):
    """end the object at the foot of its brass base: below that only the outside of the well would show"""
    h,w=a.shape; k=4; yy,xx=np.mgrid[0:h*k,0:w*k]; X=((xx+.5)/k-w/2)/1000; Y=(h/2-(yy+.5)/k)/1000; Y=(Y-np.clip(Y,z0*sin(phi),z1*sin(phi)))/cos(phi)
    m=(rr_sdf(X,Y,W/2,H/2,R)<0).reshape(h,k,w,k).mean((1,3)); m[:h//2]=1; return rgb,np.minimum(a,m)
def begin_(): s=begin(.02,.3); setup_threads(); return s
def path(n): return f'{REN}{n}_{"final" if fin else "draft"}.png'
def resize(rgb,a,size):
    from PIL import Image
    if (rgb.shape[1],rgb.shape[0])==size: return rgb,a
    f=lambda c:np.asarray(Image.fromarray(c.astype(np.float32),'F').resize(size,Image.LANCZOS),float); pm=[f(rgb[...,i]*a) for i in range(3)]; a2=np.clip(f(a),0,1); return np.clip(np.stack(pm,-1)/np.maximum(a2,1e-3)[...,None],0,1),a2
def level(rgb,a,sx,sy,blend=22):
    """make everything between the slices exactly constant along the run, easing into the corners"""
    P=np.dstack([rgb*a[...,None],a]); h,w,_=P.shape
    m=np.median(P[:,sx+30:w-sx-30],axis=1,keepdims=True) if 0 else P[:,sx+30:w-sx-30].mean(1,keepdims=True); k=np.zeros(w); k[sx:w-sx]=1; r=np.arange(1,blend+1)/(blend+1); k[sx-blend:sx]=r; k[w-sx:w-sx+blend]=r[::-1]; k=(k*k*(3-2*k))[None,:,None]; P=P*(1-k)+m*k
    if h-2*sy>20: c=max(4,(h-2*sy)//6); m=P[sy+c:h-sy-c].mean(0,keepdims=True)
    else: m=P[h//2-4:h//2+4].mean(0,keepdims=True)
    k=np.zeros(h); k[sy:h-sy]=1; k[sy-blend:sy]=r; k[h-sy:h-sy+blend]=r[::-1]; k=(k*k*(3-2*k))[:,None,None]; P=P*(1-k)+m*k
    a=P[...,3]; return np.clip(P[...,:3]/np.maximum(a,1e-3)[...,None],0,1),a
# ---------- keys
PHI=math.radians(28); cp,sp_=cos(PHI),sin(PHI)
def oblique(w,h,scale):
    c=ortho(scale,(0,-4*sp_,4*cp),(0,0,0)); c.rotation_euler=(PHI,0,0); return c
def capmat(kind):
    if kind=='chrome': m=mat('cap',(.90,.875,.87),.17,1); m.node_tree.nodes['Principled BSDF'].inputs['Anisotropic'].default_value=.5; return m
    if kind=='dark': return mat('cap',(.050,.020,.040),.15,0,Coat_Weight=1.,Coat_Roughness=.04,Specular_IOR_Level=.6)
    m=mat('cap',(.42,.25,.10),.14,0,Coat_Weight=1.,Coat_Roughness=.05); t=m.node_tree; N=t.nodes.new; L=t.links.new; b=t.nodes['Principled BSDF']   # ribbed glass with a lamp behind it
    g=N('ShaderNodeNewGeometry'); tc=N('ShaderNodeTexCoord'); sp=N('ShaderNodeSeparateXYZ'); L(g.outputs['Normal'],sp.inputs[0]); r=N('ShaderNodeValToRGB'); e=r.color_ramp.elements
    e[0].position=.05; e[0].color=(.50,.12,.008,1); e[1].position=.995; e[1].color=(1,.64,.22,1)
    for p,c in((.70,(.76,.24,.022)),(.90,(1,.46,.09))): x=e.new(p); x.color=(*c,1)
    L(sp.outputs[2],r.inputs[0]); L(r.outputs[0],b.inputs['Emission Color'])
    s2=N('ShaderNodeSeparateXYZ'); L(tc.outputs['Object'],s2.inputs[0]); mr=N('ShaderNodeMapRange'); mr.interpolation_type='SMOOTHSTEP'; mr.inputs[1].default_value=.046; mr.inputs[2].default_value=CROWN; mr.inputs[3].default_value=.62*LIT; mr.inputs[4].default_value=1.45*LIT; L(s2.outputs[2],mr.inputs[0]); L(mr.outputs[0],b.inputs['Emission Strength']); return m   # brightest where the lamp is
LIT=1.0; CROWN=.0635
def key(kind,down):
    global LIT
    LIT=.66 if down else 1.0; begin_(); clean(); W=.886; H=.300; R=.086; e=empty()
    up=(0,sp_,cp)
    skylamps((.02,.012,.016),[((0,sin(PHI+.24),cos(PHI+.24)),30,29,(1,.95,.90),1.30) if kind=='chrome' else (up,24,16,(1,.94,.87),.30),((-.45,.86,.22),20,9,(1,.93,.82),4.0),((-.75,.1,.6),18,10,(1,.88,.74),1.6),((.8,-.35,.45),15,9,(1,.72,.48),1.5),((0,-.95,.30),22,10,(1,.66,.44),.8)])
    # the well: brass surround, dropped floor
    sweep('sur',W,H,R,[(0,-.024),(0,.006)]+bull(0,.0165,.006,.0125)+[(.0168,.0),(.0175,-.075)],'br',e); sweep('wall',W,H,R,[(.0166,.004),(.0176,-.075)],'gap',e); sweep('floor',W,H,R,[(.0170,-.070),(.05,-.070)],'gap',e,fill=True)
    if kind=='main': sweep('leak',W,H,R,[(.0200,-.045),(.0230,-.045)],mat('leak',(0,0,0),.5,0,Emission_Color=(1,.33,.05),Emission_Strength=1.1),e)
    crown=lambda o0,z0,z1,o1=.118,n=16:[(o0+(o1-o0)*t,z0+(z1-z0)*(1-(1-t)**2.2)) for t in np.linspace(0,1,n)]
    top=.014 if down else .056; g=.0245; cap=empty('cap',e,(0,0,top-.056)); M['cap']=capmat(kind); z=.056
    skirt=[(g+.0008,-.030),(g,-.026),(g,z-.012),(g+.0018,z-.006)]
    if kind=='main':
        pr=skirt+[(g+.004,z-.0025)]; o=g+.006; wd=.0125
        for i in range(3): pr+=arc(o+i*wd,z-.004,o+(i+1)*wd,z-.004,.0052,11)[(1 if i else 0):]
        o+=3*wd; pr+=crown(o+.002,z-.0030,CROWN)[0:]; sweep('capm',W,H,R,pr,'cap',cap,rmin=.012,fill=True)
        M['foot']=mat('foot',(.86,.58,.27),.2,1)
    elif kind=='chrome':
        sweep('capm',W,H,R,crown(g+.0128,z-.0002,z+.0180),'cap',cap,rmin=.012,fill=True); M['pol']=mat('pol',(.90,.875,.88),.055,1); sweep('cham',W,H,R,skirt+arc(g+.0018,z-.006,g+.0130,z-.0002,.0014,9),'pol',cap)
    else:
        sweep('capm',W,H,R,skirt+arc(g+.0018,z-.006,g+.0110,z,.0014,9)+[(g+.0165,z)],'cap',cap); sweep('hair',W,H,R,[(g+.0160,z-.002)]+bull(g+.0160,g+.0200,z,.0022,8),'brs',cap); sweep('capt',W,H,R,[(g+.0200,z)]+crown(g+.0212,z-.0012,z+.0065),'cap',cap,rmin=.012,fill=True)
    oblique(900,300,.9); w,h=900,300; n=f'key-{kind}{"-down" if down else ""}'; p=path(n); shoot(p,w,h,72 if fin else 24,True,120 if fin else 60)
    rgb,a=load(p); rgb=grade(rgb,1.06,.06); rgb=bloom(rgb,a,amt=.16 if kind=='main' else .08); rgb,a=resize(rgb,a,(w,h)); rgb,a=seat(rgb,a,W,H,R,PHI,-.024,.006); rgb,a=level(rgb,a,110,110,16); save(rgb,a,n,45,None,86); check(n,rgb,kind)
BOX={'key-chrome':(35,185),'key-chrome-down':(55,205),'key-main':(60,195),'key-main-down':(80,215),'key-dark':(50,205),'key-dark-down':(70,225),'yearcard':(40,315)}   # rows where words may sit
def check(n,rgb,kind):
    y0,y1=BOX.get(n,(75,205))
    f=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4); L=(f(rgb[y0:y1,110:790])*(.2126,.7152,.0722)).sum(-1); ink=(f(np.array([0x25,0x0a,0x14])/255)*(.2126,.7152,.0722)).sum(); sh=(f(np.array([0xF6,0xE8,0xD3])/255)*(.2126,.7152,.0722)).sum()
    cr=(sh+.05)/(L.max()+.05) if kind=='dark' else (L.min()+.05)/(ink+.05); print(f'  {n}: worst text contrast in the label area {cr:.1f}:1')
def yearcard():
    begin_(); clean(); global PHI,cp,sp_; PHI=math.radians(24); cp,sp_=cos(PHI),sin(PHI); W,H,R=.888,.372,.052; e=empty()
    skylamps((.05,.04,.035),[((0,sp_,cp),27,14,(1,.96,.90),4.4),((-.45,.86,.22),20,9,(1,.93,.82),3.0),((-.75,.1,.6),18,10,(1,.88,.74),1.2),((.8,-.35,.45),15,9,(1,.72,.48),1.2),((0,-.95,.30),22,10,(1,.66,.44),.9)])
    M['shell']=mat('shell',(.95,.79,.54),.42,0,Coat_Weight=.6,Coat_Roughness=.12)
    sweep('edge',W,H,R,[(.003,-.030),(.0,-.026),(.0,.004)]+bull(0,.0125,.004,.0070)+[(.0125,.0)],'br',e); sweep('under',W,H,R,[(.004,-.030),(.0025,-.031),(.0025,-.044),(.006,-.048)],'lac',e)
    sweep('face',W,H,R,[(.0122,.000),(.0135,.0042),(.0165,.0060),(.024,.0066),(.030,.0066)],'shell',e,fill=True)
    oblique(900,360,.9); w,h=900,360; p=path('yearcard'); shoot(p,w,h,72 if fin else 24,True,120 if fin else 60); rgb,a=load(p); c=np.median(rgb[rgb.shape[0]//3:rgb.shape[0]//2,rgb.shape[1]//3:rgb.shape[1]//2],axis=(0,1)); rgb=np.clip(rgb*np.array([246,232,211])/255/c,0,1); rgb,a=resize(rgb,a,(w,h)); rgb,a=seat(rgb,a,W,H,R,PHI,-.020,.004); rgb,a=level(rgb,a,90,90,16); save(rgb,a,'yearcard',30,None,88); check('yearcard',rgb,'shell')
if __name__=='__main__':
    for n in which:
        if n.startswith('frame'): frame(n[6:])
        elif n.startswith('key'): key(n.split('-')[1],n.endswith('down'))
        else: yearcard()
