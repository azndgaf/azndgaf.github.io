"""O ipê: python3 ipe.py assa | longe | junta. Reto, forquilha alta, ramo grosso e pouco; floresce pelado. A flor de perto é trombeta de verdade, não estampa."""
import os; os.environ.update(ARV_SAIDA='/tmp/ipe/',ARV_PRE='T_ipe_',ARV_ESP='ipe')
import arvore as A; from arvore import *
A.PORTE=dict(adulto=dict(H=9.6,R=3.5,fuste=3.0,r0=.165,n=4200,sem=8,inercia=.95,sobe=.14,abre=.46,mata=.31),novo=dict(H=5.6,R=1.9,fuste=2.1,r0=.075,n=1100,sem=31,inercia=.95,sobe=.14,abre=.46,mata=.31)); A.PONTA=.0065; A.CAIADA=False; PORTE=A.PORTE
from pronto import *; import pronto as PR; from PIL import Image
CORES=('roxo','amarelo','branco'); MF=dict(verao=([('f_verde1',4),('f_verde2',3),('f_verde3',3),('f_nova',.7)],1.),outono=([('f_verde1',2),('f_mista',3),('f_amarela',2.5),('f_seca',1)],.62))
def folhas_ipe(d):
    """folha oposta, cruzada par a par, nos últimos palmos do ramo"""
    g=np.random.default_rng(41); O=[]
    for X,T,q,fase in d['pont']:
        L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(X,axis=0),axis=1))]; u=norm(np.cross(T[-1],[.2,.3,1])); v=np.cross(T[-1],u); a=g.uniform(0,6.28); s=L[-1]; k=0
        while s>max(L[-1]-1.0,0) and np.interp(s,L,q)<.020:
            p=np.array([np.interp(s,L,X[:,j]) for j in range(3)]); t=norm(np.array([np.interp(s,L,T[:,j]) for j in range(3)]))
            for w in (0,math.pi): ab=.75+.55*ss(0,.4,L[-1]-s); O.append((p,norm(t*math.cos(ab)+(u*math.cos(a+w)+v*math.sin(a+w))*math.sin(ab)+[0,0,.10]),fase,g.uniform(.95,1.30)*(.72 if k==0 else 1),k))
            s-=.068*g.uniform(.8,1.3); a+=1.57+g.normal(0,.2); k+=1
    return O
def trombeta(cor):
    """uma flor: tubo que abre em cinco lobos crespos. 10 x 4 vértices"""
    u0,v0,u1,v1=0.,0.,1.,1.; n=10; a=np.arange(n+1)/n*TAU_; per=[(.0040,0,0.),(.0125,.037,.58),(.0275,.049,1.)]; V=[];U=[]
    for r,z,t in per: k=np.where(np.arange(n+1)%2==0,1.08,.92) if t==1 else np.ones(n+1); V.append(np.stack([r*k*np.cos(a),r*k*np.sin(a),z+(.004*np.sin(a*2.5*2+1) if t==1 else 0)*np.ones(n+1)],-1)); U.append(np.stack([u0+(u1-u0)*a/TAU_,np.full(n+1,v0+(v1-v0)*t*.98+.004)],-1))
    i=np.arange(2)[:,None]*(n+1)+np.arange(n)[None]; F=np.vstack([np.stack([i,i+1,i+n+2],-1).reshape(-1,3),np.stack([i,i+n+2,i+n+1],-1).reshape(-1,3)]); V=np.concatenate(V); N=norm(V*[1,1,0]+[0,0,-.004]); return V,N,np.concatenate(U),F
