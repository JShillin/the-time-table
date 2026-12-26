"""r_fore.py scale samples : somebody's drink and the edge of their ledge, out of focus, bottom corners only, in master frame coordinates."""
import sys
from layer_room import *
sc,sm=float(sys.argv[1]),int(sys.argv[2]); s=room_scene(); room=list(s.objects); hide_from_camera(room); cam=master_camera((0,-.17,1.72),.95)
bpy.context.view_layer.update(); mw=cam.matrix_world; at=lambda px,py,d: mw@Vector(((px/MW*2-1)*.75*d,(1-py/MH*2)*.375*d,-d))    # a plate pixel at a distance from the lens
def table(px,py,d,R):
    """the near arc of a small round lacquer table with a brass lip"""
    e=at(px,py,d); x,y,z=e; lathe('ftab',[(0,z),(R-.006,z),(R,z-.004),(R,z-.030),(R-.02,z-.036),(0,z-.036)],'lacquer',160,(x,y,0)); ring('flip',R+.002,z-.006,.0065,'brass',c=(x,y),n=200); return e
def only(light,objs):
    c=bpy.data.collections.new(light.name+'_c'); [c.objects.link(o) for o in objs]; light.light_linking.receiver_collection=c
wine=bpy.data.materials.new('wine'); wine.use_nodes=True; b=wine.node_tree.nodes['Principled BSDF']
for k_,v_ in {'Base Color':(1,.60,.20,1),'Roughness':.35,'Subsurface Weight':.5,'Subsurface Scale':.03}.items(): b.inputs[k_].default_value=v_
p=table(2790,1400,1.02,.27); n=set(s.objects); coupe((p.x-.055,p.y+.05,p.z),s=1.2); cup=[o for o in s.objects if o not in n]; lips=[o for o in s.objects if o.name.startswith('flip')]
for o in cup:
    if o.name.startswith('liq'): o.data.materials.clear(); o.data.materials.append(wine)
q=table(70,1420,.98,.25); n=set(s.objects); stack(q.x+.06,q.y+.07,q.z,5,'brass',4); stack(q.x+.015,q.y+.125,q.z,3,'pearl',5); chips=[o for o in s.objects if o not in n]
g=(p.x-.055,p.y+.05,p.z+.13)                                                  # lights touch the glass and chips only, so the lacquer stays dark
k=area('fk',(g[0]-.35,g[1]+.5,g[2]+.25),g,.22,9,(1,.76,.46)); k3=area('fk3',(g[0]+.4,g[1]+.25,g[2]+.1),g,.10,4,(1,.70,.40),sy=.5); only(k,cup+lips); only(k3,cup)
k2=area('fk2',(q.x+.3,q.y+.6,q.z+.5),q,.3,5,(1,.70,.42)); only(k2,chips)
assign(s); render_groups(A+'renders/fore',round(MW*sc),round(MH*sc),sm,.05)
