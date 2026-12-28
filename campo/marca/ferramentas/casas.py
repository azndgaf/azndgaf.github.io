"""Painéis da rua de casas: número, placa, faixa, caixa de correio, adesivo e aviso. Desenho em mm; quatro atlas de 2.048 px e casas.json.
Cada peça sabe de que casa é (ids de campo/cidade/dados/rua-casas-fase2.json). python3 casas.py"""
import os,math,json,numpy as np,cv2,cairocffi as cairo
from PIL import Image
from cartazes import C,hx,letra,mede,AQUI,LG,OS,BC,JO
OUT=AQUI+'/../casas'; TEL='1155-0142'      # telefone fixo brasileiro não começa com 1: o número não existe
KA,AR,BA,CI,LO_,PF='kalam-700-normal','archivo-800-normal','barlow-600-normal','cinzel-700-normal','lobster-400-normal','playfair-display-800-normal'
IT=[]
def item(id,casa,atlas,w,h,mat,f,onde,z=1.6,esp=2,idade=.4,rel=None,nota=None,luz=None): IT.append(dict(id=id,casa=casa,atlas=atlas,w=w,h=h,mat=mat,f=f,onde=onde,z=z,esp=esp,idade=idade,rel=rel,nota=nota,luz=luz))
def rr(c,x,y,w,h,r):
    c.new_sub_path(); c.arc(x+w-r,y+r,r,-math.pi/2,0); c.arc(x+w-r,y+h-r,r,0,math.pi/2); c.arc(x+r,y+h-r,r,math.pi/2,math.pi); c.arc(x+r,y+r,r,math.pi,1.5*math.pi); c.close_path()
def chapa(c,w,h,k,r=6,filete=None,m=7,e=2.4):
    rr(c,0,0,w,h,r); c.cor(k); c.fill()
    if filete: rr(c,m,m,w-2*m,h-2*m,max(1,r-m*.5)); c.cor(filete); c.set_line_width(e); c.stroke()
def furos(c,P,r=2.6,k='#2a2623'):
    for x,y in P: c.bola(x,y,r*1.7,'#8d8a83'); c.bola(x,y,r,k); c.ret(x-r*.9,y-.4,r*1.8,.8,'#c9c5bb')
def m(c,x,y): c.save(); c.translate(x,y)
def pincel(c,t,f,h,x,y,k,sem,anc='m',larg=None,esp=0,treme=.018):
    """letra pintada à mão: cada uma com o seu tamanho e o seu prumo"""
    r=np.random.RandomState(sem); tot=mede(t,f,h,esp); 
    if larg and tot>larg: h*=larg/tot; tot=mede(t,f,h,esp)
    x-={'m':tot/2,'e':0,'d':tot}[anc]; p=0
    for i,q in enumerate(t):
        lx=mede(t[:i]+q,f,h,esp)-mede(q,f,h,0) if q!=' ' else 0
        if q!=' ': c.save(); c.translate(x+lx+mede(q,f,h)/2,y+r.normal(0,h*treme)); c.rotate(r.normal(0,treme*1.3)); c.scale(1+r.normal(0,treme),1+r.normal(0,treme*1.4)); c.cor(k); letra(c,q,f,h,0,0,'m',0,True); c.restore()
def cao(c,x,y,h,k):
    s=h/100; m(c,x,y); c.scale(s,s); c.forma([(6,-50),(12,-40),(22,-38),(40,-30),(41,-22),(28,-17),(20,-13),(20,4),(26,24),(27,44),(38,46),(38,51),(14,51),(12,30),(6,22),(4,44),(12,46),(12,51),(-26,51),(-34,40),(-32,18),(-20,0),(-10,-14),(-6,-30)],k); c.forma([(-28,48),(-46,42),(-56,24),(-50,22),(-40,34),(-26,40)],k); c.restore()
def coruja(c,x,y,h,k,k2):
    s=h/100; m(c,x,y); c.scale(s,s); c.forma([(-30,-48),(-14,-38),(14,-38),(30,-48),(34,-10),(28,34),(0,50),(-28,34),(-34,-10)],k); [c.bola(q*14,-14,12,k2) for q in(-1,1)]; [c.bola(q*14,-14,5,k) for q in(-1,1)]; c.pol([(-5,-2),(5,-2),(0,9)],k2)
    for j in range(3):
        for i in range(-2+j,3-j): c.new_path(); c.arc(i*10,18+j*9,5,0,math.pi); c.cor(k2); c.set_line_width(1.8); c.stroke()
    c.restore()
# ---------------------------------------------------------------- números: um jeito por casa e por década
N='numeros'
def esm(t,base,tinta,w=230,h=130,f=BA,filete=True):
    def g(c): chapa(c,w,h,base,16,tinta if filete else None); c.txt(t,f,66,w/2,h/2+33,tinta,larg=w-46,esp=.04); furos(c,[(14,h/2),(w-14,h/2)])
    return g
item('n-d22','d22',N,230,130,'esmalte',esm('1223','#f1ecdc','#20407a'),'muro, ao lado do portão',1.75,5,.65,nota='Ferro esmaltado abaulado 5 mm.')
def azulejo(t,w=440,h=150):
    def g(c):
        n=len(t); c.ret(0,0,w,h,'#d9d2c0')
        for i,q in enumerate(t):
            x=i*w/n+1; L=w/n-2; c.ret(x,1,L,h-2,'#f2efe4'); c.ret(x,7,L,3,'#2c5aa0'); c.ret(x,h-10,L,3,'#2c5aa0')
            for k in range(4): X=x+L*(k+.5)/4; c.pol([(X,14),(X+8,20),(X,26),(X-8,20)],'#e0a72e'); c.pol([(X,h-26),(X+8,h-20),(X,h-14),(X-8,h-20)],'#e0a72e'); c.bola(X,20,2,'#2c5aa0'); c.bola(X,h-20,2,'#2c5aa0')
            pincel(c,q,PF,66,x+L/2,h/2+33,'#2c5aa0',i+3,treme=.03)
        c.ret(0,0,4,h,'#2c5aa0'); c.ret(w-4,0,4,h,'#2c5aa0')
    return g
