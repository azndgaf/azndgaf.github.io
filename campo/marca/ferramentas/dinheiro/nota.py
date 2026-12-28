"""Cédulas do Tesouro da Garoa. Monta em 24 px/mm na memória e só grava em 1.024 px de largura. `python3 nota.py 200`"""
import sys,math,os,json,numpy as np,cv2,cairocffi as cairo
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
from talho import *; import figuras as F
S=24; W,H=156,66; PW,PH=W*S,H*S; FT=os.environ.get('LETRAS','/home/claude/fontes/ttf')
# ------------------------------------------------ pena
def tela(): s=cairo.ImageSurface(cairo.FORMAT_A8,PW,PH); c=cairo.Context(s); c.scale(S,S); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); return s,c
def le(s): s.flush(); return np.ndarray((PH,s.get_stride()),np.uint8,bytes(s.get_data()))[:,:PW].astype(np.float32)/255.
def linha(c,P,l): 
    c.set_line_width(l); c.move_to(*P[0])
    for p in P[1:]: c.line_to(*p)
    c.stroke()
_f={}
def fonte(n):
    if n not in _f: t=TTFont(f'{FT}/{n}.ttf'); _f[n]=(t,t.getGlyphSet(),t.getBestCmap(),t['head'].unitsPerEm,t['hmtx'])
    return _f[n]
def mede(t,n,h,esp=0): T,g,cm,u,hm=fonte(n); k=h/alt(n); return sum(hm[cm[ord(a)]][0]*k+esp*h for a in t)-esp*h
def alt(n):
    from fontTools.pens.boundsPen import BoundsPen
    T,g,cm,u,hm=fonte(n); b=BoundsPen(g); g[cm[ord('H')]].draw(b); return b.bounds[3]
def letra(c,t,n,h,x,y,anc='m',esp=0,cheio=True,larg=None):
    """y é a linha de base, em mm; h a altura da maiúscula"""
    T,g,cm,u,hm=fonte(n); 
    if larg and mede(t,n,h,esp)>larg: h*=larg/mede(t,n,h,esp)
    k=h/alt(n); w=mede(t,n,h,esp); x-={'m':w/2,'e':0,'d':w}[anc]
    for a in t:
        p=DecomposingRecordingPen(g); g[cm[ord(a)]].draw(p); c.save(); c.translate(x,y); c.scale(k,-k); c.new_path(); q=(0,0)
        for op,v in p.value:
            if op=='moveTo': c.move_to(*v[0]); q=v[0]
            elif op=='lineTo': c.line_to(*v[0]); q=v[0]
            elif op=='curveTo': c.curve_to(*v[0],*v[1],*v[2]); q=v[2]
            elif op=='qCurveTo':
                v=list(v)
                if v[-1] is None: v[-1]=((v[0][0]+v[-2][0])/2,(v[0][1]+v[-2][1])/2); c.move_to(*v[-1]); q=v[-1]
                for i in range(len(v)-1):
                    a1=v[i]; b=v[-1] if i==len(v)-2 else ((v[i][0]+v[i+1][0])/2,(v[i][1]+v[i+1][1])/2)
                    c.curve_to(q[0]+2/3*(a1[0]-q[0]),q[1]+2/3*(a1[1]-q[1]),b[0]+2/3*(a1[0]-b[0]),b[1]+2/3*(a1[1]-b[1]),*b); q=b
            else: c.close_path()
        c.restore(); c.fill() if cheio else c.stroke(); x+=hm[cm[ord(a)]][0]*k+esp*h
    return h
# ------------------------------------------------ guilhochê
def roseta(c,x,y,R,k,am,n,l,torce=.0,ac=1.,vol=1):
    for i in range(n):
        u=i/(n-1); P=[]
        for t in np.linspace(0,2*np.pi*vol,1100):
            r=R*(.34+.66*u)*(1+am*(1-.45*u)*math.sin(k*t+u*np.pi*2*torce)+.35*am*math.sin((k*2+1)*t-u*3)); P.append((x+r*math.cos(t),y+r*ac*math.sin(t)))
        linha(c,P,l)
