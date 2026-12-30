"""Mangueira e aroeira-pimenteira no mesmo método. python3 simples.py manga|aroeira longe|junta"""
import os,sys; ESP=sys.argv[1]; os.environ.update(ARV_SAIDA=f'/tmp/{ESP}/',ARV_PRE=f'T_{ESP}_',ARV_ESP=dict(manga='mangueira',aroeira='aroeira')[ESP])
import arvore as A; from arvore import *; A.CAIADA=False
if ESP=='manga':                                            # domo fechado e escuro, tronco curto e grosso, copa que quase encosta no chão
    A.PORTE=dict(grande=dict(H=9.0,R=4.9,fuste=1.7,r0=.26,n=4600,sem=14,inercia=.60,sobe=.02,abre=.85,mata=.36),quintal=dict(H=5.4,R=2.8,fuste=1.3,r0=.12,n=1500,sem=5,inercia=.60,sobe=.02,abre=.85,mata=.36)); A.PONTA=.0075; ESC=1.86; PASSO=.085; COMP=.34; GRO=.024
    MF=dict(verao=([('f_verde1',4),('f_verde2',3),('f_verde3',4),('f_nova',.35),('f_mista',.12)],1.),brotando=([('f_verde1',3),('f_verde2',3),('f_verde3',3),('f_nova',3.2)],1.)); TU=dict(flor=('flor',.62,1,.34),); QL=('folhas_verao','folhas_brotando')
else:                                                       # copa larga e desarrumada, tronco torto que racha cedo
    A.PORTE=dict(adulta=dict(H=6.4,R=3.3,fuste=1.5,r0=.125,n=4200,sem=9,inercia=.42,sobe=.03,abre=.75,mata=.27),nova=dict(H=3.8,R=1.7,fuste=1.1,r0=.05,n=900,sem=27,inercia=.42,sobe=.03,abre=.75,mata=.27)); A.PONTA=.0050; ESC=.80; PASSO=.042; COMP=.80; GRO=.016
    MF=dict(verao=([('f_verde1',4),('f_verde2',3),('f_verde3',3),('f_nova',.7),('f_mista',.25)],1.),); TU=dict(pimenta=('fruta',.80,1,.17),flor=('flor',.75,2,.15)); QL=('folhas_verao','pimenta')
PORTE=A.PORTE
from pronto import *; import pronto as PR; from PIL import Image
def presas(d):
    g=np.random.default_rng(41); O=[]
    for X,T,q,fase in d['pont']:
        L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(X,axis=0),axis=1))]; u=norm(np.cross(T[-1],[.2,.3,1])); v=np.cross(T[-1],u); a=g.uniform(0,6.28); s=L[-1]; k=0
        while s>max(L[-1]-COMP,0) and np.interp(s,L,q)<GRO:
            p=np.array([np.interp(s,L,X[:,j]) for j in range(3)]); t=norm(np.array([np.interp(s,L,T[:,j]) for j in range(3)])); ab=(.35+.75*ss(0,.15,L[-1]-s)) if ESP=='manga' else .60+.70*ss(0,.4,L[-1]-s); O.append((p,norm(t*math.cos(ab)+(u*math.cos(a)+v*math.sin(a))*math.sin(ab)+[0,0,.05 if ESP=='manga' else .15]),fase,g.uniform(.85,1.12)*ESC*(.85 if k==0 else 1),k)); s-=PASSO*g.uniform(.8,1.3); a+=2.4; k+=1
    return O
def folhagem_(d,est,leve=0): g=np.random.default_rng(17); c=d['c']; mix,_=MF[est]; O=d['O'][::3] if leve else d['O']; q=A.monta_folhas(O,g,c['H'],d['zc'],c['R'],mix,leve); return tri(*q,np.full(len(q[3]),'M_folha'))
def cachos_(d,n): e,qt,_,h=TU[n]; g=np.random.default_rng(3); c=d['c']; q=A.cachos(d['O'],d['pont'],g,c['H'],d['zc'],c['R'],qt,e); r=tri(*q,np.full(len(q[3]),'M_folha')); t=r['P'].reshape(-1,3,3); return r
def mangas(d,cor):
    """a fruta pendura no cabo, de três em três; doze por oito, com o bico torto"""
    g=np.random.default_rng(12); n,m=14,9; a=np.arange(n+1)/n*2*math.pi; th=np.linspace(.03,math.pi-.02,m); u0,v0,u1,v1=CASA['fruta_'+cor]; V0=np.array([[(.036*math.sin(t)**.92*(1+.10*math.cos(x))*math.cos(x)+.010*math.sin(t)*math.cos(t),.031*math.sin(t)**.92*math.sin(x),-.058+.056*math.cos(t)) for x in a] for t in th]); U0=np.stack(np.broadcast_arrays(u0+(u1-u0)*(a/(2*math.pi)*.98+.01),(v1-(v1-v0)*(th/math.pi*.96+.02))[:,None]),-1).reshape(-1,2); N0=norm(V0-[0,0,-.058]).reshape(-1,3); V0=V0.reshape(-1,3); i=np.arange(m-1)[:,None]*(n+1)+np.arange(n)[None]; F0=np.vstack([np.stack([i,i+n+2,i+1],-1).reshape(-1,3),np.stack([i,i+n+1,i+n+2],-1).reshape(-1,3)]); V,N,U,F,K,M=[],[],[],[],[],[]; b=0
    for X,T,q,fase in d['pont']:
        p=X[-1]
        if g.random()>.16 or p[2]<1.4: continue
        base=[min(p[2]/d['c']['H'],1)**1.6,fase]
        for w in range(int(g.integers(1,4))):
            l=g.uniform(.12,.26); e=p+np.array([g.normal(0,.05),g.normal(0,.05),-l]); k=g.uniform(.85,1.2); r=g.uniform(0,6.28); R=np.array([[math.cos(r),-math.sin(r),0],[math.sin(r),math.cos(r),0],[0,0,1]]); V.append(e+V0@R.T*k); N.append(N0@R.T); U.append(U0); F.append(F0+b); K.append(np.tile([*base,.35,.8],(len(V0),1))); M.append(np.full(len(F0),'M_folha')); b+=len(V0)
            s=norm(np.cross(e-p,[1,.2,0]))*.0022; s2=norm(np.cross(e-p,s))*.0025; q6=[p+s,p-.5*s+s2,p-.5*s-s2]; V.append(np.array(q6+[x+(e-p) for x in q6])); N.append(np.array([s,-.5*s+s2,-.5*s-s2]*2)/.0025); U.append(np.array([[0,0],[.02,0],[.04,0],[0,.3],[.02,.3],[.04,.3]])); F.append(np.array([[0,1,4],[0,4,3],[1,2,5],[1,5,4],[2,0,3],[2,3,5]])+b); K.append(np.array([[*base,z,.8] for z in (0,0,0,.35,.35,.35)])); M.append(np.full(6,'M_casca')); b+=6
    return tri(*map(np.concatenate,(V,N,U,F,K,M)))