item('n-d23','d23',N,440,150,'azulejo',azulejo('1231'),'parede, ao lado da porta',1.8,8,.45,nota='Quatro azulejos de 110 mm, borda pintada à mão.')
def solto(t,f,h,k,esp=.10,extra=None):
    w=round(mede(t,f,h,esp)+12); 
    def g(c): c.txt(t,f,h,w/2,h+6,k,esp=esp); extra and extra(c,w)
    return w,round(h+12),g
def poe(id,casa,mat,t,f,h,k,onde,z,esp,idade,nota,e=.10,extra=None,dh=0,at=N): w,hh,g=solto(t,f,h,k,e,extra); item(id,casa,at,w,hh+dh,mat,g,onde,z,esp,idade,nota=nota)
poe('n-d24','d24','inox','1237',JO,130,'#b9bdc0','parede do jardim',1.5,12,.1,'Inox escovado de 12 mm, em pinos, solto 8 mm.',.16)
def vert(c):
    for i,q in enumerate('1243'): c.txt(q,'league-gothic-400-normal',150,45,162+i*172,'#1b1a19')
item('n-d25','d25',N,90,700,'ferro',vert,'ripado do portão, em pé',1.55,6,.08,nota='Ferro preto de 6 mm, um número embaixo do outro.')
item('n-d26','d26',N,230,130,'esmalte',esm('1251','#1d3a6b','#f2efe4'),'muro, no canto da infiltração',1.7,5,.75,nota='A de sempre, azul. Lascada no furo.')
def refl(c):
    for i,q in enumerate('1259'): c.ret(i*62,0,58,90,'#17181b'); c.txt(q,AR,60,i*62+29,75+(2 if i==2 else 0),'#eef0ea')
item('n-d27','d27',N,246,90,'adesivo',refl,'chapa da grade',1.6,.2,.4,nota='Quatro adesivos de loja de ferragem, colados sem régua.')
def tabua(c):
    chapa(c,300,140,'#a9763f',4); [c.ret(0,18+i*23,300,.8,'#7d5128') for i in range(6)]; pincel(c,'1263',LO_,78,150,104,'#f6efda',9,treme=.03); furos(c,[(14,70),(286,70)],2.2)
item('n-d28','d28',N,300,140,'madeira',tabua,'grade, amarrada com arame',1.6,14,.55,nota='Pinus de 14 mm, tinta de tecido.')
poe('n-d29','d29','latao','1267',CI,110,'#b8924a','muro',1.7,8,.55,'Latão fundido, um parafuso por número.',.12)
def granito(c): chapa(c,420,180,'#3b3d3e',3); r=np.random.RandomState(4); [c.bola(r.uniform(2,418),r.uniform(2,178),r.uniform(.5,1.7),('#6b6d6c','#1d1e1f','#8f8d86')[r.randint(3)],.8) for _ in range(1500)]; c.txt('1273',CI,92,210,136,'#d0a957',esp=.08)
item('n-d30','d30',N,420,180,'pedra',granito,'coluna do portão',1.75,20,.15,rel=lambda c:c.txt('1273',CI,92,210,136,'#000000',esp=.08),nota='Granito cinza de 20 mm, letra cavada 2 mm e dourada.')
def batido(c):
    c.txt('1283','berkshire-swash-400-normal',120,230,150,'#1d1c1b',esp=.06); c.set_line_width(5.5); c.cor('#1d1c1b'); c.set_line_cap(1)
    for q in(-1,1):
        x0=230+q*20; c.new_path(); c.move_to(x0,186); c.curve_to(x0+q*60,200,x0+q*100,198,230+q*176,189); c.stroke(); c.new_path(); [(c.line_to if i else c.move_to)(230+q*(176+(27-i*.5)*math.cos(math.pi/2-i*.27)),162+(27-i*.5)*math.sin(math.pi/2-i*.27)) for i in range(42)]; c.stroke()
    c.ret(30,20,400,7,'#1d1c1b')
item('n-d31','d31',N,460,216,'ferro',batido,'mureta, sob o sol do portão',1.35,9,.5,nota='Ferro batido de 9 mm, solda à vista, demão nova por cima da velha.')
def molde(c): c.txt('1291','black-ops-one-400-normal',250,430,305,'#22262a',esp=.05,larg=790)
item('n-d32','d32','placas',860,360,'spray',molde,'muro branco, pintado com molde',1.3,0,.25,nota='Spray com molde vazado: borda fofa e um escorrido no 9.')
def fantasma(c):
    for i,(q,k,a) in enumerate((('1','#4f463b',1),('2','#4f463b',1),('3','#000000',0),('2','#4f463b',1))):
        if a: pincel(c,q,BA,130,60+i*96,160,k,i+1,treme=.02)
        else: c.save(); c.txt(q,BA,130,60+i*96,160,'#d6cdb9'); c.restore(); furos(c,[(60+i*96,44),(60+i*96,150)],2.4)
item('n-e13','e13',N,410,185,'ferro',fantasma,'muro',1.6,5,.95,nota='O 3 caiu: ficou a parede mais clara no formato dele e os dois furos.')
def az1(c):
    c.ret(0,0,200,200,'#f3efe3'); c.set_line_width(5); c.cor('#3b7a57'); rr(c,9,9,182,182,14); c.stroke(); pincel(c,'1246',PF,54,100,116,'#3b7a57',2,treme=.02,larg=160)
    for q in(0,1): c.save(); c.translate(100,38 if not q else 162); [(c.save(),c.rotate(a),c.forma([(0,0),(7,-9),(0,-19),(-7,-9)],'#c8503a'),c.restore()) for a in(-1.1,-.4,.4,1.1)]; c.bola(0,0,4,'#e0a72e'); c.restore()
