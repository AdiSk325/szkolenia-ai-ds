"""Dwa realistyczne kadry do slajdu o pomieszanych kubełkach (kick-off v7):
kartka zamówienia i tort z błędnym napisem. Raymarching w numpy, bez zdjęć stockowych.
Użycie: python kartka-render.py kartka|tort W H wyjscie.jpg katalog_fontow"""
import numpy as np, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
SC, W, H, OUT, FD = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], sys.argv[5]
def norm(v): return v/np.linalg.norm(v,axis=-1,keepdims=True)
def rcyl(p,r,y0,y1,rr):
    c=(y0+y1)/2; h=(y1-y0)/2
    qx=np.hypot(p[:,0],p[:,2])-r+rr; qy=np.abs(p[:,1]-c)-h+rr
    return np.minimum(np.maximum(qx,qy),0)+np.hypot(np.maximum(qx,0),np.maximum(qy,0))-rr
def rbox(p,c,b,rr):
    q=np.abs(p-c)-(np.array(b)-rr)
    return np.linalg.norm(np.maximum(q,0),axis=1)+np.minimum(q.max(1),0)-rr
def beads(p,R,yb,b,N):
    a=np.arctan2(p[:,2],p[:,0]); s=2*np.pi/N; a2=np.mod(a,s)-s/2; rho=np.hypot(p[:,0],p[:,2])
    return np.sqrt((rho*np.cos(a2)-R)**2+(p[:,1]-yb)**2+(rho*np.sin(a2))**2)-b
def capsule(p,a,b,r):
    pa=p-a; ba=b-a; h=np.clip((pa@ba)/(ba@ba),0,1)
    return np.linalg.norm(pa-h[:,None]*ba,axis=1)-r
F=lambda n,s: ImageFont.truetype(f"{FD}/{n}.ttf", s)

def tekstura(rozm, linie, tlo):
    im=Image.new('RGBA',(rozm,rozm),tlo); d=ImageDraw.Draw(im)
    for (txt,font,y,kol) in linie:
        w=d.textlength(txt,font=font); d.text(((rozm-w)/2,y),txt,font=font,fill=kol,stroke_width=3,stroke_fill=kol)
    return np.asarray(im).astype(np.float32)/255

if SC=='tort':
    TOP=1.05; R=1.75
    tex=tekstura(1200,[("Gratulujemy!",F('DancingScript',120),250,(92,52,30,255)),
                       ("Jan",F('DancingScript',190),400,(92,52,30,255)),
                       ("7 lat bez alkoholu",F('DancingScript',112),640,(92,52,30,255))],(0,0,0,0))
    def sdf(p,mat=False):
        noise=0.005*np.sin(5*p[:,0]+2*np.sin(3*p[:,2]))*np.sin(6*p[:,1]+1)*np.sin(4*p[:,2]+2)
        cake=rcyl(p,R,0.10,TOP,0.08)+noise
        bd=np.minimum(beads(p,R+0.01,0.17,0.08,72),beads(p,R-0.1,TOP+0.01,0.06,70))
        plate=rcyl(p,2.25,0,0.10,0.04)
        ds=[p[:,1],plate,cake,bd]
        d=np.minimum.reduce(ds)
        return (d,np.argmin(np.stack(ds),0)) if mat else d
    def albedo(p,m):
        a=np.array([[0.10,0.13,0.20],[0.80,0.81,0.83],[0.93,0.87,0.78],[0.96,0.92,0.85]])[m]
        top=(m==2)&(p[:,1]>TOP-0.02)
        u=((p[:,0]/1.5)*0.5+0.5)*1199; v=((p[:,2]/1.5)*0.5+0.5)*1199
        ok=top&(u>=0)&(u<1199)&(v>=0)&(v<1199)
        t=tex[np.clip(v,0,1199).astype(int),np.clip(u,0,1199).astype(int)]
        al=t[:,3:4]*ok[:,None]; a=a*(1-al)+t[:,:3]*al
        return a, al[:,0]
    cam=np.array([0.0,5.6,5.0]); tgt=np.array([0.0,0.55,0.15]); fov=0.62; L=norm(np.array([-0.5,0.9,0.35]))
    candle=None
