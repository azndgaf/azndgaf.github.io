"""Fios -> groom Alembic. python3 exporta.py fios.npz saida.abc ela|ele [medida.json]. cm, eixos da Unreal (x lado, y frente, z alto), origem no meio dos olhos.
Com medida.json (de mede_cranio.py) cada fio desloca junto com o couro debaixo dele: a raiz cai no crânio medido e o penteado mantém a forma."""
import numpy as np,sys,subprocess,os,json
from scipy.spatial import cKDTree
ar,sai,n=sys.argv[1:4];med=sys.argv[4] if len(sys.argv)>4 else None;T='/home/claude/tmp/ret/';f=np.load(ar);b=np.load(T+f'base_{n}.npz');Q=b['Q'].astype(float);Q=Q[Q[:,1]>-15]
def raio(P):      # do centro (7,5 cm atrás dos olhos) até o couro da base, 24 giros x 13 alturas
    C=np.array([0,0,-7.5]);D=[];U=P-C
    for i in range(24):
        for j in range(13):
            a,e=np.radians(i*15),np.radians(-20+j*9);d=np.array([np.cos(e)*np.sin(a),np.sin(e),np.cos(e)*np.cos(a)]);t=U@d;ok=((U*U).sum(1)-t*t<.8)&(t>0);D.append(t[ok].max() if ok.any() else np.nan)
    return np.array(D).reshape(24,13)
def bil(M,P):
    U=P-np.array([0,0,-7.5]);a=(np.degrees(np.arctan2(U[...,0],U[...,2]))%360)/15;e=(np.degrees(np.arctan2(U[...,1],np.hypot(U[...,0],U[...,2])))+20)/9;e=np.clip(e,0,11.999);i=np.floor(a).astype(int)%24;j=e.astype(int);u=a-np.floor(a);v=e-j;k=(i+1)%24;return (M[i,j]*(1-u)+M[k,j]*u)*(1-v)+(M[i,j+1]*(1-u)+M[k,j+1]*u)*v
def assenta(P,arq):
    j=json.load(open(arq));M=np.array(j['cm'],float).reshape(24,13);R=raio(Q);M=np.where(M<4,np.nan,M);dl=M-R
    for _ in range(40):      # buraco da medida: média dos vizinhos
        fa=np.isnan(dl)
        if not fa.any(): break
        v=np.stack([np.roll(dl,1,0),np.roll(dl,-1,0),np.c_[dl[:,:1],dl[:,:-1]],np.c_[dl[:,1:],dl[:,-1:]]]);m=np.nansum(v,0)/np.maximum((~np.isnan(v)).sum(0),1);dl=np.where(fa&(~np.isnan(v)).any(0),m,dl)
    dl=(np.roll(dl,1,0)+2*dl+np.roll(dl,-1,0))/4;U=P-np.array([0,0,-7.5]);return P+U/(np.linalg.norm(U,axis=-1,keepdims=True)+1e-6)*bil(dl,P)[...,None]
if __name__=='__main__':
    L=np.load(f'/home/claude/tmp/{n}_leve.npz');uv=np.zeros((len(L['V']),2));uv[L['T'].ravel()]=L['U'].reshape(-1,2);KV=cKDTree(L['V']);gs=[k[:-2] for k in f.files if k.endswith('_P')];PT=dict(cabelo=int(os.environ.get('PT','16')),solto=9,curto=5)
    with open('/tmp/g3.bin','wb') as o:
        np.array([len(gs)],'i4').tofile(o)
        for j,g in enumerate(gs):
            P=f[g+'_P'].astype(float);P0=P[:,0].copy();P=assenta(P,med) if med else P;m,k,_=P.shape;q=min(k,PT.get(g,k))
            if q<k: a=np.linspace(0,k-1,q);i=np.floor(a).astype(int).clip(0,k-2);w=(a-i)[None,:,None];P=P[:,i]*(1-w)+P[:,i+1]*w;k=q
            t=np.linspace(0,1,k)[None]**1.5;W=2*(f[g+'_r0'][:,None]*(1-t)+f[g+'_r1'][:,None]*t);_,i=KV.query(P0);C=np.clip(np.array([.0125,.0072,.0048])*f[g+'_tom'][:,None],0,1);o.write(g.encode().ljust(32,b'\0'));np.array([m,k,j],'i4').tofile(o);np.stack([P[...,0],P[...,2],P[...,1]],-1).astype('f4').tofile(o);W.astype('f4').tofile(o);uv[i].astype('f4').tofile(o);C.astype('f4').tofile(o)
    print(subprocess.run([T+'grava_groom','/tmp/g3.bin',sai],capture_output=True,text=True).stdout.strip(),'->',sai,round(os.path.getsize(sai)/1e6,1),'MB')
