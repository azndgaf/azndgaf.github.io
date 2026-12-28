"""As placas da primeira quadra da Augusta. Origem de cada loja: meio da frente, no chão. x para a direita, z para cima, mm."""
from oficina import *
TEC={1:'luminoso de acrílico',2:'lona com luz por trás',3:'letra-caixa',4:'letra-caixa com luz',5:'neon de vidro',6:'neon de LED',7:'painel de LED',8:'pintura à mão',9:'adesivo no vidro',10:'bandeirola',11:'toldo',12:'cavalete, giz, faixa ou papel'}
LO=[]
def loja(id,lote,terreo,nome,ramo,larg,parede,desde,ideia,pecas,vao=None,atual=None,irregular=None,obs=None):
    for p in pecas:
        if p['x'] in('E','D'): p['x']=round((larg-500)/3)*(1 if p['x']=='D' else -1)   # meio do pano de vidro
    LO.append(dict(id=id,lote=lote,terreo=terreo,nome=nome,ramo=ramo,larg=larg,parede=parede,desde=desde,ideia=ideia,pecas=pecas,vao=vao,atual=atual,irregular=irregular,obs=obs))
def P(id,tec,onde,x,z,cam,fundo=0,luz=None,idade=0,defeito=None,nota=None): return dict(id=id,tec=tec,onde=onde,x=x,z=z,cam=cam,fundo=fundo,luz=luz,idade=idade,defeito=defeito,nota=nota)
def c(nome,g,cor,mat): return dict(nome=nome,g=U(*[q for q in getattr(g,'geoms',[g]) if q.geom_type in('Polygon','MultiPolygon')]),cor=cor,mat=mat)
def tubo(nome,g,cor,d=13,mat='tubo'): return dict(nome=nome,g=neon(g),cor=cor,mat=mat,d=d)
def linha(nome,P_,cor,d=13,mat='tubo'): return dict(nome=nome,g=MultiLineString([LineString(p) for p in P_]),cor=cor,mat=mat,d=d)
# ---- desenhos nossos ----
def garfo(h): 
    s=h/100; g=U(folha([(-2.2,4),(2.2,4),(3.4,-30),(4.6,-46),(0,-50),(-4.6,-46),(-3.4,-30)]),*[R(3.2,30,x,33,1.5) for x in(-9.6,-3.2,3.2,9.6)],folha([(-11.2,20),(-10,9),(-3,2),(3,2),(10,9),(11.2,20)])); return m(g,e=s)
def taca(h):
    s=h/100; return m(U(folha([(-17,48),(-20,28),(-12,8),(0,2),(12,8),(20,28),(17,48)]),R(4,44,0,-18),R(30,5,0,-42,2)),e=s)
def ramo(h):
    """ramo de lavanda, nosso: haste curva e botões aos pares"""
    s=h/200; haste=curva([(0,-100),(4,-50),(2,0),(-3,50),(-2,96)]); g=[LineString(haste).buffer(1.6)]
    for i,z in enumerate(range(8,96,11)):
        w=9.5-i*.75; x0=np.interp(z,[p[1] for p in haste],[p[0] for p in haste])
        for sg in(-1,1): g.append(m(af.rotate(C(3.6-i*.18,0,0,w*.86),-sg*34,origin=(0,0)),x0+sg*w*.62,z))
    g.append(C(3,-2,99,7)); g+=[m(af.rotate(folha([(0,0),(3,14),(0,34),(-3,14)]),a,origin=(0,0)),2,z) for a,z in((38,-60),(-40,-44),(30,-28))]; return m(U(*g),e=s)
def chave(w):
    s=w/200; g=U(anel(34,15,-64,0),R(118,13,24,0,2),R(12,26,70,-15,1),R(12,20,50,-13,1),R(8,14,34,-10,1)); return m(g,e=s)
def disco(r): return vaza(C(r),*[anel(r*q,r*.012) for q in(.9,.82,.74,.66,.58,.5)],C(r*.055)),C(r*.36).difference(C(r*.055))
def esfiha(r): 
    g=folha([(r*(1+.05*math.sin(5*a))*math.cos(a),r*(1+.05*math.sin(5*a))*math.sin(a)) for a in np.linspace(0,2*math.pi,24,endpoint=False)]); return g
def tesoura(h):
    s=h/100; a=lambda q:U(anel(13,5,q*13,-36,17),Polygon([(q*9,-22),(q*3,-20),(-q*12,48),(-q*6,46),(q*4,2)])); return m(U(a(1),a(-1),C(3.4)),e=s)
def coador(h):
    """coador de pano: argola, cabo e a manga pingando"""
    s=h/100; return m(U(R(62,7,-8,34,3),R(34,7,38,34,3),vaza(Polygon([(-34,28),(22,28),(2,-22),(-14,-22)]).buffer(2),risco([(-22,14),(9,14)],3.5),risco([(-17,2),(4,2)],3.5)),folha([(-6,-30),(0,-43),(-6,-50),(-12,-43)])),e=s)
def agulha(h): 
    s=h/100; return m(vaza(folha([(0,-50),(2.6,-10),(4.2,34),(3,46),(0,50),(-3,46),(-4.2,34),(-2.6,-10)]),C(1.3,0,38,6)),e=s)
