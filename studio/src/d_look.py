# d_look.py out face [zoom] [samples] : quick look at the head on its own, through the master camera
import sys,time; from master import *; from d_head import *; from d_light import *
out,face=sys.argv[1:3]; z=float(sys.argv[3]) if len(sys.argv)>3 else 2; sm=int(sys.argv[4]) if len(sys.argv)>4 else 16; t=time.time()
s=reset(); materials(); dealer_materials(); chromeworld(.35); root=dealer_root(); H=link(bpy.data.objects.new('head',None)); H.parent=root; H.location=(0,-.012,.866); H.rotation_euler=(math.radians(-3),math.radians(5),math.radians(9)); H.scale=(1.8,)*3
build_head(H,face,h=.0016); studio_dome(); dealer_lights(); area('hair',(1.0,2.2,3.4),(0,0,1.5),.5,40,(.8,1,.3),spread=.7); master_camera(); print('built',time.time()-t)
shoot(out,z,sm,crop=(1230,260,1650,720),alpha=True)
