"""Gera a Rua Augusta: malha por célula de 128 m em 4 níveis + dados/augusta.json.  python3 gerador.py [s_max]"""
import sys, os, struct, json, math, random, datetime
import numpy as np, mapbox_earcut as earcut
from lotes import *
from malha import *; import fachada as FA; from atlas import IDX, PIXO0, NOMES, COL, LIN
from shapely.geometry import box, MultiPolygon
from shapely import affinity
SM=float(sys.argv[1]) if len(sys.argv)>1 else 720; ATL=(COL,LIN); W=Mundo(); rn=random.Random(2027); T4=(0,1,2,3)
def inv(x,z):
    q=(np.array([x,z])-tb)@np.linalg.inv(B); return st(q[0],q[1])
def Hs(x,z): s,t=inv(x,z); return Yq(s,t)
def em(s,t): (x,y),u=P_(s); return g2(x+u[1]*t,y-u[0]*t)
# ---------------- chão: união de faixas, esquinas arredondadas, fatiado de 3 em 3 m para acompanhar a ladeira
def faixa(f0,f1,s0,s1,p=2.0): S_=np.arange(s0,s1+.01,p); return Polygon([em(s,f0(s)) for s in S_]+[em(s,f1(s)) for s in S_[::-1]]).buffer(0)
S1=min(SM+14,SMAX); mist=lambda s:np.clip((s-33)/12,0,1)
ge=lambda s:-(7.5*(1-mist(s))+Gs(-1,s,0)*mist(s)); gd=lambda s:7.5*(1-mist(s))+Gs(1,s,0)*mist(s)
# fora das bocas de rua a guia vem da medição; nas bocas, da média dos vizinhos
def limpa(f,lado):
    X=np.arange(30,S1+1,1.0); V=np.array([f(x) for x in X]); ok=np.ones(len(X),bool)
    for c in trav: ok&=~(abs(X-c['s'])<13)
    V=np.interp(X,X[ok],V[ok]); V=np.convolve(np.pad(V,4,'edge'),np.ones(9)/9,'valid'); V[:12]=[f(x) for x in X[:12]]; return lambda s:float(np.interp(s,X,V))
ge,gd=limpa(ge,-1),limpa(gd,1); fe=limpa(lambda s:-Gs(-1,s,1),-1); fd=limpa(lambda s:Gs(1,s,1),1)
fe2=lambda s:min(fe(s),-8.4) if s<45 else fe(s); fd2=lambda s:max(fd(s),8.6) if s<45 else fd(s)
ini=em(31.6,0); corte=box(-2000,24,3000,3000)
eixo=[faixa(ge,gd,28,S1)]; cal_=[faixa(lambda s:fe2(s)-.0,lambda s:fd2(s),28,S1)]; TRV=[]
for c in trav:
    if c['s']>SM+30: continue
    l=LineString([g2(*p) for p in c['linha']]); o=Point(em(c['s'],0)); l=l.intersection(o.buffer(52)); 
    if l.geom_type!='LineString': l=max(l.geoms,key=lambda q:q.length)
    c['g']=l; TRV.append(c); eixo.append(l.buffer(4.6,cap_style=2)); cal_.append(l.buffer(7.3,cap_style=2))
pista=unary_union(eixo).buffer(.01); pista=pista.buffer(3.2,quad_segs=5).buffer(-3.2,quad_segs=5).intersection(corte)
tudo=unary_union(cal_+[pista]).intersection(corte); calc=tudo.difference(pista)
FR=[p for p in P if p['frente']>1 and p['s0']<SM and p['s1']>30]; FU=[p for p in P if not p['frente']>1 and p['s']<SM+20 and abs(p['t'])<62]
# prédios que já existem no trecho da Paulista
JOGO=[box(480.5,22.6,560,66.6),box(581,22,609,48),box(610,22,690,70),box(440,22,480,70)]
for p in FR+FU: p['ja']=max(p['gp'].intersection(b).area for b in JOGO)>.25*p['gp'].area or p['gp'].bounds[1]<23
FU=[p for p in FU if not p['ja']]; FJ=[p for p in FR if p['ja']]; FR=[p for p in FR if not p['ja']]
tomado=unary_union([p['gp'] for p in FR+FU]).buffer(-.15)
quintal=unary_union([faixa(lambda s:-34,lambda s:34,33,S1)]).intersection(corte).difference(unary_union([tudo]+JOGO)).difference(tomado).buffer(-.02)
def chao(g_,cam,cor,dy,ls,passo=3.0,esc=3.0,suj=.3,larg=None):
    if g_.is_empty: return
    x0,z0,x1,z1=g_.bounds
    for zi in np.arange(math.floor(z0/passo)*passo,z1,passo):
        f=g_.intersection(box(x0-1,zi,x1+1,zi+passo))
        for xi in np.arange(math.floor(x0/16)*16,x1,16):
            k=f.intersection(box(xi,zi,xi+16,zi+passo)); 
            for q in ([k] if k.geom_type=='Polygon' else getattr(k,'geoms',[])):
                if q.geom_type!='Polygon' or q.area<.004: continue
                an=[list(r.coords)[:-1] for r in [q.exterior,*q.interiors]]; v=np.array([c for r in an for c in r]); e=np.cumsum([len(r) for r in an]).astype(np.uint32); I=earcut.triangulate_float64(v,e)
                y=[Hs(*c)+(dy(*c) if callable(dy) else dy) for c in v]
                for t in I.reshape(-1,3):
                    P3=[(v[i][0],y[i],v[i][1]) for i in t]
                    if np.cross(np.subtract(P3[1],P3[0]),np.subtract(P3[2],P3[0]))[1]<0: P3=P3[::-1]; t=t[::-1]
                    for l in ls: W.m(q.centroid.x,q.centroid.y,l).poli(P3,[(v[i][0]/esc,v[i][1]/esc) for i in t],cam,cor,suj)
