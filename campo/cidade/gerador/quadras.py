"""Quadras 2 a 7 da Rua Augusta (da Luís Coelho à Dona Antônia de Queirós) no formato obra-1 (campo/obra/dados/quadra1.json) + resposta da quadra 1. Grava ../dados/quadra{2..7}.json."""
import json, math, random, cv2, numpy as np
from shapely.geometry import Polygon
from iptu import P as IP, acha
import lib
from lib import *
import dados as D0
L=json.load(open('../dados/augusta-levantamento.json')); R=L['ruas'][0]; Z0=L['cota_zero_m']['centro']; rn=random.Random(77)
def em(s,t): (x,y),u=P(s); return [round(float(v),2) for v in jogo(x+u[1]*t,y-u[0]*t)]
from scipy.interpolate import PchipInterpolator as _PI
_c=np.array(L['cotas_reais']); _a=_PI(_c[:,0],_c[:,1])
for s_ in (1042.3,1050,1058): R['s'].append(s_); R['eixo'].append(em(s_,0)+[round(float(_a(s_))-Z0,2)]); R['meia'].append(R['meia'][-1]); R['calcada'].append(R['calcada'][-1])
SO={508.2:('leste',),646.6:('oeste',),724.3:('leste',)}   # travessa que só existe de um lado
tem=lambda c,lado:bool(c) and lado in SO.get(c,('leste','oeste'))
# ---- travessas: ladeira lida nas curvas de 1 m (distância do eixo da Augusta, + = lado par/leste) e largura medida na camada de calçada
M_=M; up=lambda y0,ys:[((y0-y)*M_,a) for y,a in ys]
TRV={'luis-coelho':('Rua Luís Coelho',185.7,up(391,[(18,813),(55,812.53),(111,812),(208,811),(305,810),(514,810),(650,810.28)]),(1,1)),
 'antonio-carlos':('Rua Antônio Carlos',291.1,up(391,[(95,809),(146,808.65),(187,808),(252,807),(318,806),(493,806),(626,807),(744,807.74)]),(1,1)),
 'matias-aires':('Rua Matias Aires',399.9,up(390,[(8,805),(115,804),(213,803),(302,802),(478,802),(608,803),(675,804),(748,805)]),(1,1)),
 'fernando-de-albuquerque':('Rua Fernando de Albuquerque',508.2,up(371,[(25,803),(82,802),(123,801.49),(147,801),(225,800),(308,799)]),(1,0))}
TORTA={'peixoto-gomide':('Rua Peixoto Gomide',646.6,2,[(697,366,None),(689,420,None),(619,617,794.56),(583,718,795),(560,784,None)]),
 'costa':('Rua Costa',724.3,2,[(1109,344,None),(1119,280,793),(1129,240,794),(1138,204,795),(1146,177,796),(1155,143,797),(1165,99,798),(1177,55,799),(1186,18,800),(1189,5,None)]),
 'dona-antonia-de-queiros':('Rua Dona Antônia de Queirós',1042.3,3,[(1413,5,None),(1406,104,788),(1401,172,787),(1398,223,786.73),(1392,304,786),(1386,385,None),(1375,550,785),(1371,604,784),(1365,681,783),(1362,729,782.71),(1358,784,None)])}
from scipy.interpolate import PchipInterpolator
Rz=np.array(L['cotas_reais']); alt=PchipInterpolator(Rz[:,0],Rz[:,1]); Y=lambda s:float(np.interp(s,R['s'],[e[2] for e in R['eixo']]))
def largura(s0,sg):
    """meia pista e calçada da travessa a 28 m do eixo"""
    best=[]
    for t in (0,1,2,3):
        im=cv2.cvtColor(cv2.imread(f'entrada/via{t}.jpg'),cv2.COLOR_BGR2RGB).astype(int); (cx,cy),a=TILES[t]; a=math.radians(a)
        for d in (22,26,30):
            v=[]
            for k in np.arange(-14,14.01,.15):
                (x,y),u=P(s0+k); x+=u[1]*sg*d; y-=u[0]*sg*d; X,Y_=x-cx,y-cy; px=int(763.5+(X*math.cos(a)+Y_*math.sin(a))/M); py=int(394.5+(X*math.sin(a)-Y_*math.cos(a))/M)
                v.append((k,0<=px<1515 and 6<py<780 and abs(im[py,px]-224).max()<14 if 0<=px<1527 and 0<=py<789 else None))
            if any(q is None for _,q in v): continue
            g=[k for k,q in v if q]; ab=[k for k in g if k<0]; ac=[k for k in g if k>0]
            if ab and ac: best.append((max(ab),min(ac),min(ab),max(ac)))
    if not best: return None
    b=np.median(best,0); c=(b[0]+b[1])/2; b=b-[c,c,c,c]; return dict(desvio=float(c),meia=[round(float(-b[0]),1),round(float(b[1]),1)],calcada=[round(float(b[0]-b[2]),1),round(float(b[3]-b[1]),1)])
