"""Tudo que é impresso no trem: mapa da linha, cartazes, adesivos, letreiro, riscos do vidro. Desenho e nomes de loja nossos; letras Barlow Condensed (OFL)."""
import numpy as np,math,os; from PIL import Image,ImageDraw,ImageFont,ImageFilter
SAI=os.environ.get('TREM_SAIDA','/tmp/trem/'); R=os.path.abspath(__file__).split('/campo/')[0]+'/campo/filme/'; F=lambda t,p='SemiBold':ImageFont.truetype(R+f'BC-{p}.ttf',int(t))
# nome -> (folha, x, y, w, h) em pontos
W,H=4096,2048
C={'mapa':(0,0,4096,520),'ad_tabuada':(0,528,1360,420),'ad_acai':(1366,528,1360,420),'ad_curso':(2732,528,1360,420),'ad_farmacia':(0,956,1360,420),'ad_igreja':(1366,956,1360,420),'caixa_lado':(2732,956,1000,420),'bilhete':(3740,956,350,210),'papel_bala':(3740,1172,350,200),'fita':(0,1384,2000,120),'recado':(2010,1384,700,430),'jornal':(2720,1384,900,640),'toalha':(0,1510,700,530),'rotulo':(710,1510,600,300)}
Dd={'nao_encoste':(0,0,640,420),'vao':(650,0,560,560),'proibido':(1220,0,820,560),'emergencia':(0,430,640,130),'interfone':(0,570,640,220),'preferencial':(650,570,560,760),'caneta1':(1220,570,820,360),'caneta2':(1220,940,820,300),'colado1':(0,800,500,500),'colado2':(0,1310,640,400),'chiclete':(1220,1250,300,300),'passo':(1530,1250,500,790),'rasgado':(650,1340,560,400),'num':(0,1730,640,150),'linha9':(0,1885,160,160),'gangway':(180,1885,460,160),'extintor':(650,1760,300,280)}
def casa(n):
    x,y,w,h=C[n] if n in C else Dd[n]; a,b=(W,H) if n in C else (2048,2048); e=1.; return (x+e)/a,1-(y+h-e)/b,(x+w-e)/a,1-(y+e)/b,h/w
EST='Osasco|Presidente Altino|Ceasa|Villa Lobos|Cidade Universitária|Pinheiros|Hebraica|Cidade Jardim|Vila Olímpia|Berrini|Morumbi|Granja Julieta|João Dias|Santo Amaro|Socorro|Jurubatuba|Autódromo|Interlagos|Grajaú|Palm Lame|Vila Natal|Varginha'.split('|')
LIG={0:'8',1:'8',5:'4',13:'5'}; VD=(0,150,122); PT=(28,32,36); CZ=(120,126,130)
def mapa():
    im=Image.new('RGB',(4096,520),(240,240,234)); d=ImageDraw.Draw(im); T=lambda x,y,t,k,c=PT,a='lm',p='SemiBold':d.text((x,y),t,font=F(k,p),fill=c,anchor=a); d.rectangle([0,0,210,520],fill=VD); T(105,215,'9',250,(255,255,255),'mm','Bold'); T(105,370,'LINHA',54,(255,255,255),'mm')
    y=372; x0,x1=320,3800; n=len(EST); X=[x0+(x1-x0)*i/(n-1) for i in range(n)]; 
    d.line([(X[0],y+66),(X[7],y+66),(X[9],y+66),(X[15],y+66)],fill=(176,208,222),width=26); T((X[8]+X[9])/2,y+108,'rio Pinheiros',36,(96,142,166),'mm','Medium'); d.ellipse([X[17]+10,y+44,X[19]-20,y+110],fill=(176,208,222)); T((X[17]+X[19])/2,y+128,'represa',32,(96,142,166),'mm','Medium')
    d.line([(X[0],y),(X[-1],y)],fill=VD,width=30)
    for i,(x,e) in enumerate(zip(X,EST)):
        g=i in LIG; aq=e=='Palm Lame'; r=30 if g else 21; d.ellipse([x-r-6,y-r-6,x+r+6,y+r+6],fill=VD if not aq else (214,60,40)); d.ellipse([x-r+3,y-r+3,x+r-3,y+r-3],fill=(255,255,255))
        t=Image.new('L',(560,92),0); ImageDraw.Draw(t).text((8,46),e,font=F(66 if not aq else 74,'Bold' if (g or aq) else 'SemiBold'),fill=255,anchor='lm'); t=t.rotate(38,expand=True,resample=3); im.paste((190,40,26) if aq else PT,(int(x-32),int(y-52-t.size[1]+44)),t)
        if g: c={'8':(140,140,136),'4':(240,190,20),'5':(130,60,150)}[LIG[i]]; d.rounded_rectangle([x-34,y+46,x+34,y+102],10,fill=c); T(x,y+74,LIG[i],48,(255,255,255),'mm','Bold')
    im=im.convert('RGB'); a=np.asarray(im,np.float32); g=np.random.default_rng(1); a*=(.93+.07*np.asarray(Image.fromarray((g.random((6,40))*255).astype(np.uint8)).resize((4096,520),3),np.float32)[...,None]/255)*np.array([1,.985,.93]); return Image.fromarray(a.astype(np.uint8))
