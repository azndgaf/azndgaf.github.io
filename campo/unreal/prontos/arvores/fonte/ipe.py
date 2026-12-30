"""O ipê: python3 ipe.py assa | longe | junta. Reto, forquilha alta, ramo grosso e pouco; floresce pelado. A flor de perto é trombeta de verdade, não estampa."""
import os; os.environ.update(ARV_SAIDA='/tmp/ipe/',ARV_PRE='T_ipe_',ARV_ESP='ipe')
import arvore as A; from arvore import *
A.PORTE=dict(adulto=dict(H=9.8,R=4.2,fuste=2.5,r0=.170,niv=8,L0=1.62,falha=2.2,sem=8),novo=dict(H=5.9,R=2.2,fuste=1.8,r0=.072,niv=6,L0=.86,falha=.6,sem=17)); A.PONTA=.0062; A.CAIADA=False; PORTE=A.PORTE
def esqueleto_ipe(H,R,fuste,niv,L0,falha,sem,r0):
    """bifurca aos poucos: o tronco segue torto e vai soltando galho em alturas diferentes; cada galho parte em dois desiguais. Um lado fica falho, um galho sobra para fora"""
    g=np.random.default_rng(sem); D=.13; P=[np.array([0,0,0.])]; pai=[-1]; az0=falha; ff=g.uniform(0,6.28,4)
    def envelope(p):                                        # copa irregular: buraco de um lado, dois lóbulos altos, borda roída
        a=math.atan2(p[1],p[0]); h=(p[2]-fuste)/(H-fuste); lado=1-.52*math.exp(-((np.angle(np.exp(1j*(a-az0))))/.62)**2)+.22*math.exp(-((np.angle(np.exp(1j*(a-az0-2.5))))/.35)**2); r=R*lado*(1+.14*math.sin(3*a+ff[0])+.12*math.sin(5.3*h*3+2*a+ff[1]))*max(.15,math.sin(math.pi*min(max(h*.80+.20,0),1))**.7); topo=H*(1+.05*math.sin(2*a+ff[2]))-.9*(1+math.sin(3*a+ff[3]))*min(math.hypot(p[0],p[1])/R,1); return math.hypot(p[0],p[1])/r,p[2]/topo
    def anda(i,d,L,cur,sobe,vag):
        """caminha L metros a partir do nó i, torto, e devolve o último nó e a direção"""
        eixo=norm(g.normal(size=3)); n=max(2,int(L/D))
        for k in range(n):
            if k%5==0: eixo=norm(eixo+g.normal(0,.9,3))
            d=norm(d+np.cross(eixo,d)*cur+g.normal(0,vag,3)+[0,0,sobe]); q=P[i]+d*D; P.append(q); pai.append(i); i=len(P)-1
            e,t=envelope(q)
            if k>1 and (e>1. or t>1.): return i,d,True
        return i,d,False
    def galho(i,d,L,n):
        i,d,fim=anda(i,d,L*g.uniform(.72,1.25),.055,.030 if n>2 else .045,.030)
        if n==0 or fim and (n>4 or g.random()<.45): return
        u=norm(np.cross(d,g.normal(size=3))); v=np.cross(d,u); a=g.uniform(0,6.28); w=u*math.cos(a)+v*math.sin(a); t1,t2=g.uniform(.16,.36),g.uniform(.50,.85); galho(i,norm(d*math.cos(t1)+w*math.sin(t1)),L*g.uniform(.70,.86),n-1); galho(i,norm(d*math.cos(t2)-w*math.sin(t2)),L*g.uniform(.55,.78),n-1)
        if g.random()<.42: b=a+1.57; w=u*math.cos(b)+v*math.sin(b); j=max(i-int(g.integers(2,6)),1); galho(j,norm(d*math.cos(.9)+w*math.sin(.9)),L*.50,max(n-3,0))
    i,d,_=anda(0,np.array([.03,.02,1.]),fuste,.030,.10,.012); az=g.uniform(0,6.28); alt=0
    for k in range(6 if niv>6 else 4):                                  # o tronco continua e emagrece
        az+=2.4+g.normal(0,.35); t=g.uniform(.62,.98); la=norm(np.array([math.cos(az)*math.sin(t),math.sin(az)*math.sin(t),math.cos(t)])+d*.15); galho(i,la,L0*(1.05-.11*k)*g.uniform(.85,1.2),niv-2-max(k-2,0)); d=norm(d-la*[.30,.30,0]+[0,0,.10]); i,d,fim=anda(i,d,(H-fuste)*g.uniform(.10,.17),.045,.05,.020)
        if fim: break
    galho(i,d,L0*.62,max(niv-4,1)); P_=np.array(P); return P_,np.array(pai),g,fuste+(H-fuste)*.46
