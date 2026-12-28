"""Forma de contato e pontos de pega (campo/fisica/CONTATO.md e campo/anima/PEGAS.md) dos modelos com malha própria.
Uso, de dentro de campo/carros, depois do faz_proprio: python3 catalogo/contato.py ID [saida]   -> ID-contato.json: `objetos` {id, no, forma, pegas} e `fixos` {id, no, forma}.
Tudo no zero do carro (o mesmo da malha), +Y cima, +Z frente, +X esquerda. `no` é a peça que carrega a forma: porta que anda leva a dela."""
import os,sys,json,numpy as np
from scipy.spatial import cKDTree,ConvexHull
A=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path[:0]=[os.path.join(A,'catalogo'),A]; rng=np.random.default_rng(3)
g=lambda a:[round(float(a[1]),4),round(float(a[2]),4),round(float(a[0]),4)]                          # ateliê -> glTF
norm=lambda v:np.asarray(v,float)/np.linalg.norm(v)
class Malha:
    def __init__(s,id_): D=np.load(f'/tmp/{id_}.npz'); s.T=D['v'][D['f']]; s.p=D['p'].astype(str); s.m=D['nomes'].astype(str)[D['m']]; s.a=np.linalg.norm(np.cross(s.T[:,1]-s.T[:,0],s.T[:,2]-s.T[:,0]),axis=1)/2
    def pontos(s,pecas,passo=.018,mat=None,filtro=None):
        k=np.isin(s.p,pecas)&(np.isin(s.m,mat) if mat else True); w=np.where(k)[0]
        if not len(w): return np.zeros((0,3))
        n=np.maximum(1,np.ceil(s.a[w]/passo**2*1.6).astype(int)); j=np.repeat(w,n); r=rng.random((len(j),2)); r=np.where(r.sum(1,keepdims=True)>1,1-r,r); t=s.T[j]; q=np.vstack([t[:,0]+(t[:,1]-t[:,0])*r[:,:1]+(t[:,2]-t[:,0])*r[:,1:],s.T[w].reshape(-1,3)]); return q if filtro is None else q[filtro(q)]
_d=[(x,y,z) for x in (-1,0,1) for y in (-1,0,1) for z in (-1,0,1) if (x,y,z)!=(0,0,0)]; DIR=np.array([norm(a) for a in _d]+[norm((x*a,y*b,z*c)) for a,b,c in ((1,.35,.1),(.1,1,.35),(.35,.1,1),(1,.1,.35),(.35,1,.1),(.1,.35,1)) for x in (-1,1) for y in (-1,1) for z in (-1,1)])
def casco(q,pele=.004):
    """casco convexo com poucos pontos: os extremos em 74 direções, no espaço da própria peça; chapa plana ganha 8 mm de espessura"""
    c=q.mean(0); u,s,B=np.linalg.svd((q-c)[rng.integers(0,len(q),min(len(q),4000))],full_matrices=False); w=(q-c)@B.T; h=np.maximum(np.ptp(w,axis=0),.008); e=w[np.unique(((w/h)@DIR.T).argmax(0))]
    if np.ptp(w[:,2])<.012: e=np.vstack([e+[0,0,pele],e-[0,0,pele]])
    p=e@B+c; H=ConvexHull(p,qhull_options='QJ'); return p[H.vertices],p[H.simplices],H