def cartaz(fundo,des,w=1360,h=420,gasto=.0):
    im=Image.new('RGB',(w,h),fundo); d=ImageDraw.Draw(im); des(im,d); a=np.asarray(im,np.float32); g=np.random.default_rng(w+int(sum(fundo))); n=np.asarray(Image.fromarray((g.random((9,24))*255).astype(np.uint8)).resize((w,h),3),np.float32)/255; a=a*(.965+.035*n[...,None]); m=a.mean(-1,keepdims=True); a=m+(a-m)*.86; a=a*.96+8
    for _ in range(3): x=g.integers(60,w-60); a[:,x:x+2]*=.88; a[:,x+2:x+4]=np.minimum(a[:,x+2:x+4]*1.08+6,255)
    return Image.fromarray(np.clip(a,0,255).astype(np.uint8))
def folha():
    im=Image.new('RGB',(W,H),(200,200,195)); im.paste(mapa(),(0,0)); P=lambda n,i:im.paste(i,C[n][:2]); T=lambda d,x,y,t,k,c,a='lm',p='Bold':d.text((x,y),t,font=F(k,p),fill=c,anchor=a)
    def tab(i,d): d.rectangle([0,0,430,420],fill=(250,204,40)); T(d,215,150,'7×8',190,(30,60,120),'mm'); T(d,215,315,'trava?',96,(30,60,120),'mm'); T(d,480,90,'Reforço da Professora Neusa',76,(255,255,255)); T(d,480,200,'Do 1º ao 9º ano. Matemática sem choro.',62,(230,238,250),p='Medium'); T(d,480,300,'Jardim Eliana, em cima da padaria',56,(250,204,40),p='SemiBold')
    P('ad_tabuada',cartaz((34,74,150),tab))
    def ac(i,d):
        for k,(x,y,r,c) in enumerate(((1130,230,190,(60,16,70)),(1130,205,172,(92,26,104)),(1075,165,34,(230,190,70)),(1150,150,34,(230,190,70)),(1200,215,30,(210,40,50)),(1100,235,28,(210,40,50)))): d.ellipse([x-r,y-r*.62,x+r,y+r*.62],fill=c)
        T(d,60,110,'AÇAÍ DO TIO BETO',120,(255,236,120)); T(d,60,230,'500 ml com três acompanhamentos',64,(255,255,255),p='Medium'); d.rounded_rectangle([60,290,560,380],20,fill=(255,236,120)); T(d,310,335,'aberto até meia-noite',52,(92,26,104),'mm','SemiBold')
    P('ad_acai',cartaz((124,40,132),ac))
    def cu(i,d): d.polygon([(0,0),(520,0),(380,420),(0,420)],fill=(220,84,34)); T(d,50,130,'ELETRICISTA',92,(255,255,255)); T(d,50,230,'em 4 meses',84,(255,230,180)); T(d,560,120,'Curso à noite, com certificado.',62,(40,44,50)); T(d,560,220,'Primeira aula é de graça. Traz o amigo.',52,(90,94,100),p='Medium'); T(d,560,320,'Escola Oficina do Sul · perto do Socorro',48,(220,84,34),p='SemiBold')
    P('ad_curso',cartaz((236,232,222),cu))
    def fa(i,d): d.rectangle([0,0,1360,96],fill=(0,120,96)); T(d,50,48,'FARMÁCIA ANCHIETA',72,(255,255,255)); T(d,50,190,'Dor nas costas de ficar em pé?',88,(0,90,74)); T(d,50,300,'A gente entende. Estamos na Rua do Conjunto,',58,(60,70,70),p='Medium'); T(d,50,366,'a dois minutos da Estação Palm Lame.',58,(60,70,70),p='Medium'); d.rounded_rectangle([1130,170,1290,330],30,fill=(0,120,96)); d.rectangle([1192,190,1228,310],fill=(255,255,255)); d.rectangle([1150,232,1270,268],fill=(255,255,255))
    P('ad_farmacia',cartaz((238,244,238),fa))
    def ig(i,d): T(d,680,110,'BAILE DA SAUDADE',130,(250,226,170),'mm'); T(d,680,220,'todo domingo, 17h, salão do Clube Beira-Represa',62,(255,255,255),'mm','Medium'); T(d,680,315,'dama acompanhada não paga · tem caldo',58,(240,150,120),'mm','SemiBold'); [d.ellipse([x-7,24-7,x+7,24+7],fill=(250,226,170)) for x in range(40,1340,44)]; [d.ellipse([x-7,396-7,x+7,396+7],fill=(250,226,170)) for x in range(40,1340,44)]
    P('ad_igreja',cartaz((112,24,40),ig))
    i=Image.new('RGB',(1000,420),(244,238,228)); d=ImageDraw.Draw(i); [d.rectangle([x,0,x+34,420],fill=(238,196,196)) for x in range(0,1000,68)]; d.rounded_rectangle([200,90,800,330],120,fill=(250,247,240),outline=(180,60,70),width=8); T(d,500,175,'Padaria',76,(180,60,70),'mm','SemiBold'); T(d,500,255,'do Seu Agenor',84,(180,60,70),'mm'); P('caixa_lado',i)
    i=Image.new('RGB',(350,210),(236,232,214)); d=ImageDraw.Draw(i); d.rectangle([0,0,350,44],fill=VD); T(d,175,22,'BILHETE UNITÁRIO',30,(255,255,255),'mm'); T(d,20,90,'Estação Palm Lame',34,PT); T(d,20,132,'29 DEZ  17:52',34,PT,p='Medium'); d.rectangle([20,166,330,192],fill=(60,56,52)); P('bilhete',i)
    i=Image.new('RGB',(350,200),(230,40,70)); d=ImageDraw.Draw(i); [d.line([(x,0),(x-60,200)],fill=(250,220,90),width=16) for x in range(0,420,52)]; T(d,175,100,'Tuti-Fru',84,(255,255,255),'mm'); P('papel_bala',i)
    i=Image.new('RGB',(2000,120),(190,30,54)); d=ImageDraw.Draw(i); d.rectangle([0,8,2000,16],fill=(236,150,150)); d.rectangle([0,104,2000,112],fill=(236,150,150)); a=np.asarray(i,np.float32)*(.86+.14*np.sin(np.arange(2000)*1.9))[None,:,None]; P('fita',Image.fromarray(a.astype(np.uint8)))
    i=Image.new('RGB',(700,430),(250,244,206)); d=ImageDraw.Draw(i); [d.line([(0,y),(700,y)],fill=(196,208,226),width=3) for y in range(70,430,58)]; g=np.random.default_rng(3)
    for k,l in enumerate(('Bolo da vó Cida','70 anos!! chegar até 19h','descer na PALM LAME','NÃO DORMIR, Júnior')):
        x=40
        for ch in l: f=F(66 if k!=3 else 70,'Medium'); q=Image.new('L',(110,120),0); ImageDraw.Draw(q).text((25,60),ch,font=f,fill=255,anchor='lm'); q=q.rotate(g.uniform(-7,7),resample=3); i.paste((26,46,140) if k!=3 else (190,30,40),(int(x-25),int(28+k*98+g.uniform(-4,4)-14)),q); x+=d.textlength(ch,font=f)*1.02
    d.line([(40,424),(560,418)],fill=(190,30,40),width=7); P('recado',i)
    i=Image.new('RGB',(900,640),(222,218,206)); d=ImageDraw.Draw(i); T(d,450,60,'Diário do Extremo Sul',84,(24,24,24),'mm'); d.line([(20,116),(880,116)],fill=(60,60,60),width=4); T(d,30,170,'Represa sobe e barqueiro comemora',58,(24,24,24)); d.rectangle([30,215,470,470],fill=(128,132,130)); d.polygon([(30,400),(160,330),(300,372),(470,310),(470,470),(30,470)],fill=(82,88,88)); [d.line([(500,y),(500+int(g.integers(300,370)),y)],fill=(110,108,102),width=6) for y in range(222,620,17)]; [d.line([(30,y),(30+int(g.integers(380,440)),y)],fill=(110,108,102),width=6) for y in range(494,620,17)]; P('jornal',i)
    i=Image.new('RGB',(700,530),(236,232,224)); d=ImageDraw.Draw(i); [d.rectangle([x,0,x+30,530],fill=(170,186,214)) for x in range(0,700,60)]; P('toalha',i); im.save(SAI+'T_trem_arte_cor.jpg',quality=93)
