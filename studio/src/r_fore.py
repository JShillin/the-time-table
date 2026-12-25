"""r_fore.py scale samples : somebody's drink and the edge of their ledge, out of focus, bottom corners only, in master frame coordinates."""
import sys
from layer_room import *
sc,sm=float(sys.argv[1]),int(sys.argv[2]); s=room_scene(); room=list(s.objects); hide_from_camera(room); cam=master_camera((0,-.17,1.72),.95)
bpy.context.view_layer.update(); mw=cam.matrix_world; at=lambda px,py,d: mw@Vector(((px/MW*2-1)*.75*d,(1-py/MH*2)*.375*d,-d))    # a plate pixel at a distance from the lens
def ledge(px,py,d,yaw,sx):
    e=link(bpy.data.objects.new('fl',None)); e.location=at(px,py,d); e.rotation_euler=(0,0,yaw)
    box('fledge',(1.1,.60,.05),(sx*.55,0,-.027),'lacquer',.02,parent=e); tube('flip',[(sx*1.0,.30,-.012),(sx*.05,.30,-.012),(sx*.0,.25,-.012),(sx*.0,-.30,-.012)],.0115,'brass',parent=e); return e
R_=ledge(2350,1330,1.02,.10,1); p=R_.location
coupe((p.x+.17,p.y+.12,p.z),s=1.15); e=stack(p.x+.29,p.y+.02,p.z,3,'brass',2)
L_=ledge(500,1395,.98,-.12,-1); q=L_.location; stack(q.x-.13,q.y+.12,q.z,5,'brass',4); stack(q.x-.20,q.y+.17,q.z,2,'pearl',5)
k=area('fk',(p.x-.1,p.y+.9,p.z+.7),p,.35,4.5,(1,.70,.42)); k2=area('fk2',(q.x+.2,q.y+.9,q.z+.6),q,.35,3,(1,.62,.36)); k3=area('fk3',(p.x+.6,p.y+.6,p.z+.35),p,.2,1.6,PER)
assign(s); render_groups(A+'renders/fore',round(MW*sc),round(MH*sc),sm,.05)
