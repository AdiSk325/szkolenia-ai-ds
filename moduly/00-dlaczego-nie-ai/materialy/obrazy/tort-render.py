"""Realistyczny dwupiętrowy tort (render 3D, raymarching w numpy), do kick-offu v7.
Użycie: python tort-render.py zwykly|napis W H wyjscie.jpg katalog_fontow"""
import numpy as np, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
WAR, W, H, OUT, FD = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], sys.argv[5]
def norm(v): return v/np.linalg.norm(v,axis=-1,keepdims=True)
def lin(c): return (np.array(c)/255.0)**2.2
def hsh(k): return np.mod(np.sin(k*12.9898+3.1)*43758.5453,1.0)
def rcyl(p,r,y0,y1,rr):
    c=(y0+y1)/2; h=(y1-y0)/2
    qx=np.hypot(p[:,0],p[:,2])-r+rr; qy=np.abs(p[:,1]-c)-h+rr
    return np.minimum(np.maximum(qx,qy),0)+np.hypot(np.maximum(qx,0),np.maximum(qy,0))-rr
def ring(p,N,off=0.0):
    a=np.arctan2(p[:,2],p[:,0])+off; s=2*np.pi/N; k=np.floor(a/s); a2=a-(k+0.5)*s; rho=np.hypot(p[:,0],p[:,2])
    return rho*np.cos(a2), p[:,1], rho*np.sin(a2), k
def smin(a,b,k):
    h=np.clip(0.5+0.5*(b-a)/k,0,1); return b*(1-h)+a*h-k*h*(1-h)

S0=0.63; R1,T1=1.5,1.63; R2,T2=1.02,2.40
def stand(p):
    plate=rcyl(p,2.05,S0-0.07,S0,0.03)
    rho=np.hypot(p[:,0],p[:,2]); col=np.maximum(rho-(0.22+0.12*(1-p[:,1]/S0)**2),np.maximum(p[:,1]-S0,-p[:,1]))
    base=rcyl(p,0.85,0.0,0.06,0.03)
    return np.minimum.reduce([plate,col,base])
def cream(p):
    ang=np.arctan2(p[:,2],p[:,0])
    st=0.0035*np.sin(ang*7+np.sin(p[:,1]*9)*1.5)+0.004*np.sin(p[:,1]*31+ang*3)
    return np.minimum(rcyl(p,R1,S0,T1,0.05),rcyl(p,R2,T1,T2,0.05))+st
def choc(p):
    cap=rcyl(p,R1+0.025,T1-0.07,T1+0.025,0.03)
    x,y,z,k=ring(p,30)
    ln=0.14+0.42*hsh(k)
    yy=np.clip(y,T1-ln,T1-0.02)
    drip=np.sqrt((x-R1-0.005)**2+(y-yy)**2+z**2)-(0.045+0.025*(y<T1-ln+0.04)*(1-(y-(T1-ln))/0.04).clip(0,1))
    return smin(cap,drip,0.03)
def rosettes(p):
    x,y,z,k=ring(p,14)
    lx,ly,lz=x-(R2-0.13),y-(T2+0.07),z
    r=np.sqrt(lx**2+ly**2*1.25+lz**2)
    sw=0.018*np.sin(7*np.arctan2(lz,lx)+ly*45)
    return r-0.12+sw*(ly>-0.03)
def berries(p):
    x,y,z,k=ring(p,26,0.07)
    rasp=(np.mod(k,3)!=1)
    rad=np.where(rasp,0.085,0.07)
    cx=R2+0.18; cy=T1+rad+0.01
    d=np.sqrt((x-cx)**2+(y-cy)**2+z**2)-rad
    bump=np.where(rasp,0.008*np.sin(60*x)*np.sin(60*y+1)*np.sin(60*z+2),0)
    return d+bump, rasp
def candle(p):
    if WAR!='zwykly': return np.full(len(p),9.0)
    return rcyl(p-np.array([0.35,0,-0.25]),0.04,T2,T2+0.6,0.012)