def trama(c,n,am,per,fase,incl,l,x0=0,x1=W,dy=None,am2=0,per2=30):
    dy=dy or (H+20)/n; X=np.linspace(x0,x1,420)
    for i in range(n):
        y0=-10+i*dy; Y=y0+am*np.sin(2*np.pi*X/per+fase+i*.11)+am2*np.sin(2*np.pi*X/per2-i*.07)+incl*(X-W/2); linha(c,list(zip(X,Y)),l)
def corda(c,x0,x1,y,h,per,l,n=6):
    X=np.linspace(x0,x1,int((x1-x0)*14))
    for i in range(n): f=2*np.pi*i/n; linha(c,[(x,y+h/2*math.sin(2*np.pi*x/per+f)*(1-.25*math.cos(4*np.pi*x/per))) for x in X],l)
# ------------------------------------------------ número de gravador: contorno, linha branca por dentro, miolo riscado, sombra
def mascara(f): s,c=tela(); f(c); return le(s)
def gravado(m,somb=(.55,.55),passo=.36,cheio=.62,claro=.16):
    b=(m>.5).astype(np.uint8); d=cv2.distanceTransform(b,cv2.DIST_L2,5)/S; ys=np.arange(PH,dtype=np.float32)[:,None]/S; g=np.where(b.any(1))[0]; t=np.clip((ys-g[0]/S)/((g[-1]-g[0])/S),0,1)
    f=np.abs((ys/passo)%1-.5)*2; lar=cheio-.30*np.sin(np.pi*t); risco=np.clip((lar-f)*passo*S/2+.5,0,1)*np.ones((1,PW),np.float32)
    s=lambda a:np.clip(a*S+.5,0,1); A=np.clip(d*S,0,1)*s(claro-d); A=np.maximum(A,s(d-claro-.17)*risco)
    dx,dy=[int(v*S) for v in somb]; q=np.zeros_like(m)
    for i in range(1,dx+1): q=np.maximum(q,np.roll(np.roll(m,int(i*dy/dx),0),i,1))
    xs=np.arange(PW,dtype=np.float32)[None]/S; dg=np.abs(((xs+ys)/.24)%1-.5)*2; q=q*np.clip((.60-dg)*3+.5,0,1); fora=1-cv2.dilate(m,np.ones((5,5))); return np.maximum(A,q*fora)
# ------------------------------------------------ papel
def ruido(sem,s,h=PH,w=PW,oit=1):
    r=np.random.RandomState(sem); o=0;k=1.
    for i in range(oit): e=max(1,s/2**i); a=r.randn(max(2,int(h/e)+2),max(2,int(w/e)+2)).astype(np.float32); o=o+k*cv2.resize(a,(w,h),interpolation=cv2.INTER_CUBIC); k*=.55
    return o/np.std(o)
def papel(sem,cor):
    r=np.random.RandomState(sem); P=np.ones((PH,PW,3),np.float32)*np.array(cor,np.float32); P*=(1+.007*ruido(sem,160,oit=3)+.006*ruido(sem+1,9)+.004*ruido(sem+2,3))[...,None]
    s,c=tela(); 
    for i in range(900): x,y,a=r.uniform(0,W),r.uniform(0,H),r.uniform(0,6.28); l=r.uniform(.8,2.6); b=a+r.uniform(-.9,.9); c.set_line_width(r.uniform(.03,.06)); c.move_to(x,y); c.curve_to(x+l*.4*math.cos(a),y+l*.4*math.sin(a),x+l*.7*math.cos(b),y+l*.7*math.sin(b),x+l*math.cos(b),y+l*math.sin(b)); c.stroke()
    fib=le(s); P*=(1-.055*fib)[...,None]; fc=[]
    for q,k in(((.74,.30,.26),34),((.22,.36,.66),34),((.30,.55,.34),16)):
        s,c=tela()
        for i in range(k): x,y,a=r.uniform(0,W),r.uniform(0,H),r.uniform(0,6.28); l=r.uniform(1.6,3.2); b=a+r.uniform(-1.3,1.3); c.set_line_width(.085); c.move_to(x,y); c.curve_to(x+l*.4*math.cos(a),y+l*.4*math.sin(a),x+l*.7*math.cos(b),y+l*.7*math.sin(b),x+l*math.cos(b),y+l*math.sin(b)); c.stroke()
        m=le(s)*.55; P=P*(1-m[...,None])+np.array(q[::-1],np.float32)*m[...,None]
    return P
