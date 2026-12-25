"""Sculpting kit for Sterling: distance fields on a numpy grid, blended like clay, then skinned.
Every surface comes out as one smooth pour with exact normals, which is what chrome needs.
Needs scikit-image and scipy:  uv pip install --python /opt/blender-venv/bin/python scikit-image scipy"""
import numpy as np, hashlib, os, bpy
F=np.float32
def smin(a,b,k):
    if k<=0: return np.minimum(a,b)
    h=np.maximum(k-np.abs(a-b),0)/k; return np.minimum(a,b)-h*h*h*k*(1/6.)
def smax(a,b,k): return -smin(-a,-b,k)
class Clay:
    def __init__(s,lo,hi,h):
        s.lo=np.array(lo,float); s.h=h; n=np.ceil((np.array(hi)-s.lo)/h).astype(int)+1; s.n=n
        s.ax=[(s.lo[i]+h*np.arange(n[i])).astype(F) for i in range(3)]; s.d=np.full(n,.05,F)
    def _win(s,lo,hi):
        i0=[max(0,int((lo[i]-s.lo[i])/s.h)) for i in range(3)]; i1=[min(s.n[i],int((hi[i]-s.lo[i])/s.h)+2) for i in range(3)]
        if any(b<=a for a,b in zip(i0,i1)): return None,None
        w=tuple(slice(a,b) for a,b in zip(i0,i1)); return w,(s.ax[0][w[0]][:,None,None],s.ax[1][w[1]][None,:,None],s.ax[2][w[2]][None,None,:])
    def _put(s,w,f,k,op):
        s.d[w]=smin(s.d[w],f,k) if op=='+' else smax(s.d[w],-f,k)
    # --- primitives
    def ell(s,c,r,k=.01,op='+',rot=None):
        c=np.array(c,float); r=np.array(r,float); m=max(r)+.02+k*1.5; w,X=s._win(c-m,c+m)
        if w is None: return s
        p=[X[i]-F(c[i]) for i in range(3)]
        if rot is not None: R=np.array(rot,F); p=[p[0]*R[0,j]+p[1]*R[1,j]+p[2]*R[2,j] for j in range(3)]
        a=np.sqrt(sum((p[i]/F(r[i]))**2 for i in range(3))); b=np.sqrt(sum((p[i]/F(r[i]**2))**2 for i in range(3)))+F(1e-6); s._put(w,a*(a-1)/b,k,op); return s
    def _cone(s,X,a,b,ra,rb):
        a=np.array(a,F); b=np.array(b,F); ba=b-a; l2=float(ba@ba)+1e-12; rr=ra-rb; a2=l2-rr*rr; il=1/l2
        p=[X[i]-a[i] for i in range(3)]; y=p[0]*ba[0]+p[1]*ba[1]+p[2]*ba[2]; z=y-F(l2)
        x2=sum((p[i]*F(l2)-ba[i]*y)**2 for i in range(3)); y2=y*y*F(l2); z2=z*z*F(l2)
        if a2<=0:   # one ball swallows the other
            c,r=(a,ra) if ra>rb else (b,rb); return np.sqrt(sum((X[i]-c[i])**2 for i in range(3)))-F(r)
        k=np.sign(rr)*rr*rr*x2; A=np.sign(z)*a2*z2>k; B=np.sign(y)*a2*y2<k
        return np.where(A,np.sqrt(x2+z2)*F(il)-F(rb),np.where(B,np.sqrt(x2+y2)*F(il)-F(ra),(np.sqrt(np.maximum(x2*F(a2*il),0))+y*F(rr))*F(il)-F(ra)))
    def chain(s,pts,rad,k=.01,op='+',inner=0):
        """a tapering worm through pts; inner blends its own joints"""
        pts=np.array(pts,float); rad=np.broadcast_to(np.array(rad,float),(len(pts),)); m=rad.max()+.012+k*1.5; w,X=s._win(pts.min(0)-m,pts.max(0)+m)
        if w is None: return s
        f=np.full(s.d[w].shape,.06,F); g=.008+k*1.5+inner       # each link only touches the clay near it
        for i in range(len(pts)-1):
            r=max(rad[i],rad[i+1])+g; v,_=s._win(np.minimum(pts[i],pts[i+1])-r,np.maximum(pts[i],pts[i+1])+r)
            if v is None: continue
            v=tuple(slice(max(p.start,q.start),min(p.stop,q.stop)) for p,q in zip(v,w)); x=(s.ax[0][v[0]][:,None,None],s.ax[1][v[1]][None,:,None],s.ax[2][v[2]][None,None,:])
            u=tuple(slice(a.start-b.start,a.stop-b.start) for a,b in zip(v,w)); f[u]=smin(f[u],s._cone(x,pts[i],pts[i+1],rad[i],rad[i+1]),inner)
        s._put(w,f,k,op); return s
    def box(s,c,half,r,k=.01,op='+',rot=None):
        c=np.array(c,float); m=float(np.linalg.norm(half))+r+.012+k*1.5; w,X=s._win(c-m,c+m)
        if w is None: return s
        p=[X[i]-F(c[i]) for i in range(3)]
        if rot is not None: R=np.array(rot,F); p=[p[0]*R[0,j]+p[1]*R[1,j]+p[2]*R[2,j] for j in range(3)]
        q=[np.abs(p[i])-F(half[i]-r) for i in range(3)]; s._put(w,np.sqrt(sum(np.maximum(v,0)**2 for v in q))+np.minimum(np.maximum(np.maximum(q[0],q[1]),q[2]),0)-F(r),k,op); return s
    # --- sampling and skinning
    def at(s,p,d=None):
        from scipy.ndimage import map_coordinates
        q=((np.asarray(p,float)-s.lo)/s.h).reshape(-1,3).T; return map_coordinates(s.d if d is None else d,q,order=1,mode='nearest').reshape(np.shape(p)[:-1])
    def front(s,x,z,d=None):
        """y of the first surface met coming from the viewer (-y) at each x,z"""
        x,z=np.broadcast_arrays(np.asarray(x,float),np.asarray(z,float)); y=s.ax[1]; P=np.stack([np.repeat(x[...,None],len(y),-1),np.broadcast_to(y,x.shape+(len(y),)),np.repeat(z[...,None],len(y),-1)],-1)
        v=s.at(P,d); i=np.argmax(v<0,-1); i=np.maximum(i,1); a=np.take_along_axis(v,(i-1)[...,None],-1)[...,0]; b=np.take_along_axis(v,i[...,None],-1)[...,0]; return y[i-1]+s.h*a/(a-b+1e-9)
    def skin(s,smooth=.8):
        from skimage import measure
        from scipy.ndimage import gaussian_filter
        d=gaussian_filter(s.d,smooth) if smooth else s.d; v,f,_,_=measure.marching_cubes(d,0.); v=v*s.h+s.lo; e=s.h*1.2; n=np.stack([s.at(v+np.eye(3)[i]*e,d)-s.at(v-np.eye(3)[i]*e,d) for i in range(3)],-1); n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9
        return v.astype(F),f[:,::-1].astype(np.int32) if _flip(v,f,n) else f.astype(np.int32),n.astype(F)