def coroa(x,z): s,t=inv(x,z); return .055*max(0,1-(t/5.6)**2) if abs(t)<5.6 and s>34 else 0
print('chão...'); chao(pista,CAM['asfalto'],(1,1,1),coroa,T4,3.0,3.2); chao(calc,CAM['calcada'],(.86,.85,.84),.15,T4,3.0,2.4); chao(quintal,CAM['piso'],(.8,.79,.77),.13,T4,6.0,3.0)
# guia de concreto e sarjeta
def guia(l,ls=(0,1,2)):
    c=[p for i in range(len(l)-1) for p in [np.array(l[i])+(np.array(l[i+1])-np.array(l[i]))*k/max(1,int(math.dist(l[i],l[i+1])/3)) for k in range(max(1,int(math.dist(l[i],l[i+1])/3)))]]+[np.array(l[-1])]
    for a,b in zip(c,c[1:]):
        if min(a[1],b[1])<24.3 and abs(a[1]-b[1])<.05: continue
        d=b-a; n=np.array([-d[1],d[0]])/max(1e-6,np.hypot(*d)); 
        if pista.contains(Point((a+b)/2+n*.1)): n=-n
        ya,yb=Hs(*a),Hs(*b); L_=np.hypot(*d); a2,b2=a+n*.14,b+n*.14; a3,b3=a-n*.32,b-n*.32; m=(a+b)/2
        for l_ in ls:
            M_=W.m(m[0],m[1],l_)
            for Q,t,c_,cam in (([(a[0],ya-.03,a[1]),(b[0],yb-.03,b[1]),(b[0],yb+.152,b[1]),(a[0],ya+.152,a[1])],.18,(.62,.61,.58),1),([(a[0],ya+.153,a[1]),(b[0],yb+.153,b[1]),(b2[0],yb+.153,b2[1]),(a2[0],ya+.153,a2[1])],.14,(.70,.69,.66),1),([(a3[0],ya+.012,a3[1]),(b3[0],yb+.012,b3[1]),(b[0],yb+.004,b[1]),(a[0],ya+.004,a[1])],.32,(.46,.45,.43),1)):
                nn=np.cross(np.subtract(Q[1],Q[0]),np.subtract(Q[2],Q[0])); alvo=np.array([-n[0],.3,-n[1]]); uv=[(0,0),(L_/2,0),(L_/2,t/2),(0,t/2)]
                if np.dot(nn,alvo)<0: Q=Q[::-1]; uv=uv[::-1]
                M_.poli(Q,uv,cam,c_,.7)
for r in (list(pista.geoms) if pista.geom_type!='Polygon' else [pista]): [guia(list(k.coords)) for k in [r.exterior,*r.interiors]]
# embasamento dos prédios da esquina que o jogo já tem: a base deles está em y=0 e a rua desce; esta parede fecha o vão
for x,z0,z1,lx in ((560.0,24,66.6,1),(581.0,24,48,-1)):
    n=int((z1-z0)/3)
    for i in range(n):
        a,b=z0+(z1-z0)*i/n,z0+(z1-z0)*(i+1)/n; p0,p1=((x+.03*lx,a),(x+.03*lx,b)) if lx<0 else ((x+.03*lx,b),(x+.03*lx,a)); F=Plano(W,p0,p1,(x,(a+b)/2)); ya,yb=Hs(*p0),Hs(*p1); F.ret(0,F.L,ya-.3,.55,CAM['granito'],(.40,.38,.36),T4,0,.6,2.0,b0b=yb-.3)
chao(unary_union([box(545,24,563,68),box(578,24,600,50)]).intersection(corte).difference(tudo).buffer(-.01),CAM['piso'],(.8,.79,.77),.12,T4,6.0,3.0)
# ---------------- pintura de solo
def fita(s0,s1,t0,t1,cor=(.78,.78,.75),ls=(0,1,2),dy=.013,cam=CAM['tinta']):
    n=max(1,int(math.ceil((s1-s0)/3)))
    for i in range(n):
        a,b=s0+(s1-s0)*i/n,s0+(s1-s0)*(i+1)/n; Q=[em(a,t0),em(b,t0),em(b,t1),em(a,t1)]; P3=[(x,Hs(x,z)+coroa(x,z)+dy,z) for x,z in Q]; uv=[(a,t0),(b,t0),(b,t1),(a,t1)]
        if np.cross(np.subtract(P3[1],P3[0]),np.subtract(P3[2],P3[0]))[1]<0: P3=P3[::-1]; uv=uv[::-1]
        for l in ls: W.m(*Q[0],l).poli(P3,uv,cam,cor,.5)
AM=(.74,.50,.08); BR=(.80,.80,.77); TS=sorted(c['s'] for c in TRV); cruz=lambda s,f:any(abs(s-c)<f for c in TS)
FAIXAS=[]    # três faixas (OSM): duas descendo ou subindo conforme o trecho; marcação central dupla amarela
lim=[33]+[v for c in TRV for v in (c['s']-9.5,c['s']+9.5)]+[S1]; trechos=[(a,b) for a,b in zip(lim[::2],lim[1::2]) if b-a>8]
for a,b in trechos:
    for t in (1.72,1.92): fita(a+(6 if a>33 else 9),b-6,t-.05,t+.05,AM)
    x=a+(6 if a>33 else 10)
    while x+2<b-6: fita(x,x+2,-1.87,-1.77,BR); x+=6
