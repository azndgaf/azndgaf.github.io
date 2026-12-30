# roupa basica: solta a camiseta, refaz a malha de jogo, prende no osso e prova nas dez poses
import numpy as np,pickle,json,sys;sys.path.insert(0,'.')
from junta import *;import fecha as F_
from scipy.spatial import cKDTree
import scipy.sparse as sp
W='./';PR='campo/unreal/prontos/corpo-dos-dois/'
def nz(a):return a/(np.linalg.norm(a,axis=-1,keepdims=True)+1e-15)
def refaz(q,pecas,velhas):
    """velhas: _f antigo (com jaqueta). devolve malhas novas"""
    ant={p:pickle.load(open(f'{q}_{p}_f.pkl','rb')) for p in pecas};F_.CAM[q]=pecas;import os,shutil
    for p in pecas:shutil.copy(f'{q}_{p}_f.pkl',f'{q}_{p}_f_comjaqueta.pkl') if not os.path.exists(f'{q}_{p}_f_comjaqueta.pkl') else None
    F_.fecha(q);out={}
    for p in pecas:
        a=pickle.load(open(f'{q}_{p}_f_comjaqueta.pkl','rb'));n=pickle.load(open(f'{q}_{p}_f.pkl','rb'));m=pickle.load(open(f'{q}_{p}_m.pkl','rb'));o=[m['ordem'],n['ordem']]
        xa=m['alta']['x'];xn=n['X'][n['inv']];nn=n['N'][n['inv']];al=m['alta'];jo=m['jogo'];out[p]=dict(alta=dict(x=xn,f=n['f'],n=nn,uv=al['uv'],m=al['m']))
        # vertice leve acha os vizinhos da alta no mesmo painel, pela posicao antiga e pelo atlas
        t=cKDTree(np.c_[al['uv']*3,xa]);d,i=t.query(np.c_[jo['uv']*3,jo['x']],k=4);w=1/(d+1e-5)**2;w/=w.sum(1,keepdims=True)
        x=jo['x']+((xn-xa)[i]*w[...,None]).sum(1);k=np.round(jo['x']/5e-5).astype(np.int64);gr=cKDTree(jo['x']).query_ball_point(jo['x'],4e-4);x=np.array([x[g].mean(0) for g in gr])   # costura fechada
        F=np.asarray(jo['f']);na=al['n'];ln=nz((nn[i]*w[...,None]).sum(1));lo=(na[i]*w[...,None]).sum(1);ln=ln*np.where((lo*jo['n']).sum(1)<0,-1,1)[:,None]
        soma=np.array([ln[[h for h in g if ln[h]@ln[j]>.2]].sum(0) for j,g in enumerate(gr)]);out[p]['jogo']=dict(x=x,f=F,uv=jo['uv'],m=jo['m'],n=nz(soma))
    # normal pela propria malha soldada (a emprestada da alta virava ao contrario na axila) e axila alisada
    import axila
    for p in pecas:
        g=out[p]['jogo'];inv,X=axila.solda(g['x']);F=inv[g['f']];ok=(F[:,0]!=F[:,1])&(F[:,1]!=F[:,2])&(F[:,0]!=F[:,2])
        if p=='camiseta':
            J=json.load(open(f'osso_{q}.json'))['J'];s_=np.array(J['upperarm_l']);ax=s_+[-.005,0,-.115];d=np.linalg.norm(np.c_[abs(X[:,0]),X[:,1:]]-ax,axis=1);w=np.clip(1-d/.085,0,1);print('axila: pontos alisados',int((w>0).sum()));X=alisa(X,F[ok],10,.6*np.minimum(1,w*2))
        N=normais(X,F[ok]);k=1 if (N[inv]*g['n']).sum()>0 else -1;g['x']=X[inv];g['n']=k*N[inv]
    # o cos fica escondido: encolhe 7 mm por baixo da blusa, para nao furar em movimento
    ou=[p for p in pecas if p!='calca'][0];Y=out[ou]['jogo']['x'];t=cKDTree(Y);
    for k in('jogo','alta'):
        g=out['calca'][k];b,_=bordas(pickle.load(open(f'{q}_{ou}_f.pkl','rb'))['F']);XO=pickle.load(open(f'{q}_{ou}_f.pkl','rb'))['X'];hb=XO[np.unique(b)];hb=hb[hb[:,2]<g['x'][:,2].max()];tb=cKDTree(hb[:,:2]);alt=hb[tb.query(g['x'][:,:2])[1],2];s=np.clip((g['x'][:,2]-alt-.012)/.03,0,1);s=s*s*(3-2*s);g['x']=g['x']-g['n']*(.007*s)[:,None]*np.where((g['n']*(g['x']-[0,.1,0])*[1,1,0]).sum(1)>0,1,-1)[:,None]
    return out
