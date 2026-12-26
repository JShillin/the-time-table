"""finish the foreground: mix, keep to the corners, export small"""
from r_mix import *
G=load(R+'fore.npz'); G={n:blur(v,2.2*G['alpha'].shape[1]/1440) for n,v in G.items()}   # out of focus anyway; takes the speckle off the glass
al=np.clip(G['alpha'],0,1); W=dict(nP=PER,nO=ORC,nA=ABS*.8); lin=sum(tint(v,W[n]) if n in W else v for n,v in G.items() if n!='alpha')
h,w=al.shape; yy,xx=np.mgrid[0:h,0:w]/np.array([h,w]).reshape(2,1,1); d=np.minimum(np.hypot(xx/.235,(1-yy)/.42),np.hypot((1-xx)/.235,(1-yy)/.50)); m=np.clip((1.06-d)/.10,0,1).astype(np.float32); m=m*m*(3-2*m)
im=pil(agx(straight(lin,al)),al*m).resize((2880,1440),Image.LANCZOS); im.save(R+'fore.png'); fit(im,'fore.webp',58,aq=80,q0=82,qmin=40)