def zebra(s,sentido=1):
    t=ge(s)+.5
    while t<gd(s)-.6: fita(s-1.6,s+1.6,t,t+.42,BR,(0,1,2,3)); t+=.86
    a=s+2.9; fita(a-.2,a+.2,ge(s)+.3,1.6,BR) if sentido>0 else None; b=s-2.9; fita(b-.2,b+.2,2.0,gd(s)-.3,BR) if sentido>0 else None
FAX=[]
for c in TRV: 
    for d in (-1,1): 
        if 40<c['s']+d*7.9<S1-4: zebra(c['s']+d*7.9); FAX.append(round(c['s']+d*7.9,1))
for c in TRV:  # faixa nas travessas
    for sg in (-1,1):
        if c['lado'] and c['lado']!=sg: continue
        for k in range(10):
            s=c['s']-4.2+k*.88; t0,t1=sorted((sg*(abs((ge if sg<0 else gd)(c['s']))+2.2),sg*(abs((ge if sg<0 else gd)(c['s']))+5.0))); fita(s,s+.42,t0,t1,BR)
# tampas, bocas de lobo, remendos
MOB=dict(bueiro=[],boca_de_lobo=[],lixeira=[],arvore=[],poste=[],ponto_de_onibus=[],semaforo=[],placa=[])
def disco(x,z,y,r,cam,cor,ls=(0,1),n=14):
    for i in range(n):
        a,b=2*math.pi*i/n,2*math.pi*(i+1)/n
        for l in ls: W.m(x,z,l).poli([(x,y,z),(x+r*math.cos(b),Hs(x+r*math.cos(b),z+r*math.sin(b))+y-Hs(x,z),z+r*math.sin(b)),(x+r*math.cos(a),Hs(x+r*math.cos(a),z+r*math.sin(a))+y-Hs(x,z),z+r*math.sin(a))],[(0,0),(math.cos(b)*.3,math.sin(b)*.3),(math.cos(a)*.3,math.sin(a)*.3)],cam,cor,.5)
s=52
while s<SM:
    if not cruz(s,9): t=rn.choice([-3.4,-.2,3.5])+rn.uniform(-.3,.3); x,z=em(s,t); disco(x,z,Hs(x,z)+coroa(x,z)+.014,.33,CAM['metal'],(.42,.40,.38)); MOB['bueiro'].append((round(s,1),round(t,1)))
    if rn.random()<.5: a=rn.uniform(-4,2.6); fita(s+4,s+4+rn.uniform(1.5,6),a,a+rn.uniform(.8,1.8),(.62,.62,.64),(0,1,2),.007,CAM['asfalto'])
    s+=rn.uniform(17,31)
for c in TRV:
    for sg,f in ((-1,ge),(1,gd)):
        s=c['s']-11.5; t=f(s); 
        for k in range(2):
            a=s-k*1.15; fita(a-.5,a+.5,t-sg*.02,t+sg*.05 if sg>0 else t+.02,(.03,.03,.03),(0,1),.16,CAM['vao']) ; x,z=em(a,t-sg*.006)
            caixa_mundo(W,(x,Hs(x,z)+.02,z),(.03,.11,.95),CAM['vao'],(.03,.03,.03),(0,1),0,0)
        MOB['boca_de_lobo'].append((round(s,1),round(t,1)))
# ---------------- prédios
print('prédios',len(FR),'de frente,',len(FU),'de fundo,',len(FJ),'já no jogo')
allT=STRtree([p['gp'] for p in P]); 
def aresta(p,a,b):
    """classifica a parede: rua, vizinho encostado (até que altura) ou lateral livre"""
    m=np.array([(a[0]+b[0])/2,(a[1]+b[1])/2]); d=np.array(b)-a; L_=np.hypot(*d); n=np.array([-d[1],d[0]])/L_
    if p['gp'].contains(Point(m+n*.3)): n=-n
    hv=0
    for j in allT.query(Point(m+n*.7)):
        q=P[j]
        if q is not p and q['gp'].buffer(.25).contains(Point(m+n*.7)): hv=max(hv,q['y0']+q['h'])
    s,t=inv(*(m+n*2.6)); rua=(abs(t)<abs(p['t'])) and abs(t)<17 and hv==0 and abs(n@(np.array(em(p['s'],0))-np.array(em(p['s'],1*p['lado']))))>.6
    for c in TRV:
        if c['g'].distance(Point(m+n*1.0))<9.5 and hv==0 and abs(n@np.array([c['g'].coords[-1][0]-c['g'].coords[0][0],c['g'].coords[-1][1]-c['g'].coords[0][1]])/c['g'].length)<.6: rua=True
    return n,hv,rua
def telhado(p,y,c,m):
    r=list(p['gp'].exterior.coords)[:-1]; v=np.array(r); I=earcut.triangulate_float64(v,np.array([len(v)],np.uint32))
    for t in I.reshape(-1,3):
        P3=[(v[i][0],y,v[i][1]) for i in t]
        if np.cross(np.subtract(P3[1],P3[0]),np.subtract(P3[2],P3[0]))[1]<0: P3=P3[::-1]; t=t[::-1]
        for l in T4: W.m(*p['cel'],l).poli(P3,[(v[i][0]/4,v[i][1]/4) for i in t],CAM['concreto'],c,.7)