def cascos(P,tol=.042,cheio=False,menor=.08):
    """parte a casca em cascos convexos: divide enquanto sobrar face do casco longe da malha (vão de porta, janela, curva)"""
    if len(P)<8: return []
    K=cKDTree(P); o=[]; pilha=[P]
    while pilha:
        q=pilha.pop(); v,T,H=casco(q); d=np.ptp(q,axis=0); ar=np.linalg.norm(np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]),axis=1); n=min(4000,max(200,int(ar.sum()/2/.03**2))); k=rng.choice(len(T),n,p=ar/ar.sum()); r=rng.random((n,2)); r=np.where(r.sum(1,keepdims=True)>1,1-r,r); x=T[k,0]+(T[k,1]-T[k,0])*r[:,:1]+(T[k,2]-T[k,0])*r[:,1:]; f=K.query(x)[0]
        if cheio or d.max()<menor or np.quantile(f,.965)<tol: o.append(v); continue
        melhor=None; pior=x[f>tol]; m0=len(pior)
        for i in range(3):
            if d[i]<menor: continue
            a=q[:,i].min()
            for z in np.r_[a+d[i]*np.array([.5,.3,.7,.12,.88]),np.quantile(pior[:,i],[.02,.98])]:
                l=q[:,i]<=z
                if l.sum()<30 or (~l).sum()<30: continue
                c=0
                for y in (q[l],q[~l]):
                    _,T2,_=casco(y); a2=np.linalg.norm(np.cross(T2[:,1]-T2[:,0],T2[:,2]-T2[:,0]),axis=1); k2=rng.choice(len(T2),240,p=a2/a2.sum()); r2=rng.random((240,2)); r2=np.where(r2.sum(1,keepdims=True)>1,1-r2,r2); c+=np.maximum(K.query(T2[k2,0]+(T2[k2,1]-T2[k2,0])*r2[:,:1]+(T2[k2,2]-T2[k2,0])*r2[:,1:])[0]-tol*.5,0).mean()*a2.sum()
                if melhor is None or c<melhor[0]: melhor=(c,l)
        if melhor is None: o.append(v); continue
        pilha+=[q[melhor[1]],q[~melhor[1]]]
    return o
def cx(ab): a,b=(np.asarray(x,float) for x in ab); c,h=(a+b)/2,(b-a)/2; return g(c)+[round(float(h[1]),4),round(float(h[2]),4),round(float(h[0]),4)]
def cap(P,r): return [g(a)+g(b)+[r] for a,b in zip(P,P[1:])]
def pega(tipo,p,palma,dedos,r,nome=None,mao='qualquer',preso=True):
    d=dict(nome=nome) if nome else {}; pl=norm(palma); de=np.asarray(dedos,float); de=norm(de-pl*(de@pl)); return dict(d,tipo=tipo,p=g(p),palma=g(pl),dedos=g(de),r=r,mao=mao,preso=preso)
def barra(P,r,palma,dedos,nome=None,mao='qualquer',t=.5):
    P=np.array(P,float); i=int(np.argmax(np.linalg.norm(np.diff(P,axis=0),axis=1))); return pega('cilindro_grosso' if r>=.012 else 'cilindro_fino',P[i]+(P[i+1]-P[i])*t,palma,dedos,r,nome,mao)