item('n-e14','e14',N,200,200,'azulejo',az1,'mureta, ao lado do portão',1.2,8,.4,nota='Azulejo único de 200 mm, trazido de viagem.')
def caixal(c): chapa(c,360,140,'#17181a',4); c.txt('1258','outfit-600-normal',72,180,106,'#fff7e6',esp=.10)
item('n-e15','e15',N,360,140,'plastico',caixal,'muro, embutido',1.7,40,.05,luz=dict(cor='#fff1d4',forca=.6),nota='Caixa preta com o número em acrílico leitoso, acende sozinha às 18h.')
poe('n-e16','e16','ferro','1270','archivo-700-normal',190,'#f4f2ec','muro de concreto, rente ao topo',1.75,15,.25,'Chapa branca de 15 mm, grande e baixa, como nas casas de 1959.',.02)
def prancha(c):
    c.suave([(0,65),(60,18),(220,4),(420,20),(520,65),(420,110),(220,126),(60,112)]); c.cor('#efe3c6'); c.fill(); c.suave([(24,65),(80,28),(220,15),(410,29),(492,65),(410,101),(220,115),(80,102)]); c.cor('#d4552f'); c.set_line_width(3); c.stroke(); c.ret(24,63.6,468,2.8,'#7b4b2a'); c.txt('1280','fugaz-one-400-normal',56,260,93,'#1f6f86',esp=.06)
item('n-e17','e17',N,524,130,'madeira',prancha,'grade, com fita de aço',1.8,20,.3,nota='Miniatura de prancha, resina por cima.')
def pauta(c):
    chapa(c,380,170,'#e8b94a',10,'#2f6b57'); c.cor('#2f6b57'); c.set_line_width(1.6)
    for i in range(5): c.move_to(26,45+i*20); c.line_to(354,45+i*20)
    c.stroke(); [c.txt(q,AR,46,92+i*68,128-(0,18,-4,12)[i],'#2f6b57') for i,q in enumerate('1286')]
item('n-e18','e18',N,380,170,'chapa',pauta,'muro amarelo',1.7,3,.35,nota='Os números sobem e descem na pauta.')
def tres(c):
    for i,q in enumerate('ABC'): m(c,i*150,0); chapa(c,140,90,('#f2efe4','#f2efe4','#dfe7ea')[i],8,'#7a1f2b'); c.txt('1290',BA,30,52,58,'#7a1f2b'); c.txt(q,BA,44,110,65,'#7a1f2b'); furos(c,[(70,8),(70,82)],1.8); c.restore()
item('n-e19','e19',N,440,90,'esmalte',tres,'corredor, em cima das três caixas',1.75,4,.5,nota='A do C é de outra loja: branco mais azulado.')
# ---------------------------------------------------------------- caixas de correio
A='avisos'
def cx1(c):
    chapa(c,260,190,'#b9bdbf',4); c.ret(24,36,212,26,'#1b1c1d'); c.ret(20,26,220,13,'#cfd3d4'); c.txt('CARTAS',BA,18,130,104,'#3a3d40',esp=.3); c.bola(130,152,9,'#8a8d8f'); c.ret(128.6,146,2.8,12,'#17181a'); c.set_line_width(1); c.cor('#7f8385'); c.move_to(6,120); c.line_to(254,120); c.stroke()
item('correio-aluminio',['d26','d27','e14'],A,260,190,'aluminio',cx1,'grade ou muro, frente da caixa',1.25,90,.4,nota='Caixa de loja: 260 x 190 x 90 mm. A portinha abre embaixo da linha.')
def cx2(c):
    chapa(c,240,300,'#1f4f86',10); c.new_path(); c.arc(120,70,86,math.pi,0); c.cor('#1a4271'); c.set_line_width(5); c.stroke(); c.ret(36,92,168,20,'#0c1a2b'); c.ret(32,82,176,12,'#2a62a3'); c.pol([(70,140),(170,140),(170,205),(70,205)],'#f0ead6'); c.cor('#1f4f86'); c.set_line_width(3.4); c.move_to(72,142); c.line_to(120,178); c.line_to(168,142); c.stroke(); c.txt('CORREIO',BA,20,120,250,'#f0ead6',esp=.14); c.bola(120,275,7,'#b9a25c')
item('correio-antiga',['d23','d31'],A,240,300,'esmalte',cx2,'mureta, frente da caixa',1.1,120,.7,nota='Ferro esmaltado dos anos 40, 240 x 300 x 120 mm. Envelope, não a marca dos Correios.')
def cx3(c):
    chapa(c,300,80,'#b08b45',5); rr(c,30,24,240,32,3); c.cor('#1a1511'); c.fill(); c.ret(30,24,240,16,'#c49e55'); c.txt('CARTAS',CI,9.5,150,36,'#5a4218',esp=.35); furos(c,[(14,40),(286,40)],2.4)
item('correio-fenda',['d22','d29','e16'],A,300,80,'latao',cx3,'embutida no muro ou na porta',1.0,4,.6,nota='Só a frente: a carta cai do lado de dentro. A tampa abre para dentro.')
def cx4(c):
    c.pol([(0,96),(140,0),(280,96)],'#8c3f2a'); [c.ret(20+i*1,96+i*0,240,184,'#dcc79a') for i in(0,)]; [c.ret(20,96+i*30.6,240,1.2,'#a98d57') for i in range(1,6)]; c.ret(66,130,148,18,'#2a1d12'); c.ret(62,122,156,9,'#8c3f2a'); c.bola(140,62,17,'#2a1d12'); pincel(c,'cartinhas',KA,26,140,205,'#8c3f2a',4); pincel(c,'e contas',KA,17,140,240,'#8c3f2a',5)
