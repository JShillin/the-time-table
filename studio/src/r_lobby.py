"""r_lobby.py wide|tall scale samples name [threshold] : key art, as light groups. r_lobby_mix.py finishes it.
wide: low at the table's shoulder, Sterling at right against the galaxy, the left side left quiet. tall: from the rail, up into the well."""
import os,sys; D_=os.environ.get('DEALER_SRC'); D_ and sys.path.insert(0,D_)      # a newer Sterling may live elsewhere until the branches meet
from layer_room import *
SHOT=dict(wide=(2560,1440),tall=(1290,2400))
def well_neon():
    for o in bpy.context.scene.objects:
        if o.name.split('.')[0]=='wr':
            k=int(o.data.materials[0].name.split('.')[0][1:]); f=.90**k; o.data.materials[0]=glow(f'wn{k}',[PER,PER,ABS][k%3],.85*f*(.7 if k%3==2 else 1),1.7*f*(.7 if k%3==2 else 1),5*f)
def props():
    M['enR']=mat('enR',(.75,.13,.20),.3,0,Coat_Weight=.6); M['enI']=mat('enI',(.18,.50,.72),.3,0,Coat_Weight=.6); M['enB']=mat('enB',(.80,.50,.08),.3,0,Coat_Weight=.6)
def sterling(pose,sign='film',strength=1.0):
    """the dealer from his own machine's sculpt, his visor on, a mystery card in his hand if the pose holds one"""
    from d_poses import POSES; POSES[pose]['face']=FACE[pose]; had=set(bpy.context.scene.objects)
    H_,he=build_dealer(dealer_root(),pose=pose,fine=False); only_for_him(studio_dome(strength=.85)); dealer_lights()
    if he and he.name.startswith('card'): e=link(bpy.data.objects.new('sign',None)); e.parent=he; e.scale=(1.56,)*3; e.location=(0,0,.0012); mystery_card(e,sign)
    for n,k_ in(('table',.42),('hair',.35),('dealer',.8)): l=bpy.data.objects[n]; l.data.energy*=k_; l.visible_glossy=False; l.data.color=(1,.78,.52)
    mine=[o for o in bpy.context.scene.objects if o not in had]
    from layer_dealer import flag; flag(mine); PARTS[:]=[H_,he,pose]                                            # as in his approved light: jacket, halo and brows stay out of the chrome
    linen([o for o in mine if o.name.split('.')[0] in('shirt','placket','shirtcuff')])
    v=next(o for o in bpy.context.scene.objects if o.name.split('.')[0]=='visor'); m=v.data.materials[0]; im=bpy.data.images.load(visor_meter()); t=m.node_tree; b=t.nodes['Principled BSDF']; tx=t.nodes.new('ShaderNodeTexImage'); tx.image=im; tx.extension='EXTEND'
    uv=v.data.uv_layers.active or v.data.uv_layers.new(); nu,nv=160,60
    for p in v.data.polygons:
        for li in p.loop_indices: q=v.data.loops[li].vertex_index; uv.data[li].uv=((q//nv)/(nu-1),(q%nv)/(nv-1))
    t.links.new(tx.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=2.2*strength
PARTS=[]
FACE=dict(offer='sly',pick='smirk')                                                    # sly is the closed smirk turned the other way, to suit the turned head
def linen(objs):
    """the overhead lamps burn out white cloth, so the shirt gets its own dimmed copies of them"""
    yes=bpy.data.collections.new('linen'); no=bpy.data.collections.new('not_linen')
    for o in objs: yes.objects.link(o); no.objects.link(o)
    for c in no.collection_objects: c.light_linking.link_state='EXCLUDE'
    for n,k in(('table',.24),('hair',.24),('dealer',.24),('face',.6)):
        l=bpy.data.objects[n]; c=l.copy(); c.data=l.data.copy(); c.data.energy*=k; bpy.context.scene.collection.objects.link(c); c.light_linking.receiver_collection=yes; l.light_linking.receiver_collection=no
def only_for_him(dome):
    """the painted studio answers only to rays that left Sterling, so the lacquer table still mirrors the real room"""
    t=dome.data.materials[0].node_tree; N=t.nodes.new; L=t.links.new; mx=next(n for n in t.nodes if n.type=='MIX_SHADER'); a=mx.inputs[0].links[0].from_socket
    g=N('ShaderNodeNewGeometry'); lp=N('ShaderNodeLightPath'); sc=N('ShaderNodeVectorMath'); sc.operation='SCALE'; L(g.outputs['Incoming'],sc.inputs[0]); L(lp.outputs['Ray Length'],sc.inputs['Scale']); ad=N('ShaderNodeVectorMath'); L(g.outputs['Position'],ad.inputs[0]); L(sc.outputs[0],ad.inputs[1])
    sp=N('ShaderNodeSeparateXYZ'); L(ad.outputs[0],sp.inputs[0]); last=a
    for sock,op,v in((sp.outputs[2],'GREATER_THAN',TOP+.022),):
        c=N('ShaderNodeMath'); c.operation=op; c.inputs[1].default_value=v; L(sock,c.inputs[0]); m=N('ShaderNodeMath'); m.operation='MULTIPLY'; L(last,m.inputs[0]); L(c.outputs[0],m.inputs[1]); last=m.outputs[0]
    ln=N('ShaderNodeVectorMath'); ln.operation='DISTANCE'; ln.inputs[1].default_value=(0,0,1.45); L(ad.outputs[0],ln.inputs[0]); c=N('ShaderNodeMath'); c.operation='LESS_THAN'; c.inputs[1].default_value=1.12; L(ln.outputs['Value'],c.inputs[0]); m=N('ShaderNodeMath'); m.operation='MULTIPLY'; L(last,m.inputs[0]); L(c.outputs[0],m.inputs[1]); L(m.outputs[0],mx.inputs[0]); return dome
def unseen_by_him(objs):
    """mirror rays that leave Sterling pass straight through the room to the painted studio. Otherwise the velvet rail draws red lines on his jaw and lips"""
    for m in {q for o in objs if o.type in('MESH','CURVE') for q in o.data.materials if q and q.use_nodes}:
        t=m.node_tree; out=next((n for n in t.nodes if n.type=='OUTPUT_MATERIAL' and n.is_active_output),None)
        if not out or not out.inputs[0].links: continue
        N=t.nodes.new; L=t.links.new; src=out.inputs[0].links[0].from_socket; g=N('ShaderNodeNewGeometry'); lp=N('ShaderNodeLightPath')
        def M_(op,a,b):
            n=N('ShaderNodeMath'); n.operation=op; L(a,n.inputs[0])
            if isinstance(b,(int,float)): n.inputs[1].default_value=b
            else: L(b,n.inputs[1])
            return n.outputs[0]
        sc=N('ShaderNodeVectorMath'); sc.operation='SCALE'; L(g.outputs['Incoming'],sc.inputs[0]); L(lp.outputs['Ray Length'],sc.inputs['Scale']); ad=N('ShaderNodeVectorMath'); L(g.outputs['Position'],ad.inputs[0]); L(sc.outputs[0],ad.inputs[1])      # where the ray set out from
        z=N('ShaderNodeSeparateXYZ'); L(ad.outputs[0],z.inputs[0]); ln=N('ShaderNodeVectorMath'); ln.operation='DISTANCE'; ln.inputs[1].default_value=(0,0,1.45); L(ad.outputs[0],ln.inputs[0])
        his=M_('MULTIPLY',M_('MULTIPLY',lp.outputs['Is Glossy Ray'],M_('GREATER_THAN',z.outputs[2],TOP+.022)),M_('LESS_THAN',ln.outputs['Value'],1.12))
        tr=N('ShaderNodeBsdfTransparent'); mx=N('ShaderNodeMixShader'); L(his,mx.inputs[0]); L(src,mx.inputs[1]); L(tr.outputs[0],mx.inputs[2]); L(mx.outputs[0],out.inputs[0])
    bpy.context.scene.cycles.transparent_max_bounces=32
def visor_meter():
    """LED meter: the sixteen beats of the riff, mirrored about a centre line, in champagne"""
    from PIL import Image,ImageDraw
    W,H=1600,480; im=Image.new('RGB',(W,H),(0,0,0)); d=ImageDraw.Draw(im); bars=[2,3,5,4,3,6,7,4,2,3,4,8,6,5,3,2]; x0=300; cw=(W-2*x0)/16
    for i,b in enumerate(bars):
        for j in range(b):
            for s_ in(-1,1): y=H/2+s_*(6+j*17+7); d.rounded_rectangle((x0+i*cw+11,y-5,x0+(i+1)*cw-11,y+5),3,fill=(255,196,112) if j<5 else (255,232,190))
    p=A+'renders/lobby_visor.png'; im.save(p); return p
def shot_wide():
    sterling('offer'); props()
    for x,y,n,m,sd in((.62,-.80,6,'enR',1),(.70,-.73,3,'enB',2),(-.93,.12,5,'enI',4)): stack(x,y,TOP,n,m,sd)
    bpy.data.objects['galaxy'].location=(11.6,0,-8.0); cx=-.90
    lens_box((cx,-2.05,1.45),math.radians(3),.97,-.47,2560/1440,1.8)
def lens_box(loc,yaw,top,bottom,aspect,f):
    """a level camera with lens shift, set by the slopes at the top and bottom of the frame, so tall things stand straight"""
    v=top-bottom; cm=camera(loc,(loc[0]-math.sin(yaw),loc[1]+math.cos(yaw),loc[2]),24,(0,-.15,1.8),f); d=cm.data; d.sensor_width=d.sensor_height=36
    if aspect>1: d.sensor_fit='HORIZONTAL'; d.lens=36/(v*aspect); d.shift_y=(top+bottom)/2/(v*aspect)
    else: d.sensor_fit='VERTICAL'; d.lens=36/v; d.shift_y=(top+bottom)/2/v
def shot_tall():
    sterling('pick'); bpy.data.objects['galaxy'].location=(-1.4,0,-7.9)
    lens_box((0,-1.90,1.32),0,1.20,-1.28,1290/2400,2.4)
if __name__=='__main__':
    sh,sc,sm,out=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; th=float(sys.argv[5]) if len(sys.argv)>5 else .03; W_,H_=SHOT[sh]
    s=room_scene(inlay=True,nstools=0); M['inlay'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=1.1; well_neon()
    room=[o for o in s.objects]; globals()['shot_'+sh](); assign(s); unseen_by_him(room+[o for o in s.objects if o not in room and o.type=='MESH' and any(q and q.name.startswith('en') for q in o.data.materials)])     # the chips on the table too
    for o in s.objects:
        n=o.name.split('.')[0]
        if n in('face','rimL','rimR','dome','visor'): o.lightgroup='face'
        ms=getattr(o.data,'materials',None)
        if ms and ms[0] and ms[0].name.startswith(('halo','visor')): o.lightgroup='face'
        if n in('griff','g1','g2'): o.location.z+=.0052; o.lightgroup='t'+o.lightgroup[-1]                     # table neon on its own dimmer
    import layer_dealer as LD,json; from bpy_extras.object_utils import world_to_camera_view as wcv                   # where his mouth and cheeks land, for r_lobby_teeth.py
    s.render.resolution_x,s.render.resolution_y=W_,H_; bpy.context.view_layer.update(); LD.PROJ[0]=lambda p:(lambda c:[c.x*W_,(1-c.y)*H_])(wcv(s,s.camera,Vector(p))); json.dump(LD.measure(*PARTS)['probe'],open(A+f'renders/lobby-{sh}.json','w'))
    s.render.filter_size=1.3; render_groups(A+'renders/'+out,round(W_*sc),round(H_*sc),sm,th,alpha=False)