def caju(h): 
    s=h/100; return m(U(folha([(0,28),(20,24),(26,0),(14,-20),(0,-24),(-14,-20),(-24,0),(-18,24)]),af.rotate(C(9,0,-34,13),28)),e=s)
def cacto(h): 
    s=h/100; return m(U(R(15,92,0,0,7),R(11,34,-20,8,5),R(20,10,-12,-6,4),R(11,30,20,20,5),R(20,10,12,8,4)),e=s)
def raio(n,r0,r1,e): return U(*[risco([(r0*math.cos(a),r0*math.sin(a)),(r1*math.cos(a),r1*math.sin(a))],e) for a in np.linspace(0,2*math.pi,n,endpoint=False)])
def sombra(g,dx,dy,n=14): return vaza(U(*[af.translate(g,dx*i/n,dy*i/n) for i in range(1,n+1)]),g)
def horario(l1,l2,w,cor='#efe9da',f='oswald-500'): return [c('letra',U(cabe(l1,f,34,w,0,34),cabe(l2,f,34,w,0,-20)),cor,'vinil')]

# 1 ------------------------------------------------ CANTINA TIA ZULEIKA
w=2750;h=860
loja('cantina-tia-zuleika','o2',0,'Cantina Tia Zuleika','restaurante',5600,'#b98d6a',1961,'A sobrinha manda na cozinha e a foto da tia manda na sobrinha.',[
 P('fachada',5,'parede acima da porta',0,3180,[c('chapa',R(w,h,0,0,34,'bevel'),'#4c1119','chapa'),c('filete',vaza(R(w-50,h-50,0,0,28,'bevel'),R(w-66,h-66,0,0,26,'bevel')),'#d9b46a','pintura'),
   c('cantina',T('CANTINA TIA','cinzel-600',92,0,300,esp=.22),'#ead9b0','caixa'),c('garfo',U(m(garfo(430),-1150,-10),m(taca(400),1150,-10)),'#d9b46a','pintura'),c('desde',U(T('DESDE','cinzel-600',44,-690,-300,esp=.2),T('1961','cinzel-600',44,880,-300,esp=.2)),'#d9b46a','pintura'),
   tubo('zuleika',T('Zuleika','sacramento-400',470,20,-10),'#ff5a3c',14),linha('risco',[curva([(-520,-296),(-150,-318),(300,-306),(690,-280)])],'#ffd27a',10)],60,dict(cor='#ff6a48',forca=1.0),.55,'o risco amarelo embaixo do nome pisca quando chove','Chapa de ferro esmaltada, dobrada 60 mm. Tubo a 45 mm da chapa em suporte de vidro, ponta pintada de preto entre as letras. Só "cantina tia" é letra-caixa de latão de 25 mm.'),
 P('massas',1,'por dentro do vidro','E',1950,[c('caixa',R(980,300,0,0,18),'#a9adb0','chapa'),c('acrilico',R(944,264,0,0,8),'#f3e6bf','acrilico'),c('letra',T('MASSA DO DIA','oswald-600',92,0,36),'#8c1a20','acrilico_opaco'),c('linha2',T('feita aqui, no fundo','kalam-700',40,0,-74),'#2f5a3a','acrilico_opaco')],110,dict(cor='#ffe9b8',forca=.7),.7,'acrílico amarelado no meio, um tubo mais fraco à direita'),
 P('porta',9,'porta de vidro',0,1500,[c('oval',anel(210,7,0,190,150),'#d9b46a','vinil'),c('z',T('Z','cinzel-600',150,0,190),'#d9b46a','vinil')]+[dict(q,g=af.translate(q['g'],0,-90)) for q in horario('TERÇA A DOMINGO','12H ÀS 16H · 19H À 0H',380,'#d9b46a')],0,None,.4,'canto do 0H levantado'),
 P('toldo',11,'sobre a vitrine',-1700,2640,[c('verde',U(*[U(R(2300/19,200,-1150+2300/19*(i+.5),0),C(2300/38,-1150+2300/19*(i+.5),-100)) for i in range(0,19,2)]),'#24482f','lona'),c('creme',U(*[U(R(2300/19,200,-1150+2300/19*(i+.5),0),C(2300/38,-1150+2300/19*(i+.5),-100)) for i in range(1,19,2)]),'#eee3c6','lona')],700,None,.6,'desbotado no lado do sol, com poça no canto'),
 P('giz',12,'cavalete na calçada',2250,560,[c('moldura',R(560,900,0,0,10),'#5b3a22','madeira'),c('quadro',R(490,830,0,0,4),'#23282a','chapa'),c('texto',U(T('HOJE','oswald-600',88,0,300),cabe('fusilli ao sugo','kalam-700',56,420,0,150),cabe('braciola da tia','kalam-700',56,420,0,40),cabe('polenta na tábua','kalam-700',56,420,0,-70),cabe('vinho em jarra','kalam-700',56,420,0,-180),risco([(-150,225),(150,232)],6)),'#efe9dc','giz')],40,None,.3,'metade de um prato apagada com a mão')],atual='Cantina Tia Zuleika')
