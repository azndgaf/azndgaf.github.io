"""Esqueleto com os nomes do corpo MetaHuman, peso de pele e as dez poses. cm; x = esquerda da pessoa, y alto, z frente; origem no meio dos olhos."""
import numpy as np
from scipy.spatial import cKDTree
import scipy.sparse as sp, scipy.sparse.linalg as sl
T='/home/claude/tmp/ret/';nor=lambda v:v/(np.linalg.norm(v,axis=-1,keepdims=True)+1e-9);sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
J=dict(ela=dict(pelvis=(0,-74.5,-10.5),spine_01=(0,-70,-11.5),spine_02=(0,-64,-11),spine_03=(0,-57,-10.5),spine_04=(0,-48.5,-10.5),spine_05=(0,-36.5,-12),neck_01=(0,-17.5,-13),neck_02=(0,-13,-12),head=(0,-8.5,-10.5),clavicle=(2.2,-20.5,-9.5),upperarm=(16.4,-21.3,-12.6),lowerarm=(23.4,-46.5,-15.2),hand=(33.9,-67,-9.2),mao=(39.5,-79,-5),thigh=(8.8,-77.5,-10.6),calf=(10.4,-106.5,-12.6),foot=(12.4,-145.6,-16.2),ball=(14.6,-151.4,-5.5),dedo=(15.6,-152.3,1.5)),
 ele=dict(pelvis=(0,-75,-10.5),spine_01=(0,-70.5,-11),spine_02=(0,-64.5,-10.5),spine_03=(0,-57.5,-10.5),spine_04=(0,-49,-11),spine_05=(0,-37,-12.5),neck_01=(0,-17.5,-13.5),neck_02=(0,-13,-12.5),head=(0,-8.5,-10.5),clavicle=(2.4,-21,-9.5),upperarm=(18.7,-22,-13.4),lowerarm=(29.,-48,-12.6),hand=(37.4,-70.5,-4.8),mao=(42,-82,-.5),thigh=(9.8,-78,-10.6),calf=(12.9,-110,-12.8),foot=(17.2,-150,-17),ball=(21.4,-156.,-5),dedo=(23.2,-157,2.5)))
PAI=[('root',None),('pelvis','root'),('spine_01','pelvis'),('spine_02','spine_01'),('spine_03','spine_02'),('spine_04','spine_03'),('spine_05','spine_04'),('neck_01','spine_05'),('neck_02','neck_01'),('head','neck_02')]
for s in 'lr': PAI+=[(f'clavicle_{s}','spine_05'),(f'upperarm_{s}',f'clavicle_{s}'),(f'lowerarm_{s}',f'upperarm_{s}'),(f'hand_{s}',f'lowerarm_{s}'),(f'thigh_{s}','pelvis'),(f'calf_{s}',f'thigh_{s}'),(f'foot_{s}',f'calf_{s}'),(f'ball_{s}',f'foot_{s}')]
NO=[a for a,_ in PAI];IX={a:i for i,a in enumerate(NO)};FIM=dict(upperarm='lowerarm',lowerarm='hand',hand='mao',thigh='calf',calf='foot',foot='ball',ball='dedo',clavicle='upperarm',pelvis='spine_01',spine_01='spine_02',spine_02='spine_03',spine_03='spine_04',spine_04='spine_05',spine_05='neck_01',neck_01='neck_02',neck_02='head')
NOVO={}
def usa(n):      # passa a valer o corpo da tabela
    d=np.load(f'corpo_{n}.npz');NOVO[n]=(dict(zip(d['nomes'].tolist(),d['J'])),dict(zip(d['fim_n'].tolist(),d['fim'])));return d['X'].astype(float),d['F'],d['W'].astype(float)
def junta(n,b,fim=False):
    if n in NOVO:
        a,f=NOVO[n]
        if not fim: return a[b]
        if b in f: return f[b]
        c,s=(b[:-2],b[-2:]) if b[-2:]in('_l','_r') else (b,'');return a[FIM[c]+s] if FIM[c]+s in a else a[FIM[c]]
    s=-1. if b.endswith('_r') else 1.;c=b[:-2] if b[-2:]in('_l','_r') else b
    if c=='root': return np.array([0,J[n]['dedo'][1]-.9,-10.5])
    if c=='head' and fim: return np.array([0,8.,-9.])
    p=np.array(J[n][FIM[c] if fim else c],float);p[0]*=s;return p
