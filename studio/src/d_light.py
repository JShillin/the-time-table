"""Sterling's own light. A painted studio that only his polished parts can see (airbrushed chrome: bright sky, black horizon, warm floor), and rims that peel him off the room."""
from lib import *
def dealer_materials():
    M['face']=mat('face',(.94,.92,.93),.085,1); lipstick(M['face']); M['hair']=mat('hair',(.70,.66,.70),.055,1); M['hand']=mat('hand',(.96,.94,.96),.20,.95)
    M['ink']=mat('ink',(.006,.003,.006),.16,0,Coat_Weight=.35,Coat_Roughness=.05,Specular_IOR_Level=.35); M['mouth']=mat('mouth',(.010,.002,.005),.6,0,Specular_IOR_Level=.1)
    M['tie']=mat('tie',(.50,.27,.095),.27,.75,Sheen_Weight=.15,Sheen_Roughness=.3,Sheen_Tint=(1,.85,.6))                      # champagne satin
    M['velvetjacket']=wear(mat('velvetj',(.017,.0022,.0115),.9,0,Sheen_Weight=.34,Sheen_Roughness=.24,Sheen_Tint=(.62,.14,.30)),.75,1,30,.4,1600)
    M['visor']=mat('visor',(.004,.002,.004),.045,0,Coat_Weight=.6,Coat_Roughness=.015,Specular_IOR_Level=.35)
    M['cardface']=mat('cardface',(.010,.004,.010),.10,0,Specular_IOR_Level=.4)
    M['halo']=emit('halo',CHA,2.6)
LIPS=((2,(.235,.232,.236),.27),(0,(.185,.182,.187),.34),(1,(.008,.007,.008),.6))      # shade, lips, the line between, each with its roughness: neutral satin chrome, the owner's choice. Ask before changing the tint
def lipstick(m):
    """the head's paint layer (see sculpt_head): shade round the mouth, neutral satin chrome lips, a black line between them. Polished chrome lips were pale enough to pass for teeth on a phone"""
    t=m.node_tree; b=t.nodes['Principled BSDF']; a=t.nodes.new('ShaderNodeAttribute'); a.attribute_name='paint'; w=t.nodes.new('ShaderNodeSeparateXYZ'); t.links.new(a.outputs['Vector'],w.inputs[0]); col=None; ro=None
    for k,c,q in LIPS:
        x=t.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; x.inputs[6].default_value=b.inputs['Base Color'].default_value; x.inputs[7].default_value=(*c,1); y=t.nodes.new('ShaderNodeMix'); y.inputs[2].default_value=b.inputs['Roughness'].default_value; y.inputs[3].default_value=q
        for n in(x,y): t.links.new(w.outputs[k],n.inputs[0])
        if col: t.links.new(col,x.inputs[6]); t.links.new(ro,y.inputs[2])
        col,ro=x.outputs[2],y.outputs[0]
    t.links.new(col,b.inputs['Base Color']); t.links.new(ro,b.inputs['Roughness'])
def studio_dome(centre=(0,0,1.55),r=2.1,strength=.86):
    w,h=1024,512; az=(np.arange(w)+.5)/w*2*pi-pi; el=(np.arange(h)+.5)/h*pi-pi/2; az,el=np.meshgrid(az,el); s=np.sin(el); G=lambda x,k:np.exp(-(x/k)**2)
    lerp=lambda x,p,c:np.stack([np.interp(x,p,[q[i] for q in c]) for i in range(3)],-1)
    # az 0 = straight out in front of him (the viewer), + = viewer's right
    sky=lerp(s,[-1,-.70,-.36,-.215,-.185,-.05,.18,.42,.62,.80,1],[(.05,.018,.020),(.30,.225,.190),(.60,.490,.425),(.30,.215,.180),(.64,.505,.405),(.60,.47,.40),(.74,.62,.54),(1.38,1.14,.92),(.55,.36,.30),(.10,.045,.055),(.02,.01,.015)])
    side=.24+.95*G(az+.62,.75)+.42*G(az-.95,.42)                              # key from the viewer's left, a gap that shapes the nose, a softer fill
    img=sky*side[...,None]
    def strip(a,wd,c,lo=-.35,hi=.75): 
        d=np.minimum(np.abs(az-a),2*pi-np.abs(az-a)); m=(1/(1+np.exp((d-wd)/.025)))*(1/(1+np.exp((lo-s)/.03)))*(1/(1+np.exp((s-hi)/.05))); img[:]=img*(1-m[...,None])+m[...,None]*np.array(c)
    strip(-2.05,.20,(2.6,.62,.16)); strip(2.10,.17,(1.9,1.45,.95)); strip(-1.42,.09,(.02,.008,.02)); strip(1.52,.12,(.02,.008,.02))
    alpha=.965+.035*np.clip((s+.50)/.14,0,1); alpha*=np.where(np.abs(az)>2.6,.85,1)
    px=np.concatenate([img*strength,alpha[...,None]],-1).astype(np.float32); im=bpy.data.images.new('studio',w,h,alpha=True,float_buffer=True); im.pixels.foreach_set(px.ravel()); im.pack()
    m=bpy.data.materials.new('studio'); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); N=t.nodes.new; L=t.links.new; tx=N('ShaderNodeTexImage'); tx.image=im; tx.image.colorspace_settings.name='Linear Rec.709'; tx.extension='EXTEND'; e=N('ShaderNodeEmission'); tr=N('ShaderNodeBsdfTransparent'); mx=N('ShaderNodeMixShader'); o=N('ShaderNodeOutputMaterial')
    L(tx.outputs[0],e.inputs[0]); L(tx.outputs[1],mx.inputs[0]); L(tr.outputs[0],mx.inputs[1]); L(e.outputs[0],mx.inputs[2]); L(mx.outputs[0],o.inputs[0]); m.cycles.emission_sampling='NONE'
    a=np.linspace(-pi,pi,97)[:,None]*np.ones((1,49)); b=np.ones((97,1))*np.linspace(-pi/2,pi/2,49)[None]; P=np.stack([r*np.cos(b)*np.sin(a),-r*np.cos(b)*np.cos(a),r*np.sin(b)],-1)
    d=grid('dome',P,m,uv=True); d.location=centre
    d.visible_camera=d.visible_diffuse=d.visible_shadow=d.visible_transmission=d.visible_volume_scatter=False; return d
def dealer_lights():
    area('face',(-1.0,-2.5,2.5),(0,0,1.55),.9,8,(1,.80,.60),spread=.7).visible_glossy=False
    area('rimL',(-1.7,1.3,2.3),(0,0,1.45),.7,105,(1,.46,.18),spread=.9).visible_glossy=False
    area('rimR',(1.7,1.2,2.4),(0,0,1.45),.7,105,(1,.70,.38),spread=.9).visible_glossy=False