# 2 ------------------------------------------------ ALFAZEMA 77
al=T('alfazema','italiana-400',250,0,0,esp=.035,peso=.013); a7=T('77','italiana-400',250,0,0,peso=.016)
loja('alfazema-77','i1619',0,'Alfazema 77','roupa',7200,'#c9c6bd',2015,'Roupa de linho para quem viaja de ônibus e chega sem amassar.',[
 P('nome',4,'parede, sem fundo',-180,3230,[c('letra',U(m(al,-190),m(a7,larga(al)/2+90)),'#b89a5e','caixa')],50,dict(cor='#ffe3b0',forca=.55,tipo='halo'),.1,None,'Latão escovado de 50 mm de fundo, solto 30 mm da parede, fita de LED quente por trás. Nada mais na fachada: o vazio faz parte.'),
 P('ramo',9,'vitrine esquerda, do chão ao alto','E',1330,[c('ramo',ramo(2150),'#8a7fb0','vinil_fosco')],0,None,.1,None,'Recorte em vinil jateado lilás, visto dos dois lados.'),
 P('porta',9,'porta de vidro',0,1350,[c('n',T('77','italiana-400',150,0,130,peso=.016),'#f4f1ea','vinil')]+[dict(q,g=m(q['g'],0,-60,.8)) for q in horario('segunda a sábado','10h às 20h',360,'#f4f1ea','jost-400')],0,None,.1)],atual='Alfazema 77')
# 3 ------------------------------------------------ HOTEL PALÁCIO NOVO
loja('hotel-palacio-novo','o2','hotel','Hotel Palácio Novo','hotel',4200,'#b98d6a',1947,'Novo em 1947. A chave ainda tem um pingente do tamanho de um sabonete.',[
 P('marquise',3,'na testa da marquise',0,3420,[c('letra',cabe('PALÁCIO NOVO','limelight-400',230,3000,0,0,esp=.08),'#c8a45a','caixa')],70,None,.8,'o segundo O caiu: ficou a sombra na tinta e dois furos','Letra de latão fundido, de pé sobre a marquise, com verdete no encontro com a parede.'),
 P('vertical',5,'bandeirola de ferro, rente à lei: topo a 4,95 m',1950,3890,[c('lamina',R(520,2100,0,0,60,'bevel'),'#5e1620','chapa'),c('borda',vaza(R(470,2050,0,0,50,'bevel'),R(446,2026,0,0,46,'bevel')),'#d9b46a','pintura')]+[tubo('l%d'%i,T(q,'nunito-300',250,0,790-i*395),'#ff3b30',15) for i,q in enumerate('HOTEL')],180,dict(cor='#ff4a3a',forca=.9),.8,'o T acende atrasado e zumbe')],atual='Hotel Palácio Novo')
# 4 ------------------------------------------------ QUITANDA DO NÉLSON
qn=T('do Nélson','lobster-400',345,430,-95); q1=T('QUITANDA','bowlby-one-sc-400',165,-60,215,esp=.03)
loja('quitanda-do-nelson','o2',2,'Quitanda do Nélson','mercado',5800,'#b98d6a',1983,'Ele escolhe o mamão por você e acerta.',[
 P('mural',8,'pintado na parede',0,3230,[c('fundo',R(3500,760,0,0,12),'#e9c43c','pintura'),c('faixa',R(3500,70,0,-345),'#2c6e3a','pintura'),c('sombra',U(sombra(qn,16,-16),sombra(q1,9,-9)),'#7a1c14','pintura'),c('nome',U(qn,q1),'#c8281e','pintura'),c('melancia',m(C(300).intersection(R(700,300,0,-150)),-1230,150,giro=-14),'#2c6e3a','pintura'),c('casca',m(C(262).intersection(R(700,300,0,-150)),-1230,150,giro=-14),'#f3ead0','pintura'),c('miolo',m(C(238).intersection(R(700,300,0,-150)),-1230,150,giro=-14),'#d6402e','pintura'),c('semente',m(U(*[m(folha([(0,20),(11,0),(0,-14),(-11,0)]),x,y,giro=-x*.25) for x,y in((-150,-50),(-75,-110),(0,-150),(80,-105),(150,-55),(-55,-40),(55,-45))]),-1230,150,giro=-14),'#2a1510','pintura')],0,None,.65,'aparece o azul da pintura antiga na quina de baixo','Esmalte sintético direto no reboco, com régua de giz ainda visível embaixo do N.'),
 P('precos',12,'papelão nas caixas',-1200,900,[c('papel',R(340,240,0,0,2),'#c79f6a','papel'),c('letra',U(T('MANGA','caveat-brush-400',78,0,48),T('DOCE MESMO','caveat-brush-400',42,0,-50)),'#1b1b1b','pintura')],3,None,.4)],atual='Quitanda Sol na Laje')
