import bpy, math, numpy as np, random
from mathutils import Vector, Matrix, Euler
import os; A=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'   # the studio folder
os.makedirs(A+"renders",exist_ok=True)
PER=(1.0,.105,.006); ABS=(.52,1.0,.012); ORC=(.50,.09,1.0); CHA=(1.0,.66,.33)
sin,cos,pi=math.sin,math.cos,math.pi
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene
    s.render.engine='CYCLES'; c=s.cycles; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'
    c.max_bounces=9; c.glossy_bounces=6; c.diffuse_bounces=2; c.transmission_bounces=6; c.caustics_reflective=False; c.caustics_refractive=False
    c.sample_clamp_indirect=6; c.blur_glossy=.4; c.use_adaptive_sampling=True; c.adaptive_threshold=.015
    s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'
    w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.004,.002,.005,1)
    return s
def link(o): bpy.context.scene.collection.objects.link(o); return o
def mat(name,color=(.5,.5,.5),rough=.3,metal=0,**k):
    m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*color,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    for a,v in k.items(): b.inputs[a.replace('_',' ')].default_value=v if not isinstance(v,tuple) or len(v)==4 else (*v,1)
    return m
def wear(m,lo,hi,scale=6,bump=0,bscale=200,stretch=(1,1,1),detail=6):
    """noise-driven roughness: smears, prints, polish marks"""
    t=m.node_tree; b=t.nodes['Principled BSDF']; tc=t.nodes.new('ShaderNodeTexCoord'); mp=t.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=stretch
    n=t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=scale; n.inputs['Detail'].default_value=detail; n.inputs['Roughness'].default_value=.65
    r=t.nodes.new('ShaderNodeMapRange'); r.inputs[1].default_value=.35; r.inputs[2].default_value=.7; r.inputs[3].default_value=lo; r.inputs[4].default_value=hi
    t.links.new(tc.outputs['Object'],mp.inputs[0]); t.links.new(mp.outputs[0],n.inputs['Vector']); t.links.new(n.outputs[0],r.inputs[0]); t.links.new(r.outputs[0],b.inputs['Roughness'])
    if bump:
        n2=t.nodes.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=bscale; bp=t.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump; bp.inputs['Distance'].default_value=.002
        t.links.new(mp.outputs[0],n2.inputs['Vector']); t.links.new(n2.outputs[0],bp.inputs['Height']); t.links.new(bp.outputs[0],b.inputs['Normal'])
    return m