def cobertura(p,y,st_):
    g_=p['gp']; b=g_.representative_point(); cel=p['cel']; a=g_.area; r=rn.random
    def dentro(x,z,f=1.2): return g_.buffer(-f).contains(Point(x,z))
    if p['h']>13 and a>110:
        w=min(6,math.sqrt(a)*.32); caixa_mundo(W,(b.x,y,b.y),(w,3.2,w*.8),st_['m'],st_['c'],T4,.75,.7,2.5,cel); caixa_mundo(W,(b.x,y+3.2,b.y),(w*.6,2.0,w*.6),1,(.6,.59,.56),(0,1,2),.75,.8,2.5,cel)
        x,z=b.x+w*.2,b.y; tubo(W,(x,y+5.2,z),(x,y+5.2+rn.uniform(4,8),z),.035,5,FA.ALUM,(0,1,2),4,cel=cel)
        if p['h']>26 and r()<.55:
            for k in range(3): u=k*2.1; q=(b.x+math.cos(u)*w*.42,y+3.0,b.y+math.sin(u)*w*.36); tubo(W,q,(q[0],q[1]+3,q[2]),.05,5,(.5,.5,.5),(0,1),5,cel=cel); caixa_mundo(W,(q[0],q[1]+1.1,q[2]),(.28,1.7,.14),4,(.78,.78,.76),(0,1,2),u,.2,1,cel)
    else:
        for k in range(rn.choice([0,1,1,2])):      # caixa d'água azul
            x,z=b.x+rn.uniform(-3,3),b.y+rn.uniform(-3,3)
            if dentro(x,z): caixa_mundo(W,(x,y,z),(1.5,.5,1.5),1,(.55,.54,.5),(0,1),0,.8,2,cel); tubo(W,(x,y+.5,z),(x,y+1.45,z),.62,4,(.12,.30,.55),(0,1,2),12,.74,cel); tubo(W,(x,y+1.45,z),(x,y+1.62,z),.78,4,(.14,.34,.60),(0,1),12,.1,cel)
    for k in range(rn.choice([1,1,2,3])):          # antena de TV e parabólica
        x,z=b.x+rn.uniform(-5,5),b.y+rn.uniform(-5,5)
        if not dentro(x,z,.6): continue
        if r()<.6:
            hh=rn.uniform(1.6,3.2); tubo(W,(x,y,z),(x,y+hh,z),.02,5,FA.ALUM,(0,1),4,cel=cel); an=r()*6.28; u=np.array([math.cos(an),0,math.sin(an)]); v=np.array([-u[2],0,u[0]]); c0=np.array([x,y+hh-.05,z]); tubo(W,c0-u*.6,c0+u*.6,.012,5,FA.ALUM,(0,),4,cel=cel)
            for j in range(7): e=c0+u*(-.55+j*.18); tubo(W,e-v*(.42-.03*j),e+v*(.42-.03*j),.007,5,FA.ALUM,(0,),3,cel=cel)
        else:
            tubo(W,(x,y,z),(x,y+.9,z),.035,5,(.5,.5,.5),(0,1),5,cel=cel); a_=np.array([x,y+1.0,z]); d_=np.array([.45,.75,.35]); tubo(W,a_,a_+d_*.22,.05,4,(.72,.72,.70),(0,1),12,.55,cel)
def unidades(p,L,chao_,principal,e):
    u=p['lote']['uso'] if p['lote'] else None; U=[]; r=p.setdefault('comercio',[])
    def soma(a0,a1,tp,nome,ramo,orig): 
        U.append((a0,a1,tp,IDX[nome] if nome else None)); r.append(dict(nome=nome,ramo=ramo,porta=tp,origem_ramo=orig)) if principal else None
    if not principal:
        n=max(1,int(L/5)); return [(i*L/n,(i+1)*L/n,rn.choice(['enrolar','enrolar','garagem' if L/n>3.2 else 'enrolar','vitrine']),None) for i in range(n)] if L>3 else []
    if u in(70,71): 
        nm='ESPAÇO AUGUSTA DE CINEMA' if p['s']<300 else 'TEATRO'; soma(L*.12,L*.88,'cinema',nm,'cinema' if p['s']<300 else 'teatro ou casa de espetáculo','GeoSampa (uso do lote'+(' e equipamentos culturais)' if p['s']<300 else '); nome a conferir')); return U
    if e=='estacionamento': k=min(6.5,L*.55); soma(L*.06,L*.06+k,'vao',rn.choice(['ESTACIONA AÍ, PATRÃO','VAGA CERTA (NÃO GARANTIMOS)']),'estacionamento','GeoSampa (uso do lote)'); (soma(L*.06+k+.3,L-.3,'enrolar',None,'depósito','estimado') if L-k>4 else None); return U
    if e=='hotel': k=min(4.2,L*.5); soma(L/2-k/2,L/2+k/2,'portaria',nomes('hotel'),'hotel','GeoSampa (uso do lote)'); [soma(a,b,'enrolar',None,'loja fechada','estimado') for a,b in ((.2,L/2-k/2-.1),(L/2+k/2+.1,L-.2)) if b-a>2.4]; return U
    com=u in(14,15,22,32,40,41,42,43,44)
    n=max(1,min(5,int(round(L/5.2)))); por=rn.randrange(n) if (p['h']>9 or u in(13,30,31)) and n>1 else -1
    for i in range(n):
        a,b=.1+i*(L-.2)/n,.1+(i+1)*(L-.2)/n
        if i==por: k=min(3.0,b-a); soma(a,a+k,'portaria',None,'portaria','estimado'); continue
        if com and i<=1+(L>22):
            ra=rn.choice(RAMOS); 
            if p['s']<100 and p['lado']<0 and 'per' not in feito: ra='cosméticos'; feito.add('per')
            nm=nomes(ra); soma(a,b,{'bar':'bar','lanchonete':'bar','balada':'enrolar','restaurante':'vitrine'}.get(ra,rn.choice(['vitrine','vitrine','enrolar'])),nm,ra,'OpenStreetMap' if ra=='cosméticos' else 'uso comercial do GeoSampa; ramo estimado, conferir na rua')
        elif com: soma(a,b,'enrolar',None,'loja fechada','estimado')
        else: soma(a,b,rn.choice(['enrolar','enrolar','garagem']) if p['h']<14 else rn.choice(['garagem','vitrine']),None,'sem comércio levantado','não levantado: porta fechada, sem letreiro')
    return U
