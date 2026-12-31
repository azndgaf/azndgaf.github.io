# Que tipo de prédio mora onde. python3 que_predio_vai_onde.py -> que-predio-vai-onde.json e .md. É a única fonte: mude aqui, nunca no resto.
import json,os; A=os.path.dirname(os.path.abspath(__file__))+'/'
# id: nome, peças (None = falta), rua, lote (m), andares, recuo (m), térreo, nunca ao lado de
F={
'laje':('Casa de laje e bloco à vista','heliopolis_*, periferia_*','viela, ladeira, rua de bairro',(3.6,5.4),(1,4),(0,.5),'porta na calçada, um em cada seis é comércio',['muro_rico','torre_varanda','casa_moderna']),
'lote5':('Casa de lote 5 x 10 com portão','casa_* sobre kit-portao','rua de bairro, ladeira',(4.5,5.4),(1,3),(0,0),'portão de garagem no alinhamento',['muro_rico','torre_varanda']),
'geminado':('Sobrado geminado com mureta','ipiranga_*','rua de bairro',(5.4,5.4),(2,2),(2.5,4),'mureta e jardim',['laje']),
'conjunto':('Bloco de conjunto, quatro andares','palmeiral-* (peças próprias)','rua de dentro, coletora',(26,40),(4,5),(4,8),'grade em volta, térreo morado',['muro_rico','torre_varanda']),
'tres':('Três andares com escada na frente','tres_*','rua de bairro, coletora',(8.1,10.8),(3,3),(1.6,4),'soleira alta, mureta',['muro_rico','laje']),
'guarita':('Prédio de condomínio com guarita','predio_* e kit-portaria','rua de bairro, coletora, avenida',(18,36),(8,22),(5,8),'gradil, guarita, garagem',['laje']),
'antigo':('Prédio de pastilha com hall','predio_* e hall_antigo','rua de bairro, coletora, avenida',(13.5,18),(5,14),(0,3),'hall no meio, sem grade ou grade tardia',['laje']),
'centro':('Prédio antigo com loja embaixo','centro_loja, centro_andar, centro_topo','rua do Centro, calçadão, coletora',(8.1,16.2),(3,6),(0,0),'loja',['laje','muro_rico','geminado']),
'brise':('Prédio moderno do Centro','centro_loja, centro_brise','avenida, rua do Centro',(10.8,27),(6,24),(0,0),'loja ou galeria',['laje','geminado','muro_rico']),
'sobrado_loja':('Sobrado de comércio','centro_loja + casa_janelas','coletora, avenida de bairro',(5.4,8.1),(2,3),(0,0),'loja',['muro_rico']),
'galpao':('Galpão de fábrica','bras_*','coletora, rua de bairro perto do trem',(10.8,32.4),(1,2),(0,0),'porta de aço larga',['muro_rico','torre_varanda']),
'muro_rico':('Casa atrás de muro liso com hera','jardins_*','rua de bairro larga e plana',(18,30),(1,2),(5,8),'muro de 3,20',['laje','lote5','galpao','sobrado_loja']),
'casa_moderna':('Mansão de pedra e madeira','morumbi_muro, morumbi_entrada, morumbi_casa','rua curva, ladeira',(20,45),(2,3),(8,15),'muro de pedra, portão de ripa',['lote5','galpao','sobrado_loja']),
'torre_varanda':('Torre com varanda em arco','morumbi_torre, morumbi_entrada','avenida, rua curva',(27,45),(10,28),(9,15),'muro, portaria, jardim',['lote5','geminado','galpao']),
'vidro':('Torre de escritório de vidro','paulista_* (vidro ou aleta de concreto)','avenida',(30,60),(14,30),(5,12),'praça aberta, saguão alto',['laje','lote5','geminado','muro_rico']),
'torre_nova':('Torre nova de vidro claro','farialima_torre (uma por quarteirão), farialima_andar, farialima_praca: banco, arvore, cafe','avenida',(38,70),(12,28),(10,18),'praça aberta, café, saguão de 6,80',['laje','lote5','geminado','muro_rico','galpao']),
'praia':('Prédio de praia, alguns tortos','praia_*','avenida da praia, rua de trás',(16,27),(8,18),(3,6),'pilotis, jardim',['laje','galpao']),
}
# bairro: três que mandam em %, o resto sorteia em 'resto', a cara do lugar
B={
'Faria Lima':((('torre_nova',50),('vidro',25),('guarita',15)),['sobrado_loja','antigo'],'só na avenida: vidro claro, praça com café e árvore; a uma quadra dali já é Pinheiros ou Jardins'),
'Paulista e Augusta':((('antigo',40),('guarita',20),('vidro',20)),['brise','centro','sobrado_loja'],'Augusta: antigo e sobrado com loja, colados, descendo a ladeira. Na avenida Paulista a conta é outra: vidro 60%, brise 25%, antigo 15%'),
'Jardins':((('muro_rico',45),('antigo',25),('guarita',20)),['sobrado_loja','torre_varanda'],'muro com hera e copa de árvore fechando a rua'),
'Centro':((('centro',40),('brise',35),('antigo',20)),['sobrado_loja'],'cimalha antiga colada em lâmina de concreto'),
'Liberdade':((('sobrado_loja',40),('antigo',30),('centro',20)),['guarita','geminado'],'sobrado de loja com placa em pé'),
'Perdizes':((('guarita',45),('antigo',20),('geminado',20)),['tres','sobrado_loja'],'prédio com guarita em ladeira forte, sobrado que sobrou no meio'),
'Pinheiros':((('guarita',30),('geminado',25),('sobrado_loja',25)),['tres','vidro','antigo'],'sobrado que virou bar encostado em prédio novo'),
'Ibirapuera':((('muro_rico',50),('torre_varanda',25),('antigo',15)),['guarita'],'casa plana e verde, prédio raro e largo'),
'Morumbi':((('torre_varanda',45),('casa_moderna',35),('guarita',15)),['muro_rico'],'pedra, ladeira e torre isolada'),
'Paraisópolis':((('laje',75),('lote5',12),('sobrado_loja',10)),['tres'],'laje sobre laje no morro, com a torre do Morumbi atrás'),
'Capão e Campo Limpo':((('lote5',40),('laje',25),('conjunto',15)),['sobrado_loja','guarita'],'portão de lata e laje com varal'),
'Heliópolis':((('laje',75),('sobrado_loja',12),('conjunto',8)),['lote5'],'tijolo à vista, fio por cima, comércio em toda porta'),
'Ipiranga':((('geminado',45),('sobrado_loja',20),('guarita',15)),['tres','galpao','lote5'],'fileira de sobrado com telhado e mureta'),
'Mooca e Tatuapé':((('geminado',30),('galpao',25),('guarita',25)),['sobrado_loja','tres'],'galpão de tijolo pintado; no Tatuapé, a torre nova'),
'Santo Amaro':((('sobrado_loja',30),('galpao',25),('lote5',20)),['guarita','vidro','tres'],'comércio de calçada cheia, galpão perto do rio'),
'Interlagos':((('lote5',40),('geminado',20),('guarita',20)),['muro_rico','sobrado_loja'],'casa baixa e muro comprido; perto da represa, casa grande'),
'Grajaú':((('lote5',40),('laje',30),('conjunto',18)),['sobrado_loja'],'o Residencial Palm Lame no meio de lajes'),
'Santana':((('geminado',35),('guarita',30),('sobrado_loja',20)),['tres','antigo'],'sobrado em ladeira, prédio nas partes altas'),
'Diadema':((('lote5',35),('galpao',25),('laje',22)),['sobrado_loja','conjunto'],'fábrica e casa na mesma rua'),
'Baixada':((('praia',50),('antigo',20),('geminado',15)),['laje','sobrado_loja','galpao'],'parede de prédios na praia, um ou outro torto; galpão no porto'),
}
R=[('Esquina','Sempre comércio em coletora e avenida; em rua de bairro, uma em cada três. Centro: `esquina_*`, chanfro de 1,80. Periferia: `sobrado_loja` com portas nas duas ruas. Bairro rico: nunca loja, o muro dobra.'),
('Frente do metrô, até 150 m','`sobrado_loja` e `centro` sobem para metade dos lotes, sem recuo; no resto, `guarita` ou `vidro`. Nada de `muro_rico`, `casa_moderna` ou `laje` na mesma face.'),
('Beira de parque, primeira fileira','O mais alto que o bairro tem, com varanda virada para o verde: `torre_varanda` ou `antigo`. Sem galpão nem loja, só quiosque dentro do parque. Exceção: na represa, a beira é casa e mato.'),
('Embaixo e ao lado do viaduto','Primeira fileira cega ou fechada: `galpao`, `sobrado_loja` com porta baixada, lateral de prédio. Nenhuma sacada a menos de 8 m da pista. Embaixo: estacionamento, quadra, depósito.'),
('Vizinho que não combina','A coluna "nunca ao lado" vale para o mesmo lado da rua. Do outro lado da rua, ou de fundos, pode: Morumbi e Paraisópolis se encostam assim.'),
('Contra a repetição','Nunca três iguais seguidos com a mesma cor; exceção: `geminado` e `conjunto`, que nascem em fileira. Altura do vizinho muda ao menos um andar em `laje`, `antigo` e `brise`.')]
for b,(t,r,_) in B.items(): assert sum(p for _,p in t)<=100 and all(x in F for x,_ in t) and all(x in F for x in r),b; assert t==tuple(sorted(t,key=lambda q:-q[1])),b
ID={'Faria Lima':'farialima','Paulista e Augusta':'paulista_augusta','Jardins':'jardins','Centro':'centro','Liberdade':'liberdade','Perdizes':'perdizes','Pinheiros':'pinheiros','Ibirapuera':'ibirapuera','Morumbi':'morumbi','Paraisópolis':'paraisopolis','Capão e Campo Limpo':'capao','Heliópolis':'heliopolis','Ipiranga':'ipiranga','Mooca e Tatuapé':'mooca_tatuape','Santo Amaro':'santo_amaro','Interlagos':'interlagos','Grajaú':'grajau','Santana':'santana'}   # do mapa.py; Diadema e Baixada ainda não estão lá
br=lambda v:f'{v:g}'.replace('.',','); fx=lambda a:br(a[0]) if a[0]==a[1] else f'{br(a[0])} a {br(a[1])}'
mora={f:[b for b,(t,r,_) in B.items() if f in [x for x,_ in t]]+[f'({b})' for b,(t,r,_) in B.items() if f in r] for f in F}; cons=[]
for b,(t,r,_) in B.items():
    n=[x for x,_ in t]; cons+=[(b,x,y) for x in n for y in n if y in F[x][7]]
