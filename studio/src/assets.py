# grade, bloom and export renders for the board
import os; from PIL import Image,ImageFilter,ImageChops,ImageEnhance
import os as _o; _S=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)))+'/'; R=_S+'renders/'; B=_S+'../art/'   # mood-board exporter, kept for bloom() and grain(); running it writes board files
def src(n):
    for q in('final','draft'):
        p=f'{R}{n}_{q}.png'
        if os.path.exists(p): return Image.open(p)
def bloom(im,amt=.42,th=150,haze=0):
    w=im.width; hi=im.point(lambda v:max(0,(v-th))*255//(255-th))
    for r,a in((w*.004,amt),(w*.016,amt*.6),(w*.05,amt*.35)):
        g=hi.filter(ImageFilter.GaussianBlur(r)); im=ImageChops.screen(im,g.point(lambda v:int(v*a)))
    return im
def grain(im,s=3):
    n=Image.effect_noise(im.size,s).convert('RGB'); return ImageChops.add(im,n,1,-128)
def out(im,n,w,q=84,**k):
    im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS); im.save(B+n,quality=q,**k); print(n,im.size,os.path.getsize(B+n)//1024,'KB')
k=bloom(src('key').convert('RGB')); out(grain(k),'key.jpg',1920,82)
r=k.crop((int(k.width*.1),0,int(k.width*.9),k.height)).resize((420,260)).filter(ImageFilter.GaussianBlur(9)); r=ImageEnhance.Brightness(r).enhance(.62); r=Image.blend(r,Image.new('RGB',r.size,(18,8,17)),.45); r.save(B+'reflect.jpg',quality=80)
d=bloom(src('portrait').convert('RGB'),.32); out(grain(d,3),'dealer.jpg',1240,84)
W,H=d.size; h=d.crop((int(W*.0),int(H*.02),W,int(H*.80))); out(h,'hero.jpg',900,82)
out(grain(bloom(src('table').convert('RGB'),.32),3),'table.jpg',1300,83)
out(bloom(src('ceiling').convert('RGB'),.4),'ceiling.jpg',820,82)
for m in('chrome','lacquer','velvet','terrazzo','glass','chips'):
    s=src('m_'+m)
    if s: out(bloom(s.convert('RGB'),.3),f'm_{m}.jpg',860 if m in('lacquer','chrome') else 640,82)
e=src('exploded')
if e: out(e.crop(e.getbbox()),'exploded.webp',1300,86)
for c in('film','product','pop'):
    for f,w in(('l',1080),('p',560)):
        s=src(f'card_{c}_{f}')
        if s: out(bloom(s.convert('RGB'),.35),f'card_{f}_{c}.jpg',w,84)