# 5 ------------------------------------------------ PAPELARIA BORRÃO
bo=folha([(-260,10),(-215,95),(-120,120),(-20,165),(90,120),(190,130),(250,40),(230,-60),(120,-105),(60,-170),(-20,-110),(-130,-135),(-190,-80)]); pb=T('Borrão','titan-one-400',310,500,-75)
loja('papelaria-borrao','p1680',0,'Papelaria Borrão','papelaria',7000,'#c9c2ae',1974,'Tem o refil da caneta que não se fabrica mais.',[
 P('luminoso',1,'fachada',0,3150,[c('caixa',R(3400,680,0,0,24),'#8f9396','chapa'),c('acrilico',R(3350,630,0,0,8),'#f1ecd2','acrilico'),c('borrao',U(m(bo,-1180,0,1.45),C(34,-760,170),C(20,-700,215),C(26,-1590,-190),C(14,-735,120)),'#1d3f8f','acrilico_opaco'),c('nome',pb,'#1d3f8f','acrilico_opaco'),c('p',T('PAPELARIA','archivo-700',86,-75,205,anc='e',esp=.3),'#c5332a','acrilico_opaco')],160,dict(cor='#fff1c4',forca=.75),.75,'mosquitos no fundo do acrílico e um tubo morto na ponta esquerda'),
 P('servicos',9,'vitrine','E',1850,[c('letra',U(*[cabe(t,'archivo-narrow-700',150,1100,0,-i*230) for i,t in enumerate(('XEROX','CARIMBO','PLASTIFICA'))]),'#f3efe2','vinil')],0,None,.6,'o segundo X descolando')],atual='Papelaria Borrão')
# 6 ------------------------------------------------ 33 ROTAÇÕES
d1,d2=disco(330)
loja('33-rotacoes','p1680',2,'33 Rotações','discos',7000,'#c9c2ae',1986,'O dono só vende o disco depois de tocar o lado B inteiro.',[
 P('letra',3,'fachada',0,3150,[c('nome',cabe('33 ROTAÇÕES','bebas-neue-400',440,3100,0,0,esp=.05,sx=1.1),'#1b1b1c','caixa')],80,None,.35,None,'PVC expandido de 80 mm pintado de preto acetinado, lateral vermelha. Quem olha de lado vê o vermelho.'),
 P('disco',6,'por dentro do vidro, girando devagar','E',1650,[c('vinil',d1,'#111113','acrilico_escuro'),c('selo',d2,'#d23a2a','pintura')]+[linha('v%d'%k,[[(r*math.cos(t),r*math.sin(t)) for t in np.linspace(a0,a1,40)]],'#ff7a2e',9,'led') for k,(r,a0,a1) in enumerate(((352,.3,2.6),(352,3.5,5.7)))],20,dict(cor='#ff7a2e',forca=.5),.1),
 P('sair',12,'papel colado na porta',0,1500,[c('papel',R(210,297),'#f2efe6','papel'),c('letra',U(cabe('COMPRO','archivo-black-400',34,170,0,80),cabe('LP CD K7','archivo-black-400',34,170,0,25),cabe('pago na hora','kalam-700',24,160,0,-40),cabe('até o que o seu pai esqueceu','kalam-700',24,180,0,-85)),'#17171a','papel')],0,None,.4,'durex amarelo em cima')],atual='33 ROTAÇÕES')
# 7 ------------------------------------------------ GALERIA ZODÍACO
est=[(-1500,40),(-1380,150),(-1260,90),(-1190,-40),(-1310,-130),(-1450,-90)]
loja('galeria-zodiaco','p1680','galeria','Galeria Zodíaco','galeria',5600,'#c9c2ae',1968,'Cada loja ficou com um signo. A 13 está sempre fechada.',[
 P('nome',3,'na marquise',120,3300,[c('letra',U(T('GALERIA','righteous-400',105,-895,205,anc='e',esp=.5),cabe('ZODÍACO','righteous-400',330,2050,130,-90,esp=.10)),'#c39a4c','caixa'),c('estrelas',U(*[m(gira(folha([(0,46),(8,8),(0,0),(-8,8)]),4),x,y,1.0 if i%2 else .7) for i,(x,y) in enumerate(est)]),'#c39a4c','caixa'),c('fios',U(*[risco([est[i],est[(i+1)%6]],5) for i in range(5)]),'#c39a4c','pintura')],45,None,.6,'parafuso à vista no A, colocado na reforma de 1996'),
 P('quadro',8,'parede da entrada: quadro de lojas',-2100,1600,[c('madeira',R(620,900,0,0,6),'#4a2d1a','madeira'),c('feltro',R(560,840),'#17382b','chapa'),c('linhas',U(T('LOJAS','oswald-600',52,0,350),*[cabe(t,'oswald-400',36,500,0,250-i*72) for i,t in enumerate(('1  ÁRIES  RELOJOEIRO','2  TOURO  COURO','4  CÂNCER  LINHAS E LÃ','5  LEÃO  PERUCAS','8  ESCORPIÃO  FACAS','9  SAGITÁRIO  DARDOS','12 PEIXES  AQUÁRIO','13'))]),'#e8dfc4','pintura')],30,None,.6,'faltam as letras das lojas que fecharam')],atual='GALERIA ZODÍACO')