def corpo(n): b=np.load(T+f'corpo3_{n}.npz');return b['X'].astype(float),b['F']
def pesos(n,X,F):
    """difusão de calor na malha: cada osso aquece o que está mais perto dele por dentro; suave e sem vazar entre braço e tronco"""
    us=[b for b in NO if b!='root'];A=np.stack([junta(n,b) for b in us]);B=np.stack([junta(n,b,True) for b in us]);D=B-A;D2=(D**2).sum(1);d=np.empty((len(X),len(us)))
    for i in range(len(us)): t=np.clip((X-A[i])@D[i]/D2[i],0,1);d[:,i]=np.linalg.norm(X-A[i]-t[:,None]*D[i],axis=1)
    s=np.where(X[:,0]>=0,1,-1)
    for i,b in enumerate(us):
        if b[-2:]=='_l': d[:,i]+=1e3*(X[:,0]<-.6)
        if b[-2:]=='_r': d[:,i]+=1e3*(X[:,0]>.6)
    # braço x tronco: o que é braço (depois da axila, para fora da linha do ombro) não ouve o tronco, e o contrário
    ua,la=junta(n,'upperarm_l'),junta(n,'lowerarm_l');ax=np.abs(X[:,0]);lim=np.interp(X[:,1],[-90,-50,-36,-26,-18],[25,17.5,14.7 if n=='ela' else 17.8,ua[0]-1.2,ua[0]-3]);br=(ax>lim)&(X[:,1]>-95)
    for i,b in enumerate(us):
        a=b[:-2] in('upperarm','lowerarm','hand')
        if a: d[:,i]+=np.where(br,0,np.where(X[:,1]<-27,1e3,1.2))
        elif b.startswith(('spine','pelvis','thigh')): d[:,i]+=np.where(br,np.where(X[:,1]<-29,1e3,2.),0)
        if b[:-2]=='clavicle': d[:,i]+=np.where((X[:,1]<-27)|(ax>ua[0]+.8),6.,-1.)
        if b[:-2]=='thigh': d[:,i]+=3.*sm(-76,-70,X[:,1])
        if b=='head': d[:,i]-=1.5*(X[:,1]>-12)
    i0=d.argmin(1);H=1/np.clip(.34*d.min(1),1.3,3.6)**2;P=sp.csr_matrix((np.ones(len(X)),(np.arange(len(X)),i0)),(len(X),len(us)))
    e=np.unique(np.sort(np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,3]],F[:,[3,0]]]),1),axis=0);e=e[e[:,0]!=e[:,1]];m=len(X);l=np.maximum(np.linalg.norm(X[e[:,0]]-X[e[:,1]],axis=1),.05);ar=np.bincount(e.ravel(),np.r_[l,l]**2/4,m);c=np.ones(len(e));L=sp.csr_matrix((np.r_[c,c],(np.r_[e[:,0],e[:,1]],np.r_[e[:,1],e[:,0]])),(m,m));L=sp.diags(np.asarray(L.sum(1)).ravel())-L;K=sp.diags(ar*H)
    f=sl.factorized((L+K+sp.eye(m)*1e-9).tocsc());W=np.stack([f((K@P[:,i].toarray()).ravel()) if P[:,i].nnz else np.zeros(m) for i in range(len(us))],1);W=np.clip(W,0,None)
    o=np.argsort(-W,1)[:,:8];Z=np.zeros_like(W);np.put_along_axis(Z,o,np.take_along_axis(W,o,1),1);Z[Z<.004]=0;Z/=Z.sum(1,keepdims=True);return np.c_[np.zeros(m),Z]
def rot(ax,g):
    a=np.radians(g);k=nor(np.array(ax,float));K=np.array([[0,-k[2],k[1]],[k[2],0,-k[0]],[-k[1],k[0],0]]);return np.eye(3)+np.sin(a)*K+(1-np.cos(a))*K@K
def monta(n,G,raiz=(0,0,0)):
    """G: osso -> matriz de giro no espaço do mundo relativa ao pai. Devolve 4x4 por osso (leva da pose de repouso à pose)"""
    M={}
    for b,p in PAI:
        j=junta(n,b);R=G.get(b,np.eye(3));A=np.eye(4);A[:3,:3]=R;A[:3,3]=j-R@j
        M[b]=(M[p] if p else np.block([[np.eye(3),np.array(raiz,float)[:,None]],[np.zeros((1,3)),1]]))@A
    return np.stack([M[b] for b in NO])
def aplica(X,W,M): Y=np.einsum('vb,bij->vij',W,M[:,:3]);return np.einsum('vij,vj->vi',Y[:,:,:3],X)+Y[:,:,3]
XX,YY,ZZ=(1,0,0),(0,1,0),(0,0,1)      # +x: para a frente é negativo na coxa (giro leva o pé para trás)
def desce(n,s,ang=0.):      # leva o braço de repouso para junto do corpo
    u=nor(junta(n,f'lowerarm_{s}')-junta(n,f'upperarm_{s}'));return u
