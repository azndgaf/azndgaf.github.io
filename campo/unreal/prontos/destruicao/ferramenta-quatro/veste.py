# leva o resultado dos nos para a malha de verdade. python3 veste.py -- resultado.bin angulo saida.png [amostras]
import bpy,sys,numpy as np,bmesh,math; from comum import *; from scipy.spatial import cKDTree; from mathutils import Vector
Z=np.load(W+'/carro.npz'); P0=Z['P']; G=Z['G']; nomes=list(Z['nomes']); M=Z['M']
def le(f):
    b=open(f,'rb').read(); n=np.frombuffer(b,'i4',1)[0]; p=np.frombuffer(b,'f4',n*3,4).reshape(-1,3).astype(float); return p
def prepara(P1,caso=''):
    # tira o movimento do carro inteiro: alinha pela parte que menos deformou (cabine/traseira, por minimos quadrados com pesos)
    w=M.copy(); 
    for _ in range(6):
        c0=(P0*w[:,None]).sum(0)/w.sum(); c1=(P1*w[:,None]).sum(0)/w.sum(); U,S,Vt=np.linalg.svd(((P0-c0)*w[:,None]).T@(P1-c1)); d=np.sign(np.linalg.det(Vt.T@U.T)); Rr=Vt.T@np.diag([1,1,d])@U.T; Q=(P1-c1)@Rr+c0; e=np.linalg.norm(Q-P0,axis=1); w=M/(1+(e/.015)**2)
    # o balanco do bico em relacao a cabine: a suspensao segura quase todo
    y0,y1=Z['lim']; k=np.isin(G,[i for i,x in enumerate(nomes) if x.startswith(('parachoque_f','v_trav_f','v_long_f'))])&(P0[:,1]<y1+.6); L=(Q-P0)[k,2].mean(); Q[:,2]-=.8*L*np.clip((y0-P0[:,1])/(y0-y1-.3),0,1)**1.2
    # a ponta do carro que nao apanhou so tremeu: volta ao lugar (capo nao salta em batida atras)
    y,z=P0[:,1],P0[:,2]; sobe=lambda v,a,b:np.clip((v-a)/(b-a),0,1); g=np.ones(len(P0)); r=y.max()-.9
    if not caso.endswith('teto') and caso.startswith(('frente','quina','poste','paralama')): g=1-sobe(y,.3,r)
    if caso.startswith(('tras','roda_tras')): g=sobe(y,y0,.4)
    if caso.startswith('porta'): g=sobe(y,y0-.75,y0-.25)*(1-sobe(y,r,r+.5))
    if caso=='capotou': g=sobe(z,.55,.95)*sobe(y,y0-.35,y0+.05)*(1-sobe(y,r+.05,r+.45))
    Q=P0+(Q-P0)*g[:,None]
    return Q,np.linalg.norm(Q-P0,axis=1)
def gradiente(Q,viz=10):
    # deformacao local de cada no (F) por minimos quadrados com os vizinhos da mesma peca
    F=np.tile(np.eye(3),(len(P0),1,1))
    for g in range(len(nomes)):
        I=np.where(G==g)[0]
        if len(I)<6: continue
        T=cKDTree(P0[I]); d,j=T.query(P0[I],k=min(viz,len(I))); a=P0[I][j]-P0[I][:,None]; b=Q[I][j]-Q[I][:,None]; w=np.exp(-(d/.085)**2)[...,None]; C=np.einsum('nki,nkj->nij',a*w,a)+np.eye(3)*2.5e-5; D=np.einsum('nki,nkj->nij',b*w,a)+np.eye(3)*2.5e-5; F[I]=D@np.linalg.inv(C)
        U,S,Vt=np.linalg.svd(F[I]); S=np.clip(S,.35,1.25); F[I]=(U*S[:,None])@Vt
    return F
