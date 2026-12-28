from lab import *
import pickle
z=np.load('/home/claude/tmp/monta.npz'); K=pickle.load(open('/home/claude/tmp/monta.pkl','rb')); nB=int(z['nB'])
T=np.concatenate([z['T_cab'],z['T_cor']])
def olhoesf(P):
    n=len(P)-4; o=[]; t=[]; b=0
    for k in (0,1):
        c=P[n+k]; r=np.linalg.norm(P[n+2+k]-c); u,v=np.meshgrid(np.linspace(0,2*np.pi,33),np.linspace(0,np.pi,17)); q=np.stack([np.sin(v)*np.cos(u),np.sin(v)*np.sin(u),np.cos(v)],-1).reshape(-1,3)*r+c
        for i in range(16):
            for j in range(32): a=i*33+j; t+=[[b+a,b+a+33,b+a+1],[b+a+1,b+a+33,b+a+34]]
        o.append(q); b+=len(q)
    return np.concatenate(o),np.array(t)
def pessoa(mac,A={},ide={},exp={}):
    D=z['baseT'].copy()
    for k,wt in K['refM']: D-=wt*K['mac'][k]
    for k,x in mac.items(): D+=x*K['mac'][k]
    for k,x in A.items(): D+=abs(x)*K['A'][k][0 if x<0 else 1]
    for k,x in ide.items(): D+=x*K['ide'][k]
    for k,x in exp.items(): D+=x*K['exp'][k]
    return D
def mostra(P,az=0,extra=True,**k):
    E,tE=olhoesf(P); Q=np.concatenate([P[:nB],E]); t=[T,tE+nB]
    if extra: t+=[z['T_dentes'],z['T_lingua'],z['T_boca']]
    cor=np.full((len(Q),3),.75); cor[nB:]=.95
    return foto(Q,np.concatenate(t),az,cor=cor,**k)
