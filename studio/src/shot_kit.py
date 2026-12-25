import sys; from room import *
shot,q=sys.argv[1],sys.argv[2]; f=q=='final'; s=reset(); materials(); M['plumink']=mat('plumink',(.09,.008,.05),.35); chromeworld(.8); s.cycles.adaptive_threshold=.04
def studio(k=1.0,warm=True):
    area('k',(-.9,-.7,1.3),(0,0,0),.7,9*k,(1,.86,.7),1.0); area('r',(1.2,.5,.7),(0,0,.05),.25,7*k,PER,1.4); area('b',(-.4,1.3,.6),(0,0,.05),.3,5*k,ABS,1.2).visible_glossy=False; area('top',(.3,.2,1.6),(0,0,0),.5,3*k,(1,.8,.7))
def groove_slab(W,Hh,lines,wid,dep,loc=(0,0,0),step=.0016,m='lacquer'):
    kd=KDTree(sum(map(len,lines))); i=0
    for l in lines:
        for x,y in l: kd.insert((x,y,0),i); i+=1
    kd.balance(); nx,ny=int(W/step),int(Hh/step); P=np.zeros((nx,ny,3))
    for a in range(nx):
        for b in range(ny):
            x,y=-W/2+W*a/(nx-1),-Hh/2+Hh*b/(ny-1); d=kd.find((x,y,0))[2]; e=min(W/2-abs(x),Hh/2-abs(y)); z=-dep*(1-(d/wid)**4)**.5 if d<wid else 0; z-=.02*max(0,1-e/.012)**2.2
            P[a,b]=(x+loc[0],y+loc[1],z+loc[2])
    return grid('slab',P,m)
if shot=='exploded':
    # one frame, seven layers, lifted apart along its own axis
    W,Hh=1.0,.62; e=link(bpy.data.objects.new('e',None)); 
    def riffrect(off,w=W-.17,h=Hh-.17,r=.07): return [(x,y) for x,y in rrect(w+off*2,h+off*2,r+off,14)]
    gap=.155
    def L(k): o=link(bpy.data.objects.new('L',None)); o.parent=e; o.location=(0,0,k*gap); return o
    l0=L(0); plate('back',[rrect(W,Hh,.10)],.022,.006,'brass',parent=l0); plate('bk2',[rrect(W-.04,Hh-.04,.085)],.004,.001,'smoke',(0,0,.012),parent=l0)
    for sx in(-1,1):
        for sy in(-1,1): lathe('post',rnd([(0,.05),(.012,.05),(.012,.012),(.02,.012),(.02,.0)],.002),'brass',40,(sx*(W/2-.075),sy*(Hh/2-.075),.0),parent=l0)
    l1=L(1); plate('tray',[rrect(W-.03,Hh-.03,.09),rrect(W-.30,Hh-.30,.045)[::-1]],.012,.003,'rubber',parent=l1)
    q_=riff(RIFF[:12],.052,.0145,.0075,0); 
    for k,(m,off) in enumerate((('nP',-.014),('nP',.0),('nA',.014))): tube('t',[(x,y,.018) for x,y in riffrect(off)],.0052,m,True,parent=l1)
    for i in range(10): x=-.32+i*.071; [box('clip',(.010,.052,.016),(x,sy*(Hh/2-.085),.014),'brass',.002,parent=l1) for sy in(-1,1)]
    tube('lead',spline([(W/2-.085,-.02,.016),(W/2-.03,-.03,.02),(W/2+.05,-.06,-.03),(W/2+.09,-.10,-.10),(W/2+.03,-.14,-.145)],40),.006,'rubber',parent=l1)
    l2=L(2); fg=mat('frost',(1,.93,.88),.32,0,Transmission_Weight=1.,IOR=1.2); plate('dif',[rrect(W-.05,Hh-.05,.08)],.010,.002,fg,parent=l2)
    l3=L(3)
    def band(a,b): return [riffrect(a),riffrect(b)[::-1]]
    plate('f1',[rrect(W,Hh,.10),riffrect(.022)[::-1]],.030,.007,'lacquer',parent=l3); plate('f3',[riffrect(-.022),rrect(W-.30,Hh-.30,.045)[::-1]],.030,.007,'lacquer',parent=l3)
    for i in range(4): a=i; box('br',(.012,.05,.008) if i<2 else (.05,.012,.008),((-.2,(Hh-.17)/2),(.2,-(Hh-.17)/2),((W-.17)/2,.1),(-(W-.17)/2,-.1))[i]+(-.012,),'lacquer',.002,parent=l3)
    l4=L(4); plate('bez',[rrect(W+.022,Hh+.022,.111),rrect(W-.020,Hh-.020,.09)[::-1]],.036,.007,'brass',parent=l4); plate('bez2',[rrect(W-.29,Hh-.29,.050),rrect(W-.33,Hh-.33,.032)[::-1]],.020,.005,'chrome',parent=l4)
    l5=L(5); plate('glass',[rrect(W-.30,Hh-.30,.045)],.010,.003,'glass',parent=l5); 
    e.rotation_euler=(math.radians(-62),0,math.radians(0)); e2=link(bpy.data.objects.new('e2',None)); e.parent=e2; e.rotation_euler=(0,0,0); e2.rotation_euler=(math.radians(52),math.radians(0),math.radians(38))
    area('k',(-2,-2.2,2.6),(0,0,.3),1.3,55,(1,.86,.7),1.6); area('r',(2.2,-.2,1.2),(0,0,.3),.4,26,(1,.75,.6),2.4); area('b',(-.6,2,1.5),(0,0,.3),.7,40,ABS,1.6); area('u',(0,-1,-1.6),(0,0,.2),1.2,16,PER)
    v=Vector((0,0,1)); v.rotate(Euler((math.radians(52),0,math.radians(38)))); mid=v*gap*2.5
    camera((mid.x+.1,mid.y-4.2,mid.z+.75),tuple(mid),72); s.render.film_transparent=True; s.render.image_settings.color_mode='RGBA'
    render(A+f'renders/exploded_{q}.png',*((1500,1100) if f else (600,440)),46 if f else 24)
