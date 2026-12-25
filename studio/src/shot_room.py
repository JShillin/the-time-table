import sys; from room import *
shot,q=sys.argv[1],sys.argv[2]; s=reset(); materials(); build_room(nstools=6 if shot!='table' else 3); build_table(); lights(); dress(); chromeworld(.35)
root=link(bpy.data.objects.new('root',None)); root.location=(0,.06,TOP-.02); root.scale=(1.16,)*3; 
H,he=build_dealer(root); c=link(bpy.data.objects.new('card',None)); c.parent=root; c.location=(-.335,-.375,.60); c.rotation_euler=(math.radians(84),math.radians(9),math.radians(-14)); mystery_card(c,'film')
f=q=='final'; s.cycles.adaptive_threshold=.04
if shot=='key':
    # the seat nobody has left: lacquer ledge, a drink, a card not yet played
    box('ledge',(2.9,.9,.06),(1.92,-5.1,1.15),'lacquer',.02); tube('le',[(.47,-5.54,1.15),(.47,-4.66,1.15),(3.3,-4.66,1.15)],.012,'brass'); coupe((.80,-5.12,1.18),s=1.35); stack(.60,-5.05,1.18,6,'persatin',1); stack(.565,-5.17,1.18,2,'absatin',3)
    camera((-.36,-6.75,1.58),(.02,0,1.84),26.5,(0,-.2,1.5),1.8)
    area('ldg',(1.6,-4.2,2.3),(.7,-5.1,1.2),.4,7,(1,.75,.5),spread=.8); s.view_settings.exposure=.35
    render(A+f'renders/key_{q}.png',*((1800,900) if f else (900,450)),46 if f else 20)
if shot=='table':
    camera((-.42,-2.15,3.45),(-.02,-.06,.84),29.5,(0,-.6,.8),4); render(A+f'renders/table_{q}.png',*((1440,1100) if f else (680,520)),44 if f else 20)
if shot=='dealer':
    area('pk',(-1.5,-2.6,2.9),(0,0,1.5),1.4,15,(1,.84,.66),1.6); area('pr',(1.5,-1.2,1.7),(0,0,1.5),.25,9,(1,.8,.6),1.8); area('pl',(-1.6,-.6,1.6),(0,0,1.5),.3,9,PER,1.8)
    camera((-.34,-2.66,1.46),(-.03,0,1.555),66,(0,-.17,1.72),2.2); render(A+f'renders/portrait_{q}.png',*((1240,1488) if f else (500,600)),46 if f else 24)
if shot=='ceiling':
    camera((-.9,-2.9,1.0),(.25,.9,4.2),19,(0,0,2.0),8); render(A+f'renders/ceiling_{q}.png',*((900,900) if f else (480,480)),40 if f else 20)