TAU_=2*math.pi
def flor_de_perto(murcha=0.,sem=1):
    """trombeta fina, para a que caiu no chão e fica a um palmo do olho: lobo crespo, dobra e lado amassado"""
    g=np.random.default_rng(sem); n=60; a=np.arange(n+1)/n*TAU_; per=[(.0030,0,0.),(.0036,.006,.08),(.0062,.014,.20),(.0098,.024,.36),(.0125,.034,.52),(.0148,.041,.64),(.0190,.0455,.76),(.0240,.0475,.89),(.0285,.0468,1.)]; V,U=[],[]; f=g.uniform(0,6.28,4)
    for r,z,t in per:
        w=ss(.60,1.,t); lo=1-w*.30*(1-np.abs(np.cos(a*2.5))**.45); cr=w*(.0022*np.sin(a*11+f[0])+.0013*np.sin(a*23+f[1])); ve=.012*(1-w)*np.cos(a*5); rr=r*(lo+ve); x,y,zz=rr*np.cos(a),rr*np.sin(a),z+cr-w*.004*np.abs(np.sin(a*2.5))
        if murcha: k=murcha*t; x=x*(1-.45*k+.18*k*np.sin(a*3+f[2])); y=y*(1-.72*k); zz=zz+k*(.006*np.sin(a*2+f[3])-.012*w); zz=zz
        V.append(np.stack([x+0*a,y+0*a,zz+0*a],-1)); U.append(np.stack([a/TAU_,np.full(n+1,t*.98+.004)],-1))
    V=np.array(V); du=np.roll(V[:,:-1],-1,1)-np.roll(V[:,:-1],1,1); dv=np.gradient(V,axis=0)[:,:-1]; N=norm(np.cross(du,dv)); N=np.concatenate([N,N[:,:1]],1); i=np.arange(len(per)-1)[:,None]*(n+1)+np.arange(n)[None]; F=np.vstack([np.stack([i,i+1,i+n+2],-1).reshape(-1,3),np.stack([i,i+n+2,i+n+1],-1).reshape(-1,3)]); V=V.reshape(-1,3); N=N.reshape(-1,3)
    c,q=0.,1.; V2=np.stack([V[:,2]-.025,V[:,0],V[:,1]],-1); N2=np.stack([N[:,2],N[:,0],N[:,1]],-1); V2[:,2]=np.maximum(V2[:,2]*.92-V2[:,2].min()*.92,0)+.0004; return tri(V2,N2,np.concatenate(U),F,np.zeros((len(V2),4)),np.full(len(F),'M_flor_roxo'))
def pontos_flor(d):
    g=np.random.default_rng(5); c=d['c']; B=[]
    for X,T,q,fase in d['pont']:
        L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(X,axis=0),axis=1))]
        for s in [L[-1]]+[L[-1]-k for k in np.arange(.15,min(L[-1],1.5),.15) if g.random()<.66]:
            if np.interp(s,L,q)<.021: p=np.array([np.interp(s,L,X[:,j]) for j in range(3)]); B.append((p,norm(T[-1]+g.normal(0,.25,3)+[0,0,.25]),fase,g.uniform(.070,.105)))
    return B
def bolas(d,cor):
    """cacho em bola: 11 a 16 trombetas para todo lado"""
    g=np.random.default_rng(6); V0,N0,U0,F0=trombeta(cor); V,N,U,F,K=[],[],[],[],[]; b=0; c=d['c']; cc=np.array([0,0,d['zc']-.4])
    for p,t,fase,r in pontos_flor(d):
        m=int(g.integers(6,9)); w=np.arange(m)+.5; ph=np.arccos(1-1.72*w/m); th=w*2.39996+g.uniform(0,6.28); u=norm(np.cross(t,[.3,.2,1.])); v=np.cross(t,u); D=norm(t*np.cos(ph)[:,None]+(u*np.cos(th)[:,None]+v*np.sin(th)[:,None])*np.sin(ph)[:,None]+g.normal(0,.14,(m,3))); cen=p+t*r*.35
        for dd in D: e=norm(np.cross(dd,[.1,.9,.4])); f=np.cross(dd,e); R=np.stack([e,f,dd],-1); k=g.uniform(.85,1.12)*(r/.07); q=V0@R.T*k; V.append(cen+q); N.append(norm(N0@R.T*.5+dd*.6)); U.append(U0); F.append(F0+b); b+=len(V0); K.append(np.tile([min(p[2]/c['H'],1)**1.6,fase,.5,np.clip(.45+.55*np.linalg.norm((p-cc)/[c['R'],c['R'],c['H']-d['zc']]),0,1)],(len(V0),1)))
    V,N,U,F,K=map(np.concatenate,(V,N,U,F,K)); return tri(V,N,U,F,K,np.full(len(F),'M_flor_'+cor))
