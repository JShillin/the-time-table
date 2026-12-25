"""r_comp.py room ring dealer(0/1) angle out : put the layers together the way the game does, to judge them at size."""
import sys, json, os; from r_mix import *
def pick(n):
    for p in (R+n+'.png',ART+n+'.webp',ART+n+'.jpg'):
        if os.path.exists(p): return Image.open(p)
def homography(src,dst):
    A=[];b=[]
    for (x,y),(u,v) in zip(src,dst): A+=[[x,y,1,0,0,0,-u*x,-u*y],[0,0,0,x,y,1,-v*x,-v*y]]; b+=[u,v]
    return np.linalg.solve(np.array(A,float),np.array(b,float))
def lay_ring(ring,angle,size=(2880,1440)):
    st=json.load(open(ART+'stage.json')); n=ring.width; r=ring.convert('RGBA').rotate(angle,Image.BICUBIC); q=st['table']['corners']; ss=1
    h=homography(q,[(0,0),(n,0),(n,n),(0,n)]); p=Image.new('RGBA',(n,n)); a=np.asarray(r).astype(np.float32)/255; a[...,:3]*=a[...,3:]
    big=Image.fromarray((a*255+.5).astype(np.uint8)).transform((size[0],size[1]),Image.PERSPECTIVE,tuple(h),Image.BICUBIC); return np.asarray(big).astype(np.float32)/255
def comp(room,ring=None,dealer=True,angle=0,galaxy='galaxy'):
    W,H=2880,1440; g=pick(galaxy).convert('RGB'); s=max(W/g.width,H*1.04/g.height); g=g.resize((round(g.width*s),round(g.height*s)),Image.LANCZOS); x=(g.width-W)//2; y=int((g.height-H)*.30); c=np.asarray(g.crop((x,y,x+W,y+H))).astype(np.float32)/255
    rm=pick(room).convert('RGBA').resize((W,H),Image.LANCZOS); f=np.asarray(rm).astype(np.float32)/255; c=c*(1-f[...,3:])+f[...,:3]*f[...,3:]
    if ring: p=lay_ring(pick(ring),angle); c=c*(1-p[...,3:])+p[...,:3]
    im=pil(c)
    if dealer:
        D_=R+'dl/' if os.path.exists(R+'dl/sterling-idle.webp') else ART; d=Image.open(D_+'sterling-idle.webp').convert('RGBA'); j=json.load(open(D_+'sterling.json'))['idle']['crop']; d=d.resize((j[2]-j[0],j[3]-j[1]),Image.LANCZOS); im.paste(d,(j[0],j[1]),d)
    return im
def sizes(im,out):
    """a TV frame, and a phone whose stage is a 390 x 400 crop of the middle, shown at 2x"""
    tv=im.crop((160,0,2720,1440)).resize((1920,1080),Image.LANCZOS); tv.save(R+out+'_tv.png')
    ph=im.crop((738,0,2142,1440)).resize((780,800),Image.LANCZOS); ph.save(R+out+'_phone.png')
if __name__=='__main__':
    room,ring,dl,ang,out=sys.argv[1:6]; im=comp(room,None if ring=='-' else ring,dl=='1',float(ang)); sizes(im,out)
