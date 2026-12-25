# layer_inlay.py px samples out : the year ring and its neon seen from straight above, on alpha. The game spins this flat image on the table.
from master import *
px,sm,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
s=reset(); materials(); build_table(); KEEP=('yr','st','br','griff','g1','g2')
for o in list(s.objects):
    if o.name.split('.')[0] not in KEEP: bpy.data.objects.remove(o)
area('t',(0,0,5),(0,0,TOP),3,60,(1,.85,.65)); chromeworld(.35)
c=camera((0,0,4),(0,0,TOP),50); c.data.type='ORTHO'; c.data.ortho_scale=2.5; c.rotation_euler=(0,0,0)   # 2.5 m square = stage.json table.half * 2, north up
s.render.film_transparent=True; s.render.image_settings.color_mode='RGBA'; render(out,px,px,sm)