def _flip(v,f,n):
    a,b,c=v[f[:200,0]],v[f[:200,1]],v[f[:200,2]]; return (np.cross(b-a,c-a)*n[f[:200,0]]).sum()<0
def solid(name,skin,mats,parent=None,fmat=None):
    """numpy verts/faces/normals to a Blender object, fast"""
    v,f,n=skin; me=bpy.data.meshes.new(name); me.vertices.add(len(v)); me.vertices.foreach_set('co',v.ravel()); me.loops.add(f.size); me.loops.foreach_set('vertex_index',f.ravel()); me.polygons.add(len(f)); me.polygons.foreach_set('loop_start',np.arange(0,f.size,3,dtype=np.int32))
    for m in mats: me.materials.append(m)
    if fmat is not None: me.polygons.foreach_set('material_index',np.asarray(fmat,np.int32))
    me.update(calc_edges=True); me.polygons.foreach_set('use_smooth',np.ones(len(f),bool)); me.normals_split_custom_set_from_vertices(n.tolist())
    o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o)
    if parent: o.parent=parent
    return o
CACHE=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'renders','cache')
def cached(key,make):
    """keep slow sculpts between runs; key is anything with a stable repr"""
    os.makedirs(CACHE,exist_ok=True); p=os.path.join(CACHE,hashlib.md5(repr(key).encode()).hexdigest()+'.npz')
    if os.path.exists(p):
        z=np.load(p,allow_pickle=False); return [z[k] for k in z.files]
    out=make(); np.savez(p,*out); return list(out)
