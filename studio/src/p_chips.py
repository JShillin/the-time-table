"""Team chips. p_chips.py [0..5|0-face..|all] [draft|final]
Enamel on a weighted core, a lacquer medallion let into the middle, the suit in raised brass. Colour, suit and edge all say the team."""
from p_common import *
from p_export import load,bloom,save,grade
which,fin=args(); which=which or [f'{i}' for i in range(6)]+[f'{i}-face' for i in range(6)]
lin=lambda h:tuple((lambda c:c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4)(int(h[i:i+2],16)/255) for i in(0,2,4))
ENAMEL=['FF9DB8','8FDCF7','F6D26B','4CC9A0','EFE3D6','7C9DF2']; SUIT=['heart','spade','bell','club','moon','bolt']
R=.5; ELEV=25.6; STACK=24/360                                                       # one chip up the stack = 24 px at 360 wide
T=STACK/math.cos(math.radians(ELEV))*1.0                                             # thickness that gives it, with rims touching
def bez(p,n=14):
    """closed outline from cubic segments [(p0,c1,c2,p1), ...]"""
    out=[]
    for a,b,c,d in p:
        a,b,c,d=map(np.array,(a,b,c,d))
        for i in range(n): t=i/n; out.append(tuple((1-t)**3*a+3*(1-t)**2*t*b+3*(1-t)*t*t*c+t**3*d))
    return out
def mirror(half): return half+[(-x,y) for x,y in half[::-1]]
def union(*polys):
    from shapely.geometry import Polygon
    from shapely.ops import unary_union
    u=unary_union([Polygon(p).buffer(0) for p in polys]).buffer(.012,quad_segs=10).buffer(-.024,quad_segs=10).buffer(.012,quad_segs=10); return list(u.exterior.coords)[:-1]
def suit(n):
    """drawn for 24 px: one bold mass each, no hairlines. Fits a circle of radius 1"""
    if n=='heart':
        h=[((0,-.92),(.30,-.55),(.95,-.15),(.95,.32)),((.95,.32),(.95,.72),(.66,.90),(.44,.90)),((.44,.90),(.20,.90),(.04,.74),(0,.52))]; return [union(mirror(bez(h)+[(0,.52)]))]
    if n=='spade':
        h=[((0,1.),(.22,.62),(.90,.32),(.90,-.18)),((.90,-.18),(.90,-.52),(.62,-.66),(.42,-.62)),((.42,-.62),(.26,-.60),(.15,-.50),(.10,-.40))]; body=mirror(bez(h)+[(0,-.40)]); return [union(body,[(-.12,-.3),(.12,-.3),(.15,-.62),(.40,-.96),(-.40,-.96),(-.15,-.62)])]
    if n=='club':
        c=[circ(.42,0,.48,60),circ(.42,-.47,-.16,60),circ(.42,.47,-.16,60),circ(.25,0,.05,30)]; return [union(*c,[(-.10,-.0),(.10,-.0),(.15,-.60),(.40,-.96),(-.40,-.96),(-.15,-.60)])]
    if n=='bell':
        h=[((0,.80),(.42,.80),(.56,.50),(.58,.12)),((.58,.12),(.60,-.22),(.70,-.34),(.88,-.46)),((.88,-.46),(.92,-.60),(.82,-.62),(.60,-.62))]; return [union(mirror(bez(h)+[(0,-.62)]),circ(.17,0,.82,30)),circ(.20,0,-.80,40)]
    if n=='moon':
        from shapely.geometry import Polygon
        g=Polygon(circ(.92,-.04,0,160)).difference(Polygon(circ(.76,.42,.14,160))).buffer(-.03,quad_segs=10).buffer(.03,quad_segs=10); return [list(g.exterior.coords)[:-1],star(.30,.11,4)and move(star(.44,.17,4),.42,.14)]
    if n=='bolt': return [union([(.26,1.),(-.62,-.12),(-.08,-.12),(-.30,-1.),(.62,.20),(.08,.20)])]
def emboss(name,loops,scale,h,m,parent,z,step=.004):
    """raised brass with a pillowed crown, so it takes a highlight from any side"""
    for k,l in enumerate(loops):
        p=[(x*scale,y*scale) for x,y in l]; a=np.array(p); x0,y0=a.min(0)-.02; x1,y1=a.max(0)+.02; X,Y=np.meshgrid(np.arange(x0,x1,step),np.arange(y0,y1,step),indexing='ij'); d=-sdf(p,X,Y,.5)
        Z=np.where(d>0,h*(1-(1-np.clip(d/(h*1.35),0,1))**2)+.16*np.clip(d,0,.09)*(d>0),-.02); fgrid(name,np.stack([X,Y,Z+z],-1),m,parent)