def tinge(P,A,cor,f=1.):
    """tinta transparente sobre o papel: multiplica"""
    c=np.array(cor[::-1],np.float32)/255.; 
    if c.ndim==1: c=c[None,None]
    return P*(1-(A*f)[...,None]*(1-c))
def iris(A,B,C=None):
    x=np.linspace(0,1,PW,dtype=np.float32)[None,:,None]; a,b=[np.array(q[::-1],np.float32)/255. for q in(A,B)]; s=lambda t:t*t*(3-2*t)
    if C is None: return a*(1-s(x))+b*s(x)
    d=np.array(C[::-1],np.float32)/255.; return np.where(x<.5,a*(1-s(np.clip(x*2,0,1)))+b*s(np.clip(x*2,0,1)),b*(1-s(np.clip(x*2-1,0,1)))+d*s(np.clip(x*2-1,0,1)))
def tinge_iris(P,A,cor,f=1.): return P*(1-(A*f)[...,None]*(1-cor))
def poe(A,x,y,fundo=None):
    o=np.zeros((PH,PW),np.float32); h,w=A.shape; X,Y=int(x*S),int(y*S); x0,y0=max(0,X),max(0,Y); x1,y1=min(PW,X+w),min(PH,Y+h); o[y0:y1,x0:x1]=A[y0-Y:y1-Y,x0-X:x1-X]; return o
def cola(A,B,hal): return A*(1-hal)+B
def halo(m,mm): return np.clip(cv2.GaussianBlur(cv2.dilate((m>.4).astype(np.float32),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(int(mm*S)|1,)*2)),(0,0),2),0,1)
# ------------------------------------------------ assinatura inventada: pena que corre, sem nome legível
TRACOS=[ # duas mãos bem diferentes, em caixa 0..100 x 0..40; traço de pena, não forma nome
 [[(2,30),(9,8),(15,2),(16,12),(10,30),(7,37),(14,27),(22,20),(24,27),(28,21),(31,27),(36,20),(37,27),(46,3),(43,2),(40,24),(43,28),(50,21),(55,21),(51,28),(58,24),(64,20),(66,27),(74,23),(88,19),(99,14)],[(14,35),(40,33),(72,31),(60,35),(38,38)]],
 [[(20,6),(8,4),(2,17),(10,27),(24,20),(30,6),(22,1),(18,16),(22,31),(31,28),(36,18),(38,27),(42,18),(45,27),(49,18),(53,26),(60,26),(71,7),(67,1),(61,17),(62,38),(55,39),(60,29),(78,23),(97,25)],[(66,12),(80,9),(92,11)]]]
def assina(c,sem,x,y,w,h):
    from scipy.interpolate import splprep,splev
    for t in TRACOS[sem%2]:
        p=np.array(t,float); q=p*[w/100,h/40]+[x,y-h*.75]; (tk,_)=splprep(q.T,s=0,k=min(3,len(q)-1)); X,Y=splev(np.linspace(0,1,1400),tk); dY=np.gradient(Y); l=.10+.22*np.clip(dY/(np.percentile(dY,97)+1e-9),0,1); l=np.convolve(np.pad(l,12,'edge'),np.ones(25)/25,'valid')
        for i in range(len(X)-1): c.set_line_width(l[i]); c.move_to(X[i],Y[i]); c.line_to(X[i+1],Y[i+1]); c.stroke()
