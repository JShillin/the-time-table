# d_squint.py renderdir out.png pose... : the teeth test. Shrinks each finished head to 90 and 45 px tall over the room and fails it if anything between moustache and chin comes within 10 % of his cheeks.
import sys,os,json; import numpy as np; from PIL import Image,ImageDraw
R,out=sys.argv[1:3]; poses=sys.argv[3:]; A=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','art',''); PL=os.environ.get('PLATES'); bad=0; W=Image.new('RGB',(len(poses)*230,530),(20,12,18))
def room(size,crop):
    if not PL or crop[2]<=640: return Image.new('RGBA',size,(58,16,40,255))
    g=Image.open(PL+'/galaxy.jpg').convert('RGBA').resize((3450,1437)).crop((285,0,3165,1437)).resize((2880,1440)); g.alpha_composite(Image.open(f"{PL}/room-{os.environ.get('MOOD','house')}.webp").convert('RGBA')); return g.crop(crop).resize(size,Image.LANCZOS)
for i,p in enumerate(poses):
    j=json.load(open(f'{R}/{p}.json')); c,q=j['crop'],j['probe']; im=Image.open(f'{A}sterling-{p}.webp').convert('RGBA'); b=room(im.size,c); b.alpha_composite(im); k=im.width/(c[2]-c[0]); f=lambda P:[((x-c[0])*k,(y-c[1])*k) for x,y in P]
    tall=np.hypot(*(np.subtract(q['top'],q['chin'])))*k; msg=[]
    for n,(h,y) in enumerate(((90,295),(45,445))):
        s=h/tall; sz=(round(b.width*s),round(b.height*s)); t=b.resize(sz,Image.LANCZOS).convert('RGB'); L=np.asarray(t).astype(float)@np.array((.2126,.7152,.0722)); S=6   # masks are drawn large, then counted where a pixel is at least 60 % inside
        def m(P): d=Image.new('L',(sz[0]*S,sz[1]*S),0); ImageDraw.Draw(d).polygon([(x*s*S,y_*s*S) for x,y_ in f(P)],fill=255); return np.asarray(d.resize(sz,Image.BOX))>=153
        mo=L[m(q['mouth'])]; ch=np.concatenate([L[m(P)] for P in q['cheeks']]); light=np.sort(ch)[len(ch)//2:].mean(); ok=mo.max()<=.9*light; bad+=not ok; msg.append(f"{h}px mouth max {mo.max():3.0f} mean {mo.mean():3.0f} / cheeks {light:3.0f} {'ok' if ok else 'FAIL'}")
        x,y0=f([q['chin']])[0]; W.paste(t.crop((round(x*s-h*.75),round(y0*s-h*1.25),round(x*s+h*.75),round(y0*s+h*.4))),(i*230+50,y-0))
    x,y0=f([q['chin']])[0]; w=tall*.62; W.paste(b.crop((round(x-w/2),round(y0-w*1.05),round(x+w/2),round(y0+w*.2))).resize((224,280),Image.LANCZOS).convert('RGB'),(i*230,5)); print(f'{p:7}','   '.join(msg))
W.save(out); sys.exit(bad>0)
