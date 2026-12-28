"""Junta cabeça (ICT, MIT) e corpo (MakeHuman, CC0) numa pessoa só, com todos os controles, e grava os dados do criador."""
from lab import *
import scipy.sparse as sp, scipy.sparse.linalg as sl, glob
from scipy.spatial import cKDTree
Z=np.load('/home/claude/tmp/reg.npz'); V,VT,F,FT,G=obj(ICT+'generic_neutral_mesh.obj'); F=[list(f) for f in F]
M,MT,MF,MFT,MG=obj(MH+'3dobjs/base.obj'); N0=len(M); Ro,es,sm_,dm=Z['Ro'],Z['es'],Z['sm'],Z['dm']; R=Z['R']
pM=lambda P:(P-dm)@Ro/es+sm_           # ICT -> MakeHuman
dM=lambda D:D@Ro/es
sst=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
# --- alisa o peito e mantém o corpo neutro (o personagem está sempre vestido)
base0=R.copy(); _b=tris([f for f,g in zip(MF,MG) if g=='body']); _e=np.unique(np.sort(np.concatenate([_b[:,[0,1]],_b[:,[1,2]],_b[:,[2,0]]]),1),axis=0); _A=sp.coo_matrix((np.ones(2*len(_e)),(np.r_[_e[:,0],_e[:,1]],np.r_[_e[:,1],_e[:,0]])),(N0,N0)).tocsr(); _A=sp.diags(1/np.maximum(np.asarray(_A.sum(1)).ravel(),1))@_A
def liso(P,it=500):
    m=(np.linalg.norm(alvo('breast/nipple-size-incr',N0),axis=1)>1e-3)*1.; 
    for _ in range(4): m=np.maximum(m,(_A@m>.05)*1.)
    P=P.copy()
    for _ in range(it): P=P+(m*.9)[:,None]*(_A@P-P)
    return P
base0=liso(base0)
I0=pM(V); nS=13294                       # 0..13293 = pele + boca por dentro
# --- pescoço: a cabeça do ICT vira a superfície do corpo aos poucos
y,z=V[:nS,1],V[:nS,2]; y0=-8.6+(9-np.clip(z,-7,9))*.35; w=np.zeros(nS); q=np.arange(11248); w[q]=1-sst(-10.6,y0[q],y[q]); w[(z>4)&(y>-8.5)]=0
tri,bar,d,vI=Z['tri'],Z['bar'],Z['d'],Z['vI'][:nS]
leva=lambda A:(bar[:,:,None]*A[tri]).sum(1)
# suavizador ligado à malha: não mistura lábio de cima com o de baixo
e=np.unique(np.sort(np.array([(f[i],f[(i+1)%len(f)]) for f in F if max(f)<nS for i in range(len(f))]),1),axis=0)
Ad=sp.coo_matrix((np.ones(2*len(e)),(np.r_[e[:,0],e[:,1]],np.r_[e[:,1],e[:,0]])),(nS,nS)).tocsr(); gr=np.asarray(Ad.sum(1)).ravel()+1e-9; Lp=sp.identity(nS)-sp.diags(1/gr)@Ad
c=np.zeros(nS); c[:11248]=((vI[:11248]>.09)&(d<.45))*1.; c=np.maximum(c,1e-5)
ruim=c<.5; we=np.where(ruim[e[:,0]]|ruim[e[:,1]],6.,0.); Aw=sp.coo_matrix((np.r_[we,we],(np.r_[e[:,0],e[:,1]],np.r_[e[:,1],e[:,0]])),(nS,nS)).tocsr(); L1=sp.diags(np.asarray(Aw.sum(1)).ravel())-Aw
Dm=sp.diags((~ruim)*1.); so=sl.splu((sp.diags(c)+3*(Lp.T@Dm@Lp)+L1).tocsc())
def pele(A):                            # delta do MakeHuman -> delta em toda a pele e boca do ICT
    r=np.zeros((nS,3)); r[:11248]=leva(A); return so.solve(c[:,None]*r)