def bolas_leve(d,cor):
    g=np.random.default_rng(6); u0,v0,u1,v1=CASA['bola_'+cor]; V,N,U,F,K=[],[],[],[],[]; b=0
    for p,t,fase,r in pontos_flor(d):
        for k in range(2):
            n=norm(g.normal(size=3)*[1,1,.5]+norm(p-[0,0,d['zc']])*.9*(k==0)); l=norm(np.cross(n,[.1,.2,1.])); h=np.cross(n,l); s=r*2.1; V.append(p+np.array([-l-h,l-h,l+h,-l+h])*s*.62+t*r*.3); N.append(np.tile(norm(n*.7+norm(p-[0,0,d['zc']])*.6),(4,1))); U.append([[u0,v0],[u1,v0],[u1,v1],[u0,v1]]); F.append(np.array([[0,1,2],[0,2,3]])+b); K.append(np.tile([min(p[2]/d['c']['H'],1)**1.6,fase,.5,1.],(4,1))); b+=4
    V,N,U,F,K=map(np.concatenate,(V,N,np.array(U,float),F,K)); return tri(V,N,U,F,K,np.full(len(F),'M_folha'))
def vagens(d):
    g=np.random.default_rng(9); V,N,U,F,K=[],[],[],[],[]; b=0
    for X,T,q,fase in d['pont']:
        if g.random()>.35: continue
        for w in range(int(g.integers(1,4))):
            u0,v0,u1,v1=CASA[f'vagem{g.integers(1,5)}']; p=X[-1]; h=g.uniform(.18,.28); dd=norm([g.normal(0,.25),g.normal(0,.25),-1]); a=g.uniform(0,3.14)
            for k in (0,1): l=norm(np.cross(dd,[math.cos(a+k*1.57),math.sin(a+k*1.57),0.])); gn=np.cross(l,dd); V.append(np.array([p-l*h*.12,p+l*h*.12,p+l*h*.12+dd*h,p-l*h*.12+dd*h])); N.append(np.tile(gn,(4,1))); U.append([[u0,v0],[u1,v0],[u1,v1],[u0,v1]]); F.append(np.array([[0,1,2],[0,2,3]])+b); K.append([[min(p[2]/d['c']['H'],1)**1.6,fase,.2+.6*(j>1),1.] for j in range(4)]); b+=4
    V,N,U,F,K=map(np.concatenate,(V,N,np.array(U,float),F,np.array(K))); return tri(V,N,U,F,K,np.full(len(F),'M_folha'))
def folhagem_(d,est,leve=0):
    g=np.random.default_rng(17); c=d['c']; mix,den=MF[est]; O=d['O'][::3] if leve else d['O']; r=g.random(len(O)); O=[o for o,k in zip(O,r) if k<den]; return tri(*(q:=A.monta_folhas(O,g,c['H'],d['zc'],c['R'],mix,leve)),np.full(len(q[3]),'M_folha'))
