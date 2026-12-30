# Distribui o comercio do mapa a partir da contagem do OpenStreetMap (contagem-osm.json) e das 68 lojas ja escritas.
import json, os, random, glob, math
from shapely.geometry import Polygon, Point, LineString
AQ=os.path.dirname(os.path.abspath(__file__)); random.seed(2026)
geo=json.load(open(AQ+'/geo.json')); osm=json.load(open(AQ+'/contagem-osm.json'))
RAMOS=[ # (chave, nome, familia, chaves do mapa aberto)
('padaria','Padaria','comer','s:bakery s:pastry'),('restaurante','Restaurante','comer','a:restaurant'),('lanchonete','Lanchonete e pastel','comer','a:fast_food'),('cafe','Café e doce','comer','a:cafe s:confectionery s:chocolate s:coffee s:ice_cream'),
('boteco','Boteco e bar','noite','a:bar a:pub'),('balada','Balada','noite','a:nightclub'),('adega','Adega','noite','s:alcohol s:beverages s:wine'),('tabacaria','Tabacaria','noite','s:tobacco'),
('mercado','Mercado e hortifruti','compra','s:supermarket s:greengrocer s:butcher s:deli s:grocery s:seafood s:wholesale'),('conveniencia','Conveniência','compra','s:convenience s:kiosk'),('banca','Banca','compra','s:newsagent'),('loja','Loja de tudo e casa','compra','s:variety_store s:hardware s:furniture s:department_store s:houseware s:doityourself s:paint s:gift s:general'),('livraria','Papelaria, livro e disco','compra','s:books s:stationery s:copyshop s:music s:musical_instrument s:games'),
('farmacia','Farmácia','saude','a:pharmacy'),('saude','Posto de saúde e hospital','saude','a:clinic a:hospital'),('pet','Pet shop','saude','s:pet'),
('roupa','Roupa e tênis','estilo','s:clothes s:shoes s:bag s:jewelry s:sports s:fashion_accessories'),('brecho','Brechó','estilo','s:second_hand s:charity'),('salao','Salão e barbearia','estilo','s:hairdresser s:beauty s:cosmetics s:perfumery'),('tatuagem','Tatuagem','estilo','s:tattoo'),('academia','Academia','estilo','l:fitness_centre'),
('posto','Posto','carro','a:fuel'),('oficina','Oficina e peças','carro','s:car_repair s:car_parts s:motorcycle s:motorcycle_repair s:car a:car_wash c:tinsmith'),('borracharia','Borracharia','carro','s:tyres'),
('banco','Banco','dinheiro','a:bank'),('loterica','Lotérica','dinheiro','s:lottery'),('celular','Celular e eletrônico','dinheiro','s:mobile_phone s:electronics s:computer c:electronics_repair'),
('hotel','Hotel','dormir','t:hotel t:hostel a:love_hotel'),('cultura','Museu, teatro e cinema','cultura','t:museum a:theatre a:cinema'),('templo','Igreja e templo','cultura','a:place_of_worship')]
# km2 real de cada retangulo contado
CX={'paulista_augusta':(-23.572,-46.664,-23.548,-46.640),'centro':(-23.552,-46.648,-23.533,-46.625),'liberdade':(-23.570,-46.641,-23.553,-46.628),'jardins':(-23.578,-46.680,-23.560,-46.655),'pinheiros':(-23.572,-46.702,-23.545,-46.678),'ibirapuera':(-23.605,-46.668,-23.575,-46.640),'morumbi':(-23.625,-46.718,-23.595,-46.695),'paraisopolis':(-23.625,-46.735,-23.608,-46.718),'heliopolis':(-23.620,-46.602,-23.602,-46.585),'mooca_tatuape':(-23.565,-46.610,-23.535,-46.565),'santana':(-23.515,-46.640,-23.485,-46.615),'santo_amaro_interlagos':(-23.705,-46.710,-23.645,-46.685),'grajau':(-23.785,-46.705,-23.735,-46.655),'baixada':(-23.980,-46.345,-23.950,-46.300),'capao':(-23.678,-46.785,-23.648,-46.755),'ipiranga':(-23.605,-46.618,-23.580,-46.592),'diadema':(-23.705,-46.635,-23.680,-46.605)}
# Perdizes entrou depois da contagem (Victor, 29/12, 22h44): ate contar, usa a mistura de Pinheiros com 55% do movimento e a ficha diz que e estimativa.
SEM_CONTA={'perdizes':('pinheiros',.55)}; ESTADIOS=[(4.28,11.42),(9.62,11.42)]
km2=lambda b:(b[2]-b[0])*110.8*(b[3]-b[1])*101.9
# Na periferia o mapa aberto registra muito pouco. Estes valores por km2 sao ESTIMATIVA nossa, usados como piso.
PISO={'padaria':4,'restaurante':3,'lanchonete':9,'cafe':2,'boteco':14,'adega':5,'tabacaria':1.5,'mercado':10,'conveniencia':1,'loja':9,'livraria':1.5,'farmacia':4,'saude':1,'pet':2,'roupa':8,'brecho':.8,'salao':14,'tatuagem':.8,'academia':1.5,'posto':1,'oficina':6,'borracharia':2,'loterica':.6,'celular':3,'templo':8,'banca':.5}
FATOR={'favela':1.0,'mista':.52,'media':.42} # quanto do piso vale em cada tipo de bairro
# ENXUGADO a pedido do Victor (29/12, 22h19): a proporcao e a real, a quantidade e de jogo.
TOTAL=632
# Victor, 29/12, 22h41: espalhar mais, nao concentrar. O tamanho do bairro pesa 65%, o movimento de verdade 35%.
PESO_AREA=.65
# lojas abertas (toda loja aberta tem interior de verdade; o resto e porta de aco baixada)
ENTRA={'grajau':16,'paulista_augusta':20,'centro':9,'liberdade':6,'jardins':7,'pinheiros':5,'perdizes':4,'mooca_tatuape':8,'santana':8,'ibirapuera':4,'morumbi':5,'paraisopolis':4,'heliopolis':3,'capao':6,'ipiranga':6,'santo_amaro_interlagos':6,'diadema':5,'baixada':8}
BASICO=('farmacia','padaria','mercado','lanchonete','boteco')
def dentro(g,n,eixos,todos,folga):
    x0,y0,x1,y1=g.bounds; out=[]; t=0
    while len(out)<n and t<n*900:
        t+=1; f=folga*(1 if t<n*300 else .6 if t<n*600 else .3)
        if eixos and random.random()<.35:
            L=random.choices(eixos,[e.length for e in eixos])[0]; q=L.interpolate(random.random(),normalized=True); p=Point(q.x+random.gauss(0,.03),q.y+random.gauss(0,.03))
        else: p=Point(random.uniform(x0,x1),random.uniform(y0,y1))
        if g.contains(p) and all((p.x-a)**2+(p.y-b)**2>f*f for a,b in todos): out.append((p.x,p.y)); todos.append((p.x,p.y))
    return out
