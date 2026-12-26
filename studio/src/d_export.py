# d_export.py renderdir [pose...] : lays the hand shadow under him, keeps the alpha clean, writes art/sterling-<pose>.webp and merges art/sterling.json
import sys,os,json,glob; import numpy as np; from PIL import Image,ImageDraw,ImageFilter
A=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','art',''); R=sys.argv[1]; poses=sys.argv[2:] or [os.path.basename(f)[:-5] for f in glob.glob(R+'/*.json')]; LIMIT=230
def lin(p):
    a=np.asarray(Image.open(p)).astype(float); a=a/(65535. if a.max()>255 else 255.); return a[...,0] if a.ndim==3 else a
def shade(pose,size,a=None):
    f=f'{R}/{pose}_shadow.png'
    if not os.path.exists(f): return np.zeros(size[::-1])
    w,o=lin(f),lin(R+'/any_shadow_free.png'); k=np.where(o>.004,1-w/np.maximum(o,.004),0); k=Image.fromarray((np.clip(k,0,1)*255).astype('uint8')).filter(ImageFilter.GaussianBlur(2)).resize(size,Image.BICUBIC); k=np.asarray(k)/255.
    k=np.clip((k-.05)/.85,0,1)**1.15*.72; h=k.shape[0]; k*=np.clip((np.arange(h)/h-.62)/.10,0,1)[:,None]                      # only on the table, never on the room behind
    if a is not None:                                                         # full strength where he touches, a breath elsewhere so the neon keeps its light, nothing at the crop edge
        w_=size[0]; near=np.asarray(Image.fromarray((a*255).astype('uint8')).filter(ImageFilter.GaussianBlur(w_*.013)))/255.; k*=.22+.78*np.clip(near*2.4,0,1); x=np.arange(w_)/w_; k*=np.clip(np.minimum(x,1-x)/.09,0,1)[None,:]
        dn=max(1,round(w_*.0055)); under=np.vstack([np.zeros((dn,w_)),a[:-dn]]); under=np.asarray(Image.fromarray((under*255).astype('uint8')).filter(ImageFilter.GaussianBlur(w_*.0065)))/255.; k=1-(1-k)*(1-under*.62*np.clip((np.arange(h)/h-.80)/.07,0,1)[:,None])   # fingers press on the lacquer
    return k
def tight_bloom(c,a,r):
    """a little light round the hottest metal, kept inside his own outline"""
    im=Image.fromarray((np.clip((c-.80)/.20,0,1)*a[...,None]*255).astype('uint8')).filter(ImageFilter.GaussianBlur(r)); return 1-(1-c)*(1-np.asarray(im)/255.*.30)
def glass(c,pose):
    """the game screens its light over the visor, so the glass has to sit near black; only the crisp edge glints stay"""
    j=json.load(open(f'{R}/{pose}.json')); h,w=c.shape[:2]; x0,y0,x1,_=j['crop']; k=w/(x1-x0); m=Image.new('L',(w,h),0); ImageDraw.Draw(m).polygon([((x-x0)*k,(y-y0)*k) for x,y in j['visor']['outline']],fill=255)
    m=np.asarray(m.filter(ImageFilter.MinFilter(2*round(w*.0015)+1)).filter(ImageFilter.GaussianBlur(w*.0012)))/255.; g=c@np.array((.3,.55,.15)); t=np.clip((g-.34)/.30,0,1); return c*(1-m*(1-(.36+.64*t*t*(3-2*t))))[...,None]
def make(pose):
    im=np.asarray(Image.open(f'{R}/{pose}.png').convert('RGBA'))/255.; c,a=im[...,:3],im[...,3]; a=np.where(a<.012,0,a); c=glass(c,pose); c=tight_bloom(c,a,im.shape[1]*.0035); s=shade(pose,(im.shape[1],im.shape[0]),a); out=a+s*(1-a)
    rgb=c*(a/np.maximum(out,1e-6))[...,None]; return Image.fromarray((np.dstack([rgb,out])*255+.5).clip(0,255).astype('uint8'),'RGBA')
def save(im,name,limit=LIMIT):
    for q in(86,84,82,80,76,72):
        im.save(A+name,quality=q,alpha_quality=90,method=6); kb=os.path.getsize(A+name)/1024
        if kb<=limit: break
    print(name,im.size,'q',q,round(kb),'KB')
if __name__=='__main__':
    p=A+'sterling.json'; j=json.load(open(p)) if os.path.exists(p) else {}
    for n in poses:
        im=make(n); im=im.resize((640,640),Image.LANCZOS) if n=='face' else im; save(im,f'sterling-{n}.webp'); j[n]=json.load(open(f'{R}/{n}.json')); j[n].pop('probe',None)
    order=['idle','pick','offer','clip','think','reveal','win','burn','face']; json.dump({k:j[k] for k in order if k in j},open(p,'w'),separators=(',',':'))