def desenha(n):
    x,y,w,h=Dd[n]; E=2; im=Image.new('RGBA',(w*E,h*E),(0,0,0,0)); d=ImageDraw.Draw(im); s=E; T=lambda x,y,t,k,c,a='mm',p='Bold':d.text((x*s,y*s),t,font=F(k*s,p),fill=c,anchor=a); re=lambda a,b,c,e,r,f,o=None,wd=0:d.rounded_rectangle([a*s,b*s,c*s,e*s],r*s,fill=f,outline=o,width=wd*s); ci=lambda x,y,r,f,o=None,wd=0:d.ellipse([(x-r)*s,(y-r)*s,(x+r)*s,(y+r)*s],fill=f,outline=o,width=wd*s); li=lambda p,c,k:d.line([(a*s,b*s) for a,b in p],fill=c,width=int(k*s),joint='curve'); BR=(246,246,242,255); VM=(206,32,30,255); PR=(24,24,26,255); AM=(246,196,24,255); AZ=(24,86,168,255)
    if n=='nao_encoste': re(3,3,637,417,34,AM,PR,8); re(60,56,240,364,10,None,PR,14); li([(150,56),(150,364)],PR,10); ci(108,120,24,PR); li([(108,146),(108,250)],PR,30); li([(108,170),(150,196)],PR,14); li([(100,250),(92,340)],PR,15); li([(116,250),(126,340)],PR,15); li([(40,380),(262,40)],VM,18); T(445,130,'NÃO',108,PR); T(445,226,'ENCOSTE',92,PR); T(445,316,'nas portas',72,PR,p='SemiBold')
    elif n=='vao': re(3,3,557,557,30,BR,PR,6); d.polygon([(280*s,40*s),(520*s,430*s),(40*s,430*s)],fill=AM,outline=PR,width=12*s); d.rectangle([96*s,330*s,250*s,372*s],fill=PR); d.rectangle([312*s,350*s,466*s,392*s],fill=PR); li([(200,322),(236,256),(290,290),(322,340)],PR,20); T(280,494,'Cuidado com o vão',68,PR)
    elif n=='proibido':
        re(3,3,817,557,30,BR,PR,6)
        for k,(cx,t) in enumerate(((150,'fumar'),(410,'som alto'),(670,'sentar no chão'))):
            ci(cx,210,108,None,VM,18)
            if k==0: d.rectangle([(cx-66)*s,214*s,(cx+46)*s,238*s],fill=PR); d.rectangle([(cx+52)*s,214*s,(cx+66)*s,238*s],fill=PR); li([(cx+58,200),(cx+44,176),(cx+62,152)],PR,8)
            if k==1: d.polygon([((cx-60)*s,190*s),((cx-30)*s,190*s),((cx+10)*s,152*s),((cx+10)*s,268*s),((cx-30)*s,232*s),((cx-60)*s,232*s)],fill=PR); [d.arc([(cx+10-r)*s,(210-r)*s,(cx+10+r)*s,(210+r)*s],-40,40,fill=PR,width=9*s) for r in (34,58)]
            if k==2: ci(cx-14,150,17,PR); li([(cx-16,172),(cx-22,240),(cx+32,240),(cx+44,264)],PR,20); li([(cx-60,268),(cx+66,268)],PR,8)
            li([(cx-76,134),(cx+76,286)],VM,16); T(cx,372,t,50,PR,p='SemiBold')
        T(410,476,'Respeite quem viaja com você',62,PR)
    elif n=='emergencia': T(320,42,'EMERGÊNCIA',88,BR); T(320,104,'puxe só com o trem parado',44,BR,p='SemiBold')
    elif n=='interfone': T(320,56,'Fale com o maquinista',62,PR); T(320,120,'aperte e espere a luz',50,PR,p='Medium'); T(320,186,'CARRO 9-214',56,VM)
    elif n=='preferencial':
        re(3,3,557,757,30,AZ); T(280,80,'Assento',84,BR); T(280,160,'preferencial',84,BR)
        for k,cx in enumerate((90,217,344,470)): ci(cx,300,24,BR); li([(cx,330),(cx,430)],BR,40 if k!=1 else 48); li([(cx-9,430),(cx-12,540)],BR,17); li([(cx+9,430),(cx+12,540)],BR,17); k==0 and li([(cx+20,370),(cx+42,420),(cx+42,540)],BR,9); k==1 and ci(cx+20,398,24,BR); k==2 and ci(cx+22,366,20,BR,AZ,5); k==3 and li([(cx-28,540),(cx-34,440)],BR,9)
        T(280,620,'Se alguém precisa,',62,BR,p='SemiBold'); T(280,692,'levanta.',74,AM)
    elif n in('caneta1','caneta2','colado1','colado2'):
        g=np.random.default_rng(len(n)+ord(n[-1]))
        if n=='caneta1': c=(20,22,60,215); t='BIA+LÉO'; T(400,140,t,190,c,p='Medium'); li([(110,250),(300,238),(700,262)],c,9); T(430,316,'só até Santo Amaro',62,c,p='Medium')
        if n=='caneta2': c=(30,30,30,200); T(400,90,'quem me achou no trem das 18h12,',56,c,p='Medium'); T(400,170,'me paga um café?  – Rê',72,c,p='Medium'); li([(180,230),(620,222)],c,5)
        if n=='colado1': ci(250,250,240,(236,120,30,255),PR,8); T(250,170,'FRETE',120,PR); T(250,270,'e mudança',78,PR,p='SemiBold'); T(250,360,'fala com o Tonho',58,PR,p='Medium')
        if n=='colado2': re(3,3,637,397,6,(250,250,246,255)); T(320,70,'ALUGA-SE QUARTO',78,PR); T(320,160,'Vila Natal, 5 min da estação',50,PR,p='Medium'); T(320,230,'moça ou senhora, sem fiador',50,PR,p='Medium'); [li([(20+k*76,290),(20+k*76,397)],PR,2) for k in range(9)]; [d.rectangle([(21+k*76)*s,292*s,(95+k*76)*s,400*s],fill=(0,0,0,0)) for k in (1,2,5)]
    elif n=='num': T(320,78,'9-214',150,(40,44,48,255))
    elif n=='linha9': re(2,2,157,157,14,(0,140,114,255)); T(80,78,'9',150,BR)
    elif n=='gangway': re(2,2,457,157,16,AM,PR,5); T(230,52,'NÃO PARE',62,PR); T(230,114,'na passagem',50,PR,p='SemiBold')
    elif n=='extintor': re(2,2,297,277,14,VM); T(150,70,'EXTINTOR',58,BR); d.polygon([(150*s,240*s),(90*s,130*s),(210*s,130*s)],fill=BR)
    elif n=='chiclete': 
        g=np.random.default_rng(6); [d.polygon([((x+r*(1+.25*g.normal())*math.cos(a))*s,(y+r*(1+.2*g.normal())*math.sin(a))*s) for a in np.linspace(0,TAU_,14)[:-1]],fill=c) for x,y,r,c in ((90,100,46,(60,56,54,235)),(210,170,34,(44,42,42,240)),(110,230,26,(80,70,72,220)))]
    elif n=='passo':
        for x,y,h in ((250,170,150),(256,600,110)): d.ellipse([(x-105)*s,(y-h)*s,(x+105)*s,(y+h)*s],fill=(38,34,30,120)); [d.line([((x-120)*s,(y-h+k)*s),((x+120)*s,(y-h+k+(18 if k//26%2 else -18))*s)],fill=(0,0,0,0),width=9*s) for k in range(0,2*h,26)]
    elif n=='rasgado': g=np.random.default_rng(12); p=[(280+220*(1+.22*g.normal())*math.cos(a),200+150*(1+.22*g.normal())*math.sin(a)) for a in np.linspace(0,TAU_,40)[:-1]]; d.polygon([(a*s,b*s) for a,b in p],fill=(214,206,190,215)); q=[(280+(a-280)*.55+40,200+(b-200)*.5) for a,b in p]; d.polygon([(a*s,b*s) for a,b in q],fill=(196,60,50,230))
    im=im.resize((w,h),Image.LANCZOS); a=np.asarray(im,np.float32).copy(); g=np.random.default_rng(sum(map(ord,n))); no=np.asarray(Image.fromarray((g.random((h//14,w//14))*255).astype(np.uint8)).resize((w,h),3),np.float32)/255; fi=g.random((h,w)); a[...,3]*=np.clip(1.25-np.clip((no*.7+fi*.3-.76)*9,0,1)*(1.1 if n not in('chiclete','passo') else .2),0,1); a[...,:3]=a[...,:3]*.90+np.array([18,17,14]); return Image.fromarray(np.clip(a,0,255).astype(np.uint8),'RGBA')
TAU_=2*math.pi
def adesivos(): im=Image.new('RGBA',(2048,2048),(128,126,120,0)); [im.paste(desenha(n),v[:2]) for n,v in Dd.items()]; im.save(SAI+'T_trem_adesivo_cor.png')
def letreiro():
    """matriz de pontos âmbar 150 x 20"""
    im=Image.new('L',(174,22),0); ImageDraw.Draw(im).text((87,11),'PRÓXIMA: GRAJAÚ   21:47',font=F(17,'Bold'),fill=255,anchor='mm'); a=np.asarray(im)>105; o=np.zeros((22*12,174*12,3),np.float32); y,x=np.mgrid[0:12,0:12]-5.5; b=np.clip(1.25-(np.hypot(x,y)/4.4)**4,0,1); g=np.random.default_rng(3); 
    for i in range(22):
        for j in range(174): v=(1. if a[i,j] else .035)*(g.uniform(.86,1)); v=v*.05 if (j,i) in ((41,9),(120,14)) else v; o[i*12:i*12+12,j*12:j*12+12]=b[...,None]*v*np.array([255,138,20])
    Image.fromarray(o.astype(np.uint8)).resize((2048,256),3).save(SAI+'T_trem_letreiro_luz.jpg',quality=94)
def riscos():
    """vidro da janela: quatro casas de 1024 com risco de chave, poeira, dedo e pano; alfa = quanto o risco tampa"""
    N=2048; g=np.random.default_rng(21); E=1; r=Image.new('L',(N,N),0); d=ImageDraw.Draw(r); 
    for cx in (0,1):
        for cy in (0,1):
            X,Y=cx*1024,cy*1024; pt=lambda:(X+g.uniform(20,1004),Y+g.uniform(20,1004))
            for _ in range(95): p=np.array(pt()); a=g.normal(.2,.7); L=g.uniform(10,240); v=np.array([math.cos(a),math.sin(a)]); q=[p+v*L*t+np.array([-v[1],v[0]])*g.normal(0,1.6) for t in np.linspace(0,1,6)]; q=[tuple(np.clip(k,[X+2,Y+2],[X+1021,Y+1021])) for k in q]; d.line(q,fill=int(g.uniform(20,95)),width=1)
            for t in ('LU+NEI','LÉO 09','BIA','GRAJAÚ','DÉ','ROSA','18H12','TÔ COM SONO')[cx*4+cy*2:cx*4+cy*2+1+(cx^cy)]:            # nome riscado com chave: três passadas tortas
                k=g.uniform(60,120); f=F(k,'Medium'); w=d.textlength(t,font=f); x,y=X+g.uniform(40,max(60,960-w)),Y+g.uniform(260,900); q=Image.new('L',(N,N),0); e=ImageDraw.Draw(q)
                xx_=x
                for ch in t:
                    xx_+=d.textlength(ch,font=f)*.56
                    c_=Image.new('L',(int(k*1.6),int(k*1.8)),0); ImageDraw.Draw(c_).text((k*.8,k*.9),ch,font=F(k*g.uniform(.88,1.14),'Medium'),fill=255,anchor='mm'); c_=c_.rotate(g.uniform(-13,13),resample=3); q.paste(255,(int(xx_-k*.8),int(y-k*1.25+g.uniform(-.10,.10)*k)),c_); xx_+=d.textlength(ch,font=f)*.56
                q=q.rotate(g.uniform(-9,9),center=(x+w/2,y-k/3),resample=3); yy,xx=np.mgrid[0:N,0:N]; hach=np.clip(np.sin((xx*.5+yy*g.uniform(.5,1.4))*.95+np.sin(yy*.05)*2)*1.2+.35,0,1); borda_=np.asarray(q.filter(ImageFilter.FIND_EDGES).filter(ImageFilter.MaxFilter(3)),np.float32)*.8
                m=np.maximum(np.asarray(q,np.float32)*hach*.75,borda_)*(g.random((N,N))>.2); r=Image.fromarray(np.maximum(np.asarray(r,np.float32),m).astype(np.uint8)); d=ImageDraw.Draw(r)
    a=np.asarray(r.filter(ImageFilter.GaussianBlur(.6)),np.float32)/255; no=lambda k,s_=0:np.asarray(Image.fromarray((np.random.default_rng(k+s_).random((k,k))*255).astype(np.uint8)).resize((N,N),3),np.float32)/255; y=(np.mgrid[0:N,0:N][0]%1024)/1024; su=np.clip(no(40)*.5+no(160)*.3+no(12)*.4-.52,0,1); borda=np.clip((y-.86)/.14,0,1)*.16+np.clip((.05-y)/.05,0,1)*.10; pano=np.clip(np.sin((np.mgrid[0:N,0:N][1]*.4+np.mgrid[0:N,0:N][0])*.035+no(20)*5)-.5,0,1)*.05; al=np.clip(.035+su*.17+borda*(.5+no(90))+pano*no(8)+a*.80,0,.95); c=np.stack([168+60*a,166+62*a,156+70*a],-1); o=np.dstack([c,al*255]); Image.fromarray(np.clip(o,0,255).astype(np.uint8),'RGBA').save(SAI+'T_trem_vidro_cor.png')
if __name__=='__main__': os.makedirs(SAI,exist_ok=True); folha(); adesivos(); letreiro(); riscos()
