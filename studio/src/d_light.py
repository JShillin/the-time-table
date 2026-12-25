"""Sterling's own light. A painted studio that only his polished parts can see (airbrushed chrome: bright sky, black horizon, warm floor), and rims that peel him off the room."""
from lib import *
def dealer_materials():
    M['face']=mat('face',(.94,.92,.93),.085,1); M['hair']=mat('hair',(.70,.66,.70),.055,1); M['hand']=mat('hand',(.96,.94,.96),.20,.95)
    M['ink']=mat('ink',(.006,.003,.006),.16,0,Coat_Weight=.35,Coat_Roughness=.05,Specular_IOR_Level=.35); M['mouth']=mat('mouth',(.010,.002,.005),.6,0,Specular_IOR_Level=.1)
    M['tooth']=mat('tooth',(.86,.80,.72),.22,0,Coat_Weight=.5,Emission_Color=(1,.92,.82),Emission_Strength=.10)
    M['absatin']=mat('absatin',(.17,.30,.004),.36,0,Sheen_Weight=.35,Sheen_Roughness=.35,Sheen_Tint=(.8,1,.3))
    M['velvetjacket']=wear(mat('velvetj',(.052,.004,.038),.9,0,Sheen_Weight=.42,Sheen_Roughness=.26,Sheen_Tint=(1,.25,.52)),.75,1,30,.4,1600)
    M['visor']=mat('visor',(.004,.002,.004),.045,0,Coat_Weight=.6,Coat_Roughness=.015,Specular_IOR_Level=.35)
    M['cardface']=mat('cardface',(.010,.004,.010),.10,0,Specular_IOR_Level=.4)
    M['halo']=emit('halo',CHA,2.6)
def studio_dome(centre=(0,0,1.55),r=2.1,strength=1.0):
    w,h=1024,512; az=(np.arange(w)+.5)/w*2*pi-pi; el=(np.arange(h)+.5)/h*pi-pi/2; az,el=np.meshgrid(az,el); s=np.sin(el); G=lambda x,k:np.exp(-(x/k)**2)
    lerp=lambda x,p,c:np.stack([np.interp(x,p,[q[i] for q in c]) for i in range(3)],-1)
    # az 0 = straight out in front of him (the viewer), + = viewer's right
    sky=lerp(s,[-1,-.70,-.36,-.215,-.185,-.05,.18,.42,.62,.80,1],[(.05,.018,.030),(.11,.040,.036),(.34,.15,.085),(.034,.010,.020),(.95,.74,.60),(.62,.54,.56),(.78,.72,.74),(1.5,1.38,1.28),(.60,.46,.50),(.09,.045,.08),(.02,.01,.02)])
    side=.24+.95*G(az+.62,.75)+.42*G(az-.95,.42)                              # key from the viewer's left, a gap that shapes the nose, a softer fill
    img=sky*side[...,None]
    def strip(a,wd,c,lo=-.35,hi=.75): 
        d=np.minimum(np.abs(az-a),2*pi-np.abs(az-a)); m=(1/(1+np.exp((d-wd)/.025)))*(1/(1+np.exp((lo-s)/.03)))*(1/(1+np.exp((s-hi)/.05))); img[:]=img*(1-m[...,None])+m[...,None]*np.array(c)
    strip(-2.05,.20,(2.6,.62,.16)); strip(2.10,.17,(1.5,1.75,1.65)); strip(-1.42,.09,(.02,.008,.02)); strip(1.52,.12,(.02,.008,.02))
    alpha=.62+.38*np.clip((s+.50)/.14,0,1); alpha*=np.where(np.abs(az)>2.6,.85,1)
    px=np.concatenate([img*strength,alpha[...,None]],-1).astype(np.float32); im=bpy.data.images.new('studio',w,h,alpha=True,float_buffer=True); im.pixels.foreach_set(px.ravel()); im.pack()
    m=bpy.data.materials.new('studio'); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); N=t.nodes.new; L=t.links.new; tx=N('ShaderNodeTexImage'); tx.image=im; tx.image.colorspace_settings.name='Linear Rec.709'; tx.extension='EXTEND'; e=N('ShaderNodeEmission'); tr=N('ShaderNodeBsdfTransparent'); mx=N('ShaderNodeMixShader'); o=N('ShaderNodeOutputMaterial')
    L(tx.outputs[0],e.inputs[0]); L(tx.outputs[1],mx.inputs[0]); L(tr.outputs[0],mx.inputs[1]); L(e.outputs[0],mx.inputs[2]); L(mx.outputs[0],o.inputs[0]); m.cycles.emission_sampling='NONE'
    a=np.linspace(-pi,pi,97)[:,None]*np.ones((1,49)); b=np.ones((97,1))*np.linspace(-pi/2,pi/2,49)[None]; P=np.stack([r*np.cos(b)*np.sin(a),-r*np.cos(b)*np.cos(a),r*np.sin(b)],-1)
    d=grid('dome',P,m,uv=True); d.location=centre
    d.visible_camera=d.visible_diffuse=d.visible_shadow=d.visible_transmission=d.visible_volume_scatter=False; return d
def dealer_lights():
    area('face',(-1.0,-2.5,2.5),(0,0,1.55),.9,9,(1,.88,.76),spread=.7).visible_glossy=False
    area('rimL',(-1.7,1.3,2.3),(0,0,1.45),.7,85,(1,.42,.16),spread=.9).visible_glossy=False
    area('rimR',(1.7,1.2,2.4),(0,0,1.45),.7,85,(.80,.92,1.0),spread=.9).visible_glossy=False
