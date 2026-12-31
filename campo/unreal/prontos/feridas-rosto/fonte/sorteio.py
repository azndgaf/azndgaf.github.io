# sorteia milhares de brigas e conta o estrago: a régua é a luta sem luva (282 lutadores, PubMed 34380362)
import numpy as np
r=np.random.default_rng(1)
def nova(n,base,st=16,Kl=.30,K=.24,cf=.50,am=0.):
    q=dict(super=.55,maca=.20,labio=.45,testa=.12,queixo=.08,boch=.02,ponte=.45,ponta=.04); loc=list(['ponte','ponta','super','maca','labio','testa','queixo','boch']); pl=[.06,.07,.10,.17,.12,.13,.15,.20]; c=vz=k=0
    for _ in range(n):
        L=r.choice(loc,p=pl); F=base*r.choice([.68,1.,1.08],p=[.5,.3,.2])*K*np.clip(r.beta(1.6,2.2)*1.1+am,.2,1)
        if L in('ponte','ponta'):
            a=r.random()**2; Fo=616*(1-Kl*a)*(.92 if L=='ponte' else 1.25); pq=1/(1+np.exp(-(F/Fo-1)*st)); pv=(.06+.40*min(F/616,1)+.15*vz)*(.7 if L=='ponte' else 1.25)
            if r.random()<pq: k=1
            elif r.random()<pv: vz=1
        if r.random()<min(F/900,1)*q[L]*cf: c+=1
    return c,vz,k
for K,cf in((.21,.38),):
    print(K,cf)
    for nome,n,b,am in(('lutador, sem luva, 25 socos',25,2425,0),('rua, sabe se defender, 10',10,1300,0),('rua, nao sabe se defender, 10',10,1300,.45),('rua, soco de lutador em quem nao sabe, 6',6,2425,.45)):
        X=np.array([nova(n,b,18,.30,K,cf,am) for _ in range(6000)]); print('  ',nome,'| corte %.0f%% | vasinho %.0f%% | quebrou %.1f%%'%((X[:,0]>0).mean()*100,X[:,1].mean()*100,X[:,2].mean()*100))
