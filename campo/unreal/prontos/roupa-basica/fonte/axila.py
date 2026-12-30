import numpy as np,pickle,sys
from scipy.spatial import cKDTree
from junta import bordas
def solda(x,tol=2e-4):
    g=np.arange(len(x))
    for i,j in sorted(cKDTree(x).query_pairs(tol)):
        a,b=g[i],g[j]
        if a!=b:g[g==max(a,b)]=min(a,b)
    u,inv=np.unique(g,return_inverse=True);return inv,np.array([x[inv==k].mean(0) for k in range(len(u))])
def aneis(F):
    b,_=bordas(F);import collections;v=collections.defaultdict(list)
    for a,c in b:v[a].append(c);v[c].append(a)
    vis=set();L=[]
    for s in v:
        if s in vis:continue
        p=[s];c=[];vis.add(s)
        while p:
            q=p.pop();c.append(q)
            for r in v[q]:
                if r not in vis:vis.add(r);p.append(r)
        L.append(c)
    return L
if __name__=='__main__':
    for q,p in(('ele','camiseta'),('ela','regata'),('ele','calca'),('ela','calca')):
        r=pickle.load(open(f'{q}_basico.pkl','rb'))[p]['jogo'];inv,X=solda(r['x']);F=inv[r['f']];F=F[(F[:,0]!=F[:,1])&(F[:,1]!=F[:,2])&(F[:,0]!=F[:,2])];L=aneis(F);print(q,p,[(len(c),(100*X[c].mean(0)).round(0).tolist(),round(100*np.ptp(X[c],0).max(),1)) for c in sorted(L,key=len,reverse=True)][:16])
