"""Fios -> Alembic: python3 exporta_groom.py ela|ele pasta. Centímetros, eixos da Unreal (x igual, y = frente, z = alto), origem no meio dos olhos, pose neutra."""
import numpy as np,sys,subprocess,os
from scipy.spatial import cKDTree
n,pasta,modo=sys.argv[1:4];T=os.environ.get('FIOS','/home/claude/tmp/ret/');f=np.load(T+f'fios_{n}_{modo}.npz');L=np.load(f'/home/claude/tmp/{n}_leve.npz');uv=np.zeros((len(L['V']),2));uv[L['T'].ravel()]=L['U'].reshape(-1,2);KV=cKDTree(L['V']);PELO=np.array([.022,.013,.0085]) if n=='ela' else np.array([.018,.0115,.008]);ps={'cabelo':13 if n=='ela' else 7,'solto':18,'curto':8}
AR=dict(cabelo_seco=dict(cabelo_seco=['cabelo','curto'])).get('cabelo_'+modo) or (dict(cabelo_umido=['cabelo','curto']) if modo=='umido' else {'barba_curta':['barba','bigode']} if modo=='barba' else {'cilio':['cilio_cima','cilio_baixo'],'sobrancelha':['sobrancelha']})
for arq,gs in AR.items():
    with open('/tmp/g.bin','wb') as o:
        np.array([len(gs)],'i4').tofile(o)
        for j,g in enumerate(gs):
            P=f[g+'_P'].astype(float);m,k,_=P.shape;sel=slice(None);gr=1.
            q=min(k,dict(cabelo=22 if n=='ela' else 13,curto=10).get(g,k))
            if q<k:       # menos pontos, mesmos lugares na raiz e na ponta
                a=np.linspace(0,k-1,q);i=np.floor(a).astype(int).clip(0,k-2);w=(a-i)[None,:,None];P=P[:,i]*(1-w)+P[:,i+1]*w;k=q
            t=np.linspace(0,1,k)[None]**1.5;W=2*(gr*f[g+'_r0'][sel][:,None]*(1-t)+gr*f[g+'_r1'][sel][:,None]*t);_,i=KV.query(P[:,0]);C=f[g+'_cor'] if g+'_cor' in f.files else PELO*f[g+'_tom'][sel][:,None]
            nome=g.encode().ljust(32,b'\0');o.write(nome);np.array([m,k,j],'i4').tofile(o);np.stack([P[...,0],P[...,2],P[...,1]],-1).astype('f4').tofile(o);W.astype('f4').tofile(o);uv[i].astype('f4').tofile(o);C.astype('f4').tofile(o)
    s=f'{pasta}/{n}_{arq}.abc';print(subprocess.run([T+'grava_groom' if os.path.exists(T+'grava_groom') else './grava_groom','/tmp/g.bin',s],capture_output=True,text=True).stdout.strip(),'->',s,round(os.path.getsize(s)/1e6,1),'MB')
