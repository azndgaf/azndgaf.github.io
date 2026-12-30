"""regioes.py -> regioes.json e a folha regioes.jpg. Os números da pele de cada parte do corpo, na conta do fonte/cor.py.
Direção, 30/12/2026. Serve para o Designer não ter que estudar parte por parte: ele põe o desenho, a base vem daqui.
mel: melanina em relação ao dorso do antebraço com sol (=1). san: fração de sangue na derme (antebraço .0094).
epi: epiderme em µm. der: derme em mm. oleo e poro: 0 a 1. pelo: fios por cm2 que se veem no homem; pen: penugem por cm2.
fonte: 'medido' tem estudo; 'ordem' o estudo dá só quem é maior que quem; 'olho' é estimativa da Direção, pode mudar."""
import json,os,sys,numpy as np
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'fonte')); import cor as c
#   nome                 mel   san   epi  der  oleo poro pelo pen fonte   o que faz ser gente
R=[('testa',            1.02,.0100,  70, 1.5, .85, .45,  0,290,'ordem','brilho em faixa no meio; linha só quando levanta a sobrancelha; mais escura que a bochecha'),
   ('tempora',           .98,.0088,  60, 1.2, .55, .25,  0,200,'olho','veia azulada fina; pele mais fria que a testa'),
   ('palpebra',         1.12,.0135,  45,  .5, .30, .03,  0, 60,'olho','a mais fina do corpo: sangue e veia aparecem; dobra com brilho úmido'),
   ('olheira',          1.15,.0150,  45,  .6, .25, .05,  0, 60,'olho','roxo ou marrom, nunca cinza; varia de pessoa para pessoa e com o sono'),
   ('nariz',             .97,.0190,  80, 2.0,1.00,1.00,  0,150,'ordem','o mais oleoso; ponto de poro escuro; vermelho na asa e na ponta; vasinho em quem tem mais idade'),
   ('bochecha',          .80,.0150,  70, 1.6, .40, .55,  0,150,'ordem','a mais clara e menos oleosa do rosto; vermelho em mancha, nunca redondo'),
   ('orelha',            .95,.0215,  60,  .9, .35, .10,  0, 80,'olho','luz atravessa: vermelha contra o sol; borda mais rosada que o meio'),
   ('labio_cima',       1.05,.0480,  60, 1.0, .10, .00,  0,  0,'olho','mais escuro que o de baixo; risco vertical fino; borda clara de luz em cima'),
   ('labio_baixo',       .66,.0540,  60, 1.0, .10, .00,  0,  0,'olho','mais cheio e rosado; seco no meio, úmido onde encosta'),
   ('queixo',           1.05,.0115,  75, 1.9, .75, .50, 45, 80,'ordem','barba feita deixa azul acinzentado por baixo da pele, não por cima'),
   ('bigode',           1.03,.0115,  70, 1.4, .60, .40, 55, 80,'olho','sombra da barba; suor aparece aqui primeiro'),
   ('mandibula',        1.00,.0105,  70, 1.4, .45, .35, 40, 80,'olho','barba falha embaixo; pelo encravado em alguns'),
   ('pescoco_frente',    .88,.0125,  60, 1.1, .30, .15, 10, 70,'ordem','derme fina; dobra horizontal; sombra do queixo guarda a cor sem sol'),
   ('nuca',             1.12,.0110,  80, 2.2, .40, .25,  8,100,'olho','queimada de sol, corte com a gola; vinco cruzado em quem trabalha na rua'),
   ('peito',             .78,.0098,  70, 1.8, .45, .20, 12, 60,'olho','V de sol da gola; pelo no meio em quem tem; pinta'),
   ('areola',           1.90,.0200,  70, 1.4, .20, .10,  2, 10,'olho','carocinhos na borda, borda nunca é um círculo perfeito'),
   ('barriga',           .66,.0085,  65, 1.7, .20, .12,  6, 40,'olho','a cor de verdade da pessoa; estria, dobra, marca do elástico'),
   ('costas_cima',       .82,.0098,  81, 2.5, .60, .35,  3, 60,'medido','espinha antiga, pinta, oleosa no meio; marca de regata'),
   ('costas_baixo',      .68,.0085,  78, 2.4, .20, .12,  2, 40,'olho','mais clara; duas covinhas; marca da cintura'),
   ('ombro',            1.00,.0100,  81, 2.0, .35, .20,  1, 60,'medido','sarda de sol; estria em quem treina'),
   ('braco_fora',        .90,.0092,  65, 1.5, .20, .15,  4, 40,'olho','bolinha áspera atrás do braço em alguns'),
   ('braco_dentro',      .60,.0090,  55, 1.1, .12, .05,  0, 25,'olho','clara, veia azul visível, quase sem pelo'),
   ('axila',            1.25,.0120,  60, 1.2, .45, .30, 60, 20,'olho','mais escura, úmida, dobra; pelo mais comprido'),
   ('cotovelo',         1.35,.0125, 110, 1.6, .05, .10,  0, 10,'olho','seco, enrugado quando estica, acinzentado de seco'),
   ('antebraco_fora',   1.00,.0094,  75, 1.4, .20, .12, 22, 20,'medido','é a régua: tudo aqui é comparado com ele'),
   ('antebraco_dentro',  .62,.0094,  55, 1.0, .12, .05,  2, 20,'olho','veia e tendão; a parte mais clara que a gente vê sempre'),
   ('dorso_mao',        1.05,.0115,  70,  .9, .15, .12, 10, 15,'olho','já está pronta: é a mão dele'),
   ('no_dedo',          1.30,.0165, 100, 1.0, .05, .05,  0,  0,'olho','mais escuro e mais vermelho juntos; ruga em anel'),
   ('palma',             .20,.0270, 400, 1.6, .00, .00,  0,  0,'olho','sem pelo e sem óleo; rosada em todo tom de pele; linha mais escura na pele escura'),
   ('nadega',            .58,.0100,  96, 2.2, .15, .15,  2, 40,'medido','a mais clara; marca de sunga; celulite existe em todo peso'),
   ('coxa_frente',       .74,.0082,  70, 1.7, .15, .15, 14, 18,'olho','corte da bermuda; joelho para baixo muda de cor'),
   ('coxa_dentro',       .72,.0095,  60, 1.3, .15, .08,  4, 18,'olho','mais fina; escurece onde uma roça na outra'),
   ('joelho',           1.30,.0135, 105, 1.7, .05, .10,  1, 10,'olho','como o cotovelo; cicatriz velha de tombo em quase todo mundo'),
   ('canela',            .92,.0080,  70, 1.3, .10, .15, 16, 14,'medido','seca, brilho de pele esticada no osso; roxo antigo; pelo grosso e ralo'),
   ('panturrilha',       .85,.0085,  70, 1.4, .10, .18, 15, 14,'medido','a saída de pelo mais larga do corpo; pele em volta do pelo levanta um pouco'),
   ('peito_do_pe',       .95,.0110,  70, 1.0, .05, .08,  4, 10,'olho','marca do chinelo em V; veia grossa'),
   ('sola',              .22,.0235, 600, 1.8, .00, .00,  0,  0,'olho','amarelada no calcanhar grosso, rosada no arco')]