def sdf(p,mat=False):
    b,rasp=berries(p)
    ds=[p[:,1],stand(p),cream(p),choc(p),rosettes(p),np.where(rasp,b,9),np.where(~rasp,b,9),candle(p)]
    d=np.minimum.reduce(ds)
    return (d,np.argmin(np.stack(ds),0)) if mat else d

tex=None
if WAR=='napis':
    TR=1200; im=Image.new('RGBA',(TR,TR),(0,0,0,0)); dr=ImageDraw.Draw(im)
    f1=ImageFont.truetype(f"{FD}/DancingScript.ttf",112); f2=ImageFont.truetype(f"{FD}/DancingScript.ttf",180)
    for txt,f,y in [("Gratulujemy!",f1,300),("Jan",f2,420),("7 lat bez alkoholu",f1,660)]:
        w=dr.textlength(txt,font=f); dr.text(((TR-w)/2,y),txt,font=f,fill=(70,36,20,255),stroke_width=3,stroke_fill=(70,36,20,255))
    tex=np.asarray(im).astype(np.float32)/255; TS=R2*1.0
ALB={0:lin((40,28,22)),1:lin((236,236,232)),2:lin((246,238,226)),3:lin((64,32,20)),4:lin((250,244,234)),5:lin((196,30,52)),6:lin((52,58,104)),7:lin((240,214,170))}
def albedo(p,m):
    a=np.stack([ALB[int(i)] for i in range(8)])[m]
    g=0.5+0.5*np.sin(p[:,0]*7+np.sin(p[:,2]*2.3)*3)
    a=np.where((m==0)[:,None],a*(0.8+0.4*g[:,None]),a)
    ink=np.zeros(len(p))
    if tex is not None:
        top=(m==2)&(p[:,1]>T2-0.02)
        u=(p[:,0]/TS*0.5+0.5)*(TR-1); v=(p[:,2]/TS*0.5+0.5)*(TR-1)
        t=tex[np.clip(v,0,TR-1).astype(int),np.clip(u,0,TR-1).astype(int)]
        ink=t[:,3]*top; a=a*(1-ink[:,None])+t[:,:3]**2.2*ink[:,None]
    return a,ink

if WAR=='napis': cam=np.array([0.0,6.4,4.6]); tgt=np.array([0,1.45,0.2]); fov=0.6
else: cam=np.array([0.0,3.6,7.4]); tgt=np.array([0,1.4,0]); fov=0.56
f=norm(tgt-cam); r=norm(np.cross(f,[0,1,0])); u=np.cross(r,f)
ys,xs=np.mgrid[0:H,0:W]; sx=(xs+0.5-W/2)/H; sy=-(ys+0.5-H/2)/H
rd=norm(f[None]+fov*(sx.reshape(-1,1)*r[None]+sy.reshape(-1,1)*u[None]))
n=len(rd); t=np.zeros(n); hit=np.zeros(n,bool); act=np.ones(n,bool)
for i in range(200):
    idx=np.nonzero(act)[0]
    if idx.size==0: break
    p=cam+rd[idx]*t[idx,None]; d=sdf(p); t[idx]+=d*0.75
    h=d<0.001*(1+t[idx]*0.3); hit[idx[h]]=True; act[idx[h|(t[idx]>40)]]=False
idx=np.nonzero(hit)[0]; p=cam+rd[idx]*t[idx,None]; _,m=sdf(p,True)
e=0.0015; ex=np.eye(3)*e
nr=norm(np.stack([sdf(p+ex[k])-sdf(p-ex[k]) for k in range(3)],-1))
L=norm(np.array([-0.6,0.75,0.5]))
sh=np.ones(len(idx)); tt=np.full(len(idx),0.02)
for i in range(56):
    d=sdf(p+nr*0.003+L[None]*tt[:,None]); sh=np.minimum(sh,np.clip(12*d/tt,0,1)); tt+=np.clip(d,0.015,0.25)
sh=np.clip(sh,0,1)
ao=np.zeros(len(idx))
for k in range(1,6):
    hh=0.04*k; ao+=(hh-sdf(p+nr*hh))/(2**k)