ruasT={}
for k,(nome,s,pf,lados) in TRV.items():
    ext=[(-1,lados[1]),(1,lados[0])]; pts=[(0.,Y(s))]
    for d,a in pf:
        if (d>0 and lados[0]) or (d<0 and lados[1]):
            if abs(d)>8: pts.append((d,a-Z0))
    pts=sorted(pts); f=PchipInterpolator([p[0] for p in pts],[p[1] for p in pts]) if len(pts)>2 else None
    ds=[d for d in (-48,-36,-30,-24,-19,-14,-10,-7,0,7,10,14,19,24,30,36,48,60) if pts[0][0]-1<=d<=pts[-1][0]+4]; y0=Y(s)
    eixo=[]
    for d in ds:
        y=y0 if abs(d)<=6 else float(f(np.clip(d,pts[0][0],pts[-1][0]))); y=y0+(y-y0)*(lambda k:k*k*(3-2*k))(min(1,max(0,(abs(d)-7)/17))); eixo.append(em(s,-d)+[round(y,2)])
    m=[largura(s,sg) for sg in (-1,1)]; m=[q for q in m if q]; w=dict(desvio=float(np.mean([q['desvio'] for q in m])),meia=[round(float(np.mean([q['meia'] for q in m])),1)]*2,calcada=[round(float(np.mean([q['calcada'] for q in m])),1)]*2) if m else dict(desvio=0,meia=[4.4,4.4],calcada=[2.6,2.6])
    y0=Y(s+w['desvio']); eixo=[]
    for d in ds:
        y=y0 if abs(d)<=6 else float(f(np.clip(d,pts[0][0],pts[-1][0]))); y=y0+(y-y0)*(lambda k:k*k*(3-2*k))(min(1,max(0,(abs(d)-7)/17))); eixo.append(em(s+w['desvio'],-d)+[round(y,2)])
    ruasT[k]=dict(id=k,nome=nome,tipo='local',piso='asfalto',faixas=2,mao='a confirmar',sentido=1,eixo=eixo,meia=[w['meia']]*len(eixo),calcada=[w['calcada']]*len(eixo),s=s,**(dict(fecha=True,faixa=True) if lados!=(1,1) else {}),lados=['leste'] if lados==(1,0) else ['leste','oeste'],fonte='ladeira: curvas de 1 m do GeoSampa; largura: camada calcada do GeoSampa'+('' if m else ' (não lida, estimada)'),mao_nota='sem dado aberto lido; estimar')