def braco(n,s,dire,cot,dcot):
    """aponta o braço para 'dire' e o antebraço para 'dcot' (vetores do mundo, x já no lado certo)"""
    sg=1 if s=='l' else -1;f=lambda v:nor(np.array(v,float)*[sg,1,1]);a0=nor(junta(n,f'lowerarm_{s}')-junta(n,f'upperarm_{s}'));b0=nor(junta(n,f'hand_{s}')-junta(n,f'lowerarm_{s}'))
    def al(a,b): v=np.cross(a,b);c=a@b;q=np.linalg.norm(v);return np.eye(3) if q<1e-6 else rot(v,np.degrees(np.arctan2(q,c)))
    R=al(a0,f(dire));cl=np.eye(3)
    e=np.degrees(np.arcsin(np.clip(f(dire)[1],-1,1)))
    if e>-35: cl=rot(ZZ,sg*(e+35)*.27)      # ombro sobe com o braço
    R=al(cl@a0,f(dire))@np.eye(3);Rb=al(R@cl@b0,f(dcot));return {f'clavicle_{s}':cl,f'upperarm_{s}':cl.T@R@cl,f'lowerarm_{s}':(R@cl).T@Rb@(R@cl)}
def perna(co,jo,pe=0.,ab=0.,s='l'): sg=1 if s=='l' else -1;return {f'thigh_{s}':rot(ZZ,sg*ab)@rot(XX,-co),f'calf_{s}':rot(XX,jo),f'foot_{s}':rot(XX,-pe)}
def tronco(fr=0,lado=0,gira=0): return {f'spine_0{i}':rot(XX,fr/5)@rot(YY,gira/5)@rot(ZZ,lado/5) for i in range(1,6)}
def poses(n):
    b=lambda s,d,c:braco(n,s,d,0,c);P={}
    P['andar']={**tronco(3,0,6),**perna(26,8,4,-3,'l'),**perna(-14,28,-8,-3,'r'),**b('l',(.22,-1,-.38),(.16,-1,-.05)),**b('r',(.22,-1,.30),(.05,-.85,.62))}
    P['correr']={**tronco(13,0,10),**perna(68,82,0,-3,'l'),**perna(-22,62,-25,-3,'r'),**b('l',(.30,-.75,-.75),(.12,-.55,.75)),**b('r',(.25,-.95,.42),(-.25,.35,.95))}
    P['sentar no carro']={**tronco(-4),**perna(84,72,8,9,'l'),**perna(80,58,2,7,'r'),**b('l',(.18,-.62,.72),(-.10,-.02,1)),**b('r',(.18,-.66,.70),(-.10,.02,1))}
    P['agachar']={**tronco(24),**perna(104,124,24,14,'l'),**perna(98,120,24,14,'r'),**b('l',(.25,-.80,.60),(-.30,-.35,.90)),**b('r',(.25,-.80,.60),(-.30,-.35,.90))}
    P['braço para cima']={**tronco(-3),**perna(3,4,0,0,'l'),**perna(-2,3,0,0,'r'),**b('l',(.28,1,.08),(.02,1,.06)),**b('r',(.25,-1,-.05),(.18,-1,.12))}
    P['abrir porta']={**tronco(6,0,-12),**perna(16,10,2,0,'l'),**perna(-8,10,-4,2,'r'),**b('l',(.25,-1,-.10),(.15,-.95,.25)),**b('r',(.20,-.42,.90),(-.05,-.05,1))}
    P['mãos na cintura']={**tronco(-2,3),**perna(4,3,0,4,'l'),**perna(-3,2,0,4,'r'),**b('l',(.72,-.72,-.18),(-.72,-.62,.42)),**b('r',(.72,-.72,-.18),(-.72,-.62,.42))}
    P['subir degrau']={**tronco(10),**perna(72,78,6,2,'l'),**perna(4,8,4,0,'r'),**b('l',(.25,-1,-.28),(.18,-.9,.25)),**b('r',(.25,-.85,.45),(.0,-.45,.9))}
    P['apontar']={**tronco(2,0,16),**perna(14,14,4,6,'l'),**perna(-10,8,-3,6,'r'),**b('l',(.05,-.10,1),(-.18,-.02,1)),**b('r',(.02,-.10,1),(-.12,-.02,1))}
    P['pegar no chão']={**tronco(62),**perna(66,52,12,8,'l'),**perna(38,62,-10,6,'r'),**b('l',(.25,-.8,-.25),(.1,-.85,.35)),**b('r',(.10,-.98,.18),(.0,-.96,.25))}
    out={}
    for k,G in P.items():      # chão: o pé mais baixo encosta
        M=monta(n,G);y=min((M[IX[f'ball_{s}']]@np.r_[junta(n,f'ball_{s}'),1])[1] for s in 'lr');c=(M[IX['pelvis']]@np.r_[junta(n,'pelvis'),1]);out[k]=monta(n,G,(0,junta(n,'ball_l')[1]-y,-(M[IX['foot_l']]@np.r_[junta(n,'foot_l'),1])[2]*0))
    return out
if __name__=='__main__':
    for n in('ela','ele'):
        X,F=corpo(n);W=pesos(n,X,F);np.savez_compressed(f'peso_{n}.npz',W=W.astype('f4'));print(n,'ossos por ponto',(W>0).sum(1).mean().round(2),'zerados',[NO[i] for i in range(1,len(NO)) if W[:,i].max()<.5])