MICRO='TESOURO DA GAROA · CÉDULA DE JOGO · SEM VALOR · '
ROM='old-standard-tt-700-normal'; CAP='playfair-display-700-normal'; NUM='bodoni-moda-700-normal'; ITA='old-standard-tt-400-italic'; SER='share-tech-400-normal' if os.path.exists(FT+'/share-tech-400-normal.ttf') else ROM
def micro(c,x0,x1,y,h=.62,n=ROM):
    u=mede(MICRO,n,h,.06); k=max(1,round((x1-x0)/u)); e=.06+((x1-x0)/k-u)/len(MICRO)/h
    for i in range(k): letra(c,MICRO,n,h,x0+i*(x1-x0)/k,y,'e',e)
def serie(v,sem): r=np.random.RandomState(sem*977+v); return ''.join(r.choice(list('ABCDEFGHJKLMNPRSTUVXZ'),2))+' '+'%09d'%r.randint(1e8,1e9)
def fundo_comum(P,n,lado):
    a,b,c3=n['iris']; Ic=iris(a,b,c3); Id=iris(c3,a,b)
    s,c=tela(); trama(c,150,2.4,47,.4,.05,.085,am2=1.1,per2=19); P=tinge_iris(P,le(s),Ic,.50)
    s,c=tela(); trama(c,150,3.1,61,2.1,-.09,.075,am2=.8,per2=23); P=tinge_iris(P,le(s),Id,.44)
    banho=.5+.5*np.sin(np.linspace(0,1,PW,dtype=np.float32)[None]*5+np.linspace(0,1,PH,dtype=np.float32)[:,None]*1.5); P=tinge_iris(P,np.ones((PH,PW),np.float32)*(.07+.08*banho),Ic); return P,Ic,Id