def onibus(id_):
    M=Malha(id_); F=json.load(open(f'/tmp/{id_}-ficha.json')); bus=id_=='lotado'; O=[]; tb=lambda *p:[t for t in F['tubos'] if t[0] in p]
    def poe(nome,no,cxs=(),caps=(),toros=(),pegas=(),obs=None): f={}; cv=[a for a in cxs if not isinstance(a,tuple)]; cxs=[a for a in cxs if isinstance(a,tuple)]; [f.__setitem__('cascos',[[g(b) for b in a] for a in cv]) for _ in cv[:1]]; [f.__setitem__(k,v) for k,v in (('caixas',[cx(a) for a in cxs]),('capsulas',list(caps)),('toros',list(toros))) if len(v)]; O.append(dict(id=f'{id_}/{nome}',no=no,forma=f,pegas=list(pegas),**(dict(obs=obs) if obs else {})))
    # carroceria, por parte
    for nome,pc,kw in (('lateral_e',['lateral_e'],{}),('lateral_d',['lateral_d'],{}),('vidro_e',['vidro_e'],{}),('vidro_d',['vidro_d'],{}),('frente',['frente','parachoque_f','farol','grade','letreiro_f'],{}),('parabrisa',['parabrisa'],{}),('traseira',['traseira','parachoque_t','tampa_motor','lanterna','letreiro_t'],{}),('vidro_t',['vidro_t'],{}),('teto',['teto'],{}),('ar',['ar'],dict(cheio=True))):
        poe(nome,pc[0],cascos(M.pontos(pc),**kw))
    y1=max(abs(b[1]) for b in F['bancos'])+.12; dentro=lambda q:np.abs(q[:,1])<y1
    poe('piso','interior',cascos(np.vstack([M.pontos(['interior'],mat=['plastico','carpete','ambar']),M.pontos(['interior'],mat=['painel_claro'],filtro=dentro)]),tol=.04))
    # posto do motorista
    xb=F['motorista']['assento'][0]; frente=lambda q:q[:,0]>xb+.32
    poe('painel','posto',cascos(M.pontos(['posto'],mat=['painel','mostrador'],filtro=lambda q:frente(q)&(q[:,2]>.55)))); rest=M.pontos(['posto'],filtro=lambda q:(q[:,0]<xb-.35)); poe('divisoria','posto',cascos(rest)) if len(rest)>50 else None
    banco=lambda x,y,z:[((x-.205,y-.205,z+.39),(x+.235,y+.205,z+.455))]+[((x-.225-.16*(h-.43)-.014,y-.205,z+h-.089),(x-.185-.16*(h-.43)+.026,y+.205,z+h+.089)) for h in (.543,.720,.897)]
    a=F['motorista']['assento']; z=a[2]-.455; poe('banco_motorista','posto',banco(a[0],a[1],z)+[((a[0]-.16,a[1]-.15,z-.03),(a[0]+.16,a[1]+.15,z+.39))])
    v,e=np.array(F['motorista']['volante']),norm(F['motorista']['eixo_volante']); rv=F['motorista']['raio']; lado=np.array([0,1.,0]); pg=[]
    for s,mao in ((1,'E'),(-1,'D')): r=lado*s; tg=np.cross(e,r); p=v+r*rv; pg.append(pega('cilindro_grosso',p,-r,-e,.015,'aro_'+mao.lower(),mao))
    poe('volante','volante',caps=sum((cap(P,r) for _,P,r in tb('volante','posto') if len(P)<=3 and r>.025),[]),toros=[g(v)+g(e)+[rv,.015]],pegas=pg)
    # bancos com pega-mão
    al=[(np.array(P),r) for _,P,r in tb('bancos') if len(P)==4]
    for i,(x,y,zq) in enumerate(F['bancos']):
        z=zq-.455; c,pg=[],[]
        for P,r in al:
            if abs(P[0,0]-(x-.27))<.02 and abs(P[:,1].mean()-y)<.12: c+=cap(P,r); pg.append(pega('cilindro_grosso',(P[1]+P[2])/2,(0,0,-1),(1,0,0),r,'encosto'))
        if any(len(P)==2 and abs(P[0][0]-(x-.02))<.01 and abs(P[0][1]-y)<.01 for _,P,r in tb('bancos')): c+=cap([(x-.02,y,z),(x-.02,y,z+.40)],.020)
        pg.append(pega('palma',(x-.28,y,z+.986),(0,0,-1),(1,0,0),.001,'apoio'))
        poe(f'banco_{i+1:02d}','bancos',banco(x,y,z),c,pegas=pg)
    # ferros: cada um é um objeto, com pega na altura da mão de quem está em pé
    n=0
    for _,P,r in tb('ferros'):
        P=np.array(P); n+=1; s=np.sign(P[:,1].mean()) or 1; em=abs(P[-1,2]-P[0,2])>1.2 and len(P)==2
        if em: z0=P[:,2].min(); pg=[pega('cilindro_grosso',(P[0,0],P[0,1],z0+h),(0,s,0),(1,0,0),r,q) for h,q in ((1.25,'peito'),(1.55,'alto'),(.95,'crianca')) if z0+h<P[:,2].max()-.05]
        elif np.ptp(P[:,0])>2: pg=[pega('cilindro_grosso',P[1]+(P[2]-P[1])*t,(0,0,1),(0,s,0),r) for t in (.2,.4,.6,.8)]
        else: pg=[barra(P,r,(0,0,-1),(1,0,0))]
        poe(f'ferro_{n:02d}','ferros',caps=cap(P,r),pegas=pg)
    vd=M.pontos(['ferros'],mat=['vidro']); poe('anteparo','ferros',cascos(vd)) if len(vd) else None
    for i,c in enumerate(F['alcas']): c=np.array(c); poe(f'alca_{i+1:02d}','ferros',caps=cap([c+[0,0,.05],c+[0,0,.165]],.006),toros=[g(c)+[0,0,1]+[.0475,.006]],pegas=[pega('cilindro_fino',c-[0,0,.0475],(0,0,1),(0,np.sign(c[1]),0),.006)])
    # catraca
    q=M.pontos(['catraca']); poe('catraca','catraca',cascos(q,cheio=True)); B=tb('catraca_giro'); poe('catraca_giro','catraca_giro',caps=sum((cap(P,r) for _,P,r in B),[]),pegas=[barra(P,r,(-1,0,0),(0,0,1) if abs((np.array(P[1])-P[0])[1])>.2 else (0,1,0),t=.7) for _,P,r in B],obs='empurra no sentido -Z (para trás do carro)')
    # portas: a forma anda com a folha
    fl=[a['no'] for p in F['portas'] for a in p['folhas']]
    for no in fl:
        t=[(P,r) for _,P,r in tb(no)]; s=np.sign(np.mean([p[1] for p in t[0][0]])); poe(no,no,cascos(M.pontos([no],mat=['preto_liso','vidro','plastico','borracha'])),sum((cap(P,r) for P,r in t),[]),pegas=[barra(P,r,(0,s,0),(1,0,0),'pega_mao') for P,r in t])
    if F.get('porta_motorista'):
        t=[(np.array(P),r) for _,P,r in tb('macaneta_f_e')][0]; m=(t[0][1]+t[0][2])/2; poe('porta_motorista','porta_motorista',cascos(M.pontos(['porta_motorista']))); poe('macaneta_f_e','macaneta_f_e',caps=cap(*t),pegas=[pega('gancho',m,(0,0,1),(0,-1,0),t[1],'puxar','E')],obs='por fora; 28 mm livres atrás da barra')
        est=[(P,r) for _,P,r in tb('porta_motorista')]; poe('estribo','lateral_e',caps=sum((cap(P,r) for P,r in est),[]))
    for l in 'ed': poe('retrovisor_'+l,'retrovisor_'+l,cascos(M.pontos(['retrovisor_'+l],filtro=lambda q,l=l:q[:,2]<(2.80 if bus else 2.30)),cheio=True),sum((cap(P,r) for _,P,r in tb('retrovisor_'+l)),[]))
    rodas(O,id_,F); return O,M,F
