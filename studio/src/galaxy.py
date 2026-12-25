# The view from the lounge: a tilted galactic disc, painted star by star with numpy.
import numpy as np
from PIL import Image, ImageFilter
rng=np.random.default_rng(3); W,H=3600,1500
def splat(x,y,w):
    h,_,_=np.histogram2d(y,x,bins=(H,W),range=((0,H),(0,W)),weights=w); return h
tilt=.33; rot=np.radians(-9); cx,cy=W*.605,H*.52; S=900
def proj(r,t,z):
    x=r*np.cos(t); y=r*np.sin(t)*tilt+z
    return cx+S*(x*np.cos(rot)-y*np.sin(rot)), cy-S*(x*np.sin(rot)+y*np.cos(rot))
def blur(a,s):
    fy=np.fft.fftfreq(a.shape[0])[:,None]; fx=np.fft.rfftfreq(a.shape[1])[None]
    return np.clip(np.fft.irfft2(np.fft.rfft2(a)*np.exp(-2*(np.pi*s)**2*(fx**2+fy**2)),a.shape),0,None)
    m=a.max(); im=Image.fromarray((a/m*65535).astype(np.int32)).convert('F').filter(ImageFilter.GaussianBlur(s)); return np.asarray(im)/65535*m
n=5_000_000
r=rng.exponential(.42,n)+.02; arm=rng.integers(0,2,n)*np.pi; pitch=3.1
t=pitch*np.log(r+.03)+arm+rng.normal(0,1,n)*rng.choice([.28,.6,1.5],n,p=[.5,.3,.2])+.12*np.sin(r*37)+.09*np.sin(r*91+1)
z=rng.normal(0,.012,n); x,y=proj(r,t,z); arms=splat(x,y,np.exp(-r*.6))
nb=2_500_000; rb=rng.rayleigh(.085,nb)*rng.random(nb)**.35; tb=rng.random(nb)*6.283; zb=rng.normal(0,.035,nb)*np.exp(-rb*5)
x,y=proj(rb,tb,zb); bulge=splat(x,y,np.ones(nb))
nd=2_500_000; rd=rng.exponential(.3,nd)+.08; td=pitch*np.log(rd+.03)+rng.integers(0,2,nd)*np.pi-.55+rng.normal(0,.15,nd)+.16*np.sin(rd*53)+.1*np.sin(rd*120)
x,y=proj(rd,td,rng.normal(0,.006,nd)); dust=blur(splat(x,y,np.ones(nd)),4)
nk=15000; rk=rng.exponential(.42,nk)+.12; tk=pitch*np.log(rk+.03)+rng.integers(0,2,nk)*np.pi+rng.normal(0,1,nk)*rng.choice([.14,.4],nk)+.12*np.sin(rk*37)+.09*np.sin(rk*91+1)
x,y=proj(rk,tk,rng.normal(0,.006,nk)); knots=blur(splat(x,y,rng.pareto(1.6,nk)+.3),1.0)
A=blur(arms,1.4)*.6+blur(arms,9); A/=np.percentile(A,99.7); B=blur(bulge,3); B/=B.max(); G=blur(bulge,60); G/=G.max()
D=np.exp(-dust/np.percentile(dust,99.3)*2.6)
K=knots/np.percentile(knots,99.9)
c=lambda *v:np.array(v)[None,None]
img=A[...,None]*D[...,None]*c(.85,.42,.46)+(B**.55)[...,None]*D[...,None]**.6*c(1.6,.80,.28)+G[...,None]*c(.30,.11,.05)+np.clip(K,0,2)[...,None]*c(.95,.34,.50)
st=np.zeros((H,W)); ns=3000; st[rng.integers(0,H,ns),rng.integers(0,W,ns)]=np.clip(rng.pareto(1.5,ns)*.16,0,3)
st=blur(st,.8)*4
img+=st[...,None]*c(1,.93,.85)+c(.004,.002,.005)
img=1-np.exp(-img*1.25)
Image.fromarray((np.clip(img,0,1)**(1/2.2)*255).astype(np.uint8)).save(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'../textures/galaxy.png'))