bR=np.zeros((nS,3)); bR[:11248]=leva(base0); bI=I0[:nS].copy(); dd=so.solve((np.maximum(c,1e-5)[:,None]*(bR-bI))); 
dd=dd*w[:,None]
for _ in range(6): dd=np.where(w[:,None]>.02,.5*dd+.5*(sp.diags(1/gr)@Ad@dd),dd)
B=I0.copy(); B[:nS]+=dd
# --- olho: esfera do ICT; acompanha a pálpebra
C=[];rO=[]
for a in (21451,23021):
    E=V[a:a+770]; x=np.linalg.lstsq(np.c_[2*E,np.ones(770)],(E**2).sum(1),rcond=None)[0]; C.append(x[:3]); rO.append(np.sqrt(x[3]+x[:3]@x[:3]))
C=np.array(C); anel=[np.nonzero((np.linalg.norm(V[:9409]-c_,axis=1)<2.05)&(vI[:9409]>.05))[0] for c_ in C]; print('anel',[len(a) for a in anel],'raio',rO)
cM=pM(C); partes=dict(boca=(11248,13294),lingua=(14062,17039),dentes=(17039,21451),lagrima=(24591,24999),oclusao=(25047,25351),cilios=(25351,26719))
peri=np.nonzero((np.abs(V[:9409,0])<3.2)&(V[:9409,1]<-1.8)&(V[:9409,1]>-5.6)&(V[:9409,2]>8)&(vI[:9409]>.05))[0]
kt=cKDTree(V[:9409][vI[:9409]>.03]); kid=np.nonzero(vI[:9409]>.03)[0]
def simil(ds,ps,ctr):
    p=ps-ctr; t=ds.mean(0)-((ds*p).sum()/(p*p).sum())*p.mean(0); return t,(ds*p).sum()/(p*p).sum()
OH=[np.unique(np.concatenate([f for f,g in zip(MF,MG) if g==f'helper-{k}-eye'])) for k in 'lr']
def resto(dp,A=None):
    """leva o movimento da pele para olho, dente, língua, lágrima e cílio"""
    o=np.zeros((len(V),3)); o[:nS]=dp; olhos=[]
    for k in (0,1):
        s=simil(A[OH[k]],R[OH[k]],R[OH[k]].mean(0))[1]; olhos.append((dp[anel[k]].mean(0)-s*(I0[anel[k]]-cM[k]).mean(0),s))
    t,s=simil(dp[peri],I0[peri],I0[peri].mean(0)); q=np.arange(14062,21451); o[q]=t+s*(I0[q]-I0[peri].mean(0))
    for a,b in (partes['lagrima'],partes['oclusao'],partes['cilios']):
        D,ix=kt.query(V[a:b],k=6); wi=1/(D+.03)**2; wi/=wi.sum(1,keepdims=True); o[a:b]=(wi[:,:,None]*dp[kid[ix]]).sum(1)
    return o,olhos
# --- corte: a cabeça acaba e o corpo começa
corte=-10.75; Fc=[i for i,f in enumerate(F) if max(f)<11248 and min(V[f,1])>corte]
def lacos(Fs):
    cnt={}
    for f in Fs:
        for i in range(len(f)): a,b=f[i],f[(i+1)%len(f)]; cnt[(a,b)]=1
    nx={a:b for a,b in cnt if (b,a) not in cnt}; L=[]; 
    while nx:
        a=next(iter(nx)); l=[a]; 
        while l[-1] in nx: l.append(nx.pop(l[-1]))
        L.append(l[:-1])
    return L
lI=max((l for l in lacos([F[i] for i in Fc]) if V[l,1].mean()<-8),key=len)
X=np.full((N0,3),-99.); X[Z['h']]=Z['X']; corpoF=[i for i,g in enumerate(MG) if g=='body']
Fm=[i for i in corpoF if max(X[MF[i],1])<corte-.55]
# só o pedaço ligado ao corpo
lM=max((l for l in lacos([MF[i] for i in Fm]) if len(l)>12),key=len); print('laço cabeça',len(lI),'laço corpo',len(lM), 'y',V[lI,1].min(),V[lI,1].max())
uI=np.unique(np.concatenate([F[i] for i in Fc])); extra=np.concatenate([np.arange(*partes[k]) for k in ('boca','lingua','dentes','lagrima','oclusao','cilios')]); uI=np.unique(np.r_[uI,extra]); uM=np.unique(np.concatenate([MF[i] for i in Fm]))
mI=-np.ones(len(V),int); mI[uI]=np.arange(len(uI)); mM=-np.ones(N0,int); mM[uM]=len(uI)+np.arange(len(uM)); nI=len(uI); nB=nI+len(uM)
# costura
ang=lambda P:np.arctan2(P[:,0],P[:,2]-ctr[2]); ctr=B[lI].mean(0)
def gira(l,P): a=np.unwrap(ang(P[l])); 
def ordena(l,P):
    a=np.unwrap(ang(P[l])); 
    if a[-1]<a[0]: l=l[::-1]
    k=int(np.argmin(np.abs(ang(P[l])))); l=l[k:]+l[:k]; a=np.unwrap(ang(P[l]))   # começa no meio da frente
    return l,np.r_[a,a[0]+2*np.pi]
