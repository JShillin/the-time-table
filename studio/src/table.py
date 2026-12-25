from lib import *
def backdrop(s): 
    box('t',(4,2.2,.04),(0,-.9,-.02),'lacquer',.01)
    area('key',(-1.3,-2.2,2.3),(0,0,.7),1.5,34,(1,.84,.66),1.5)
    area('front',(1.5,-2.6,1.2),(0,0,.7),1.3,7,(1,.80,.68),2.0)
    area('stripL',(-1.7,-.5,.9),(0,0,.7),.35,14,PER,2.2); area('stripR',(1.6,-.5,.9),(0,0,.7),.2,14,(1,.9,.75),2.2)
    area('rimA',(1.1,1.1,1.5),(0,0,.7),.5,26,ABS,1.0); area('rimP',(-1.2,1.0,1.2),(0,0,.6),.5,26,PER,1.2)
    for i in range(9): ring('bg',.4+i*.19,0,.012,'nPs' if i%3 else 'nAs').location=(0,2.6+i*.12,.75)
    for o in bpy.context.scene.objects:
        if o.name.startswith('bg'): o.rotation_euler=(pi/2,0,0)