RAMOS=['bar']*4+['balada']*3+['lanchonete']*2+['restaurante']*3+['tatuagem']*2+['roupa','livraria','discos','salão','salão','ótica','telefonia','serviços','serviços','mercado','farmácia','café','café','academia','papelaria','pet','galeria','vago','vago']
feito=set(); usados={}
def nomes(ramo):
    L=[n[0] for n in NOMES if n[1]==ramo]; k=min(L,key=lambda n:(usados.get(n,0),rn.random())); usados[k]=usados.get(k,0)+1; return k
for p in P: p['y0']=min(Yq(p['s0'],p['t']),Yq(p['s1'],p['t']))+.15 if abs(p['t'])<8 else max(Yq(p['s0'],p['lado']*7),Yq(p['s1'],p['lado']*7))+.15
PIXO=[]; lotes_json=[]
for p in FR+FU:
    fr=p in FR; ct=p['gp'].centroid; p['cel']=(ct.x,ct.y); e=ESTILOS_=FA.ESTILOS[p['estilo']]; m=rn.choice(e['mat']); 
    pal=FA.PASTI if m==2 else e['cor']; c=FA.tom(rn.choice(pal),rn.uniform(.88,1.06)); y0=p['y0']; y1=y0+p['h']
    baixo=p['h']<9.6; cons=rn.choices(['boa','média','ruim'],[.25,.5,.25] if p['h']<16 else [.45,.45,.1])[0]; ks={'boa':.55,'média':.9,'ruim':1.25}[cons]
    s_=dict(m=m,c=c,c2=FA.tom((.66,.65,.62),rn.uniform(.8,1)),pr=rn.uniform(.16,.26),vao=rn.uniform(*e['vao']),jl=e['jl']*rn.uniform(.92,1.04),jh=e['jh']*rn.uniform(.93,1.07),peit=e['peit'],tipo=e['tipo'],ac=e['ac'],grade=e['grade'],suj=min(1,e['suj']*ks),cx=rn.choice([FA.ALUM,FA.ALUM,FA.PRETO,FA.BRANCO]),cv=rn.choice([(.20,.30,.24),(.34,.22,.14),(.50,.50,.46)]),sacp=rn.uniform(.9,1.3),guarda='vidro' if e.get('vidro') else rn.choice(['alvenaria','ferro']),id=p['id'],topo=y1,pixo=[],m0=rn.choice([m,3,0]) if p['h']>12 else m,c0=c if p['h']<12 else rn.choice([c,(.40,.38,.36),(.62,.60,.56)]))
    s_['jl']=min(.985,s_['jl'])
    r=list(p['gp'].exterior.coords)[:-1]; ars=[]
    for a,b in zip(r,r[1:]+r[:1]):
        if math.dist(a,b)<.35: continue
        n,hv,rua=aresta(p,np.array(a),np.array(b)); d=np.array(b)-np.array(a)
        if (-d[1]*n[0]+d[0]*n[1])<0: a,b=b,a
        ars.append((a,b,hv,rua and fr))
    princ=[k for k in range(len(ars)) if ars[k][3]]; frm=max(princ,key=lambda k:math.dist(*ars[k][:2])-3*abs(inv(*np.mean(ars[k][:2],0))[1])) if princ else None; p['comercio']=[]; nf=1
    ls=T4
    for k,(a,b,hv,rua) in enumerate(ars):
        F=Plano(W,a,b,p['cel']); F.base=y0
        ca=lambda q,F=F:Hs(*(F.p0+F.u*q+F.n*.6))+.15
        if rua and F.L>2.0:
            tf=min(e['tf'],p['h']-.3) if p['h']>e['tf']+2.2 else p['h']-.35; yt=y0+tf
            FA.terreo(F,ca,yt,rn,s_,unidades(p,F.L,ca,k==frm,p['estilo']),ATL)
            if y1-yt>1.8:
                if e['tf'] and F.L>4: F.caixa(0,F.L,yt-.12,yt+.1,0,.09 if p['h']<12 else .25,1,s_['c2'],(0,1,2),.7,3,'ftbed')
                fh=FA.corpo(F,yt,y1,p['estilo'],rn,s_); nf=1+round((y1-yt)/fh)
            F.ret(0,F.L,y1,y1+.85,m,c,T4,0,(s_['suj'],)*2+(1,1),FA.ESC[m]); F.caixa(-.02,F.L+.02,y1+.72,y1+.85,-.2,e['corn']*.6+.03,m if m!=2 else 1,FA.tom(c,1.05) if m!=2 else s_['c2'],(0,1,2),.95,3,'ftbed')
            if baixo or p['h']<14: PIXO.append((F,.3,F.L-.3,y1-.1,y1+.72,.02))
        else:
            b0=max(y0-.8,hv-.05) if hv else y0-.8
            if b0<y1: 
                cc=c if m!=2 else (.62,.61,.58); mm=0 if m==2 else m
                FA.parede(F,b0,y1+.6,mm,FA.tom(cc,.94),min(1,s_['suj']*1.15),rn,(1 if fr else 1) if hv==0 and p['h']>5 else 0,p['id'],T4)
                if hv and y1-hv>7 and fr and rn.random()<.4: PIXO.append((F,F.L*.1,F.L*.9,y1-2.0,y1-.2,.02))
    PIXO+=[q for q in s_['pixo'] if rn.random()<.55 and q[5]<0]; telhado(p,y1,(.52,.51,.49),1); cobertura(p,y1,s_)
    if fr:
        q=[inv(*c_) for c_ in p['gp'].exterior.coords]; s0,s1=min(k[0] for k in q),max(k[0] for k in q); L_=p['lote']; num=L_['num'] if L_ else int(round(float(nesp(p['s']))))
        num+= (num%2==0)==(p['lado']>0)
        lotes_json.append(dict(id=f"{'i' if p['lado']>0 else 'p'}{num}",lado='impar' if p['lado']>0 else 'par',numero=num,s0=round(s0,1),s1=round(s1,1),quadra=next((a for a,b,c_ in QUADRAS if b<=p['s']<c_),'-'),frente_m=round(math.dist(*ars[frm][:2]),1) if frm is not None else round(s1-s0,1),recuo_m=round(max(0,p['mt']-(8.1 if p['lado']<0 else 7.8)),1),altura_m=p['h'],andares=nf,uso=USO.get(L_['uso'],'outro') if L_ else 'condomínio ou lote sem cadastro aberto',uso_codigo=L_['uso'] if L_ else None,
          fachada=dict(estilo=p['estilo'],material=['reboco','concreto','pastilha','granito'][m],cor=[round(v,2) for v in c],vao_m=round(s_['vao'],2),janela=e['tipo'],guarda=s_['guarda'] if e.get('sac') else None),conservacao=cons,terreo=p['comercio'],contorno=[[round(v,2) for v in k] for k in r],
          origem=dict(contorno='GeoSampa edificacao',altura='GeoSampa edificacao',numero='GeoSampa lote_cidadao (±1)' if L_ else 'estimado pela numeração do trecho',uso='GeoSampa lote_cidadao (IPTU)' if L_ else 'sem dado',andares='estimado pela altura',fachada='estimado: falta conferir na rua',conservacao='estimado',terreo='ver origem_ramo'),conferido_na_rua=False))
