import sys
from dealer import *
TOP=.78
def polar(pts,r0,rot=0): return [((r0+y)*sin(x+rot),(r0+y)*cos(x+rot)) for x,y in pts]   # clockwise from +y
def numeral_brass():
    """airbrushed brass: pale at the top of each numeral, honey at the foot, a bright bevel. Reads at 14px tall."""
    m=mat('inlay',(.9,.62,.30),.26,1); t=m.node_tree; N=t.nodes.new; L=t.links.new; b=t.nodes['Principled BSDF']; tc=N('ShaderNodeTexCoord'); sp=N('ShaderNodeSeparateXYZ'); L(tc.outputs['Object'],sp.inputs[0])
    mr=N('ShaderNodeMapRange'); mr.inputs[1].default_value=-.030; mr.inputs[2].default_value=.030; L(sp.outputs[1],mr.inputs[0]); r=N('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=0; e[0].color=(.55,.23,.045,1); e[1].position=1; e[1].color=(1,.76,.40,1)
    for p,c in((.34,(.84,.44,.12)),(.50,(1,.62,.24)),(.56,(1,.84,.52))): x=e.new(p); x.color=(*c,1)
    L(mr.outputs[0],r.inputs[0]); L(r.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=1.35; L(r.outputs[0],b.inputs['Base Color']); return m
def build_inlay(neon=('nP','nO','nA'),ink='inlay',yw=1.5,yh=2.0):
    """everything that turns: riff trough and tubes, two ring tubes, years, stars, brass lines. Names kept stable."""
    M['inlay']=numeral_brass(); M['trough']=wear(mat('trough',(.016,.007,.014),.22,0,Coat_Weight=.6,Coat_Roughness=.1),.15,.35,8)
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
    ys=list(range(1955,2026,5)); YR,step=1.033,2*pi/75                                  # a hair inside yearRadius, to leave the ticks their own track
    for i,y in enumerate(ys):
        a=2*pi*i/len(ys)+pi; o=text('yr',str(y),'Shrikhand-Regular',.088,ink,.0016,.0017,(YR*sin(a),YR*cos(a),TOP+.0012),(0,0,-a+pi)); o.scale=(yw,yh,1); o.data.resolution_u=24; o.data.space_character=1.03
        a2=a+pi/len(ys); plate('st',[star(.030,.0085)],.003,.0008,ink,(YR*sin(a2),YR*cos(a2),TOP+.001),(0,0,-a2))
    for i in range(75):                                                                  # one tick a year, 1955 at the front, clockwise from above; the fives sit on their labels
        a=step*i+pi; r0,r1,w=(1.101,1.143,.0115) if i%5==0 else (1.114,1.143,.0070); r=(r0+r1)/2; plate('tk',[rrect(w,r1-r0,w*.42,4)],.003,.0009,ink,(r*sin(a),r*cos(a),TOP+.0012),(0,0,-a))
    for r in(.946,1.146): ring('br',r,TOP+.0005,.0016,'brass',n=360)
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
def glow(name,col,skin,core,cast):
    """a lit surface: what the eye sees (skin, core) is set apart from the light it throws (cast)"""
    m=mat(name,(.02,.012,.012),.18,0,Coat_Weight=.6,Coat_Roughness=.05); t=m.node_tree; N=t.nodes.new; L=t.links.new; b=t.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value=(*col,1)
    lp=N('ShaderNodeLightPath'); lw=N('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.5; fr=N('ShaderNodeMapRange'); fr.interpolation_type='SMOOTHSTEP'
    for i,v in zip((1,2,3,4),(.05,.75,core,skin)): fr.inputs[i].default_value=v
    L(lw.outputs['Facing'],fr.inputs[0]); mx=N('ShaderNodeMix'); mx.data_type='FLOAT'; mx.inputs[3].default_value=cast; L(lp.outputs['Is Diffuse Ray'],mx.inputs[0]); L(fr.outputs[0],mx.inputs[2]); L(mx.outputs[0],b.inputs['Emission Strength']); return m
def room_materials():
    M['plumink']=mat('plumink',(.09,.008,.05),.35)
    M['roomvelvet']=wear(mat('roomvelvet',(.105,.008,.056),.88,0,Sheen_Weight=.95,Sheen_Roughness=.26,Sheen_Tint=(1,.30,.50)),.7,1,14,.5,700)
    M['chairvelvet']=wear(mat('chairvelvet',(.34,.17,.10),.85,0,Sheen_Weight=.8,Sheen_Roughness=.3,Sheen_Tint=(1,.78,.55)),.7,1,14,.5,700)
    M['walllacquer']=wear(mat('walllacquer',(.030,.007,.020),.10,0,Coat_Weight=1.,Coat_Roughness=.03),.08,.22,2)
    M['opal']=glow('opal',(1,.56,.25),.34,.80,9); M['planet']=planet_glass('planet',(1,.60,.30),(1,.34,.13)); M['planet2']=planet_glass('planet2',(1,.74,.48),(.62,.20,.16)); M['barlight']=glow('barlight',(1,.50,.18),.30,.45,7); M['barback']=barback(); M['shell']=shell_glass()
    for n,c in(('gAmber',(1,.40,.08)),('gRose',(1,.30,.30)),('gClear',(1,.95,.86)),('gSmoke',(.55,.36,.42)),('gHoney',(1,.66,.22))): M[n]=mat(n,c,.03,0,Transmission_Weight=1.,IOR=1.42)
    M['gDark']=mat('gDark',(.020,.006,.012),.08,0,Coat_Weight=1.,Coat_Roughness=.03)
def barback():
    """the glowing panel behind the bottles: brightest at the shelf, gone at the top"""
    m=glow('barback',(1,.34,.07),1,1,1); t=m.node_tree; N=t.nodes.new; L=t.links.new; b=t.nodes['Principled BSDF']; g=N('ShaderNodeNewGeometry'); sp=N('ShaderNodeSeparateXYZ'); L(g.outputs['Position'],sp.inputs[0])
    mr=N('ShaderNodeMapRange'); mr.interpolation_type='SMOOTHSTEP'; mr.inputs[1].default_value=.64; mr.inputs[2].default_value=.86; mr.inputs[3].default_value=.72; mr.inputs[4].default_value=.0; L(sp.outputs[2],mr.inputs[0]); L(mr.outputs[0],b.inputs['Emission Strength']); return m
def shell_glass():
    """scallop glass: the bulb sits at the root, so the ribs cool from cream to amber toward the lip"""
    m=glow('shell',(1,.50,.20),.9,1.1,26); t=m.node_tree; N=t.nodes.new; L=t.links.new; b=t.nodes['Principled BSDF']; uv=N('ShaderNodeUVMap'); sp=N('ShaderNodeSeparateXYZ'); L(uv.outputs[0],sp.inputs[0])
    r=N('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=0; e[0].color=(1,.80,.48,1); e[1].position=1; e[1].color=(.20,.055,.012,1); x=e.new(.42); x.color=(1,.46,.15,1); x=e.new(.9); x.color=(.42,.13,.03,1); L(sp.outputs[1],r.inputs[0])
    w=N('ShaderNodeMath'); w.operation='MULTIPLY'; w.inputs[1].default_value=9*2*pi; L(sp.outputs[0],w.inputs[0]); c=N('ShaderNodeMath'); c.operation='COSINE'; L(w.outputs[0],c.inputs[0]); q=N('ShaderNodeMapRange'); q.inputs[1].default_value=-1; q.inputs[3].default_value=1; q.inputs[4].default_value=.38; L(c.outputs[0],q.inputs[0])
    mx=N('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; L(r.outputs[0],mx.inputs[6]); L(q.outputs[0],mx.inputs[7]); L(mx.outputs[2],b.inputs['Emission Color']); return m
def planet_glass(name,c1,c2):
    """an opal lamp that happens to be a gas giant: soft bands, one storm"""
    m=glow(name,c1,.20,.72,8); t=m.node_tree; N=t.nodes.new; L=t.links.new; b=t.nodes['Principled BSDF']; tc=N('ShaderNodeTexCoord'); mp=N('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.5,.5,5.2)
    n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1.6; n.inputs['Detail'].default_value=5; n.inputs['Distortion'].default_value=.5; L(tc.outputs['Generated'],mp.inputs[0]); L(mp.outputs[0],n.inputs['Vector'])
    r=N('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.42; e[0].color=(*[v*.55 for v in c2],1); e[1].position=.56; e[1].color=(*c1,1); L(n.outputs[0],r.inputs[0]); L(r.outputs[0],b.inputs['Emission Color']); return m
def sweep(name,outlines,m,parent=None):
    """one closed outline per step of a moulding profile, all with the same number of points"""
    return grid(name,np.array(outlines,float).transpose(1,0,2),m,wu=True,parent=parent)
def banquette(R,a0,a1,z0,lobes):
    """curved bench: a row of velvet shells for a back, a channelled seat, brass at the foot"""
    da=(a1-a0)/lobes; hw=da/2; ch=9; nu=ch*8+1; pr=spline([(R-.02,z0+.34),(R+.00,z0+.55),(R+.05,z0+.78),(R+.11,z0+.93),(R+.19,z0+.985),(R+.27,z0+.93),(R+.30,z0+.78),(R+.31,z0+.30)],36)
    for l in range(lobes):
        ac=a0+(l+.5)*da; P=np.zeros((nu,36,3))
        for i in range(nu):
            u=-1+2*i/(nu-1); top=.70+.42*math.sqrt(max(0,1-(u*.97)**2)); fl=.046*(1-abs(sin(pi*ch*(u+1)/2))**.5)
            for j,(r,z) in enumerate(pr):
                v=min(1,j/18); e=min(1,j/3,(35-j)/3); hh=(z-z0-.34)/.645; zz=z0+.34+.645*hh*top; w=hw*(.60+.40*min(1,v*1.25)**.8)*.995; puff=.05*math.sqrt(max(0,1-u**4))*min(1,j/6)
                t=ac+u*w; r2=r-puff*(1 if j<20 else 0)+fl*e*(1 if j<22 else -.5)+.03*u**4; P[i,j]=(r2*sin(t),r2*cos(t),zz)
        grid('back',P,'roomvelvet')
    n=int((a1-a0)/.030); na=n*8; pr=spline([(R-.02,z0+.02),(R-.62,z0+.02),(R-.66,z0+.10),(R-.67,z0+.32),(R-.60,z0+.44),(R-.25,z0+.46),(R+.05,z0+.42)],34); P=np.zeros((na+1,34,3))
    for i in range(na+1):
        t=a0+(a1-a0)*i/na; fl=.026*(1-abs(sin(pi*i/8))**.55)
        for j,(r,z) in enumerate(pr): e=min(1,j/3,(33-j)/3); P[i,j]=((r+fl*e*(j<17))*sin(t),(r+fl*e*(j<17))*cos(t),z-fl*e*(j>=17)*.6)
    grid('seat',P,'roomvelvet',capv=True)
    pts=lambda r,z,k=140:[(r*sin(a0+(a1-a0)*i/k),r*cos(a0+(a1-a0)*i/k),z) for i in range(k+1)]
    tube('plinth',pts(R-.62,z0+.05),.035,'brass'); tube('bn',pts(R-.57,z0-.0),.020,'nO')
def bottles(R,z,a0,a1,seed=5):
    """the good stuff, lit from below. Six shapes, five glasses, stood by hand"""
    S=[[(0,0),(.040,0),(.043,.01),(.043,.17),(.030,.205),(.014,.225),(.013,.29),(.017,.293),(.017,.305),(0,.305)],[(0,0),(.052,0),(.058,.02),(.055,.09),(.030,.13),(.014,.15),(.013,.20),(.019,.205),(0,.206)],
       [(0,0),(.030,0),(.032,.01),(.032,.24),(.022,.27),(.012,.285),(.012,.34),(.016,.345),(0,.36)],[(0,0),(.036,0),(.064,.055),(.050,.11),(.018,.14),(.014,.19),(.026,.215),(.026,.235),(0,.255)],
       [(0,0),(.046,0),(.046,.13),(.040,.145),(.016,.155),(.016,.19),(.022,.192),(.022,.215),(0,.217)],[(0,0),(.034,0),(.044,.05),(.030,.12),(.040,.17),(.014,.21),(.012,.27),(.016,.272),(0,.29)]]
    rs=random.Random(seed); G=['gAmber','gRose','gClear','gSmoke','gHoney','gAmber','gDark','gDark']; cache={}; a=a0
    while a<a1:
        k=rs.randrange(6); g=rs.choice(G); sc=rs.uniform(.92,1.22); r=R+rs.uniform(-.05,.05)
        if rs.random()<.86:
            if (k,g) not in cache: o=lathe('bottle',rnd(S[k],.006,3),g,28); cache[k,g]=o.data
            else: o=link(bpy.data.objects.new('bottle',cache[k,g]))
            o.location=(r*sin(a),r*cos(a),z); o.scale=(sc,sc,sc*rs.uniform(.95,1.1)); o.rotation_euler=(0,0,rs.uniform(0,6))
            if rs.random()<.6: top=S[k][-1][1]*o.scale[2]; q=(r*sin(a),r*cos(a)); lathe('stopper',rnd([(.0,z+top+.030),(.017,z+top+.024),(.020,z+top+.008),(.016,z+top-.014)],.004,3),'brass',20,(*q,0))
            a+=rs.uniform(.017,.024)*sc
        else: a+=.030
def tubchair(x,y,z0,rot,m='chairvelvet'):
    """a low tub chair: arms that fall away from a scalloped back, channelled inside and out, on a brass drum. Opens toward local -y"""
    e=link(bpy.data.objects.new('chair',None)); e.location=(x,y,z0); e.rotation_euler=(0,0,rot); n=17; na=n*10; k=26; P=np.zeros((na+1,k,3))
    for i in range(na+1):
        u=-1+2*i/na; t=math.radians(122)*u; top=.47+.36*(.5+.5*cos(u*pi*.98))**.9+.012*abs(sin(pi*i/10)); fl=.018*(1-abs(sin(pi*i/10))**.5); lean=.07*(.5+.5*cos(u*pi))
        for j in range(k):
            q=2*pi*j/k; c_,s_=cos(q),sin(q); h=(top-.14)/2; zc=(top+.14)/2; zz=zc+h*np.sign(s_)*abs(s_)**.45; r=.345+.060*np.sign(c_)*abs(c_)**.8-fl*np.sign(c_)+lean*((zz-.14)/.7)**1.5; P[i,j]=(r*sin(t),r*cos(t),zz)
    grid('chairback',P,m,wv=True,capv=True,parent=e); lathe('cushion',rnd([(0,.43),(.24,.425),(.315,.385),(.318,.27),(.30,.22),(0,.22)],.05,6),m,80,(0,-.015,0),parent=e); lathe('drum',rnd([(.30,.20),(.335,.19),(.335,.03),(.36,.02),(.36,0)],.012),'brass',72,parent=e)
def pendant(x,y,z,r,m,tilt,H):
    """planets on brass rods"""
    e=link(bpy.data.objects.new('pend',None)); e.location=(x,y,z); e.rotation_euler=tilt; sphere('planet',r,(0,0,0),m,e,(1,1,.95),56)
    lathe('pring',[(r*1.42,.004),(r*1.95,.004),(r*1.97,0),(r*1.95,-.004),(r*1.42,-.004),(r*1.40,0),(r*1.42,.004)],'brass',120,parent=e); ring('pring2',r*2.08,0,.004,'brass',parent=e,n=120)
    tube('rod',[(x,y,z+r*.9),(x,y,H)],.006,'brass'); lathe('cap',rnd([(.0,z+r*1.12),(.03,z+r*1.08),(.05,z+r*.86),(.045,z+r*.82)],.006),'brass',40,(x,y,0))
def cocktail(x,y,z0,s=1):
    """a small table, a mushroom lamp, a drink somebody is coming back for"""
    z=z0+.60; lathe('ct',rnd([(0,z),(.27,z),(.285,z-.012),(.27,z-.03),(.03,z-.04),(.022,z-.1),(.022,z0+.05),(.20,z0+.015),(.21,z0)],.006),'brass',72,(x,y,0)); lathe('cg',[(0,z+.002),(.262,z+.002)],'lacquer',60,(x,y,0))
    lathe('gs',rnd([(.075,z+.002),(.078,z+.014),(.03,z+.03),(.016,z+.06),(.016,z+.20),(.03,z+.215)],.006),'brass',48,(x,y,0))
    n=26; lathe('shade',spline([(.035,z+.335),(.09,z+.325),(.135,z+.285),(.152,z+.235),(.150,z+.205),(.120,z+.212)],16).tolist(),'opal',n*6,(x,y,0),flute=lambda t,j:-.006*(1-abs(sin(t*n/2))**.6)); lathe('finial',rnd([(0,z+.365),(.012,z+.355),(.008,z+.342),(.036,z+.334)],.003),'brass',32,(x,y,0))
    coupe((x-.15*s,y-.12,z+.002)); 
def sconce(x,y,z,a):
    """a glass scallop on a brass stem, light up the velvet and down it"""
    e=link(bpy.data.objects.new('sconce',None)); e.location=(x,y,z); e.rotation_euler=(0,0,-a); n=9; nu=n*8+1; P=np.zeros((nu,14,3))
    for i in range(nu):
        u=-1+2*i/(nu-1); th=u*1.18; fl=.012*abs(sin(pi*n*(u+1)/2))**.6
        for j in range(14):
            v=j/13; r=.03+.235*v*(1-.10*u*u)+.010*v*abs(sin(pi*n*(u+1)/2)); P[i,j]=(r*sin(th),-.045-.085*sin(v*pi*.62)-fl*v,r*cos(th)*.98-.06)
    grid('shell',P,'shell',parent=e,uv=True); sphere('boss',.034,(0,-.06,-.065),'brass',e); tube('stem',[(0,-.055,-.07),(0,-.05,-.17),(0,-.02,-.24)],.010,'brass',parent=e); sphere('drop',.016,(0,-.02,-.25),'brass',e)
def build_room(H=4.2,R=7.0,nstools=6):
    room_materials(); D=-.36
    # floor, two brass-lipped steps, star inlays
    lathe('floor',[(0,D),(14,D)],'terrazzo',64)
    lathe('dais',rnd([(0,0),(2.55,0),(2.62,-.0),(2.62,-.055)],.01),'terrazzo',200); lathe('lip',rnd([(2.60,.004),(2.66,.004),(2.66,-.05),(2.60,-.05)],.008),'brass',200); lathe('risr',[(2.56,-.05),(2.56,-.18)],'lacquer',200)
    lathe('step',rnd([(2.5,-.18),(3.12,-.18),(3.14,-.235)],.01),'terrazzo',200); lathe('lip2',rnd([(3.10,-.176),(3.17,-.176),(3.17,-.225),(3.10,-.225)],.008),'brass',200); lathe('risr2',[(3.07,-.225),(3.07,D)],'lacquer',200)
    ring('dn',2.60,-.085,.016,'nP',n=260); ring('dn2',3.11,-.262,.016,'nA',n=260)
    rs=random.Random(11)
    for i in range(210):
        a=rs.uniform(0,2*pi); r=3.25+rs.random()**.7*7; S_=rs.choice([.05,.07,.07,.12,.2]); plate('fs',[star(S_,S_*.24,4)],.004,.0008,'brass',(r*sin(a),r*cos(a),D+.0005),(0,0,rs.uniform(0,.2)))
    for i in range(60): a=rs.uniform(0,2*pi); r=rs.uniform(1.0,2.5); S_=rs.choice([.035,.06]); plate('fs',[star(S_,S_*.24,4)],.004,.0008,'brass',(r*sin(a),r*cos(a),.0005),(0,0,0))
    # bays: lacquer walls with deep brass portholes on the galactic centre, one tube sunk in each frame
    nb=9; st=math.radians(22); ww,wh,wc,wr=2.10,2.05,2.03,.80; ol=lambda d,z:[(x,y,z+.078) for x,y in rrect(ww+2*d,wh+2*d,wr+d,18,(0,wc))]
    for i in range(nb):
        a=(i-(nb-1)/2)*st; wd=2*R*math.tan(st/2); e=link(bpy.data.objects.new('bay',None)); e.location=(R*sin(a),R*cos(a),0); e.rotation_euler=(pi/2,0,-a); z0,z1=D,H; hc=(z0+z1)/2
        plate('wall',[rrect(wd+.02,z1-z0,.001,2,(0,hc)),[(x,y) for x,y,_ in ol(.03,0)][::-1]],.16,.004,'walllacquer',parent=e)
        sweep('wfin',[ol(*q) for q in((.03,-.10),(.0,-.10),(-.012,-.06),(-.012,.045),(-.004,.062),(.012,.066),(.028,.060),(.034,.045))],'chrome',e)
        sweep('wfch',[ol(*q) for q in((.034,.045),(.040,.010),(.052,-.002),(.098,-.002),(.110,.010),(.116,.05))],'brass',e)
        sweep('wfout',[ol(*q) for q in((.116,.05),(.118,.098),(.126,.108),(.150,.110),(.166,.100),(.186,.070),(.206,.062),(.216,.048),(.218,.0))],'brass',e)
        tube('wf',ol(.075,.026),.0185,'nP',True,parent=e)
        for sx in(-1,1): tube('wm',[(sx*ww*.17,wc-wh/2,.05),(sx*ww*.17,wc+wh/2,.05)],.011,'brass',parent=e)
    for i in range(nb+1):
        a=(i-nb/2)*st; x,y=(R-.10)*sin(a),(R-.10)*cos(a)   # ribbed velvet pilasters with brass shoes and a shell of light
        lathe('pil',[(.21,D),(.21,H)],'roomvelvet',180,(x,y,0),flute=lambda t,j:-.022*(1-abs(math.sin(t*9))**.6))
        lathe('collar',rnd([(.20,3.235),(.285,3.245),(.285,3.285),(.262,3.30),(.262,3.80),(.285,3.815),(.285,3.855),(.20,3.865)],.008),'brass',144,(x,y,0),flute=lambda t,j:-.012*(1-abs(math.sin(t*12))**.6) if 8<j<30 else 0)
        for z,h in((D,.22),(H-.16,.16)): lathe('shoe',rnd([(.235,z),(.24,z+.02),(.24,z+h-.03),(.215,z+h)],.01),'brass',60,(x,y,0))
        q=(R-.34); sconce(q*sin(a),q*cos(a),2.10,a)
    # the riff, running round the cornice in a brass-lipped trough
    sw,lh,r0=.25,.084,.041; rc=R-.27; L_=sw*16*5; W=.040; wrap=lambda q,z,d=0:[((rc+d)*sin((x-L_/2)/rc),(rc+d)*cos((x-L_/2)/rc),z+y) for x,y in q]; z=3.355
    base=riff(RIFF*5,sw,lh,r0,0,5); seg=[max(1,int(math.dist(a,b)/.05)) for a,b in zip(base,base[1:])]
    def line(off): q=riff(RIFF*5,sw,lh,r0,off,5); return [(a[0]+(b[0]-a[0])*i/k,a[1]+(b[1]-a[1])*i/k) for (a,b),k in zip(zip(q,q[1:]),seg) for i in range(k)]
    grid('ctrough',np.array([wrap(line(o),z,d) for o,d in((-W,-.03),(-W+.004,.0),(-W+.012,.012),(W-.012,.012),(W-.004,0),(W,-.03))]).transpose(1,0,2),'walllacquer')
    for sg in(-1,1): tube('ctlip',wrap(line(sg*(W+.004)),z,-.03),.0065,'brass',res=2)
    for off,m in((-.0265,'nA'),(0,'nA'),(.0265,'nA')): tube('cor',wrap(line(off),z,-.008),.0088,m,res=3)
    lathe('frieze',[(rc+.04,3.27),(rc+.04,3.83)],'walllacquer',200); 
    for zz in(3.275,3.80): lathe('fbead',rnd([(rc+.05,zz-.03),(rc-.02,zz-.022),(rc-.035,zz),(rc-.02,zz+.022),(rc+.05,zz+.03)],.01),'brass',240)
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
    g=mat('gal',(0,0,0),1); t=g.node_tree; im=t.nodes.new('ShaderNodeTexImage'); im.image=bpy.data.images.load(A+'../art/galaxy.jpg'); b=t.nodes['Principled BSDF']; t.links.new(im.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=.68; b.inputs['Specular IOR Level'].default_value=0
    P=np.array([[(x,30-abs(x)*.12,z) for z in(-10,20)] for x in(-37,37)],float); o=grid('galaxy',P,g,uv=True)
    banquette(R-.62,-1.52,1.52,D,14)
    # the back bar: a ledge of bottles under the windows
    lathe('ledge',rnd([(R-.40,.555),(R-.40,.640),(R-.365,.650),(R-.02,.650)],.01),'brass',200); lathe('ledgel',[(R-.355,.652),(R-.13,.652)],'barlight',200); lathe('ledgem',[(R-.112,.65),(R-.112,.93)],'barback',200); bottles(R-.25,.655,-1.50,1.50)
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
        pr=spline([(0,.565),(.16,.57),(.225,.545),(.245,.49),(.235,.43),(.20,.40)],26); lathe('stool',[tuple(p) for p in pr],'roomvelvet',n*10,(x,y,0),flute=lambda t,j:-.012*(1-abs(math.sin(t*n/2))**.55)*min(1,j/8))
        lathe('sb',rnd([(.21,.405),(.225,.385),(.21,.365),(.05,.34),(.035,.30),(.035,.08),(.06,.04),(.20,.02),(.205,0)],.012),'brass',72,(x,y,0))
    # tables, chairs, and planets for lamps
    for a in(-1.12,-.60,.60,1.12): cocktail(5.05*sin(a),5.05*cos(a),D,1 if a>0 else -1)
    for a0,sg,f in((-.60,-1,.35),(-.60,1,-.2),(.60,-1,.2),(.60,1,-.35),(-1.12,-1,.3),(1.12,1,-.3)):   # each pair faces its table
        a=a0+sg*.148; r=4.86; x,y=r*sin(a),r*cos(a); tx,ty=5.05*sin(a0),5.05*cos(a0); tubchair(x,y,D,math.atan2(tx-x,-(ty-y))+f)
    for x,y,z,r,m,tl in((-2.45,4.6,2.62,.150,'planet',(.32,.22,0)),(-3.55,4.0,3.02,.095,'planet2',(-.2,.45,0)),(2.62,4.5,2.80,.120,'planet2',(.30,-.28,0)),(3.42,4.1,2.36,.165,'planet',(-.22,-.30,0))): pendant(x,y,z,r,m,tl,H)
def lights():
    area('table',(0,-.2,6.5),(0,0,.78),1.2,85,(1,.80,.58),spread=.62).visible_glossy=False
    area('fillL',(-5,-6,3.6),(0,0,.8),2.4,70,(1,.50,.30)); area('fillR',(5,-6,3.6),(0,0,.8),2.4,45,(1,.72,.5))
    area('dealer',(-1.3,-2.6,3.0),(0,0,1.4),.8,20,(1,.86,.7),spread=.6); area('hair',(1.0,2.2,3.4),(0,0,1.5),.5,40,(.8,1,.3),spread=.7)
    area('hand',(.1,-1.75,3.9),(0,-.95,.78),.35,9,(1,.84,.62),spread=.55).visible_glossy=False
    for sx in(-1,1): area('cove',(sx*5.4,3.4,.0),(sx*6.4,4.4,2.4),1.4,55,PER)
    for a in(-1.12,-.60,.60,1.12): area('pool',(4.75*sin(a),4.75*cos(a),1.75),(4.9*sin(a),4.9*cos(a),0),.16,15,(1,.62,.34),spread=2.0).visible_glossy=False
    for i in range(7):   # downlights that rake the velvet, one to a bay
        a=(i-3)*math.radians(22); area('down',(5.35*sin(a),5.35*cos(a),3.7),(6.25*sin(a),6.25*cos(a),.1),.22,26,(1,.68,.42),spread=.72).visible_glossy=False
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
