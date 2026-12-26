# layer_dealer.py scale samples outdir pose... : Sterling alone on alpha, lit and reflected by the real room, cut by the table he stands in, with the shadow his hands drop on it.
# Writes <pose>.png (alpha), <pose>_shadow.png and <pose>.json per pose; d_export.py turns them into art/sterling-*.webp and art/sterling.json.
from master import *
CROP=(940,220,1940,1180); CUT=('tabletop','lift','bri','bro','rail','apron','lc')
base=lambda o:o.name.split('.')[0]
PROJ=[project]                       # the face shot swaps in its own lens
def outline(o,idx): return [PROJ[0](o.matrix_world@o.data.vertices[i].co) for i in idx]
def measure(H,he,pose):
    """where the game can draw: visor glass, halo, card, all in plate pixels"""
    bpy.context.view_layer.update(); g=lambda n:next(o for o in bpy.context.scene.objects if base(o)==n); V=g('visor'); nu,nv=160,60; at=lambda i,j:i*nv+j
    d=dict(crop=CROP,visor=dict(outline=outline(V,[at(i,nv-1) for i in range(2,nu-2,4)]+[at(i,0) for i in range(nu-3,1,-4)]),quad=outline(V,[at(26,54),at(133,54),at(133,7),at(26,7)])))
    h=g('halo'); q=[h.matrix_world@Vector((HALO_R*cos(a),HALO_R*sin(a),0)) for a in np.linspace(0,2*pi,72,endpoint=False)]; P=np.array([PROJ[0](p) for p in q]); x,y=P[:,0],P[:,1]
    A=np.c_[x*x,x*y,y*y,x,y]; m=P.mean(0); X=P-m; s=300.; U=np.c_[X[:,0]**2,X[:,0]*X[:,1],X[:,1]**2,X[:,0],X[:,1]]/s; a,b,c,e,f=np.linalg.lstsq(U,np.ones(72),rcond=None)[0]/s   # the ring as one tilted ellipse
    ctr=np.linalg.solve([[2*a,b],[b,2*c]],[-e,-f]); k=1+a*ctr[0]**2+b*ctr[0]*ctr[1]+c*ctr[1]**2; w,v=np.linalg.eigh([[a,b/2],[b/2,c]]); r=np.sqrt(k/w); ang=math.degrees(math.atan2(v[1,0],v[0,0])); ang=(ang+90)%180-90
    ticks=[PROJ[0](h.matrix_world@Vector((HALO_R*cos(pi/2-2*pi*i/12),HALO_R*sin(pi/2-2*pi*i/12),0))) for i in range(12)]
    d['halo']=dict(centre=[round(float(t),1) for t in m+ctr],radii=[round(float(t),1) for t in r],angle=round(ang,2),tube=round(2*float(np.linalg.norm(np.array(PROJ[0](h.matrix_world@Vector((HALO_R+.011,0,0))))-np.array(PROJ[0](h.matrix_world@Vector((HALO_R-.011,0,0)))))),1),ticks=ticks)
    K=g('skull'); co=np.zeros(len(K.data.vertices)*3); K.data.vertices.foreach_get('co',co); co=co.reshape(-1,3); fr=co[co[:,1]<-.02]; at=lambda x,z:PROJ[0](K.matrix_world@Vector(tuple(fr[np.argmin(np.hypot(fr[:,0]-x,fr[:,2]-z))])))
    d['probe']=dict(mouth=[at(x,z) for x,z in((-.036,-.062),(-.018,-.062),(0,-.062),(.018,-.062),(.036,-.062),(.034,-.085),(.022,-.112),(0,-.118),(-.022,-.112),(-.034,-.085))],cheeks=[[at(s*x,z) for x,z in((.024,-.036),(.056,-.032),(.060,-.056),(.050,-.062),(.040,-.048))] for s in(-1,1)],top=PROJ[0](H.matrix_world@Vector((0,0,.205))),chin=at(0,-.126))   # for d_squint.py; left out of the art json
    if he and base(he)=='card': c=he['corners']; d['card']=[PROJ[0](he.matrix_world@Vector(c[i:i+3])) for i in(0,3,6,9)]
    return d
