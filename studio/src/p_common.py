"""Shared bench for the props (cards, emblems, chips, frames, keys, prize). Needs three more packages: uv pip install scipy shapely scikit-image
Unit: 1.0 = 1000 output pixels unless a script says otherwise. Every prop is lit from the upper left."""
import sys, os, json
from lib import *
from scipy.spatial import cKDTree
ART=os.path.abspath(A+'../art')+'/'; REN=A+'renders/'
# ---------- fast heightfields: distance to lines and to outlines
def seg_dense(l,step=.0012,closed=False):
    l=list(l); l=l+[l[0]] if closed else l; return np.array(dense(l,step))
def dist(lines,X,Y,k=.06):
    """distance from each point to the nearest of a set of polylines (capped at k)"""
    t=cKDTree(np.vstack(lines)); d,_=t.query(np.c_[X.ravel(),Y.ravel()],distance_upper_bound=k); return np.minimum(d,k).reshape(X.shape)
def inside(poly,X,Y):
    p=np.asarray(poly); q=np.roll(p,-1,0); c=np.zeros(X.shape,bool)
    for (x0,y0),(x1,y1) in zip(p,q):
        if y0==y1: continue
        m=(y0>Y)!=(y1>Y); c^=m&(X<(x1-x0)*(Y-y0)/(y1-y0)+x0)
    return c
def sdf(poly,X,Y,cap=2.):
    d=dist([seg_dense(poly,closed=True)],X,Y,cap); return np.where(inside(poly,X,Y),-d,d)