for k,(nome,s,fo,pts) in TORTA.items():
    q=[px2utm(fo,a,b) for a,b,_ in pts]; n0=min(range(len(q)),key=lambda i:abs(st(*q[i])[0]-s)+abs(st(*q[i])[1])); d=np.r_[0,np.cumsum([math.dist(q[i],q[i+1]) for i in range(len(q)-1)])]; d=d-d[n0]
    y0=Y(s); kk=sorted([(d[i],p[2]-Z0) for i,p in enumerate(pts) if p[2]]+[(0.,y0)]); f=PchipInterpolator([a for a,_ in kk],[b for _,b in kk])
    from shapely.geometry import LineString as LS
    l_=LS(q); D=sorted(set([float(v) for v in d]+[float(v) for v in (-34,-26,-21,-17,-13,-9,-5,5,9,13,17,21,26,34) if d[0]<v<d[-1]])); eixo=[]
    for v in D:
        p=l_.interpolate(v-d[0]); si,ti=st(p.x,p.y); base=Y(si) if abs(ti)<28 else y0; y=float(f(np.clip(v,kk[0][0],kk[-1][0]))); w=min(1,max(0,(abs(ti)-6)/(20 if k=='costa' else 18))); w=w*w*(3-2*w); eixo.append([round(float(t),2) for t in jogo(p.x,p.y)]+[round(base+(y-base)*w,2)])
    # largura: atravessa a calçada cinza de 20 a 34 m do cruzamento
    im=cv2.cvtColor(cv2.imread(f'entrada/via{fo}.jpg'),cv2.COLOR_BGR2RGB).astype(int); W=[]
    for v in [v for v in np.arange(-36,36.1,2) if abs(v)>=20 and d[0]<v<d[-1]-1]:
        p=l_.interpolate(v-d[0]); e=l_.interpolate(v-d[0]+.5); ux,uy=(e.x-p.x)/.5,(e.y-p.y)/.5; (cx,cy),an=TILES[fo]; an=math.radians(an); l1=[]
        for sg in (1,-1):     # +1 = esquerda de quem anda no sentido do eixo
            g=[]
            for k_ in np.arange(1.5,11,.08):
                X,Y_=p.x-uy*sg*k_-cx,p.y+ux*sg*k_-cy; px=int(763.5+(X*math.cos(an)+Y_*math.sin(an))/M); py=int(394.5+(X*math.sin(an)-Y_*math.cos(an))/M)
                if 0<=px<1515 and 6<py<780 and abs(im[py,px]-224).max()<16: g.append(k_)
            if len(g)>6: l1+=[g[0],min(5,sum(1 for a in g if a-g[0]<5)*.08)]
        if len(l1)==4: W.append(l1)
    w=np.median(W,0) if W else [4.4,2.6,4.4,2.6]
    lados=SO.get(s,('leste','oeste')); ruasT[k]=dict(**({'fecha':True,'faixa':True} if len(lados)<2 else {}),id=k,nome=nome,tipo='local',piso='asfalto',faixas=2,mao='a confirmar',sentido=1,eixo=eixo,meia=[[round(float(w[0]),1),round(float(w[2]),1)]]*len(eixo),calcada=[[round(float(w[1]),1),round(float(w[3]),1)]]*len(eixo),s=s,lados=list(lados),fonte='traçado, ladeira (curvas de 1 m) e largura do GeoSampa'+('' if W else ' (largura estimada)'),mao_nota='sem dado aberto lido; estimar')
    if len(lados)<2 and n0: ruasT[k]['eixo']=ruasT[k]['eixo'][::-1]
# ---- lotes
USO=dict([('10','residência'),('13','residência coletiva'),('14','residência com comércio'),('15','residência com comércio'),('22','apartamentos com loja'),('30','escritórios'),('31','escritórios'),('40','loja'),('41','loja com residência'),('42','loja com residência'),('43','comércio ou serviço'),('44','comércio ou serviço'),('62','estacionamento'),('61','estacionamento'),('70','cinema'),('71','cinema'),('32','escritórios'),('63','estacionamento'),('65','outro'),('80','hotel'),('00','terreno'),('91','outro')])
livres={p for p in IP if IP[p]['uso']=='XX'}
def cad(l):
    if 'numero' in l['fonte']['medido']: return acha(l['numero'],l['lado'],2),'cadastro'
    c=[p for p in livres if (p%2==0)==(l['lado']=='par') and abs(p-l['numero'])<=12]
    if c: p=min(c,key=lambda p:abs(p-l['numero'])); livres.discard(p); return IP[p],'cadastro, casado pela posição'
    return None,'estimado pela numeração do trecho'
RAMO={'loja':['roupa','brecho','discos','otica','livraria','instrumentos','salao','tatuagem','papelaria','barbearia','farmacia','cafe','mercado'],'misto':['boteco','lanchonete','cafe','chaveiro','brecho','barbearia','padaria','tatuagem','salao'],'serv':['restaurante','bar','salao','tatuagem','farmacia','cafe','otica']}
usoR={}; TEM=dict(banco=5,bar=4,barbearia=2,boteco=3,brecho=2,cafe=2,chaveiro=1,discos=3,farmacia=2,instrumentos=2,lanchonete=3,livraria=3,mercado=3,otica=1,padaria=1,papelaria=2,restaurante=3,roupa=4,salao=2,tatuagem=2)   # marcas por ramo no letreiros.js da Obra
def ramo(k,ant):
    ok=lambda r:r not in ant and usoR.get(r,0)<TEM[r]
    c=[r for r in RAMO[k] if ok(r)] or [r for r in TEM if r!='banco' and ok(r)] or RAMO[k]; q=min(c,key=lambda r:(usoR.get(r,0),rn.random())); usoR[q]=usoR.get(q,0)+1; return q