# 8 ------------------------------------------------ COADOR
loja('coador','p1638',0,'coador','cafe',5400,'#e4dccb',2019,'Só faz coado. Quem pede expresso ganha um olhar.',[
 P('nome',3,'parede',-900,3080,[c('letra',T('coador','sora-600',190,0,0,sx=1.02),'#2b2a28','caixa')],20,None,.05,None,'Aço preto de 20 mm, solto 15 mm. Minúscula e fora do meio, alinhada com a porta.'),
 P('bandeira',10,'braço de ferro',2350,2950,[c('disco',C(270),'#efe7d6','chapa'),c('aro',anel(270,12),'#2b2a28','chapa'),c('icone',m(coador(330),-5,20),'#2b2a28','pintura')],30,None,.1),
 P('vidro',9,'vitrine','D',1600,[c('letra',U(T('café','sora-400',78,0,140),T('pão na chapa','sora-400',78,0,10),T('silêncio até as 9','sora-400',78,0,-120)),'#f5f1e8','vinil')],0,None,.05)],atual='coado & torto')
# 9 ------------------------------------------------ OUTRA VIDA
loja('outra-vida','p1638',2,'Outra Vida Brechó','brecho',3200,'#e4dccb',2008,'Toda peça tem etiqueta contando de quem foi. Metade é verdade.',[
 P('faixa',12,'pano esticado na parede',0,3120,[c('pano',R(2300,520,0,0),'#35605a','pano'),c('letra',U(T('OUTRA VIDA','bowlby-one-400',175,0,70),T('brechó','sriracha-400',95,0,-150)),'#f3c98b','pintura')],2,None,.45,'barra desfiada e um canto que bate no vento','Brim costurado, preso por ilhós e corda.'),
 P('neon',6,'por dentro do vidro','E',1900,[c('base',R(840,300,0,0,40),'#ffffff22','acrilico_claro'),tubo('frase',T('outra vida','sacramento-400',160,0,0),'#ff5fa8',9,'led')],12,dict(cor='#ff5fa8',forca=.6),.05)],atual='OUTRA VIDA BRECHÓ')
# 10 ----------------------------------------------- CASA DO TRINCA-FERRO
tf=arco(T('CASA DO TRINCA-FERRO','abril-fatface-400',165,0,0,esp=.03),4300,0,-4300)
loja('casa-do-trinca-ferro','o1',0,'Casa do Trinca-Ferro','instrumentos',4600,'#a8a493',1958,'Conserta cavaquinho, viola e orgulho de músico.',[
 P('placa',8,'madeira pintada na fachada',0,3200,[c('madeira',R(3100,700,0,0,60),'#43210f','madeira'),c('filete',vaza(R(3010,610,0,0,46),R(2990,590,0,0,44)),'#d8a94b','pintura'),c('sombra',sombra(af.translate(tf,0,110),8,-8),'#1d0d05','pintura'),c('nome',af.translate(tf,0,110),'#e2b659','pintura'),c('sub',U(T('CORDAS E VIOLAS','abril-fatface-400',62,-760,-200,esp=.12),T('CONSERTA-SE','abril-fatface-400',62,760,-200,esp=.12)),'#e8dcc0','pintura'),c('passaro',m(U(folha([(-90,0),(-50,34),(0,40),(44,62),(74,44),(98,34),(74,26),(56,0),(10,-34),(-40,-30),(-120,-40)]),R(5,34,0,-46),R(5,34,16,-46)),0,-150,1.7),'#e2b659','pintura')],40,None,.6,'folha de ouro gasta nas letras do meio')],atual='Casa do Trinca-Ferro')
# 11 ----------------------------------------------- ESFIHA DO BECO
loja('esfiha-do-beco','o1',2,'Esfiha do Beco','lanchonete',4400,'#a8a493',1995,'Aberta, fechada e a do dia. A do dia é a de ontem, e é a melhor.',[
 P('lona',2,'fachada',0,3150,[c('estrutura',R(3000,700),'#6d7073','chapa'),c('lona',R(2960,660),'#c23a1b','lona_luz'),c('esfiha',m(esfiha(235),-1130,0),'#f2c063','lona_luz'),c('recheio',m(U(*[C(q,-1130+x,y) for q,x,y in((60,-60,40),(74,40,20),(66,-20,-70),(48,80,-60),(44,-100,-40),(40,30,95))])),'#6b2a12','lona_luz'),c('nome',U(T('Esfiha','shrikhand-400',240,250,85),T('do Beco','shrikhand-400',165,430,-185)),'#fff3d2','lona_luz')],120,dict(cor='#ff9a5a',forca=.8),.55,'vinco no canto direito e uma lâmpada mais branca que as outras'),
 P('led',7,'por dentro do vidro','D',2250,[c('caixa',R(960,170,0,0,8),'#0c0c0d','chapa'),c('texto',cabe('SAINDO AGORA','share-tech-400',92,860,0,0),'#ff2a1a','led_ponto')],50,dict(cor='#ff2a1a',forca=.4),.3,'uma coluna de pontos queimada')],atual='Esfiha do Beco')