def rodas(O,id_,F): pass          # as do ônibus e do micro estão em ID.json, `rodas`: a física já as trata como roda
def moto():
    M=Malha('street160'); F=json.load(open('/tmp/street160-ficha.json')); O=[]; R=F['raio']; L=F['entre_eixos']; tubos={}
    for p,P,r in F['tubos']: tubos.setdefault(p,[]).append((P,r)) if r>=.005 else None
    fino={'alca','guidao','manete','bainha','garfo','cavalete','pedaleira','pedais','escape','quadro','retrovisor_e','retrovisor_d'}; pega_={}
    b3=np.array([-.505+L/2,.373,1.036]); d3=norm(b3-[-.392+L/2,.150,1.052]); pg=[]
    for s,mao in ((1,'E'),(-1,'D')): k=np.array([1,s,1]); pg.append(pega('cilindro_grosso',(b3-d3*.058)*k,(.45,0,-.9),(1,0,0),.0168,'manopla_'+mao.lower(),mao))
    al=[P for P,r in tubos['alca']]; pa=[pega('cilindro_fino',(np.array(P[1])+np.array(P[2]))/2,(0,0,-1),(0,np.sign(P[1][1]),0),.0105,'garupa_'+('e' if P[1][1]>0 else 'd'),'E' if P[1][1]>0 else 'D') for P in al]
    for no in sorted(set(M.p)):
        f=dict(id='street160/'+no,no=no,forma={},pegas=[])
        if no in ('roda_f','roda_t'): x,w=(L/2,.080) if no=='roda_f' else (-L/2,.100); f['forma']=dict(toros=[g((x,0,R))+[1,0,0]+[round(R-w*.5,4),w*.5]],cascos=[[g((x+(R-w)*np.cos(t),y,R+(R-w)*np.sin(t))) for t in np.linspace(0,2*np.pi,13)[:-1] for y in (-.035,.035)]])
        else:
            cs=[] if no in fino-{'escape','guidao','pedaleira','retrovisor_e','retrovisor_d','quadro'} else cascos(M.pontos([no],.006),tol=.022,menor=.05,cheio=no in ('farol','lanterna','painel','pisca_f','pisca_t','placa_t','corrente','capa_corrente'))
            if cs: f['forma']['cascos']=[[g(b) for b in a] for a in cs]
            ca=sum((cap(P,r) for P,r in tubos.get(no,[])),[])
            if no=='guidao': ca+=[g((b3-d3*.12)*[1,s,1])+g(b3*[1,s,1])+[.0168] for s in (1,-1)]
            if ca: f['forma']['capsulas']=ca
        f['pegas']=pg if no=='guidao' else pa if no=='alca' else []
        if f['forma']: O.append(f)
    return O,M,F
