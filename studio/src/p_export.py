"""Renders to finished WebP: tight bloom, colour trim, size budget. import export() or run: p_export.py"""
import os, io, sys
import numpy as np
from PIL import Image, ImageFilter
S=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'; REN=S+'renders/'; ART=os.path.abspath(S+'../art')+'/'
def blur(a,r): return np.asarray(Image.fromarray(np.clip(a*255,0,255).astype('uint8')).filter(ImageFilter.GaussianBlur(r)),float)/255
def bloom(rgb,alpha=None,amt=.35,th=.62,radii=((.0035,1.),(.011,.6)),width=None):
    """light bleeding in the lens. With alpha it only lands on the object: nothing is baked past the edge"""
    w=width or rgb.shape[1]; a=1 if alpha is None else alpha[...,None]; hi=np.clip((rgb*a-th)/(1-th),0,1)*np.where(rgb.max(-1,keepdims=True)>0,1,0)
    sat=(rgb.max(-1,keepdims=True)-rgb.min(-1,keepdims=True)); hi=hi+np.clip(rgb*a-.45,0,1)*sat*.8
    for r,k in radii: g=blur(np.clip(hi,0,1),max(.6,w*r)); rgb=1-(1-rgb)*(1-np.clip(g*k*amt,0,1))
    return rgb
def grade(rgb,sat=1.12,lift=.20):
    """undo the film curve's fade on saturated colour, so persimmon lands on persimmon"""
    l=(rgb*(.2126,.7152,.0722)).sum(-1,keepdims=True); rgb=np.clip(l+(rgb-l)*sat,0,None); mx=rgb.max(-1,keepdims=True); s=(mx-rgb.min(-1,keepdims=True))/np.maximum(mx,1e-4); return np.clip(rgb*(1+lift*s*np.clip(mx*3,0,1)),0,1)
def load(p): 
    im=Image.open(p); a=np.asarray(im.convert('RGBA'),float)/255; return a[...,:3],(a[...,3] if im.mode=='RGBA' else None)
def save(rgb,alpha,name,kb,size=None,q=86,qmin=60):
    im=Image.fromarray((np.clip(rgb,0,1)*255+.5).astype('uint8'))
    if alpha is not None: im.putalpha(Image.fromarray((np.clip(alpha,0,1)*255+.5).astype('uint8')))
    if size and im.size!=size:
        if alpha is not None: im=im.convert('RGBa').resize(size,Image.LANCZOS).convert('RGBA')
        else: im=im.resize(size,Image.LANCZOS)
    while True:
        b=io.BytesIO(); im.save(b,'WEBP',quality=q,alpha_quality=90,method=6)
        if len(b.getvalue())<=kb*1024 or q<=qmin: break
        q-=2
    open(ART+name+'.webp','wb').write(b.getvalue()); print(f'{name}.webp {im.size} q{q} {len(b.getvalue())/1024:.1f} KB / {kb}',flush=True); return im
