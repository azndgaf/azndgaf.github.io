"""Fios -> Alembic: python3 exporta_groom.py ela|ele pasta. Centímetros, eixos da Unreal (x igual, y = frente, z = alto), origem no meio dos olhos, pose neutra."""
import numpy as np,sys,subprocess,os
from scipy.spatial import cKDTree
n,pasta=sys.argv[1:3];T=os.environ.get('FIOS','/home/claude/tmp/ret/');f=np.load(T+f'fios_{n}.npz');L=np.load(f'/home/claude/tmp/{n}_leve.npz');uv=np.zeros((len(L['V']),2));uv[L['T'].ravel()]=L['U'].reshape(-1,2);KV=cKDTree(L['V']);PELO=np.array([.022,.013,.0085]) if n=='ela' else np.array([.018,.0115,.008]);ps={'cabelo':13 if n=='ela' else 7,'solto':18,'curto':8}
AR=dict(cabelo=['cabelo','solto','curto'],sobrancelha_cilio=['sobrancelha','cilio'],penugem=['penugem'])
if n=='ele': AR.update(cabelo=['cabelo','curto'],barba=['barba'])
for arq,gs in AR.items():
    with open('/tmp/g.bin','wb') as o:
        np.array([len(gs)],'i4').tofile(o)
        for j,g in enumerate(gs):
            P=f[g+'_P'].astype(float);m,k,_=P.shape;sel=slice(None);gr=1.
            if n=='ela' and g=='cabelo':      # 22 pontos na cabeça, 19 no rabo: menos fios, mais grossos, e a cabeça continua redonda
                sel=np.sort(np.random.default_rng(1).choice(m,43000,replace=False));gr=1.2;P=P[sel];q0=np.r_[np.linspace(0,21,16),np.linspace(21,40,9)[1:]];i=np.floor(q0).astype(int).clip(0,k-2);w=(q0-i)[None,:,None];P=P[:,i]*(1-w)+P[:,i+1]*w;m,k,_=P.shape
                b=np.load(T+'base_ela.npz');Kq=cKDTree(b['Q'])
                for _ in range(3):
                    A=P[:,:16];M=(A[:,1:]+A[:,:-1])/2;e,i=Kq.query(M.reshape(-1,3),workers=2);d=((M.reshape(-1,3)-b['Q'][i])*b['N'][i]).sum(1).reshape(m,15);fo=np.maximum(0,.035-d)[...,None]*b['N'][i].reshape(m,15,3)*(e.reshape(m,15)<1.5)[...,None];A[:,1:]+=fo*.6;A[:,1:-1]+=fo[:,1:]*.6
                A=P[:,:16];M=(A[:,1:]+A[:,:-1])/2;e,i=Kq.query(M.reshape(-1,3));d=((M.reshape(-1,3)-b['Q'][i])*b['N'][i]).sum(1).reshape(m,15);print('meio do trecho dentro do couro:',round((d[:,1:]<0).mean()*100,2),'%, pior',d[:,1:].min().round(3),'cm')
            if n=='ele' and g=='cabelo': sel=np.sort(np.random.default_rng(1).choice(m,60000,replace=False));gr=1.1;P=P[sel];m=len(P)
            q=3 if g=='penugem' else k if n=='ela' and g=='cabelo' else ps.get(g,k) if k>12 or g=='curto' else k;q=min(q,k)
            if q<k:       # menos pontos, mesmos lugares na raiz e na ponta
                a=np.linspace(0,k-1,q);i=np.floor(a).astype(int).clip(0,k-2);w=(a-i)[None,:,None];P=P[:,i]*(1-w)+P[:,i+1]*w;k=q
            t=np.linspace(0,1,k)[None]**1.5;W=2*(gr*f[g+'_r0'][sel][:,None]*(1-t)+gr*f[g+'_r1'][sel][:,None]*t);_,i=KV.query(P[:,0]);C=PELO*f[g+'_tom'][sel][:,None]*(np.array([18,16,14]) if g=='penugem' else 1)
            nome=g.encode().ljust(32,b'\0');o.write(nome);np.array([m,k,j],'i4').tofile(o);np.stack([P[...,0],P[...,2],P[...,1]],-1).astype('f4').tofile(o);W.astype('f4').tofile(o);uv[i].astype('f4').tofile(o);C.astype('f4').tofile(o)
    s=f'{pasta}/{n}_{arq}.abc';print(subprocess.run([T+'grava_groom' if os.path.exists(T+'grava_groom') else './grava_groom','/tmp/g.bin',s],capture_output=True,text=True).stdout.strip(),'->',s,round(os.path.getsize(s)/1e6,1),'MB')
