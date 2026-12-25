# d_draft.py outdir scale samples pose... : fast look at whole poses, no room, plain table cut-out
import sys,time; out,sc,sm=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]); names=sys.argv[4:]
from master import *
CROP=(940,220,1940,1180)
s=reset(); materials(); chromeworld(.35); lathe('tabletop',[(.50,TOP-.2),(.50,TOP+.007),(.555,TOP+.007),(.556,TOP),(1.2,TOP),(1.40,TOP-.02),(1.42,TOP-.1)],'lacquer',120); T_=list(s.objects); studio_dome(); dealer_lights(); area('dealer',(-1.3,-2.6,3.0),(0,0,1.4),.8,20,(1,.86,.7),spread=.6); area('hair',(1.0,2.2,3.4),(0,0,1.5),.5,40,(.8,1,.3),spread=.7); holdout(T_); master_camera()
for n in names:
    t=time.time(); before=list(s.objects); build_dealer(dealer_root(),pose=n,fine=sc>1); print('built',n,round(time.time()-t,1),flush=True); shoot(f'{out}/{n}.png',sc,sm,crop=CROP,alpha=True,threshold=.06)
    for o in new_since(before): bpy.data.objects.remove(o)