K='mel san epi der oleo poro pelo penugem fonte olhar'.split()
TONS=[('muito_claro',70),('claro',65),('medio',56.5),('moreno',48),('escuro',40),('muito_escuro',31)]      # claridade do antebraço
D={r[0]:dict(zip(K,r[1:])) for r in R}
def melanina(nome,Mt,sol=1.):
    """sol 0 = nunca pega sol, 1 = trabalha na rua. Só muda onde o sol bate. Palma, sola e lábio não seguem o tom na mesma força."""
    f=D[nome]['mel']; base=.60
    if nome in('palma','sola'): return .012+f*.70*Mt
    if nome.startswith('labio'): return .010+f*.62*Mt
    if f>base and nome not in('areola','axila','cotovelo','joelho','no_dedo','olheira'): f=base+(f-base)*sol
    if f>1: f=1+(f-1)/(1+6*Mt)      # em pele escura a diferença entre partes diminui; sem isso vira preto esverdeado
    return Mt*f
if __name__=='__main__':
    import cv2
    MT={n:float(c.acha(L,.0094)) for n,L in TONS}; ruim=[]; G=[]
    for n in D:
        lin=[]
        for t,_ in TONS:
            cr=c.cor(melanina(n,MT[t]),D[n]['san']); lin.append((cr,c.lab(cr)))
        G.append(lin); D[n]['lab']={t:[round(float(x),1) for x in l[1]] for (t,_),l in zip(TONS,lin)}
        d=D[n]; d['mapa_melanina']=round(.78*d['mel']**(1/.85),3); d['mapa_sangue']=round(.135*(d['san']/.0094)**(1/1.45),3)      # o valor que vai no canal do mse.png
    L=lambda n,t:D[n]['lab'][t]
    for t,_ in TONS:
        for n in D:
            l,a,b=L(n,t); h=np.degrees(np.arctan2(b,a))
            if not(14<l<82): ruim.append((n,t,'claridade',l))
            if not(8<h<82): ruim.append((n,t,'matiz',round(h)))
        for a,b,q in(('palma','dorso_mao',0),('bochecha','testa',0),('antebraco_dentro','antebraco_fora',0),('nadega','ombro',0),('labio_baixo','labio_cima',0)):
            if L(a,t)[0]<=L(b,t)[0]: ruim.append((a,'devia ser mais claro que',b,t))
        for a,b in(('labio_baixo','bochecha'),('bochecha','testa'),('orelha','tempora'),('nariz','testa')):
            if L(a,t)[1]<=L(b,t)[1]: ruim.append((a,'devia ser mais vermelho que',b,t,L(a,t)[1],L(b,t)[1]))
    json.dump(dict(leia='gerado por regioes.py; mel é relativo ao antebraço; mapa_* vai direto no mse.png do fonte/tom.py',tons={t:dict(L=l,melanina=round(MT[t],4)) for t,l in TONS},regioes=D),open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'regioes.json'),'w'),ensure_ascii=False,indent=1)
    s=lambda x:np.where(x<=.0031308,x*12.92,1.055*np.maximum(x,1e-6)**(1/2.4)-.055)
    H,W=34,120; I=np.full((H*len(G)+40,200+W*len(TONS),3),245,'u1')
    for j,(t,_) in enumerate(TONS): cv2.putText(I,t.replace('_',' '),(204+j*W,26),0,.45,(30,30,30),1,cv2.LINE_AA)
    for i,(n,lin) in enumerate(zip(D,G)):
        cv2.putText(I,n.replace('_',' '),(8,62+i*H),0,.5,(30,30,30),1,cv2.LINE_AA)
        for j,(cr,_) in enumerate(lin): I[40+i*H:40+(i+1)*H,200+j*W:200+(j+1)*W]=(s(cr)*255).round()[::-1]
    cv2.imwrite(os.path.join(os.path.dirname(os.path.abspath(__file__)),'regioes.jpg'),I,[1,92]); print(len(D),'partes',len(TONS),'tons; problemas',len(ruim)); [print(' ',x) for x in ruim[:40]]
