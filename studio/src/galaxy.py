"""galaxy.py [scale] : the view from the lounge. Painted as light through dust, in linear colour: a champagne core, copper and rose arms,
deep petrol space, dark lanes with depth, and stars that stay fine up close. Writes a draft to renders/ and, at scale 1, art/galaxy.jpg, which the rooms also use."""
import os, sys, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as gf, map_coordinates, zoom
sc=float(sys.argv[1]) if len(sys.argv)>1 else 1.0
HERE=os.path.dirname(os.path.abspath(__file__)); W,H=round(3840*sc),round(1600*sc); rng=np.random.default_rng(8); f32=np.float32
yy,xx=np.mgrid[0:H,0:W].astype(f32); X=xx/W*2.4; Y=yy/H                                   # Y in 0..1, X in 0..2.4
def noise(x,y,oct=6,seed=0,gain=.5,ridged=False):
    """smooth fractal noise sampled anywhere"""
    r=np.random.default_rng(seed); out=np.zeros_like(x); amp=1; tot=0
    for o in range(oct):
        g=r.random((128,128)).astype(f32); v=map_coordinates(g,[(y*2**o)%128,(x*2**o)%128],order=3 if o<3 else 1,mode='grid-wrap',prefilter=False if o>=3 else True).astype(f32)
        if ridged: v=1-abs(2*np.clip(v,0,1)-1)
        out+=amp*v; tot+=amp; amp*=gain
    return out/tot
