"""Mix light groups in linear light, put the result through the AgX view, finish and export."""
import os, glob, sys, numpy as np, PyOpenColorIO as ocio
from PIL import Image
from scipy.ndimage import gaussian_filter
S=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'; ART=S+'../art/'; R=S+'renders/'
PER=np.array((1.0,.128,.008)); ABS=np.array((.52,1.0,.012)); ORC=np.array((.50,.09,1.0)); CHA=np.array((1.0,.66,.33))
_p=None
def agx(a,look='AgX - Medium High Contrast'):
    global _p
    if _p is None:
        c=ocio.Config.CreateFromFile(glob.glob(os.path.join(sys.prefix,'lib/python*/site-packages/bpy/*/datafiles/colormanagement/config.ocio'))[0])
        _p=c.getProcessor(ocio.GroupTransform([ocio.LookTransform(src='Linear Rec.709',dst='Linear Rec.709',looks=look),ocio.DisplayViewTransform(src='Linear Rec.709',display='sRGB',view='AgX')])).getDefaultCPUProcessor()
    b=np.ascontiguousarray(np.clip(a,0,None).astype(np.float32)); _p.applyRGB(b); return np.clip(b,0,1)
def blur(a,s): return np.stack([gaussian_filter(a[...,i],s,mode='nearest') for i in range(a.shape[-1])],-1) if a.ndim==3 else gaussian_filter(a,s,mode='nearest')
def load(p): z=np.load(p); return {k:z[k].astype(np.float32) for k in z.files}
def tint(a,col): return a*np.asarray(col,np.float32)
def straight(rgb,al): return np.where(al[...,None]>1e-4,rgb/np.maximum(al[...,None],1e-4),0)
def chroma(img,k,w=None):
    """push colour away from grey by k where w says so; keeps neon the colour of its category instead of salmon"""
    y=img@np.array([.299,.587,.114],np.float32); o=y[...,None]+(img-y[...,None])*(1+(k if w is None else k*w[...,None])); return np.clip(o,0,1)
def tight_bloom(lin,s,amt):
    hi=np.clip(lin-.9,0,4); return lin+blur(hi,s)*amt+blur(hi,s*3.2)*amt*.45
def pil(rgb,al=None):
    a=np.clip(np.nan_to_num(rgb),0,1); a=np.concatenate([a,np.clip(al,0,1)[...,None]],-1) if al is not None else a
    return Image.fromarray((a*255+.5).astype(np.uint8))
def fit(im,name,kb,q0=86,qmin=58,aq=90,**k):
    """save WebP at the best quality that keeps the size budget: bisect with quick encodes, then one careful one"""
    import io
    def enc(q,m): b=io.BytesIO(); im.save(b,'WEBP',quality=q,alpha_quality=aq,method=m,**k); return b.getvalue()
    lo,hi=qmin,q0; best=enc(q0,4)
    if len(best)>kb*1000:
        while hi-lo>2:
            m=(lo+hi)//2; lo,hi=(m,hi) if len(enc(m,4))<=kb*1000 else (lo,m)
        q0=lo
    b=enc(q0,6)
    if len(b)>kb*1000: q0-=3; b=enc(q0,6)
    open(ART+name,'wb').write(b); print(name,im.size,'q',q0,len(b)//1000,'KB','OVER BUDGET' if len(b)>kb*1000 else '',flush=True)
def jobs(fns):
    """run exports side by side, one process each, never more than there are cores"""
    import multiprocessing as mp; ctx=mp.get_context('fork'); live=[]
    for f in fns:
        while len([p for p in live if p.is_alive()])>=os.cpu_count(): 
            import time; time.sleep(.05)
        p=ctx.Process(target=f); p.start(); live.append(p)
    for p in live: p.join()
    assert all(p.exitcode==0 for p in live),'an export failed'
