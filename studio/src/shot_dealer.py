import sys; from dealer import *
mode=sys.argv[1] if len(sys.argv)>1 else 'draft'
s=reset(); materials()
root=link(bpy.data.objects.new('root',None))
H,he=build_dealer(root)
from table import *
c=link(bpy.data.objects.new('card',None)); 
bpy.context.view_layer.update()
c.location=(-.335,-.375,.60); c.rotation_euler=(math.radians(84),math.radians(9),math.radians(-14)); mystery_card(c,'film')
backdrop(s); chromeworld()
camera((.10,-2.35,.66),(-.02,0,.50),70,(0,-.1,.75),2.2) if mode!='face' else camera((.12,-2.3,.86),(0,0,.80),230,(0,-.1,.8),8)
w,h=(480,600) if mode!='final' else (1500,1875)
render(A+f'renders/dealer_{mode}.png',w,h,24 if mode!='final' else 110)
