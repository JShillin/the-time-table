"""Sterling, the dealer. build_dealer(root,pose=...) makes the whole figure; d_poses.py says what he does, d_head/d_body/d_hand sculpt him, d_light.py flatters him.
Head and hands are skinned from distance fields: uv pip install --python /opt/blender-venv/bin/python scikit-image scipy
Sculpts and sleeves are cached in renders/cache, so the first build of a pose is the slow one."""
from d_body import *
from d_light import *
from d_poses import *
HEAD=1.80; HEAD_Z=.862; HALO_R=.365
def halo(parent,st,tip):
    """the only clock in the room, and it has no hands. Its tube is champagne, never a category colour"""
    h=link(bpy.data.objects.new('halo',None)); h.parent=parent; h.location=Vector(tuple(st(np.array((0.,.125,.985))))); h.rotation_euler=(D(60+tip[0]),D(-8+tip[1]),D(5)); R=HALO_R
    lathe('haloring',rnd([(R-.022,.007),(R-.022,-.007),(R-.010,-.010),(R-.0075,-.003),(R+.0075,-.003),(R+.010,-.010),(R+.022,-.007),(R+.022,.007),(R+.010,.010),(R+.0075,.003),(R-.0075,.003),(R-.010,.010),(R-.022,.007)],.002),'brass',220,parent=h)
    for z in(-.0045,.0045): ring('halon',R,z,.0048,'halo',parent=h)
    for i in range(12): a=2*pi*i/12; q=i%3==0; box('tick',(.066 if q else .046,.014 if q else .009,.030),(R*cos(a),R*sin(a),0),'brass',.002,(0,0,a),h)
    return h
def blank_card(parent,M4,side,lie,w=.185,h=.262):
    """a dark lacquer slab in a brass edge, lying on the palm; the face is left empty for the game. Its four face corners are kept on the empty"""
    cx,cy,tilt=lie; r=.018; e=link(bpy.data.objects.new('card',None)); e.parent=parent
    m=M4@Matrix.Translation((side*cx*1.18,cy*1.18,-.0275))@Matrix.Rotation(pi,4,'Y')@Matrix.Rotation(D(tilt),4,'Z'); e.matrix_local=m     # local x right, y up, z out of the palm
    plate('cb',[rrect(w,h,r),rrect(w-.018,h-.018,r-.006)[::-1]],.0095,.0022,'brass',parent=e); plate('cf',[rrect(w-.016,h-.016,r-.006)],.0045,.0005,'cardface',parent=e); tube('cl',[(px,py,.0026) for px,py in rrect(w-.034,h-.034,.009)],.0010,'brass',True,parent=e)
    e['corners']=[c_ for px,py in((-w/2,h/2),(w/2,h/2),(w/2,-h/2),(-w/2,-h/2)) for c_ in(px,py,.004)]; return e
def build_dealer(root,card=None,visor_strength=0,raise_arm=False,head_rot=None,pose=None,fine=True):
    """returns the head empty and the hand (or card) empty on the viewer's left. raise_arm=True is the old name for pose='offer'"""
    dealer_materials(); p=POSES[pose or ('offer' if raise_arm else 'idle')]; st=Stance(**p['body']); q=1 if fine else 1.5
    hd=p['head'] if head_rot is None else tuple(math.degrees(v) for v in head_rot); nud=np.array(hd[3] if len(hd)>3 else (0,0,0),float); Hp=st(np.array((0.,-.014,HEAD_Z)))+nud
    H=link(bpy.data.objects.new('head',None)); H.parent=root; H.location=Vector(tuple(Hp)); H.rotation_euler=(D(hd[0]),D(hd[1]),D(hd[2])); H.scale=(HEAD,)*3; build_head(H,p['face'],h=.0014*q,visor_strength=visor_strength)
    # neck: turned brass bellows under a chrome throat, bent to meet the head
    a=st(np.array((0.,.004,.52))); b=Hp+np.array((0,.012,-.110)); n=[a+(b-a)*t for t in np.linspace(0,1,40)]; tube('neckc',n,.066,'chromeclean',parent=root,res=10)
    for t in np.linspace(.30,.78,6): c=a+(b-a)*t; e=link(bpy.data.objects.new('bellow',None)); e.parent=root; e.location=Vector(tuple(c)); e.rotation_euler=Vector(tuple(b-a)).to_track_quat('Z','Y').to_euler(); ring('nb',.067,0,.0075,'brass',parent=e,n=70)
    halo(root,st,p.get('halo',(0,0))); body(root,st); hands={}
    for side,k in((-1,'a'),(1,'b')):
        r=p[k]; S=st(np.array((side*.236,.004,.420))); M4=aim(r['w'],r['fingers'],r['back']); d=(Vector(r['w'])-Vector(r['e'])).normalized()
        W=Vector(r['w'])-d*.052; sleeve(root,side,S,r['e'],W,r['hand'],M4); n=spline([W-d*.02,W+d*.012,Vector(r['w'])-d*.012,Vector(r['w'])+Vector(r['fingers']).normalized()*.004],24); tube('wrist',n,.0300,'hand',parent=root,res=10); hands[k]=build_hand(root,side,r['hand'],M4,h=.0011*q)
    he=hands['a']
    if 'card' in p: r=p['a']; he=blank_card(root,aim(r['w'],r['fingers'],r['back']),-1,p['card'])
    return H,he
def mystery_card(parent,cat='film',w=.115,h=.165):
    """a lacquer slab in a brass edge with the category sign cut in neon"""
    neon={'film':'nP','product':'nA','pop':'nO'}[cat]; r=.012
    plate('cb',[rrect(w,h,r),rrect(w-.009,h-.009,r-.004)[::-1]],.0065,.0012,'brass',parent=parent); plate('cf',[rrect(w-.008,h-.008,r-.004)],.0035,.0004,'lacquer',parent=parent)
    for s,off,m in((1,.013,neon),(1,.019,'brass')): 
        l=rrect(w-off*1.5,h-off*1.5,.008); tube('cl',[(x,y,.0022) for x,y in l],.0011 if m=='brass' else .0013,m,True,parent=parent)
    z=.003; R=.030
    if cat=='film':
        ring('i',R,z,.0021,neon,parent=parent,n=70)
        for i in range(5): a=pi/2+i*2*pi/5; ring('i',.0072,z,.0014,neon,parent=parent,n=30,c=(R*.58*cos(a),R*.58*sin(a)))
        ring('i',.003,z,.0014,neon,parent=parent,n=20)
    elif cat=='product':
        hx=[(R*1.08*cos(pi/6+i*pi/3),R*1.08*sin(pi/6+i*pi/3),z) for i in range(6)]; tube('i',hx,.0021,neon,True,parent=parent)
        for i in(0,2,4): tube('i',[(0,0,z),hx[i]],.0016,neon,parent=parent)
    else:
        s=[(x,y,z) for x,y in star(R*1.2,R*.46,4)]; tube('i',s,.0021,neon,True,parent=parent); ring('i',.005,z,.0015,neon,parent=parent,n=24)
    return parent