la,aa=ordena(lI,B); lb,ab=ordena(lM,base0); i=j=0; cost=[]; na,nb=len(la),len(lb)
while i<na or j<nb:
    ga=mI[la[i%na]];gb=mM[lb[j%nb]]
    if j>=nb or (i<na and aa[i+1]<ab[j+1]): cost.append([ga,gb,mI[la[(i+1)%na]]]); i+=1
    else: cost.append([ga,gb,mM[lb[(j+1)%nb]]]); j+=1
cost=np.array(cost); PP=np.concatenate([B[uI],base0[uM]]); fn=np.cross(PP[cost[:,1]]-PP[cost[:,0]],PP[cost[:,2]]-PP[cost[:,0]]); 
if (fn*(PP[cost].mean(1)-ctr)).sum(1).mean()<0: cost=cost[:,[0,2,1]]
T_cab=np.concatenate([mI[tris([F[i] for i in Fc])],cost]); T_cor=mM[tris([MF[i] for i in Fm])]
grupo=lambda n:mI[tris([f for f in F if partes[n][0]<=min(f) and max(f)<partes[n][1]])]
# boca por dentro: tem faces que tocam a pele
T_boca=mI[tris([f for f,g in zip(F,G) if g=='M_BackHead' and max(f)>=11248 and max(f)<13294])]
# --- ossos usados: juntas = média dos cubos do MakeHuman
rig=json.load(open(MH+'rigs/default.mhskel')); nomesJ=[]; Jv=[]
def junta(n): nomesJ.append(n); Jv.append(rig['joints'][n])
for b in ['root','spine05','spine04','spine03','spine02','spine01','neck01','neck02','neck03','head']: junta(b+'____head')
junta('head____tail')
for s in 'LR':
    for b in ['clavicle','shoulder01','upperarm01','lowerarm01','lowerarm02','wrist','upperleg01','lowerleg01','foot','breast']: junta(f'{b}.{s}____head')
    for k in range(1,6):
        for q in (1,2,3): junta(f'finger{k}-{q}.{s}____head')
        junta(f'finger{k}-3.{s}____tail')
    for k in (1,3,5): junta(f'toe{k}-1.{s}____head')
    junta(f'foot.{s}____tail')
jnt=lambda A:np.array([A[v].mean(0) for v in Jv])
nJ=len(nomesJ); nomesJ+=['olhoE','olhoD','olhoE_r','olhoD_r']; ex=np.array([1.,0,0])
def empilha(A,ident=None):
    """delta do MakeHuman (N0,3) -> delta de todos os vértices do jogo + juntas"""
    dp=pele(A); o,ol=resto(dp,A); r=[(t,t+s*(rO[k]/es)*ex) for k,(t,s) in enumerate(ol)]
    return np.concatenate([o[uI],A[uM],jnt(A),[r[0][0],r[1][0],r[0][1],r[1][1]]])