# pixação: portas de aço, platibandas e empenas
npx=0
for F,a0,a1,b0,b1,d in PIXO:
    h=min(b1-b0,1.9)*rn.uniform(.55,.9); w=min(a1-a0,h*rn.uniform(2.6,4.2)); 
    if w<.8: continue
    a=rn.uniform(a0,a1-w); b=rn.uniform(b0,max(b0,b1-h)); i=PIXO0+rn.randrange(20); c_,r_=i%COL,i//COL; F.ret(a,a+w,b,b+h,28,(.05,.05,.06),(0,1,2),d+.012,0,uv=[(c_/COL,1-(r_+1)/LIN),((c_+1)/COL,1-(r_+1)/LIN),((c_+1)/COL,1-r_/LIN),(c_/COL,1-r_/LIN)]); npx+=1
# ---------------- mobiliário
print('mobiliário...')
def arvore(x,z,h,rc):
    y=Hs(x,z)+.15; cel=(x,z); W0=np.array([x,y,z]); caixa_mundo(W,(x,y-.02,z),(1.1,.03,1.1),10,(.32,.24,.15),(0,1,2),0,.3,1); hf=h*.42; tp=W0+[rn.uniform(-.25,.25),hf,rn.uniform(-.25,.25)]
    tubo(W,W0,tp,.17,9,(.8,.78,.75),(0,1),8,.11,cel,.2,1.2); tubo(W,W0,tp,.15,9,(.8,.78,.75),(2,3),4,.1,cel)
    CO_=[]
    for k in range(6): a=k*1.047+rn.uniform(-.3,.3); q=tp+[math.cos(a)*rc*.55,h*rn.uniform(.16,.42),math.sin(a)*rc*.55]; tubo(W,tp,q,.075,9,(.75,.73,.7),(0,1),5,.025,cel); CO_.append((q,rc*rn.uniform(.42,.62)))
    CO_.append((tp+[0,h*.42,0],rc*.6)); cv=rn.choice([(.17,.27,.09),(.14,.24,.08),(.20,.28,.11)])
    for l,n,t in ((0,2300,.15),(1,700,.27),(2,170,.55),(3,48,1.0)):
        for i in range(n):
            q,r=CO_[rn.randrange(len(CO_))]; u=np.array([rn.gauss(0,1) for _ in range(3)]); u/=np.linalg.norm(u); c=q+u*r*np.array([1,.72,1])*rn.uniform(.55,1)**.5; n_=u*.7+np.array([rn.gauss(0,.5),.5,rn.gauss(0,.5)]); n_/=np.linalg.norm(n_); a=np.cross(n_,[.3,1,.2]); a/=np.linalg.norm(a); b=np.cross(n_,a); k=.55+.5*max(0,(c[1]-q[1])/r*.5+.5); T_=t*rn.uniform(.7,1.3)
            uu=rn.random()*3; W.m(x,z,l).poli([c-a*T_*.5,c-b*T_,c+a*T_*.5,c+b*T_],[(uu,uu),(uu+.1,uu),(uu+.1,uu+.1),(uu,uu+.1)],10,FA.tom(cv,k),.0,n=(n_*.4+u*.8)/np.linalg.norm(n_*.4+u*.8))
def cano(x,z,h,r,cor=(.42,.43,.42),y=None): y=Hs(x,z)+.15 if y is None else y; tubo(W,(x,y,z),(x,y+h,z),r,5,cor,(0,1,2),8,r*.8); return y
postes=[]
naguia=lambda s,sg,f=.45:em(s,(gd(s) if sg>0 else ge(s))+sg*f)
for k,s,t in pontos:
    if not 34<s<SM or (cruz(s,8) and k!='semaforo'): continue
    sg=1 if t>0 else -1; x,z=naguia(s,sg)
    if k=='luz': postes.append((s,sg,x,z)); MOB['poste'].append((s,sg))
    if k=='arvore' and abs(t)<12:
        if any(abs(s-q[0])<3 and q[1]==sg for q in postes): s+=2.5; x,z=naguia(s,sg)
        x,z=naguia(s,sg,.75); arvore(x,z,rn.uniform(5.2,8.5),rn.uniform(1.5,2.4)); MOB['arvore'].append((round(s,1),sg))
    if k=='lixeira':
        if any(abs(s-q[0])<9 and q[1]==sg for q in MOB['lixeira']): continue
        MOB['lixeira'].append((s,sg)); y=cano(x,z,1.15,.03); tubo(W,(x,y+.45,z),(x,y+1.0,z),.17,4,(.10,.30,.20),(0,1),10,.19); tubo(W,(x,y+1.0,z),(x,y+1.08,z),.2,4,(.08,.22,.15),(0,1),10,.12)
    if k=='onibus': MOB['ponto_de_onibus'].append((s,sg)); y=cano(x,z,2.7,.045,(.12,.12,.13)); caixa_mundo(W,(x,y+2.0,z),(.06,.7,.5),4,(.10,.24,.44),(0,1,2),0,.2)
