"""micro.py -> texturas que se repetem: dorso da mão, antebraço e digital. 2048 px = 2 cm. Normal (padrão DirectX, o da Unreal) e altura."""
import numpy as np,cv2; S=2048; CM=2.; O='../mapas/'; rn=np.random.default_rng(4)
yy,xx=np.mgrid[0:S,0:S]/S*1.
def onda(f,s,n=26):      # ruído que fecha nas bordas: soma de ondas inteiras
    r=np.random.default_rng(s); v=np.zeros((S,S),'f4')
    for _ in range(n): a=r.uniform(0,2*np.pi); k=np.round(np.array([np.cos(a),np.sin(a)])*f*r.uniform(.6,1.4)); v+=np.sin(2*np.pi*(k[0]*xx+k[1]*yy)+r.uniform(0,6.28))
    return v/np.sqrt(n/2)
def placas(nx,ny,s):
    r=np.random.default_rng(s); J=r.uniform(.1,.9,(ny,nx,2)); C=r.random((ny,nx)); px,py=xx*nx+.16*onda(9,s+1)+.08*onda(25,s+2),yy*ny+.16*onda(9,s+3)+.08*onda(25,s+4); i,j=np.floor(px).astype(int),np.floor(py).astype(int); a=np.full((S,S),9.);b=a.copy();c=np.zeros((S,S))
    for u in(-1,0,1):
        for v in(-1,0,1):
            q=J[(j+v)%ny,(i+u)%nx]; d=np.hypot(i+u+q[...,0]-px,j+v+q[...,1]-py); m=d<a; b=np.where(m,a,np.minimum(b,d)); c=np.where(m,C[(j+v)%ny,(i+u)%nx],c); a=np.where(m,d,a)
    return b-a,c
def sm(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def grava(h,n):      # h em mm
    p=CM*10/S; gx=(np.roll(h,-1,1)-np.roll(h,1,1))/(2*p); gy=(np.roll(h,-1,0)-np.roll(h,1,0))/(2*p); N=np.stack([-gx,-gy,np.ones_like(h)],-1); N/=np.linalg.norm(N,axis=-1,keepdims=True); cv2.imwrite(O+f'T_micro_{n}_n.png',cv2.resize(((N*.5+.5)*255+.5).astype('u1'),(1024,1024),interpolation=3)[...,::-1]); cv2.imwrite(O+f'T_micro_{n}_h.png',cv2.resize(((h+.1)/.2*255).clip(0,255).astype('u1'),(1024,1024),interpolation=3)); print(n,'mm',h.min().round(3),h.max().round(3))
f=.55+.45*sm(-1,1,onda(5,60))
for n,(a,b),k in(('dorso',(21,30),1.),('antebraco',(19,22),.85)):
    d1,c1=placas(a,b,3 if k==1 else 13); d2,c2=placas(48,58,5 if k==1 else 15); h=-.062*k*(1-sm(0,.24,d1))*f-.025*(1-sm(0,.26,d2))+.014*(c1-.5)+.012*onda(14,70)
    if k<1:
        q=np.random.default_rng(9).random((46,2))      # poros, 11 por cm2
        for x,y in q: r=np.hypot((xx-x+.5)%1-.5,(yy-y+.5)%1-.5)*CM; h+=-.050*np.exp(-(r/.0095)**2)+.012*np.exp(-((r-.024)/.014)**2)
    grava(h,n)
u=yy*43+1.6*np.sin(2*np.pi*xx)+.5*onda(3,80); h=.030*np.sin(2*np.pi*u)
v=(xx*30+.5*np.floor(u))%1-.5; w=(u+.75)%1-.5; h-=.022*np.exp(-((v*.9)**2+(w*1.)**2)/.035)      # poro de suor na crista
grava(h+.010*onda(12,81),'digital')
import cor; L=cor.lut(); s=np.where(L<=.0031308,L*12.92,1.055*np.maximum(L,1e-6)**(1/2.4)-.055); cv2.imwrite(O+'T_pele_lut.png',(s*65535+.5).astype('u2')[...,::-1])