ss=lambda a,b,x: (lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
c=lambda *v:np.array(v,f32)
# the disc, seen at a tilt, its heart in the upper right so it sits beside the dealer
cx,cy=1.545,.272; tilt=.36; rot=np.radians(-17)
wx=(noise(X*2.2+9,Y*2.2,5,1)-.5)*.10; wy=(noise(X*2.2+40,Y*2.2+7,5,2)-.5)*.10
Z_=.60; dx,dy=(X-cx+wx*.45)/Z_,(Y-cy+wy*.45)/Z_                          # Z_: how much sky the disc fills, so the spiral reads across the windows
u=dx*np.cos(rot)-dy*np.sin(rot); v=(dx*np.sin(rot)+dy*np.cos(rot))/tilt; r=np.hypot(u,v)+1e-4; th=np.arctan2(v,u)
pitch=2.55; phase=th-pitch*np.log(r+.035)
arm=lambda ph,w: np.exp(-(((phase-ph+np.pi)%np.pi-np.pi/2)/w)**2)                         # two arms
lu,lv=np.log(r+.05)*3.0,phase                                                             # coordinates that wind with the arms
sw=noise(lu*5+31+u*3,v*3.4+u*2.2+17,7,3,.56); fil=noise(u*7+5+wx*30,v*7+wy*30+3,7,4,.58,True); fine=noise(u*22+3,v*22+9,5,5,.6)
fall=np.exp(-r*1.75); clump=ss(.34,.66,sw)
A1=arm(1.75,.50)*(.35+.95*clump)*fall*(1-np.exp(-(r/.12)**2)); A2=arm(1.75,.23)*ss(.38,.70,sw)*fall*(1-np.exp(-(r/.16)**2))
haze=np.exp(-r*3.1)*(.35+1.0*ss(.3,.75,sw)); core=np.exp(-(r/.115)**1.05); heart=np.exp(-(np.hypot(u,v*tilt*1.35)/.035)**1.3); bulge=np.exp(-(np.hypot(u,v*tilt*1.45)/.12)**1.15)
# dust: lanes on the inner edge of each arm, feathered by the ridged noise
lane=arm(2.13,.20)*np.exp(-r*.75)*(1-np.exp(-(r/.075)**2)); dust=lane*(.55+1.5*ss(.35,.85,fil))+.55*ss(.58,.92,fil)*np.exp(-((r-.42)/.42)**2)
T=np.exp(-dust[...,None]*c(1.7,2.6,3.3)*1.35)                                            # dust reddens what it dims
# far clouds across the whole sky, so every window has something in it
n1=noise(X*1.35+3+wx*4,Y*1.35+8+wy*4,7,11,.55); n2=noise(X*1.7+60+wx*5,Y*1.7+20+wy*5,7,12,.55); n3=noise(X*3.3+20+wx*8,Y*3.3+2+wy*8,7,13,.6,True); band=np.exp(-((Y-.36-.10*np.sin(X*2.1+.6))/.33)**2)
sky=(ss(.40,.74,n1)*band)[...,None]*c(.004,.062,.082)*1.7+(ss(.50,.78,n2)*band)[...,None]*c(.105,.020,.022)*1.0+(ss(.44,.75,n1*n2*2.05)*band)[...,None]*c(.12,.040,.022)*.55
sky*=np.exp(-(ss(.52,.90,n3)*1.25*band)[...,None]*c(1,1.25,1.4)); sky+=c(.0022,.0040,.0062)*(.6+.8*n1[...,None])
gal=A1[...,None]*c(.66,.150,.062)*1.15+A2[...,None]*c(1.0,.40,.19)*1.35+(A2*ss(.50,.80,fine))[...,None]*c(1.0,.30,.34)*.9+(A1*ss(.45,.75,fine))[...,None]*c(.05,.34,.40)*.80+haze[...,None]*c(.36,.105,.036)*.62
gal=gal*T+(core[...,None]*c(1.0,.40,.11)*.95+bulge[...,None]*c(1.5,.76,.30)*.95)*T**.8+heart[...,None]*c(2.6,1.9,1.15)*2.0
img=sky*(1-.65*np.clip(haze+A1,0,1))[...,None]*(.45+.55*T)+gal
# stars: single points with a soft skirt, never a clump of hard specks
def stars(n,lo,p,s,where=None,seed=1):
    g=np.random.default_rng(seed); a=np.zeros((H,W),f32); n=int(n*sc*sc) if s<1 else int(n)
    if where is None: py,px=g.integers(0,H,n),g.integers(0,W,n)
    else: cdf=np.cumsum(where.ravel()/where.sum()); i=np.searchsorted(cdf,g.random(n)); i=np.clip(i,0,H*W-1); py,px=i//W,i%W
    np.add.at(a,(py,px),(lo*g.pareto(p,n)+lo).clip(0,lo*60)); return a
dens=(A1*.9+haze*.5+.0)*T[...,1]; k=sc
S1=gf(stars(220000,.030,2.6,.5,dens,2),.62)                                               # unresolved grain of the arms: very faint, very fine
S2=gf(stars(5200,.10,1.9,.5,dens+.012,3),.70)+gf(stars(9000,.045,2.0,.5,None,4),.62); S3=gf(stars(620,.55,1.7,.5,None,5),.85)
img+=S1[...,None]*c(1,.72,.56)*.9+S2[...,None]*c(1,.86,.74)*1.9+S3[...,None]*c(.96,.97,1.0)*2.3
g=np.random.default_rng(21); big=np.zeros((H,W,3),f32)                                     # a few named stars, soft and coloured
for i in range(34):
    x,y=g.random()*W,g.random()**.9*H; q=g.pareto(2)*.5+.5; col=[c(1,.80,.55),c(.72,.90,1),c(1,.62,.42),c(1,.95,.88)][g.integers(4)]; R_=int(26*k)+3; x0,y0=int(x),int(y)
    if R_<x0<W-R_ and R_<y0<H-R_:
        a,b=np.mgrid[-R_:R_+1,-R_:R_+1].astype(f32); d=np.hypot(a,b)/k; big[y0-R_:y0+R_+1,x0-R_:x0+R_+1]+=(min(q,2.6)*(1.6*np.exp(-(d/1.25)**2)+.13*np.exp(-d/2.6)+.025*np.exp(-d/8)))[...,None]*col
img+=big; lum=img.max(-1); hi=np.clip(img-.75,0,3); img+=np.stack([gf(hi[...,i],16*k)*.30+gf(hi[...,i],60*k)*.22 for i in range(3)],-1)*c(1,.72,.48)
y=img.max(-1,keepdims=True); m=1-np.exp(-y*1.08); out=img*(m/np.maximum(y,1e-6)); out=out+(m**4)*(1-out)*.42                                       # hue-true rolloff, cream at the very top
g_=out@c(.3,.55,.15); out=np.clip(g_[...,None]+(out-g_[...,None])*1.16,0,1); out=out**(1/2.2); out=out-.055*np.sin(np.clip(out,0,1)*2*np.pi)*(out<1); out=np.clip(out+rng.normal(0,.0032,(H,W,1)),0,1); im=Image.fromarray((out*255+.5).astype(np.uint8))
im.save(HERE+'/../renders/galaxy.png',compress_level=1)
if sc==1:
    im=im.resize((3600,1500),Image.LANCZOS); p=HERE+'/../../art/galaxy.jpg'
    for q in range(88,60,-3):
        im.save(p,quality=q,optimize=True,progressive=True,subsampling='4:2:0')
        if os.path.getsize(p)<=318000: break
    print('galaxy.jpg',im.size,'q',q,os.path.getsize(p)//1000,'KB')
