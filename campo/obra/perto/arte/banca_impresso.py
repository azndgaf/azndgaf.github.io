# Impressos da banca: oito capas, dois jornais e doze adesivos num atlas de 2048. Títulos de revista inventados (provisórios, o Marca batiza); jornal e adesivo são marcas nossas. Nenhuma pessoa real, nenhum título real.
import subprocess,random,math,os,re,numpy as np; from PIL import Image,ImageFilter
os.chdir(os.path.dirname(os.path.abspath(__file__))); R=random.Random(5); S=[]
def t(x,y,s,f,c,q,a='start',w=700,ex=''):
    if f==A: w=400
    S.append(f'<text x="{x}" y="{y}" font-family="{f}" font-size="{s}" font-weight="{w}" fill="{c}" text-anchor="{a}" {ex}>{q}</text>')
def r(x,y,w,h,c,ex=''): S.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" {ex}/>')
def c(x,y,q,k,ex=''): S.append(f'<circle cx="{x}" cy="{y}" r="{q}" fill="{k}" {ex}/>')
def p(d,k,ex=''): S.append(f'<path d="{d}" fill="{k}" {ex}/>')
A,B,E,F='Anton','Archivo Black','DM Sans','Caladea'
def capa(i,fundo,tit,tc,fam,tam,chs,des,sub=''):
    x,y=(i%4)*512,(i//4)*700; S.append(f'<svg x="{x}" y="{y}" width="512" height="700" viewBox="0 0 512 700">'); r(0,0,512,700,f'url(#g{i})'); S.append(f'<defs><linearGradient id="g{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{fundo[0]}"/><stop offset="1" stop-color="{fundo[1]}"/></linearGradient></defs>'); des()
    t(256,tam*.95+14,tam,fam,tc,tit,'middle',ex='textLength="468" lengthAdjust="spacingAndGlyphs"'); sub and t(24,tam*.95+42,18,E,tc,sub)
    t(488,tam*.95+42,17,E,tc,'nº '+str(R.randint(38,412))+' · R$ '+R.choice(('9,90','12,00','6,50','14,90')),'end')
    for X,Y,s,k,q,a in chs: t(X,Y,s,A if s>30 else E,k,q,a)
    r(398,620,92,60,'#fff'); X=406
    while X<482: w=R.choice((1.5,2,3,4)); r(X,626,w,42,'#111'); X+=w+R.choice((1.5,2.5,3.5))
    t(444,678,9,E,'#111','7 '+str(R.randint(100000,999999))+' '+str(R.randint(100000,999999)),'middle',400); S.append('</svg>')
def bolo():
    S.append('<ellipse cx="256" cy="560" rx="225" ry="48" fill="#e9e2d6"/><ellipse cx="256" cy="552" rx="205" ry="40" fill="#fff"/>'); p('M92 400 v130 a164 46 0 0 0 328 0 v-130 z','#7a3f1c'); p('M92 455 a164 46 0 0 0 328 0 v24 a164 46 0 0 1 -328 0 z','#f7dfae'); S.append('<ellipse cx="256" cy="400" rx="164" ry="50" fill="#3d1a0d"/>')
    p('M92 400 a164 50 0 0 0 328 0 q2 40 -14 44 q-16 2 -16 -18 q-10 40 -28 34 q-16 -6 -14 -22 q-16 60 -40 46 q-14 -10 -12 -30 q-22 40 -42 22 q-10 -10 -10 -24 q-26 48 -48 24 q-10 -12 -8 -30 q-24 30 -40 8 q-10 -16 -8 -26 q-14 26 -30 10 q-20 -20 -18 -38z','#3d1a0d'); p('M120 392 a140 38 0 0 1 180 -30','none','stroke="#a86a44" stroke-width="9" stroke-linecap="round" opacity=".7"')
    for k in range(9): a=k*.698; X,Y=256+118*math.cos(a),392+33*math.sin(a); c(X,Y-10,19,'#c4182a'); c(X-6,Y-17,5,'#ff9a90'); p(f'M{X} {Y-28} q10 -24 26 -28','none','stroke="#3c6a22" stroke-width="3"')
def carro():
    r(0,470,512,230,'#24262b'); [r(20+q*130,560,80,8,'#c9b04a') for q in range(4)]; S.append('<ellipse cx="256" cy="512" rx="226" ry="20" fill="#0c0d10"/>'); p('M36 470 q-4 -56 40 -66 l70 -14 q52 -58 120 -60 q86 -2 134 58 q66 6 78 40 q8 26 -2 44 z','#d8a21c'); p('M160 392 q44 -44 92 -46 v44 z','#1b2a3a'); p('M264 346 q66 0 104 42 l-104 2z','#1b2a3a'); p('M40 440 h430','none','stroke="#8a5f08" stroke-width="5"'); p('M70 410 q180 -26 390 4','none','stroke="#ffe08a" stroke-width="5" opacity=".8"')
    for X in(126,392): c(X,474,46,'#101113'); c(X,474,29,'#b9bdc2'); c(X,474,9,'#33363a'); [p(f'M{X} 474 L{X+27*math.cos(a*1.2566):.1f} {474+27*math.sin(a*1.2566):.1f}','none','stroke="#4a4e54" stroke-width="6"') for a in range(5)]
    c(462,432,12,'#fff3c4'); r(34,424,14,18,'#c42418')
def cruza():
    for i in range(10):
        for j in range(10): b=(i*7+j*5+i*j)%4==0; r(56+i*40,190+j*40,38,38,'#16202c' if b else '#fffdf4'); (not b) and R.random()<.55 and t(75+i*40,220+j*40,27,E,'#22466e',R.choice('AEIORSTLMNCDU'),'middle')
    S.append('<g transform="rotate(-38 380 520)">'); r(210,500,250,28,'#e8b81c'); p('M210 500 l-44 14 l44 14z','#e9cfa2'); p('M182 509 l-16 5 l16 5z','#222'); r(460,500,26,28,'#c9ccd0'); r(486,500,24,28,'#d8687a'); S.append('</g>')
def ceu():
    for _ in range(150): c(R.random()*512,R.random()*700,R.choice((.8,1.2,2.2)),'#fff',f'opacity="{R.uniform(.3,1):.2f}"')
    c(256,370,168,'none','stroke="#e8c464" stroke-width="3"'); c(256,370,130,'none','stroke="#e8c464" stroke-width="2"')
    for k in range(12): a=k*pi6; p(f'M{256+130*math.cos(a):.1f} {370+130*math.sin(a):.1f} L{256+168*math.cos(a):.1f} {370+168*math.sin(a):.1f}','none','stroke="#e8c464" stroke-width="2"'); a+=pi6/2; t(256+149*math.cos(a),379+149*math.sin(a),25,'DejaVu Sans','#f7e3a4','♈♉♊♋♌♍♎♏♐♑♒♓'[k]+'\ufe0e','middle',400)
    c(256,370,72,'#f2cf62'); c(284,352,64,'#2b1a4e'); [p('M%d %d l6 16 l17 1 l-13 11 l4 16 l-14 -9 l-14 9 l4 -16 l-13 -11 l17 -1z'%q,'#fff1bd') for q in((290,330),(320,372),(276,390))]
pi6=math.pi/6
def croche():
    for q,(X,Y,k) in enumerate(((165,400,'#d9486a'),(330,430,'#2f8f83'),(230,520,'#e9a92c'))):
        c(X,Y,92,k)
        for a in range(-7,8): p(f'M{X-90} {Y+a*11} Q{X} {Y+a*11-46} {X+90} {Y+a*11}','none',f'stroke="#fff" stroke-width="2.6" opacity=".30" clip-path="circle(92px at {X}px {Y}px)"')
        for a in range(-4,5): p(f'M{X+a*14} {Y-84} Q{X+a*14+44} {Y} {X+a*14-10} {Y+84}','none','stroke="#000" stroke-width="2" opacity=".16"')
    p('M80 610 L430 300','none','stroke="#e9dcc0" stroke-width="13" stroke-linecap="round"'); p('M410 600 L120 290','none','stroke="#c8a878" stroke-width="13" stroke-linecap="round"'); p('M300 500 q120 90 40 130 q-90 30 -190 0','none','stroke="#2f8f83" stroke-width="6"')
def bola():
    for k in range(7): r(0,180+k*75,512,75,('#2f7d32','#38903b')[k%2])
    c(256,470,190,'none','stroke="#e9f4e4" stroke-width="6"'); r(0,466,512,6,'#e9f4e4'); S.append('<ellipse cx="300" cy="560" rx="110" ry="22" fill="#143d17" opacity=".6"/>'); c(270,440,112,'#f4f3ee')
    P=lambda X,Y,q,g:p('M'+' L'.join(f'{X+q*math.cos(g+a*1.2566):.1f} {Y+q*math.sin(g+a*1.2566):.1f}' for a in range(5))+'z','#1b1c1f'); P(270,440,40,-1.57); [P(270+92*math.cos(-1.57+a*1.2566),440+92*math.sin(-1.57+a*1.2566),25,1.57+a*1.2566) for a in range(5)]; [p(f'M{270+40*math.cos(-1.57+a*1.2566):.1f} {440+40*math.sin(-1.57+a*1.2566):.1f} L{270+72*math.cos(-1.57+a*1.2566):.1f} {440+72*math.sin(-1.57+a*1.2566):.1f}','none','stroke="#1b1c1f" stroke-width="4"') for a in range(5)]; c(230,392,26,'#fff','opacity=".6"')
def tele():
    r(96,300,320,230,'#7a4a26','rx="18"'); r(116,320,220,186,'#101418','rx="26"'); r(126,330,200,166,'#46b7c9','rx="22"'); p('M126 440 q60 -60 100 -10 q50 -70 100 0 v66 h-200z','#f0a53a'); c(280,370,20,'#fff2b8'); [c(376,350+k*46,15,'#d8c8a4') for k in range(3)]; p('M200 300 L150 210 M300 300 L372 200','none','stroke="#c9ccd0" stroke-width="7" stroke-linecap="round"'); r(130,530,24,44,'#4a2a14'); r(358,530,24,44,'#4a2a14')
def tatu():
    S.append('<ellipse cx="256" cy="590" rx="190" ry="26" fill="#000" opacity=".25"/>'); p('M96 560 q0 -200 170 -210 q160 0 176 180 q4 40 -40 40 h-280z','#8a6a4a'); [p(f'M{150+k*48} {368+abs(k-2.2)*18} q-30 90 -6 200','none','stroke="#4e3822" stroke-width="7"') for k in range(6)]; p('M96 560 q-54 -8 -60 -60 q30 -46 76 -34z','#c49a72'); c(74,500,9,'#111'); c(71,497,3,'#fff'); p('M98 470 q-10 -44 16 -56 q14 26 10 50z','#c49a72'); r(170,556,40,44,'#c49a72','rx="14"'); r(330,556,40,44,'#c49a72','rx="14"'); p('M432 550 q60 10 66 -40','none','stroke="#8a6a4a" stroke-width="16" stroke-linecap="round"'); p('M90 420 q160 -120 330 -30 l-20 40 q-150 -70 -290 20z','#c8202c'); S.append('<ellipse cx="120" cy="240" rx="108" ry="48" fill="#fff" stroke="#111" stroke-width="4"/>'); p('M96 280 l-10 50 l40 -46z','#fff','stroke="#111" stroke-width="4"'); t(120,250,28,'Comic Relief','#111','Cadê a rua?','middle')
capa(0,('#fbeedd','#f0b98a'),'PANELADA','#b3161f',B,79,[(26,206,42,'#3d1a0d','BOLO DE FUBÁ',''),(26,236,22,'#3d1a0d','que não sola nunca',''),(26,650,34,'#7a1016','37 RECEITAS',''),(26,676,20,'#3d1a0d','com o que tem em casa','')],bolo,'receita que dá certo')
capa(1,('#c9d4dc','#eceff1'),'RODA PRESA','#b8101a',A,112,[(26,206,44,'#14161a','REBAIXOU, E AGORA?',''),(26,236,21,'#14161a','o que a vistoria olha primeiro',''),(26,640,38,'#ffd43a','MOTOR 1.0 QUE ANDA',''),(26,672,20,'#fff','comparativo de cinco usados','')],carro,'carro de quem trabalha')
capa(2,('#f6d02f','#ee8f1d'),'LETRA A LETRA','#12243c',B,51,[(26,170,34,'#12243c','LETRA GRANDE',''),(26,650,32,'#12243c','120 JOGOS NOVOS',''),(26,676,18,'#12243c','respostas no fim, sem espiar','')],cruza,'cruzadas e caça-palavras')
capa(3,('#1c1140','#4a2a78'),'SEU SIGNO','#f7e3a4',F,98,[(256,600,40,'#fff','A SEMANA DOS 12 SIGNOS','middle'),(26,650,24,'#f2cf62','amor, dinheiro',''),(26,676,24,'#f2cf62','e número da sorte','')],ceu,'previsão até domingo')
capa(4,('#fdf4ec','#f4d8cf'),'PONTO ALTO','#a3204a',F,90,[(26,206,40,'#5a1a30','TAPETE EM UM DIA',''),(26,236,20,'#5a1a30','gráfico em tamanho real',''),(26,660,34,'#5a1a30','18 PEÇAS PARA VENDER','')],croche,'crochê e tricô')
capa(5,('#17421c','#2f7d32'),'SEGUNDO TEMPO','#ffffff',A,80,[(26,212,46,'#ffe14a','A VÁRZEA EXPLICA',''),(26,242,21,'#fff','quem sai do campo de terra',''),(26,660,34,'#fff','TABELA DO BAIRRO','')],bola,'futebol sem gravata')
capa(6,('#e6206a','#ff8a3a'),'CAPÍTULO','#ffffff',B,84,[(26,206,42,'#ffe45a','QUEM MATOU O VIÚVO?',''),(26,236,21,'#fff','o resumo de todas as novelas',''),(26,640,34,'#fff','A VILÃ VOLTA',''),(26,672,20,'#fff','e volta sem memória','')],tele,'novela, resumo e bastidor')
capa(7,('#6cc3d8','#d9efe2'),'TATU TONTO','#e02a2a','Comic Relief',76,[(26,668,30,'#12243c','4 HISTÓRIAS NOVAS','')],tatu,'gibi · para todas as idades')
def coluna(x,y,w,h,k='#3b3a38'):
    Y=y
    while Y<y+h: r(x,Y,w*(R.uniform(.35,.8) if R.random()<.12 else R.uniform(.93,1)),1.5,k,'opacity=".75"'); Y+=4.6
def jornal(X,nome,fam,cor,man,sub,des):
    S.append(f'<svg x="{X}" y="1400" width="512" height="648" viewBox="0 0 512 648">'); r(0,0,512,648,'#dedacd'); t(256,58,54,fam,cor,nome,'middle',ex='textLength="470" lengthAdjust="spacingAndGlyphs"'); r(20,70,472,2,'#222'); t(22,86,11,F,'#333','São Paulo, terça-feira',w=400); t(490,86,11,F,'#333','R$ 4,00 · Edição da capital','end',400); r(20,92,472,1,'#222')
    for i,l in enumerate(man): t(22,136+i*42,40,fam if fam!=A else B,'#161616',l,ex=f'textLength="{468 if i<len(man)-1 else 300}" lengthAdjust="spacingAndGlyphs"')
    y=136+len(man)*42-20; t(22,y+8,15,F,'#333',sub,w=400); y+=22; S.append(f'<svg x="22" y="{y}" width="306" height="200" viewBox="0 0 306 200">'); des(); S.append('</svg>'); coluna(22,y+212,146,648-y-226); coluna(182,y+212,146,648-y-226); t(344,y+18,19,F,'#161616',R.choice(('Garoa volta','Feira muda de rua'))); t(344,y+40,19,F,'#161616','no fim de semana'); coluna(344,y+52,146,120); r(344,y+186,146,1,'#222'); t(344,y+208,19,F,'#161616','Ônibus terá'); t(344,y+230,19,F,'#161616','parada a menos'); coluna(344,y+242,146,648-y-256); S.append('</svg>')
def cidade():
    r(0,0,306,200,'#a9a69c'); Xx=0
    while Xx<306:
        w=R.randint(18,44); h=R.randint(50,160); q=R.randint(40,95); r(Xx,200-h,w,h,f'rgb({q},{q},{q-3})')
        for a in range(3,w-4,7):
            for b in range(6,h-6,9): R.random()<.4 and r(Xx+a,200-h+b,4,5,'#cfccbf')
        Xx+=w
def campo():
    r(0,0,306,200,'#8d8b82'); r(0,120,306,80,'#6b6a62'); p('M60 120 v-74 h186 v74','none','stroke="#efece0" stroke-width="5"'); [p(f'M{60+k*12} 46 V120','none','stroke="#d8d5c8" stroke-width=".8"') for k in range(16)]; [p(f'M60 {46+k*10} H246','none','stroke="#d8d5c8" stroke-width=".8"') for k in range(8)]; c(150,158,15,'#f4f2e8','stroke="#222" stroke-width="2"')
jornal(0,'Diário do Espigão','Caladea','#14243a',['Cratera na avenida','completa um ano'],'Vizinhos fazem bolo; prefeitura diz que estuda o caso',cidade); jornal(512,'O SUPLENTE',A,'#b3161f',['EMPATE COM','GOSTO DE NADA'],'Técnico elogia a entrega e pede paciência até o ano que vem',campo)
svg='<svg xmlns="http://www.w3.org/2000/svg" width="2048" height="2048">'+''.join(S)+'</svg>'; open('/tmp/p/i.svg','w').write(svg); subprocess.run(['rsvg-convert','/tmp/p/i.svg','-o','/tmp/p/i.png'],check=True); I=Image.open('/tmp/p/i.png').convert('RGB')
for k,n in enumerate('itororo vitrola geada barulho vai-cair madureira-preta cupim sao-tome tatame viva-voz panelaco segunda-feira'.split()):
    subprocess.run(['rsvg-convert','-w','512',f'../../../marca/logos/{n}.svg','-o','/tmp/p/l.png'],check=True); l=Image.open('/tmp/p/l.png').convert('RGBA'); a=l.size[1]/l.size[0]; cw,ch=250,int(min(210,250*a)); l=l.resize((cw,ch),Image.LANCZOS); bg=l.getpixel((6,6))[:3]; x,y=1024+(k%4)*256,1400+(k//4)*216; I.paste(bg,(x,y,x+256,y+216)); I.paste(l,(x+3,y+(216-ch)//2),l)
v=np.asarray(I).astype('f4')/255; g=np.random.default_rng(3); h,w=v.shape[:2]   # impressão: retícula leve, papel, sol
yy,xx=np.mgrid[:h,:w]; ret=.5+.5*np.sin((xx+yy)*1.9)*np.sin((xx-yy)*1.9); v=v*(.975+.05*ret[...,None]*(1-v)); v+=g.normal(0,.012,v.shape); des=np.zeros((h,w,1),'f4'); des[:1400]=.20
for i,f in enumerate((.12,.42,.2,.08,.5,.15,.3,.22)): des[(i//4)*700:(i//4)*700+700,(i%4)*512:(i%4)*512+512]=f
lum=v@np.array([.3,.59,.11],'f4'); v=v*(1-des)+(lum[...,None]*np.array([.78,.93,1.02],'f4')*.80+.14)*des; Image.fromarray((v.clip(0,1)*255).astype('u1')).save('banca_impresso.jpg',quality=88); print(os.path.getsize('banca_impresso.jpg')//1024,'KB')