lojas=[json.load(open(f)) for f in sorted(glob.glob(AQ+'/../../sistemas/comercio/dados/lojas/*.json'))]
def casa(l):
    b,o=l.get('bairro'),l.get('onde','')
    if 'Liberdade' in o: return 'liberdade'
    if 'Palmeiral' in o or 'Palm Lame' in o or 'Conjunto' in o or b=='periferia' and l['ramo']=='tabacaria' and '1 de' in o: return 'grajau'
    if b=='periferia': return 'capao'
    return {'Augusta':'paulista_augusta','Paulista':'paulista_augusta','centro':'centro','Jardins':'jardins','Pinheiros':'pinheiros','Mooca':'mooca_tatuape','Zona Leste':'mooca_tatuape'}[b]
nomes={k:[] for k in geo['bairros']}
for l in lojas: nomes[casa(l)].append([l['nome'],l['ramo'].replace('_',' ')])
vias=[LineString(v) for k,v in geo['ruas'].items() if k not in('Estrada da serra','Subida da Cantareira')]
B={};P=[];DEN={};EST={};todos=[]
for k,b in geo['bairros'].items():
    fo,fa_=SEM_CONTA.get(k,(k,1)); d={a:v*fa_ for a,v in osm['bairros'].get(fo,{}).get('c',{}).items()}; ar=km2(CX[fo]); tp=b['tipo']; DEN[k]={}; EST[k]=0
    for rk,rn,fa,ch in RAMOS:
        real=sum(d.get(c_,0) for c_ in ch.split())/ar; v=max(real,PISO.get(rk,0)*FATOR[tp]) if tp in FATOR else real
        DEN[k][rk]=v; EST[k]+=v if v>real+.01 or k in SEM_CONTA else 0
mov={k:sum(v.values())*geo['bairros'][k]['km2'] for k,v in DEN.items()}; sm=sum(mov.values()); sa=sum(b['km2'] for b in geo['bairros'].values())
for k,b in geo['bairros'].items():
    g=Polygon(b['contorno']).buffer(0)
    for ex,ey in ESTADIOS: g=g.difference(Point(ex,ey).buffer(.3))
    alvo=TOTAL*(PESO_AREA*b['km2']/sa+(1-PESO_AREA)*mov[k]/sm); soma=sum(DEN[k].values())
    ei=[]
    for v in vias:
        q=v.intersection(g); ei+=[x for x in getattr(q,'geoms',[q]) if x.length>.05]
    q_={rk:alvo*DEN[k][rk]/soma for rk in DEN[k]}; cont={rk:int(v) for rk,v in q_.items()}
    for rk in BASICO: cont[rk]=max(1,cont[rk])
    for rk in sorted(q_,key=lambda r:-(q_[r]-int(q_[r]))):
        if sum(cont.values())<round(alvo) and cont[rk]<=q_[rk]: cont[rk]+=1
    n=sum(cont.values()); folga=.62*math.sqrt(g.area/n); pts=dentro(g,n,ei,todos,folga); random.shuffle(pts)
    tipos=[i for i,(rk,*_) in enumerate(RAMOS) for _ in range(cont[rk])]; ini=len(P)
    for (x,y),i in zip(pts,tipos): P.append([round(x,3),round(y,3),i,0])
    fila=P[ini:]; random.shuffle(fila); ordem=[r[0] for r in RAMOS]; visto={}
    for p in fila: visto[p[2]]=visto.get(p[2],0)+1; p.append(visto[p[2]])
    fila.sort(key=lambda p:(p[4],ordem[p[2]] not in BASICO)); q=min(ENTRA[k],len(fila))
    for p in fila[:q]: p[3]=1
    for p in fila: p.pop()
    B[k]={'entra':q,'total':len(pts),'cont':cont,'estimado':round(EST[k]/soma,2),'lojas':nomes[k],'contado':osm['bairros'].get(k,{}).get('n',0)}
json.dump({'ramos':[[a,b_,c] for a,b_,c,_ in RAMOS],'bairros':B,'pontos':P},open(AQ+'/comercio.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(P),sum(p[3] for p in P)); [print(k,v['total'],v['entra'],v['estimado'],sorted(v['cont'].items(),key=lambda t:-t[1])[:6],len(v['lojas'])) for k,v in B.items()]
