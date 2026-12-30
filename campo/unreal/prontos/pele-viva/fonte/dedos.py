"""eixos: por dedo, linha do centro, distância da ponta s (cm), ângulo em volta th (0 = dorso)"""
import numpy as np
from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import dijkstra
z=np.load('/tmp/pv/braco0.npz'); X=z['X']*100; F=z['F']
nor=lambda a:a/np.maximum(np.linalg.norm(a,axis=-1,keepdims=True),1e-9)
n=np.cross(X[F[:,2]]-X[F[:,0]],X[F[:,3]]-X[F[:,1]]); N=np.zeros_like(X); [np.add.at(N,F[:,i],n) for i in range(4)]; N=nor(N)
e=np.r_[F[:,[0,1]],F[:,[1,2]],F[:,[2,3]],F[:,[3,0]]]; w=np.linalg.norm(X[e[:,0]]-X[e[:,1]],axis=1); G=coo_matrix((w,(e[:,0],e[:,1])),shape=(len(X),)*2).tocsr()
TIP=dict(polegar=55901,indicador=702,medio=4292,anelar=48937,minimo=8998); LEN=dict(polegar=6.0,indicador=7.6,medio=8.4,anelar=7.8,minimo=6.2)
C={}; 
for k,t in TIP.items():
    d=dijkstra(G,directed=False,indices=t); P=[]
    for s in np.arange(1.2,LEN[k],.25):
        r=abs(d-s)<.12; Q=X[r]
        if len(Q)<8: continue
        P.append(Q.mean(0) if np.ptp(Q@nor(X[t]-Q.mean(0)))<9 else P[-1])
    P=np.array(P); 
    # estica a linha até a ponta
    d0=nor(P[0]-P[2]); P=np.r_[[X[t]],[P[0]+d0*.55],P]; C[k]=(P,d); print(k,len(P),np.linalg.norm(np.diff(P,axis=0),axis=1).sum().round(2),P[-1].round(1), 'raio base',np.linalg.norm(X[abs(d-LEN[k]+.5)<.1]-P[-3],axis=1).mean().round(2))
np.savez('/tmp/pv/linhas.npz',**{k:v[0] for k,v in C.items()},**{'d_'+k:v[1] for k,v in C.items()},N=N)
