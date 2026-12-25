# d_export.py renderdir [pose...] : lays the hand shadow under him, keeps the alpha clean, writes art/sterling-<pose>.webp and merges art/sterling.json
import sys,os,json,glob; import numpy as np; from PIL import Image,ImageFilter
A=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','art',''); R=sys.argv[1]; poses=sys.argv[2:] or [os.path.basename(f)[:-5] for f in glob.glob(R+'/*.json')]; LIMIT=230
def lin(p):
    a=np.asarray(Image.open(p)).astype(float); a=a/(65535. if a.max()>255 else 255.); return a[...,0] if a.ndim==3 else a
def shade(pose,size):
    f=f'{R}/{pose}_shadow.png'
    if not os.path.exists(f): return np.zeros(size[::-1])
    w,o=lin(f),lin(R+'/any_shadow_free.png'); k=np.where(o>.004,1-w/np.maximum(o,.004),0); k=Image.fromarray((np.clip(k,0,1)*255).astype('uint8')).filter(ImageFilter.GaussianBlur(2)).resize(size,Image.BICUBIC); k=np.asarray(k)/255.
    k=np.clip((k-.05)/.85,0,1)**1.15*.72; h=k.shape[0]; k*=np.clip((np.arange(h)/h-.62)/.10,0,1)[:,None]; return k            # only on the table, never on the room behind
def tight_bloom(c,a,r):
    """a little light round the hottest metal, kept inside his own outline"""
    im=Image.fromarray((np.clip((c-.80)/.20,0,1)*a[...,None]*255).astype('uint8')).filter(ImageFilter.GaussianBlur(r)); return 1-(1-c)*(1-np.asarray(im)/255.*.30)
def make(pose):
    im=np.asarray(Image.open(f'{R}/{pose}.png').convert('RGBA'))/255.; c,a=im[...,:3],im[...,3]; a=np.where(a<.012,0,a); c=tight_bloom(c,a,im.shape[1]*.0035); s=shade(pose,(im.shape[1],im.shape[0])); out=a+s*(1-a)
    rgb=c*(a/np.maximum(out,1e-6))[...,None]; return Image.fromarray((np.dstack([rgb,out])*255+.5).clip(0,255).astype('uint8'),'RGBA')
def save(im,name,limit=LIMIT):
    for q in(86,84,82,80,76,72):
        im.save(A+name,quality=q,alpha_quality=90,method=6); kb=os.path.getsize(A+name)/1024
        if kb<=limit: break
    print(name,im.size,'q',q,round(kb),'KB')
if __name__=='__main__':
    p=A+'sterling.json'; j=json.load(open(p)) if os.path.exists(p) else {}
    for n in poses:
        im=make(n); im=im.resize((640,640),Image.LANCZOS) if n=='face' else im; save(im,f'sterling-{n}.webp'); j[n]=json.load(open(f'{R}/{n}.json'))
    order=['idle','pick','offer','clip','think','reveal','win','burn','face']; json.dump({k:j[k] for k in order if k in j},open(p,'w'),separators=(',',':'))
