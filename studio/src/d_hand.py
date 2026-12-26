"""Sterling's hands: one chrome pour each, seams at the joints, brass signet. Sculpted for his left hand (viewer's right) and mirrored.
Local space: fingers +y, back of the hand +z, thumb toward +x."""
from lib import *
from d_sdf import *
D=math.radians
MCP=[(.0295,.081,.000),(.0100,.087,.003),(-.0095,.083,.002),(-.0275,.073,-.002)]; LEN=[(.041,.027,.022),(.045,.030,.023),(.042,.028,.022),(.033,.021,.019)]; RAD=[(.0112,.0102,.0094,.0074),(.0115,.0104,.0095,.0075),(.0110,.0100,.0091,.0072),(.0098,.0088,.0081,.0064)]
RAD=[tuple(r*1.13 for r in q) for q in RAD]; THUMB=(.0162,.0142,.0124,.0096)
# fingers index..pinky: three curls in degrees, spread in degrees (+ toward the thumb); thumb: three directions
HANDS={
 'rest':dict(f=[(12,24,14,9),(10,22,14,2),(12,24,16,-5),(16,28,18,-13)],t=[(.78,.60,-.30),(.52,.84,-.14),(.30,.95,-.05)]),
 'open':dict(f=[(-4,12,8,13),(2,12,8,4),(6,16,10,-5),(8,20,12,-15)],t=[(.86,.48,.05),(.80,.60,.05),(.72,.70,.02)]),
 'flat':dict(f=[(-8,8,6,15),(-4,8,6,5),(-4,10,6,-6),(-2,12,8,-17)],t=[(.92,.38,.0),(.88,.48,.05),(.80,.60,.10)]),
 'card':dict(f=[(2,5,4,7),(2,5,4,1),(3,6,4,-5),(5,8,6,-13)],t=[(.90,.42,.06),(.55,.80,-.22),(-.05,.90,-.44)]),   # a tray for the card: nothing crosses its face but the thumb on the edge
 'point':dict(f=[(4,10,6,6),(62,78,40,1),(70,82,46,-3),(74,84,48,-7)],t=[(.60,.62,-.50),(.02,.82,-.57),(-.55,.72,-.42)]),
 'chin':dict(f=[(8,30,20,4),(44,62,34,1),(56,72,38,-3),(62,78,42,-8)],t=[(.86,.42,-.28),(.86,.46,-.22),(.70,.68,-.22)]),
 'cheek':dict(f=[(4,14,10,3),(58,72,38,1),(66,78,42,-3),(70,82,46,-8)],t=[(.80,.50,-.33),(.62,.76,-.20),(.45,.88,-.10)]),   # one finger laid along the jaw
 'pinch':dict(f=[(48,46,26,3),(18,24,16,2),(12,20,14,-6),(8,18,12,-16)],t=[(.58,.62,-.53),(.10,.86,-.50),(-.12,.95,-.28)]),
}
def joints(h):
    out=[]
    for f in range(4):
        c1,c2,c3,sp=h['f'][f]; p=Vector(MCP[f]); a=0; J=[p.copy()]
        for c,l in zip((c1,c2,c3),LEN[f]): a+=D(c); p=p+Vector((sin(D(sp))*cos(a),cos(D(sp))*cos(a),-sin(a)))*l; J.append(p.copy())
        out.append(J)
    p=Vector((.0230,.0170,-.0070)); J=[p.copy()]
    for d,l in zip(h['t'],(.043,.033,.027)): p=p+Vector(d).normalized()*l; J.append(p.copy())
    out.append(J); return out
def groove(C,p,ax,R,r,k=.001):
    p=np.array(p,float); ax=np.array(ax,float); ax/=np.linalg.norm(ax); m=R+r+.004; w,X=C._win(p-m,p+m)
    if w is None: return
    q=[X[i]-F(p[i]) for i in range(3)]; t=q[0]*F(ax[0])+q[1]*F(ax[1])+q[2]*F(ax[2]); s=np.sqrt(np.maximum(q[0]**2+q[1]**2+q[2]**2-t*t,0)); C._put(w,np.sqrt((s-F(R))**2+t*t)-F(r),k,'-')