CORES=dict(sobrado=['#c9b48c','#8f5140','#d8d0bd','#5f7a72','#b98a4b','#a9a294','#caa79a'],anos40=['#b3a68c','#a59f90','#c2ae8a'],anos60=['#8fa9a2','#b9a47f','#7c8ea3','#c6c0ad','#9a7f6a'],comercial=['#b5ab98','#8d8f8e','#a39a86'],atual=['#c9c7c1','#6d6f70','#ada79c'],hotel=['#b4896a','#c7b591'],vidro=['#6f8791'],estacionamento=['#cfcabc'],galeria=['#c4bda9'])
def aptos(A,frente,fundo,h_and):
    """quantos cabem por andar: 80% da laje é apartamento; média de 58 m²; cada um precisa de uns 6 m de parede com janela (frente e fundo do prédio; lateral só se a laje for funda)"""
    util=A*.80; por_area=util/58; larg=A/max(8,min(fundo,45)); jan=(2*larg+(2*min(fundo,45)*.5 if A>260 else 0))/6.0; n=int(max(2,min(8,round(min(por_area,jan))))); return n, round(util/n)
def monta(q,s0,s1,cruz_ini,cruz_fim,z_emenda,ja):
    lot=[]; ant=[]; usoR.clear()
    for l in L['lotes']:
        sm=(l['s0']+l['s1'])/2
        if not s0<sm<s1 or l['rua']!='augusta-centro' or l['frente_m']<3.9 or l['id'] in ja: continue
        c,onum=cad(l); A=Polygon(l['contorno']).area; h=l['altura_m']; f=l['frente_m']; nh=max(1,round(h/3.15)); uso=c['uso'] if c else None
        if uso in('?N','?R') : uso=None; grupo='residência' if c['uso']=='?R' else 'não residencial'
        else: grupo=None
        ucode=uso if uso and uso!='XX' else None; desc=USO.get(ucode) if ucode else None
        if not desc and grupo: desc=(l['uso'] if l['uso'] else grupo)
        if q>4: desc={'estacionamento ou posto':'estacionamento','cinema, teatro ou clube':'cinema','hotel ou pensão':'hotel','escritórios com loja':'escritórios'}.get(desc,desc)
        cond=bool(c and c['uso']=='XX'); novo=False; an=nh; onde='altura do GeoSampa / 3,15'
        ob=c['construida'] if c else None
        if ob:
            r_=ob/A
            if (r_>nh*2 and ob>1500 if q<5 else r_>nh*1.6 and ob>1500 and A>.4*(c['terreno'] or 1e9)): novo=True; an=int(max(nh,round(ob*.72/(c['terreno']*.55)))); h=round(an*3.05+1.5,1); onde='área construída do cadastro: o prédio é mais novo que o mapa de alturas; estimado com 28% em garagem e 55% de ocupação'; A=c['terreno']*.55
            elif abs(r_-nh)<=1.2 and r_>=.8: an=max(1,round(r_)); onde='área construída dividida pela projeção (cadastro)'
        if not novo and an>max(1,int(h/2.5)): an=max(1,int(h/2.5)); onde='área construída, limitada pela altura medida'
        if cond: prov='residencial' if h>=14 else 'comercial'; desc='condomínio'
        elif desc in('apartamentos com loja',) or (desc and desc.startswith('resid')) or (desc or '').startswith('loja com resid'): prov='residencial'
        elif desc=='escritórios': prov='escritório'
        elif desc in('hotel','estacionamento','cinema','terreno'): prov=desc
        elif desc is None: prov='residencial' if h>=17 else 'comercial'
        else: prov='comercial'
        if prov=='comercial' and h>=20: prov='escritório'
        if (desc or '').startswith('hotel'): prov='hotel'
        if ob and not novo: A=min(A,max(40,ob/an))
        # moradia: quantos por andar
        ap=None
        if prov=='residencial' and an>=2:
            if an<=3 and h<11.5 and f<13: ap=dict(por_andar=1 if A<150 else 2,area_media_m2=round(A*.8/(1 if A<150 else 2)),andares_de_moradia=an-1,obs='sobrado: moradia em cima da loja')
            else: n,am=aptos(A,f,l['fundo'],an); ap=dict(por_andar=n,area_media_m2=am,andares_de_moradia=an-1)
            ap['base']='estimado pela laje: 80% útil, 6 m de parede com janela por apartamento, de 2 a 8'
        elif prov=='residencial': ap=dict(por_andar=1,area_media_m2=round(A*.5),andares_de_moradia=1,obs='térreo com comércio na frente e moradia nos fundos',base='estimado')
        # acabamento proposto
        t='hotel' if prov=='hotel' else 'estacionamento' if prov in('estacionamento','terreno') else 'vidro' if prov=='escritório' and novo else 'comercial' if prov=='escritório' else 'galeria' if prov=='cinema' else 'sobrado' if h<9.8 and f<13 else 'comercial' if h<12 else rn.choice(['anos40','anos60','anos60']) if h<26 else rn.choice(['anos60','atual','anos60'])
        dec=dict(sobrado=rn.choice([1926,1931,1938,1946,1952]),anos40=rn.choice([1941,1946,1950]),anos60=rn.choice([1957,1962,1968]),comercial=rn.choice([1972,1979,1985]),atual=rn.choice([2008,2016,2021]),hotel=1949,vidro=2013,estacionamento=1975,galeria=1964)[t]
        cor=rn.choice([k for k in CORES[t] if k not in ant[-2:]] or CORES[t]); ant.append(cor)
        mat=dict(sobrado='reboco',anos40='reboco',anos60='pastilha',comercial=rn.choice(['granilite','concreto']),atual=rn.choice(['concreto','reboco']),hotel='reboco',vidro='vidro',estacionamento='reboco',galeria='concreto')[t]
        te=[]; u_=round(f-.7,1); loja_ok=prov in('comercial',) or desc in('apartamentos com loja','loja com residência','residência com comércio') or (l.get('comercio_no_terreo') and prov!='estacionamento')
        rk='misto' if desc and 'loja com' in desc else 'loja' if desc=='loja' else 'serv'
        if t in('estacionamento',): te=[]
        elif prov=='cinema': te=[dict(tipo='galeria',larg=round(u_*.5,1)),dict(tipo='loja',larg=round(u_*.22,1),ramo='cafe'),dict(tipo='sala',larg=round(u_*.22,1))]
        else:
            pt=4.2 if t in('hotel','vidro') else 2.4 if an>4 else 1.3; precisa=an>1 or prov!='comercial'; rest=u_-(pt if precisa else 0); n=max(1,min(5,round(rest/5.2))); w=round(rest/n-.25,1); it=[]
            for i in range(n):
                if loja_ok or prov=='hotel': r_=ramo(rk,[x.get('ramo') for x in it]+[x.get('ramo') for x in (lot[-1]['terreo'] if lot else [])]); d=dict(tipo='loja',larg=w,ramo=r_); d.update(aberta=True) if r_ in('boteco','lanchonete','bar') else None; it.append(d)
                else: it.append(dict(tipo='sala',larg=w))
            if precisa: it.insert(len(it)//2,dict(tipo='portaria',larg=pt,**({'hotel':True} if t=='hotel' else {})))
            if prov in('residencial','escritório') and an>6 and w>3.6: it[-1]=dict(tipo='garagem',larg=min(3.4,w))
            te=it
        lado=l['lado_obra']; esq={}
        if tem(cruz_ini,lado) and abs(l['s0']-cruz_ini)<11: esq=dict(esquina='esquerda' if lado=='leste' else 'direita')
        if tem(cruz_fim,lado) and abs(l['s1']-cruz_fim)<11: esq=dict(esquina='direita' if lado=='leste' else 'esquerda')
        num=c['porta'] if c else l['numero']
        lot.append(dict(id=('p' if lado=='leste' else 'i')+str(num),numero=num,rua='augusta',lado=lado,frente=l['frente'],testada_m=f,fundo=round(min(l['fundo'],45),1),altura_m=max(h,3.7),andares=an,uso=desc,uso_codigo=ucode,uso_jogo=prov,comercio_no_terreo=bool(loja_ok),apartamentos=ap,laje_m2=round(A),terreno_m2=c['terreno'] if c else None,construida_m2=ob,tipo=t,decada=dec,material=mat,cor=cor,estado=round(min(.75,max(.05,(2026-dec)/150+rn.uniform(-.12,.15))),2),terreo=te,**esq,ja_no_jogo=False,contorno=l['contorno'],piso_y=l['piso_y'],**({'nome_publico':'Espaço Augusta de Cinema'} if num==1475 else {}),
          fonte=dict(uso='o cadastro só diz por escrito residencial ou não residencial; o detalhe (hotel, escritório, loja) é leitura nossa do código',medido=['frente','testada_m','fundo','contorno','piso_y']+([] if novo else ['altura_m'])+(['terreno_m2'] if c and c['terreno'] else [])+(['construida_m2'] if ob else [])+(['uso_codigo'] if ucode else []),numero=onum,andares=onde,uso_jogo='cadastro' if ucode and prov!='comercial' or desc=='loja' else 'deduzido do cadastro e da altura',apartamentos='estimado',acabamento='proposta nossa (FACHADAS.md): a Obra pode mudar'),**({'predio_mais_novo_que_o_mapa':True} if novo else {})))
    vis={}
    for o in lot: vis[o['id']]=vis.get(o['id'],0)+1; o['id']+='' if vis[o['id']]==1 else 'abc'[vis[o['id']]-2]
    lot.sort(key=lambda o:(o['lado'],o['frente'][0][1] if o['lado']=='leste' else o['frente'][1][1]))
    zi,zf=z_emenda; ix=[i for i,e in enumerate(R['eixo']) if zi-.1<=e[1]<=zf+.1]
    ru=dict(id='augusta',nome='Rua Augusta',tipo='secundaria',piso='asfalto',faixas=3,mao='dupla',mao_nota='mão e número de faixas lidos no OpenStreetMap só até 170 m da Paulista; daqui em diante é continuação estimada',sentido=1,eixo=[R['eixo'][i] for i in ix],meia=[R['meia'][i] for i in ix],calcada=[R['calcada'][i] for i in ix])
    zl0,zl1=em(s0,0)[1],em(s1,0)[1]; fd=[f for f in L['fundos'] if zl0<np.mean([c[1] for c in f['contorno']])<zl1 and (480<np.mean([c[0] for c in f['contorno']])<650 if q<5 else abs(np.mean([c[0] for c in f['contorno']])-np.interp(np.mean([c[1] for c in f['contorno']]),[e[1] for e in R['eixo']],[e[0] for e in R['eixo']]))<95)]
    mob=[]; us=[]
    G=lambda s,k,i:float(np.interp(s,R['s'],[m[k] for m in R[i]]))
    dist=dict(poste=.42,arvore=.72,lixeira=.4,ponto_onibus=1.0); fr=[c for c in(cruz_ini,cruz_fim) if c]
    for m in L['mobilia']:
        if m['tipo'] not in dist or not zi-6<m['z']<zf or any(abs(m['s']-c)<7.5 for c in fr): continue
        k=1 if m['lado']=='impar' else 0; s=m['s']; ru_=lambda s,r:any(a==k and abs(b-s)<r for a,b in us)
        if m['tipo']=='lixeira' and ru_(s,9): continue
        if m['tipo']=='arvore' and ru_(s,1.6): s+=1.6
        us.append((k,s)); x,z=em(s,(1 if k else -1)*(G(s,k,'meia')+dist[m['tipo']])); g=90 if k else -90; n=m['tipo'].replace('ponto_onibus','ponto'); mob.append(dict(tipo=n,x=x,z=z,**({'porte':round(rn.uniform(.4,.95),2)} if n=='arvore' else {'giro':g}),**({'luz':True} if n=='poste' else {})))
    c=cruz_fim
    if c:
        w=next(r for r in ruasT.values() if r['s']==c)['meia'][0]
        for tp,s,k,ex in (('semaforo',c-w[0]-4.2,1,dict(giro=90,espelho=True)),('semaforo_ped',c-w[0]-4.0,0,dict(giro=-90)),('placa_rua',c-w[0]-3.0,1,dict(giro=0,nomes=['RUA AUGUSTA'])),('placa_rua',c-w[0]-3.0,0,dict(giro=0,nomes=[next(r['nome'].upper() for r in ruasT.values() if r['s']==c)]))):
            x,z=em(s,(1 if k else -1)*(G(s,k,'meia')+.5)); mob.append(dict(tipo=tp,x=x,z=z,**ex,fonte='estimado'))
    tr=[{k:v for k,v in r.items() if k!='s'} for r in ruasT.values() if r['s']==cruz_fim]
    vaos=[]
    for lado in ('leste','oeste'):
        qs=sorted([(min(p[1] for p in o['frente']),max(p[1] for p in o['frente'])) for o in lot if o['lado']==lado])
        for a,b in zip([(0,(em(s0 if q>2 else 192,0)[1]+(9 if q>2 else 0)) if q<5 else em(cruz_ini if tem(cruz_ini,lado) else s0,0)[1]+(9 if tem(cruz_ini,lado) else 0))]+qs,qs+[((em(s1 if q<4 else 500,0)[1]-(9 if q<4 else 0)) if q<5 else em(cruz_fim if tem(cruz_fim,lado) else s1,0)[1]-(9 if tem(cruz_fim,lado) else 0),0)]):
            if b[0]-a[1]>3.2: vaos.append(dict(lado=lado,z=[round(a[1],1),round(b[0],1)],nota='sem prédio na frente no mapa oficial: muro, portão ou pátio'))
    J=dict(formato='obra-1',quadra=q,sobre=f"Rua Augusta, quadra {q}. Eixos do jogo: x rumo à Consolação, z rumo ao centro, y para cima, metros. y = 0 no asfalto da Paulista.",licenca='Dados: GeoSampa, Prefeitura de São Paulo, CC BY-SA 4.0 (este arquivo segue a mesma licença). Mão e faixas: © colaboradores do OpenStreetMap, ODbL.',
      emenda_anterior=dict(z=R['eixo'][ix[0]][1],y=R['eixo'][ix[0]][2],meia=ru['meia'][0],calcada=ru['calcada'][0],nota='primeiro ponto do eixo = último da quadra anterior, mesma largura e mesma altura'),ruas=[ru]+tr,lotes=lot,vaos=vaos,fundos=[dict(altura_m=f['altura_m'],contorno=f['contorno']) for f in fd],mobilia=mob)
    json.dump(J,open(f'../dados/quadra{q}.json','w'),ensure_ascii=False,separators=(',',':'),default=float); return J
zg=lambda s:min(R['eixo'],key=lambda e:abs(e[1]-em(s,0)[1]))[1]
Z=[204.97,zg(291.1+20),zg(399.9+20),zg(508.2+20)]
Q=[monta(2,190,291.1,185.7,291.1,(Z[0],Z[1]),set()),monta(3,291.1,399.9,291.1,399.9,(Z[1],Z[2]),set()),monta(4,399.9,522,399.9,508.2,(Z[2],Z[3]),set())]
Z+=[zg(646.6+20),zg(724.3+20),zg(1058)]
Q+=[monta(5,522,646,508.2,646.6,(Z[3],Z[4]),set()),monta(6,646,726,646.6,724.3,(Z[4],Z[5]),set()),monta(7,726,1043,724.3,1042.3,(Z[5],Z[6]),set())]
if __name__=='__main__':
    from relevo import ajusta; from pathlib import Path; f=Path('../dados/quadra2.json').resolve(); Q[0]['relevo']=ajusta(f); json.dump(Q[0],open(f,'w'),ensure_ascii=False,separators=(',',':'),default=float)   # a Antônio Carlos cruza em ladeira
    f=Path('../dados/quadra6.json').resolve(); Q[4]['relevo']=ajusta(f,.05); json.dump(Q[4],open(f,'w'),ensure_ascii=False,separators=(',',':'),default=float)   # a Costa também
    for J in Q:
        print(J['vaos']); print('QUADRA',J['quadra'],J['emenda_anterior']['z'],J['emenda_anterior']['y'],'lotes',len(J['lotes']),'fundos',len(J['fundos']),'mob',len(J['mobilia']))
        for o in J['lotes']: print(' ',o['id'],o['lado'][0],o['testada_m'],'h',o['altura_m'],'and',o['andares'],o['uso'],'→',o['uso_jogo'],o['apartamentos'] and (o['apartamentos']['por_andar'],o['apartamentos']['area_media_m2']),o['tipo'],[t.get('ramo',t['tipo']) for t in o['terreo']],o.get('esquina',''),'NOVO' if 'predio_mais_novo_que_o_mapa' in o else '')
    for r in ruasT.values(): print(r['id'],r['meia'][0],r['calcada'][0],r['eixo'],r['fonte'][-30:])
