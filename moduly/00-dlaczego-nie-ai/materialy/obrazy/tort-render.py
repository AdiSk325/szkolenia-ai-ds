# Tort do slajdu 1 kick-offu v7: render 3D (raymarching w numpy), bez zdjęć stockowych.
# Użycie: python tort-render.py 1040 880 tort.jpg (potem wygaszenie brzegów do koloru tła slajdu).
import numpy as np, sys
from PIL import Image, ImageFilter
W,H=int(sys.argv[1]),int(sys.argv[2]); OUT=sys.argv[3]
def norm(v): return v/np.linalg.norm(v,axis=-1,keepdims=True)
def rcyl(p,r,y0,y1,rr):
    c=(y0+y1)/2; h=(y1-y0)/2
    qx=np.hypot(p[:,0],p[:,2])-r+rr; qy=np.abs(p[:,1]-c)-h+rr
    return np.minimum(np.maximum(qx,qy),0)+np.hypot(np.maximum(qx,0),np.maximum(qy,0))-rr
def beads(p,R,yb,b,N):
    a=np.arctan2(p[:,2],p[:,0]); s=2*np.pi/N; a2=np.mod(a,s)-s/2; rho=np.hypot(p[:,0],p[:,2])
    return np.sqrt((rho*np.cos(a2)-R)**2+(p[:,1]-yb)**2+(rho*np.sin(a2))**2)-b
def sdf(p, mat=False):
    noise=0.006*np.sin(5*p[:,0]+2*np.sin(3*p[:,2]))*np.sin(6*p[:,1]+1)*np.sin(4*p[:,2]+2)
    t1=rcyl(p,1.45,0.10,1.15,0.07)+noise
    t2=rcyl(p,0.95,1.15,1.95,0.06)+noise
    cake=np.minimum(t1,t2)
    bd=np.minimum.reduce([beads(p,1.46,0.17,0.075,64),beads(p,0.96,1.21,0.065,44),beads(p,1.36,1.17,0.055,60),beads(p,0.86,1.97,0.05,40)])
    plate=rcyl(p,1.95,0.0,0.10,0.04)
    candle=rcyl(p,0.045,1.95,2.5,0.015)
    table=p[:,1]+0.0
    ds=[table,plate,cake,bd,candle]
    d=np.minimum.reduce(ds)
    if mat: return d,np.argmin(np.stack(ds),axis=0)
    return d
cam=np.array([0.0,3.1,6.6]); tgt=np.array([0.0,1.05,0.0])
f=norm(tgt-cam); r=norm(np.cross(f,[0,1,0])); u=np.cross(r,f)
ys,xs=np.mgrid[0:H,0:W]; sx=(xs+0.5-W/2)/H; sy=-(ys+0.5-H/2)/H
fov=0.76
rd=norm(f[None]+fov*(sx.reshape(-1,1)*r[None]+sy.reshape(-1,1)*u[None]))
n=rd.shape[0]; t=np.zeros(n); hit=np.zeros(n,bool); act=np.ones(n,bool)
for i in range(160):
    idx=np.nonzero(act)[0]
    if idx.size==0: break
    p=cam+rd[idx]*t[idx,None]; d=sdf(p)
    t[idx]+=d*0.85
    h=d<0.0015*(1+t[idx]*0.3); hit[idx[h]]=True
    far=t[idx]>40; act[idx[h|far]]=False
P=cam+rd*t[:,None]
col=np.zeros((n,3))
bg_top=np.array([0.043,0.122,0.259]); 
idx=np.nonzero(hit)[0]; p=P[idx]
_,m=sdf(p,True)
e=0.002; ex=np.array([[e,0,0],[0,e,0],[0,0,e]])
nr=norm(np.stack([sdf(p+ex[k])-sdf(p-ex[k]) for k in range(3)],-1))
L=norm(np.array([-0.55,0.85,0.45])); L2=norm(np.array([0.8,0.35,-0.4]))
# soft shadow
sh=np.ones(len(idx)); tt=np.full(len(idx),0.03)
for i in range(48):
    q=p+nr*0.003+L[None]*tt[:,None]; d=sdf(q)
    sh=np.minimum(sh,np.clip(10*d/tt,0,1)); tt+=np.clip(d,0.02,0.3)
sh=np.clip(sh,0,1)**1.3
ao=np.zeros(len(idx))
for k in range(1,6):
    hh=0.06*k; ao+=(hh-sdf(p+nr*hh))/ (2**k)
ao=np.clip(1-2.2*ao,0,1)
alb=np.array([[0.10,0.13,0.20],[0.80,0.81,0.83],[0.93,0.87,0.78],[0.96,0.92,0.85],[0.92,0.84,0.62]])[m]
ndl=(nr@L); wrap=np.where((m==2)|(m==3),0.35,0.05)
diff=np.clip((ndl+wrap)/(1+wrap),0,1)*sh
fill=np.clip(nr@L2,0,1)*0.25
sky=0.18*(0.5+0.5*nr[:,1])
hv=norm(L[None]-rd[idx]); spec=np.clip(np.sum(nr*hv,-1),0,1)**np.where(m==1,60,18)*np.where(m==1,0.5,0.12)*sh
key=np.array([1.0,0.95,0.88]); fc=np.array([0.55,0.68,1.0])
# candle warm light
cpos=np.array([0,2.62,0]); lv=cpos-p; ld=np.linalg.norm(lv,axis=1); warm=np.clip(np.sum(nr*lv/ld[:,None],-1),0,1)*0.35/(1+ld**2)
c=alb*(diff[:,None]*key*1.05+fill[:,None]*fc+sky[:,None]*fc*ao[:,None]+warm[:,None]*np.array([1,0.7,0.35]))*ao[:,None]**0.6+spec[:,None]
# fog to background by distance
fog=np.clip((t[idx]-6.5)/7,0,1)[:,None]
c=c*(1-fog)+bg_top*fog
col[idx]=c; miss=np.nonzero(~hit)[0]; col[miss]=bg_top
img=col.reshape(H,W,3)
dep=np.where(hit,t,40).reshape(H,W)
# flame
fx,fy=None,None
pf=np.array([0,2.62,0]); v=pf-cam; z=v@f; px=(v@r)/z/fov; py=(v@u)/z/fov
cx=W/2+px*H; cy=H/2-py*H
dx=(xs-cx); dy=(ys-cy)
fl=np.exp(-(dx**2/(2*(0.006*H)**2)+(dy+0.004*H)**2/(2*(0.014*H)**2)))
glow=np.exp(-(dx**2+dy**2)/(2*(0.05*H)**2))*0.35
img=img+fl[...,None]*np.array([1.0,0.82,0.45])*1.4+glow[...,None]*np.array([1.0,0.6,0.2])*0.5
# tone map + gamma
img=img/(1+0.15*img); img=np.clip(img,0,1)**(1/2.2)
im=Image.fromarray((img*255).astype(np.uint8))
# depth of field: blur far
bl=im.filter(ImageFilter.GaussianBlur(H/160)); mask=np.clip((dep-7.6)/3,0,1)
a=(np.asarray(im).astype(np.float32)*(1-mask[...,None])+np.asarray(bl).astype(np.float32)*mask[...,None])
# vignette to slide bg
vy=(ys/H-0.5)*2; vx=(xs/W-0.5)*2; vig=np.clip(1-0.35*(vx**2+vy**2)**1.5,0,1)
bgc=np.array([11,31,66],np.float32)
a=a*vig[...,None]+bgc*(1-vig[...,None])
a+=np.random.default_rng(1).normal(0,2.0,a.shape)
Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(OUT,quality=92)
print('ok')