else:
    studio(.45 if shot=='m_chrome' else 1); cam=((.0,-.62,.50),(0,.0,.0),62)
    if shot=='m_lacquer':
        lines=[dense(riff(RIFF[1:9],.062,.040,.020,(k-1)*.016,8,x0=-.25),.002) for k in range(3)]; lines=[[(x,y-.06) for x,y in l] for l in lines]
        groove_slab(.52,.36,lines,.0066,.009)
        for k,l in enumerate(lines): tube('t',[(x,y,-.004) for x,y in l if abs(x)<.255],.0036,['nP','nP','nA'][k])
        for p in((-.2,.13),(.21,.145)): plate('st',[star(.02,.006)],.003,.0006,'inlay',(*p,.001))
        area('lx',(.1,1.3,.75),(0,0,0),1.1,5,(1,.45,.30),.35); cam=((-.10,-.40,.36),(.0,-.005,-.01),58)
    if shot=='m_velvet':
        nx,ny=900,240; X=np.linspace(-.3,.3,nx)[:,None]*np.ones((1,ny)); Y=np.ones((nx,1))*np.linspace(-.24,.24,ny)[None]; sw=X+.03*np.sin(Y*9); Z=.021*np.abs(np.sin(sw*pi/.031))**.6+.0012*np.sin(X*140)*np.sin(Y*90+X*30)+.01*np.sin(Y*13+X*5); grid('v',np.stack([X,Y,Z],-1),'velvet')
        for y in(-.105,): tube('p',[(x,y+0*x,.030+.004*sin(x*20)) for x in np.linspace(-.3,.3,60)],.0045,'brass')
        area('v',(.7,.2,.35),(0,0,.02),.3,13,(1,.55,.45),1.0); area('v2',(-.6,-.5,.6),(0,0,.02),.4,6,(1,.75,.65)); cam=((.05,-.56,.50),(0,-.01,.02),72)
    if shot=='m_chrome':
        n=420; X=np.linspace(-.34,.34,n)[:,None]*np.ones((1,n)); Y=X.T.copy()*1.7+.1; r_=lambda x,y,s_:np.exp(-((X-x)**2+(Y-y)**2)/s_**2)
        Z=.10*r_(-.09,.05,.075)+.075*r_(.12,-.03,.06)+.05*r_(.02,.17,.05)+.045*r_(-.17,-.10,.045)+.012*np.sin(np.hypot(X+.09,Y-.05)*70)*np.exp(-np.hypot(X+.09,Y-.05)*7)+.008*np.sin(X*17+Y*9); grid('c',np.stack([X,Y,Z],-1),'chromeclean')
        sphere('d',.022,(-.085,.05,.165),'chromeclean',scale=(1,1,1.15)); sphere('d2',.012,(.118,-.03,.115),'chromeclean')
    if shot=='m_terrazzo':
        M['tz2']=terrazzo(34); grid('z',np.array([[(x,y,0) for y in np.linspace(-.6,1.6,4)] for x in np.linspace(-1.4,1.4,4)]),'tz2')
        for x,y,S_ in((-.02,.0,.105),(.17,.13,.045),(-.19,-.09,.034),(.19,-.11,.026)): plate('fs',[star(S_,S_*.22)],.004,.0009,'brass',(x,y,.0006))
        tube('strip',[(-.5,-.165,.0),(.5,.235,.0)],.004,'brass')
    if shot=='m_glass':
        lathe('bg',[(0,-.001),(.6,-.001)],'smoke',60)
        for i in range(9): a=2*pi*i/9; plate('fin',[rrect(.012,.13,.0055,6)],.05,.002,'brass',(.10*cos(a),.10*sin(a),.066),(pi/2,0,a+pi/2))
        lathe('gl',rnd([(.0,.012),(.080,.012),(.088,.02),(.088,.17),(.082,.17),(.082,.02),(0,.018)],.004),'glass',360,flute=lambda t,j:.0035*abs(math.sin(t*22)) if 2<j<9 else 0)
        for z in(.0,.135): lathe('rg',rnd([(.092,z),(.112,z),(.115,z+.006),(.115,z+.018),(.112,z+.024),(.092,z+.024)],.003),'brass',120)
        tube('fil',[(.030*cos(t*6.283*5),.030*sin(t*6.283*5),.03+t*.10) for t in np.linspace(0,1,240)],.0042,'nP'); cam=((.05,-.74,.33),(0,0,.080),66)
    if shot=='m_chips':
        lathe('bg',[(0,0),(.8,0)],'lacquer',60); stack(-.05,.02,0,6,'persatin',1); stack(.035,.03,0,4,'absatin',2); stack(-.005,-.055,0,3,'orchid',3); chip((.085,-.035,.028),'persatin',.4,(math.radians(62),math.radians(14))); cam=((.02,-.36,.24),(.012,0,.022),66)
    camera(*cam,(0,-.02,.02),5.6)
    render(A+f'renders/{shot}_{q}.png',*((620,560) if f else (310,280)),46 if f else 24)