item('correio-casinha',['d28','e18'],A,280,280,'madeira',cx4,'grade, frente da casinha',1.3,140,.5,nota='Feita na garagem: 280 x 280 x 140 mm. Passarinho já tentou morar.')
def cx5(c):
    for i,(q,n) in enumerate((('A','Sr. Osmar'),('B','Bia e Léo'),('C',''))):
        m(c,i*170,0); chapa(c,160,220,('#c9ccc9','#c9ccc9','#9fb0a4')[i],3); c.ret(18,34,124,18,'#1b1c1d'); c.txt(q,BA,34,26,104,'#3a3d40','e'); c.ret(18,122,124,30,'#f3f0e4'); n and pincel(c,n,KA,15,80,142,'#1f3b8a',i+7,larg=112); not n and c.ret(18,122,124,30,'#e3dcc4'); c.bola(80,190,7,'#7c7f80'); c.restore()
item('correio-tres','e19',A,500,220,'aluminio',cx5,'corredor, três frentes de caixa',1.35,100,.5,nota='Três caixas de 160 x 220 x 100 mm. A do C está sem nome e cheia de folheto.')
# ---------------------------------------------------------------- avisos e adesivos de portão
def av(id,casa,w,h,mat,f,onde,z=1.5,esp=.2,idade=.4,nota=None): item(id,casa,A,w,h,mat,f,onde,z,esp,idade,nota=nota)
def a1(c): chapa(c,300,200,'#f3efe2',10,'#b3221d'); cao(c,72,104,110,'#1b1a19'); c.txt('CUIDADO',AR,34,196,72,'#b3221d',larg=160); c.txt('COM O CÃO',AR,24,196,112,'#1b1a19',larg=160); pincel(c,'(é carinhoso)',KA,16,196,154,'#1f3b8a',5); furos(c,[(12,12),(288,12),(12,188),(288,188)],2)
av('cao-1','d22',300,200,'esmalte',a1,'chapa do portão',1.45,2,.6,'O recado à caneta é de quem cansou de explicar.')
def a2(c): chapa(c,260,180,'#f2c21a',6,'#17181a'); cao(c,66,92,96,'#17181a'); c.txt('CÃO',LG,58,176,82,'#17181a'); c.txt('DE GUARDA',BA,20,176,116,'#17181a',esp=.05,larg=130); c.txt('não ponha a mão na grade',BC,11,176,140,'#17181a',larg=136); furos(c,[(12,90),(248,90)],2)
av('cao-2','e15',260,180,'plastico',a2,'portão de chapa',1.5,2,.15)
def a3(c): chapa(c,400,260,'#f4f3ee',8,'#b3221d',10,5); c.txt('NÃO',LG,58,200,90,'#b3221d',esp=.04); c.txt('ESTACIONE',LG,62,200,160,'#b3221d',esp=.02,larg=340); c.ret(40,176,320,3,'#1b1a19'); c.txt('GARAGEM',BA,32,200,222,'#1b1a19',esp=.3,larg=320); furos(c,[(14,14),(386,14),(14,246),(386,246)],2.4)
av('garagem-1',['d26','e14','e17'],400,260,'chapa',a3,'portão da garagem',1.7,1.5,.5,'Sem o sinal de trânsito oficial: só o texto.')
def a4(c): c.ret(0,0,520,330,'#5c6f5e',0); pincel(c,'GUIA',AR,74,260,88,'#f3efe2',2,larg=470); pincel(c,'REBAIXADA',AR,74,260,186,'#f3efe2',3,larg=490); pincel(c,'dia e noite',KA,48,260,280,'#f3efe2',4)
av('garagem-2','e18',520,330,'tinta',a4,'pintado direto na chapa do portão',1.4,0,.55,'Sem fundo: é só tinta, com o relevo da chapa por baixo.')
def a5(c): chapa(c,280,190,'#f6d21f',6); c.new_path(); c.arc(70,95,40,0,7); c.cor('#17181a'); c.fill(); c.new_path(); c.arc(70,88,22,.25,math.pi-.25); c.cor('#f6d21f'); c.set_line_width(5); c.stroke(); c.bola(56,82,4.6,'#f6d21f'); c.bola(84,82,4.6,'#f6d21f'); c.txt('SORRIA',AR,28,192,74,'#17181a',larg=138); c.txt('este portão',BA,17,192,108,'#17181a'); c.txt('tem câmera',BA,17,192,132,'#17181a')
av('camera',['d25','d30'],280,190,'adesivo',a5,'embaixo da câmera',1.9,.2,.3)
def a6(c): chapa(c,300,220,'#15324a',10); coruja(c,66,110,130,'#f2b233','#15324a'); c.txt('CORUJA',LG,58,196,92,'#f2b233',esp=.04,larg=170); c.txt('VIGILÂNCIA',BA,20,196,122,'#f3efe2',esp=.14,larg=170); c.txt('ronda a noite toda',BC,13,196,152,'#f3efe2',larg=170); c.txt(TEL,BC,15,196,180,'#f2b233',esp=.1); furos(c,[(12,12),(288,12),(12,208),(288,208)],2)
av('vigilancia',['e15','d30'],300,220,'plastico',a6,'muro, ao lado do portão',2.0,2,.2,'Empresa inventada. O telefone não existe: fixo não começa com 1.')
def a7(c): chapa(c,200,200,'#f6d21f',6,'#17181a'); c.pol([(112,28),(66,108),(98,108),(82,168),(138,84),(104,84),(126,28)],'#17181a'); c.txt('CERCA ELÉTRICA',BA,14,100,188,'#17181a',larg=170)
av('cerca','d22',200,200,'plastico',a7,'fio de cima do muro',2.15,2,.5)
def a8(c): c.ret(0,0,190,130,'#f4f1e6'); pincel(c,'campainha',KA,25,95,42,'#1b1a19',2); pincel(c,'não funciona',KA,25,95,72,'#1b1a19',3); pincel(c,'BATA PALMA',AR,19,95,110,'#b3221d',4)
av('palma','d29',190,130,'papel',a8,'em cima da campainha',1.45,.2,.55,'Papel com durex largo; a caneta escorreu na chuva.')
def a9(c): chapa(c,260,110,'#f4f1e6',4,'#2f6b57'); c.txt('SEM PROPAGANDA',BA,20,130,50,'#2f6b57',esp=.04,larg=226); c.txt('a caixa é pequena',KA,17,130,84,'#2f6b57')
av('propaganda',['d24','d31'],260,110,'adesivo',a9,'tampa da caixa de correio',1.3,.2,.35)
def a10(c): chapa(c,360,280,'#e9d9b4',4); pincel(c,'COSTUREIRA',AR,42,180,74,'#7b2f55',1,larg=320); [pincel(c,t,KA,28,180,126+i*38,'#2b2622',i+4) for i,t in enumerate(('barra, zíper, ajuste','roupa de festa'))]; pincel(c,'fale com a Neusa',KA,32,180,232,'#7b2f55',8); furos(c,[(14,14),(346,14)],2)
av('costureira','d28',360,280,'madeira',a10,'grade',1.6,8,.5,'Compensado de 8 mm, pincel e caneta.')
def a11(c): c.ret(0,0,297,420,'#f6eccb'); c.txt('AULA DE',JO,30,148,66,'#2f6b57',esp=.1); c.txt('VIOLÃO',LG,88,148,184,'#d1502c',larg=240); c.save(); c.translate(148,266); c.rotate(-.5); c.forma([(-66,0),(-62,-26),(-42,-42),(-20,-38),(-4,-25),(12,-25),(28,-32),(44,-22),(49,0),(44,22),(28,32),(12,25),(-4,25),(-20,38),(-42,42),(-62,26)],'#a8622c'); c.bola(2,0,13,'#2b1a10'); c.ret(34,-6,96,12,'#2b1a10'); c.ret(126,-10,24,20,'#2b1a10'); [c.ret(-34,-4.5+i*1.8,164,.6,'#f0e2bf') for i in range(6)]; c.restore(); c.txt('e um pouco de paciência',KA,19,148,364,'#2b2622'); c.txt('toque a campainha às tardes',BC,14,148,394,'#2f6b57')
av('violao','e18',297,420,'papel',a11,'janela, por dentro do vidro',1.6,.2,.3)
def a12(c): c.ret(0,0,210,297,'#f7f5ee'); c.txt('PROCURA-SE',AR,25,105,44,'#17181a',larg=180); c.ret(24,60,162,128,'#cfcac0'); c.forma([(66,184),(62,150),(74,120),(72,92),(82,104),(98,104),(108,90),(110,120),(128,140),(142,166),(160,150),(166,156),(146,186)],'#d98a3c'); [c.bola(x,118,3.2,'#17181a') for x in(84,98)]; [c.ret(70+i*12,136+i*7,20,3,'#b8682a') for i in range(4)]; c.txt('PIPOCA',AR,24,105,220,'#17181a'); c.txt('amarelo, gordo, não atende',KA,13,105,244,'#17181a',larg=184); c.txt('foi visto dormindo no Tor da esquina',KA,11,105,264,'#17181a',larg=186); [(c.ret(i*26.2,272,.5,25,'#8f8b80'),) for i in range(1,8)]
av('gato',['e13','d27'],210,297,'papel',a12,'poste e muro da casa fechada',1.6,.2,.5,'Franja de picote embaixo, com três tiras já arrancadas. O gato é o do muro da d31.')
def a13(c): chapa(c,170,90,'#0f8f8a',8); c.txt('fibra',"comfortaa-700-normal",26,85,44,'#ffffff'); c.txt('JABUCA',AR,20,85,74,'#d6f25c',esp=.06)
av('provedor','d27',170,90,'adesivo',a13,'vidro da janela de cima',4.0,.2,.45)
def a14(c): c.ret(0,0,150,220,'#e6e1d4'); chapa(c,150,220,'#c9c6bb',5); rr(c,18,20,114,92,8); c.cor('#22282b'); c.fill(); rr(c,30,34,90,40,3); c.cor('#9fb39a'); c.fill(); c.txt('048213','share-tech-400-normal',18,75,62,'#20261f',esp=.06); c.txt('kWh','share-tech-400-normal',9,75,92,'#e6e1d4'); c.txt('LUZ',BA,15,75,146,'#4a4a45',esp=.3); furos(c,[(75,196)],3.4)
av('relogio',['d22','d28','e13'],150,220,'plastico',a14,'embutido no muro',1.5,60,.5,'Tampa do medidor. Sem marca de concessionária.')
def a15(c): chapa(c,600,220,'#1c4b8c',6,'#f4f3ee',9,3); c.txt('RUA JATOBÁ-MIRIM',BA,58,300,112,'#f4f3ee',larg=530,esp=.02); c.txt('1200 a 1300',BA,24,300,168,'#f4f3ee',esp=.1); furos(c,[(16,110),(584,110)],2.6)
av('rua','rua',600,220,'chapa',a15,'poste da esquina e parede da primeira casa',2.8,1.5,.35,'Nome proposto por mim para a rua do jogo. Sem brasão da cidade.')
# ---------------------------------------------------------------- grandes: placas de venda e faixas
G='faixas'
def g1(c): chapa(c,700,1000,'#f4f1e6',4); c.ret(0,0,700,430,'#1f6b4a'); c.txt('ALUGA-SE',LG,216,350,290,'#f7d64a',larg=620,esp=.02); c.txt('CASA',LG,86,350,398,'#f4f1e6',esp=.2) ; c.txt('2 dormitórios, quintal e jabuticabeira',BC,30,350,506,'#1b1a19',larg=620); c.ret(60,540,580,3,'#1f6b4a'); c.txt('CHÃO FIRME',LG,88,350,704,'#1f6b4a',esp=.03,larg=560); c.txt('IMOBILIÁRIA',BA,28,350,578,'#1b1a19',esp=.4); c.txt(TEL,LG,140,350,880,'#1b1a19',esp=.05); c.txt('visitas com hora marcada',BC,24,350,940,'#1b1a19'); furos(c,[(24,24),(676,24),(24,976),(676,976)],4)
item('aluga','e19','placas',700,1000,'chapa',g1,'portão, amarrada com arame',1.6,1,.3,nota='Chapa galvanizada impressa.')
def g2(c):
    chapa(c,700,1000,'#f0ead6',4); c.ret(0,0,700,360,'#b3331f'); c.txt('VENDE-SE',LG,230,350,276,'#f0ead6',larg=620,esp=.02); c.txt('terreno 15 x 30, com casa',BC,36,350,440,'#2b2622',larg=600); c.txt('ESCRITURA',LG,110,350,620,'#b3331f',esp=.04); c.txt('IMÓVEIS DESDE 1971',BA,26,350,664,'#2b2622',esp=.2); c.txt('155-0142',LG,150,350,850,'#2b2622',esp=.05); c.txt('tratar com o sr. Hélio',KA,34,350,930,'#2b2622'); furos(c,[(24,24),(676,24),(24,976),(676,976)],4)
