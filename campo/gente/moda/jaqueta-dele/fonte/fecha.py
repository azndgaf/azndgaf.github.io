import sys;from junta import *;from molde import Campo
from veste import Corpo
def costura_peso(d,larg=.02):
    b=np.unique(d['cs'].ravel());t=cKDTree(d['X'][d['inv'][b]]);q=t.query(d['X'])[0];return np.clip(1-q/larg,0,1)
CAM=dict(ele=['calca','camiseta','jaqueta'],ela=['regata','calca','jaqueta'])
FO=dict(calca=.0032,camiseta=.0022,regata=.0018,jaqueta=.004)
def fecha(n):
    c=Corpo(n);ordem=[p for p in CAM[n] if __import__('os').path.exists(f'{n}_{p}.pkl')];D={p:carrega(f'{n}_{p}') for p in ordem}
    for p,d in D.items():
        w=costura_peso(d,.03 if p=='calca' else .012);X=d['X']
        X=alisa(X,d['F'],3,np.full(len(X),.6))
        if p=='jaqueta' and n=='ele':X=alisa(X,d['F'],9,np.full(len(X),.62))
        X=alisa(X,d['F'],14 if p=='calca' else 3,w*.95);d['X']=X
    for i in range(len(ordem)-2,-1,-1):
        for j in range(len(ordem)-1,i,-1):
            a,b=D[ordem[i]],D[ordem[j]]
            if ordem[i]=='calca' and ordem[j]=='jaqueta' and 0:continue
            X=a['X'];fx,ff=b['X'],b['F'];X,t=dentro(X,fx,ff,FO[ordem[j]]);a['X']=X;print(n,ordem[i],'<',ordem[j],'corrigidos',t)
    K=Campo(c.v,c.f,c=.003)
    from scipy.ndimage import map_coordinates
    for p,d in D.items():
        # nada entra na pele
        for _ in range(4):
            q=((d['X']-K.o)/K.c).T;s=map_coordinates(K.d,q,order=1);g=np.array([map_coordinates(np.gradient(K.d,axis=k),q,order=1) for k in range(3)]).T if _==0 else g
            g/=np.linalg.norm(g,axis=1)[:,None]+1e-12;m=s<.0012;d['X'][m]+=g[m]*(.0012-s[m]+1e-4)[:,None]
        print(p,'dentro da pele',int(m.sum()),'min mm',1000*s.min());d['N']=normais(d['X'],d['F']);pickle.dump(d,open(f'{n}_{p}_f.pkl','wb'))
if __name__=='__main__':
    for n in sys.argv[1:]:fecha(n)