A.esqueleto=esqueleto_ipe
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
TIPOS=('nova','deitada','mole','dobrada','amassada','pisada','petala','rasgada')
def flor_de_perto(tipo,sem=1):
    """a que caiu: pétala de papel de seda. Tubo murcho que desaba, borda que enrola e seca, dobra, amassado, pisada, pétala solta"""
    g=np.random.default_rng(sem*7+TIPOS.index(tipo)); n,m=64,17; a=np.arange(n+1)/n*TAU_; t=np.linspace(0,1,m); f=g.uniform(0,6.28,12); A2,T2=np.meshgrid(a,t); r=np.interp(T2,[0,.1,.3,.5,.62,.75,.88,1],[.0028,.0034,.0078,.0115,.0140,.0195,.0250,.0305]); z=np.interp(T2,[0,.1,.3,.5,.62,.75,.88,1],[0,.006,.020,.032,.040,.0452,.0472,.0462]); w=ss(.58,1.,T2); fenda=np.abs(np.cos(A2*2.5))**.40; r=r*(1-w*.42*(1-fenda)); cr=w*(.0030*np.sin(A2*9+f[0]+2*T2)+.0019*np.sin(A2*21+f[1])+.0011*np.sin(A2*37+f[2])); r=r+w*.0016*np.sin(A2*15+f[3]); x,y,zz=r*np.cos(A2),r*np.sin(A2)*(1+.12*np.sin(A2+f[4])),z+cr-w**2*g.uniform(.002,.007)*(1+np.sin(A2*2+f[5])); V=np.stack([zz-.024,x,y],-1)          # deita: o tubo vira X, Z é o alto
    ru=lambda q,k,s: sum(np.sin(q[...,0]*k*(1+.4*i)*math.cos(i*2.1+s)+q[...,1]*k*(1+.4*i)*math.sin(i*2.1+s)+f[6+i])/(1+.6*i) for i in range(4)); col=0
    if tipo=='petala': k=(A2>1.32)&(A2<2.46); 
    alt={'nova':1.,'deitada':.78,'mole':.34,'dobrada':.30,'amassada':.22,'pisada':.045,'petala':.35,'rasgada':.40}[tipo]; mz=V[...,2].min(); Z=(V[...,2]-mz)
    if tipo in('mole','dobrada','amassada','pisada','rasgada'):
        ci=ss(-.004,.006,V[...,2]); Z=Z*alt*(.30+.25*ci)+(.0022*(tipo!='pisada')+.0006)*ci; V[...,1]=V[...,1]*(1.18 if tipo=='pisada' else 1.05); amp={'mole':.0013,'dobrada':.0014,'amassada':.0030,'pisada':.00035,'rasgada':.0016}[tipo]; Z=Z+amp*(1.2+ru(V,190.,sem))+w*amp*.45*ru(V,300.,sem+2); V[...,0]+=.0013*ru(V,170.,sem+1)*w; V[...,1]+=.0013*ru(V,150.,sem+4)*w; col={'mole':1,'dobrada':1,'amassada':2,'pisada':3,'rasgada':2}[tipo]
    else: Z=Z*alt+.0007*(1+ru(V,260.,sem))*w; b_=np.array([Z[j].min() for j in range(m)]); b_=np.minimum.accumulate(b_)*.0+b_; Z=Z-np.interp(V[...,0],V[:,0,0]+np.arange(m)*1e-7,b_)*ss(.022,-.024,V[...,0])
    V[...,2]=Z
    if tipo=='dobrada': x0=.008; k=V[...,0]>x0; V[...,2]=np.where(k,.0062+.35*(V[...,0]-x0)*np.exp(-(V[...,0]-x0)/.006)+Z*.5,Z); V[...,0]=np.where(k,2*x0-V[...,0],V[...,0]); V[...,1]=np.where(k,V[...,1]*.9+.004,V[...,1])
    i=np.arange(m-1)[:,None]*(n+1)+np.arange(n)[None]; F=np.vstack([np.stack([i,i+1,i+n+2],-1).reshape(-1,3),np.stack([i,i+n+2,i+n+1],-1).reshape(-1,3)]); am=A2.ravel()[F].mean(1); tm=T2.ravel()[F].mean(1)
    if tipo=='petala': F=F[(am>1.32)&(am<2.46)&(tm>.45)]; V[...,2]=.0012+.10*(np.abs(V[...,1]-V[...,1][8:,15:25].mean())**1.0)*.6+.0010*ru(V,300.,sem); col=1
    if tipo=='rasgada': F=F[~((am>3.7)&(am<4.9)&(tm>.62+.10*np.sin(am*14)))]
    V=V.reshape(-1,3); 
    if tipo=='petala': V=V-[*V[np.unique(F)].mean(0)[:2],0]
    N=np.zeros_like(V); fn=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]); [np.add.at(N,F[:,j],fn) for j in range(3)]; N=norm(N); N[np.linalg.norm(N,axis=1)<.5]=[0,0,1]; V[:,2]=np.maximum(V[:,2],.0003); U=np.stack([(col+.01+.98*A2/TAU_)/4,T2*.98+.01],-1).reshape(-1,2); return tri(V,N,U,F,np.zeros((len(V),4)),np.full(len(F),'M_caida_roxo'))
