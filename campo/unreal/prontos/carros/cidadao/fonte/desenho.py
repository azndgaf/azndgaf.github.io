"""Mostradores, telas e símbolos do Cidadão, desenhados aqui (cairo). Letras: Barlow Condensed (OFL), as mesmas do jogo."""
import cairocffi as C, numpy as np, math, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
SAI=os.environ.get('CID_SAIDA','/tmp/cid/'); os.makedirs(SAI,exist_ok=True); R=os.path.abspath(__file__).split('/campo/')[0]+'/campo/filme/'
NOMES='farol lanterna desliga espelho esc partida casa volta avanca fone menu fonte alerta frio quente ponto zero ventoinha rosto rosto_pe pe pe_vidro desembaca ac recircula tras banco_e banco_d trava usb mais menos vol_mais vol_menos voz atende recusa cruzeiro res set modo buzina seta_e seta_d limpa_1 limpa_2 limpa_int esguicho luz_alta neblina porta_malas combustivel freio_mao airbag cinto_s'.split(); CASA={n:i for i,n in enumerate(NOMES)}
fonte=lambda t,p='SemiBold':ImageFont.truetype(R+f'BC-{p}.ttf',t)
def icone(n,T=128,E=4):
    """branco sobre transparente; traço de 7% do tamanho, com ponta gasta"""
    s=T*E; im=Image.new('L',(s,s),0); d=ImageDraw.Draw(im); u=s/100.; L=lambda *p,w=6:d.line([(x*u,y*u) for x,y in p],fill=255,width=int(w*u),joint='curve'); 
    def ci(x,y,r,w=0,a0=0,a1=360): b=[(x-r)*u,(y-r)*u,(x+r)*u,(y+r)*u]; d.ellipse(b,fill=255) if not w and a1-a0==360 else d.arc(b,a0,a1,fill=255,width=int(w*u)) if w else d.pieslice(b,a0,a1,fill=255)
    P=lambda *p:d.polygon([(x*u,y*u) for x,y in p],fill=255); t=lambda x,k=60,w='SemiBold',dy=0:d.text((50*u,(50+dy)*u),x,font=fonte(int(k*u),w),fill=255,anchor='mm'); re=lambda x0,y0,x1,y1,r=4,w=0:d.rounded_rectangle([x0*u,y0*u,x1*u,y1*u],r*u,fill=None if w else 255,outline=255 if w else None,width=int(w*u) if w else 1)
    def seta(x,y,g,k=16): a=math.radians(g); P(*[(x+k*math.cos(a+b)*r,y+k*math.sin(a+b)*r) for b,r in ((0,1),(2.5,.95),(-2.5,.95))])
    def pessoa(): ci(38,28,8); L((40,42),(46,64),(66,64),(72,84),w=9)
    if n in('farol','luz_alta','neblina'):
        P((52,24),(66,24),(80,34),(84,50),(80,66),(66,76),(52,76)); [L((44,y),(14,y+(8 if n!='luz_alta' else 0)),w=6) for y in (28,42,56,70)]
        if n=='neblina': L((30,20),(24,34),(34,48),(24,62),(32,86),w=5)
    elif n=='lanterna': ci(50,50,13,6); [L((50+20*c,50+20*q),(50+34*c,50+34*q),w=6) for c,q in ((math.cos(a),math.sin(a)) for a in np.arange(8)*math.pi/4)]
    elif n in('desliga','zero'): t('O' if n=='desliga' else '0',62)
    elif n=='espelho': re(18,30,66,66,12,6); L((66,48),(84,48),(84,70)); 
    elif n=='esc': t('ESC',44,dy=-14); t('OFF',40,dy=22)
    elif n=='partida': t('LIGA',30,dy=-13); t('PARA',30,dy=15)
    elif n=='casa': P((50,18),(86,52),(74,52),(74,82),(26,82),(26,52),(14,52)); d.rectangle([43*u,58*u,57*u,82*u],fill=0)
    elif n in('volta','avanca'): s_=1 if n=='avanca' else -1; [P((50+s_*(x-14),24),(50+s_*(x+14),50),(50+s_*(x-14),76)) for x in (-12,16)]; L((50+s_*34,24),(50+s_*34,76),w=6)
    elif n in('fone','atende','recusa'):
        q=Image.new('L',(s,s),0); e=ImageDraw.Draw(q); e.arc([18*u,34*u,82*u,98*u],200,340,fill=255,width=int(13*u)); e.rounded_rectangle([14*u,46*u,34*u,66*u],5*u,fill=255); e.rounded_rectangle([66*u,46*u,86*u,66*u],5*u,fill=255); q=q.rotate({'fone':50,'atende':50,'recusa':0}[n]); im.paste(q,(0,0),q)
    elif n=='menu': [re(18,y,82,y+9,4) for y in (26,46,66)]
    elif n=='fonte': t('FONTE',34)
    elif n=='alerta': L((50,14),(90,82),(10,82),(50,14),(90,82),w=6); L((50,36),(71,71),(29,71),(50,36),(71,71),w=5)
    elif n=='frio': [L((50-34*math.cos(a),50-34*math.sin(a)),(50+34*math.cos(a),50+34*math.sin(a)),w=6) for a in (0,math.pi/3,2*math.pi/3)]
    elif n=='quente': [L((x,82),(x-9,64),(x+9,42),(x,20),w=6) for x in (28,50,72)]
    elif n=='ponto': ci(50,50,13)
    elif n=='ventoinha':
        for a in np.arange(4)*math.pi/2+.4: ci(50+20*math.cos(a),50+20*math.sin(a),15)
        d.ellipse([42*u,42*u,58*u,58*u],fill=0); ci(50,50,5)
    elif n in('rosto','rosto_pe','pe','pe_vidro'):
        pessoa()
        if n in('rosto','rosto_pe'): L((92,34),(64,34),w=6); seta(62,34,180)
        if n in('pe','rosto_pe','pe_vidro'): L((94,60),(88,76),w=6); seta(86,84,110,13)
        if n=='pe_vidro': L((56,12),(78,12),(90,34),w=5)
    elif n in('desembaca','tras'):
        L(*(((16,78),(24,26),(50,20),(76,26),(84,78),(50,72),(16,78),(24,26)) if n=='desembaca' else ((16,24),(84,24),(84,78),(16,78),(16,24),(84,24))),w=5); [L((x,68),(x-6,58),(x+6,46),(x,34),w=5) for x in (36,50,64)]
    elif n=='ac': t('A/C',58)
    elif n=='recircula': L((14,68),(20,46),(36,42),(44,28),(68,28),(80,44),(88,50),(88,68),(14,68),w=5); L((40,56),(62,56),w=5); seta(38,56,180,11)
    elif n in('banco_e','banco_d'): f=(lambda x:x) if n=='banco_e' else (lambda x:100-x); L((f(28),20),(f(38),62),(f(72),62),(f(72),80),w=11); [L((f(x),50),(f(x-4),40),(f(x+4),30),(f(x),18),w=5) for x in (56,72)]
    elif n=='trava': re(24,46,76,84,6); d.arc([32*u,16*u,68*u,64*u],180,360,fill=255,width=int(8*u))
    elif n=='usb': L((50,86),(50,14),w=6); seta(50,14,-90,12); L((50,66),(28,50),(28,38),w=6); ci(28,34,7); L((50,56),(72,42),(72,34),w=6); re(65,22,79,36,1); ci(50,86,9)
    elif n in('mais','menos'): L((20,50),(80,50),w=12); n=='mais' and L((50,20),(50,80),w=12)
    elif n in('vol_mais','vol_menos'): P((10,40),(24,40),(42,24),(42,76),(24,60),(10,60)); L((56,50),(88,50),w=8); n=='vol_mais' and L((72,34),(72,66),w=8)
    elif n=='voz': re(38,14,62,58,12); d.arc([26*u,30*u,74*u,74*u],0,180,fill=255,width=int(6*u)); L((50,74),(50,88)); L((34,88),(66,88))
    elif n=='cruzeiro': ci(50,56,32,6,150,390); L((50,56),(70,38),w=6); seta(88,30,-45,10)
    elif n=='res': t('RES',46,dy=-16); t('+',50,dy=22)
    elif n=='set': t('SET',46,dy=-16); t('–',50,dy=20)
    elif n=='modo': t('MODO',36)
    elif n=='buzina': P((16,40),(30,40),(66,20),(66,80),(30,60),(16,60)); L((76,34),(84,50),(76,66),w=6)
    elif n in('seta_e','seta_d'): f=(lambda x:x) if n=='seta_e' else (lambda x:100-x); P((f(10),50),(f(46),18),(f(46),36),(f(88),36),(f(88),64),(f(46),64),(f(46),82))
    elif n.startswith('limpa'): t({'limpa_1':'LO','limpa_2':'HI','limpa_int':'INT'}[n],54)
    elif n=='esguicho': L((14,74),(28,40),(72,40),(86,74),(14,74),w=5); L((50,66),(50,24),w=5); [ci(x,y,4) for x,y in ((38,22),(30,30),(62,22),(70,30))]
    elif n=='porta_malas': L((8,62),(26,60),(36,44),(60,44),(70,58),w=6); L((62,42),(88,20),w=6); L((14,72),(86,72),w=6)
    elif n=='combustivel': re(24,20,62,82,4); d.rectangle([32*u,28*u,54*u,46*u],fill=0); L((62,40),(76,44),(76,70),(84,70),(84,38),(74,26),w=5); L((18,84),(68,84),w=6)
    elif n=='freio_mao': ci(50,50,26,6); [ci(50,50,40,5,a,a+80) for a in (140,-40)]; t('P',40)
    elif n=='airbag': ci(34,26,9); L((34,40),(36,66),(62,66),(70,84),w=9); ci(66,46,16,5)
    elif n=='cinto_s': ci(50,22,10); re(34,36,66,80,8,6); L((62,38),(38,78),w=6)
    return im.resize((T,T),Image.LANCZOS)