item('vende','e13','placas',700,1000,'chapa',g2,'muro, sobre o portão com cadeado',1.7,1,.95,nota='O telefone tem sete números: a placa está ali desde antes de mudarem.')
def g3(c): c.ret(0,0,480,340,'#c39b66'); pincel(c,'ALUGO QUARTO',AR,52,240,86,'#1b1a19',1,larg=430); pincel(c,'pessoa calma',KA,44,240,152,'#1b1a19',2); pincel(c,'com ou sem gato',KA,36,240,206,'#1b1a19',3); pincel(c,'tratar aqui, Dona Lourdes',KA,30,240,284,'#1f3b8a',4,larg=430)
item('quarto','d22','placas',480,340,'papelao',g3,'portão, por dentro do postigo',1.5,4,.45,nota='Papelão de caixa e pincel atômico. É o quarto da frente da ficha.')
def faixa(txts,base,w=3000,h=720,sem=1):
    def g(c):
        c.ret(0,0,w,h,base)
        for i,(t,f,hh,x,y,k,l) in enumerate(txts): c.save(); pincel(c,t,f,hh,x+7,y+8,'#1b1a19',sem*10+i,larg=l,treme=.022) if hh>200 else 0; c.restore(); pincel(c,t,f,hh,x,y,k,sem*10+i,larg=l,treme=.022)
        for x in(40,w-40):
            for y in(40,h-40): c.bola(x,y,17,'#8f8b80'); c.bola(x,y,9,'#2a2623')
    return g