def bau(): return dict(id='bau-entrega',no='bau',forma=dict(caixas=[[0,.22,0,.22,.22,.22]]),pegas=[pega('palma',(0,s*.219,.20),(0,-s,0),(1,0,0),.001,'lado_'+m.lower(),m,False) for s,m in ((1,'E'),(-1,'D'))])
def carro(id_):
    """carro do ateliê (hatch, sedã, SUV, picape): roda depois do faz_ficha.py ID"""
    import especiais,acabamentos,hatch; from projeto import projeta
    especiais.ESP.update(acabamentos.ESP); c=projeta(id_); C,_=hatch.monta(c,.03); M=Malha(id_); O=[]; tem=set(M.p)
    J=lambda q:[a for a in (q,q+'_e',q+'_d') if a in tem]
    def poe(nome,no,forma,pegas=()): O.append(dict(id=f'{id_}/{nome}',no=no,forma={k:v for k,v in forma.items() if v},pegas=list(pegas)))
    G=lambda cs:[[g(b) for b in a] for a in cs]; P=lambda *q,passo=.017,**k:M.pontos(sum((J(a) for a in q),[]),passo,**k); fe=lambda *q,tol=.030,menor=.07,**k:G(cascos(P(*q,**{a:k.pop(a) for a in ('mat','filtro') if a in k}),tol=tol,menor=menor,**k))
    pic=c.get('cacamba'); arco=pic and pic.get('arco'); xb=pic and pic['x_vao']
    poe('carroceria','carroceria',dict(cascos=fe('carroceria',tol=.038,menor=.10)))
    for q in ('teto','capo','paralama','parachoque_f','parachoque_t','parabrisa','vidro_t'): poe(q,q,dict(cascos=fe(q,tol=.036,menor=.10)))
    for q in ('farol','lanterna','retrovisor'): [poe(f'{q}_{l}',f'{q}_{l}',dict(cascos=fe(f'{q}_{l}',cheio=True))) for l in 'ed' if f'{q}_{l}' in tem]
    # portas, com o vidro da folha em separado e a barra da maçaneta como cápsula
    for i,(k,vi) in enumerate((('porta_f',('vidro_l0','vidro_l1')),('porta_t',('vidro_l2','vidro_l3')))):
        if k+'_e' not in tem or i>=len(c['conchas']): continue
        x,z=c['conchas'][i][:2]; o,B=hatch.local(C,x,z,-.02); a,b=(o+B[0]*u+B[2]*(.0245-.88*u*u) for u in (-.058,.058)); m=o+B[2]*.0245
        for l,s in (('e',1),('d',-1)):
            q=np.array([1,s,1]); poe(f'{k}_{l}',f'{k}_{l}',dict(cascos=fe(f'{k}_{l}'),capsulas=cap([a*q,m*q,b*q],.0075)),[pega('gancho',m*q,(0,0,1),(0,-s,0),.0075,'macaneta',l.upper())])
            for w in vi:
                if f'{w}_{l}' in tem: poe(f'{w}_{l}',f'{w}_{l}',dict(cascos=fe(f'{w}_{l}')))
    for w in sorted(tem):                                   # vidro fixo, o que não anda com porta nenhuma
        if w.startswith('vidro_l') and not any(o['no']==w for o in O): poe(w,w,dict(cascos=fe(w)))
    # por dentro
    for q in ('banco_f','banco_t'): [poe(f'{q}_{l}',f'{q}_{l}',dict(cascos=fe(f'{q}_{l}',tol=.05,menor=.10))) for l in 'ed' if f'{q}_{l}' in tem]
    poe('painel','painel',dict(cascos=fe('painel','centro','quadro',tol=.035,menor=.10))); poe('console','console',dict(cascos=fe('console',tol=.05))) if 'console' in tem else None
    poe('assoalho','chassi',dict(cascos=fe('chassi',tol=.07,menor=.20))); poe('forro','teto_int',dict(cascos=fe('teto_int',tol=.04)))
    pn=c['painel']; inc=np.radians(24); vo=np.array([pn['x']-.205,pn['yv'],pn['z']-.030]); e=np.array([-np.cos(inc),0,np.sin(inc)]); aro=M.pontos(['volante'],.006,mat=['couro']); d=aro-vo; h=d@e; ra=np.linalg.norm(d-h[:,None]*e,axis=1); k=ra>ra.max()-.036; r=round(float(np.ptp(ra[k])/2),4); R=float(ra.max()-r); v=vo+e*float((h[k].max()+h[k].min())/2)
    q=P('volante'); d=q-v; rq=np.linalg.norm(d-(d@e)[:,None]*e,axis=1); pg=[pega('cilindro_grosso',v+np.array([0,s*R,0]),(0,-s,0),-e,r,'aro_'+m.lower(),m) for s,m in ((1,'E'),(-1,'D'))]
    poe('volante','volante',dict(toros=[g(v)+g(e)+[round(R,4),r]],cascos=G(cascos(q[rq<R*.45],cheio=True))),pg); print('aro',round(R,3),r,'centro',v.round(3))
    # debaixo do capô: um casco por peça
    for q in ('motor','radiador','bateria'): poe(q,q,dict(cascos=fe(q,cheio=True))) if q in tem else None
    if pic:
        w=lambda p_:True; dentro=lambda p_:np.abs(p_[:,1])<9
        pr=['pintura','plastico','borracha']; q=P('cacamba',mat=pr); zt=float(q[(np.abs(np.abs(q[:,1])-.70)<.02)&(np.abs(q[:,0]+1.8)<.1)][:,2].max()); y0,y1=pic['y_boca']+.004,pic['capa_y']; bx=[((pic['x1'],min(s*y0,s*y1),zt-.040),(pic['x0'],max(s*y0,s*y1),zt)) for s in (1,-1)]
        ca=[]; pg=[]
        for s,l in ((1,'e'),(-1,'d')):
            if arco:
                a=arco; xt,yt=a['x0']+a['recuo'],a['y_topo']; ca+=cap([(a['x0'],s*a['y'],zt),(xt-.004,s*(yt+.012),a['z']-.10),(xt,s*(yt-.035),a['z']-.018),(xt,s*(yt-.11),a['z']),(xt,0,a['z'])],.024)+cap([(a['x0']+.02,s*(yt+.012),a['z']-.05),(a['x0']-.11,s*(yt+.028),a['z']-.092),(a['x0']-.21,s*(yt+.045),a['z']-.16),(a['x1'],s*a['y'],zt)],.024); pg.append(pega('cilindro_grosso',(xt,s*.25,a['z']),(0,0,-1),(1,0,0),.024,'arco_'+l,l.upper()))
        for s,l in ((1,'e'),(-1,'d')): pg.append(pega('palma',(-1.72,s*.70,zt-.001),(0,0,-1),(0,-s,0),.001,'borda_'+l,l.upper()))
        poe('cacamba','cacamba',dict(cascos=fe('cacamba',mat=pr,tol=.045,menor=.14),caixas=[cx(b) for b in bx],capsulas=ca),pg)
        q=P('tampa'); lo,hi=q.min(0),q.max(0); xi=float(hi[0]); poe('tampa','tampa',dict(cascos=fe('tampa'),caixas=[cx(((xi-.056,lo[1],lo[2]),(xi,hi[1],zt)))]),[pega('pinca_larga',(xi-.028,s*.32,zt-.028),(0,0,-1),(1,0,0),.028,'topo_'+l,l.upper()) for s,l in ((1,'e'),(-1,'d'))])
    else: poe('tampa','tampa',dict(cascos=fe('tampa')))
    fi=json.load(open(f'saida/{id_}.json'))['rodas']
    for no,w in fi.items(): q=w['centro']; R,L=w['raio'],w['largura']; b=min(L/2,R-w['aro'])*.92; n=np.linspace(0,2*np.pi,17)[:-1]; poe(no,no,dict(cascos=[[[round(q[0]+x*L/2,4),round(q[1]+rr*np.sin(a),4),round(q[2]+rr*np.cos(a),4)] for a in n for x,rr in ((-1,R-.022),(1,R-.022),(-.80,R),(.80,R))]]))
    return O,M,None
