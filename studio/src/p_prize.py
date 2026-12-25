"""The prize: the hand the clock does not have.  p_prize.py x [draft|final]
Jewel-cut brass with a chrome star for a point, lit panes, floating over a midnight velvet cushion on its own light."""
from p_common import *
from p_export import load,bloom,save,grade
from p_cards import setup_threads,facet_star
from p_emblems import fit
from p_chips import bez,mirror
_,fin=args()
def blade(name,prof,m,parent,n=26):
    """a tapering bar ground to four flats. prof: [(z, half width, half depth)], eased between"""
    from numpy import interp as I
    p=np.array(prof,float); zz=np.unique(np.concatenate([np.linspace(a,b,n) for a,b in zip(p[:,0],p[1:,0])]))
    e=lambda c:np.array([(lambda j,t:p[j,c]+(p[j+1,c]-p[j,c])*(t*t*(3-2*t) if len(p[j])>3 and p[j,3] else t))(*(lambda j:(j,(z-p[j,0])/(p[j+1,0]-p[j,0])))(min(int(np.searchsorted(p[:,0],z,'right')-1),len(p)-2))) for z in zz])
    w,d=e(1),e(2); P=np.stack([np.stack([-w,0*w,zz],-1),np.stack([0*w,-d,zz],-1),np.stack([w,0*w,zz],-1),np.stack([0*w,d,zz],-1)],1); return grid(name,P,m,wv=True,parent=parent,smooth=False)
def hoop(name,R,w,d,m,parent,z,n=240):
    P=np.array([[((R+o)*sin(t),y,z+(R+o)*cos(t)) for o,y in((-w,0),(0,-d),(w,0),(0,d))] for t in np.linspace(0,2*pi,n,endpoint=False)]); return grid(name,P,m,wu=True,wv=True,parent=parent,smooth=False)
MOON=.555
def the_hand(par):
    blade('stem',[(.070,.036,.018,1),(.140,.0245,.021,0),(MOON-.095,.0165,.019,0)],'gold',par)
    hoop('moon',.102,.0215,.024,'gold',par,MOON)
    M['ink']=mat('ink',(.020,.006,.018),.08,0,Coat_Weight=1.,Coat_Roughness=.02); hoop('moon2',.0835,.0035,.0135,'gold',par,MOON); M['pane']=mat('pane',(.9,.62,.32),.28,0,Emission_Color=(1,.56,.21),Emission_Strength=1.25,Coat_Weight=1.); plate('pane',[circ(.078,n=100)],.008,.002,'pane',(0,.004,MOON),(pi/2,0,0),par)
    w=rpoly(star(.080,.026),.004); plate('window',[circ(.088,n=120),w[::-1]],.022,.004,'ink',(0,0,MOON),(pi/2,0,0),par)          # a star cut clean through, lit from inside
    blade('point',[(MOON+.108,.0180,.017,1),(MOON+.142,.0470,.026,0),(MOON+.178,.0400,.027,0),(MOON+.440,.0008,.001,0)],'gold',par)       # the working end
    blade('tail',[(-.275,.0008,.001,0),(-.212,.0350,.024,1),(-.180,.0320,.024,1),(-.132,.0150,.017,0),(-.070,.0260,.018,0)],'gold',par)
    for z,r in((MOON+.112,.0270),(MOON-.110,.0235)): sphere('bead',r,(0,0,z),'chr',par,(1,1,.60),40)
    hub=empty('hub',par,rot=(pi/2,0,0)); hub.scale=(1.13,)*3; jp=rnd([(0,.044),(.016,.042),(.030,.032),(.038,.018),(.038,.0)],.004)
    for sg in(1,-1):
        h=empty('h',hub,rot=(0,0 if sg>0 else pi,0)); lathe('hb',rnd([(.036,.018),(.042,.027),(.051,.029),(.056,.020),(.071,.020),(.076,.029),(.088,.025),(.095,.012),(.095,.0)],.004),'gold',160,parent=h); ring('hl',.0635,.0245,.0066,neon('house',.55,3.,core=.15),parent=h,n=120)
        j=lathe('jw',jp,'chr',10,parent=h); j.data.polygons.foreach_set('use_smooth',[False]*len(j.data.polygons))