item('faixa-theo','d25',G,3000,720,'pano',faixa([('BEM-VINDO, THÉO!','fredoka-700-normal',300,1500,440,'#1c78b8',2700),('a vó já fez o bolo',KA,120,1500,630,'#d1502c',1600)],'#fbf8ee',sem=1),'de um lado ao outro do portão ripado',2.7,1,.1,nota='Pano pintado, quatro cordas. Fica até a chuva levar.')
item('faixa-cida','d23',G,3000,720,'pano',faixa([('DONA CIDA','chango-400-normal',250,1040,390,'#b3221d',1750),('80',LG,560,2420,640,'#1f6b4a',800),('parabéns da rua inteira',KA,120,1040,600,'#1f3b8a',1700)],'#fdf1c4',sem=2),'entre o poste e a árvore',3.4,1,.25,nota='As letras apertam no fim: faltou espaço para o nome.')
item('faixa-junina','rua',G,3000,720,'pano',faixa([('FESTA DA RUA','bowlby-one-sc-400-normal',240,1500,330,'#fdf1c4',2600),('sábado, traga um prato e uma cadeira',KA,130,1500,560,'#f7d64a',2500)],'#9c2a1f',sem=3),'atravessada na rua, de poste a poste',4.6,1,.2,nota='Sem data: serve todo ano, e serve mesmo.')

