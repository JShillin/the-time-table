"""r_room_mix.py name [final] [moods...] : six moods from one render. Every number here is a dimmer on the wall."""
from r_mix import *
from functools import partial
src=sys.argv[1]; final='final' in sys.argv; G=load(R+src+'.npz'); al=np.clip(G['alpha'],0,1); k=al.shape[1]/2880
if final: G={n:(blur(v,.62*k) if n!='alpha' else v) for n,v in G.items()}                      # a hair of softness: invisible at 1920, a third off the file
EV=1.0; GLD=(1,.56,.045); WARM=np.array([1.04,.94,.78],np.float32)
DEF=dict(key=1.,fill=1.,lamps=1.05,bar=.9,down=.66,well=1.,stars=1.,nP=(1.,PER),nO=(.9,ORC),nA=(.80,ABS))
def house(**o): return {**DEF,**o}
MOODS=dict(house=house(),
  dim=house(key=.42,fill=.10,lamps=.10,bar=.10,down=.06,well=.05,stars=1.0,nP=(.035,PER),nO=(.035,ORC),nA=(.02,ABS)),
  film=house(key=.8,fill=.55,lamps=.55,bar=.5,down=.4,well=.6,nP=(1.45,PER),nO=(1.25,PER),nA=(1.25,PER)),
  product=house(key=.8,fill=.45,lamps=.5,bar=.4,down=.35,well=.5,nP=(1.0,ABS),nO=(.9,ABS),nA=(1.0,ABS)),
  pop=house(key=.8,fill=.45,lamps=.5,bar=.4,down=.35,well=.5,nP=(1.45,ORC),nO=(1.35,ORC),nA=(1.35,ORC)),
  win=house(key=1.9,fill=2.5,lamps=4.2,bar=3.6,down=3.2,well=2.4,nP=(1.45,GLD),nO=(1.35,GLD),nA=(1.35,GLD)))   # jackpot: every tube champagne-gold, every lamp up
def mix(m,warm=False):
    lin=np.zeros((*al.shape,3),np.float32); neon=np.zeros(al.shape,np.float32)
    for n,v in m.items():
        if n not in G: continue
        if isinstance(v,tuple): g=tint(G[n]*v[0],v[1]); neon+=g.max(-1)
        else: g=G[n]*v*(WARM if warm and n!='stars' else 1)
        lin+=g
    return lin*EV,neon*EV
def make(name):
    if final and name=='win':                                                               # the brightest plate shows the most floor chips: soften a little more to fit
        for n in G:
            if n!='alpha': G[n]=blur(G[n],.85*k)
    lin,neon=mix(MOODS[name],name=='win'); lin=tight_bloom(lin,3.2*k,.10)*np.minimum(1,al[...,None]*1.0+1e-6); y=lin.max(-1)+1e-4
    img=chroma(agx(straight(lin,al)),.30,np.clip(neon/y,0,1)); im=pil(img,al); im.save(R+f'room-{name}.png',compress_level=1)
    if final: fit(im.resize((2880,1440),Image.LANCZOS) if im.width!=2880 else im,f'room-{name}.webp',258,qmin=48)
if __name__=='__main__':
    want=[a for a in sys.argv[2:] if a in MOODS] or list(MOODS); jobs([partial(make,n) for n in want])
