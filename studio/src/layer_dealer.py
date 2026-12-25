# layer_dealer.py scale samples out : Sterling alone on alpha, lit and reflected by the real room, cut by the table he stands in
from master import *
CROP=(940,220,1940,1180)
if __name__=='__main__':
    sc,sm,out=float(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
    s=full_scene(nstools=0); room=list(s.objects); root=dealer_root(); H,he=build_dealer(root,visor_strength=0)
    c=link(bpy.data.objects.new('card',None)); c.parent=root; c.location=(-.335,-.375,.60); c.rotation_euler=(math.radians(84),math.radians(9),math.radians(-14)); mystery_card(c,'film')
    table=[o for o in room if o.name.split('.')[0] in('tabletop','lift','bri','bro','rail','apron','lc')]
    hide_from_camera([o for o in room if o not in table]); holdout(table); master_camera()
    bpy.context.view_layer.update(); V=bpy.data.objects['visor']; nu,nv=160,60; v=lambda i,j:project(V.matrix_world@V.data.vertices[i*nv+j].co)
    edge=[v(i,nv-1) for i in range(0,nu,6)]+[v(i,0) for i in range(nu-1,-1,-6)]
    json.dump({'idle':dict(crop=CROP,visor=dict(outline=edge,quad=[v(24,52),v(135,52),v(135,8),v(24,8)]))},open(A+'../art/sterling.json','w'))
    shoot(out,sc,sm,crop=CROP,alpha=True)
