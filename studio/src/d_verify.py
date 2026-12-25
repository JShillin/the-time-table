# d_verify.py : checks the files in art/ the way the game will use them. Prints one line per pose and exits 1 on any failure
import sys,os,json; import numpy as np; from PIL import Image,ImageDraw
A=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','art',''); J=json.load(open(A+'sterling.json')); WANT=['idle','pick','offer','clip','think','reveal','win','burn','face']; bad=0; foot=None
def mask(poly,sz,k,o): m=Image.new('L',sz,0); ImageDraw.Draw(m).polygon([((x-o[0])*k,(y-o[1])*k) for x,y in poly],fill=255); return np.asarray(m)>0
for n in WANT:
    e=[]; f=A+f'sterling-{n}.webp'
    if n not in J or not os.path.exists(f): print(n,'MISSING'); bad+=1; continue
    im=Image.open(f); a=np.asarray(im.convert('RGBA')).astype(float); al=a[...,3]; L=a[...,:3]@np.array((.3,.59,.11)); d=J[n]; x0,y0,x1,y1=d['crop']; k=im.width/(x1-x0); o=(x0,y0); kb=os.path.getsize(f)/1024
    if im.mode!='RGBA': e.append('no alpha')
    if kb>230: e.append('over budget')
    if n!='face' and im.size!=(2000,1920): e.append(f'size {im.size}')
    if n=='face' and im.size!=(640,640): e.append(f'size {im.size}')
    edge=[al[0].max(),al[:,0].max(),al[:,-1].max()]+([] if n=='face' else [al[-1].max()])
    if max(edge)>8: e.append(f'touches the crop edge {edge}')
    v=mask(d['visor']['outline'],im.size,k,o); q=mask(d['visor']['quad'],im.size,k,o); glass=L[v&q]
    if (q&~v).sum()>q.sum()*.22: e.append('quad leaves the glass')
    if al[v].min()<250: e.append('visor not solid')
    if glass.mean()>34: e.append('visor too light')
    ticks=[al[min(im.height-1,int((y-y0)*k)),min(im.width-1,int((x-x0)*k))] for x,y in d['halo']['ticks']]
    if min(ticks)<200: e.append('halo tick off the ring')
    if 'card' in d:
        c=np.array(d['card']); m=c.mean(0); inn=mask((m+(c-m)*.80).tolist(),im.size,k,o); cl=L[inn]
        if al[inn].min()<250 or cl.mean()>45: e.append(f'card face not clean {cl.mean():.0f}')
        if any(al[int((y-y0)*k),int((x-x0)*k)]<200 for x,y in (m+(c-m)*.92)): e.append('card corners off')
    elif n in('offer','reveal'): e.append('no card')
    if n!='face':        # he must stand in the same spot in every pose
        row=(al>245)[int(im.height*.895)]; c=im.width//2; l=c-np.argmax(~row[c::-1]); r=c+np.argmax(~row[c:]); foot=foot or (l,r)
        if max(abs(l-foot[0]),abs(r-foot[1]))>14: e.append(f'waist moved {l,r} vs {foot}')
    print(f'{n:7}{im.width}x{im.height} {kb:4.0f} KB  visor {glass.mean():4.1f}  ', 'ok' if not e else 'FAIL: '+'; '.join(e)); bad+=bool(e)
sys.exit(bool(bad))