def simbolos():
    T=128; al=np.zeros((1024,1024),np.float32); g=np.random.default_rng(4)
    for n,i in CASA.items():
        l,c=divmod(i,8); a=np.asarray(icone(n),np.float32)/255; m=np.asarray(Image.fromarray((g.random((12,12))*255).astype(np.uint8)).resize((T,T),Image.BICUBIC),np.float32)/255; uso={'vol_mais':.55,'vol_menos':.5,'avanca':.45,'ac':.5,'casa':.35,'alerta':.12}.get(n,.10); a=a*np.clip(1.15-np.clip((m-(1-uso))*3.2,0,1),0,1); al[l*T:l*T+T,c*T:c*T+T]=a[:T,:T]
    al=np.clip(al,0,1); o=np.zeros((1024,1024,4),np.uint8); o[...,:3]=(222,224,220); o[...,3]=al*255; r,c=divmod(CASA['quente'],8); o[r*T:r*T+T,c*T:c*T+T,:3]=(235,70,48); r,c=divmod(CASA['frio'],8); o[r*T:r*T+T,c*T:c*T+T,:3]=(90,150,235); r,c=divmod(CASA['recusa'],8); o[r*T:r*T+T,c*T:c*T+T,:3]=(225,60,45); r,c=divmod(CASA['atende'],8); o[r*T:r*T+T,c*T:c*T+T,:3]=(80,200,95)
    Image.fromarray(o).save(SAI+'T_cid_simbolo_cor.png'); return o
