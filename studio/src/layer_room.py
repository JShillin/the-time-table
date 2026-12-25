# layer_room.py scale samples out : the room and table through the master camera, windows cut out to alpha, no dealer
from master import *
sc,sm,out=float(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
s=full_scene(nstools=0)
bpy.data.objects['galaxy'].visible_camera=False                      # still lights and reflects; the game puts its own galaxy behind
b=list(s.objects); build_dealer(dealer_root(),raise_arm=False); hide_from_camera(new_since(b))   # Sterling still shows in the lacquer
master_camera()
S=1.25; plane=[project((x,y,TOP)) for x,y in((-S,S),(S,S),(S,-S),(-S,-S))]
json.dump(dict(plate=[MW,MH],table=dict(half=S,corners=plane,centre=project((0,0,TOP))),riffRadius=.735,yearRadius=1.045,railRadius=1.335,
  seats={str(r):[project((r*sin(2*pi*i/24),-r*cos(2*pi*i/24),TOP)) for i in range(24)] for r in(.835,1.0)}),open(A+'../art/stage.json','w'))
shoot(out,sc,sm,alpha=True)