def shadow(path,mine,room,scale=.6):
    """what he takes away from an even light over the table: render the table with and without him"""
    s=bpy.context.scene; vl=bpy.context.view_layer; keep=[(o,o.hide_render,o.is_holdout) for o in room]; tab=[o for o in room if base(o) in CUT]; white=mat('w',(.8,.8,.8),1); wd=s.world.node_tree.nodes['Background'].inputs[1]; lk=wd.links[0].from_socket if wd.links else None
    if lk: s.world.node_tree.links.remove(wd.links[0])
    wd.default_value=0; hid=[o for o in s.objects if o.type=='LIGHT' or base(o)=='dome']; hk=[o.hide_render for o in hid]
    for o in room: o.hide_render=o not in tab; o.is_holdout=False
    for o in hid: o.hide_render=True
    for o in mine: o.visible_camera=False
    l=area('sh',(-.3,-.9,3.4),(0,-.3,.78),1.1,100,(1,1,1)); vt,lk_=s.view_settings.view_transform,s.view_settings.look; s.view_settings.look='None'; s.view_settings.view_transform='Raw'; vl.material_override=white; s.render.image_settings.color_depth='16'
    shoot(path,scale,24,crop=CROP,alpha=True,threshold=.02)
    free=path.replace('.png','_free.png').replace(os.path.basename(path).split('_')[0],'any')
    if not os.path.exists(free):
        for o in mine: o.hide_render=True
        shoot(free,scale,24,crop=CROP,alpha=True,threshold=.02)
        for o in mine: o.hide_render=False
    vl.material_override=None; s.view_settings.view_transform=vt; s.view_settings.look=lk_; s.render.image_settings.color_depth='8'; bpy.data.objects.remove(l)
    for o,h,f in keep: o.hide_render=h; o.is_holdout=f
    for o,h in zip(hid,hk): o.hide_render=h
    for o in mine: o.visible_camera=True
    if lk: s.world.node_tree.links.new(lk,wd)
def tame():
    """the room's overhead lamps bleach velvet shoulders; he gets his own light instead"""
    for n,k in(('table',.42),('hair',.35),('dealer',.8)): l=bpy.data.objects[n]; l.data.energy*=k; l.visible_glossy=False; l.data.color=(1,.78,.52)
def flag(objs):
    """keep the table, his jacket and the halo out of the chrome, as a photographer would with black card; only the painted dome, his own head and the shirt front reflect (his brows and hair mirrored in his forehead looked like a second pair of eyes and a row of beads)"""
    for o in objs:
        up=o.parent
        while up and base(up)!='head': up=up.parent
        if o.type in('EMPTY','CAMERA') or base(o)=='dome': continue
        m=o.data.materials[0].name if o.type!='LIGHT' and o.data.materials and o.data.materials[0] else ''
        if not (up and base(o) not in('brow','tache','hair')) and not m.startswith('shirt'): o.visible_glossy=False
if __name__=='__main__':
    sc,sm,out=float(sys.argv[1]),int(sys.argv[2]),sys.argv[3]; os.makedirs(out,exist_ok=True)
    s=full_scene(nstools=0); room=list(s.objects); table=[o for o in room if base(o) in CUT]; hide_from_camera([o for o in room if o not in table]); holdout(table); master_camera(); studio_dome(); dealer_lights(); tame(); flag(room); extra=list(s.objects)
    for pose in sys.argv[4:]:
        if pose=='face':                                                             # 640 square bust, close up, its own pixel space
            N=640; camera((.10,-4.6,1.98),(.0,.05,1.795),142,(0,-.2,1.75),11); r=s.render; r.use_border=False; H,he=build_dealer(dealer_root(),pose='face'); mine=new_since(extra); flag(mine)
            def near(p): r.resolution_x=r.resolution_y=N; bpy.context.view_layer.update(); c=world_to_camera_view(s,s.camera,Vector(p)); return [round(c.x*N,2),round((1-c.y)*N,2)]
            PROJ[0]=near; m=measure(H,he,pose); m['crop']=[0,0,N,N]; json.dump(m,open(f'{out}/face.json','w')); r.film_transparent=True; r.image_settings.color_mode='RGBA'; s.cycles.adaptive_threshold=.03; render(f'{out}/face.png',round(N*sc),round(N*sc),sm); PROJ[0]=project; master_camera()
            for o in mine: bpy.data.objects.remove(o)
            extra=list(s.objects); holdout(table); continue
        H,he=build_dealer(dealer_root(),pose=pose,fine=sc>1); mine=new_since(extra); flag(mine); json.dump(measure(H,he,pose),open(f'{out}/{pose}.json','w')); vis=[o for o in mine if o.type!='EMPTY']
        shoot(f'{out}/{pose}.png',sc,sm,crop=CROP,alpha=True,threshold=.03 if sc>1 else .06); shadow(f'{out}/{pose}_shadow.png',vis,room)
        for o in mine: bpy.data.objects.remove(o)
        bpy.data.orphans_purge()
