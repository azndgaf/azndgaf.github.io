"""Atlas de letreiros fictícios e de pixação inventada (tudo desenhado aqui; fontes livres instaladas no sistema)."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import random, subprocess, math
COL,LIN=4,16; W,H=512,128
# (nome, ramo, fundo, letra, detalhe)
NOMES=[('SAIDEIRA','bar',(150,28,22),(255,226,140),'a última é sempre a penúltima'),('BOTECO DO ZÉ NINGUÉM','bar',(20,60,42),(245,235,205),'desde anteontem'),('FIADO SÓ AMANHÃ','bar',(222,176,38),(60,18,10),'cerveja gelada e verdade morna'),('PORÃO DA VÓ','balada',(18,16,24),(235,60,150),'não conta pra ela'),('INFERNINHO DO CÉU','balada',(30,8,12),(255,80,40),'open de arrependimento'),('BECO DO PERDIDO','balada',(12,20,34),(110,220,235),'entrada pela saída'),
('COXINHA QUÂNTICA','lanchonete',(235,120,30),(255,250,235),'existe e não existe catupiry'),('X-TUDO E MAIS UM POUCO','lanchonete',(200,32,28),(255,220,60),'cabe sim'),('MEIA CULPA PIZZARIA','restaurante',(34,92,48),(250,240,220),'a outra metade é calabresa'),('TEMAKI DO TIETÊ','restaurante',(24,24,28),(235,70,60),'o peixe não é de lá'),('POR QUILO E POR DÓ','restaurante',(240,236,224),(170,40,30),'balança honesta quase sempre'),('PADOCA PÃO NA CHAPA','padaria',(112,62,28),(255,236,196),'pingado, média e fofoca'),
('CAFÉ COM BOLETO','café',(58,40,32),(240,220,190),'coado na hora, pago depois'),('AÇAÍ SEM FRESCURA','lanchonete',(70,24,92),(240,230,250),'tem granola, tá bom?'),('DROGARIA DOR DE COTOVELO','farmácia',(238,240,242),(190,24,44),'genéricos e conselhos'),('ARREPENDIMENTO TATTOO','tatuagem',(16,16,16),(236,236,236),'cobrimos nome de ex'),('MÃE, NÃO OLHA','tatuagem',(40,12,14),(230,190,110),'piercing e tattoo'),('BRECHÓ JÁ FOI MODA','roupa',(214,120,140),(40,20,40),'e vai ser de novo'),
('SEBO NAS CANELAS','livraria',(66,52,34),(238,214,150),'livros com história de outros'),('DISCO RISCADO','discos',(200,60,30),(255,240,210),'vinil, CD e nostalgia'),('CORTA ESSA','salão',(16,82,110),(240,246,248),'cabelo, barba e terapia'),('ÓTICA VISTA CANSADA','ótica',(232,236,240),(18,60,130),'você leu isso daí?'),('TELA RACHADA','telefonia',(18,120,130),(250,250,250),'conserto na hora, ou amanhã'),('CHAVEIRO ABRE-TE','serviços',(230,190,20),(20,20,20),'24 horas, se atender'),
('MERCADINHO QUEBRA-GALHO','mercado',(20,110,60),(255,250,220),'tem de tudo menos troco'),('LOTÉRICA QUASE DEU','serviços',(24,70,150),(255,214,60),'faltou só um número'),('ESTACIONA AÍ, PATRÃO','estacionamento',(245,196,20),(18,18,18),'1ª hora: um rim'),('VAGA CERTA (NÃO GARANTIMOS)','estacionamento',(30,30,34),(250,210,40),'manobrista otimista'),('HOTEL TRÊS ESTRELAS','hotel',(40,30,60),(240,206,120),'já foram quatro'),('HOTEL BOA NOITE, SE DER','hotel',(100,20,30),(250,226,190),'diárias e meias verdades'),
('POUSO RÁPIDO','hotel',(20,50,70),(240,240,220),'com ventilador de teto'),('SEGUNDA EU COMEÇO','academia',(230,90,20),(20,20,20),'academia 24 meses'),('KARAOKÊ DESAFINA BRASIL','balada',(80,20,120),(255,230,90),'o vizinho mandou um abraço'),('PET VIRA-LUXO','pet',(90,180,170),(40,30,40),'banho, tosa e drama'),('BANCO TARIFÃO','banco',(12,44,92),(240,240,240),'cobramos até a visita'),('PERFUMARIA CHEIRO DE CHUVA','cosméticos',(236,226,232),(130,40,100),'fixa até o ponto final'),
('AUTO ELÉTRICA CHOQUE CULTURAL','oficina',(210,40,30),(255,240,60),'liga sim, só espera'),('PRÉDIO COMERCIAL','portaria',(120,116,108),(30,28,26),'visitante, identifique-se'),('CÓPIA DA CÓPIA','papelaria',(245,245,240),(30,80,160),'xerox, encadernação e pressa'),('SAPATARIA CHULÉ ZERO','serviços',(96,52,26),(250,230,190),'meia-sola em meia hora'),
('ESPAÇO AUGUSTA DE CINEMA','cinema',(24,24,26),(244,244,240),''),('TEATRO','teatro',(90,16,22),(246,226,180),''),('ALUGA-SE','vago',(244,240,226),(190,24,24),'tratar com o destino'),('GALERIA DO DESAPEGO','galeria',(236,220,190),(30,60,70),'entre, é fresquinho')]
IDX={n[0]:i for i,n in enumerate(NOMES)}
PIXO0=44
GRUPOS=['NEKTROZ','GAROOA','ZICRAS','VULTRAO','KLAINZ','TRAKOS','MORFUS','LODAUM','RASKHA','ENXAME','OSTIKA','BRUMAS','TORVOS','KALANGO','SEREN0','PIRAX','FULIGEM','VERTIGO','NOTURNOS','XEPAS']
def fontes():
    r=subprocess.run(['fc-list','--format','%{file}|%{family}|%{style}\n'],capture_output=True,text=True).stdout.splitlines(); L=[x.split('|') for x in r]
    def ac(*n):
        for k in n:
            for f in L:
                if k.lower() in f[1].lower() and ('bold' in f[2].lower() or 'black' in f[2].lower() or 'regular' in f[2].lower()): return f[0],f[1]
        return L[0][0],L[0][1]
    return [ac('Anton','Oswald','League Gothic','DejaVu Sans Condensed'),ac('Bebas','Archivo Black','DejaVu Sans'),ac('Lobster','Pacifico','Lora'),ac('Poppins','Montserrat','Open Sans','DejaVu Sans'),ac('Playfair','Abril','DejaVu Serif'),ac('Barlow Condensed','Roboto Condensed','DejaVu Sans')]
LET={'A':[(0,0,.45,1),(.45,1,.9,0),(.15,.35,.75,.35)],'B':[(0,0,0,1),(0,1,.8,.8),(.8,.8,0,.5),(0,.5,.9,.2),(.9,.2,0,0)],'C':[(.9,.95,0,.75),(0,.75,0,.25),(0,.25,.9,.03)],'D':[(0,0,0,1),(0,1,.9,.6),(.9,.6,.8,.1),(.8,.1,0,0)],'E':[(0,0,0,1),(0,1,.9,1.05),(0,.5,.6,.55),(0,0,.9,-.05)],'F':[(0,-.1,0,1),(0,1,.9,1.08),(0,.55,.6,.6)],'G':[(.9,.95,0,.75),(0,.75,.1,0),(.1,0,.9,.05),(.9,.05,.9,.45),(.9,.45,.5,.45)],'H':[(0,0,0,1),(.85,0,.85,1.05),(0,.5,.85,.55)],'I':[(.3,-.05,.3,1.05)],'K':[(0,0,0,1),(.85,1.05,0,.45),(0,.45,.9,-.08)],'L':[(0,1,0,0),(0,0,.9,-.06)],'M':[(0,0,0,1),(0,1,.45,.45),(.45,.45,.9,1),(.9,1,.9,0)],'N':[(0,0,0,1),(0,1,.85,0),(.85,0,.85,1.08)],'O':[(.45,1.05,0,.5),(0,.5,.45,-.05),(.45,-.05,.9,.5),(.9,.5,.45,1.05)],'P':[(0,-.08,0,1),(0,1,.9,.8),(.9,.8,0,.5)],'R':[(0,0,0,1),(0,1,.85,.8),(.85,.8,0,.5),(0,.5,.9,-.08)],'S':[(.9,1.03,0,.78),(0,.78,.85,.35),(.85,.35,0,-.02)],'T':[(-.1,.95,.95,1.05),(.42,1,.42,-.1)],'U':[(0,1.05,0,.1),(0,.1,.85,0),(.85,0,.85,1)],'V':[(0,1,.45,-.08),(.45,-.08,.9,1.05)],'X':[(0,1.02,.9,-.05),(.9,1.02,0,-.05)],'Z':[(0,1,.9,1.05),(.9,1.05,0,0),(0,0,.95,-.06)],'0':[(.1,1,0,0),(0,0,.8,.05),(.8,.05,.9,1),(.9,1,.1,1),(.1,.1,.8,.95)]}
def gera(sai):
    rn=random.Random(11); im=Image.new('RGBA',(COL*W,LIN*H),(0,0,0,255)); F=fontes()
    for i,(n,ramo,bg,fg,sub) in enumerate(NOMES):
        S=2; c=Image.new('RGB',(W*S,H*S),bg); d=ImageDraw.Draw(c); f=F[(i*5+len(n))%len(F)][0]
        k=i%4
        if k==1: d.rectangle([8,8,W*S-9,H*S-9],outline=fg,width=5)
        if k==2: d.rectangle([0,H*S-46,W*S,H*S],fill=fg)
        if k==3: d.polygon([(0,0),(90,0),(40,H*S),(0,H*S)],fill=fg)
        tam=170
        while True:
            ft=ImageFont.truetype(f,tam); b=d.textbbox((0,0),n,font=ft)
            if b[2]-b[0]<W*S*(.80 if k==3 else .9) and b[3]-b[1]<H*S*(.58 if sub else .72): break
            tam-=3
        cx=W*S/2+(40 if k==3 else 0); d.text((cx-(b[0]+b[2])/2,H*S*(.43 if sub else .5)-(b[1]+b[3])/2),n,font=ft,fill=fg)
        if sub:
            fs=ImageFont.truetype(F[3][0],31); b=d.textbbox((0,0),sub,font=fs); d.text((cx-(b[0]+b[2])/2,H*S*.90-(b[1]+b[3])/2),sub,font=fs,fill=bg if k==2 else fg)
        # sujeira e desbotado
        g=Image.effect_noise((W*S,H*S),30).convert('L').filter(ImageFilter.GaussianBlur(3)); c=Image.composite(c,Image.new('RGB',c.size,tuple(int(v*.72+20) for v in bg)),g.point(lambda v:min(255,int(150+(v-128)*3))))
        im.paste(c.resize((W,H),Image.LANCZOS),((i%COL)*W,(i//COL)*H))
    for j in range(20):
        S=2; m=Image.new('L',(W*S,H*S),0); d=ImageDraw.Draw(m); n=GRUPOS[j]; al=rn.uniform(.62,.95); inc=rn.uniform(-.12,.12); esp=(W*S*.94)/len(n); x=W*S*.03; hh=H*S*.80; y0=H*S*.90
        for ch in n:
            for (a,b,e,g_) in LET.get(ch,LET['I']):
                p=[(x+a*esp*al+b*hh*inc*.2+rn.uniform(-3,3),y0-b*hh*.94+rn.uniform(-3,3)),(x+e*esp*al+g_*hh*inc*.2+rn.uniform(-3,3),y0-g_*hh*.94+rn.uniform(-3,3))]; w=rn.choice([11,12,13]); d.line(p,fill=255,width=w); [d.ellipse([q[0]-w/2,q[1]-w/2,q[0]+w/2,q[1]+w/2],fill=255) for q in p]
                if rn.random()<.12: d.line([p[1],(p[1][0]+1,p[1][1]+rn.uniform(12,40))],fill=220,width=4)
            x+=esp
        a=m.filter(ImageFilter.GaussianBlur(1.2)).resize((W,H),Image.LANCZOS); i=PIXO0+j; im.paste(Image.merge('RGBA',[Image.new('L',(W,H),12)]*3+[a]),((i%COL)*W,(i//COL)*H))
    im.save(sai,quality=90,method=6,exact=True)
if __name__=='__main__': gera('/home/claude/w/atlas.webp'); Image.open('/home/claude/w/atlas.webp').convert('RGBA').resize((1024,1024)).save('/home/claude/w/atlas.png'); print([f[1] for f in fontes()])