# ================================================================ matéria e envelhecimento
MAT=dict(esmalte=(.16,0),azulejo=(.14,0),inox=(.32,1),ferro=(.62,0),latao=(.38,1),aluminio=(.42,1),adesivo=(.34,0),madeira=(.70,0),pedra=(.22,0),spray=(.85,0),plastico=(.36,0),chapa=(.48,0),papel=(.88,0),papelao=(.93,0),tinta=(.60,0),pano=(.95,0))
def desenha(f,w,h,esc,ss=3,mg=0):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,int(round(w*esc))*ss,int(round(h*esc))*ss); c=C(s); c.scale(esc*ss,esc*ss); f(c); s.flush(); a=np.frombuffer(s.get_data(),np.uint8).reshape(s.get_height(),s.get_width(),4).astype(np.float32)/255.; A=a[...,3]; Cc=a[...,2::-1]/np.maximum(A,1e-4)[...,None]; return Cc*(A>0)[...,None],A
def peca(p,esc):
    ss=3; C0,A=desenha(p['f'],p['w'],p['h'],esc,ss); h,w=A.shape; k=esc*ss; r=np.random.RandomState(sum(map(ord,p['id']))*7%9973); ru=lambda e:cv2.resize(r.randn(int(h/max(2,e*k))+3,int(w/max(2,e*k))+3).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC); g=p['idade']; mt=p['mat']; asp,met=MAT[mt]; yy,xx=np.mgrid[0:h,0:w].astype(np.float32); X,Y=xx/k,yy/k
    B=(A>.5).astype(np.uint8); dist=cv2.distanceTransform(cv2.copyMakeBorder(B,1,1,1,1,cv2.BORDER_CONSTANT,value=0),cv2.DIST_L2,5)[1:-1,1:-1]/k; R=np.full((h,w),.5,np.float32); S=np.full((h,w),asp,np.float32); M=np.full((h,w),float(met),np.float32); lum=C0.mean(2)
    borda=np.exp(-dist/2.2); R-=.30*borda*(p['esp']>=1.5)
    if p['rel']: _,q=desenha(p['rel'],p['w'],p['h'],esc,ss); R-=.28*q; met and 0; M=np.maximum(M,q*.9)
    # tinta tem corpo: a letra faz degrau
    if mt in('esmalte','chapa','madeira','azulejo','tinta','pano','papelao'): b=cv2.GaussianBlur(lum,(0,0),.5*k); R+=.05*np.clip(cv2.GaussianBlur(np.abs(lum-b),(0,0),.25*k)*8,0,1)
    fr=lambda e:(ru(e)+.6*ru(e/2.3)+.35*ru(e/5))/1.3
    if mt in('inox','aluminio','latao'): ris=cv2.resize(r.randn(int(h/1)+1,int(w/(40*k))+3).astype(np.float32),(w,h),interpolation=cv2.INTER_LINEAR); C0*=(1+.05*ris)[...,None]; S+=.05*ris+.05*fr(30)
    if mt=='latao': v=np.clip(fr(26)-.6+g*.9+borda*.5,0,1)*g; C0=C0*(1-.55*v[...,None])+hx('#4f6b55')*(.55*v[...,None]); S+=.35*v; M-=.5*v
    if mt=='madeira': ve=np.sin((Y*1.1+4*ru(120)+1.2*ru(30))*2.1)*.5+ru(3)*.2; C0*=(1-.06*ve)[...,None]; R+=.06*ve
    if mt=='pano': dob=.5*np.sin(X*.021+2.5*ru(420))+.5*fr(260); C0*=(1+.055*dob)[...,None]; R+=.18*dob; tr=.012*((np.sin(X*2.2)+np.sin(Y*2.2))); C0*=(1+tr)[...,None]
    if mt in('papel','papelao'): am=np.abs(fr(60)); v=np.exp(-(am/.05)**2); C0*=(1-.035*v)[...,None]; R+=.10*fr(60)+.12*v; 
    if mt=='papelao': C0*=(1-.05*np.sin(Y*.9))[...,None]; R+=.05*np.sin(Y*.9)
    if mt=='spray': n=cv2.GaussianBlur(A,(0,0),2.2*k); A=np.clip(n*1.12+.10*ru(1.2)*n*(1-n)*4,0,1); C0=np.where((C0.sum(2,keepdims=True)>0),C0,hx('#22262a')); C0[:]=hx('#22262a'); e=np.exp(-((X-505-2*np.sin(Y*.05))/2.6)**2)*np.clip((Y-285)/4,0,1)*np.clip((352-Y)/14,0,1); A=np.maximum(A,e)
    # sol: desbota mais em cima; sujeira escorre de cima para baixo
    sol=np.clip(g*(.55+.35*(1-Y/p['h'])+.10*fr(120)),0,.8)*(0 if mt in('pedra','azulejo','inox') else 1); q=C0.mean(2,keepdims=True); C0=C0*(1-.42*sol[...,None])+(q*.55+.45*np.array([.93,.90,.83],np.float32)*(.35+.65*q))*.42*sol[...,None]
    col=cv2.resize(r.rand(1,int(p['w']/7)+3).astype(np.float32),(w,1),interpolation=cv2.INTER_CUBIC); esc_=np.clip(col-.62,0,1)*2.4*np.clip(Y/p['h']+.15,0,1)*np.clip(.7+.5*fr(40),0,1)*g; C0*=(1-.34*esc_)[...,None]; S+=.12*esc_
    C0*=(1-.07*g*np.clip(fr(22),0,2))[...,None]
    fer=lambda m_:(C0*(1-m_[...,None])+(np.array(hx('#7a3a18'),np.float32)*(1+.35*fr(5))[...,None])*m_[...,None])
    if mt in('esmalte','chapa','ferro') and g>.12:
        # lasca: nasce na borda e em volta do furo; ferro à vista e ferrugem que desce
        semente=np.zeros((h,w),np.float32); n=int(3+9*g)
        for _ in range(n):
            if r.rand()<.6: x,y=(r.choice([r.uniform(0,14),r.uniform(p['w']-14,p['w'])]),r.uniform(0,p['h']))
            else: x,y=r.uniform(0,p['w']),r.choice([r.uniform(0,8),r.uniform(p['h']-8,p['h'])])
            t=r.gamma(2,1.6+3.2*g)*min(1.8,p['w']/300+.5); semente=np.maximum(semente,1-np.hypot(X-x,(Y-y)*r.uniform(.7,1.4))/t)
        la=np.clip((semente-.30+.17*fr(5))*6,0,1)*(semente>.02)*A; bor=np.clip((cv2.GaussianBlur(la,(0,0),1.1*k)-la*.9)*2.4,0,1); C0=C0*(1-.6*bor[...,None]*(mt=='esmalte'))+np.array([.86,.84,.79],np.float32)*.6*bor[...,None]*(mt=='esmalte') if mt=='esmalte' else C0; C0=fer(la); R-=.10*la; S=S*(1-la)+.92*la
        d=la.copy(); passo=int(k*1.0)+1
        for _ in range(int(26+60*g)): d=np.maximum(d,.965*np.vstack([np.zeros((passo,w),np.float32),d[:-passo]]))
        d=cv2.GaussianBlur(d,(0,0),1.0*k)*np.clip(.55+.5*cv2.resize(r.randn(1,int(p['w']/2.5)+3).astype(np.float32),(w,1),interpolation=cv2.INTER_CUBIC),0,1); C0=C0*(1-.42*g*d[...,None])+np.array(hx('#8a4a22'),np.float32)*.42*g*d[...,None]
    if mt=='adesivo':   # canto que levantou e risco de unha
        for q_ in range(int(1+3*g)):
            x0,y0=(0,p['w'])[r.randint(2)],(0,p['h'])[r.randint(2)]; t=r.uniform(6,16)*(1+g); s=t-(np.abs(X-x0)+np.abs(Y-y0)*r.uniform(.7,1.3)); A*=1-np.clip(s*k*.4,0,1); v=np.exp(-((s+2.5)/1.8)**2); C0=C0*(1-.6*v[...,None])+.52*v[...,None]; R+=.25*v
    if mt in('papel',):
        for x,y,a in((p['w']*.5,3,0),) if p['id']!='violao' else (): v=((np.abs(X-x)<26)&(Y<16)).astype(np.float32); C0=C0*(1-.16*v[...,None])+np.array([.86,.80,.62],np.float32)*.16*v[...,None]; S-=.6*v; R+=.05*v
        if p['id']=='gato':
            for i in(1,4,6): v=((X>i*26.2)&(X<(i+1)*26.2)&(Y>272+1.6*np.sin(X*1.3))).astype(np.float32); A*=1-v
    if mt in('azulejo','esmalte','pedra'): R+=.012*fr(18)
    if mt=='plastico': S+=.10*np.clip(fr(9),0,2)*g
    if mt=='ferro': R+=.03*fr(4); S+=.06*fr(8)
    W_,H_=int(round(p['w']*esc)),int(round(p['h']*esc)); z=lambda a:cv2.resize(a.astype(np.float32),(W_,H_),interpolation=cv2.INTER_AREA); As=z(A); Cs=np.dstack([z(C0[...,i]*A) for i in range(3)])/np.maximum(As,1e-3)[...,None]; return np.clip(Cs,0,1),np.clip(As,0,1),np.clip(z(R),0,1),np.clip(z(S),.05,1),np.clip(z(M),0,1)