DE={**{f'vidro_l{i}':v for i,v in enumerate(FICHA['vidros'])},'tampao':'malas','quadro':'painel','volante':'painel','cinto':'banco','limpador':'cofre'}
def nos_da(nome):
    if nome.startswith(('placa','emblema','retrovisor')):   # vai colada na chapa em que esta parafusada
        return np.where(np.isin(G,[k for k,x in enumerate(nomes) if x.startswith('porta_f'+nome[-2:] if nome.startswith('retro') else ('parachoque_f','grade') if nome[-1]=='f' else ('tampa',) if nome=='placa_t' else ('tampa','parachoque_t','carroceria'))]))[0]
    b=nome[:-2] if nome[-2:] in('_e','_d') else nome; s=nome[-2:] if nome[-2:] in('_e','_d') else ''
    for k,v in DE.items():
        if nome.startswith(k): b=v
    for c in(b+s,b): 
        if c in nomes: return np.where(G==nomes.index(c))[0]
    if nome.startswith('teto_int'): return np.where(np.isin(G,[k for k,x in enumerate(nomes) if x.startswith(('teto','carroceria','porta','v_coluna'))]))[0]
    if b.startswith('banco'): return np.where(G==nomes.index('banco'))[0]
    return np.arange(len(P0))
CACHE={}
CASCA=None
def leva(nome,X,Q,F,k=9):
    # peca de dentro colada na chapa anda com a chapa: nada fura a lata
    global CASCA
    Y=_leva(nome,X,Q,F,k)
    if nome.startswith(('chassi','malas','teto_int','tampao','centro','cinto','banco','painel','console','churrasqueira')):
        if CASCA is None:
            I=np.where(np.isin(G,[i for i,x in enumerate(nomes) if x.startswith(('carroceria','porta','tampa','parachoque','capo','paralama','teto','parabrisa','vidro_t'))]))[0]; CASCA=(I,cKDTree(P0[I]))
        I,T=CASCA; d,j=T.query(X,k=8); w=np.exp(-(d/.05)**2)+1e-9; w/=w.sum(1,keepdims=True); J=I[j]; Z_=((Q[J]+np.einsum('nkij,nkj->nki',F[J],X[:,None]-P0[J]))*w[...,None]).sum(1); a=np.clip((.22-d[:,0])/.12,0,1)[:,None] if not nome.startswith('teto_int') else np.clip((.40-d[:,0])/.1,0,1)[:,None]; Y=Y*(1-a)+Z_*a
    return Y
TUDO=cKDTree(P0)
def _leva(nome,X,Q,F,k=9):
    Y=_leva0(nome,X,Q,F,k); d0=CACHE[nome].query(X)[0]; r=d0>.075
    if nome.startswith('porta'):  # para-sol que mora na malha da porta: segue o teto
        s_=(np.abs(X[:,0])<.56)&(X[:,2]>1.15)
        if s_.any():
            I=np.where(np.isin(G,[i for i,x in enumerate(nomes) if x.startswith(('teto','carroceria','v_teto'))]))[0]; d,j=cKDTree(P0[I]).query(X[s_],k=9); J=I[j]; w=np.exp(-(d/np.maximum(d[:,5:6],.03))**2*1.6)+1e-9; w/=w.sum(1,keepdims=True); Y[s_]=((Q[J]+np.einsum('nkij,nkj->nki',F[J],X[s_][:,None]-P0[J]))*w[...,None]).sum(1); r&=~s_
    if r.any():
        d,j=TUDO.query(X[r],k=9); w=np.exp(-(d/np.maximum(d[:,5:6],.03))**2*1.6)+1e-9; w/=w.sum(1,keepdims=True); Z_=((Q[j]+np.einsum('nkij,nkj->nki',F[j],X[r][:,None]-P0[j]))*w[...,None]).sum(1); a=np.clip((d0[r]-.075)/.05,0,1)[:,None]; Y[r]=Y[r]*(1-a)+Z_*a
    return Y
def _leva0(nome,X,Q,F,k=9):
    I=nos_da(nome); T=CACHE.setdefault(nome,cKDTree(P0[I])); d,j=T.query(X,k=min(k,len(I))); h=np.maximum(d[:,min(5,d.shape[1]-1)][:,None],.03); w=np.exp(-(d/h)**2*1.6)+1e-9; w/=w.sum(1,keepdims=True); J=I[j]; dx=X[:,None]-P0[J]; Y=Q[J]+np.einsum('nkij,nkj->nki',F[J],dx); return (Y*w[...,None]).sum(1)
