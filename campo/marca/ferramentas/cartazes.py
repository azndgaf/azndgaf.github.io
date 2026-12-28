"""Cartazes do Cine Curiango: 700 x 1.000 mm, saída 1.400 x 2.000. Filmes, elenco e frases inventados. python3 cartazes.py [1 2 3 4 5]"""
import sys,os,math,json,numpy as np,cv2,cairocffi as cairo
from PIL import Image
AQUI=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,AQUI+'/dinheiro'); os.environ.setdefault('LETRAS','/home/claude/fontes/ttf')
from nota import letra,mede
W,H,K=700,1000,4; SAI=(1400,2000); OUT=AQUI+'/../cinema'
hx=lambda h:tuple(int(h[i:i+2],16)/255 for i in(1,3,5))
class C(cairo.Context):
    def cor(c,h,a=1): c.set_source_rgba(*hx(h),a)
    def pol(c,P,h=None,a=1):
        for i,p in enumerate(P): (c.line_to if i else c.move_to)(*p)
        c.close_path()
        if h: c.cor(h,a); c.fill()
    def ret(c,x,y,w,h,k,a=1): c.rectangle(x,y,w,h); c.cor(k,a); c.fill()
    def bola(c,x,y,r,k,a=1): c.arc(x,y,r,0,7); c.cor(k,a); c.fill()
    def txt(c,t,f,h,x,y,k,anc='m',esp=0,larg=None,estica=None):
        """estica: largura exata, deformando a letra; larg: largura máxima, reduzindo"""
        c.cor(k); c.save()
        if estica: c.translate(x,y); c.scale(estica/mede(t,f,h,esp),1); letra(c,t,f,h,0,0,'m',esp,True)
        else: letra(c,t,f,h,x,y,anc,esp,True,larg)
        c.restore()
    def suave(c,P,fecha=True):
        n=len(P); g=lambda i:P[i%n] if fecha else P[max(0,min(n-1,i))]; c.move_to(*P[0])
        for i in range(n if fecha else n-1): a,b,d,e=g(i-1),g(i),g(i+1),g(i+2); c.curve_to(b[0]+(d[0]-a[0])/6,b[1]+(d[1]-a[1])/6,d[0]-(e[0]-b[0])/6,d[1]-(e[1]-b[1])/6,*d)
        if fecha: c.close_path()
    def forma(c,P,k): c.suave(P); c.cor(k); c.fill()
LG,OS,BC,JO='league-gothic-400-normal','oswald-600-normal','barlow-condensed-600-normal','jost-600-normal'
def rodape(c,y,k,elenco,ficha,idade,k2=None):
    c.txt(elenco,BC,15,350,y,k,esp=.14,larg=620)
    for i,l in enumerate(ficha): c.txt(l,BC,8.4,350,y+24+i*14,k2 or k,esp=.16,larg=600)
    c.txt(idade,BC,8.4,650,y+24+len(ficha)*14+4,k2 or k,'d',esp=.12); c.txt('CÓPIA DO CINE CURIANGO',BC,6.4,50,y+24+len(ficha)*14+4,k2 or k,'e',esp=.16)