def emit(name,col,s,see=.42):
    """neon keeps its colour to the eye, has a hot core and a cooler skin, and still throws real light"""
    m=mat(name,(0,0,0),.4); t=m.node_tree; N=t.nodes.new; L=t.links.new; b=t.nodes['Principled BSDF']
    lp=N('ShaderNodeLightPath'); lw=N('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.5
    fr=N('ShaderNodeMapRange'); fr.inputs[1].default_value=.10; fr.inputs[2].default_value=.62; fr.inputs[3].default_value=s*see*1.75; fr.inputs[4].default_value=s*see*.62; fr.interpolation_type='SMOOTHSTEP'; L(lw.outputs['Facing'],fr.inputs[0])
    mx=N('ShaderNodeMix'); mx.data_type='FLOAT'; mx.inputs[3].default_value=s*1.15; L(lp.outputs['Is Diffuse Ray'],mx.inputs[0]); L(fr.outputs[0],mx.inputs[2]); L(mx.outputs[0],b.inputs['Emission Strength'])
    cr=N('ShaderNodeMapRange'); cr.inputs[1].default_value=.06; cr.inputs[2].default_value=.45; cr.inputs[3].default_value=.55; cr.inputs[4].default_value=0; L(lw.outputs['Facing'],cr.inputs[0])
    cm=N('ShaderNodeMix'); cm.data_type='RGBA'; cm.inputs[6].default_value=(*col,1); cm.inputs[7].default_value=(1,min(1,col[1]*1.9+.07),min(1,col[2]+.035),1) if col[0]>.9 else (min(1,col[0]+.25),max(col[1],.45),min(1,col[2]+.12),1); L(cr.outputs[0],cm.inputs[0]); L(cm.outputs[2],b.inputs['Emission Color']); return m
M={}
def materials():
    M['chrome']=wear(mat('chrome',(.86,.84,.86),.05,1),.03,.13,5)
    M['chromeclean']=wear(mat('chromeclean',(.9,.88,.9),.04,1),.02,.07,9)
    M['brass']=wear(mat('brass',(.86,.58,.27),.16,1),.12,.3,9)
    M['lacquer']=wear(mat('lacquer',(.010,.004,.010),.06,0,Coat_Weight=1.,Coat_Roughness=.02,Specular_IOR_Level=.7),.04,.2,3)
    M['smoke']=wear(mat('smoke',(.30,.215,.20),.04,1),.015,.09,2)
    M['darkmirror']=mat('darkmirror',(.42,.33,.34),.03,1)
    M['velvet']=wear(mat('velvet',(.085,.008,.045),.9,0,Sheen_Weight=.5,Sheen_Roughness=.3,Sheen_Tint=(1,.22,.42)),.75,1,14,.5,900)
    M['velvetjacket']=wear(mat('velvetj',(.060,.006,.042),.9,0,Sheen_Weight=.55,Sheen_Roughness=.28,Sheen_Tint=(1,.28,.5)),.75,1,30,.4,1600)
    M['satin']=mat('satin',(.010,.004,.011),.34,0,Specular_IOR_Level=.6)
    M['pearl']=wear(mat('pearl',(.60,.51,.43),.45,0,Sheen_Weight=.3),.4,.6,20)
    M['ivory']=wear(mat('ivory',(.80,.70,.56),.3,0,Coat_Weight=.5),.25,.45,20)
    M['absatin']=mat('absatin',(.26,.42,.008),.32,0,Sheen_Weight=.2)
    M['persatin']=mat('persatin',(.8,.12,.02),.3)
    M['orchid']=mat('orchid',(.36,.1,.6),.3)
    M['rubber']=mat('rubber',(.01,.008,.012),.5)
    M['glass']=mat('glass',(1,.97,.93),.02,0,Transmission_Weight=1.,IOR=1.45)
    M['amberglass']=mat('amberglass',(1,.45,.12),.02,0,Transmission_Weight=1.,IOR=1.36)
    M['nP']=emit('nP',PER,3.4); M['nA']=emit('nA',ABS,1.9); M['nO']=emit('nO',ORC,3.4); M['nC']=emit('nC',CHA,4)
    M['nPs']=emit('nPs',PER,2.2); M['nAs']=emit('nAs',ABS,1.5)
    M['inlay']=mat('inlay',(.95,.74,.45),.3,.6,Emission_Color=(1,.62,.28),Emission_Strength=.22)
    M['terrazzo']=terrazzo()
    return M
def terrazzo(scale=19):
    m=mat('terrazzo',(.02,.01,.02),.1,0,Coat_Weight=.6,Coat_Roughness=.03); t=m.node_tree; b=t.nodes['Principled BSDF']; N=t.nodes.new; L=t.links.new
    tc=N('ShaderNodeTexCoord'); out=None
    base=(.022,.010,.022,1)
    for sc,cols,th in ((scale,[(.022,.01,.022),(.24,.17,.13),(.10,.02,.055),(.34,.12,.03),(.05,.03,.05)],.10),(scale*3.2,[(.022,.01,.022),(.36,.28,.21),(.2,.05,.1),(.022,.01,.022),(.6,.4,.16)],.16)):
        v=N('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=sc; v2=N('ShaderNodeTexVoronoi'); v2.feature='DISTANCE_TO_EDGE'; v2.inputs['Scale'].default_value=sc
        L(tc.outputs['Object'],v.inputs['Vector']); L(tc.outputs['Object'],v2.inputs['Vector'])
        sp=N('ShaderNodeSeparateColor'); L(v.outputs['Color'],sp.inputs[0]); r=N('ShaderNodeValToRGB'); r.color_ramp.interpolation='CONSTANT'
        e=r.color_ramp.elements; e[0].color=(*cols[0],1); e[1].position=.42; e[1].color=(*cols[1],1)
        for i,c in enumerate(cols[2:]): x=e.new(.6+i*.14); x.color=(*c,1)
        L(sp.outputs[0],r.inputs[0]); gt=N('ShaderNodeMath'); gt.operation='GREATER_THAN'; gt.inputs[1].default_value=th; L(v2.outputs['Distance'],gt.inputs[0])
        mx=N('ShaderNodeMix'); mx.data_type='RGBA'; L(gt.outputs[0],mx.inputs[0]); 
        if out: L(out,mx.inputs[6])
        else: mx.inputs[6].default_value=base
        if out:
            big=N('ShaderNodeMath'); big.operation='MULTIPLY'; g3=N('ShaderNodeMath'); g3.operation='GREATER_THAN'; g3.inputs[1].default_value=.55; L(sp.outputs[1],g3.inputs[0]); L(gt.outputs[0],big.inputs[0]); L(g3.outputs[0],big.inputs[1]); L(big.outputs[0],mx.inputs[0])
        L(r.outputs[0],mx.inputs[7]); out=mx.outputs[2]
    L(out,b.inputs['Base Color'])
    n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1.7; n.inputs['Detail'].default_value=8; mr=N('ShaderNodeMapRange'); mr.inputs[1].default_value=.35; mr.inputs[2].default_value=.7; mr.inputs[3].default_value=.05; mr.inputs[4].default_value=.22
    L(tc.outputs['Object'],n.inputs['Vector']); L(n.outputs[0],mr.inputs[0]); L(mr.outputs[0],b.inputs['Roughness'])
    return m
# ---------- geometry
def mesh(name,v,f,m,smooth=True,parent=None):
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(map(float,p)) for p in v],[],f); me.update(); o=link(bpy.data.objects.new(name,me))
    if m: me.materials.append(M[m] if isinstance(m,str) else m)
    if smooth: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    if parent: o.parent=parent
    return o
