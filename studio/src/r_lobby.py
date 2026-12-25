"""r_lobby.py wide|tall scale samples name [threshold] : key art, as light groups. r_lobby_mix.py finishes it.
wide: low at the table's shoulder, Sterling at right against the galaxy, the left side left quiet. tall: from the rail, up into the well."""
import sys
from layer_room import *
SHOT=dict(wide=(2560,1440),tall=(1290,2400))
def well_neon():
    for o in bpy.context.scene.objects:
        if o.name.split('.')[0]=='wr':
            k=int(o.data.materials[0].name.split('.')[0][1:]); f=.90**k; o.data.materials[0]=glow(f'wn{k}',[PER,PER,ABS][k%3],.85*f*(.7 if k%3==2 else 1),1.7*f*(.7 if k%3==2 else 1),5*f)
def props():
    M['enR']=mat('enR',(.75,.13,.20),.3,0,Coat_Weight=.6); M['enI']=mat('enI',(.18,.50,.72),.3,0,Coat_Weight=.6); M['enB']=mat('enB',(.80,.50,.08),.3,0,Coat_Weight=.6)
def shot_wide():
    root=dealer_root(); H_,he=build_dealer(root,visor_strength=0.55); c=link(bpy.data.objects.new('card',None)); c.parent=root; c.location=(-.335,-.375,.60); c.rotation_euler=(math.radians(84),math.radians(9),math.radians(-14)); mystery_card(c,'film')
    props(); 
    for x,y,n,m,sd in((.62,-.80,6,'enR',1),(.70,-.73,3,'enB',2),(-.93,.12,5,'enI',4)): stack(x,y,TOP,n,m,sd)
    coupe((-.80,-.62,TOP)); g=bpy.data.objects['galaxy']; g.location=(4.2,0,.6)
    camera((-1.72,-3.10,1.16),(-.86,0,1.86),25,(0,-.15,1.8),2.8)
    k=area('face',(-1.7,-2.3,2.7),(0,-.1,1.75),.9,30,(1,.83,.64),spread=.8); r=area('rimw',(1.5,1.1,2.5),(0,0,1.7),.5,46,(1,.62,.34),spread=1.0); r2=area('rimt',(-1.3,1.3,2.1),(0,0,1.7),.4,24,(.35,.85,1.0),spread=1.0); set_group([k,r,r2],'face')
def shot_tall():
    root=dealer_root(); H_,he=build_dealer(root,visor_strength=0.55); c=link(bpy.data.objects.new('card',None)); c.parent=root; c.location=(-.335,-.375,.60); c.rotation_euler=(math.radians(84),math.radians(9),math.radians(-14)); mystery_card(c,'film')
    g=bpy.data.objects['galaxy']; g.location=(-3.5,0,2.4); s=bpy.context.scene
    cm=camera((0,-2.02,1.30),(0,0,1.30),24,(0,-.15,1.8),3.2); cm.data.sensor_fit='VERTICAL'; cm.data.sensor_height=36; cm.data.lens=36/2.62; cm.data.shift_y=.0
    cm.data.shift_y=-(1.31-1.36)*-1/2.62 if False else (1.36-1.31)/2.62
    k=area('face',(-1.2,-2.2,2.5),(0,-.1,1.75),.8,22,(1,.83,.64),spread=.8); r=area('rimw',(1.3,1.0,2.5),(0,0,1.7),.5,34,(1,.62,.34),spread=1.0); r2=area('rimt',(-1.3,1.0,2.3),(0,0,1.7),.4,24,(.35,.85,1.0),spread=1.0); set_group([k,r,r2],'face')
if __name__=='__main__':
    sh,sc,sm,out=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; th=float(sys.argv[5]) if len(sys.argv)>5 else .03; W_,H_=SHOT[sh]
    s=room_scene(inlay=True,nstools=0); M['inlay'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.35; well_neon()
    globals()['shot_'+sh](); assign(s)
    for o in s.objects:
        n=o.name.split('.')[0]
        if n in('face','rimw','rimt'): o.lightgroup='face'
        ms=getattr(o.data,'materials',None)
        if ms and ms[0] and ms[0].name.startswith('visor'): o.lightgroup='face'
        if n in('griff','g1','g2') : o.lightgroup='t'+o.lightgroup[-1]                     # table neon on its own dimmer
    s.render.filter_size=1.3; render_groups(A+'renders/'+out,round(W_*sc),round(H_*sc),sm,th,alpha=False)