postes.sort()
def fio(a,b,fl,r,ls=(0,1),n=10,cor=(.03,.03,.03)):
    a,b=np.array(a),np.array(b); q=[a+(b-a)*i/n-np.array([0,fl*4*(i/n)*(1-i/n),0]) for i in range(n+1)]
    for u,v in zip(q,q[1:]): tubo(W,u,v,r,5,cor,ls,3,cel=(a[0],a[2]),suj=0)
up=lambda s:np.array([P_(s)[1][0],P_(s)[1][1]])
prev={}
for i,(s,sg,x,z) in enumerate(postes):
    y=Hs(x,z)+.15; tubo(W,(x,y-.3,z),(x,y+10.2,z),.17,1,(.62,.61,.58),(0,1,2,3),8,.10,suj=.6,esc=2.5); e0=np.array(em(s,0)); d=e0-[x,z]; d/=np.linalg.norm(d); lat=np.array([-d[1],d[0]]); A_=lambda k,h:(x+d[0]*k,y+h,z+d[1]*k)
    for h in (9.75,8.7): tubo(W,A_(-1.0,h),A_(1.0,h),.055,1 if h>9 else 5,(.45,.42,.38),(0,1,2),4)
    tubo(W,A_(0,7.4),A_(2.3,8.2),.035,5,(.55,.55,.55),(0,1,2),5); q=A_(2.6,8.22); caixa_mundo(W,(q[0],q[1]-.06,q[2]),(.7,.12,.3),5,(.5,.5,.5),(0,1,2),math.atan2(d[1],d[0]),.2); 
    for l in T4: W.m(x,z,l).poli([(q[0]-.25,q[1]-.075,q[2]-.12),(q[0]+.25,q[1]-.075,q[2]-.12),(q[0]+.25,q[1]-.075,q[2]+.12),(q[0]-.25,q[1]-.075,q[2]+.12)],[(0,0)]*4,25,(1,.86,.66),0)
    for k in (-.9,-.35,.9): tubo(W,A_(k,9.8),A_(k,9.98),.05,4,(.42,.20,.12),(0,1),6)
    if i%4==1: q=A_(-.42,7.0); tubo(W,q,(q[0],q[1]+1.1,q[2]),.3,5,(.42,.44,.44),(0,1,2),12); [tubo(W,(q[0]+j,q[1]+1.1,q[2]),(q[0]+j,q[1]+1.35,q[2]),.05,4,(.42,.20,.12),(0,),6) for j in(-.15,0,.15)]
    if i%3==0: q=A_(.2,5.7); caixa_mundo(W,(q[0],q[1],q[2]),(.28,.5,.22),4,(.2,.2,.21),(0,1),0,.4)
    o=prev.get(sg)
    if o and s-o[0]<62:
        B_=o[1]; n=10
        for k in (-.9,-.35,.9): fio(B_(k,9.98),A_(k,9.98),.35,.011)
        for h in (8.55,8.35,8.15,7.95): fio(B_(.14,h),A_(.14,h),.5,.012)
        for j in range(7): h=5.6+rn.uniform(-.12,.45); fio(B_(.18+j*.03,h),A_(.18+j*.03,h+rn.uniform(-.1,.1)),rn.uniform(.45,1.1),rn.choice([.011,.016,.024]))
        fio(B_(.2,5.75),A_(.2,5.75),.6,.035,(2,),6)
    prev[sg]=(s,A_)
    for q in rn.sample(FR,len(FR)):           # ramal até a fachada mais próxima
        if q['lado']==sg and q['s0']-6<s<q['s1']+6 and q['mt']<11: f=em(min(max(s+3,q['s0']+.4),q['s1']-.4),sg*q['mt']); fio(A_(.1,8.2),(f[0],q['y0']+min(5.4,q['h']-.2),f[1]),.35,.014); fio(A_(.1,5.8),(f[0],q['y0']+min(4.6,q['h']-.4),f[1]),.4,.010); break
for i,s in enumerate(np.arange(60,SM,27)):      # travessia de cabos para o outro lado
    a=[q for q in postes if abs(q[0]-s)<15]; f=[q for q in FR if a and q['lado']!=a[0][1] and q['s0']<s<q['s1'] and q['mt']<11]
    if a and f: g_=em(s,-a[0][1]*f[0]['mt']); fio((a[0][2],Hs(a[0][2],a[0][3])+6.4,a[0][3]),(g_[0],f[0]['y0']+min(6,f[0]['h']-.2),g_[1]),.5,.013)
