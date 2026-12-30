"""fios.npz -> .bin -> Alembic no esquema de groom da Unreal. python3 exporta.py fios.npz saida.abc
cm; x lado (+ esquerda dela), y frente, z alto; origem entre os olhos."""
import numpy as np,sys,subprocess,os
f=np.load(sys.argv[1]);G=[('guia',['guia'],0,1,24),('massa',['massa','penugem'],0,0,30),('solto',['solto'],1,0,30)]
def pontos(P,k):
    a=np.linspace(0,P.shape[1]-1,k);i=np.minimum(a.astype(int),P.shape[1]-2);w=(a-i)[None,:,None];return P[:,i]*(1-w)+P[:,i+1]*w
with open('g.bin','wb') as o:
    np.array([len(G)],'i4').tofile(o)
    for nome,ps,gid,guia,k in G:
        P=np.concatenate([pontos(f[p+'_P'],k) for p in ps]);n=len(P);r=np.concatenate([f[p+'_r'] for p in ps]);cl=np.concatenate([f[p+'_t'] for p in ps]);m=np.concatenate([f[p+'_m'] for p in ps]);t=np.linspace(0,1,k)[None]
        W=200*r[:,None]*(.88+.12*np.minimum(1,t*8))*(1-.62*np.clip((t-.35)/.65,0,1)**1.4)
        Q=np.stack([P[...,0],-P[...,1],P[...,2]],-1)*100;d=Q[:,0]-[0,-7.5,2.];d/=np.linalg.norm(d,axis=1,keepdims=True);uv=np.stack([.5+np.arctan2(d[:,0],d[:,1])/(2*np.pi),.5+np.arcsin(d[:,2])/np.pi],1)
        cor=np.array([.030,.0155,.0088])*np.exp(5*cl)[:,None]
        m=m if nome!='massa' else np.where(m>=10**6,10**6+m,m);_,m=np.unique(m,return_inverse=True)
        o.write(nome.encode().ljust(32,b'\0'));np.array([n,k,gid,guia],'i4').tofile(o)
        for x in(Q,W,uv,cor): x.astype('f4').tofile(o)
        m.astype('i4').tofile(o);print(nome,n,'x',k,'| mechas',m.max()+1,'| diametro mm no meio',(W[:,k//2]*10).mean().round(3),'| comprimento cm',np.percentile(np.linalg.norm(np.diff(Q,axis=1),axis=2).sum(1),[5,50,95]).round(1))
print(subprocess.run(['./grava_groom','g.bin',sys.argv[2]],capture_output=True,text=True));print(round(os.path.getsize(sys.argv[2])/1e6,1),'MB')
