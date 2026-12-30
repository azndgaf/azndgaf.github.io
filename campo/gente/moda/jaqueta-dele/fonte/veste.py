import numpy as np
from molde import *
def nn(x):return x/np.linalg.norm(x)
class Corpo:
    def __init__(s,n):
        b=corpo(n);s.n=n;s.v=b['v'];s.f=b['f'];s.om,s.co,s.pu=b['om'],b['co'],b['pu'];s.zp,s.zc,s.zq=b['z'];s.ax=b['ax'];s.arm=b['arm']
        s.t=s.v[~s.arm]
    def topo(s,x):
        m=(abs(abs(s.t[:,0])-x)<.004)&(s.t[:,2]<.885*s.v[:,2].max());return s.t[m,2].max() if x>.06 else None
    def y_em(s,z,x=0,e=.02):
        m=(abs(s.t[:,2]-z)<.01)&(abs(s.t[:,0]-x)<e);return s.t[m,1].min(),s.t[m,1].max()
    def elipse(s,z):
        m=(abs(s.t[:,2]-z)<.006)&(abs(s.t[:,0])<s.ax[0]+.03);p=s.t[m]
        return (p[:,0].max()-p[:,0].min())/2,(p[:,1].max()-p[:,1].min())/2,(p[:,1].max()+p[:,1].min())/2
def meia_elipse(per,a):
    """semieixo b para meia volta = per"""
    lo,hi=.02,.6
    for _ in range(40):
        b=(lo+hi)/2;h=((a-b)/(a+b))**2;p=np.pi/2*(a+b)*(1+3*h/(10+np.sqrt(4-3*h)))
        if p>per:hi=b
        else:lo=b
    return b
def arco(a,b,n=400):
    t=np.linspace(0,np.pi/2,n);p=np.c_[a*np.sin(t),b*np.cos(t)];d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))];return p,d
def tronco(c,z0,frente,largura,fecha=1.0,amax=None):
    """poe painel do tronco: x do molde vira arco de elipse; y do molde vira altura a partir de z0"""
    def f(U):
        z=z0+U[:,1];out=np.empty((len(U),3))
        for i,(x,zz) in enumerate(zip(U[:,0],z)):
            w=largura(U[i,1]);am=amax or c.ax[0]+.012
            ea,eb,ey=TAB(c,min(zz,c.ax[1]));a=min(max(ea+.012,w*.5),am);b=max(meia_elipse(2*w,a),.03)
            p,d=arco(a,b);X=np.interp(min(abs(x)/w,1.3)*d[-1],np.r_[d,d[-1]*2],np.r_[p[:,0],a]);Y=np.interp(min(abs(x)/w,1)*d[-1],d,p[:,1])
            s=np.sign(x)
            if frente:out[i]=(s*X,ey-Y-.0,zz)
            else:out[i]=(-s*X,ey+Y+.0,zz)
        return out
    return f
_t={}
def TAB(c,z):
    k=(c.n,round(z,2))
    if k not in _t:_t[k]=c.elipse(k[1])
    return _t[k]
def manga(c,lado,r0,z_top=None,avanco=0.,abre=1.):
    """manga: y do molde desce pelo braco, x em volta (0 = lado de fora)"""
    A=c.om.copy();u=nn(c.co-c.om);w=nn(c.pu-c.co);L=np.linalg.norm(c.co-c.om);fora=nn(np.array([-u[2],0,u[0]]));tras=np.cross(u,fora);tras*=np.sign(tras[1])
    def f(U):
        s=-U[:,1]+avanco;P=np.where(s[:,None]<L,A+s[:,None]*u,A+L*u+(s-L)[:,None]*w)
        wb=r0(-U[:,1]);r=wb/np.pi*abre;t=np.clip(U[:,0]/wb,-1,1)*np.pi
        q=P+fora*(r*np.cos(t))[:,None]+tras*(r*np.sin(t))[:,None]
        if lado<0:q=q*[-1,1,1]
        return q
    return f
def esp(ar):
    """espelha contorno em x mantendo anti-horario"""
    return [(n,np.asarray(c)[::-1]*[-1,1]) for n,c in ar[::-1]]
def cabeca(wb,capH,sobe=.0,n=80):
    """meia cabeca de manga de (0,0) ate (wb,-capH)"""
    return bez((0,0),(wb*.42,-.0),(wb*.52,-capH*1.0),(wb,-capH),n)