BONS=dict(calca=('pelvis','spine_01','spine_02','thigh','calf','foot'),camiseta=('pelvis','spine','clavicle','upperarm','lowerarm','neck_01','thigh'),regata=('pelvis','spine','clavicle','upperarm','neck_01','thigh'),blusa=('pelvis','spine','clavicle','upperarm','neck_01'))
def pesa(q,p,x,f,corpo=None):
    d=np.load(corpo or f'corpo_{q}.npz',allow_pickle=True);nm=[str(n) for n in d['nomes']];Wc=d['W'].astype(float);ok=np.array([any(n.startswith(b) for b in BONS[p]) for n in nm])
    v=d['v'];t=cKDTree(v);dd,i=t.query(x,k=24);w=1/(dd+.006)**2;lado=np.sign(v[i][...,0])*np.sign(x[:,0])[:,None];w=w*np.where((lado<0)&(np.abs(x[:,:1])>.012),.02,1);w/=w.sum(1,keepdims=True);P=(Wc[i]*w[...,None]).sum(1)
    if p=='calca':
        J=json.load(open(f'osso_{q}.json'))['J'];
        for s in 'lr': # pe quase nao puxa a barra; ela cai da canela
            a,b=nm.index('foot_'+s),nm.index('calf_'+s);z=P[:,a]*.75;P[:,a]-=z;P[:,b]+=z
            a,b=nm.index('ball_'+s),nm.index('calf_'+s);P[:,b]+=P[:,a];P[:,a]=0
    P[:,~ok]=0;P/=P.sum(1,keepdims=True)+1e-12
    # alisa na malha soldada
    k=np.round(x*1e4).astype(np.int64);_,u,inv=np.unique(k,axis=0,return_index=True,return_inverse=True);inv=inv.ravel();g=inv[f];e=np.r_[g[:,[0,1]],g[:,[1,2]],g[:,[2,0]]];e=np.r_[e,e[:,::-1]];n=len(u);A=sp.csr_matrix((np.ones(len(e)),(e[:,0],e[:,1])),(n,n));A.data[:]=1;A=sp.diags(1/np.maximum(np.asarray(A.sum(1)).ravel(),1))@A;Q=P[u]
    for _ in range(14 if len(x)<8000 else 60):Q=.5*Q+.5*(A@Q)
    P=Q[inv]
    if p in('camiseta','regata'): # embaixo da cintura anda junto com a calca: mesmo peso, nao cruza
        r=pickle.load(open(f'{q}_basico.pkl','rb'))['calca']['jogo'];Pc,_=pesa(q,'calca',r['x'],r['f'],corpo);t2=cKDTree(r['x']);dd,i=t2.query(x,k=6);w=1/(dd+.004)**2;w/=w.sum(1,keepdims=True);zc=r['x'][:,2].max();a=np.clip((zc+.01-x[:,2])/.10,0,1);a=(a*a*(3-2*a))[:,None];P=P*(1-a)+(Pc[i]*w[...,None]).sum(1)*a
    o=np.argsort(-P,1)[:,4:];np.put_along_axis(P,o,0,1);P/=P.sum(1,keepdims=True);return P,nm
def esconde(q,corpo,folga=.030):
    """True na pele que some: dentro da roupa e longe da borda dela (barra, gola, manga, boca da calca)"""
    import os
    R=pickle.load(open(f'{q}_basico.pkl','rb'));d=np.load(corpo,allow_pickle=True);v=d['v'].astype(float);some=np.zeros(len(v),bool)
    for p in R:
        a=pickle.load(open(f'{q}_{p}_f.pkl','rb'));X,F=a['X'],a['F'];N=normais(X,F);b,_=bordas(F);bd=np.zeros(len(X),bool);bd[np.unique(b)]=1;dd,i=cKDTree(X).query(v,k=6);den=(((X[i]-v[:,None])*N[i]).sum(2)>-.002).mean(1)>.5;lado=np.sign(X[i[:,0],0])*np.sign(v[:,0])>-1;db=cKDTree(X[np.unique(b)]).query(v)[0]
        k=(dd[:,0]<.085)&den&(db>(.048 if p=='regata' else folga))&~bd[i[:,0]]
        if p=='calca':k|=(v[:,2]>.25)&(v[:,2]<X[:,2].max()-folga)&(np.array([n.startswith(('pelvis','thigh','calf','spine')) for n in map(str,d['nomes'])])[np.argmax(d['W'],1)])
        some|=k
    J=json.load(open(f'osso_{q}.json'))['J'];pe=np.array([n.startswith(('foot','ball')) for n in map(str,d['nomes'])])[np.argmax(d['W'],1)];some|=pe&(v[:,2]<J['foot_l'][2]-.018);return some
def poses(q):
    j=json.load(open(PR+f'{q}_dez_poses.json'));return j
if __name__=='__main__':
    q=sys.argv[1];R=refaz(q,['calca','camiseta'] if q=='ele' else ['calca','regata'],None);pickle.dump(R,open(f'{q}_basico.pkl','wb'))
