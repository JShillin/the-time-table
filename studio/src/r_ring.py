"""r_ring.py px samples : the year ring and its neon from straight above, on alpha. Render once, then export lit, unlit and one-colour versions."""
from room import *
from r_groups import *
def numeral_brass():
    """airbrushed brass: pale at the top of each numeral, honey at the foot, a bright bevel. Reads at 14px tall."""
    m=mat('inlay',(.9,.62,.30),.26,1); t=m.node_tree; N=t.nodes.new; L=t.links.new; b=t.nodes['Principled BSDF']; tc=N('ShaderNodeTexCoord'); sp=N('ShaderNodeSeparateXYZ'); L(tc.outputs['Object'],sp.inputs[0])
    mr=N('ShaderNodeMapRange'); mr.inputs[1].default_value=-.030; mr.inputs[2].default_value=.030; L(sp.outputs[1],mr.inputs[0]); r=N('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=0; e[0].color=(.55,.23,.045,1); e[1].position=1; e[1].color=(1,.76,.40,1)
    for p,c in((.34,(.84,.44,.12)),(.50,(1,.62,.24)),(.56,(1,.84,.52))): x=e.new(p); x.color=(*c,1)
    L(mr.outputs[0],r.inputs[0]); L(r.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=1.35; L(r.outputs[0],b.inputs['Base Color']); return m
def scene():
    s=reset(); materials(); white_neon(M)
    M['trough']=wear(mat('trough',(.016,.007,.014),.22,0,Coat_Weight=.6,Coat_Roughness=.1),.15,.35,8)
    M['inlay']=numeral_brass()
    build_inlay(); group_by_material(s.objects,{'nP':'nP','nA':'nA','nO':'nO','inlay':'metal','brass':'metal','trough':'metal'})
    key=area('t',(-1.6,2.4,3.4),(0,0,TOP),1.6,70,(1,.86,.68)); soft=area('t2',(0,0,5),(0,0,TOP),3.4,16,(1,.80,.58)); set_group([key,soft],'metal')
    chromeworld(.35); s.world.lightgroup='metal'
    c=camera((0,0,4),(0,0,TOP),50); c.data.type='ORTHO'; c.data.ortho_scale=2.5; c.rotation_euler=(0,0,0)   # 2.5 m square = stage.json table.half * 2, north up
    return s
if __name__=='__main__':
    px,sm=int(sys.argv[1]),int(sys.argv[2]); scene(); render_groups(A+f'renders/ring_{px}',px,px,sm)
