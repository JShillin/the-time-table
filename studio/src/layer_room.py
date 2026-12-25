"""layer_room.py scale samples name [threshold] : the room and table through the master camera as light groups, windows cut to alpha, no dealer.
Then r_room_mix.py turns one render into the six moods."""
import os,sys; D_=os.environ.get('DEALER_SRC'); D_ and D_ not in sys.path and sys.path.insert(0,D_)      # a newer Sterling may live elsewhere until the branches meet
from master import *
from r_groups import *
GALAXY=dict(x=-357,y=-17,w=3594,h=1498)     # where galaxy.jpg sits in plate pixels at rest: its core in the window at Sterling's left hand; room to drift 300 px either way
def room_scene(inlay=False,nstools=0):
    s=reset(); materials(); white_neon(M); build_room(nstools=nstools); build_table(inlay=inlay); lights(); chromeworld(.35); return s
def assign(s):
    """which switch on the wall turns each thing on"""
    s.world.lightgroup='stars'; w={'nP':'nP','nPs':'nP','nA':'nA','nAs':'nA','nO':'nO','nC':'nP','opal':'lamps','shell':'lamps','planet':'lamps','planet2':'lamps','barlight':'bar','barback':'bar','gal':'stars','halo':'lamps'}
    group_by_material(s.objects,w)
    for o in s.objects:
        n=o.name.split('.')[0]
        if n=='wr': o.lightgroup='well'
        if o.type=='LIGHT':
            o.lightgroup={'table':'key','hand':'key','dealer':'key','hair':'key','fillL':'fill','fillR':'fill','cove':'nP','down':'down','pool':'lamps'}.get(n,'key')
            if o.lightgroup=='nP': o.data.color=(1,1,1); o.data.energy*=.45
if __name__=='__main__':
    sc,sm,out=float(sys.argv[1]),int(sys.argv[2]),sys.argv[3]; th=float(sys.argv[4]) if len(sys.argv)>4 else .03
    s=room_scene(); bpy.data.objects['galaxy'].visible_camera=False       # still lights and reflects; the game puts its own galaxy behind
    b=list(s.objects); build_dealer(dealer_root(),raise_arm=False,visor_strength=0); hide_from_camera(new_since(b))   # Sterling still shows in the lacquer
    for R_,n in((.63,'nA'),(1.172,'nP')): ring('gx',R_,TOP+.004,.0052,n,n=240).visible_camera=False                 # the spinning ring's round tubes light the lips and rail
    assign(s); master_camera()
    S_=1.25; plane=[project((x,y,TOP)) for x,y in((-S_,S_),(S_,S_),(S_,-S_),(-S_,-S_))]
    json.dump(dict(plate=[MW,MH],table=dict(half=S_,corners=plane,centre=project((0,0,TOP))),galaxy=GALAXY,riffRadius=.735,yearRadius=1.045,railRadius=1.335,
      seats={str(r):[project((r*sin(2*pi*i/24),-r*cos(2*pi*i/24),TOP)) for i in range(24)] for r in(.835,1.0)}),open(A+'../art/stage.json','w'))
    render_groups(A+'renders/'+out,round(MW*sc),round(MH*sc),sm,th)