def c1(c):   # túnel: um ponto de fuga e alguém que ficou
    c.ret(0,0,W,H,'#0d2a30'); fx,fy=392,432; cores=['#0d2a30','#12383c','#184a49','#215d56','#35735f','#5c8a62','#93a45f','#d0b254','#eebd4c','#f8dd8a']
    for i,k in enumerate(cores):
        t=(1-i/9.6)**1.9; w,h=560*t+16,640*t+18; x,y=fx-w*(.5+.06*t),fy-h*(.52); r=min(w,h)*.42
        c.new_sub_path(); c.arc(x+w-r,y+r,r,-math.pi/2,0); c.line_to(x+w,y+h); c.line_to(x,y+h); c.arc(x+r,y+r,r,math.pi,1.5*math.pi); c.close_path(); c.cor(k); c.fill() if i else c.new_path()
    # plataforma, faixa amarela e trilhos correm para a luz
    c.pol([(0,1000),(0,690),(fx-6,fy+9),(fx+1,fy+9),(330,1000)],'#091c21'); c.pol([(330,1000),(fx+1,fy+9),(fx+3,fy+9),(392,1000)],'#e9a92f'); c.pol([(392,1000),(fx+3,fy+9),(fx+9,fy+9),(700,870),(700,1000)],'#0b2227')
    for a,b in((470,484),(612,628)): c.pol([(a,1000),(fx+4.5,fy+10),(fx+5,fy+10),(b,1000)],'#7f9a8c')
    # quem espera: capa, mala e a sombra que chega antes
    c.pol([(214,742),(250,742),(60,1000),(-40,1000)],'#050f12'); s=1.0
    c.forma([(232,520),(246,528),(249,545),(243,560),(262,572),(270,610),(272,668),(262,676),(256,742),(240,744),(236,690),(230,744),(212,744),(209,676),(200,668),(204,608),(213,573),(226,561),(219,546),(221,528)],'#050f12'); c.pol([(204,522),(262,522),(250,514),(247,500),(222,500),(219,514)],'#050f12')
    c.ret(268,684,46,58,'#050f12'); c.rectangle(281,674,20,12); c.cor('#050f12'); c.set_line_width(4); c.stroke(); 
    g=cairo.LinearGradient(0,700,0,930); g.add_color_stop_rgba(0,*hx('#071a1f'),0); g.add_color_stop_rgba(1,*hx('#071a1f'),1); c.set_source(g); c.rectangle(0,700,W,300); c.fill()
    c.txt('A LINHA QUE',LG,96,350,122,'#f3e7c4',esp=.03,larg=600)
    c.txt('NÃO CHEGA',LG,150,350,898,'#f3e7c4',esp=.02,larg=600); c.txt('um filme de Nara Bittar',JO,14,652,152,'#e9a92f','d',esp=.04)
    rodape(c,932,'#f3e7c4','OTTO QUINTELA   DALVA SIQUEIRA   IVAN PRATA',['roteiro NARA BITTAR e CAIO FERRAÇO   fotografia L. AMPARO   som direto DITO REIS'],'12 ANOS','#9fb7a8')
def c2(c):   # o prédio inteiro escuro, menos uma janela; o fio do telefone desce e escreve
    c.ret(0,0,W,H,'#6d1019'); c.ret(70,0,560,1000,'#1a0a10'); r=np.random.RandomState(5)
    for j in range(11):
        for i in range(5):
            x,y=98+i*104,34+j*88; ac=(i,j)==(3,2); c.ret(x,y,80,62,'#2a1119' if not ac else '#f6c445'); c.ret(x,y+66,80,5,'#33141d')
            if not ac:
                q=r.rand(); c.ret(x+3,y+3,35,56,'#1f0c13'); c.ret(x+42,y+3,35,56,'#1f0c13')
                if q>.55: c.pol([(x+3,y+3),(x+77,y+3),(x+77,y+3+q*34),(x+3,y+3+q*34)],'#3a1620')
    x,y=98+3*104,34+2*88
    c.forma([(x+40,y+12),(x+50,y+18),(x+51,y+30),(x+46,y+37),(x+60,y+43),(x+66,y+62),(x+14,y+62),(x+20,y+43),(x+33,y+37),(x+28,y+29),(x+30,y+18)],'#1a0a10'); c.ret(x,y,80,62,'#1a0a10',0); c.rectangle(x-1.5,y-1.5,83,65); c.cor('#1a0a10'); c.set_line_width(5); c.stroke()
    c.set_line_cap(1); c.set_line_join(1)
    # fio enrolado: espiral ao longo de uma curva
    B=[(x+58,y+50),(x+96,y+120),(560,420),(470,470),(300,425),(150,455),(118,520),(200,566),(400,556),(566,610),(592,730),(520,812)]
    P=[]; n=len(B)
    for i in range(n-1):
        a,b,d,e=B[max(0,i-1)],B[i],B[i+1],B[min(n-1,i+2)]
        for t in np.linspace(0,1,120,endpoint=False): P.append([.5*((2*b[q])+(d[q]-a[q])*t+(2*a[q]-5*b[q]+4*d[q]-e[q])*t*t+(3*b[q]-a[q]-3*d[q]+e[q])*t**3) for q in(0,1)])
    P=np.array(P); d=np.gradient(P,axis=0); d/=np.linalg.norm(d,axis=1)[:,None]; s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; u=np.linspace(0,s[-1],9000); X=np.interp(u,s,P[:,0]); Y=np.interp(u,s,P[:,1]); dx=np.interp(u,s,d[:,0]); dy=np.interp(u,s,d[:,1]); am=np.clip(u/160,0,1)*np.clip((s[-1]-u)/60,0,1)*9.5; f=u/13*2*math.pi
    for lw,k in((9,'#1a0a10'),(4.6,'#f3e7d0')):
        c.set_line_width(lw)
        for i in range(0,len(u)): (c.line_to if i else c.move_to)(X[i]-dy[i]*am[i]*math.sin(f[i])+dx[i]*am[i]*.8*math.cos(f[i]),Y[i]+dx[i]*am[i]*math.sin(f[i])+dy[i]*am[i]*.8*math.cos(f[i]))
        c.cor(k); c.stroke()
    # o fone, pendurado
    c.save(); c.translate(500,826); c.rotate(-.5); c.new_path(); c.forma([(-74,-22),(-44,-30),(-30,-12),(0,-6),(30,-12),(44,-30),(74,-22),(76,8),(44,14),(34,8),(0,14),(-34,8),(-44,14),(-76,8)],'#f3e7d0'); c.restore()
    c.ret(0,872,W,128,'#6d1019'); c.txt('A DONA DO',OS,38,66,640,'#f6c445','e',esp=.10); c.save(); c.rectangle(0,872,W,128); c.restore()
    c.txt('504',LG,196,60,850,'#f3e7d0','e',esp=.02)
    rodape(c,912,'#f3e7d0','ZILDA AMPARO   TEODORO REIS   MIRA CASTILHO',['direção ELOÍ SARTORI   roteiro GIL MENDONÇA   montagem R. NAVARRO','baseado em uma assembleia de condomínio'],'14 ANOS','#e3a59a')
