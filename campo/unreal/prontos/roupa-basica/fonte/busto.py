import numpy as np,json
from scipy.spatial import ConvexHull
d=dict(np.load('corpo_ela.npz',allow_pickle=True));v=d['v'].astype(float).copy();W=d['W'];nm=[str(n) for n in d['nomes']]
arm=W[:,[i for i,n in enumerate(nm) if n.startswith(('upperarm','lowerarm','hand'))]].sum(1);tr=arm<.35
def volta(v,z):p=v[tr&(abs(v[:,2]-z)<.005)][:,:2];h=p[ConvexHull(p).vertices];return 100*np.linalg.norm(h-np.roll(h,1,0),axis=1).sum()
zp,zc,zq=d['z'];print('z peito,cintura,quadril',d['z']);
for z in np.arange(zp-.12,zp+.06,.01):print(round(z,3),round(volta(v,z),1),end=' | ')
print()
fr=(v[:,1]<.09)&tr;Z0,Z1=1.158,1.315;xs=np.linspace(-.13,.13,53);
def perfil(z):
    p=v[fr&(abs(v[:,2]-z)<.004)];return np.array([p[abs(p[:,0]-x)<.006][:,1].min() if (abs(p[:,0]-x)<.006).any() else np.nan for x in xs])
def enche(a):m=np.isnan(a);a[m]=np.interp(xs[m],xs[~m],a[~m]);return np.convolve(np.pad(a,3,'edge'),np.ones(7)/7,'valid')
a,b=enche(perfil(Z0)),enche(perfil(Z1));t=np.clip((v[:,2]-Z0)/(Z1-Z0),0,1);yb=np.interp(v[:,0],xs,a)*(1-t)+np.interp(v[:,0],xs,b)*t
pr=np.clip(yb-v[:,1],0,None)*fr*(v[:,2]>Z0-.01)*(v[:,2]<Z1);print('projecao cm',100*pr.max())
lo,hi=0,1
for _ in range(20):
    k=(lo+hi)/2;u=v.copy();u[:,1]+=k*pr;m=max(volta(u,z) for z in np.arange(1.19,1.29,.006))
    lo,hi=(k,hi) if m>84 else (lo,k)
v=u;print('k',k,'busto',m,'abaixo',volta(v,1.158),'projecao',100*(1-k)*pr.max());d['v']=v.astype(d['v'].dtype);np.savez('corpo_ela84.npz',**d)