def chip3d(i):
    c=lin(ENAMEL[i]); e=empty('chip'); h=T/2
    M['en']=mat('en',c,.20,0,Coat_Weight=1.,Coat_Roughness=.03); M['en2']=mat('en2',tuple(q*.30 for q in c),.28,0,Coat_Weight=1.,Coat_Roughness=.05); M['lac']=mat('lac',(.013,.004,.011),.10,0,Coat_Weight=1.,Coat_Roughness=.03,Specular_IOR_Level=.6)
    M['bs']=mat('bs',(.95,.72,.38),.24,1); M['su']=mat('su',(1.,.72,.33),.21,1,Emission_Color=(1,.60,.22),Emission_Strength=.10); b=.0085
    side=lambda r0,m,nm:lathe(nm,rnd([(r0,h-.010),(r0,h),(R-.004,h),(R,h-.004),(R,-h+.004),(R-.004,-h),(r0,-h),(r0,-h+.01)],b,5),m,260,parent=e)
    side(.352,'en','body')
    lathe('med',[(0,h-.0105),(.356,h-.0105)],'lac',120,parent=e); lathe('med2',[(0,-h+.01),(.356,-h+.01)],'lac',60,parent=e)
    for r_,w,m in((.356,.0080,'bs'),(.456,.0040,'bs')): lathe('rg',rnd([(r_-w,h-.012),(r_-w,h+.0030),(r_+w,h+.0030),(r_+w,h-.012)],.0028,3),m,220,parent=e)
    # edge inlays: lacquer let into the rim, wrapped over the shoulder, held by brass pins
    n=8
    for k in range(n):
        a=2*pi*(k+.5)/n; da=.105
        P=[]
        for j in range(15):
            t=a-da+2*da*j/14; P.append([(r*cos(t),r*sin(t),z) for r,z in rnd([(.462,h-.006),(.462,h+.0012),(R+.0012,h+.0012),(R+.0012,-h-.0012),(.462,-h-.0012),(.462,-h+.006)],b,5)])
        grid('ins',np.array(P),'lac',capv=False,parent=e)
        for s_ in(-1,1):
            t=a+s_*da; tube('pin',[((r)*cos(t),(r)*sin(t),z) for r,z in rnd([(.462,h+.0002),(R+.0004,h+.0002),(R+.0004,-h-.0002),(.462,-h-.0002)],b,5)],.0032,'bs',parent=e,res=3)
    k={'heart':.276,'spade':.280,'bell':.284,'club':.280,'moon':.292,'bolt':.300}[SUIT[i]]
    dy={'heart':.006,'bell':.008}.get(SUIT[i],0); g=empty('s',e,(0,dy,0)); emboss('suit',suit(SUIT[i]),k,.015,'su',g,h-.0108,.0022 if fin else .005)
    return e
def go(n):
    face=n.endswith('-face'); i=int(n[0]); s=begin(.03,.55); e=chip3d(i)
    area('key',(-2.2,1.6,3.2),(0,0,0),1.5,118,(1,.95,.90),1.5); area('fill',(1.5,-3.0,1.4),(0,0,0),1.6,48,(1,.92,.84),1.2); area('rim',(2.6,1.2,1.0),(0,0,0),.5,16,(1,.80,.6),1.8); area('front',(-1.2,-3.2,1.0),(0,0,0),1.0,40,(1,.95,.90),.7)
    if face:
        area('soft',(-.9,1.3,4),(0,0,0),1.4,30,(1,.95,.9),1.4); ortho(1.03,(0,0,4)); w,h=320,320
    else:
        el=math.radians(ELEV); w=360; hpx=round(360*(math.sin(el)+STACK)*1.012)+2; h=hpx+hpx%2; d=5; c=ortho(w/358*1.0,(0,-d*cos(el),d*sin(el)),(0,0,0)); c.rotation_euler=(pi/2-el,0,0); c.data.ortho_scale=360/358
    p=f'{REN}chip-{n}_{"final" if fin else "draft"}.png'; shoot(p,w,h,64 if fin else 20,True,200 if fin else 150); rgb,a=load(p); rgb=grade(rgb**.86,1.20,.16); save(rgb,a,'chip-'+n,26,(w,h),88)
if __name__=='__main__':
    for n in which: go(n)