def smooth(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def groove(d,w,dep,wall=.45):
    """U channel: flat floor, sloped walls, softened lip. d distance from its centre line, w half width"""
    return -dep*(1-smooth(w*(1-wall),w,d))
def fgrid(name,P,m,parent=None,smooth_=True,extra=()):
    """extra: (material, mask) pairs, each mask the shape of the grid; later ones win"""
    n,k,_=P.shape; me=bpy.data.meshes.new(name); me.vertices.add(n*k); me.vertices.foreach_set('co',P.reshape(-1).astype(np.float32))
    i,j=np.meshgrid(np.arange(n-1),np.arange(k-1),indexing='ij'); a=(i*k+j).ravel(); f=np.stack([a,a+k,a+k+1,a+1],1).ravel().astype(np.int32); c=(n-1)*(k-1)
    me.loops.add(4*c); me.loops.foreach_set('vertex_index',f); me.polygons.add(c); me.polygons.foreach_set('loop_start',np.arange(c,dtype=np.int32)*4); me.polygons.foreach_set('use_smooth',[smooth_]*c)
    me.update(calc_edges=True); me.materials.append(M[m] if isinstance(m,str) else m); o=link(bpy.data.objects.new(name,me))
    if extra:
        ix=np.zeros((n-1,k-1),np.int32)
        for q,(e,ms) in enumerate(extra): me.materials.append(M[e] if isinstance(e,str) else e); ix[ms[:-1,:-1]]=q+1
        me.polygons.foreach_set('material_index',ix.ravel())
    if parent: o.parent=parent
    return o
def rpoly(pts,r,n=10):
    out=[]; k=len(pts)
    for i in range(k):
        a,b,c=Vector(pts[i-1]),Vector(pts[i]),Vector(pts[(i+1)%k]); q=min(r,(a-b).length*.48,(c-b).length*.48); p,s=b+(a-b).normalized()*q,b+(c-b).normalized()*q
        for j in range(n+1): t=j/n; w=(1-t)**2*p+2*t*(1-t)*b+t*t*s; out.append((w.x,w.y))
    return out
def circ(r,x=0,y=0,n=120): return [(x+r*cos(2*pi*i/n),y+r*sin(2*pi*i/n)) for i in range(n)]
def hexa(r,rot=pi/2): return [(r*cos(rot+i*pi/3),r*sin(rot+i*pi/3)) for i in range(6)]
def move(l,x,y): return [(a+x,b+y) for a,b in l]
def empty(name='e',parent=None,loc=(0,0,0),rot=(0,0,0)):
    o=link(bpy.data.objects.new(name,None)); o.location=loc; o.rotation_euler=rot
    if parent: o.parent=parent
    return o
def offset(poly,e):
    from shapely.geometry import Polygon
    return list(Polygon(poly).buffer(e,quad_segs=24).exterior.coords)[:-1]
# ---------- neon: a glass tube with gas in it. Skin holds the category colour, the core runs hot, the glass still takes a highlight
NEON=dict(film=dict(skin=(1.0,.105,.004),core=(1.0,.29,.04),s=1.75),product=dict(skin=(.56,.95,.004),core=(.80,1.0,.10),s=1.5),pop=dict(skin=(.66,.115,1.0),core=(.86,.40,1.0),s=2.1),house=dict(skin=(1.0,.60,.30),core=(1.0,.86,.66),s=2.3))
def neon(cat,k=1.0,throw=1.0,name=None,coat=1.,core=.34):
    c=NEON[cat]; m=mat(name or f'neon_{cat}_{k}',(0,0,0),.12,0,Coat_Weight=coat,Coat_Roughness=.04,Specular_IOR_Level=.5*coat); t=m.node_tree; N=t.nodes.new; L=t.links.new; b=t.nodes['Principled BSDF']; s=c['s']*k
    lw=N('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.5; lp=N('ShaderNodeLightPath')
    cr=N('ShaderNodeMapRange'); cr.interpolation_type='SMOOTHSTEP'; cr.inputs[1].default_value=.02; cr.inputs[2].default_value=core; cr.inputs[3].default_value=1; cr.inputs[4].default_value=0; L(lw.outputs['Facing'],cr.inputs[0])
    cm=N('ShaderNodeMix'); cm.data_type='RGBA'; cm.inputs[6].default_value=(*c['skin'],1); cm.inputs[7].default_value=(*c['core'],1); L(cr.outputs[0],cm.inputs[0]); L(cm.outputs[2],b.inputs['Emission Color'])
    st=N('ShaderNodeMapRange'); st.inputs[1].default_value=0; st.inputs[2].default_value=1; st.inputs[3].default_value=s*.42; st.inputs[4].default_value=s*.95; L(cr.outputs[0],st.inputs[0])
    mx=N('ShaderNodeMix'); mx.data_type='FLOAT'; mx.inputs[3].default_value=s*5.5*throw; L(lp.outputs['Is Diffuse Ray'],mx.inputs[0]); L(st.outputs[0],mx.inputs[2]); L(mx.outputs[0],b.inputs['Emission Strength'])
    if not coat:                                    # bare gas: no reflection of its own bed, so the skin stays saturated
        e=N('ShaderNodeEmission'); L(cm.outputs[2],e.inputs[0]); L(mx.outputs[0],e.inputs[1]); L(e.outputs[0],t.nodes['Material Output'].inputs[0])
    return m
def begin(thr=.03,world=.4):
    s=reset(); materials(); chromeworld(world); s.cycles.adaptive_threshold=thr; return s
def ortho(scale,loc=(0,0,4),target=(0,0,0)):
    c=camera(loc,target,50); c.data.type='ORTHO'; c.data.ortho_scale=scale
    if tuple(target[:2])==tuple(loc[:2]): c.rotation_euler=(0,0,0)
    return c
def shoot(path,w,h,samples,alpha=False,pct=100):
    s=bpy.context.scene; s.render.film_transparent=alpha; s.render.image_settings.color_mode='RGBA' if alpha else 'RGB'; render(path,round(w*pct/100),round(h*pct/100),samples)
def args():
    """script.py [what,what|all] [draft|final]"""
    w=sys.argv[1] if len(sys.argv)>1 else 'all'; q=sys.argv[2] if len(sys.argv)>2 else 'draft'; return (None if w=='all' else w.split(',')),q=='final'