L=['| família | peças | mora em | rua | lote, m | andares | recuo, m | térreo | nunca ao lado de |','|---|---|---|---|---|---|---|---|---|']+[f"| **{v[0]}** `{k}` | {v[1] or '**falta**'} | {', '.join(mora[k])} | {v[2]} | {fx(v[3])} | {fx(v[4])} | {fx(v[5])} | {v[6]} | {', '.join(v[7])} |" for k,v in F.items()]
G=['| bairro | as três que mandam | o resto | a cara do lugar |','|---|---|---|---|']+[f"| **{b}** | {', '.join(f'{x} {p}%' for x,p in t)} | {', '.join(r)} | {c} |" for b,(t,r,c) in B.items()]
S=[f'- **{a}:** {b}' for a,b in R]; md='\n'.join(['**1. Família de fachada** (entre parênteses: aparece pouco)','']+L+['','**2. Bairro**','']+G+['','**3. O que muda**','']+S)+'\n'
open(A+'que-predio-vai-onde.md','w').write('# Que prédio vai onde\n**Porcentagem e medida são estimativa minha, do que se conhece de cada bairro; nada foi contado em mapa.** Sai de `que_predio_vai_onde.py`.\n\n'+md)
json.dump(dict(aviso='estimativa, não medido',familias={k:dict(nome=v[0],pecas=v[1],rua=v[2],lote_m=v[3],andares=v[4],recuo_m=v[5],terreo=v[6],nunca_ao_lado=v[7]) for k,v in F.items()},bairros={b:dict(id=ID.get(b),mistura=dict(t),resto=r,resto_pct=100-sum(p for _,p in t),cara=c) for b,(t,r,c) in B.items()},regras=[dict(caso=a,regra=b) for a,b in R]),open(A+'que-predio-vai-onde.json','w'),indent=1,ensure_ascii=False)
if __name__=='__main__': print(len(F),'famílias',len(B),'bairros'); print('não encostam, no mesmo bairro:',cons); print('sem bairro:',[f for f in F if not mora[f]])