def tapete_perto(sem=3,n=150):
    """1 m de chão com flor de verdade, em montinho: junta onde junta, falta onde falta"""
    g=np.random.default_rng(sem); pr=[.09,.13,.20,.15,.17,.12,.09,.05]; mod={(t,k):flor_de_perto(t,k) for t in TIPOS for k in (1,2)}; P,N,U=[],[],[]; cen=g.uniform(-.28,.28,(4,2)); topo=np.zeros((60,60))
    while len(P)<n:
        q=cen[g.integers(0,4)]+g.normal(0,.13,2) if g.random()<.66 else g.uniform(-.42,.42,2)
        if np.abs(q).max()>.43: continue
        m=mod[TIPOS[g.choice(8,p=pr)],int(g.integers(1,3))]; a=g.uniform(0,6.28); R=np.array([[math.cos(a),-math.sin(a),0],[math.sin(a),math.cos(a),0],[0,0,1]]); i,j=((q+.5)*60).astype(int); h=topo[max(i-1,0):i+2,max(j-1,0):j+2].max(); topo[max(i-1,0):i+2,max(j-1,0):j+2]=min(h+.0035,.012); k=g.uniform(.88,1.15); P.append(m['P']@R.T*k+[*q,h]); N.append(m['N']@R.T); U.append(m['UV'])
    P,N,U=map(np.concatenate,(P,N,U)); return dict(P=P,N=N,UV=U,C=np.zeros((len(P),4),np.float32),M=np.full(len(P)//3,'M_caida_roxo'))
def tapete_foto():
    """o tapete de longe é a foto de cima do tapete de perto, em luz de céu"""
    R=tapete_perto(); fo=np.zeros((1024,3072,4),np.uint8)
    for k,c in enumerate(CORES):
        bpy.ops.wm.read_factory_settings(use_empty=True); S=ceu(1024,1024,32,0.,(-.35,.25,-.9)); S.render.film_transparent=True; S.view_settings.view_transform='Standard'; S.view_settings.look='None'; S.render.image_settings.color_mode='RGBA'; bpy.data.lights['sol'].energy=1.6; S.world.node_tree.nodes['Background'].inputs[1].default_value=.75; m=mat_caida(c); obj('t',R['P'],R['N'],R['UV'],np.arange(len(R['P'])).reshape(-1,3),[m]); cm=S.camera; cm.data.type='ORTHO'; cm.data.ortho_scale=1.; cm.location=(0,0,2); cm.rotation_euler=(0,0,0); S.render.filepath=SAI+'tp.png'; bpy.ops.render.render(write_still=True); fo[:,k*1024:k*1024+1024]=np.asarray(Image.open(SAI+'tp.png'))
    from scipy.ndimage import distance_transform_edt as edt; al=fo[...,3]; i=edt(al<90,return_distances=False,return_indices=True); fo[...,:3]=np.where((al<90)[...,None],fo[i[0],i[1],:3],fo[...,:3]); Image.fromarray(fo,'RGBA').save(SAI+PRE+'tapete_flor_cor.png')
def mat_caida(c):
    m=bpy.data.materials.new('caida'); m.use_nodes=True; t=m.node_tree; b=t.nodes['Principled BSDF']; i=t.nodes.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(f'{SAI}T_ipe_caida_{c}_cor.jpg',check_existing=True); L=t.links.new; L(i.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.62; tr=t.nodes.new('ShaderNodeBsdfTranslucent'); L(i.outputs[0],tr.inputs[0]); x=t.nodes.new('ShaderNodeMixShader'); x.inputs[0].default_value=.45; L(b.outputs[0],x.inputs[1]); L(tr.outputs[0],x.inputs[2]); L(x.outputs[0],t.nodes['Material Output'].inputs[0]); return m
def pontos_flor(d):
    """só na ponta do ramo: três a seis bolas encostadas fazem um cacho cheio; entre um cacho e outro passa céu"""
    g=np.random.default_rng(5); B=[]
    for X,T,q,fase in d['pont']:
        if q[-2]>.03 or g.random()<.10: continue
        t=norm(T[-1]+[0,0,.35]); m=int(g.integers(5,10)); r0=g.uniform(.090,.140)
        for k in range(m): o=g.normal(size=3); o=norm(o)*r0*(0 if k==0 else g.uniform(.75,1.15)); B.append((X[-1]+t*r0*.5+o,norm(t*.6+norm(o+1e-9)*(k>0)),fase,g.uniform(.062,.082),X[-1]))
    return B
def bolas(d,cor):
    """cacho em bola: 11 a 16 trombetas para todo lado"""
    g=np.random.default_rng(6); V0,N0,U0,F0=trombeta(cor); V,N,U,F,K=[],[],[],[],[]; b=0; c=d['c']; cc=np.array([0,0,d['zc']-.4])
    for p,t,fase,r,pe in pontos_flor(d):
        m=int(g.integers(6,9)); w=np.arange(m)+.5; ph=np.arccos(1-1.72*w/m); th=w*2.39996+g.uniform(0,6.28); u=norm(np.cross(t,[.3,.2,1.])); v=np.cross(t,u); D=norm(t*np.cos(ph)[:,None]+(u*np.cos(th)[:,None]+v*np.sin(th)[:,None])*np.sin(ph)[:,None]+g.normal(0,.14,(m,3))); cen=p+t*r*.35
        for dd in D: e=norm(np.cross(dd,[.1,.9,.4])); f=np.cross(dd,e); R=np.stack([e,f,dd],-1); k=g.uniform(.85,1.12)*(r/.07); q=V0@R.T*k; V.append(cen+q); N.append(norm(N0@R.T*.5+dd*.6)); U.append(U0); F.append(F0+b); b+=len(V0); K.append(np.tile([min(p[2]/c['H'],1)**1.6,fase,.5,np.clip(.45+.55*np.linalg.norm((p-cc)/[c['R'],c['R'],c['H']-d['zc']]),0,1)],(len(V0),1)))
    M=[np.full(sum(len(f) for f in F),'M_flor_'+cor)]          # cabinho de cada bola, para nenhuma ficar solta no ar
    for p,t,fase,r,pe in pontos_flor(d):
        e=p+t*r*.3-pe
        if np.linalg.norm(e)<.03: continue
        l=norm(np.cross(e,[.2,.9,.3])); h=norm(np.cross(e,l)); tri3=[l,-.5*l+.87*h,-.5*l-.87*h]; V.append(np.array([pe+x*.0032 for x in tri3]+[pe+e*.55+norm(t)*.012+x*.0026 for x in tri3]+[pe+e+x*.0024 for x in tri3])); N.append(np.array(tri3*3)); U.append(np.array([[i/40,j*.1] for j in range(3) for i in range(3)])); F.append(np.array([q for j in (0,3) for i in range(3) for q in ([j+i,j+(i+1)%3,j+3+(i+1)%3],[j+i,j+3+(i+1)%3,j+3+i])])+b); b+=9; K.append(np.tile([min(p[2]/c['H'],1)**1.6,fase,.3,.8],(9,1))); M.append(np.full(12,'M_casca'))
    V,N,U,F,K=map(np.concatenate,(V,N,U,F,K)); return tri(V,N,U,F,K,np.concatenate(M))
def bolas_leve(d,cor):
    g=np.random.default_rng(6); u0,v0,u1,v1=CASA['bola_'+cor]; V,N,U,F,K=[],[],[],[],[]; b=0
    for p,t,fase,r,pe in pontos_flor(d):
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
def mats(): m=_mats(); m.update({'M_flor_'+c:dict(doubleSided=True,pbrMetallicRoughness=dict(baseColorTexture=T(f'T_ipe_flor_{c}_cor.jpg'),metallicFactor=0,roughnessFactor=.55)) for c in CORES}); m.update({'M_caida_'+c:dict(doubleSided=True,pbrMetallicRoughness=dict(baseColorTexture=T(f'T_ipe_caida_{c}_cor.jpg'),metallicFactor=0,roughnessFactor=.62)) for c in CORES}); m['M_tapete_flor']=dict(doubleSided=True,alphaMode='MASK',alphaCutoff=.4,pbrMetallicRoughness=dict(baseColorTexture=T('T_ipe_tapete_flor_cor.png'),metallicFactor=0,roughnessFactor=.7)); return m
QL=('folhas_verao','flor_roxo','flor_amarelo','flor_branco')
def longe_ipe(porte):
    """as folhas cruzadas de longe: quatro roupas, dois lados"""
    d=nasce(porte); c=d['c']; L=max(c['H']*1.05,2.5*c['R']); W_=vestidos(d); fo=np.zeros((2048,4096,4),np.uint8)
    for k,q in enumerate(QL): fo[:,k*1024:k*1024+1024]=retrata({'m':pele(d),'f':W_[q] if q in W_ else dict(W_['flor'],M=np.where(W_['flor']['M']=='M_casca','M_casca','M_flor_'+q[5:]))},L)
    from scipy.ndimage import distance_transform_edt as edt; al=fo[...,3]; i=edt(al<90,return_distances=False,return_indices=True); fo[...,:3]=np.where((al<90)[...,None],fo[i[0],i[1],:3],fo[...,:3]); Image.fromarray(fo,'RGBA').save(f'{SAI}{PRE}longe_{porte}_cor.png')
def juntar_ipe():
    PR.CLONGE=QL; J={}
    for p in PORTE:
        d=nasce(p); c=d['c']; L0={'madeira':pele(d),**vestidos(d)}; L1={'madeira':pele(d,True),**vestidos(d,1)}; L2={'longe_'+q:cruz(p,k,len(QL),max(c['H']*1.05,2.5*c['R'])) for k,q in enumerate(QL)}; J[p]={n:AS.gltf(r,{},mats(),f'{DEST}ipe-{p}-{n}.gltf') for n,r in (('l0',L0),('l1',L1),('l2',L2))}; J[p]['nos']={n:{k:len(q['M']) for k,q in r.items()} for n,r in (('l0',L0),('l1',L1),('l2',L2))}; J[p].update(altura=c['H'],copa=2*c['R'],tronco=2*c['r0'])
    [shutil.copy(SAI+x,DEST+x) for x in os.listdir(SAI) if x.startswith(PRE) and 'caiada' not in x]
    # o chão: tapete solto de 1 m, dois triângulos, para espalhar
    R={}
    V=np.array([[-.5,-.5,.004],[.5,-.5,.004],[.5,.5,.004],[-.5,.5,.004]]); q4=lambda u0,v0,u1,v1,m:tri(V,np.tile([0,0,1.],(4,1)),[[u0,v0],[u1,v0],[u1,v1],[u0,v1]],[[0,1,2],[0,2,3]],np.zeros((4,4)),np.full(2,m)); R={'tapete_'+c:q4(k/3,0,(k+1)/3,1,'M_tapete_flor') for k,c in enumerate(CORES)}; R['tapete_folha']=q4(*CASA['tapete_folha'],'M_folha')
    AS.gltf(R,{},mats(),DEST+'ipe-tapetes.gltf'); AS.gltf({'tapete_perto_a':tapete_perto(3),'tapete_perto_b':tapete_perto(11,95)},{},mats(),DEST+'ipe-tapete-perto.gltf'); AS.gltf({f'caida_{t}':flor_de_perto(t,1) for t in TIPOS},{},mats(),DEST+'ipe-flor-caida.gltf'); json.dump(dict(sistema='metros, +Y cima; zero no pé do tronco',roupa='mostre madeira e UMA roupa: folhas_verao, folhas_outono ou flor; vagens depois da flor. No l0 a flor é um nó só: a cor é a textura T_ipe_flor_<roxo|amarelo|branco>_cor.jpg. No l1 e no l2, um nó por cor',vento=dict(onde='UV1.x, UV1.y, UV2.x, UV2.y',UV1x='quanto o tronco verga',UV1y='fase do galho',UV2x='quanto a folha treme',UV2y='sombra de dentro da copa'),florada=dict(roxo='junho e julho',amarelo='agosto e setembro',branco='setembro e outubro',dura='4 dias a 2 semanas, sem folha'),troca=dict(l1='a partir de 18 m',l2='a partir de 60 m'),portes=J),open(DEST+'ipe.json','w'),ensure_ascii=False,indent=1)
if __name__=='__main__': k=sys.argv[1]; ([longe_ipe(p) for p in PORTE],tapete_foto()) if k=='longe' else juntar_ipe()