# 12 ----------------------------------------------- TRAPO
loja('trapo','o1',3,'Trapo','roupa',4400,'#a8a493',2017,'Camiseta básica pelo preço de um terno. Tem fila.',[
 P('nome',3,'parede',0,3100,[c('letra',T('TRAPO','archivo-black-400',430,0,0,sx=1.18,esp=.02),'#8d9294','caixa')],120,None,.3,'ferrugem escorrida embaixo do P','Galvanizado cru, 120 mm de fundo, sem pintura. É a letra mais grossa da quadra.'),
 P('vidro',9,'porta de vidro',0,1450,[c('letra',cabe('ENTRA','archivo-black-400',70,300,0,0),'#f1efe9','vinil')],0,None,.05)],atual='TRAPO NOBRE')
# 13 ----------------------------------------------- SALÃO DA NEIDE
loja('salao-da-neide','p1594',0,'Salão da Neide','salao',3900,'#b7a07c',1991,'A Neide sabe da separação antes do casal.',[
 P('toldo',11,'toldo de policarbonato',0,2900,[c('policarbonato',R(3300,420,0,0,10),'#7e3570','lona'),c('nome',U(T('Salão da Neide','oleo-script-700',205,-180,15)),'#ffe3ef','pintura'),c('tesoura',m(tesoura(300),1390,0,giro=24),'#ffe3ef','pintura')],850,None,.6,'folha seca presa na emenda'),
 P('neon',6,'por dentro do vidro','E',1900,[tubo('aberto',T('aberto','sacramento-400',190,0,0),'#ff9ad0',9,'led')],10,dict(cor='#ff9ad0',forca=.5),.1),
 P('servicos',9,'vitrine','D',1650,[c('letra',U(*[T(t,'oleo-script-400',62,0,-i*105) for i,t in enumerate(('corte','escova','unha','conselho'))]),'#fff2f7','vinil')],0,None,.5)],atual='Salão Cachos Soltos')
# 14 ----------------------------------------------- INFERNINHO DE BOLSO
fo=[curva([(0,-150),(-92,-105),(-104,0),(-58,72),(-34,20),(-6,120),(-22,215),(62,128),(108,20),(84,-100),(0,-150)],120),curva([(0,-128),(-38,-92),(-26,-26),(6,30),(40,-28),(36,-96),(0,-128)],60)]
loja('inferninho-de-bolso','p1594',2,'Inferninho de Bolso','bar',3300,'#b7a07c',1998,'Cabem 40 pessoas e nenhuma desculpa.',[
 P('porta',5,'parede preta sobre a porta',0,2980,[c('parede',R(2700,870),'#0f0c0e','pintura'),tubo('nome',T('INFERNINHO','nunito-300',290,0,190,sx=.92,esp=.02),'#ff2438',13),tubo('bolso',T('de bolso','sacramento-400',230,330,-235),'#ffb03a',11),linha('fogo',[[(x*.82-560,y*.82-225) for x,y in q] for q in fo],'#ff7a22',11)],50,dict(cor='#ff3346',forca=1.0),.45,'o segundo N morre aos poucos: metade acesa, metade leitosa'),
 P('campainha',9,'porta de ferro',0,1450,[c('letra',cabe('TOQUE DUAS VEZES','oswald-500',30,260),'#e9e2d4','vinil')],0,None,.5)],atual='INFERNINHO DE BOLSO')
# 15 ----------------------------------------------- RESTAURANTE VIRADO
loja('restaurante-virado','i1619',2,'Restaurante Virado','restaurante',8000,'#c9c6bd',2003,'Segunda é virado, quarta é feijoada, sexta é o que sobrou de coragem.',[
 P('nome',4,'fachada, frente acesa',-300,3230,[c('nome',T('virado','fraunces-900',470,0,60),'#e8b23a','caixa_acesa'),c('sub',T('COMIDA DE SÃO PAULO','jost-600',84,0,-330,esp=.16),'#3b2c1c','caixa')],80,dict(cor='#ffc860',forca=.7),.3,'o segundo i do letreiro sem pingo'.replace('segundo i','i')),
 P('semana',9,'vitrine: a semana inteira','E',1650,[c('letra',U(*[cabe(t,'jost-500',64,1200,0,-i*122) for i,t in enumerate(('SEG  VIRADO À PAULISTA','TER  DOBRADINHA','QUA  FEIJOADA','QUI  MACARRÃO E FRANGO','SEX  PEIXE'))]),'#f3efe4','vinil')],0,None,.3)],atual='Arroz de Terça')
# 16 ----------------------------------------------- SANTA AGULHA
loja('santa-agulha','i1603',0,'Santa Agulha','tatuagem',4700,'#9c4a3c',2006,'Dói, mas fica bonito. Serve para tudo.',[
 P('mural',8,'parede preta, dourado à mão',0,3080,[c('fundo',R(2650,560),'#121113','pintura'),c('nome',U(T('SANTA','cinzel-700',158,-660,-10,esp=.05),T('AGULHA','cinzel-700',158,690,-10,esp=.05)),'#d6b05c','pintura'),c('agulha',m(agulha(500),0,-5),'#d6b05c','pintura'),c('raios',af.translate(vaza(raio(28,86,128,5),R(30,600),R(400,120,0,-120)),0,150),'#d6b05c','pintura')],0,None,.35),
 P('neon',5,'por dentro do vidro','E',1600,[linha('agulha',[[(0,-420),(0,330)],curva([(0,330),(-26,390),(0,450),(26,390),(0,330)]),curva([(0,390),(140,350),(210,180),(90,40),(-120,-40),(-190,-190),(-60,-300),(90,-330)])],'#ff3040',11)],40,dict(cor='#ff3040',forca=.6),.2)],atual='AGULHA SANTA TATTOO')