ww=np.zeros(len(V)); ww[:nS]=w
# alisa a emenda (as duas malhas juntas, só perto do corte)
Ts=np.concatenate([T_cab,T_cor]); ee=np.unique(np.sort(np.concatenate([Ts[:,[0,1]],Ts[:,[1,2]],Ts[:,[2,0]]]),1),axis=0); As=sp.coo_matrix((np.ones(2*len(ee)),(np.r_[ee[:,0],ee[:,1]],np.r_[ee[:,1],ee[:,0]])),(nB,nB)).tocsr(); gs=np.asarray(As.sum(1)).ravel()+1e-9; As=sp.diags(1/gs)@As
f0=np.zeros(nB); f0[np.unique(cost)]=1; pf=f0.copy()
for _ in range(8):
    n_=pf.copy(); np.maximum.at(n_,ee[:,0],pf[ee[:,1]]*.85); np.maximum.at(n_,ee[:,1],pf[ee[:,0]]*.85); pf=n_
pf=np.maximum(pf,np.r_[np.clip(ww[uI]*1.0,0,1)*(V[uI,1]>-12),np.zeros(len(uM))]).clip(0,1); PS=np.concatenate([B[uI],base0[uM]])
for _ in range(14): PS=PS+(.55*pf)[:,None]*(As@PS-PS); PS=PS-(.45*pf)[:,None]*(As@PS-PS)
# vira cada triângulo da costura que ficou de costas
Nv=normais(PS,np.concatenate([T_cab[:-len(cost)],T_cor])); fn=np.cross(PS[cost[:,1]]-PS[cost[:,0]],PS[cost[:,2]]-PS[cost[:,0]]); vi=(fn*Nv[cost].sum(1)).sum(1)<0; cost[vi]=cost[vi][:,[0,2,1]]; T_cab[-len(cost):]=cost; print('virados',vi.sum())
B[uI]=PS[:nI]; bM=base0.copy(); bM[uM]=PS[nI:]
baseT=np.concatenate([B[uI],bM[uM],jnt(base0),cM,[cM[k]+rO[k]/es*ex for k in (0,1)]])
def doICT(D):                            # delta nativo do ICT (identidade e expressão)
    D=dM(D)*(1-ww)[:,None]; r=[]
    for k,a in enumerate((21451,23021)):
        E=D[a:a+1570]; P=pM(V[a:a+1570]); t,s=simil(E,P,cM[k]); r.append((t,s))
    return np.concatenate([D[uI],np.zeros((len(uM)+nJ,3)),[r[0][0],r[1][0],r[0][0]+r[0][1]*rO[0]/es*ex,r[1][0]+r[1][1]*rO[1]/es*ex]])
A={}
from extrai_alvos import pares,macros
for k,(a,b) in pares(lambda n:alvo(n,N0)).items(): lz=(lambda d:liso(d)) if k.startswith('c_') else (lambda d:d); A[k]=[empilha(lz(a)) if a is not None else None,empilha(lz(b))]
mac={k:empilha(liso(d)) for k,d in macros(lambda n:alvo(n,N0)).items()}
refM=[(f'{e}-{s}-young',1/6) for s in('male','female') for e in('african','asian','caucasian')]+[('u-male-young-average-average',.5),('u-female-young-average-average',.5)]
ide=[doICT(obj(ICT+f'identity{i:03d}.obj',True)-V) for i in range(40)]
ex_n=[os.path.basename(p)[:-4] for p in sorted(glob.glob(ICT+'*.obj')) if 'identity' not in p and 'generic' not in p]
exp=[doICT(obj(ICT+n+'.obj',True)-V) for n in ex_n]
np.savez('/home/claude/tmp/monta.npz',baseT=baseT,nI=nI,nB=nB,uI=uI,uM=uM,T_cab=T_cab,T_cor=T_cor,T_boca=T_boca,**{'T_'+k:grupo(k) for k in('lingua','dentes','lagrima','oclusao','cilios')},w=ww[uI],vI=np.r_[Z['vI']][uI],cM=cM,rO=np.array(rO)/es,anelE=mI[np.intersect1d(anel[0],uI)],anelD=mI[np.intersect1d(anel[1],uI)],refV=V[uI])
import pickle; pickle.dump(dict(A=A,mac=mac,refM=refM,ide=ide,exp=dict(zip(ex_n,exp)),nomesJ=nomesJ),open('/home/claude/tmp/monta.pkl','wb'))
print('vértices cabeça',nI,'corpo',len(uM),'juntas',len(nomesJ),'| tri cabeça',len(T_cab),'corpo',len(T_cor),'dentes',len(grupo('dentes')),'| expressões',len(exp),'controles',len(A))
