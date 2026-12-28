"""Dobra o tubo: linhas de centro -> um tubo contínuo por gás, com volta por trás (pintada de preto), cruzamento que passa por cima e as duas pontas viradas para trás.
Sai [x,y,z,preto] em metros; z cresce para a rua. A letra cursiva é a Hershey Script Simplex (Dr. A. V. Hershey, uso livre), arredondada até o raio que o vidro aguenta."""
import numpy as np, math
from scipy.ndimage import gaussian_filter1d
from scipy.interpolate import splprep, splev
def denso(a,passo=.0015):
    a=np.asarray(a,float); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(a,axis=0),axis=1))]; n=max(3,int(d[-1]/passo)+1); s=np.linspace(0,d[-1],n); return np.stack([np.interp(s,d,a[:,i]) for i in range(a.shape[1])],1)
def macio(a,sig,passo=.0015):
    a=denso(a,passo); g=gaussian_filter1d(a,sig/passo,axis=0,mode='nearest'); g[0]=a[0]; g[-1]=a[-1]; k=max(3,int(3*sig/passo)); 
    for i in range(min(k,len(a)//2)): t=i/k; g[i]=a[i]*(1-t)+g[i]*t; g[-1-i]=a[-1-i]*(1-t)+g[-1-i]*t
    return denso(g,passo)
def cursiva(texto,larg,sig=.0075):
    from HersheyFonts import HersheyFonts
    h=HersheyFonts(); h.load_default_font('scripts'); h.normalize_rendering(1.); S=[np.array(s,float) for s in h.strokes_for_text(texto)]; A=np.vstack(S); k=larg/np.ptp(A[:,0]); c=(A.max(0)+A.min(0))/2; S=[(s-c)*k for s in S]
    o=[]
    for s in S: # letra seguinte que começa onde a anterior acabou continua no mesmo sopro
        if o and np.linalg.norm(o[-1][-1]-s[0])<.012*max(1,larg): o[-1]=np.vstack([o[-1],s[1:]])
        else: o.append(s)
    return [macio(s,sig) for s in o if np.ptp(s,axis=0).max()>.02]
def cruza(a,diam):
    """onde o tubo passa sobre ele mesmo, a segunda passada sobe um diâmetro e pouco"""
    n=len(a); z=np.zeros(n); q=a[::3]; m=len(q); passo=np.linalg.norm(a[1]-a[0])*3
    for i in range(m-1):
        j=np.arange(i+int(diam*2.2/passo),m-1)
        if len(j)==0: break
        p,r=q[i],q[i+1]-q[i]; s=q[j+1]-q[j]; den=r[0]*s[:,1]-r[1]*s[:,0]; w=q[j]-p; den=np.where(abs(den)<1e-12,1e-12,den); t=(w[:,0]*s[:,1]-w[:,1]*s[:,0])/den; u=(w[:,0]*r[1]-w[:,1]*r[0])/den; ok=np.nonzero((t>=0)&(t<1)&(u>=0)&(u<1))[0]
        for k in ok: c=j[k]*3; d=(np.arange(n)-c)*passo/3; z=np.maximum(z,diam*1.12*np.exp(-(d/(diam*1.7))**2))
    return z
def tubo(linhas,diam=.012,fundo=.030,ponta=.045,tol=.00022,ang=17):
    """uma lista de linhas 2D na ordem da dobra -> pontos do tubo inteiro"""
    P=[]; prof=-fundo
    def liga(a,b,ta,tb): # sai para trás, corre atrás da letra e volta: tudo pintado
        r=diam*1.6; A=np.array([*a[:2],a[2]]); B=np.array([*b[:2],b[2]]); d=B[:2]-A[:2]; L=np.linalg.norm(d)+1e-9; u=d/L; m=min(L*.35,r*1.2)
        K=np.array([A,[*(A[:2]+ta*r*.45),A[2]-r*.5],[*(A[:2]+ta*r*.3+u*m*.3),prof+r*.35],[*(A[:2]+u*m),prof],[*(B[:2]-u*m),prof],[*(B[:2]-tb*r*.3-u*m*.3),prof+r*.35],[*(B[:2]-tb*r*.45),B[2]-r*.5],B]); return macio(K,diam*.42)
    for i,l in enumerate(linhas):
        z=cruza(l,diam); l3=np.c_[l,z]; t0=(l[3]-l[0]); t0/=np.linalg.norm(t0); t1=(l[-1]-l[-4]); t1/=np.linalg.norm(t1)
        if i==0: r=diam*1.7; K=np.array([[*(l[0]-t0*r*.7),-ponta],[*(l[0]-t0*r*.7),-ponta*.55],[*(l[0]-t0*r*.55),-r*.45],[*l[0],z[0]]]); g=macio(K,diam*.42); P.append(np.c_[g,np.ones(len(g))])
        else: g=liga(ant,l3[0],tant,t0); P.append(np.c_[g,np.ones(len(g))])
        P.append(np.c_[l3,np.zeros(len(l3))]); ant,tant=l3[-1],t1
    r=diam*1.7; K=np.array([ant,[*(ant[:2]+tant*r*.55),-r*.45],[*(ant[:2]+tant*r*.7),-ponta*.55],[*(ant[:2]+tant*r*.7),-ponta]]); g=macio(K,diam*.42); P.append(np.c_[g,np.ones(len(g))])
    a=np.vstack(P); a=a[np.r_[True,np.linalg.norm(np.diff(a[:,:3],axis=0),axis=1)>1e-6]]; s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(a[:,:3],axis=0),axis=1))]
    q=np.arange(0,s[-1],.001); b=np.stack([np.interp(q,s,a[:,i]) for i in range(4)],1); b[:,:3]=gaussian_filter1d(b[:,:3],diam*.22/.001,axis=0,mode='nearest'); pr=b[:,3]>.5
    # anéis só onde curva: ângulo acumulado passa de `ang` graus ou o trecho passa de 6 cm
    T=np.gradient(b[:,:3],axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; o=[0]; ult=0
    for i in range(1,len(b)-1):
        if np.degrees(np.arccos(np.clip(T[i]@T[ult],-1,1)))>ang or i-ult>60 or pr[i]!=pr[i-1]: o.append(i); ult=i
    o.append(len(b)-1); return [[round(float(v),4) for v in b[i,:3]]+[int(pr[i])] for i in o], float(s[-1])