# 17 ----------------------------------------------- CHAVEIRO GIRA-MUNDO
loja('chaveiro-gira-mundo','i1603',2,'Chaveiro Gira-Mundo','chaveiro',1900,'#9c4a3c',1979,'Abre carro, cofre e portão. Não pergunta de quem é.',[
 P('placa',8,'chapa pintada',0,2850,[c('chapa',R(1750,560,0,0,10),'#f2c91c','chapa'),c('faixa',R(1750,120,0,-220),'#1a1a1a','pintura'),c('nome',U(cabe('GIRA-MUNDO','anton-400',220,1600,0,85,esp=.02)),'#1a1a1a','pintura'),c('sub',cabe('CHAVES · CARIMBOS · 24 HORAS','anton-400',62,1600,0,-220,esp=.06),'#f2c91c','pintura')],25,None,.6,'telefone antigo coberto de tinta'),
 P('chave',10,'chave de chapa que gira no vento',1000,3300,[c('chave',m(chave(820),0,0,giro=90),'#c6271d','chapa')],8,None,.6,'o eixo range')],atual='CHAVEIRO GIRA-MUNDO',irregular='placa e bandeirola juntas: passa de um anúncio')
# 18 ----------------------------------------------- CHAVES PIRATININGA
loja('chaves-piratininga','i1593',2,'Chaves Piratininga','chaveiro',1900,'#cdbb94',1966,'Pai, filho e um torno mais velho que os dois.',[
 P('esmalte',8,'chapa esmaltada',0,2800,[c('chapa',R(1500,440,0,0,30),'#1d3f63','chapa'),c('borda',vaza(R(1460,400,0,0,24),R(1444,384,0,0,22)),'#f1ead6','pintura'),c('nome',U(cabe('PIRATININGA','league-gothic-400',170,1300,0,-60,esp=.08),T('CHAVES','league-gothic-400',90,0,120,esp=.3)),'#f1ead6','pintura')],4,None,.7,'lasca no esmalte em volta dos parafusos, com ferrugem')],atual='CHAVEIRO GIRA-MUNDO',obs='O sorteio repetia o Gira-Mundo em duas casas vizinhas; esta ganha marca própria.')
# 19 ----------------------------------------------- BAR DO TIO NÉRCIO
loja('bar-do-tio-nercio','i1593',0,'Bar do Tio Nércio','boteco',4600,'#cdbb94',1972,'Fecha quando o último resolve a vida.',[
 P('luminoso',1,'fachada, dado pela cervejaria',0,3080,[c('caixa',R(2350,600,0,0,30),'#9a9da0','chapa'),c('acrilico',R(2310,560,0,0,16),'#b3221d','acrilico'),c('lado',m(R(620,560,0,0,16),845,0),'#f0d9a0','acrilico'),c('nome',U(T('Tio Nércio','lobster-400',205,-300,-50),T('BAR DO','oswald-600',72,-720,175,esp=.1)),'#fff1cf','acrilico_opaco'),c('cerveja',m(cabe('Cambuci','galada-400',120,500,0,0),845,20),'#7a1a14','acrilico_opaco'),c('fruta',m(U(folha([(0,62),(60,34),(96,6),(0,14),(-96,6),(-60,34)]),folha([(-98,-6),(0,2),(98,-6),(60,-40),(0,-56),(-60,-40)]),R(9,26,0,72,3)),845,-150),'#5d7a2c','acrilico_opaco')],170,dict(cor='#ff7a5a',forca=.75),.7,'trinca no canto remendada com fita',None),
 P('espelho',9,'azulejo ao lado do balcão',-1500,1700,[c('letra',U(T('FIADO','oswald-700',70,0,60),cabe('só para maior de 90 com os pais','kalam-700',34,520,0,-40)),'#1d3f63','vinil')],0,None,.5)],atual='Bar do Tio Nércio')
# 20 ----------------------------------------------- LIVRARIA COLOFÃO
loja('livraria-colofao','i1585',0,'Livraria Colofão','livraria',5100,'#7fa6a0',1988,'Abre o livro pela última página, onde está escrito quem fez.',[
 P('nome',3,'parede',0,3090,[c('nome',cabe('Colofão','dm-serif-display-400',330,1550,0,40),'#cfd3d5','caixa'),c('sub',T('LIVRARIA','jost-600',80,0,-225,esp=.5),'#22292a','caixa')],35,None,.25,None,'Inox escovado de 35 mm.'),
 P('vidro',9,'rodapé da vitrine, como um colofão','E',620,[c('texto',U(cabe('esta vitrine foi composta em papel, poeira','old-standard-tt-400',40,1300,0,60),cabe('e café, e terminada numa terça de chuva','old-standard-tt-400',40,1300,0,-10),T('SÃO PAULO','old-standard-tt-400',30,0,-80,esp=.2)),'#f2eee2','vinil')],0,None,.2)],atual='Livraria Orelha de Livro')
