"""r_ring.py px samples : the year ring and its neon from straight above, on alpha. Render once, then export lit, unlit and one-colour versions."""
from room import *
from r_groups import *
def scene():
    s=reset(); materials(); white_neon(M)
    build_inlay(); group_by_material(s.objects,{'nP':'nP','nA':'nA','nO':'nO','inlay':'metal','brass':'metal','trough':'metal'})
    key=area('t',(-1.6,2.4,3.4),(0,0,TOP),1.6,70,(1,.86,.68)); soft=area('t2',(0,0,5),(0,0,TOP),3.4,16,(1,.80,.58)); set_group([key,soft],'metal')
    chromeworld(.35); s.world.lightgroup='metal'
    c=camera((0,0,4),(0,0,TOP),50); c.data.type='ORTHO'; c.data.ortho_scale=2.5; c.rotation_euler=(0,0,0)   # 2.5 m square = stage.json table.half * 2, north up
    return s
if __name__=='__main__':
    px,sm=int(sys.argv[1]),int(sys.argv[2]); scene(); render_groups(A+f'renders/ring_{px}',px,px,sm)