def nasce(p): d=A.faz(p); d['O']=folhas_ipe(d); return d
def vestidos(d,leve=0): R={'folhas_verao':folhagem_(d,'verao',1.7 if leve else 0),'folhas_outono':folhagem_(d,'outono',1.7 if leve else 0)}; R.update({'flor_'+c:bolas_leve(d,c) for c in CORES} if leve else {'flor':bolas(d,'roxo')}); R['vagens']=vagens(d); return R
def pele(d,leve=False): V,N,U,F,K,M=d['pele'] if not leve else A.tubos(*d['arv'],np.random.default_rng(1),d['c']['H'],leve=True)[:6]; return tri(V,N,U,F,K,np.full(len(F),'M_casca'))
_mats=mats
def mats(): m=_mats(); m.update({'M_flor_'+c:dict(doubleSided=True,pbrMetallicRoughness=dict(baseColorTexture=T(f'T_ipe_flor_{c}_cor.jpg'),metallicFactor=0,roughnessFactor=.55)) for c in CORES}); return m
QL=('folhas_verao','flor_roxo','flor_amarelo','flor_branco')
def longe_ipe(porte):
    """as folhas cruzadas de longe: quatro roupas, dois lados"""
    d=nasce(porte); c=d['c']; L=max(c['H']*1.05,2.5*c['R']); W_=vestidos(d); fo=np.zeros((2048,4096,4),np.uint8)
    for k,q in enumerate(QL): fo[:,k*1024:k*1024+1024]=retrata({'m':pele(d),'f':W_[q] if q in W_ else dict(W_['flor'],M=np.full(len(W_['flor']['M']),'M_flor_'+q[5:]))},L)
    from scipy.ndimage import distance_transform_edt as edt; al=fo[...,3]; i=edt(al<90,return_distances=False,return_indices=True); fo[...,:3]=np.where((al<90)[...,None],fo[i[0],i[1],:3],fo[...,:3]); Image.fromarray(fo,'RGBA').save(f'{SAI}{PRE}longe_{porte}_cor.png')
def juntar_ipe():
    PR.CLONGE=QL; J={}
    for p in PORTE:
        d=nasce(p); c=d['c']; L0={'madeira':pele(d),**vestidos(d)}; L1={'madeira':pele(d,True),**vestidos(d,1)}; L2={'longe_'+q:cruz(p,k,len(QL),max(c['H']*1.05,2.5*c['R'])) for k,q in enumerate(QL)}; J[p]={n:AS.gltf(r,{},mats(),f'{DEST}ipe-{p}-{n}.gltf') for n,r in (('l0',L0),('l1',L1),('l2',L2))}; J[p]['nos']={n:{k:len(q['M']) for k,q in r.items()} for n,r in (('l0',L0),('l1',L1),('l2',L2))}; J[p].update(altura=c['H'],copa=2*c['R'],tronco=2*c['r0'])
    [shutil.copy(SAI+x,DEST+x) for x in os.listdir(SAI) if x.startswith(PRE) and 'caiada' not in x]
    # o chão: tapete solto de 1 m, dois triângulos, para espalhar
    R={}
    for n in ('tapete_roxo','tapete_amarelo','tapete_branco','tapete_folha'): u0,v0,u1,v1=CASA[n]; V=np.array([[-.5,-.5,.004],[.5,-.5,.004],[.5,.5,.004],[-.5,.5,.004]]); R[n]=tri(V,np.tile([0,0,1.],(4,1)),[[u0,v0],[u1,v0],[u1,v1],[u0,v1]],[[0,1,2],[0,2,3]],np.zeros((4,4)),np.full(2,'M_folha'))
    AS.gltf(R,{},mats(),DEST+'ipe-tapetes.gltf'); AS.gltf({'flor_caida_nova':flor_de_perto(0.,1),'flor_caida_meia':flor_de_perto(.45,2),'flor_caida_murcha':flor_de_perto(1.,3)},{},mats(),DEST+'ipe-flor-caida.gltf'); json.dump(dict(sistema='metros, +Y cima; zero no pé do tronco',roupa='mostre madeira e UMA roupa: folhas_verao, folhas_outono ou flor; vagens depois da flor. No l0 a flor é um nó só: a cor é a textura T_ipe_flor_<roxo|amarelo|branco>_cor.jpg. No l1 e no l2, um nó por cor',vento=dict(onde='UV1.x, UV1.y, UV2.x, UV2.y',UV1x='quanto o tronco verga',UV1y='fase do galho',UV2x='quanto a folha treme',UV2y='sombra de dentro da copa'),florada=dict(roxo='junho e julho',amarelo='agosto e setembro',branco='setembro e outubro',dura='4 dias a 2 semanas, sem folha'),troca=dict(l1='a partir de 18 m',l2='a partir de 60 m'),portes=J),open(DEST+'ipe.json','w'),ensure_ascii=False,indent=1)
if __name__=='__main__': k=sys.argv[1]; [longe_ipe(p) for p in PORTE] if k=='longe' else juntar_ipe()
