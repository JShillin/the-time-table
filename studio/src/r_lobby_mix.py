"""r_lobby_mix.py wide|tall name [final] : light the key art, let the quiet side fall away, finish with real lens bloom and a breath of grain."""
from r_mix import *
sh,src=sys.argv[1],sys.argv[2]; final='final' in sys.argv; G=load(R+src+'.npz'); G.pop('alpha'); h,w=next(iter(G.values())).shape[:2]
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1)); yy,xx=np.mgrid[0:h,0:w].astype(np.float32); X=xx/w; Y=yy/h
W=dict(key=1.25,fill=.8,lamps=1.,bar=.9,down=1.,well=1.,stars=1.45,face=1.2,nP=(1.,PER),nO=(1.,ORC),nA=(.85,ABS),tP=(1.15,PER),tO=(1.1,ORC),tA=(.9,ABS))
SHADE=dict(wide=lambda:(.10+.90*ss(.32,.64,X+.10*(Y-.5))),tall=lambda:1-.965*ss(.50,.74,Y))[sh]().astype(np.float32)
SOFT=dict(wide=('stars','nP','nA','well'),tall=('well',))[sh]                              # these survive a little longer in the shade, so the dark has shape
if sh=='tall': W.update(fill=.5,down=1.1)
lin=np.zeros((h,w,3),np.float32); neon=np.zeros((h,w),np.float32)
for n,g in G.items():
    v=W.get(n,1.); m=SHADE**(.72 if n in SOFT else 1.15)
    g=tint(g*v[0],v[1]) if isinstance(v,tuple) else g*v
    g*=m[...,None]; lin+=g
    if n[0] in 'nt' or n=='well': neon+=g.max(-1)
if sh=='wide':                                                                             # retouch: the velvet rail mirrored as a red ring on his jaw
    from skimage.restoration import inpaint_biharmonic
    q=h/1440; cx,cy,rx,ry=CHEEK=1721*q,889.5*q,22*q,23*q; x0,x1,y0,y1=[int(v) for v in(cx-3*rx,cx+3*rx,cy-3*ry,cy+3*ry)]; a=lin[y0:y1,x0:x1]; e=((xx[y0:y1,x0:x1]-cx)/rx)**2+((yy[y0:y1,x0:x1]-cy)/ry)**2
    st=max(1,round(2*q)); f=inpaint_biharmonic(np.log(a[::st,::st]+.01),e[::st,::st]<1,channel_axis=-1); from skimage.transform import resize; f=np.exp(resize(f,a.shape,order=1))-.01
    m=(1-ss(.78,1.0,e))[...,None]; lin[y0:y1,x0:x1]=a*(1-m)+np.clip(f,0,None).astype(np.float32)*m; neon[y0:y1,x0:x1]*=(1-m[...,0])
k=h/1440 if sh=='wide' else h/2400
hi=np.clip(lin-1.0,0,5); lin=lin*(1-.0)+blur(hi,5*k)*.16+blur(hi,22*k)*.10+blur(hi,90*k)*.055
img=chroma(agx(lin),.26,np.clip(neon/(lin.max(-1)+1e-4),0,1)); y=img@np.array([.3,.59,.11],np.float32)
shadow=np.array((.052,.024,.048),np.float32); img=img+(1-ss(0,.22,y))[...,None]*shadow*.55                    # lacquer black, never dead black
if final: img+=np.random.default_rng(1).normal(0,.0045,(h,w,1)).astype(np.float32)
im=pil(img); im.save(R+f'lobby-{sh}.png',compress_level=1)
if final: fit(im.resize(dict(wide=(2560,1440),tall=(1290,2400))[sh],Image.LANCZOS),dict(wide='lobby.webp',tall='lobby-tall.webp')[sh],375,q0=90,qmin=60)
