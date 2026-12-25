"""Hardware for CSS border-image: frames, keys, year card.  p_frames.py [frame-house,...,key-main,...,yearcard|all] [draft|final]
One profile swept round a rounded rectangle, lit only by lamps at infinity, so every straight run is identical along its length. level() then makes that exact."""
from p_common import *
from p_export import load,bloom,save,grade
from p_cards import facet_star,setup_threads
which,fin=args(); FR=['frame-'+k for k in('house','film','product','pop','off')]; KEY=[f'key-{k}{d}' for k in('main','chrome','dark') for d in('','-down')]; which=which or FR+KEY+['yearcard']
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
    M['br']=mat('br',(.88,.60,.28),.17,1); M['brs']=mat('brs',(.94,.68,.35),.24,1); M['chr']=mat('chr',(.88,.86,.88),.10,1); M['lac']=mat('lac',(.022,.008,.019),.13,0,Coat_Weight=1.,Coat_Roughness=.04,Specular_IOR_Level=.6)
    M['gap']=mat('gap',(.006,.003,.006),.6); M['chan']=mat('chan',(.30,.20,.19),.36,.55)
SKY=[((-.55,.70,.46),26,10,(1,.92,.80),4.2),((-.2,.5,.85),20,14,(1,.88,.76),.9),((.75,-.45,.5),16,9,(1,.72,.48),1.6),((.1,-.9,.35),18,10,(1,.60,.42),.7)]
def frame(kind):
    W=H=.888; R=.112; begin_(); clean(); skylamps((.018,.010,.014),SKY); e=empty()
    sweep('bezel',W,H,R,[(0,-.04)]+[(o,z) for o,z in bull(0,.0215,.004,.026)]+[(.0215,-.02)],'br',e)
    sweep('gap',W,H,R,[(.0205,.0),(.0255,.0)],'gap',e)
    def land(o0,o1): return [(o0,-.02),(o0,.010),(o0+.0012,.0122),(o0+.0030,.013),(o1-.0040,.013),(o1-.0018,.0120),(o1,.0100)]
    sweep('land1',W,H,R,land(.0240,.0385)+[],'lac',e); sweep('land2',W,H,R,[(o,z) for o,z in reversed([(.1060-(o-.0),z) for o,z in land(.0240,.0370)])],'lac',e)   # .069 to .082
    sweep('lipA',W,H,R,[(.0372,.0080)]+bull(.0372,.0402,.0100,.0036,8)+[(.0402,.006)],'brs',e); sweep('lipB',W,H,R,[(.0672,.006)]+bull(.0672,.0702,.0100,.0036,8)+[(.0702,.006)],'brs',e)
    sweep('chan',W,H,R,[(.0398,.011),(.0425,-.004),(.0450,-.012),(.0485,-.0165),(.0537,-.018),(.0589,-.0165),(.0624,-.012),(.0649,-.004),(.0676,.011)],'chan',e)
    sweep('lip',W,H,R,[(.0815,.0),(.0815,.0125)]+arc(.0825,.0150,.0960,.0060,.0022,9)+[(.0965,.002),(.0965,-.04)],'chr',e,rmin=.0155)
    if kind=='off': M['tube']=mat('tube',(.17,.135,.15),.10,0,Coat_Weight=1.,Coat_Roughness=.03,Specular_IOR_Level=.8)
    else: M['tube']=neon(kind,1.15,.75)
    o=.0537; pts=rrect(W-2*o,H-2*o,R-o,24); q=[]; 
    for a,b in zip(pts,pts[1:]+pts[:1]): 
        k=max(1,int(math.dist(a,b)/.02)); q+=[(a[0]+(b[0]-a[0])*i/k,a[1]+(b[1]-a[1])*i/k,-.0035) for i in range(k)]
    tube('n',q,.0092,'tube',True,parent=e,res=7)
    for sx,sy,a in((1,1,pi/4),(-1,1,3*pi/4),(-1,-1,5*pi/4),(1,-1,7*pi/4)):                    # corner hardware: a saddle over the bend, a ferrule either side of it
        c=(sx*(W/2-R),sy*(H/2-R)); rr=R-o; s=empty('sad',e,(c[0]+rr*cos(a),c[1]+rr*sin(a),0),(0,0,a))
        n1=26; P=np.array([[(x,y,z) for x,z in [(-.0215,.010)]+[(-.0215+.043*t,.0150+.0035*sin(pi*t)**.6) for t in np.linspace(0,1,17)]+[(.0215,.010)]] for y in np.linspace(-.0095,.0095,5)]); 
        plate('sd',[rrect(.046,.021,.0085,8)],.0075,.0028,'brs',(0,0,.0135),parent=s)
        for k in(-1,1): lathe('sc',rnd([(0,.0195),(.0042,.0190),(.0056,.0172)],.0008),'chr',24,(k*.0148,0,0),parent=s); box('sl',(.0070,.0013,.001),(k*.0148,0,.0196),'gap',0,(0,0,.6*k),s)
        lathe('ds',[(0,.0178),(.0050,.0178)],'gap',4,(0,0,0),parent=s) if 0 else facet_star(.0066,.0024,.0026,'chr',(0,0,.0172),0,s)
        for (px,py,rot) in((c[0]-sx*.004,c[1]+sy*rr,0),(c[0]+sx*rr,c[1]-sy*.004,pi/2)):
            f=empty('fe',e,(px,py,-.0035),(0,pi/2,0) if rot==0 else (-pi/2,0,0)); lathe('fr',rnd([(.0092,-.0095),(.0118,-.0095),(.0118,-.0062),(.0106,-.0050),(.0106,.0050),(.0118,.0062),(.0118,.0095),(.0092,.0095)],.0012,3),'brs',40,parent=f)
    ortho(.9); w=h=900; p=path('frame-'+kind); shoot(p,w,h,72 if fin else 20,True,133 if fin else 50); rgb,a=load(p); rgb=grade(rgb,1.10,.14); rgb=bloom(rgb,a,amt=.34 if kind!='off' else .1)
    rgb,a=resize(rgb,a,(w,h)); rgb,a=level(rgb,a,150,150)
    yy,xx=np.mgrid[0:h,0:w]; X=(xx+.5)/1000-.45; Y=.45-(yy+.5)/1000; from_in=lambda dx,dy:-rr_sdf(X-dx,Y-dy,W/2-.0945,H/2-.0945,.017)                     # the frame's own shadow on whatever it holds
    sh=.62*(1-smooth(.0,.034,from_in(.004,-.009)))+.0; near=.40*(1-smooth(0,.010,from_in(0,0))); inn=from_in(0,0)>-.004; al=np.clip(1-(1-sh)*(1-near),0,.8)*inn
    ao=a+al*(1-a); rgb=rgb*(a/np.maximum(ao,1e-5))[...,None]; save(rgb,ao,'frame-'+kind,60,None,86)