def guarda(c,x,y,r,k,g=0,claro=.10):
    P=[(x+r*math.cos(g+i*math.pi/4),y+r*math.sin(g+i*math.pi/4)) for i in range(8)]
    for i in range(8):
        a,b=P[i],P[(i+1)%8]; m=((a[0]+b[0])/2*.93+x*.07,(a[1]+b[1])/2*.93+y*.07); c.move_to(x,y); c.line_to(*a); c.curve_to(a[0]*.6+m[0]*.4,a[1]*.6+m[1]*.4,b[0]*.4+m[0]*.6,b[1]*.4+m[1]*.6,*b); c.close_path(); L=math.cos(g+(i+.5)*math.pi/4+2.2); q=hx(k); c.set_source_rgb(*[min(1,max(0,v*(1+.34*L)+claro*.12*L)) for v in q]); c.fill()
    c.bola(x,y,r*.045,'#101418')
def c3(c):   # guarda-chuvas vistos da janela do escritório
    c.ret(0,0,W,H,'#aebabb'); r=np.random.RandomState(12); ks=['#2c353c','#38434b','#23292f','#434f57','#303b40']
    L=[]
    for j in range(9):
        for i in range(6): L.append((i*142-20+(j%2)*70+r.uniform(-14,14),j*124-10+r.uniform(-14,14),r.uniform(70,84),ks[r.randint(5)],r.uniform(0,.78)))
    alvo=min(range(len(L)),key=lambda i:(L[i][0]-455)**2+(L[i][1]-372)**2)
    for i,(x,y,R,k,g) in enumerate(L): c.new_path(); c.set_source_rgba(.1,.14,.17,.22); c.arc(x+16,y+24,R*.94,0,7); c.fill()
    for i,(x,y,R,k,g) in enumerate(L):
        if i!=alvo and not(y>700): guarda(c,x,y,R,k,g)
    x,y,R,k,g=L[alvo]; guarda(c,x,y,R*1.12,'#d5301f',g)
    c.set_line_width(1.5); c.cor('#eef4f4',.5)
    for i in range(420): x,y,l=r.uniform(-60,760),r.uniform(-20,730),r.uniform(14,46); c.move_to(x,y); c.line_to(x-l*.22,y+l)
    c.stroke(); c.ret(0,722,W,278,'#d8dedb')
    c.txt('GAROA FINA',LG,128,350,896,'#23292f',estica=606); c.txt('ninguém olha para cima',JO,13,48,750,'#d5301f','e',esp=.10); c.txt('um filme de Mira Castilho',JO,13,652,750,'#23292f','d',esp=.04)
    rodape(c,924,'#23292f','IVAN PRATA   LÁZARA MONTEIRO   OTTO QUINTELA',['roteiro MIRA CASTILHO   fotografia T. BRANDÃO   música original QUARTETO MOOCA','filmado em onze dias de chuva e um de sol'],'10 ANOS','#59666b')