def grid(name,P,m,wu=False,wv=False,parent=None,uv=False,capv=False,smooth=True):
    n,k,_=P.shape; f=[]
    for i in range(n if wu else n-1):
        for j in range(k if wv else k-1):
            a,b=(i+1)%n,(j+1)%k; f.append((i*k+j,a*k+j,a*k+b,i*k+b))
    if capv: f+= [tuple(range(k)),tuple(range((n-1)*k+k-1,(n-1)*k-1,-1))]
    o=mesh(name,P.reshape(-1,3),f,m,smooth,parent)
    if uv:
        l=o.data.uv_layers.new(); 
        for p in o.data.polygons:
            for li in p.loop_indices:
                vi=o.data.loops[li].vertex_index; l.data[li].uv=((vi//k)/(n-1),(vi%k)/(k-1))
    return o
def lathe(name,prof,m,seg=128,loc=(0,0,0),parent=None,flute=None,close=False):
    """prof: [(r,z)], flute(theta,i)->extra radius"""
    P=np.zeros((seg,len(prof),3))
    for i in range(seg):
        t=2*pi*i/seg
        for j,(r,z) in enumerate(prof):
            rr=r+(flute(t,j) if flute else 0); P[i,j]=(rr*cos(t)+loc[0],rr*sin(t)+loc[1],z+loc[2])
    return grid(name,P,m,wu=True,wv=close,parent=parent)
def rnd(prof,r=.01,n=4):
    """round every corner of an open (r,z) profile"""
    out=[prof[0]]
    for a,b,c in zip(prof,prof[1:],prof[2:]):
        A_,B,C=map(lambda q:Vector(q),(a,b,c)); d1=(A_-B); d2=(C-B); q=min(r,d1.length*.45,d2.length*.45)
        if q<1e-6: out.append(b); continue
        p,s=B+d1.normalized()*q,B+d2.normalized()*q
        for i in range(n+1):
            t=i/n; w=(1-t)**2*p+2*t*(1-t)*B+t*t*s; out.append((w.x,w.y))
    out.append(prof[-1]); return out
def tube(name,pts,rad,m,cyclic=False,radii=None,parent=None,res=4,caps=True):
    c=bpy.data.curves.new(name,'CURVE'); c.dimensions='3D'; c.bevel_depth=rad; c.bevel_resolution=res; c.use_fill_caps=caps
    s=c.splines.new('POLY'); s.points.add(len(pts)-1)
    for i,p in enumerate(pts): s.points[i].co=(*map(float,p),1); s.points[i].radius=radii[i] if radii is not None else 1
    s.use_cyclic_u=cyclic; s.use_smooth=True; c.materials.append(M[m] if isinstance(m,str) else m); o=link(bpy.data.objects.new(name,c))
    if parent: o.parent=parent
    return o
def ring(name,R,z,rad,m,parent=None,n=180,c=(0,0),a0=0,a1=2*pi):
    cy=a1-a0>6.28; return tube(name,[(c[0]+R*cos(a0+(a1-a0)*i/(n if cy else n-1)),c[1]+R*sin(a0+(a1-a0)*i/(n if cy else n-1)),z) for i in range(n)],rad,m,cy,parent=parent)
def spline(pts,n=60):
    p=np.array(pts,float); p=np.vstack([2*p[0]-p[1],p,2*p[-1]-p[-2]]); out=[]; k=len(pts)-1
    for i in range(n):
        u=i/(n-1)*k; j=min(int(u),k-1); t=u-j; a,b,c,d=p[j:j+4]
        out.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    return np.array(out)
def box(name,size,loc,m,bev=.01,rot=(0,0,0),parent=None,seg=3):
    x,y,z=[q/2 for q in size]; v=[(a,b,c) for a in(-x,x) for b in(-y,y) for c in(-z,z)]
    o=mesh(name,v,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m,False,parent); o.location=loc; o.rotation_euler=rot
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=seg; b.limit_method='NONE'; o.data.polygons.foreach_set('use_smooth',[True]*6); w=o.modifiers.new('w','WEIGHTED_NORMAL')
    return o
def sphere(name,r,loc,m,parent=None,scale=(1,1,1),seg=40):
    P=np.array([[(r*scale[0]*sin(pi*j/(seg//2))*cos(2*pi*i/seg)+loc[0],r*scale[1]*sin(pi*j/(seg//2))*sin(2*pi*i/seg)+loc[1],r*scale[2]*cos(pi*j/(seg//2))+loc[2]) for j in range(seg//2+1)] for i in range(seg)]); return grid(name,P[:,::-1],m,wu=True,parent=parent)
def rrect(w,h,r,n=10,c=(0,0)):
    out=[]
    for cx,cy,a in ((w/2-r,h/2-r,0),(-w/2+r,h/2-r,pi/2),(-w/2+r,-h/2+r,pi),(w/2-r,-h/2+r,1.5*pi)):
        for i in range(n+1): t=a+pi/2*i/n; out.append((c[0]+cx+r*cos(t),c[1]+cy+r*sin(t)))
    return out
def plate(name,loops,thick,bev,m,loc=(0,0,0),rot=(0,0,0),parent=None,seg=3):
    """flat extruded plate from 2D outlines; inner loops are holes"""
    c=bpy.data.curves.new(name,'CURVE'); c.dimensions='2D'; c.fill_mode='BOTH'; c.extrude=max(thick/2-bev,1e-5); c.bevel_depth=bev; c.bevel_resolution=seg; c.offset=-bev
    for l in loops:
        s=c.splines.new('POLY'); s.points.add(len(l)-1)
        for i,p in enumerate(l): s.points[i].co=(p[0],p[1],0,1)
        s.use_cyclic_u=True
    c.materials.append(M[m] if isinstance(m,str) else m); o=link(bpy.data.objects.new(name,c)); o.location=loc; o.rotation_euler=rot
    if parent: o.parent=parent
    return o
FONTS={}
def text(name,s,font,size,m,ext=.002,bev=.0005,loc=(0,0,0),rot=(0,0,0),parent=None,align='CENTER'):
    c=bpy.data.curves.new(name,'FONT'); c.body=s
    if font not in FONTS: FONTS[font]=bpy.data.fonts.load(A+'fonts/'+font+'.ttf')
    c.font=FONTS[font]; c.size=size; c.extrude=ext; c.bevel_depth=bev; c.align_x=align; c.align_y='CENTER'; c.materials.append(M[m] if isinstance(m,str) else m)
    o=link(bpy.data.objects.new(name,c)); o.location=loc; o.rotation_euler=rot
    if parent: o.parent=parent
    return o
def star(R,r,n=4,a=pi/2):
    return [((R if i%2==0 else r)*cos(a+pi*i/n),(R if i%2==0 else r)*sin(a+pi*i/n)) for i in range(2*n)]
# ---------- the riff: one sixteen-step bassline that every groove in the building follows
RIFF=[0,0,2,2,1,3,3,0,0,1,1,4,2,2,1,0]
def riff(levels,sw,lh,r0,off=0,n=6,closed=True,x0=0):
    v=[(x0,levels[0]*lh)]
    for i in range(1,len(levels)):
        if levels[i]!=levels[i-1]: v+=[(x0+i*sw,levels[i-1]*lh),(x0+i*sw,levels[i]*lh)]
    v.append((x0+len(levels)*sw,levels[-1]*lh))
    # offset (left positive) then fillet concentric corners
    V=[Vector(p) for p in v]; out=[V[0]+Vector((0,off))]
    for a,b,c in zip(V,V[1:],V[2:]):
        d1=(b-a).normalized(); d2=(c-b).normalized(); n1=Vector((-d1.y,d1.x)); n2=Vector((-d2.y,d2.x)); turn=d1.x*d2.y-d1.y*d2.x
        q=b+n1*off+n2*off; r=max(r0-off*turn,1e-4); p=q-d1*r; ctr=p+(n1*turn)*r
        for i in range(n+1):
            t=i/n*pi/2; out.append(ctr-n1*turn*r*cos(t)+d1*r*sin(t))
    out.append(V[-1]+Vector((0,off))); return [(p.x,p.y) for p in out]
def dense(p,step):
    out=[p[0]]
    for a,b in zip(p,p[1:]):
        d=math.dist(a,b); k=max(1,int(d/step)); out+=[(a[0]+(b[0]-a[0])*i/k,a[1]+(b[1]-a[1])*i/k) for i in range(1,k+1)]
    return out
def area(name,loc,target,size,power,col,sy=None,cam=False,spread=None):
    l=bpy.data.lights.new(name,'AREA'); l.energy=power; l.color=col; l.size=size
    if sy: l.shape='RECTANGLE'; l.size_y=sy
    if spread: l.spread=spread
    o=link(bpy.data.objects.new(name,l)); o.location=loc; o.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); o.visible_camera=cam; return o
def camera(loc,target,lens,focus=None,f=2.8,shift=(0,0),roll=0):
    c=bpy.data.cameras.new('cam'); o=link(bpy.data.objects.new('cam',c)); o.location=loc; q=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y'); o.rotation_euler=(q@Euler((0,0,roll)).to_quaternion()).to_euler(); c.lens=lens; c.shift_x,c.shift_y=shift; c.clip_end=200
    if focus is not None: c.dof.use_dof=True; c.dof.focus_distance=(Vector(focus)-Vector(loc)).length if hasattr(focus,'__len__') else focus; c.dof.aperture_fstop=f
    bpy.context.scene.camera=o; return o
def render(path,w,h,samples,fast=False):
    s=bpy.context.scene; s.render.resolution_x=w; s.render.resolution_y=h; s.cycles.samples=samples; s.render.filepath=path; s.render.image_settings.file_format='PNG'
    import time; t=time.time(); bpy.ops.render.render(write_still=True); print('RENDERED',path,round(time.time()-t,1),flush=True)

def chromeworld(st=.55):
    """airbrushed horizon, seen only by reflections"""
    w=bpy.context.scene.world; t=w.node_tree; N=t.nodes.new; L=t.links.new; tc=N('ShaderNodeTexCoord'); sp=N('ShaderNodeSeparateXYZ'); L(tc.outputs['Generated'],sp.inputs[0]); mr=N('ShaderNodeMapRange'); mr.inputs[1].default_value=-1; L(sp.outputs[2],mr.inputs[0]); r=N('ShaderNodeValToRGB'); e=r.color_ramp.elements
    e[0].position=0; e[0].color=(.010,.003,.012,1); e[1].position=1; e[1].color=(.02,.012,.03,1)
    for p,c in((.40,(.030,.006,.030)),(.485,(.16,.03,.05)),(.50,(1.0,.50,.26)),(.53,(.95,.72,.55)),(.62,(.42,.27,.33)),(.78,(.10,.06,.11))): x=e.new(p); x.color=(*c,1)
    L(mr.outputs[0],r.inputs[0]); lp=N('ShaderNodeLightPath'); m=N('ShaderNodeMath'); m.operation='MULTIPLY'; m.inputs[1].default_value=st; L(lp.outputs['Is Glossy Ray'],m.inputs[0]); b=t.nodes['Background']; L(r.outputs[0],b.inputs[0]); L(m.outputs[0],b.inputs[1])
