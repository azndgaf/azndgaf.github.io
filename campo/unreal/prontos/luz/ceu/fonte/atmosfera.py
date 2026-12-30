"""O ar limpo, na mesma conta da Sky Atmosphere da Unreal (Hillaire 2020: transmitancia, espalhamento multiplo, marcha). Constantes de fabrica da Terra.
   ceu(altura_do_sol, vetores) -> radiancia RGB por 1 lux de sol fora do ar.  sol(altura, h_km) -> cor do sol que chega naquela altura"""
import numpy as np, functools
RT,RA=6360.,6420.; BR=np.array([.005802,.013558,.0331]); BM,AM=.003996,.00044; OZ=np.array([.00065,.001881,.000085]); G=.8; CHAO=.25
def meio(h):
    h=np.maximum(h,0)[...,None]; r=np.exp(-h/8.); m=np.exp(-h/1.2); o=np.maximum(0,1-np.abs(h-25)/15); return r*BR,m*BM,r*BR+m*(BM+AM)+o*OZ
def borda(r,mu): return np.maximum(0,-r*mu+np.sqrt(np.maximum(0,r*r*(mu*mu-1)+RA*RA)))
@functools.lru_cache(1)
def lutT(nh=64,nm=256):
    h=((np.arange(nh)+.5)/nh)**2*(RA-RT); mu=np.linspace(-.25,1,nm); H,M=np.meshgrid(h,mu,indexing='ij'); r=RT+H; L=borda(r,M); s=0
    for i in range(60): t=L*(i+.5)/60; rr=np.sqrt(r*r+t*t+2*r*t*M); s=s+meio(rr-RT)[2]*(L/60)[...,None]
    return np.exp(-s)*(M>-np.sqrt(np.maximum(0,1-(RT/r)**2))-.004)[...,None]
def bil(T,a,b):
    a=np.clip(a,0,T.shape[0]-1.001); b=np.clip(b,0,T.shape[1]-1.001); i=a.astype(int); j=b.astype(int); u=(a-i)[...,None]; v=(b-j)[...,None]
    return (T[i,j]*(1-v)+T[i,j+1]*v)*(1-u)+(T[i+1,j]*(1-v)+T[i+1,j+1]*v)*u
def T(h,mu): t=lutT(); return bil(t,np.sqrt(np.clip(h,0,None)/(RA-RT))*t.shape[0]-.5,(mu+.25)/1.25*(t.shape[1]-1))
def marcha(h0,d,s,n,psi=None,iso=False):
    """d,s: vetores com z para cima"""
    r0=RT+h0; mu=d[...,2]; q=mu*mu-1+(RT/r0)**2; chao=(mu<0)&(q>0); L=np.where(chao,r0*(-mu-np.sqrt(np.maximum(q,0))),borda(r0,mu)); c=(d*s).sum(-1)
    fr=3/(16*np.pi)*(1+c*c); fm=3/(8*np.pi)*(1-G*G)*(1+c*c)/((2+G*G)*(1+G*G-2*G*c)**1.5); t0=np.zeros_like(mu); thr=np.ones(mu.shape+(3,)); I=np.zeros(mu.shape+(3,)); F=np.zeros(mu.shape+(3,))
    if iso: fr=fm=1/(4*np.pi)*np.ones_like(mu)
    for i in range(n):
        t1=L*((i+1)/n)**2; t=(t0+t1)/2; dt=(t1-t0)[...,None]; t0=t1; r=np.sqrt(r0*r0+t*t+2*r0*t*mu); ms=(r0*s[2]+t*c)/r; a,b,e=meio(r-RT); lz=T(r-RT,ms); S=lz*(a*fr[...,None]+b*fm[...,None])
        if psi is not None: S=S+bil(psi,np.clip((r-RT)/(RA-RT),0,1)*(psi.shape[0]-1),(ms+1)/2*(psi.shape[1]-1))*(a+b)
        k=np.exp(-e*dt); I+=thr*S*(1-k)/np.maximum(e,1e-9); F+=thr*(a+b)*(1-k)/np.maximum(e,1e-9); thr*=k
    if iso: I+=(thr*CHAO/np.pi*np.maximum(0,s[2])*T(np.zeros_like(mu),np.full_like(mu,s[2])))*chao[...,None]; return I,F
    return I
@functools.lru_cache(1)
def lutM(nh=16,nm=48):
    n=64; i=np.arange(n)+.5; z=1-2*i/n; ph=np.pi*(1+5**.5)*i; d=np.stack([np.sqrt(1-z*z)*np.cos(ph),np.sqrt(1-z*z)*np.sin(ph),z],-1); O=np.zeros((nh,nm,3))
    for a in range(nh):
        for b in range(nm):
            m=-1+2*b/(nm-1); I,F=marcha(max(.01,a/(nh-1)*(RA-RT)*.99),d,np.array([np.sqrt(max(0,1-m*m)),0,m]),20,iso=True); O[a,b]=I.mean(0)/(1-F.mean(0))
    return O
def ceu(alt,d,n=32): a=np.radians(alt); return marcha(.8,d,np.array([np.cos(a),0,np.sin(a)]),n,lutM())
def sol(alt,h=.8): m=np.sin(np.radians(alt)); return T(np.array([h]),np.array([m]))[0]
if __name__=='__main__':
    for a in(-6,-4,-2,0,2.6,13,30,55,77): 
        z=ceu(a,np.array([[0,0,1.],[np.cos(.1),0,np.sin(.1)],[-np.cos(.1),0,np.sin(.1)]])); print(a,'sol',sol(a).round(3),'zenite',z[0].round(5),'horizonte do sol',z[1].round(5),'oposto',z[2].round(5))