# 21 ----------------------------------------------- ESTACIONAMENTO
loja('estacionamento-1577','i1577','estacionamento','Estacionamento','estacionamento',5200,'#d2cdbf',1994,'Sem nome. Todo mundo chama pelo nome do manobrista.',[
 P('placa',8,'chapa sobre o portão',0,3500,[c('chapa',R(4100,720,0,0,8),'#f0be16','chapa'),c('e',m(R(560,560,0,0,40),-1690,0),'#16181b','pintura'),c('ee',T('E','archivo-black-400',380,-1690,0),'#f0be16','pintura'),c('nome',cabe('ESTACIONAMENTO','archivo-black-400',260,3150,330,85),'#16181b','pintura'),c('sub',T('HORA · DIÁRIA · MENSALISTA','archivo-700',86,330,-185,esp=.06),'#16181b','pintura')],40,None,.55,'amassado de caminhão no canto de baixo'),
 P('led',7,'mureta da entrada',2300,1650,[c('caixa',R(520,170,0,0,8),'#0c0c0d','chapa'),c('texto',T('VAGA','share-tech-400',100),'#27e04a','led_ponto')],60,dict(cor='#27e04a',forca=.35),.3,'mostra VAGA mesmo lotado')],atual='ESTACIONAMENTO')
# 22 ----------------------------------------------- SALÃO IDEAL
ar=arco(T('SALÃO IDEAL','limelight-400',150,0,0,esp=.05),1150,0,-1060)
loja('salao-ideal','i1563',0,'Salão Ideal','barbearia',5400,'#d9c9a3',1964,'Cabelo, barba e o resultado do jogo, nessa ordem.',[
 P('vidro',9,'dourado por trás do vidro, na vitrine','E',1750,[c('nome',ar,'#d8b25e','vinil'),c('borda',sombra(ar,7,-7),'#1a1512','vinil'),c('sub',T('BARBEIROS','limelight-400',58,0,-135,esp=.3),'#d8b25e','vinil'),c('navalha',m(U(folha([(-120,8),(100,16),(118,-4),(-120,-16)]),af.rotate(R(150,18,-190,0,8),-28,origin=(-120,0))),40,-240,1.1),'#d8b25e','vinil')],0,None,.6,'raspado na altura da mão'),
 P('placa',3,'parede',0,3180,[c('nome',cabe('SALÃO IDEAL','limelight-400',230,1900,0,0,esp=.08),'#7a1f1f','caixa')],40,None,.7,'a letra D é de outro material, mais nova'),
 P('poste',1,'cilindro giratório ao lado da porta',2590,1950,[c('tampa',U(R(190,60,0,385,20),R(190,60,0,-385,20)),'#b9bcc0','chapa'),c('vidro',R(150,710),'#f6f3ea','acrilico'),c('faixa1',U(*[Polygon([(-75,y),(75,y+110),(75,y+165),(-75,y+55)]).intersection(R(150,710)) for y in range(-520,400,220)]),'#c32a22','acrilico_opaco'),c('faixa2',U(*[Polygon([(-75,y+110),(75,y+220),(75,y+275),(-75,y+165)]).intersection(R(150,710)) for y in range(-520,400,220)]),'#1f3f7a','acrilico_opaco')],150,dict(cor='#fff5e0',forca=.4),.5)],atual='Navalha & Prosa')
# 23 ----------------------------------------------- BAR QUIXADÁ
qx=arco(T('QUIXADÁ','patua-one-400',350,0,0,esp=.04),5200,40,-5130)
loja('bar-quixada','i1559',0,'Bar Quixadá','boteco',6400,'#3f5f57',1987,'Baião de dois às quartas. Saudade todo dia.',[
 P('mural',8,'pintura da esquina',0,3200,[c('fundo',R(3000,780,0,0,8),'#e3a21a','pintura'),c('serra',Polygon([(-1500,-390),(-1500,-250),(-1180,-60),(-1010,-210),(-820,-120),(-640,-290),(-200,-330),(500,-320),(760,-230),(930,-300),(1120,-110),(1260,-190),(1500,-260),(1500,-390)]),'#a8461c','pintura'),c('sol',C(120,1310,215),'#d8391c','pintura'),c('cacto',U(m(cacto(330),-1290,60),m(cacto(200),1010,-150)),'#244a34','pintura'),c('sombra',sombra(af.translate(qx,0,-10),14,-14),'#5a1a0c','pintura'),c('nome',af.translate(qx,0,-10),'#fff4d8','pintura'),c('bar',T('BAR','patua-one-400',105,-840,300,esp=.1),'#5a1a0c','pintura')],0,None,.6,'o reboco soltou uma lasca no meio da serra'),
 P('porta',8,'porta de aço, só com o bar fechado',0,1300,[c('aco',R(2600,2300),'#8b8f90','chapa'),c('nome',arco(T('VOLTO JÁ','patua-one-400',330,0,0),2600,0,-2500),'#e3a21a','pintura'),c('sub',T('desde ontem','sriracha-400',150,0,-330),'#fff4d8','pintura')],2,None,.7)],atual='Bar Pé de Pano',irregular='mural passa de 1,5 m² num lote de 7,5 m')