def abre(P,m,n,Pl,k=.62): q=cv2.GaussianBlur(m,(0,0),1.5)*k; return P*(1-q[...,None])+Pl*q[...,None]
def frente(n,sem=1):
    v=n['v']; esc=n['escura']; P=papel(100+v+sem,n['papel']); P,Ic,Id=fundo_comum(P,n,0)
    # janela da marca-d'água: papel limpo
    yy,xx=np.mgrid[0:PH,0:PW].astype(np.float32)/S; jan=np.clip((1-(((xx-126)/13.5)**2+((yy-33)/19)**2)**.5)*5,0,1); Pl=papel(100+v+sem,n['papel']); P=P*(1-.86*jan[...,None])+Pl*.86*jan[...,None]
    # rosetas
    s,c=tela(); roseta(c,86,31,25,12,.085,17,.10,1.0,.86); P=tinge(P,le(s),n['meia'],.80)
    s,c=tela(); roseta(c,86,31,16,18,.12,13,.10,-1.4,.86); P=tinge(P,le(s),n['meia2'],.85)
    s,c=tela(); roseta(c,126,33,16.5,24,.03,5,.09,.5,1.38); P=tinge(P,le(s)*(1-jan*.0),n['meia'],.5)
    # figura
    L,M,th,cM=F.garoa(61); L,M,cM=L[:,::-1],M[:,::-1],cM[:,::-1]; th=-th[:,::-1]; A=F.grava(L,M,th.copy(),sem=3); bx,by=5.5,4.2; fg=poe(A,bx,by); mk=poe(M,bx,by); hl=halo(mk,.5)
    # raios finos atrás da cabeça, somem na borda
    s,c=tela()
    for y in np.arange(1.6,64.6,.43): linha(c,[(0,y),(60,y)],.13)
    vg=np.clip((1-(((xx-30)/29)**2+((yy-34)/34)**2)**.5)*2.0,0,1); vg=vg*vg*(3-2*vg); fdo=np.clip((le(s)>.3)*1.,0,1).astype(np.float32); fdo=le(s)*vg
    # texto gravado
    tx=mascara(lambda c:(letra(c,'TESOURO DA GAROA',CAP,3.5,61.5,9.6,'e',.10),letra(c,n['nome'],CAP,2.5,61.5,49.6,'e',.16)))
    fin=mascara(lambda c:(letra(c,'A TESOUREIRA',ROM,.95,68.5,60.0,'m',.14),letra(c,'O GUARDA-LIVROS',ROM,.95,93,60.0,'m',.14),letra(c,'CÉDULA DE JOGO  ·  SEM VALOR  ·  NÃO TEM CURSO LEGAL',ROM,1.32,61.5,13.0,'e',.10),micro(c,60,150,2.35),micro(c,60,150,64.3),assina(c,40,61,56.4,14,3.6),assina(c,77,86,56.4,14,3.4)))
    s,c=tela(); linha(c,[(61.5,51.4),(103.5,51.4)],.16); linha(c,[(61.5,51.95),(103.5,51.95)],.07); reg=le(s)
    s,c=tela(); corda(c,2.4,57.6,63.4,1.7,3.1,.10,6); reg=np.maximum(reg,le(s))
    # marcas de tato
    s,c=tela()
    for i in range(n['tato']): linha(c,[(149.6,22.6+i*3.1),(153.2,22.6+i*3.1)],.55)
    tato=le(s)
    nm=mascara(lambda c:letra(c,str(v),NUM,20.5,85.5,41.6,'m',-.015)); P=abre(P,nm,n,Pl); big=gravado(nm)
    ink=cola(fdo,fg,hl); ink=np.maximum.reduce([ink,tx,fin*.95,reg,big,tato]); P=tinge(P,ink,esc,.95)
    # número que vira de verde para azul
    ovi=mascara(lambda c:letra(c,str(v),NUM,7.0,142.5,59.6,'m',-.01)); g=np.clip((xx-134)/17+.25*np.sin(yy*.9),0,1)[...,None]; cor=(np.array([70,104,18],np.float32)*(1-g)+np.array([128,72,16],np.float32)*g)/255.; P=P*(1-ovi[...,None]*(1-cor)*.93)
    # número de série
    se=serie(v,sem); sr=mascara(lambda c:(letra(c,se,SER,2.35,150,9.4,'d',.10),)); P=tinge(P,sr,(150,34,30),.9); s2=mascara(lambda c:(c.save(),c.translate(2.6,60),c.rotate(-math.pi/2),letra(c,se,SER,1.7,0,0,'e',.10),c.restore())); P=tinge(P,s2,esc,.85)
    # fio embutido e faixa
    fio=np.clip((.55-np.abs(xx-110.3))*S+.5,0,1); tr=((yy%7.2)<4.6).astype(np.float32); tf=mascara(lambda c:[(c.save(),c.translate(110.62,y),c.rotate(-math.pi/2),letra(c,'GAROA '+str(v),SER,.66,0,0,'e',.12),c.restore()) for y in np.arange(4.6,70,7.2)])
    P=P*(1-(fio*(.08+.38*tr))[...,None]*(1-np.array([.60,.62,.60],np.float32))); P=P*(1-(tf*tr*.55)[...,None])
    mapa=dict(relevo=np.clip(np.maximum.reduce([fg*1.0,big,tx,tato,fdo*.5]),0,1),brilho=np.maximum(ovi,fio*tr)); 
    wm=marca_dagua(n); mapa['agua']=wm; P=P*(1-.30*(wm-.5)*jan)[...,None]; return P,mapa