def c4(c):   # a feira: toldo, pirâmide de laranja, uma de óculos
    c.ret(0,0,W,H,'#f3b71c'); c.bola(350,400,262,'#f8d45a')
    y0=172
    for i in range(10):
        x=i*70; k='#d43c26' if i%2 else '#f8f0dc'; c.ret(x,0,70,y0,k); c.arc(x+35,y0,35,0,math.pi); c.cor(k); c.fill()
        c.ret(x,y0-26,70,26,'#000000',.07)
    R=52; n=5; base=690; sel=(2,1)
    for j in range(n):
        for i in range(n-j):
            x=350+(i-(n-1-j)/2)*R*2.02; y=base-R-j*R*1.74; c.bola(x,y,R,'#e8641b'); c.save(); c.arc(x,y,R,0,7); c.clip(); c.bola(x-14,y-16,R*.98,'#f2802a'); c.bola(x-22,y-26,R*.42,'#f79a45'); c.restore(); c.save(); c.translate(x+6,y-R*.62); c.rotate(.5+i); c.pol([(-6,0),(0,-3),(6,0),(0,3)],'#3c6b2c'); c.restore()
            if (i,j)==sel:
                c.new_path(); c.set_line_width(5); c.cor('#1c1714'); c.move_to(x-44,y-6); c.line_to(x+44,y-6); c.stroke()
                for q in(-1,1): c.new_path(); c.arc(x+q*20,y-3,16,0,math.pi); c.close_path(); c.cor('#1c1714'); c.fill(); c.pol([(x+q*20-9,y),(x+q*20-3,y),(x+q*20-8,y+7),(x+q*20-11,y+5)],'#6d6158')
    c.ret(60,690,580,16,'#7a3f1d'); c.ret(60,706,580,60,'#96542a')
    for i in range(7): c.ret(60+i*84,706,3,60,'#7a3f1d')
    c.pol([(500,626),(606,612),(616,682),(510,696)],'#f8f0dc'); c.save(); c.translate(558,655); c.rotate(-.13); c.txt('LEVA 6',OS,17,0,-2,'#1c1714'); c.txt('PAGA 7','kalam-700-normal',13,0,20,'#d43c26'); c.restore()
    c.ret(0,766,W,234,'#d43c26'); c.txt('DOMINGO',LG,92,54,872,'#f8f0dc','e',esp=.02); w=mede('DOMINGO',LG,92,.02); c.txt('DE FEIRA',LG,92,54+w+26,872,'#f3b71c','e',esp=.02,larg=592-w-26)
    rodape(c,908,'#f8f0dc','DALVA SIQUEIRA   DITO REIS   ZILDA AMPARO',['uma comédia de CAIO FERRAÇO   roteiro IRMÃS SARTORI   figurino G. NAVARRO','a família chega às sete. o peixe, às seis.'],'LIVRE','#fbd2a6')
def c5(c):   # as bandeirinhas são os dentes
    c.ret(0,0,W,H,'#141436'); r=np.random.RandomState(8)
    for i in range(90): c.bola(r.uniform(0,W),r.uniform(0,300),r.uniform(.5,1.6),'#e9e2c4',r.uniform(.2,.8))
    boca=[(40,400),(150,262),(350,214),(550,262),(660,400),(610,560),(470,672),(350,694),(230,672),(90,560)]; c.forma(boca,'#5e0f1a'); c.save(); c.suave(boca); c.clip(); g=cairo.RadialGradient(350,640,20,350,600,290); g.add_color_stop_rgba(0,*hx('#ffb52e'),1); g.add_color_stop_rgba(.22,*hx('#f0641e'),1); g.add_color_stop_rgba(.55,*hx('#a01c1c'),1); g.add_color_stop_rgba(1,*hx('#3a0912'),1); c.set_source(g); c.paint()
    # a fogueira e a roda de gente, lá no fundo da garganta
    c.forma([(350,520),(364,556),(384,574),(378,612),(350,626),(322,612),(318,578),(338,562)],'#ffe39a')
    for i,x in enumerate(range(196,520,27)):
        if 322<x<378: continue
        y=628+abs(x-350)*-.06; c.bola(x,y-34,6.5,'#1c0609'); c.forma([(x-9,y-26),(x+9,y-26),(x+11,y),(x+7,y+30),(x-7,y+30),(x-11,y)],'#1c0609')
    c.restore()
    def fio(P,n,cima,t0):
        P=np.array(P,float); T=np.linspace(0,1,n+1); B=lambda t:(1-t)**2*P[0]+2*t*(1-t)*P[1]+t*t*P[2]; ks=['#f4ecd2']*4+['#e7dcb8']
        for i in range(n):
            a,b=B(T[i]+.006),B(T[i+1]-.006); m=(a+b)/2; w=np.linalg.norm(b-a); d=(b-a)/w; nrm=np.array([-d[1],d[0]])*(1 if cima else -1); h=w*(1.35+t0*(1-abs(i-(n-1)/2)/(n/2))); p1,p2=a+nrm*h,b+nrm*h; v=m+nrm*h*.62; c.pol([a,b,p2,v,p1],ks[i%5]); c.pol([a,b,b+nrm*5,a+nrm*5],'#c9b98a')
        c.new_path(); c.set_line_width(3.2); c.cor('#0b0b20'); [(c.line_to if k else c.move_to)(*B(t)) for k,t in enumerate(np.linspace(0,1,60))]; c.stroke()
    fio([(52,392),(350,60),(648,392)],11,True,1.0); fio([(96,566),(350,820),(604,566)],10,False,.7)
    c.txt('NOITE DE',LG,64,350,118,'#ffb52e',esp=.10,larg=560) ; c.txt('QUERMESSE',LG,150,350,878,'#f4ecd2',estica=604)
    c.txt('a prenda é você',JO,14,350,150,'#f4ecd2',esp=.16); rodape(c,914,'#f4ecd2','MIRA CASTILHO   GIL MENDONÇA   TEODORO REIS',['direção LÁZARA MONTEIRO   maquiagem de efeito ELOÍ SARTORI   sanfona DITO REIS'],'16 ANOS','#a7a3c9')
