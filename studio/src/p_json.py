"""art/props.json: every number the game needs to place these files"""
import json,os,math
A=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../../art')+'/'
frames={f'frame-{k}':dict(size=[900,900],slice=150,width=dict(phone=34,tv=56),opening=dict(note='solid frame ends 97 px in from the edge, then a soft shadow falls on the panel and is gone by 132 px',px=97),radius=dict(outer=106,inner=17)) for k in('house','film','product','pop','off')}
keys={f'key-{k}{d}':dict(size=[900,300],slice=[110,110,110,110],width=26 if k=='main' else 20,fill=True,labelShift=0 if not d else .066) for k in('main','chrome','dark') for d in('','-down')}
json.dump(dict(
 note='Pixel numbers are in the file\'s own pixels unless a key says css. Every frame and key is a 9-slice: border-style:solid; border-width:<width>px; border-image:url(x.webp) <slice> fill / <width>px stretch. Leave out fill for frames.',
 cards=dict(strip=dict(files=['card-film','card-product','card-pop'],size=[1380,420],words=dict(x=40,y=40,w=815,h=300),sign=dict(cx=1146,cy=210,r=235)),
   tall=dict(files=['card-film-tall','card-product-tall','card-pop-tall'],size=[900,1260],words=dict(x=60,y=840,w=780,h=230),sign=dict(cx=450,cy=430,r=400)),back=dict(file='card-back-tall',size=[900,1260],note='reads the same upside down')),
 emblems=dict(files=['emblem-film','emblem-product','emblem-pop','emblem-house'],size=[900,900],css=[90,300]),
 chips=dict(files=[f'chip-{i}' for i in range(6)],size=[360,184],stack=dict(dy=24,per='360 px of width',ratio=round(24/360,5),note='draw from the bottom up, each chip 24 px higher; a pixel or two of random x makes it a real pile'),top=dict(cx=180,cy=79,rx=179,ry=77.5),elevation=25.6,face=dict(files=[f'chip-{i}-face' for i in range(6)],size=[320,320]),
   teams=[dict(i=i,enamel=e,suit=s) for i,(e,s) in enumerate(zip(['#FF9DB8','#8FDCF7','#F6D26B','#4CC9A0','#EFE3D6','#7C9DF2'],['heart','spade','bell','club','moon','bolt']))]),
 frames=frames,keys=keys,yearcard=dict(size=[900,360],slice=[90,90,90,90],width=16,fill=True),prize=dict(size=[1000,1000])),open(A+'props.json','w'),indent=1)