def marca_dagua(n):
    """só a cabeça, em claro e escuro do próprio papel"""
    x0,y0,x1,y1=n['cab']; L,M,th=n['bicho'](int(33/(y1-y0))); h,w=L.shape; p=int(h*.3); L,M=[cv2.copyMakeBorder(np.ascontiguousarray(a).astype(np.float32),p,p,p,p,cv2.BORDER_CONSTANT,value=v) for a,v in((L,.6),(M,0.))]; k=lambda a:a[p+int(y0*h):p+int(y1*h),p+int(x0*w):p+int(x1*w)]; L,M=k(L),k(M); h,w=L.shape; yy,xx=np.mgrid[0:h,0:w].astype(np.float32); vg=np.clip((1-(((xx/w-.5)/.56)**2+((yy/h-.5)/.56)**2)**.5)*3.2,0,1)
    T=np.clip(.5+(.62-L)*1.15,0,1); M=M*vg; T=cv2.GaussianBlur((T*M+.5*(1-M)).astype(np.float32),(0,0),3.2); o=np.full((PH,PW),.5,np.float32); x,y=int(126*S-w/2),int(33*S-h/2); a,b=max(0,y),max(0,x); o[a:y+h,b:x+w]=T[a-y:,b-x:][:PH-a,:PW-b]; return o
def verso(n,sem=1):
    v=n['v']; esc=n['escura2']; P=papel(300+v+sem,n['papel']); P,Ic,Id=fundo_comum(P,n,1); yy,xx=np.mgrid[0:PH,0:PW].astype(np.float32)/S
    s,c=tela(); roseta(c,29,27,24,14,.08,17,.10,1.2,.84); P=tinge(P,le(s),n['meia'],.80); s,c=tela(); roseta(c,29,27,14,20,.12,11,.10,-1.6,.84); P=tinge(P,le(s),n['meia2'],.85)
    # cena
    T,D,V=n['cena'](); cen=F.grava(T,V,D,passo=9.2,forca=.86,duplo=.62,sem=9,fino=.5)
    L,M,th=n['bicho'](n['alt']); A=F.grava(L,M,th,sem=4); bx,by=n['pos']; fg=poe(A,bx,by); mk=poe(M,bx,by); hl=halo(mk,.42); ink=cola(cen,fg,hl); som=np.exp(-(((xx-n['pe'][0])/n['pe'][2])**2+((yy-n['pe'][1])/1.5)**2)); ink=np.maximum(ink,som*.8*(1-mk)*(.55+.45*(np.abs((yy/.34)%1-.5)<.33)))
    tx=mascara(lambda c:(letra(c,'TESOURO DA GAROA',CAP,2.5,5.5,8.2,'e',.10,larg=48),letra(c,n['nome'],CAP,2.5,5.5,50.2,'e',.16,larg=48)))
    fin=mascara(lambda c:(letra(c,'CÉDULA DE JOGO  ·  SEM VALOR  ·  NÃO TEM CURSO LEGAL',ROM,1.32,5.5,55.2,'e',.05,larg=48),letra(c,n['latim'],ITA,1.55,n['lat'][0],n['lat'][1],n['lat'][2],.02),micro(c,5.5,150,64.3),micro(c,5.5,150,2.35)))
    s,c=tela(); linha(c,[(5.5,51.9),(53.5,51.9)],.16); linha(c,[(5.5,52.4),(53.5,52.4)],.07); corda(c,5.5,53.5,59.6,2.6,4.2,.10,8); reg=le(s)
    nm=mascara(lambda c:letra(c,str(v),NUM,19,29,37.6,'m',-.015)); P=abre(P,nm,n,papel(300+v+sem,n['papel'])); big=gravado(nm); ink=np.maximum.reduce([ink,tx,fin*.95,reg,big]); P=tinge(P,ink,esc,.93)
    fio=np.clip((.55-np.abs(xx-(W-110.3)))*S+.5,0,1); P=P*(1-(fio*.07)[...,None])
    return P,dict(relevo=np.clip(np.maximum.reduce([fg,big,tx,cen*.6]),0,1),brilho=np.zeros((PH,PW),np.float32),agua=marca_dagua(n)[:,::-1])
def baixa(P): o=cv2.resize(np.clip(P,0,1).astype(np.float32),(1024,433),interpolation=cv2.INTER_AREA); b=cv2.GaussianBlur(o,(0,0),.8); return np.clip(o+.35*(o-b),0,1)