def semaforo(s,sg,vira):
    x,z=naguia(s,sg,.5); y=cano(x,z,5.6,.075,(.20,.21,.20)); MOB['semaforo'].append((round(s,1),sg)); e0=np.array(em(s,0)); d=e0-[x,z]; d/=np.linalg.norm(d); u=up(s); u=np.array(em(s+1,0))-e0; an=math.atan2(u[1],u[0])
    tubo(W,(x,y+5.4,z),(x+d[0]*3.4,y+5.75,z+d[1]*3.4),.05,5,(.20,.21,.20),(0,1,2),6)
    for px,pz,h in ((x+d[0]*3.4,z+d[1]*3.4,4.75),(x,z,2.5)):
        caixa_mundo(W,(px,y+h,pz),(.24,1.0,.34),4,(.06,.06,.06),(0,1,2),an,.2)
        for j,c in enumerate(((.05,.75,.35),(.25,.16,.02),(.28,.03,.02))):
            q=np.array([px,pz])+u*vira*.13; k=y+h+.2+j*.3; r_=np.array([-u[1],u[0]])*.1; Q=[(q[0]-r_[0],k-.1,q[1]-r_[1]),(q[0]+r_[0],k-.1,q[1]+r_[1]),(q[0]+r_[0],k+.1,q[1]+r_[1]),(q[0]-r_[0],k+.1,q[1]-r_[1])]
            for f in (Q,Q[::-1]): [W.m(px,pz,l).poli(f,[(0,0)]*4,25 if j==0 else 4,c,0) for l in(0,1,2)]
for c in TRV: semaforo(c['s']-8.8 if c['s']-8.8>40 else c['s']+8.8,1,-1); semaforo(c['s']+8.8,-1,1)
for c in TRV:      # placa de rua (azul em cima, branca embaixo)
    for sg in (-1,1):
        x,z=naguia(c['s']+6.8*sg,sg,.6); y=cano(x,z,3.0,.032); caixa_mundo(W,(x,y+2.45,z),(.025,.30,.64),4,(.06,.37,.63),(0,1),0,.1); caixa_mundo(W,(x,y+2.45,z),(.03,.14,.642),4,(.82,.82,.80),(0,1),0,.1); MOB['placa'].append((round(c['s']+6.8*sg,1),sg))
# ---------------- grava
import meshgrava as MG
RES=MG.grava(W,'../dados/celulas'); 
J=dict(sobre='Rua Augusta, da esquina da Paulista até a Rua Costa (primeira etapa). Tudo em metros, nos eixos do jogo.',gerado=datetime.date.today().isoformat(),
 quadro=dict(x='cresce para a Consolação',y='0 = asfalto da Paulista na esquina (cota real 815,9 m)',z='cresce para o centro',s='metros pelo eixo da Augusta; 0 no eixo da Paulista, positivo para o centro',t='metros para o lado; positivo = lado ímpar',utm_para_jogo=dict(epsg=31983,matriz=B.tolist(),soma=tb.tolist(),conta='[x,z] = [E,N] @ matriz + soma')),
 encaixe=dict(z=24,x=[563.5,578.5],altura_pista=0,altura_calcada=.15,meia_pista=7.5,nota='a rampa começa em z=24 com inclinação zero e entra na ladeira real em 14 m'),
 eixo=[dict(s=round(float(s),1),x=round(em(s,0)[0],2),z=round(em(s,0)[1],2),y=round(float(Y(s)),2)) for s in np.arange(32,SM+1,8)],
 cotas_reais=[dict(s=round(float(a),1),m=b) for a,b in R],
 secao=[dict(s=float(s),guia_par=round(ge(s),2),guia_impar=round(gd(s),2),alinhamento_par=round(fe(s),2),alinhamento_impar=round(fd(s),2)) for s in np.arange(32,SM,12)],
 pista=dict(faixas=3,mao='dupla',faixa_de_onibus='há faixa de ônibus registrada da Paulista até a Rua Fernando de Albuquerque (GeoSampa faixa_onibus)',divisoria='amarela dupla entre as duas faixas do lado par e a do lado ímpar',origem=dict(faixas='OpenStreetMap (lanes=3, oneway=no), só até 170 m da Paulista; daí em diante, estimado',mao='OpenStreetMap',pintura='estimada, padrão da CET')),
 travessas=[dict(nome=c['nome'],s=c['s'],lados={0:'os dois',1:'ímpar',-1:'par'}[c['lado']],subida_por_metro=dict(par=c['rampa'][0],impar=c['rampa'][1])) for c in TRV],faixas_de_pedestre_s=FAX,
 mobiliario={k:v for k,v in MOB.items()},origem_mobiliario=dict(arvore='GeoSampa arvore (posição real; porte estimado)',poste='GeoSampa iluminacao_publica',lixeira='GeoSampa papeleira, encostada na guia mais próxima',ponto_de_onibus='GeoSampa ponto_onibus (SPTrans)',semaforo='esquinas estimadas; o mapa só marca o controlador',bueiro='estimado',boca_de_lobo='estimado',fiacao='estimada sobre os postes reais',placa='estimado, padrão CET'),
 ja_no_jogo=[dict(numero_aprox=int(nesp(p['s'])),altura_m=p['h'],contorno=[[round(v,1) for v in k] for k in p['gp'].exterior.coords[:-1]]) for p in FJ],
 lotes=sorted(lotes_json,key=lambda l:(l['s0'])),pixacoes=npx,fundos=[dict(altura_m=p['h'],contorno=[[round(v,1) for v in k] for k in p['gp'].exterior.coords[:-1]]) for p in FU])
vis={}
for l in J['lotes']:
    k=l['id']; vis[k]=vis.get(k,0)+1; l['id']=k+('' if vis[k]==1 else 'abcdef'[vis[k]-2])
json.dump(J,open('../dados/augusta.json','w'),ensure_ascii=False,indent=0,separators=(',',':'),default=float); print('lotes',len(lotes_json),'pixo',npx,{k:len(v) for k,v in MOB.items()})
for l in range(4): print('L',l,sum(v['tri'][l] for v in RES.values() if len(v['tri'])>l),'tri')