else:
    tex=tekstura(1400,[("ZAMÓWIENIE",F('Inter',70) if False else ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',64),140,(70,78,96,255)),
                       ("tort, 2 piętra",F('Caveat',120),330,(26,48,120,255)),
                       ("Jan lat 7 bez alkoholu",F('Caveat',128),520,(26,48,120,255)),
                       ("sobota",F('Caveat',104),720,(26,48,120,255))],(0,0,0,0))
    CW,CD,CH=1.6,1.15,0.012
    def sdf(p,mat=False):
        card=rbox(p,np.array([0,CH,0]),[CW,CH,CD],0.008)
        pen=capsule(p,np.array([1.25,0.07,1.45]),np.array([2.6,0.07,0.55]),0.06)
        ds=[p[:,1],card,pen]
        d=np.minimum.reduce(ds)
        return (d,np.argmin(np.stack(ds),0)) if mat else d
    def albedo(p,m):
        a=np.array([[0.15,0.105,0.075],[0.93,0.91,0.86],[0.12,0.18,0.35]])[m]
        # słoje blatu
        g=0.5+0.5*np.sin(p[:,0]*9+np.sin(p[:,2]*3)*2.5)
        a=np.where((m==0)[:,None],a*(0.9+0.15*g[:,None]),a)
        # linie kartki
        on=(m==1)&(p[:,1]>CH)
        gr=0.97+0.03*np.sin(p[:,0]*310+np.sin(p[:,2]*170)*2)*np.sin(p[:,2]*290)
        a=np.where((m==1)[:,None],a*gr[:,None],a)
        ln=(np.abs(np.mod(p[:,2]*1400/(2*CD),85)-40)<1.2)&(p[:,2]>-CD*0.55)
        a=np.where((on&ln)[:,None],a*np.array([0.80,0.86,0.95]),a)
        u=((p[:,0]/(2*CW))+0.5)*1399; v=((p[:,2]/(2*CD))+0.5)*1399
        t=tex[np.clip(v,0,1399).astype(int),np.clip(u,0,1399).astype(int)]
        al=t[:,3:4]*on[:,None]; a=a*(1-al)+t[:,:3]*al
        return a, al[:,0]
    cam=np.array([0.0,4.9,3.9]); tgt=np.array([0.15,0.0,0.15]); fov=0.62; L=norm(np.array([-0.45,0.9,-0.25]))

f=norm(tgt-cam); r=norm(np.cross(f,[0,1,0])); u=np.cross(r,f)
ys,xs=np.mgrid[0:H,0:W]; sx=(xs+0.5-W/2)/H; sy=-(ys+0.5-H/2)/H
rd=norm(f[None]+fov*(sx.reshape(-1,1)*r[None]+sy.reshape(-1,1)*u[None]))
n=rd.shape[0]; t=np.zeros(n); hit=np.zeros(n,bool); act=np.ones(n,bool)
for i in range(180):
    idx=np.nonzero(act)[0]
    if idx.size==0: break
    p=cam+rd[idx]*t[idx,None]; d=sdf(p); t[idx]+=d*0.85
    h=d<0.0012*(1+t[idx]*0.3); hit[idx[h]]=True; act[idx[h|(t[idx]>40)]]=False
bg=np.array([0.043,0.122,0.259]); col=np.tile(bg,(n,1))
idx=np.nonzero(hit)[0]; p=cam+rd[idx]*t[idx,None]
_,m=sdf(p,True)
e=0.002; ex=np.eye(3)*e
nr=norm(np.stack([sdf(p+ex[k])-sdf(p-ex[k]) for k in range(3)],-1))
sh=np.ones(len(idx)); tt=np.full(len(idx),0.03)
for i in range(48):
    d=sdf(p+nr*0.003+L[None]*tt[:,None]); sh=np.minimum(sh,np.clip(10*d/tt,0,1)); tt+=np.clip(d,0.02,0.3)
sh=np.clip(sh,0,1)**1.3
ao=np.zeros(len(idx))
for k in range(1,6):
    hh=0.05*k; ao+=(hh-sdf(p+nr*hh))/(2**k)
ao=np.clip(1-2.2*ao,0,1)
alb,ink=albedo(p,m)
wrap=np.where(m>=2,0.3,0.05) if SC=='tort' else np.full(len(idx),0.05)
diff=np.clip((nr@L+wrap)/(1+wrap),0,1)*sh
L2=norm(np.array([0.8,0.35,-0.4])); fill=np.clip(nr@L2,0,1)*0.22
sky=0.2*(0.5+0.5*nr[:,1])
hv=norm(L[None]-rd[idx]); spec=np.clip(np.sum(nr*hv,-1),0,1)**25*0.10*sh*(1+3*ink)
key=np.array([1.0,0.95,0.88]); fc=np.array([0.55,0.68,1.0])
c=alb*(diff[:,None]*key*1.05+fill[:,None]*fc+sky[:,None]*fc*ao[:,None])*ao[:,None]**0.6+spec[:,None]
fog=np.clip((t[idx]-np.linalg.norm(tgt-cam)-1.2)/6,0,1)[:,None]
col[idx]=c*(1-fog)+bg*fog
img=col.reshape(H,W,3); dep=np.where(hit,t,40).reshape(H,W)
img=img/(1+0.15*img); img=np.clip(img,0,1)**(1/2.2)
im=Image.fromarray((img*255).astype(np.uint8))
bl=np.asarray(im.filter(ImageFilter.GaussianBlur(H/170))).astype(np.float32)
mask=np.clip((dep-np.linalg.norm(tgt-cam)-1.0)/2.5,0,1)[...,None]
a=np.asarray(im).astype(np.float32)*(1-mask)+bl*mask
rr=np.sqrt(((xs/W-0.5)/0.5)**2+((ys/H-0.5)/0.5)**2)
mm=np.clip((1.12-rr)/0.42,0,1); mm=(mm*mm*(3-2*mm))[...,None]
a=a*mm+np.array([11,31,66],np.float32)*(1-mm)
a+=np.random.default_rng(1).normal(0,2.0,a.shape)
Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(OUT,quality=92); print('ok')