ao=np.clip(1-2.5*ao,0,1)
alb,ink=albedo(p,m)
ndl=nr@L
sss=np.isin(m,[2,4,5,7])
wrap=np.where(sss,0.45,0.1)
diff=np.clip((ndl+wrap)/(1+wrap),0,1)*(sh*0.85+0.15*sss)
shadowtint=np.where(sss[:,None],np.array([1.0,0.82,0.7]),1.0)
diffc=diff[:,None]*np.array([1.0,0.93,0.82])*1.25+(1-diff[:,None])*0.0
rim=np.clip(1-np.abs(np.sum(nr*-rd[idx],-1)),0,1)**3*np.clip(nr@norm(np.array([0.7,0.4,-0.8])),0,1)*0.6
sky=(0.12+0.10*nr[:,1].clip(0))*ao
hv=norm(L[None]-rd[idx]); ndh=np.clip(np.sum(nr*hv,-1),0,1)
gloss={0:(20,0.04),1:(80,0.5),2:(14,0.05),3:(90,0.9),4:(14,0.05),5:(60,0.35),6:(20,0.05),7:(30,0.1)}
pw=np.array([gloss[int(i)][0] for i in m]); ks=np.array([gloss[int(i)][1] for i in m])
spec=ndh**pw*ks*sh*(pw+8)/40
fres=(1-np.clip(np.sum(nr*-rd[idx],-1),0,1))**5
c=alb*(diffc*shadowtint**(1-diff[:,None])+sky[:,None]*np.array([0.55,0.65,0.9])+rim[:,None]*np.array([0.6,0.75,1.0]))*(ao[:,None]**0.7)
c+=spec[:,None]*np.array([1,0.96,0.9])+fres[:,None]*0.06*(m==3)[:,None]
bg=np.array([0.012,0.03,0.07])
col=np.tile(bg,(n,1)); dist0=np.linalg.norm(tgt-cam)
fog=np.clip((t[idx]-dist0-1.5)/5,0,1)[:,None]; col[idx]=c*(1-fog)+bg*fog
img=col.reshape(H,W,3)
# świeczka
if WAR=='zwykly':
    pf=np.array([0.35,T2+0.68,-0.25]); v=pf-cam; z=v@f; px=(v@r)/z/fov; py=(v@u)/z/fov
    cx=W/2+px*H; cy=H/2-py*H; dx=xs-cx; dy=ys-cy
    fl=np.exp(-(dx**2/(2*(0.007*H)**2)+(dy+0.005*H)**2/(2*(0.016*H)**2)))
    img=img+fl[...,None]*np.array([1.0,0.8,0.42])*2.2+np.exp(-(dx**2+dy**2)/(2*(0.05*H)**2))[...,None]*np.array([1,0.55,0.2])*0.25
dep=np.where(hit,t,40).reshape(H,W)
# bokeh w tle
rng=np.random.default_rng(3); bk=np.zeros((H,W,3))
for i in range(18):
    bx,by=rng.uniform(0,W),rng.uniform(0,H*0.55); rr=rng.uniform(0.03,0.07)*H
    m_=np.clip((rr-np.hypot(xs-bx,ys-by))/(0.15*rr),0,1)
    bk+=m_[...,None]*np.array([1.0,0.75,0.45])*rng.uniform(0.03,0.08)
img=img+bk*(dep>dist0+2)[...,None]
img=1-np.exp(-img*1.1); img=np.clip(img,0,1)**(1/2.2)
im=Image.fromarray((img*255).astype(np.uint8))
bl=np.asarray(im.filter(ImageFilter.GaussianBlur(H/150))).astype(np.float32)
mask=np.clip((np.abs(dep-dist0)-1.6)/2.0,0,1)[...,None]
a=np.asarray(im).astype(np.float32)*(1-mask)+bl*mask
rr=np.sqrt(((xs/W-0.5)/0.5)**2+((ys/H-0.5)/0.5)**2); mm=np.clip((1.15-rr)/0.45,0,1); mm=(mm*mm*(3-2*mm))[...,None]
a=a*mm+np.array([11,31,66],np.float32)*(1-mm)
a+=np.random.default_rng(1).normal(0,2.2,a.shape)
Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(OUT,quality=93); print('ok')
