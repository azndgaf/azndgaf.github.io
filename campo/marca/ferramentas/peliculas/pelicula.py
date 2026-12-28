"""Películas de frota. Desenho em px do gabarito (1 px = 2 mm); sai no enquadramento dele.
python3 pelicula.py [pm taxi gcm cet entrega-myfudi]"""
import sys,os,math,json,re,numpy as np,cv2,cairocffi as cairo
from PIL import Image
AQUI=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(AQUI,'../dinheiro')); os.environ.setdefault('LETRAS','/home/claude/fontes/ttf')
from nota import letra,mede
RAIZ=os.path.join(AQUI,'../../../carros/peliculas'); GAB=RAIZ+'/gabaritos/grisalho-'
DIM={'lado-direito':(2371,715),'lado-esquerdo':(2371,715),'cima':(2371,1050),'frente':(1050,715),'tras':(1050,715)}; SAI={'lado-direito':2048,'lado-esquerdo':2048,'cima':2048,'frente':1024,'tras':1024}
hexa=lambda h:np.array([int(h[i:i+2],16) for i in(1,3,5)],np.float32)/255.
# vãos do sedã, medidos no gabarito do lado direito: a película é cortada neles
PORTA_T=[(537,196),(545,235),(570,275),(600,302),(650,338),(690,370),(715,405),(732,455),(738,520),(741,565),(750,593)]
PORTA_M=[(1090,200),(1088,240),(1086,330),(1087,420),(1090,500),(1095,593)]
PORTA_F=[(1698,232),(1692,280),(1685,350),(1681,430),(1680,520),(1676,570),(1662,592)]
SOLEIRA=[(750,593),(1662,593)]; PARACHOQUE_T=[(32,388),(446,388),(452,396)]
MACANETAS=[(668,265,56,15),(1160,283,56,15)]; TANQUE=(420,314,37)
class Vista:
    def __init__(s,nome,sem):
        s.n=nome; s.w,s.h=DIM[nome]; s.k=SAI[nome]*2/s.w; s.W,s.H=SAI[nome]*2,int(round(s.h*SAI[nome]/s.w))*2; s.r=np.random.RandomState(sem); s.C=np.zeros((s.H,s.W,3),np.float32); s.A=np.zeros((s.H,s.W),np.float32); s.R=s.A.copy(); s.G=s.A.copy(); s.cantos=[]; s.esq=nome=='lado-esquerdo'
    def X(s,x): return s.w-x if s.esq else x
    def masc(s,f):
        q=cairo.ImageSurface(cairo.FORMAT_A8,s.W,s.H); c=cairo.Context(q); c.scale(s.k,s.k); f(c); q.flush(); return np.frombuffer(q.get_data(),np.uint8).reshape(s.H,q.get_stride())[:,:s.W].astype(np.float32)/255.
    def cola(s,m,cor,refl=0,esp=1.,alfa=1.):
        """uma camada de vinil: cor, espessura no relevo, refletivo ou fosco"""
        cor=hexa(cor) if isinstance(cor,str) else cor; m=m*alfa; a=m+s.A*(1-m); s.C=(cor*m[...,None]+s.C*(s.A*(1-m))[...,None])/np.maximum(a,1e-4)[...,None]; s.A=a; s.R=s.R*(1-m)+(s.R+esp)*m; s.G=s.G*(1-m)+refl*m
    def pol(s,P,cor,refl=0,cantos=()):
        def f(c):
            for i,(x,y) in enumerate(P): (c.line_to if i else c.move_to)(s.X(x),y)
            c.close_path(); c.fill()
        s.cola(s.masc(f),cor,refl)
        n=len(P)
        for i in cantos: a,b,d=[np.array((s.X(P[j%n][0]),P[j%n][1]),float) for j in(i-1,i,i+1)]; s.cantos.append((b,a-b,d-b,cor))
    def ret(s,x,y,w,h,cor,refl=0,cantos=()): s.pol([(x,y),(x+w,y),(x+w,y+h),(x,y+h)],cor,refl,cantos)
    def txt(s,t,f,h,x,y,cor,anc='m',esp=.03,refl=0,larg=None,gira=0):
        """x é do lado direito; no esquerdo a posição espelha e o texto não"""
        if s.esq: x=s.w-x; anc={'e':'d','d':'e','m':'m'}[anc]
        def g(c): c.save(); c.translate(x,y); c.rotate(gira); letra(c,t,f,h,0,0,anc,esp,True,larg); c.restore()
        s.cola(s.masc(g),cor,refl)
    def desenho(s,f,cor,refl=0): s.cola(s.masc(f),cor,refl)
    def xadrez(s,x0,x1,y0,q,lin,a,b=None,refl=1):
        n=int((x1-x0)/q)
        if b: s.ret(x0,y0,n*q,q*lin,b,refl,(0,1,2,3))
        def f(c):
            for i in range(n):
                for j in range(lin):
                    if (i+j)%2: c.rectangle(min(s.X(x0+i*q),s.X(x0+i*q+q)),y0+j*q,q+.15,q+.15)
            c.fill()
        s.cola(s.masc(f),a,refl,0)
    def corta(s,P,l,suja=.5):
        def f(c):
            c.set_line_width(l)
            for i,(x,y) in enumerate(P): (c.line_to if i else c.move_to)(s.X(x),y)
            c.stroke()
        m=s.masc(f); v=np.clip(cv2.GaussianBlur(m,(0,0),2.2*s.k)*1.6,0,1); s.C*=(1-.22*suja*v)[...,None]; s.A*=1-m; s.R=s.R*(1-m)
    def ru(s,e,n=3):
        o=0;p=1.
        for i in range(n): q=max(2,e*s.k/2**i); o=o+p*cv2.resize(s.r.randn(int(s.H/q)+3,int(s.W/q)+3).astype(np.float32),(s.W,s.H),interpolation=cv2.INTER_CUBIC); p*=.55
        return o/np.std(o)
    def envelhece(s,g=1.,emendas=(),sol=None):
        yy,xx=np.mgrid[0:s.H,0:s.W].astype(np.float32)/s.k; tem=s.A>.5
        # emenda: uma tira passa 10 mm por cima da outra
        for x in emendas:
            d=xx-s.X(x)-.6*np.sin(yy*.013); s.C*=(1-.17*np.exp(-(d/.7)**2)+0*d)[...,None]; s.C=s.C+(.05*np.exp(-((d-1.6)/.8)**2)*s.A)[...,None]; s.R+=np.where((d>0)&(d<5),.5,0)*s.A; s.C*=(1+.018*np.sign(d)*(s.A>.1))[...,None]
        # desbotado: o sol come a cor de cima para baixo, e o vermelho primeiro
        alto=np.clip(1-(yy-180)/420,0,1) if 'lado' in s.n else np.ones_like(yy)*(.95 if s.n=='cima' else .55); f=np.clip(.16+.30*alto+.10*s.ru(260)+.04*s.ru(40),0,.75)*g; lum=s.C.mean(2,keepdims=True); sat=s.C.max(2)-s.C.min(2); q=f[...,None]*(.34+.32*sat[...,None]); s.C=s.C*(1-q)+(lum*.45+.52*np.array([1,.985,.95],np.float32)*.86)*q
        s.C*=(1-.035*g*np.clip(s.ru(90),0,2)*np.clip((yy-420)/200,0,1))[...,None]
        # bolha e ruga: só relevo
        for i in range(int(16*g)):
            x,y=s.r.uniform(0,s.w),s.r.uniform(0,s.h); t=s.r.gamma(2,1.3)+1; s.R+=np.exp(-(((xx-x)/t)**2+((yy-y)/(t*s.r.uniform(.6,1)))**2))*.9*s.A if x>0 else 0
        # canto levantado
        for b,u,v,cor in s.cantos:
            if s.r.rand()>.5*g+.12: continue
            u=u/np.linalg.norm(u); v=v/np.linalg.norm(v); t=s.r.uniform(5,13); t2=t*s.r.uniform(.7,1.3); x0,x1,y0,y1=[int(q*s.k) for q in(b[0]-40,b[0]+40,b[1]-40,b[1]+40)]; x0,y0=max(0,x0),max(0,y0)
            if x1<=x0+8 or y1<=y0+8 or x0>=s.W-8 or y0>=s.H-8: continue
            X=xx[y0:y1,x0:x1]-b[0]; Y=yy[y0:y1,x0:x1]-b[1]; M=np.linalg.inv(np.array([[u[0],v[0]],[u[1],v[1]]])+1e-6); a=(M[0,0]*X+M[0,1]*Y)/t; e=(M[1,0]*X+M[1,1]*Y)/t2; d=(a+e-1)*min(t,t2)*.7; den=(a>-.03)&(e>-.03); A=s.A[y0:y1,x0:x1]; C=s.C[y0:y1,x0:x1]
            fora=np.clip(-d*s.k+.5,0,1)*den; A*=1-fora; dob=np.exp(-((d-2.2)/1.6)**2)*(d>0)*den; som=np.exp(-((d-5.2)/2.2)**2)*(d>0)*den; C[:]=C*(1-.75*dob[...,None])+np.array([.80,.785,.75],np.float32)*.75*dob[...,None]; C*=(1-.30*som*(d>3.6))[...,None]; sm=np.exp(-((d+1.2)/1.8)**2)*(d<=0)*den*.34; C[:]=np.where((A<.02)[...,None],.12,C); A[:]=np.maximum(A,sm); s.R[y0:y1,x0:x1]+=dob*2
        # pedrada, lasca e risco de fila de ônibus
        n=int({'frente':150,'tras':26}.get(s.n,70)*g); L=np.zeros((s.H,s.W),np.uint8)
        for i in range(n):
            x,y=s.r.uniform(0,s.w),s.r.uniform(.25*s.h,s.h)
            if 'lado' in s.n: x=s.X(s.r.choice([s.r.normal(2060,70),s.r.normal(760,60),s.r.uniform(60,2300)])); y=s.r.triangular(300,600,610)
            t=s.r.gamma(1.4,.75)+.35; P=[(x+t*s.r.uniform(.5,1.2)*math.cos(a),y+t*s.r.uniform(.4,1)*math.sin(a)) for a in np.linspace(0,6.28,8)[:-1]]; cv2.fillPoly(L,[np.int32(np.array(P)*s.k*16)],255,cv2.LINE_AA,4)
        for i in range(int((9 if 'lado' in s.n else 5)*g)):
            x,y=s.r.uniform(60,s.w-60),s.r.uniform(240,s.h-120); l=s.r.gamma(2,45); t=np.linspace(0,1,24); a=s.r.normal(0,.05); P=np.c_[x+l*t,y+a*l*t+s.r.normal(0,.35,24).cumsum()*.35]; cv2.polylines(L,[np.int32(P*s.k*16)],False,int(s.r.uniform(60,170)),1,cv2.LINE_AA,4)
        s.A*=1-L/255.*.92; s.C=np.clip(s.C,0,1)
    def salva(s,pasta):
        b=cv2.GaussianBlur(s.A,(0,0),.6); o=SAI[s.n]; q=lambda a:cv2.resize(a.astype(np.float32),(o,s.H//2),interpolation=cv2.INTER_AREA); A=q(s.A); C=np.dstack([q(s.C[...,i]*s.A) for i in range(3)])/np.maximum(A,1e-3)[...,None]; C=np.where((A<.004)[...,None],0,C)
        Image.fromarray((np.dstack([np.clip(C,0,1),A])*255+.5).astype(np.uint8),'RGBA').save(f'{pasta}/{s.n}.webp',quality=90,method=6,exact=False)
        R=np.clip(q(s.R)*.16,0,1); Image.fromarray((np.dstack([R,q(s.G)*A,A])*255+.5).astype(np.uint8)).save(f'{pasta}/{s.n}-dados.webp',quality=82,method=6)
def lateral(s):
    def acima(c):
        for i,(x,y) in enumerate([(0,0),(0,214),(540,220),(1090,243),(1660,257),(1700,240),(2371,240),(2371,0)]): (c.line_to if i else c.move_to)(s.X(x),y)
        c.close_path(); c.fill()
    m=s.masc(acima); s.A*=1-m; s.R*=1-m   # termina antes da borracha do vidro
    for P in(PORTA_T,PORTA_M,PORTA_F,SOLEIRA,PARACHOQUE_T): s.corta(P,2.6)
    def f(c):
        for x,y,a,b in MACANETAS: c.save(); c.translate(s.X(x),y); c.scale(a,b); c.arc(0,0,1,0,7); c.restore(); c.fill()
    m=s.masc(f); s.A*=1-m; s.R*=1-m; x,y,r=TANQUE; s.corta([(x+r*math.cos(a),y+r*math.sin(a)) for a in np.linspace(0,6.283,60)],2.2)
def escudo(s,tipo,x,y,h,cores,refl=1,gira=0,larg=1.):
    """escudos nossos: PM, lampião de rua sob coroa de muralha; GCM, portão de muralha; nenhum brasão oficial"""
    x=s.X(x); esc,cla,des=cores
    def cam(c,k):
        w=.40*k; t=.5*k; c.move_to(-w,-t*.80); c.curve_to(-w*.6,-t*.80,-w*.25,-t*.86,0,-t); c.curve_to(w*.25,-t*.86,w*.6,-t*.80,w,-t*.80); c.curve_to(w*1.04,-t*.05,w*.86,t*.52,0,t); c.curve_to(-w*.86,t*.52,-w*1.04,-t*.05,-w,-t*.80); c.close_path()
    def em(f):
        def g(c): c.save(); c.translate(x,y); c.rotate(gira); c.scale(h*larg,h); f(c); c.restore()
        return s.masc(g)
    s.cola(em(lambda c:(cam(c,1.0),c.fill())),esc,refl); s.cola(em(lambda c:(cam(c,.945),c.fill())),cla,refl,.2); s.cola(em(lambda c:(cam(c,.905),c.fill())),esc,refl,.2)
    campo=em(lambda c:(cam(c,.70),c.fill())); s.cola(campo,cla,refl,.2)
    def muralha(c,cx,cy,w,al):
        c.rectangle(cx-w/2,cy,w,al)
        for i in range(5): c.rectangle(cx-w/2+i*w/4.6,cy-al*.42,w/4.6*.60,al*.44)
        c.fill()
    if tipo=='pm':
        s.cola(campo*em(lambda c:(c.rectangle(-1,-1,1,2),c.fill())),des,refl,.1); s.cola(em(lambda c:muralha(c,0,-.215,.30,.050)),esc,refl,.2)
        def lamp(c):
            c.translate(0,.02); c.scale(1.22,1.0)
            c.rectangle(-.018,-.02,.036,.27); c.fill(); c.rectangle(-.055,.235,.11,.022); c.rectangle(-.030,-.035,.06,.018); c.fill()
            for q in((-.044,-.045,.044,-.045,.030,-.118,-.030,-.118),(-.052,-.122,.052,-.122,.012,-.150,-.012,-.150)): c.move_to(*q[:2]); [c.line_to(q[i],q[i+1]) for i in(2,4,6)]; c.close_path(); c.fill()
        s.cola(em(lamp),esc,refl,.2); s.cola(em(lambda c:(c.translate(0,.02),c.scale(1.22,1.),c.move_to(-.026,-.055),c.line_to(.026,-.055),c.line_to(.019,-.108),c.line_to(-.019,-.108),c.close_path(),c.fill())),cla,refl,.1)
    else:
        def torre(c): muralha(c,0,-.13,.36,.30); c.set_operator(cairo.OPERATOR_CLEAR); c.move_to(-.065,.18); c.line_to(-.065,.05); c.arc(0,.05,.065,math.pi,0); c.line_to(.065,.18); c.close_path(); c.fill(); [ (c.rectangle(q-.010,-.075,.020,.055),c.fill()) for q in(-.11,.11)]
        s.cola(em(torre),des,refl,.2)
def logo_svg(s,arq,x,y,h,cor,so_tinta=True,refl=0,gira=0):
    t=open(os.path.join(AQUI,'../../logos',arq)).read(); vb=[float(q) for q in re.search(r'viewBox="([^"]+)"',t)[1].split()]; D=[m for m in re.findall(r'<path[^>]*? d="([^"]+)"',t)]; k=h/vb[3]
    def f(c):
        c.save(); c.translate(s.X(x),y); c.rotate(gira); c.scale(k,k); c.translate(-vb[2]/2,-vb[3]/2); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
        for d in D:
            for cmd,a in re.findall(r'([MLHVZz])([^MLHVZz]*)',d):
                n=[float(q) for q in re.findall(r'-?\d+\.?\d*',a)]
                if cmd=='M': c.move_to(*n[:2]); [c.line_to(n[i],n[i+1]) for i in range(2,len(n)-1,2)]
                elif cmd=='L': [c.line_to(n[i],n[i+1]) for i in range(0,len(n)-1,2)]
                elif cmd in 'Zz': c.close_path()
            c.fill()
        c.restore()
    s.cola(s.masc(f),cor,refl)
def quina(s,y0,y1,cor,l=112,refl=0,inc=0):
    """a faixa do lado dobra a quina e morre na frente ou atrás"""
    for m in(0,1): s.pol([(abs(m*1050-q),y) for q,y in((40,y0),(l,y0),(l+inc,y1),(40,y1))],cor,refl,(1,2))
B7,B8,B6='barlow-condensed-700-normal','barlow-condensed-800-normal','barlow-condensed-600-normal'; S8='saira-condensed-800-normal'; AR='archivo-800-normal'; SERIFA='alfa-slab-one-400-normal'; LG='encode-sans-expanded-900-normal'
F90,FT90=-math.pi/2,math.pi/2
# ---------- PM, GCM e táxi pela ficha da Cidade (campo/cidade/dados/viaturas.json, em metros). Conversão para o px do gabarito:
FICHA=json.load(open(os.path.join(AQUI,'../../../cidade/dados/viaturas.json')))['veiculos']
def px(s,u,v):
    if s.n=='cima': return (u+2.396)*500,(1.05-v)*500
    return ((u+2.396)*500 if 'lado' in s.n else (u+1.05)*500 if s.n=='frente' else (1.05-u)*500),(1.431-v)*500
def quadros(s,p,refl=0):
    """os quadradinhos soltos, do canto de baixo e de trás; vizinhos da mesma cor saem numa tira só"""
    cores={}
    for u,v,l,c in p['quadros']: x,y=px(s,u,v); x1,y1=px(s,u+l,v+l); cores.setdefault(c,[]).append((min(x,x1),min(y,y1),l*500))
    for c,l in cores.items():
        def f(k):
            for x,y,t in l: k.rectangle(min(s.X(x),s.X(x+t))-.15,y-.15,t+.3,t+.3)
            k.fill()
        s.cola(s.masc(f),c,refl); [s.cantos.append((np.array((s.X(x),y)),np.array((t,0.))*(-1 if s.esq else 1),np.array((0.,t)),c)) for x,y,t in l[::4]]
def largo(s,t,f,p,refl=0,ital=0,esp=.02,cor=None):
    """texto com altura e largura da ficha: estica a letra até a medida, inclina se pedir"""
    x,y=px(s,*p['centro']); h=p['altura']*500; w=mede(t,f,h,esp); sx=p['largura']*500/w; x=s.X(x); g=math.radians(p.get('gira',0))
    def k(c): c.save(); c.translate(x,y); c.rotate(-g); c.transform(cairo.Matrix(sx,0,-.24*ital,1,0,0)); letra(c,t,f,h,0,h/2,'m',esp,True); c.restore()
    s.cola(s.masc(k),cor or p['cor'],refl)
def numero(s,N,p,h=None):
    x,y=px(s,*p['centro']); h=h or p['altura']*500; g=math.radians(p.get('gira',0)); N(s,'prefixo',x+math.sin(g)*h/2,y+math.cos(g)*h/2,h,p['cor'],'m',-g)
def faixa(s,p,refl=0): a,b=px(s,*p['de']),px(s,*p['ate']); s.ret(min(a[0],b[0]),min(a[1],b[1]),abs(a[0]-b[0]),abs(a[1]-b[1]),p['cor'],refl,(0,1,2,3))
def grade(s,p,refl=1):
    a,b=px(s,*p['de']),px(s,*p['ate']); x,y=min(a[0],b[0]),min(a[1],b[1]); w,h=abs(a[0]-b[0]),abs(a[1]-b[1]); q=p['quadro']*500; s.ret(x,y,w,h,p['cor'],refl,(0,1,2,3))
    def f(c):
        for i in range(int(w/q+.99)):
            for j in range(int(h/q+.99)):
                if (i+j)%2: c.rectangle(min(s.X(x+i*q),s.X(x+min(w,i*q+q))),y+j*q,min(q,w-i*q)+.1,min(q,h-j*q)+.1)
        c.fill()
    s.cola(s.masc(f),p['cor2'],refl,0)
def pecas(id,vista): return FICHA[id]['lado' if 'lado' in vista else vista]
def pm(s,N):
    for p in pecas('pm',s.n):
        t=p.get('texto')
        if p['tipo']=='quadros_soltos': quadros(s,p)
        elif p['tipo']=='escudo_nosso': x,y=px(s,*p['centro']); escudo(s,'pm',x,y,p['altura']*500,(p.get('cor') or '#17181b','#f4f3ef','#c9ccd0'),larg=1.32)
        elif t=='190' and 'lado' in s.n:
            p=dict(p,centro=[1.21,.785]); x,y=px(s,*p['centro'])      # inteiro no para-lama: na ficha ele cai no vão da porta e na dobra de cima
            def fone(c): c.save(); c.translate(s.X(x)-p['largura']*250-24,y); c.scale(17,17); c.arc(0,0,1,0,7); c.fill(); c.set_operator(cairo.OPERATOR_CLEAR); c.set_line_width(.30); c.arc(.0,.0,.52,math.radians(35),math.radians(235)); c.stroke(); [ (c.arc(.52*math.cos(a),.52*math.sin(a),.24,0,7),c.fill()) for a in(math.radians(35),math.radians(235))]; c.restore()
            s.desenho(fone,'#17181b'); largo(s,t,LG,p)
        elif t in('M-20417','20417'): numero(s,N,p,None if t[0]=='M' else 118)
        elif t: largo(s,t,LG,p,ital=p.get('italico',False))
    if 'lado' in s.n: lateral(s)
    s.envelhece({'cima':1.15,'frente':1.1}.get(s.n,1.),(1480,) if 'lado' in s.n else ())
def gcm(s,N):
    for p in pecas('gcm',s.n):
        t=p.get('texto')
        if t=='153' and 'lado' in s.n: p=dict(p,centro=[1.15,.775])      # a ficha cai no vão da porta do Jaçanã
        if p['tipo']=='chapa':      # película fosca das portas: segue o vão das duas
            s.pol(PORTA_T+SOLEIRA[1:]+PORTA_F[::-1],p['cor'],0)
        elif p['tipo']=='faixa': faixa(s,p,1)
        elif p['tipo']=='xadrez': grade(s,p)
        elif p['tipo']=='escudo_nosso': x,y=px(s,*p['centro']); escudo(s,'gcm',x,y,p['altura']*500,('#e9e9e4','#1b2036','#e9e9e4'),gira=F90)
        elif t=='G-1086': numero(s,N,p)
        elif t: largo(s,t,SERIFA if t=='GCM' else S8,p,1)
    if 'lado' in s.n: lateral(s)
    s.envelhece({'cima':.9,'frente':1.}.get(s.n,.8),(1260,) if 'lado' in s.n else ())
def taxi(s,N):
    for p in pecas('taxi_comum',s.n):
        t=p.get('texto')
        if s.esq and t in('TÁXI','SP'): p=dict(p,centro=[{'TÁXI':.51,'SP':.19}[t],p['centro'][1]])      # do lado esquerdo a leitura também é TÁXI SP
        if 'lado' in s.n and p['tipo'].startswith('xadrez'): p=dict(p,ate=[.985,p['ate'][1]])      # para no vão da porta: no para-lama do Jaçanã a chapa vira para cima e comia a faixa em cunha
        if p['tipo']=='xadrez_inclinado':
            (x0,y1),(x1,y0)=px(s,*p['de']),px(s,*p['ate']); w,h=[q*500 for q in p['quadro']]; s.ret(x0,y0,x1-x0,y1-y0,p['cor2'],0,(0,1,2,3)); d=1/math.tan(math.radians(p['angulo']))
            def f(c):
                for j in range(2):
                    for i in range(-1,int((x1-x0)/w)+1):
                        if (i+j)%2: continue
                        P=[(x0+i*w+(y1-y)*d+k*w,y) for k,y in((0,y0+j*h),(1,y0+j*h),(1,y0+j*h+h),(0,y0+j*h+h))]; [(c.line_to if n else c.move_to)(s.X(min(max(q[0],x0),x1)),q[1]) for n,q in enumerate(P)]; c.close_path()
                c.fill()
            s.desenho(f,p['cor'])
        elif p['tipo']=='xadrez': grade(s,dict(p,cor=p['cor2'],cor2=p['cor']),0)
        elif t and t.startswith('SMT'):      # "SMT - " é fixo; os cinco números são carimbados por carro
            x,y=px(s,*p['centro']); h=p['altura']*500; a=mede('SMT -',B7,h,.04); b=mede('00000',B7,h,.05); g=h*.24; tot=a+g+b; e=s.X(x)-tot/2; s.txt('SMT -',B7,h,(s.w-(e+a/2)) if s.esq else e+a/2,y+h/2,p['cor'],'m',.04); xn=e+a+g+b/2; N(s,'licenca',s.X(xn),y+h/2,h,p['cor'],'m')
        elif t=='Reclamações 156': x,y=px(s,*p['centro']); a=mede('Reclamações',B7,8,.03); s.txt('Reclamações',B7,8,x-20,y+7,p['cor'],'m',.03); s.txt('156',B7,18,x+a/2+2,y+7,p['cor'],'m',.03)
        elif t=='417': continue                # prefixo do para-lama é só de táxi de frota: o nosso é autônomo
        elif t: largo(s,t,AR if t in('TÁXI','SP') else B7,p,ital=p.get('italico',False))
    if 'lado' in s.n: lateral(s)
    s.envelhece({'cima':1.2,'frente':1.1}.get(s.n,1.1),(820,1420,2020) if 'lado' in s.n else ())
def cet(s,N):
    A,P,W,C='#e8a21c','#1c1e20','#f5f4f0','#5c6267'
    if 'lado' in s.n:
        s.pol([(2330,470),(900,470),(742,300),(26,300),(26,640),(2330,640)],A,1,(0,)); s.pol([(2330,456),(906,456),(758,296),(740,296),(894,463),(2330,463)],P,0,(0,))
        for i in range(8): x=60+i*62; s.pol([(x,640),(x+31,640),(x+31+92,388),(x+92,388)],P,1)
        s.txt('CET',AR,80,1232,428,P,'m',.02); s.txt('ENGENHARIA',B7,30,1500,384,P,'m',.06); s.txt('DE TRÁFEGO',B7,30,1500,428,P,'m',.06); s.txt('TRÂNSITO',S8,44,1310,545,P,'m',.16); N(s,'prefixo',1872,346,38,P,'m'); lateral(s); s.envelhece(1.1,(700,1380,2060))
    elif s.n=='cima': N(s,'prefixo',700,524,120,P,'m',FT90); s.txt('CET',AR,120,2110,524,P,'m',.05,gira=F90); s.ret(1880,270,26,508,A,1,(0,1,2,3)); s.envelhece(1.2)
    elif s.n=='frente': quina(s,470,650,A,290,1,-70); s.txt('CET',AR,36,525,453,P,'m',.05); s.envelhece(1.1)
    else:
        quina(s,300,640,A,170,1,60); s.ret(96,396,858,96,A,1)
        for i in range(-6,7):
            x=525+i*66; q=1 if i>=0 else -1
            if i!=0: s.pol([(x,396),(x+33,396),(x+33+48*q,492),(x+48*q,492)],P,1)
        s.ret(405,396,240,96,W,1,(0,1,2,3)); s.txt('TRÂNSITO',S8,40,525,464,P,'m',.05,larg=214); s.txt('CET',AR,40,302,362,P,'m',.03); N(s,'prefixo',728,362,34,P,'m')
        def f(c): c.rectangle(96,396,858,96); c.fill()
        s.envelhece(1.05)
def fudi(s,N):
    A,E,W,M='#ee7a1c','#c65a10','#fff3e0','#3a2a22'
    if 'lado' in s.n:
        s.pol([(26,196),(1010,196),(1258,640),(26,640)],A); s.pol([(1040,196),(1072,196),(1320,640),(1288,640)],A,0,(0,1)); s.pol([(1100,196),(1112,196),(1360,640),(1348,640)],E,0,(0,1))
        logo_svg(s,'myfudi.svg',918,432,196,W); s.txt('ENTREGA',AR,42,1520,410,E,'m',.06); s.txt('pedidos pelo aplicativo','barlow-600-normal',20,1520,448,M,'m',.02); N(s,'frota',1872,336,30,M,'m'); lateral(s); s.envelhece(1.05,(520,1120))
    elif s.n=='cima': s.pol([(570,262),(1000,262),(1000,786),(570,786)],A,0,(0,1,2,3)); logo_svg(s,'myfudi.svg',790,524,230,W,gira=FT90); logo_svg(s,'myfudi.svg',2080,524,200,A,gira=F90); s.envelhece(1.2)
    elif s.n=='frente': s.txt('ENTREGA',AR,26,525,450,E,'m',.10); s.envelhece(1.1)
    else: quina(s,196,640,A,170,0,60); s.ret(92,392,866,104,A,0,(0,1,2,3)); logo_svg(s,'myfudi.svg',525,446,128,W); N(s,'frota',728,362,28,M,'m'); s.txt('ENTREGA',AR,24,298,362,E,'m',.04); s.envelhece(1.05)
FROTA={'pm':(pm,'#f1f1ee',S8,'M-20417','00000','Polícia Militar'),'taxi':(taxi,'#f3f2ee',B7,'00417','00000','Táxi'),'gcm':(gcm,'#121418',S8,'G-1086','0000','Guarda Civil Metropolitana'),'cet':(cet,'#f2f2ef',S8,'T-532','000','Engenharia de tráfego'),'entrega-myfudi':(fudi,'#f4f2ec',B7,'E-0231','0000','Entrega MyFudi')}
PADRAO={'pm':'M-#####','taxi':'#####','gcm':'G-####','cet':'T-###','entrega-myfudi':'E-####'}
def digitos(pasta,fonte,cor):
    """atlas dos números, 12 casas de 128 x 160: 0-9 . -  (letra fixa do prefixo entra na casa 12)"""
    n='0123456789.-'+(PADRAO[os.path.basename(pasta)][0] if PADRAO[os.path.basename(pasta)][0]!='#' else ' '); W,H=128*len(n),160; q=cairo.ImageSurface(cairo.FORMAT_A8,W*2,H*2); c=cairo.Context(q); c.scale(2,2); av={}
    for i,t in enumerate(n):
        if t!=' ': letra(c,t,fonte,120,128*i+64,140,'m',0); av[t]=round(mede(t,fonte,1),4)
    q.flush(); a=np.frombuffer(q.get_data(),np.uint8).reshape(H*2,q.get_stride())[:,:W*2]; a=cv2.resize(a,(W,H),interpolation=cv2.INTER_AREA); r=np.random.RandomState(3); ru=cv2.resize(r.randn(H//5+2,W//5+2).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC); a=a*(1-.75*np.clip(ru-2.0,0,1)); k=hexa(cor)*.9+.055
    Image.fromarray(np.dstack([np.full((H,W),int(255*k[i]),np.uint8) for i in range(3)]+[a.astype(np.uint8)]),'RGBA').save(pasta+'/numeros.webp',quality=92,lossless=False,method=6); return n,av
def faz(id):
    f,base,fonte,ex,_,nome=FROTA[id]; pasta=f'{RAIZ}/{id}'; os.makedirs(pasta,exist_ok=True); L={}; cor=[None]
    for i,v in enumerate(DIM):
        s=Vista(v,sum(map(ord,id))%97+31*i+len(id)); L[v]=[]
        def N(s,qual,x,y,h,c,anc='m',gira=0): L[s.n].append(dict(x=round(s.X(x)/s.w,5),base=round(y/s.h,5),altura_px=round(h*SAI[s.n]/s.w,2),gira=round(gira,4))); cor[0]=c
        f(s,N); s.salva(pasta)
    n,av=digitos(pasta,fonte,cor[0])
    json.dump(dict(id=id,nome=nome,carro='grisalho',cor_base=base,brilho=dict(fosco=dict(aspereza=.42),refletivo=dict(aspereza=.30,volta_a_luz=True),onde='canal G de <vista>-dados.webp'),dados='R relevo (borda, emenda, bolha, canto), G refletivo, B onde há película',numero=dict(padrao=PADRAO[id],exemplo=ex,atlas='numeros.webp',casas=n,casa_px=[128,160],altura_da_letra_px=120,linha_de_base_px=140,avanco=av,espaco=.05,onde=L)),open(pasta+'/pelicula.json','w'),ensure_ascii=False,indent=1); print(id)
def confere(ids):
    """monta a arte sobre o gabarito, com um número, para olhar"""
    for id in ids:
        J=json.load(open(f'{RAIZ}/{id}/pelicula.json')); at=np.array(Image.open(f'{RAIZ}/{id}/numeros.webp').convert('RGBA')).astype(np.float32)/255.; r=[]
        for v,(w,h) in DIM.items():
            g=np.array(Image.open(GAB+v+'.webp').convert('RGBA')).astype(np.float32)/255.; F=np.array(Image.open(f'{RAIZ}/{id}/{v}.webp').convert('RGBA')).astype(np.float32)/255.; H,W=F.shape[:2]
            for o in J['numero']['onde'][v]:
                t=J['numero']['exemplo']; k=o['altura_px']/120; av=J['numero']['avanco']; e=J['numero']['espaco']; tot=sum(av[q]+e for q in t)*o['altura_px']-e*o['altura_px']; p=-tot/2
                for q in t:
                    i=J['numero']['casas'].index(q); wq=av[q]*o['altura_px']; M=np.array([[k,0,p+wq/2-64*k],[0,k,-140*k],[0,0,1]]); a=o['gira']; R=np.array([[math.cos(a),-math.sin(a),o['x']*W],[math.sin(a),math.cos(a),o['base']*H],[0,0,1]]); d=cv2.warpAffine(at[:,128*i:128*i+128],(R@M)[:2],(W,H),flags=cv2.INTER_AREA); m=d[...,3:]; F[...,:3]=F[...,:3]*(1-m)+d[...,:3]*m; F[...,3:]=np.maximum(F[...,3:],m); p+=wq+e*o['altura_px']
            F=cv2.resize(F,(w,h),interpolation=cv2.INTER_AREA); c=np.dstack([cv2.medianBlur((g[...,q]*255).astype(np.uint8),7) for q in range(3)]).astype(np.float32)/255.; sat=c.max(2)-c.min(2); lu=c.mean(2); tin=(np.clip((lu-.29)/.06,0,1)*np.clip((.035-sat)/.02,0,1)*(g[...,3]>.5))[...,None]; tin=cv2.erode(cv2.GaussianBlur(tin,(0,0),.7),np.ones((2,2)))[...,None]
            som=np.clip(c.mean(2)/.70,0,1.35)[...,None]; b=hexa(J['cor_base'])*(1-F[...,3:])+F[...,:3]*F[...,3:]; c=g[...,:3]; o=c*(1-tin)+np.clip(b*som,0,1)*tin; o=o*g[...,3:]+.20*(1-g[...,3:]); r.append((np.clip(o,0,1)*255).astype(np.uint8))
        o=np.full((715*2+1050,2371,3),51,np.uint8); o[:715]=r[0]; o[715:1430]=r[1]; o[1430:]=0; o[1430:2480]=r[2]; base=np.full((715,2371,3),51,np.uint8); base[:,60:1110]=r[3]; base[:,1240:2290]=r[4]; Image.fromarray(np.vstack([o,base])).resize((1660,2237)).save(f'/tmp/pel-{id}.png')
if __name__=='__main__':
    ids=sys.argv[1:] or list(FROTA)
    for i in ids: faz(i)
    confere(ids)