def monta(nome,L,T=2048):
    """acha a maior escala que cabe, em prateleiras"""
    def cabe_(e):
        """horizonte: cada peça desce para o lugar mais baixo em que cabe"""
        P=[];sky=np.zeros(T,int)
        for p in sorted(L,key=lambda p:-p['h']*p['w']**.3):
            w,h=int(round(p['w']*e))+8,int(round(p['h']*e))+8
            if w>T: return None
            top=np.array([sky[x:x+w].max() for x in range(0,T-w+1,4)]); x=int(top.argmin())*4; y=int(top.min())
            if y+h>T: return None
            sky[x:x+w]=y+h; P.append((p,x+4,y+4))
        return P
    e=4.;P=None
    while not(P:=cabe_(e)): e*=.985
    C_=np.zeros((T,T,3),np.float32);A=np.zeros((T,T),np.float32);D=np.dstack([np.full((T,T),.5),np.full((T,T),.7),np.zeros((T,T))]).astype(np.float32); o=[]
    for p,x,y in P:
        c,a,r,s,m_=peca(p,e); h,w=a.shape; C_[y:y+h,x:x+w]=c; A[y:y+h,x:x+w]=a; D[y:y+h,x:x+w]=np.dstack([r,s,m_]); o.append(dict(id=p['id'],casa=p['casa'],atlas=nome,uv=[round(x/T,5),round(1-(y+h)/T,5),round((x+w)/T,5),round(1-y/T,5)],mm=[p['w'],p['h']],espessura_mm=p['esp'],onde=p['onde'],altura_do_centro_m=p['z'],materia=p['mat'],idade=p['idade'],luz=p['luz'],nota=p['nota']))
    # a cor sangra para fora do recorte: sem contorno escuro na miniatura
    B=C_*A[...,None]; W=A.copy(); F=C_.copy(); falta=A<.02
    for q in(2,5,12): b=cv2.GaussianBlur(B,(0,0),q); w=cv2.GaussianBlur(W,(0,0),q); ok=falta&(w>1e-3); F[ok]=(b/np.maximum(w,1e-4)[...,None])[ok]; falta&=~ok
    Image.fromarray((np.dstack([np.clip(F,0,1),A])*255+.5).astype(np.uint8),'RGBA').save(f'{OUT}/{nome}.webp',quality=91,method=6,exact=True); Image.fromarray((np.clip(D,0,1)*255+.5).astype(np.uint8)).save(f'{OUT}/{nome}-dados.webp',quality=86,method=6); print(nome,len(L),'peças',round(e,2),'px/mm'); return o,round(e,3)
if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True); o=[];E={}
    for a in('numeros','avisos','placas','faixas'): q,E[a]=monta(a,[p for p in IT if p['atlas']==a]); o+=q
    o.sort(key=lambda q:[p['id'] for p in IT].index(q['id']))
    json.dump(dict(unidade='mm',atlas={a:dict(cor=f'casas/{a}.webp',dados=f'casas/{a}-dados.webp',px=2048,px_por_mm=E[a]) for a in E},dados='cor: RGBA, alfa é o recorte. -dados: R relevo (0,5 = plano), G aspereza, B metal',uv='u0, v0, u1, v1, com v para cima (flipY do three)',casa='ids de campo/cidade/dados/rua-casas-fase2.json; "rua" = peça da rua; lista = serve em qualquer uma delas',aviso='Nomes e empresas inventados. O telefone não existe: número fixo no Brasil não começa com 1. O nome da rua é proposta.',pecas=o),open(OUT+'/casas.json','w'),ensure_ascii=False,indent=1); print(len(o),'peças')