def nasce(p): d=A.faz(p); d['O']=presas(d); return d
def roupas(d,leve=0):
    R={'folhas_'+e:folhagem_(d,e,1.75 if leve else 0) for e in MF}; R.update({n:cachos_(d,n) for n in TU})
    if ESP=='manga': R.update({'manga_'+c:mangas(d,c) for c in ('verde','madura')})
    return R
def pele(d,leve=False): V,N,U,F,K,M=d['pele'] if not leve else A.tubos(*d['arv'],np.random.default_rng(1),d['c']['H'],leve=True)[:6]; return tri(V,N,U,F,K,np.full(len(F),'M_casca'))
LL=lambda c:max(c['H']*1.05,2.6*c['R'])
def longe_(porte):
    d=nasce(porte); W_=roupas(d); fo=np.zeros((2048,1024*len(QL),4),np.uint8)
    for k,q in enumerate(QL): R={'m':pele(d),'f':W_['folhas_verao'] if not q.startswith('folhas') else W_[q]}; R.update({'t':W_[q]} if not q.startswith('folhas') else {}); fo[:,k*1024:k*1024+1024]=retrata(R,LL(d['c']))
    from scipy.ndimage import distance_transform_edt as edt; al=fo[...,3]; i=edt(al<90,return_distances=False,return_indices=True); fo[...,:3]=np.where((al<90)[...,None],fo[i[0],i[1],:3],fo[...,:3]); Image.fromarray(fo,'RGBA').save(f'{SAI}{PRE}longe_{porte}_cor.png')
def juntar_():
    J={}; NM=PR.ESP
    for p in PORTE:
        d=nasce(p); c=d['c']; L0={'madeira':pele(d),**roupas(d)}; L1={'madeira':pele(d,True),**{k:v for k,v in roupas(d,1).items() if not k.startswith('manga')}}; L2={'longe_'+q:cruz(p,k,len(QL),LL(c)) for k,q in enumerate(QL)}; J[p]={n:AS.gltf(r,{},mats(),f'{DEST}{NM}-{p}-{n}.gltf') for n,r in (('l0',L0),('l1',L1),('l2',L2))}; J[p]['nos']={n:{k:len(q['M']) for k,q in r.items()} for n,r in (('l0',L0),('l1',L1),('l2',L2))}; J[p].update(altura=c['H'],copa=2*c['R'],tronco=2*c['r0'])
    [shutil.copy(SAI+x,DEST+x) for x in os.listdir(SAI) if x.startswith(PRE)]; u0,v0,u1,v1=CASA['tapete']; V=np.array([[-.5,-.5,.004],[.5,-.5,.004],[.5,.5,.004],[-.5,.5,.004]])*[1.3,1.3,1]; R={'tapete':tri(V,np.tile([0,0,1.],(4,1)),[[u0,v0],[u1,v0],[u1,v1],[u0,v1]],[[0,1,2],[0,2,3]],np.zeros((4,4)),np.full(2,'M_folha'))}; AS.gltf(R,{},mats(),f'{DEST}{NM}-tapete.gltf')
    json.dump(dict(sistema='metros, +Y cima; zero no pé do tronco',vento=dict(onde='UV1.x, UV1.y, UV2.x, UV2.y',UV1x='quanto o tronco verga',UV1y='fase do galho',UV2x='quanto a folha treme',UV2y='sombra de dentro da copa'),troca=dict(l1='a partir de 18 m',l2='a partir de 60 m'),portes=J),open(f'{DEST}{NM}.json','w'),ensure_ascii=False,indent=1); print({p:J[p]['nos'] for p in J})
if __name__=='__main__': os.makedirs(DEST+'fotos',exist_ok=True); [longe_(p) for p in PORTE] if sys.argv[2]=='longe' else juntar_()