def papel(im,sem,dobra):
    """impresso de verdade: tinta que não é chapada, meio-tom fino, dobra do correio, sol na borda e fita no canto"""
    r=np.random.RandomState(sem); h,w=im.shape[:2]; a=im.astype(np.float32)/255.; ru=lambda e:cv2.resize(r.randn(int(h/e)+3,int(w/e)+3).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)
    a=a*(1+.018*ru(3)+.02*ru(60))[...,None]; a=a*.955+.03*np.array([1,.96,.88],np.float32); yy,xx=np.mgrid[0:h,0:w].astype(np.float32); R=np.zeros((h,w),np.float32)+.5
    d=np.zeros((h,w),np.float32)
    for hor,p in dobra:
        q=(yy-h*p if hor else xx-w*p)+3*np.sin((xx if hor else yy)*.004+sem); v=np.exp(-(q/2.6)**2); lasc=np.clip(ru(4)-.75,0,1)*v; a=a*(1-.16*v)[...,None]+.13*np.exp(-((q-5)/5)**2)[...,None]*a; a=a*(1-lasc[...,None])+np.array([.93,.9,.84],np.float32)*lasc[...,None]; R+=.3*np.sign(q)*np.exp(-np.abs(q)/26)
    b=np.minimum(np.minimum(xx,w-xx),np.minimum(yy,h-yy)); s=np.exp(-b/(90+20*ru(200)))[...,None]*.16; a=a*(1-s)+(a.mean(2,keepdims=True)*.5+.5*np.array([.95,.9,.78],np.float32))*s; R+=.04*ru(120); G=np.full((h,w),.42,np.float32)+.05*ru(30); return np.clip(a,0,1),np.clip(R,0,1),np.clip(G,0,1)
FILMES=[('A Linha Que Não Chega','drama',c1,((1,.5),)),('A Dona do 504','suspense',c2,((1,.333),(1,.667))),('Garoa Fina','policial',c3,((1,.5),(0,.5))),('Domingo de Feira','comédia',c4,()),('Noite de Quermesse','terror',c5,((1,.5),))]
if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True)
    for n in [int(x) for x in sys.argv[1:]] or range(1,6):
        s=cairo.ImageSurface(cairo.FORMAT_RGB24,W*K,H*K); c=C(s); c.scale(K,K); FILMES[n-1][2](c); s.flush(); im=np.frombuffer(s.get_data(),np.uint8).reshape(H*K,W*K,4)[...,2::-1]; im=cv2.resize(im,SAI,interpolation=cv2.INTER_AREA); a,R,G=papel(im,n*7,FILMES[n-1][3])
        Image.fromarray((a*255+.5).astype(np.uint8)).save(f'{OUT}/cartaz-{n}.webp',quality=90,method=6); Image.fromarray((cv2.resize(np.dstack([R,G,np.ones_like(R)]),(700,1000),interpolation=cv2.INTER_AREA)*255).astype(np.uint8)).save(f'{OUT}/cartaz-{n}-dados.webp',quality=84,method=6); print(n,FILMES[n-1][0])
    json.dump(dict(unidade='mm',tamanho_mm=[700,1000],dados='R relevo (0,5 = plano; dobra do papel), G brilho',aviso='Filmes, elenco e frases inventados.',filmes=[dict(id=f'cartaz-{i+1}',titulo=t,genero=g,arte=f'cinema/cartaz-{i+1}.webp') for i,(t,g,_,_) in enumerate(FILMES)],sala=dict(titulo_na_marquise='maiúscula, sem til',troca='sextas, à tarde')),open(OUT+'/cinema.json','w'),ensure_ascii=False,indent=1)