def cushion(z0):
    n=360 if fin else 200; U,V=np.meshgrid(np.linspace(-1,1,n),np.linspace(-1,1,n),indexing='ij'); a=.325; r2=U**2+V**2; pin=.17
    X=a*U*(1-pin*(1-V**2)*np.abs(U)**3); Y=a*V*(1-pin*(1-U**2)*np.abs(V)**3); body=np.clip((1-np.abs(U)**3.2)*(1-np.abs(V)**3.2),0,1)**.46; ang=np.arctan2(V,U)
    fold=.0075*np.sin(ang*16+2.2*np.sin(ang*3))*np.exp(-((np.sqrt(r2)-.42)/.24)**2)+.010*np.sin((U-V)*9)*np.clip(np.abs(U*V),0,1)*body+.006*np.sin((U+V)*11+1)*np.clip(np.abs(U*V),0,1)*body
    top=.125*body-.080*np.exp(-r2/.035)+fold
    e=empty('cush',None,(0,0,z0),(0,0,math.radians(45))); fgrid('ct',np.stack([X,Y,top],-1),'velv',e); fgrid('cb',np.stack([X,Y,-.095*body],-1)[::-1],'velv',e)
    q=np.concatenate([np.stack([X[:-1,0],Y[:-1,0]],-1),np.stack([X[-1,:-1],Y[-1,:-1]],-1),np.stack([X[:0:-1,-1],Y[:0:-1,-1]],-1),np.stack([X[0,:0:-1],Y[0,:0:-1]],-1)])
    L_=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))]; k=len(q)
    for ph in(0,2*pi/3,4*pi/3): tube('cord',[(x+.0055*cos(l*330+ph),y+.0055*cos(l*330+ph),.0062*sin(l*330+ph)) for (x,y),l in ((( np.interp(s_,L_,q[:,0]),np.interp(s_,L_,q[:,1])),s_) for s_ in np.linspace(0,L_[-1],1500 if fin else 700))],.0068,'gold',True,parent=e,res=3)
    for sx in(-1,1):
        for sy in(-1,1):
            t=empty('tas',e,(sx*a*1.03,sy*a*1.03,-.012)); sphere('kn',.021,(0,0,.0),'gold',t,seg=30); lathe('cap',rnd([(.0,-.012),(.020,-.018),(.026,-.030),(.026,-.040),(.018,-.044)],.003),'gold',40,parent=t); lathe('fr',[(.018,-.042),(.024,-.06),(.029,-.10),(.031,-.132),(.0,-.130)],'velv2',160,parent=t,flute=lambda th,j:.0028*sin(th*22)*(j>0)*(j<4))
def go():
    s=begin(.03,.95); setup_threads(); M['gold']=mat('gold',(.94,.73,.38),.16,1); M['chr']=mat('chr',(.92,.90,.92),.045,1)
    M['velv']=wear(mat('velv',(.115,.010,.075),.85,0,Sheen_Weight=.8,Sheen_Roughness=.32,Sheen_Tint=(1,.30,.62)),.7,1,18,.35,1300); M['velv2']=mat('velv2',(.70,.42,.18),.42,.5)
    g=empty('g',None,(0,0,0),(math.radians(-3),0,0)); h=empty('hand',g,(0,0,.07),(0,math.radians(21),math.radians(-13))); the_hand(h)
    b=empty('dial',g,(0,.085,.07),(pi/2,0,0))                                                    # twelve hours with nothing to point at them, until now
    for i in range(12):
        if i==6: continue                                                                      # the cushion has that one
        a=2*pi*i/12; q=i%3==0; ln,wd=(.036,.0105) if q else (.021,.0065); r=.292; e=empty('t',b,(r*sin(a),r*cos(a),0),(0,0,-a)); plate('tick',[[(-wd,-ln),(0,-ln*1.25),(wd,-ln),(wd,ln),(0,ln*1.25),(-wd,ln)]],.012,.004,'gold',parent=e)
    rs=random.Random(5)
    for x,y,r in((-.40,.60,.040),(.13,.86,.026),(-.30,.80,.020),(.50,.42,.024),(-.47,.33,.018),(.60,.68,.016)): e=empty('sp',g,(x,rs.uniform(-.1,.1),y),(pi/2,0,0)); facet_star(r,r*.24,r*.30,'gold',(0,0,0),0,e)
    cushion(-.405); pl=bpy.data.lights.new('own','POINT'); pl.energy=2.6; pl.color=(1,.66,.34); pl.shadow_soft_size=.03; o=link(bpy.data.objects.new('own',pl)); o.location=(0,-.05,-.305); o.visible_glossy=False
    area('key',(-2.0,-2.4,2.4),(0,0,0),1.3,80,(1,.90,.78),1.6); area('strip',(2.2,-1.5,.8),(0,0,.1),.30,34,(1,.82,.64),2.4); area('top',(-.2,.8,2.8),(0,0,0),1.2,46,(1,.93,.86),.9); area('front',(-.7,-3.6,.4),(0,0,.1),1.2,9,(1,.88,.78),2.2); area('low',(.4,-2.2,-1.5),(0,0,-.1),1.4,8,(1,.60,.52),.8); area('rim',(1.5,2.2,1.0),(0,0,0),.6,40,(1,.76,.56),1.6); area('riml',(-1.8,1.8,.6),(0,0,-.1),.6,26,(.92,.62,1),1.6)
    el=math.radians(17); c=camera((.02,-6*cos(el),6*sin(el)+.16),(.02,0,.16),36*6/1.80); c.data.sensor_width=36
    p=f'{REN}prize_{"final" if fin else "draft"}.png'; shoot(p,1000,1000,64 if fin else 20,True,118 if fin else 60); rgb,a=load(p); rgb=bloom(grade(rgb,1.08,.12),a,amt=.32); rgb,a=fit(rgb,a,.015); save(rgb,a,'prize',130,(1000,1000),86)
if __name__=='__main__': go()
