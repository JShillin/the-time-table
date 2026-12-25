# d_check.py out pose... : each pose in place over galaxy, room and ring, at TV size, at phone size, and with the json drawn on it
import sys,json,os; from PIL import Image,ImageDraw
A=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','art',''); J=json.load(open(A+'sterling.json')); out=sys.argv[1]; K=1920
g=Image.open(A+'galaxy.jpg').convert('RGB').resize((2300,958)).crop((190,0,2110,960)).convert('RGBA'); r=Image.open(A+'room-house.webp').convert('RGBA').resize((1920,960),Image.LANCZOS); g.alpha_composite(r); rows=[]
for n in sys.argv[2:]:
    x0,y0,x1,y1=J[n]['crop']; k=K/2880; s=Image.open(A+f'sterling-{n}.webp').convert('RGBA'); f=g.copy(); f.alpha_composite(s.resize((round((x1-x0)*k),round((y1-y0)*k)),Image.LANCZOS),(round(x0*k),round(y0*k))); tv=f.crop((420,60,1500,860)); ph=f.crop((720,140,1200,800)).resize((195,268),Image.LANCZOS)
    m=f.copy(); d=ImageDraw.Draw(m,'RGBA'); P=lambda q:[(a*k,b*k) for a,b in q]
    d.polygon(P(J[n]['visor']['outline']),outline=(0,255,255)); d.polygon(P(J[n]['visor']['quad']),fill=(0,255,120,90)); h=J[n]['halo']; [d.ellipse([a*k-3,b*k-3,a*k+3,b*k+3],fill=(255,0,255) if i else (255,255,0)) for i,(a,b) in enumerate(h['ticks'])]
    import math; e=[(h['centre'][0]+h['radii'][0]*math.cos(t/30)*math.cos(math.radians(h['angle']))-h['radii'][1]*math.sin(t/30)*math.sin(math.radians(h['angle'])),h['centre'][1]+h['radii'][0]*math.cos(t/30)*math.sin(math.radians(h['angle']))+h['radii'][1]*math.sin(t/30)*math.cos(math.radians(h['angle']))) for t in range(0,190)]; d.line(P(e),fill=(255,0,0))
    if 'card' in J[n]: d.polygon(P(J[n]['card']),outline=(0,255,0),fill=(0,255,0,50))
    c=Image.new('RGB',(1080+660,800),(0,0,0)); c.paste(tv.convert('RGB'),(0,0)); c.paste(m.crop((600,130,1320,800)).resize((455,423)).convert('RGB'),(1090,370)); c.paste(ph.convert('RGB'),(1090,40)); c.paste(ph.resize((98,134),Image.LANCZOS).convert('RGB'),(1300,40)); rows.append(c)
W=Image.new('RGB',(1740,800*len(rows))); [W.paste(c,(0,800*i)) for i,c in enumerate(rows)]; W.save(out)
