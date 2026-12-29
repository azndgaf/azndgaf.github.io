import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as G
S='/tmp/gota/'; 
def normal(h,mpp,f=1):   # altura em metros, OpenGL (verde para cima)
    dx=(np.roll(h,-1,1)-np.roll(h,1,1))/(2*mpp)*f; dy=(np.roll(h,-1,0)-np.roll(h,1,0))/(2*mpp)*f
    n=np.dstack([-dx,dy,np.ones_like(h)]); n/=np.linalg.norm(n,axis=2,keepdims=True); return ((n*.5+.5)*255+.5).astype(np.uint8)
def poe(h,N,cx,cy,rx,ry,alt,ang=0,forma=None):
    R=int(max(rx,ry)*1.3)+2; Y,X=np.mgrid[-R:R+1,-R:R+1].astype(float); X-=cx%1; Y-=cy%1; c,s=np.cos(ang),np.sin(ang); u=(X*c+Y*s)/rx; v=(-X*s+Y*c)/ry
    t=np.arctan2(v,u); r=np.hypot(u,v)
    if forma is not None: r=r/(1+sum(a*np.cos((k+2)*t+p) for k,(a,p) in enumerate(forma)))
    d=alt*np.sqrt(np.clip(1-r**2,0,None))**.85
    iy=(int(cy)+np.arange(-R,R+1))%N; ix=(int(cx)+np.arange(-R,R+1))%N; a=h[np.ix_(iy,ix)]; h[np.ix_(iy,ix)]=np.maximum(a,d)
def gotas(N,lado,classes,sem,junta=.0):
    g=np.random.default_rng(sem); mpp=lado/N; h=np.zeros((N,N)); oc=np.zeros((N,N),bool)
    for r0,r1,n,dens in classes:
        for _ in range(n):
            r=np.exp(g.uniform(np.log(r0),np.log(r1))); cx,cy=g.uniform(0,N,2); R=r/mpp
            # em volta de uma gota grande a chapa fica limpa: a agua foi puxada
            k=int(R*1.15)+1; ys=(int(cy)+np.array([-k,0,k,0,0]))%N; xs=(int(cx)+np.array([0,-k,0,k,0]))%N
            if oc[ys,xs].any(): continue
            e=g.uniform(1,1.0+.35*min(1,r/.003)); fm=[(g.uniform(0,.10)*min(1,r/.0025),g.uniform(0,6.28)) for _ in range(3)]
            poe(h,N,cx,cy,R*e,R/e,r*g.uniform(.42,.6),g.uniform(0,3.14),fm)
            q=int(R*1.12); 
            if q>0:
                Y,X=np.ogrid[-q:q+1,-q:q+1]; m=X*X+Y*Y<=q*q; iy=(int(cy)+np.arange(-q,q+1))%N; ix=(int(cx)+np.arange(-q,q+1))%N; a=oc[np.ix_(iy,ix)]; oc[np.ix_(iy,ix)]=a|m
    return h,mpp
# 1. lata: 40 cm
h,m=gotas(2048,.40,[(.0030,.0052,170,0),(.0016,.0030,1500,0),(.0008,.0016,9000,0),(.0003,.0008,30000,0)],7)
np.save(S+'lata.npy',h); Image.fromarray(normal(h,m)).save(S+'T_gota_lata_normal.png'); Image.fromarray((np.clip(h/.0026,0,1)*255).astype(np.uint8)).save(S+'T_gota_lata_mascara.png'); print('lata cobre',round((h>0).mean(),3))
# 2. vidro: 60 cm; gotas paradas + escorridos
g=np.random.default_rng(21); h,m=gotas(2048,.60,[(.0028,.0045,160,0),(.0014,.0028,1300,0),(.0006,.0014,9000,0)],11); N=2048
for _ in range(26):
    x=g.uniform(0,N); y0=g.uniform(0,N); L=g.uniform(.10,.38)/m; w=g.uniform(.0018,.0032)/m; lim=[]; y=0
    fa=g.uniform(0,6.28,3)
    xs=lambda y: x+ (np.sin(y/90+fa[0])*5+np.sin(y/37+fa[1])*2.2)
    Y=np.arange(int(L)); 
    for yy in Y[::1]:   # limpa o rastro
        c=int(xs(yy)); ix=(np.arange(int(c-w*.9),int(c+w*.9)+1))%N; h[int(y0+yy)%N,ix]=0
    yy=0
    while yy<L:         # contas que ficam no rastro
        r=g.uniform(.0004,.0011)/m; poe(h,N,xs(yy)+g.normal()*w*.2,(y0+yy)%N,r,r*g.uniform(1.1,1.7),r*m*.5); yy+=g.uniform(6,30)
    poe(h,N,xs(L),(y0+L)%N,w,w*1.45,w*m*.75)
Image.fromarray(normal(h,m)).save(S+'T_gota_vidro_normal.png'); Image.fromarray((np.clip(h/.0024,0,1)*255).astype(np.uint8)).save(S+'T_gota_vidro_mascara.png'); np.save(S+'vidro.npy',h); print('vidro cobre',round((h>0).mean(),3))
# 3. pingo no chao: atlas 4x4, 1 m, volta em 0,53 s (30 qps)
n=512; mpp=1/n; F=16; g=np.random.default_rng(5); K=80; P=[(g.uniform(0,n),g.uniform(0,n),g.uniform(0,1),g.uniform(.6,1.25)) for _ in range(K)]
Y,X=np.mgrid[0:n,0:n]; A=np.zeros((2048,2048,3),np.uint8); C=np.zeros((2048,2048),np.uint8)
for f in range(F):
    H=np.zeros((n,n)); I=np.zeros((n,n))
    for x,y,t0,k in P:
        t=((f/F+t0)%1)*.533; dx=(X-x+n/2)%n-n/2; dy=(Y-y+n/2)%n-n/2; d=np.hypot(dx,dy)*mpp
        fr=.006+.155*t; env=np.exp(-((d-fr*.93)/(.0085+.022*t))**2); lam=.0125+.010*t
        H+=k*.0030*np.exp(-t/.26)*(1-np.exp(-t/.012))*np.cos(2*np.pi*(d-fr)/lam)*env
        if t<.09: H+=k*.0034*np.exp(-(d/.0045)**2)*np.cos(t/.09*3.14); I+=np.exp(-(d/.006)**2)*(1-t/.09)
    r,c=divmod(f,4); A[r*n:r*n+n,c*n:c*n+n]=normal(H,mpp); C[r*n:r*n+n,c*n:c*n+n]=(np.clip(I,0,1)*255).astype(np.uint8)
    if f==0: np.save(S+'pingo.npy',H); print('inclina max',np.degrees(np.arctan(np.abs(np.gradient(H,mpp)[0]).max())).round(1))
Image.fromarray(A).save(S+'T_pingo_normal_4x4.png'); Image.fromarray(C).save(S+'T_pingo_batida_4x4.png')