def sculpt_hand(name,h):
    J=joints(HANDS[name]); allp=np.array([tuple(q) for f in J for q in f]); lo=np.minimum(allp.min(0),(-.045,-.050,-.035))-.012; hi=np.maximum(allp.max(0),(.045,.09,.025))+.020; C=Clay(lo,hi,h)
    C.box((.0005,.046,-.0005),(.0365,.040,.0135),.0130,0); C.chain([(0,-.022,0),(0,-.010,0),(0,.006,0)],[.0262,.0258,.0245],.022,inner=.006)
    C.ell((.0230,.034,-.0085),(.0165,.031,.0135),.012); C.ell((-.0250,.036,-.0070),(.0130,.032,.0115),.012)     # heel and ball of the palm
    for f in range(4): m=MCP[f]; C.chain([(m[0]*.45,.022,.004),(m[0],m[1]-.004,m[2]+.0015)],[.006,.0100],.008)    # the bones show, a little
    B=Clay(lo,hi,h)
    for f in range(4): B.chain(J[f],RAD[f],.0012,inner=.0030)
    B.chain(J[4],THUMB,.0012,inner=.004)
    C.d=smin(C.d,B.d,.0075)
    for f in range(5):
        r=RAD[f] if f<4 else THUMB
        for i in(1,2): groove(C,J[f][i],(J[f][i+1]-J[f][i-1]),r[i]*1.02,.00125)
    groove(C,(0,-.006,0),(0,1,0),.0258,.0021)
    return C.skin(.7)
def build_hand(parent,side,name,M4,scale=1.18,h=.0011):
    """side +1 viewer's right; M4 places the wrist"""
    v,f,n=cached(('hand6',name,HANDS[name],h),lambda:sculpt_hand(name,h)); J=joints(HANDS[name])
    if side<0: v=v*np.array([-1,1,1],F); n=n*np.array([-1,1,1],F); f=f[:,::-1].copy()
    e=link(bpy.data.objects.new('hand',None)); e.parent=parent; e.matrix_local=M4@Matrix.Scale(scale,4); solid('palm',(v,f,n),[M['hand']],e)
    s=lambda p:Vector((side*p[0],p[1],p[2]))
    a,b=J[3][0],J[3][1]; d=(b-a).normalized(); p=a+(b-a)*.62; g=link(bpy.data.objects.new('ringo',None)); g.parent=e; g.location=s(p); g.rotation_euler=s(d).to_track_quat('Z','Y').to_euler()   # signet on the little finger
    ring('signet',.0098,0,.0024,'brass',parent=g,n=48)
    e['joints']=[c for f_ in J for q in f_ for c in s(q)]; return e
def aim(pos,fingers,back):
    """matrix: wrist at pos, fingers pointing along one vector, back of the hand facing the other"""
    y=Vector(fingers).normalized(); z=Vector(back); z=(z-y*z.dot(y)).normalized(); x=y.cross(z); m=Matrix((x,y,z)).transposed().to_4x4(); m.translation=Vector(pos); return m
if __name__=='__main__':   # contact sheet of every hand, back and palm
    import sys; from master import *; from d_light import *
    s=reset(); materials(); dealer_materials(); root=link(bpy.data.objects.new('r',None)); root.location=(0,0,1.55)
    for i,k in enumerate(HANDS):
        x=(i-3)*.25; build_hand(root,1,k,aim((x,0,.03),(0,-.25,1),(0,-1,-.2)),1.0,.0014); build_hand(root,1,k,aim((x,0,-.27),(0,-.25,1),(0,1,.2)),1.0,.0014)
    studio_dome((0,0,1.6)); dealer_lights(); camera((0,-4,1.7),(0,0,1.6),75); s.render.film_transparent=True; render(sys.argv[1],1400,560,10)