def confere(O,M):
    """quanto a forma passa da malha: pontos da face das caixas contra a malha inteira"""
    K=cKDTree(M.pontos(sorted(set(M.p)),.02)); r=[]
    for o in O:
        q=[]
        for c in o['forma'].get('caixas',[]):
            c=np.array(c); a=c[:3]; h=c[3:]; u=rng.uniform(-1,1,(40,3)); k=np.argmax(np.abs(u),1); u[np.arange(40),k]=np.sign(u[np.arange(40),k]); q.append((a+u*h)[:,[2,0,1]])
        for c in o['forma'].get('cascos',[]):
            c=np.array(c)[:,[2,0,1]]; T=c[ConvexHull(c,qhull_options='QJ').simplices]; w=rng.dirichlet((1,1,1),(len(T),4)); q.append(np.einsum('nkj,njd->nkd',w,T).reshape(-1,3))
        if q: d=K.query(np.vstack(q))[0]; r.append((o['id'],sum(len(o['forma'].get(k,[])) for k in ('caixas','cascos')),round(float(np.quantile(d,.95))*1000),round(float(d.max())*1000)))
    return r
if __name__=='__main__':
    id_=sys.argv[1]; s=sys.argv[2] if len(sys.argv)>2 else 'saida'
    O,M,F=moto() if id_=='street160' else onibus(id_) if id_ in ('lotado','lotacao') else carro(id_); json.dump(dict(objetos=[bau()]),open(f'{s}/bau-entrega-contato.json','w'),ensure_ascii=False,separators=(',',':')) if id_=='street160' else None; S=dict(id=id_,leia='`forma` como em campo/anima/PEGAS.md, mais `cascos`: lista de cascos convexos, cada um uma lista de pontos. objetos: forma e pegas; fixos: só forma. Zero do carro, +Y cima, +Z frente, +X esquerda',objetos=[o for o in O if o['pegas']],fixos=[{k:v for k,v in o.items() if k!='pegas'} for o in O if not o['pegas']]); json.dump(S,open(f'{s}/{id_}-contato.json','w'),ensure_ascii=False,separators=(',',':')); r=confere(O,M); print(len(O),'objetos',sum(len(o['forma'].get('cascos',[])) for o in O),'cascos',sum(len(o['forma'].get('caixas',[])) for o in O),'caixas',sum(len(o['pegas']) for o in O),'pegas'); [print('  ',*x) for x in sorted(r,key=lambda x:-x[1])[:14]]; print('pior face:',sorted(r,key=lambda x:-x[3])[:4])
