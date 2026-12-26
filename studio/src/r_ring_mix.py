"""r_ring_mix.py px : turn the ring's light groups into WebPs, with the tubes' light spilling on the lacquer beside them."""
from r_mix import *
px=int(sys.argv[1]); final='final' in sys.argv; G=load(R+f'ring_{px}.npz'); al=np.clip(G['alpha'],0,1); k=px/1800
G['nA']*=.66; G['nO']*=.86; G['nP']*=.92                                               # absinthe is three times as bright to the eye
COL=dict(nP=PER,nA=ABS,nO=ORC)
yy,xx=np.mgrid[0:px,0:px]; rad=np.hypot(xx+.5-px/2,yy+.5-px/2)/px*2.5; FILM=.42*np.clip((rad-.556)/.004,0,1)*np.clip((1.217-rad)/.004,0,1)
def make(name,lit,metal=.58,kb=260):
    """a thin even film of lacquer lies under the whole ring. It carries the tubes' spill in its colour, where it costs few bytes, and calms the reflections behind the years"""
    lin=G['metal']*metal; glow=np.zeros_like(lin)
    for n,(v,c) in lit.items():
        g=G[n]*v; lin=lin+tint(g,c); m=g[...,1]; glow+=tint(np.repeat((gaussian_filter(m,7*k)*.42+gaussian_filter(m,24*k)*.30+gaussian_filter(m,70*k)*.14)[...,None],3,-1),c)
    ob=chroma(agx(straight(lin,al)),.22); sp=np.clip(chroma(agx(glow*1.1),.25)+np.array((.030,.012,.026)),0,1); f=FILM*(1-al)
    A=al+f; rgb=np.where(A[...,None]>.002,(ob*al[...,None]+sp*f[...,None])/np.maximum(A,1e-4)[...,None],sp); im=pil(rgb,A)
    im.save(R+name+'.png',compress_level=1)
    if final: fit(im,name+'.webp',kb,aq=100,qmin=42)
ALL=dict(nP=(1,PER),nA=(1,ABS),nO=(1,ORC)); from functools import partial
W=[partial(make,'table-ring',ALL),partial(make,'table-ring-dim',{},metal=.42)]
if 'extra' in sys.argv:                                                   # one category at a time: its colour takes all three grooves
    W+=[partial(make,'table-ring-'+n,{q:(1 if q==own else .8,c) for q in ('nP','nA','nO')}) for n,c,own in (('film',PER,'nP'),('product',ABS,'nA'),('pop',ORC,'nO'))]
if 'extra' in sys.argv or 'win' in sys.argv:                              # the jackpot: all three grooves champagne-gold, same gold as room-win
    GLD=np.array((1.0,.56,.045)); win=partial(make,'table-ring-win',dict(nP=(1.25,GLD),nA=(1.25,GLD),nO=(1.25,GLD)),metal=.72); W=[win] if 'win' in sys.argv else W+[win]
jobs(W)