def relogio(rot,maior,unid,red=None,peq=None,num=None):
    """um mostrador de 1024: escala de 270 graus a partir de 225; embaixo, uma escala pequena de 100"""
    E=2; s=1024*E; im=Image.new('RGB',(s,s),(9,10,11)); d=ImageDraw.Draw(im); c=s/2; W=(226,229,226); V=(226,52,38); AZ=(70,120,190)
    for i in range(60): k=int(9+7*(1-i/60)); d.ellipse([c-c*(1-i/60),c-c*(1-i/60),c+c*(1-i/60),c+c*(1-i/60)],fill=(k,k+1,k+2)) if i%6==0 else None
    pt=lambda r,g:(c+r*c*math.cos(math.radians(g)),c-r*c*math.sin(math.radians(g)))
    d.arc([c*.055,c*.055,c*1.945,c*1.945],135,405,fill=AZ,width=int(5*E)); n=maior*num
    for i in range(n+1):
        g=225-270*i/n; M=i%num==0; m=not M and num%2==0 and i%(num//2)==0; v=i/n; cor=V if red and v>=red-1e-6 else W; d.line([pt(.925,g),pt(.925-(.115 if M else .085 if m else .055),g)],fill=cor,width=int((9 if M else 5 if m else 3)*E))
        if M: x=pt(.715,g); d.text(x,rot[i//num],font=fonte(int((104 if len(rot)<11 else 88)*E),'SemiBold'),fill=cor,anchor='mm')
    if red: d.arc([c*.075,c*.075,c*1.925,c*1.925],-225+270*red,45,fill=V,width=int(14*E))
    d.text((c,c*.72),unid,font=fonte(46*E,'Medium'),fill=(150,154,152),anchor='mm')
    cy=c+.573*c                                             # o relógio pequeno: 140 a 40 graus
    q=lambda r,g:(c+r*c*math.cos(math.radians(g)),cy-r*c*math.sin(math.radians(g))); d.arc([c-.36*c,cy-.36*c,c+.36*c,cy+.36*c],-140,-40,fill=(120,124,122),width=int(4*E))
    for i in range(9): g=140-100*i/8; d.line([q(.36,g),q(.30 if i%4 else .27,g)],fill=V if (peq=='comb' and i==0) or (peq=='temp' and i==8) else W,width=int((6 if i%4==0 else 3)*E))
    a,b=('E','F') if peq=='comb' else ('C','H'); d.text(q(.34,158),a,font=fonte(50*E),fill=V if peq=='comb' else W,anchor='mm'); d.text(q(.34,22),b,font=fonte(50*E),fill=W if peq=='comb' else V,anchor='mm')
    if peq=='comb': ic=icone('combustivel',64*E,2); im.paste(Image.new('RGB',ic.size,W),(int(c-32*E),int(cy+.10*c)),ic)
    else: d.text((c,cy+.17*c),'°C',font=fonte(56*E),fill=W,anchor='mm')
    return im.resize((1024,1024),Image.LANCZOS)
def mostrador():
    im=Image.new('RGB',(2048,1024)); im.paste(relogio([str(k) for k in range(0,221,20)],11,'km/h',peq='comb',num=4),(0,0)); im.paste(relogio([str(k) for k in range(9)],8,'x1000 rpm',red=6.75/8,peq='temp',num=4),(1024,0)); a=np.asarray(im).astype(np.float32); g=np.random.default_rng(2); p=np.zeros((1024,2048),np.float32); [p.__setitem__((g.integers(0,1024),g.integers(0,2048)),g.uniform(.3,1)) for _ in range(900)]; p=np.asarray(Image.fromarray((p*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.8)),np.float32)/255; b=a+p[...,None]*90; Image.fromarray(np.clip(b,0,255).astype(np.uint8)).save(SAI+'T_cid_mostrador_cor.jpg',quality=94); e=a.copy(); e[a.max(-1)<60]=0; Image.fromarray(np.clip(e,0,255).astype(np.uint8)).save(SAI+'T_cid_mostrador_luz.jpg',quality=92)
def tela():
    """1024 x 1024: em cima o rádio (1024 x 576), embaixo à esquerda o visor do painel (448 x 410)"""
    im=Image.new('RGB',(1024,1024),(0,0,0)); d=ImageDraw.Draw(im); W=(232,236,238); C1=(120,130,140); AZ=(64,146,214); T=lambda x,y,t,k,c=W,a='lm',p='SemiBold':d.text((x,y),t,font=fonte(k,p),fill=c,anchor=a)
    for y in range(576): d.line([(0,y),(1024,y)],fill=(int(8+14*y/576),int(12+20*y/576),int(20+30*y/576)))
    d.rectangle([0,0,1024,56],fill=(5,8,13)); T(28,28,'21:47',38); T(996,28,'22°C',34,a='rm'); T(512,28,'RÁDIO',30,C1,'mm'); ic=icone('fone',34,4); im.paste(Image.new('RGB',ic.size,(110,120,130)),(860,11),ic)
    T(60,150,'FM 1',34,AZ); T(60,250,'94,3',150); T(368,276,'MHz',44,C1); T(60,350,'Rádio Garoa',46); T(60,398,'Samba de fim de noite',36,C1,p='Medium')
    g=np.random.default_rng(8); [d.rectangle([600+i*20,330-int(h),612+i*20,330],fill=AZ if i%5 else (120,190,240)) for i,h in enumerate(30+150*np.abs(np.sin(np.arange(18)*.7)+g.normal(0,.25,18))/1.6)]
    for i,(a,b) in enumerate((('1','89,1'),('2','94,3'),('3','97,7'),('4','101,5'),('5','105,1'))): x=28+i*196; d.rounded_rectangle([x,452,x+184,544],12,fill=(28,72,112) if i==1 else (20,30,42)); T(x+20,498,a,34,C1); T(x+106,498,b,46,a='mm')
    X,Y=0,614; d.rectangle([X,Y,X+448,Y+410],fill=(4,6,8)); T(224,Y+44,'21:47',56,a='mm'); d.line([(30,Y+82),(418,Y+82)],fill=(50,58,66),width=3); T(224,Y+150,'P',120,AZ,'mm'); T(30,Y+236,'Média',36,C1); T(418,Y+236,'7,9 km/L',40,a='rm'); T(30,Y+290,'Trip A',36,C1); T(418,Y+290,'312,6',40,a='rm'); d.line([(30,Y+326),(418,Y+326)],fill=(50,58,66),width=3); T(224,Y+366,'148 207 km',48,a='mm')
    im.save(SAI+'T_cid_tela_luz.jpg',quality=94)
if __name__=='__main__': simbolos(); mostrador(); tela(); im=Image.open(SAI+'T_cid_simbolo_cor.png'); f=Image.new('RGB',im.size,(30,30,32)); f.paste(im,(0,0),im); f.save('/tmp/cid/ver_simbolo.jpg')
