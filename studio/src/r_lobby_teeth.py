"""r_lobby_teeth.py image wide|tall ... : d_squint.py's teeth test in the lobby's framing. At 90 and 45 px head height nothing round the mouth may come within 10 % of his cheeks."""
import sys,json,os; import numpy as np; from PIL import Image,ImageDraw
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','renders',''); bad=0
for p,sh in zip(sys.argv[1::2],sys.argv[2::2]):
    q=json.load(open(R+f'lobby-{sh}.json')); im=Image.open(p).convert('RGB'); k=im.width/dict(wide=2560,tall=1290)[sh]; tall=np.hypot(*np.subtract(q['top'],q['chin']))*k
    for h in(90,45):
        s=h/tall; sz=(round(im.width*s),round(im.height*s)); L=np.asarray(im.resize(sz,Image.LANCZOS)).astype(float)@np.array((.2126,.7152,.0722)); S=6
        def m(P): d=Image.new('L',(sz[0]*S,sz[1]*S),0); ImageDraw.Draw(d).polygon([(x*k*s*S,y*k*s*S) for x,y in P],fill=255); return np.asarray(d.resize(sz,Image.BOX))>=153
        mo=L[m(q['mouth'])]; ch=np.concatenate([L[m(P)] for P in q['cheeks']]); light=np.sort(ch)[len(ch)//2:].mean(); ok=mo.max()<=.9*light; bad+=not ok; print(f"{sh} {h}px mouth max {mo.max():.0f} mean {mo.mean():.0f} / cheeks {light:.0f} {'ok' if ok else 'FAIL'}")
sys.exit(bad>0)
