"""Fios -> groom Alembic. python3 exporta.py fios.npz saida.abc ela|ele [medida.json]. cm, eixos da Unreal (x lado, y frente, z alto), origem no meio dos olhos.
Com medida.json (de mede_cranio.py): acha tamanho e lugar da cabeça, leva o cabelo para lá, corrige o que sobra e grava já no espaço da malha do MetaHuman."""
import numpy as np,sys,subprocess,os,json
from scipy.spatial import cKDTree
ar,sai,n=sys.argv[1:4];med=sys.argv[4] if len(sys.argv)>4 else None;T='/home/claude/tmp/ret/';f=np.load(ar);b=np.load(T+f'base_{n}.npz');Q=b['Q'].astype(float);Q=Q[Q[:,1]>-15]
def raio(P):      # do centro (7,5 cm atrás dos olhos) até o couro da base, 24 giros x 13 alturas
    C=np.array([0,0,-7.5]);D=[];U=P-C
    for i in range(24):
        for j in range(13):
            a,e=np.radians(i*15),np.radians(-20+j*9);d=np.array([np.cos(e)*np.sin(a),np.sin(e),np.cos(e)*np.cos(a)]);t=U@d;ok=((U*U).sum(1)-t*t<.8)&(t>0);D.append(t[ok].max() if ok.any() else np.nan)
    return np.array(D).reshape(24,13)
def encaixe(arq):
    """acha tamanho e posição da cabeça medida (o olho do json é estimativa do medidor) e o que sobra em cada direção"""
    from scipy.optimize import least_squares
    from scipy.ndimage import gaussian_filter
    j=json.load(open(arq));M=np.array(j['cm'],float).reshape(24,13);M=np.where(M<4,np.nan,M);C=np.array([0,0,-7.5]);b_=np.radians(-20+9*np.arange(13));w=np.ones((24,13));w[:,:2]=.15;w[4:9,:4]=.1;w[16:21,:4]=.1      # orelha, nariz e nuca pesam pouco
    w*=np.cos(b_)[None]**.5;passa=lambda P,q:(P-C)*q[:3]+C+[0,q[3],q[4]];Q0=Q[::2]
    def raio_(P):
        U=P-C;D=np.full((24,13),np.nan)
        for i in range(24):
            for k in range(13): a=np.radians(i*15);e=b_[k];d=np.array([np.cos(e)*np.sin(a),np.sin(e),np.cos(e)*np.cos(a)]);t=U@d;p=(U*U).sum(1)-t*t;h=np.exp(-p/.18)*(t>0)*np.exp((t-t[(p<.6)&(t>0)].max() if ((p<.6)&(t>0)).any() else 0)*3);D[i,k]=(h*t).sum()/(h.sum()+1e-9)
        return D
    f_=lambda q:np.nan_to_num(np.r_[((raio_(passa(Q0,q))-M)*w).ravel(),(q[:3]-1)*6,(q[0]-q[1])*4,q[3]*(6. if 'FACIAL' in str(j.get('olho')) else .6)]);r=least_squares(f_,[1,1,1,0,-1.],diff_step=.004,loss='soft_l1',f_scale=.4,max_nfev=14);q=r.x;dl=M-raio_(passa(Q0,q));dl=np.where(np.isnan(dl),0,dl);dl[:,:2]*=.3;dl[4:9,:4]*=.2;dl[16:21,:4]*=.2;dl=np.clip(dl,-1.2,1.2);dl=(dl+dl[(-np.arange(24))%24])/2;dl=gaussian_filter(dl,(.7,.5),mode=('wrap','nearest'))
    print('encaixe: escala x %.3f y %.3f z %.3f | olho %.2f cm acima e %.2f cm à frente do palpite | sobra média %.2f cm'%(*q,np.abs(dl).mean()));return dict(q=q,dl=dl,C=C,passa=passa,olho=np.array([0,j['olho_z']+q[4-1]+0.,j['olho_frente']+q[4]]))
def assenta(P,E):
    """quadro do olho estimado -> fio sobre o crânio medido, origem no olho de verdade"""
    from scipy.ndimage import map_coordinates
    q=E['q'];s=P.shape;P1=E['passa'](P.reshape(-1,3),np.r_[q[:3],q[3:]]);U=P1-E['C'];n_=np.linalg.norm(U,axis=1,keepdims=True)+1e-6;a=(np.degrees(np.arctan2(U[:,0],U[:,2]))%360)/15;e=np.clip((np.degrees(np.arcsin(U[:,1]/n_[:,0]))+20)/9,0,12);dl=np.r_[E['dl'][-4:],E['dl'],E['dl'][:4]];k=map_coordinates(dl,[a+4,e],order=3,mode='nearest');polo=E['dl'][:,-1].mean();t=np.clip((e-11)/1.2,0,1);k=k*(1-t)+polo*t;return (P1+U/n_*k[:,None]-[0,q[3],q[4]]).reshape(s)
if __name__=='__main__':
    E=encaixe(med) if med else None;G_=f'/tmp/g{os.getpid()}.bin'
    L=np.load(f'/home/claude/tmp/{n}_leve.npz');uv=np.zeros((len(L['V']),2));uv[L['T'].ravel()]=L['U'].reshape(-1,2);KV=cKDTree(L['V']);gs=[k[:-2] for k in f.files if k.endswith('_P')];PT=dict(cabelo=int(os.environ.get('PT','16')),solto=9,curto=int(os.environ.get('PC','5')))
    with open(G_,'wb') as o:
        np.array([len(gs)],'i4').tofile(o)
        for j,g in enumerate(gs):
            f_=float(os.environ.get('FR','1')) if g!='solto' else 1.;sl=np.random.default_rng(3).random(len(f[g+'_P']))<f_;P=f[g+'_P'][sl].astype(float);P0=P[:,0].copy();P=assenta(P,E)+E['olho'] if med else P;m,k,_=P.shape;q=min(k,PT.get(g,k))
            if q<k: a=np.linspace(0,k-1,q);i=np.floor(a).astype(int).clip(0,k-2);w=(a-i)[None,:,None];P=P[:,i]*(1-w)+P[:,i+1]*w;k=q
            t=np.linspace(0,1,k)[None]**1.5;W=2*(f[g+'_r0'][sl][:,None]*(1-t)+f[g+'_r1'][sl][:,None]*t)/f_**.5;_,i=KV.query(P0);C=np.clip(f[g+'_cor'][sl] if g+'_cor' in f.files else np.array([.0125,.0072,.0048])*f[g+'_tom'][sl][:,None],0,1);o.write(g.encode().ljust(32,b'\0'));np.array([m,k,j],'i4').tofile(o);np.stack([P[...,0],P[...,2],P[...,1]],-1).astype('f4').tofile(o);W.astype('f4').tofile(o);uv[i].astype('f4').tofile(o);C.astype('f4').tofile(o)
    print(subprocess.run([T+'grava_groom',G_,sai],capture_output=True,text=True).stdout.strip(),'->',sai,round(os.path.getsize(sai)/1e6,1),'MB');os.remove(G_)