def rr_sdf(X,Y,hw,hh,r): qx=np.abs(X)-hw+r; qy=np.abs(Y)-hh+r; return np.hypot(np.maximum(qx,0),np.maximum(qy,0))+np.minimum(np.maximum(qx,qy),0)-r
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
    if kind=='chrome': m=mat('cap',(.90,.875,.87),.26,1); m.node_tree.nodes['Principled BSDF'].inputs['Anisotropic'].default_value=.5; return m
    if kind=='dark': return mat('cap',(.050,.020,.040),.15,0,Coat_Weight=1.,Coat_Roughness=.04,Specular_IOR_Level=.6)
    m=mat('cap',(.55,.36,.18),.16,0,Coat_Weight=1.,Coat_Roughness=.05); t=m.node_tree; N=t.nodes.new; L=t.links.new; b=t.nodes['Principled BSDF']   # ribbed glass with a lamp behind it
    g=N('ShaderNodeNewGeometry'); sp=N('ShaderNodeSeparateXYZ'); L(g.outputs['Normal'],sp.inputs[0]); r=N('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.0; e[0].color=(.42,.095,.012,1); e[1].position=1; e[1].color=(1,.70,.38,1); x=e.new(.72); x.color=(.95,.36,.09,1); L(sp.outputs[2],r.inputs[0]); L(r.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=LIT; return m
LIT=1.0
def key(kind,down):
    global LIT
    LIT=.62 if down else .92; begin_(); clean(); W=.886; H=.300; R=.086; e=empty()
    up=(0,sp_,cp)
    skylamps((.02,.012,.016),[(up,24,16,(1,.94,.87),1.15 if kind!='dark' else .55),((-.45,.86,.22),20,9,(1,.93,.82),4.0),((-.75,.1,.6),18,10,(1,.88,.74),1.6),((.8,-.35,.45),15,9,(1,.72,.48),1.5),((0,-.95,.30),22,10,(1,.66,.44),.8)])
    # the well: brass surround, dropped floor
    sweep('sur',W,H,R,[(0,-.024),(0,.006)]+bull(0,.0165,.006,.0125)+[(.0168,.0),(.0175,-.075)],'br',e); sweep('wall',W,H,R,[(.0166,.004),(.0176,-.075)],'gap',e); sweep('floor',W,H,R,[(.0170,-.070),(.05,-.070)],'gap',e,fill=True)
    if kind=='main': sweep('leak',W,H,R,[(.0200,-.045),(.0230,-.045)],neon('house',.8,1.4),e)
    top=.014 if down else .056; g=.0245; cap=empty('cap',e,(0,0,top-.056)); M['cap']=capmat(kind); z=.056
    skirt=[(g+.0008,-.030),(g,-.026),(g,z-.012),(g+.0018,z-.006)]
    if kind=='main':
        pr=skirt+[(g+.004,z-.0025)]; o=g+.006; wd=.0125
        for i in range(3): pr+=arc(o+i*wd,z-.004,o+(i+1)*wd,z-.004,.0052,11)[(1 if i else 0):]
        o+=3*wd; pr+=[(o+.003,z-.0015),(o+.007,z)]; sweep('capm',W,H,R,pr,'cap',cap,rmin=.012,fill=True)
        M['foot']=mat('foot',(.86,.58,.27),.2,1)
    elif kind=='chrome':
        sweep('capm',W,H,R,[(g+.0128,z-.0002),(g+.0160,z+.0004),(g+.030,z+.0008)],'cap',cap,rmin=.012,fill=True); M['pol']=mat('pol',(.90,.875,.88),.055,1); sweep('cham',W,H,R,skirt+arc(g+.0018,z-.006,g+.0130,z-.0002,.0014,9),'pol',cap)
    else:
        sweep('capm',W,H,R,skirt+arc(g+.0018,z-.006,g+.0110,z,.0014,9)+[(g+.0165,z)],'cap',cap); sweep('hair',W,H,R,[(g+.0160,z-.002)]+bull(g+.0160,g+.0200,z,.0022,8),'brs',cap); sweep('capt',W,H,R,[(g+.0200,z),(g+.0212,z-.0014),(g+.030,z-.0016)],'cap',cap,rmin=.012,fill=True)
    oblique(900,300,.9); w,h=900,300; n=f'key-{kind}{"-down" if down else ""}'; p=path(n); shoot(p,w,h,96 if fin else 24,True,133 if fin else 60)
    rgb,a=load(p); rgb=grade(rgb,1.06,.06); rgb=bloom(rgb,a,amt=.16 if kind=='main' else .08); rgb,a=resize(rgb,a,(w,h)); rgb,a=level(rgb,a,110,110,16); save(rgb,a,n,45,None,86); check(n,rgb,kind)
def check(n,rgb,kind):
    f=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4); L=(f(rgb[70:225,110:790])*(.2126,.7152,.0722)).sum(-1); ink=(f(np.array([0x25,0x0a,0x14])/255)*(.2126,.7152,.0722)).sum(); sh=(f(np.array([0xF6,0xE8,0xD3])/255)*(.2126,.7152,.0722)).sum()
    cr=(sh+.05)/(L.max()+.05) if kind=='dark' else (L.min()+.05)/(ink+.05); print(f'  {n}: worst text contrast in the label area {cr:.1f}:1')
