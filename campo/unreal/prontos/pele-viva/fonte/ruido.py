import numpy as np; from numba import njit,prange
@njit(fastmath=True,inline='always')
def h3(i,j,k,s):
    n=(i*374761393+j*668265263+k*1274126177+s*987654323)&0xffffffff; n=((n^(n>>13))*1274126177)&0xffffffff; n=((n^(n>>16))*2246822519)&0xffffffff; return n^(n>>13)
@njit(fastmath=True)
def _g(x,y,z,s):
    i,j,k=int(np.floor(x)),int(np.floor(y)),int(np.floor(z)); x-=i;y-=j;z-=k; u=x*x*x*(x*(x*6-15)+10);v=y*y*y*(y*(y*6-15)+10);w=z*z*z*(z*(z*6-15)+10); r=0.
    for a in(0,1):
        for b in(0,1):
            for c in(0,1):
                h=h3(i+a,j+b,k+c,s); gx=(h&1023)/511.5-1; gy=((h>>10)&1023)/511.5-1; gz=((h>>20)&1023)/511.5-1
                r+=(u if a else 1-u)*(v if b else 1-v)*(w if c else 1-w)*(gx*(x-a)+gy*(y-b)+gz*(z-c))
    return r*1.35
@njit(parallel=True,fastmath=True)
def ruido(P,f,o,s):
    """gradiente, o oitavas, por volta de -1 a 1"""
    n=len(P); R=np.empty(n,np.float32)
    for q in prange(n):
        a=1.;t=0.;k=f
        for m in range(o): t+=a*_g(P[q,0]*k,P[q,1]*k,P[q,2]*k,s+m); a*=.5; k*=2.03
        R[q]=t
    return R
@njit(parallel=True,fastmath=True)
def celula(P,s):
    """distância à divisa entre placas (F2-F1) e altura própria de cada placa. A pele é um piso de plaquinhas"""
    n=len(P); D=np.empty(n,np.float32); C=np.empty(n,np.float32)
    for q in prange(n):
        x,y,z=P[q,0],P[q,1],P[q,2]; i,j,k=int(np.floor(x)),int(np.floor(y)),int(np.floor(z)); a=9.;b=9.;c=0.
        for u in range(i-1,i+2):
            for v in range(j-1,j+2):
                for w in range(k-1,k+2):
                    h=h3(u,v,w,s); d=(u+.1+.8*(h&1023)/1023.-x)**2+(v+.1+.8*((h>>10)&1023)/1023.-y)**2+(w+.1+.8*((h>>20)&1023)/1023.-z)**2
                    if d<a: b=a;a=d;c=((h>>5)&255)/255.
                    elif d<b: b=d
        D[q]=np.sqrt(b)-np.sqrt(a); C[q]=c
    return D,C
@njit(fastmath=True)
def raster(T,U,R,ti,ba):
    for t in range(len(T)):
        a,b,c=U[t]; x0=max(int(min(a[0],b[0],c[0])-1),0);x1=min(int(max(a[0],b[0],c[0])+2),R);y0=max(int(min(a[1],b[1],c[1])-1),0);y1=min(int(max(a[1],b[1],c[1])+2),R); d=(b[1]-c[1])*(a[0]-c[0])+(c[0]-b[0])*(a[1]-c[1])
        if abs(d)<1e-12: continue
        for y in range(y0,y1):
            for x in range(x0,x1):
                p=((b[1]-c[1])*(x-c[0])+(c[0]-b[0])*(y-c[1]))/d; q=((c[1]-a[1])*(x-c[0])+(a[0]-c[0])*(y-c[1]))/d
                if p>=-.002 and q>=-.002 and p+q<=1.002: ti[y,x]=t; ba[y,x,0]=p; ba[y,x,1]=q