def yearcard():
    begin_(); clean(); global PHI,cp,sp_; PHI=math.radians(24); cp,sp_=cos(PHI),sin(PHI); W,H,R=.888,.372,.052; e=empty()
    skylamps((.03,.02,.02),[((0,sp_,cp),34,22,(1,.95,.88),.95),((-.45,.86,.22),20,9,(1,.93,.82),3.0),((-.75,.1,.6),18,10,(1,.88,.74),1.2),((.8,-.35,.45),15,9,(1,.72,.48),1.2),((0,-.95,.30),22,10,(1,.66,.44),.9)])
    M['shell']=mat('shell',(.86,.74,.58),.34,0,Coat_Weight=.6,Coat_Roughness=.12)
    sweep('edge',W,H,R,[(.003,-.030),(.0,-.026),(.0,.004)]+bull(0,.0125,.004,.0070)+[(.0125,.0)],'br',e); sweep('under',W,H,R,[(.004,-.030),(.0025,-.031),(.0025,-.044),(.006,-.048)],'lac',e)
    sweep('face',W,H,R,[(.0122,.000),(.0135,.0042),(.0165,.0060),(.024,.0066),(.030,.0066)],'shell',e,fill=True)
    oblique(900,360,.9); w,h=900,360; p=path('yearcard'); shoot(p,w,h,96 if fin else 24,True,133 if fin else 60); rgb,a=load(p); rgb=grade(rgb,1.03,.04); rgb,a=resize(rgb,a,(w,h)); rgb,a=level(rgb,a,90,90,16); save(rgb,a,'yearcard',30,None,88); check('yearcard',rgb,'shell')
if __name__=='__main__':
    for n in which:
        if n.startswith('frame'): frame(n[6:])
        elif n.startswith('key'): key(n.split('-')[1],n.endswith('down'))
        else: yearcard()
