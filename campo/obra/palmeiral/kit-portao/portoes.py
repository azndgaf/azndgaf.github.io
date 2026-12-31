# Kit de portões: seis desenhos, medida por número. python3 portoes.py  -> prontos/kit-portao/*.gltf + portoes.json + colisao.gltf
# Origem de cada peça: canto esquerdo do vão, no chão; X direita de quem está na rua, -Y é a rua (no glTF, +Z), Z cima.
import bpy,os,json,math,random,sys,numpy as np
O=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../../../unreal/prontos/kit-portao')+'/'; pi=math.pi; M=1.20
SEM=[0]   # semente do portão: desloca e espelha a folha de ferro, para dois iguais não terem a mesma mancha
class P:   # malha com pivô. Cor do vértice: R = apanha (quina, trinco, pé), G = sujeira e limo, B = água que escorre de solda e junta, A = sombra
    def __init__(s,nome,piv=(0,0,0),mat='ferro'): s.n,s.piv,s.mat=nome,np.array(piv,float),mat; s.v=[];s.f=[];s.c=[];s.uv=[];s.sm=[]
    def add(s,v,f,c=(.15,0,0),uv=None,sm=False):
        k=len(s.v); v=[np.array(q,float) for q in v]; s.v+=v; s.c+=[tuple(c)]*len(v) if not callable(c) else [c(q) for q in v]; j=random.Random(k*7+3+SEM[0]*1013+sum(map(ord,s.n))); du,dv=j.random(),j.random()
        for t in f:
            a=[v[i] for i in t]; n=np.cross(a[1]-a[0],a[-1]-a[0]); m=abs(n).argmax(); ax=[(1,2),(0,2),(0,1)][m]; s.f.append([i+k for i in t]); s.uv.append([(q[ax[0]]/M+du,q[ax[1]]/M+dv) for q in a] if uv is None else [uv[i] for i in t]); s.sm.append(sm)
R_=lambda a,b,c:random.Random(int(a*991+b*313+c*77)).random()
def tubo(p,a,b,w,h=None,apanha=.18,junta=.7,pe=None,m='x'):   # tubo quadrado de a até b; solda à vista nas pontas
    a,b=np.array(a,float),np.array(b,float); d=b-a; L=np.linalg.norm(d); d/=L; h=h or w; u=np.cross(d,(0,1,0)) if abs(d[1])<.9 else np.array([1.,0,0]); u/=np.linalg.norm(u); w_=np.cross(d,u); ts=[0,min(.05,L*.2)/L,1-min(.05,L*.2)/L,1]; v=[];c=[]
    for t in ts:
        for x,y in((-1,-1),(1,-1),(1,1),(-1,1)): q=a+d*L*t+u*x*w/2+w_*y*h/2; v.append(q); e=t in(0,1); ch=max(0,1-q[2]/.28); c.append((min(1,apanha+(.45 if e else 0)+.45*ch),ch*.8,junta if e else .15))
    f=[(i*4+k,i*4+(k+1)%4,(i+1)*4+(k+1)%4,(i+1)*4+k) for i in range(3) for k in range(4)]; f+=[(3,2,1,0),(12,13,14,15)]; k=len(p.v); p.add(v,f); p.c[k:]=c
def caixa(p,c,s,cor=(.15,0,.2),R=None): c=np.array(c,float); R=np.eye(3) if R is None else R; v=[c+R@np.array([x*s[0]/2,y*s[1]/2,z*s[2]/2]) for x in(-1,1) for y in(-1,1) for z in(-1,1)]; p.add(v,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],cor)
def redondo(p,a,b,r,n=8,cor=(.2,0,.2),tampa=True): a,b=np.array(a,float),np.array(b,float); d=b-a; d/=np.linalg.norm(d); u=np.cross(d,(.3,.9,.2)); u/=np.linalg.norm(u); w=np.cross(d,u); v=[q+(u*math.cos(2*pi*i/n)+w*math.sin(2*pi*i/n))*r for q in(a,b) for i in range(n)]; p.add(v,[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+([tuple(range(n))[::-1],tuple(range(n,2*n))] if tampa else []),cor,sm=True)
def folha_cor(w,h,am=(),pe=1.,trinco=None):   # onde a chapa sofre: borda, pé, trinco, amasso
    def c(x,z):
        b=min(x,w-x,h-z); a=.03+.05*max(0,math.sin(x*2.7+z*1.9+w*5))+.40*max(0,1-b/.04)+.95*pe*max(0,1-z/(.20+.12*math.sin(x*3.1+w)))+sum(.35*math.exp(-((x-q[0])**2+(z-q[1])**2)/q[2]**2) for q in am); a+=0 if trinco is None else .55*math.exp(-((x-trinco[0])/.10)**2-((z-trinco[1])/.16)**2); return(min(1,a),min(1,pe*max(0,1-z/(.34+.14*math.sin(x*2.3)+.10*math.sin(x*7.1)))),min(1,.15+.7*max(0,1-(h-z)/.35)))
    return c
def chapa(p,perfil,z0,z1,nz,y0,cor,am=(),h=None,x0=0.,verso=True):   # perfil: pontos (x,saliência) da chapa dobrada, em pé
    zs=np.linspace(z0,z1,nz+1); B=lambda x,z:sum(q[3]*math.exp(-((x-q[0])**2+(z-q[1])**2)/q[2]**2) for q in am); v=[(x0+x,y0-e+B(x,z)+.0010*math.sin(x*2.1+z*1.3),z) for x,e in perfil for z in zs]; n=nz+1; f=[(i*n+j,(i+1)*n+j,(i+1)*n+j+1,i*n+j+1) for i in range(len(perfil)-1) for j in range(nz)]; k=len(p.v); p.add(v,f); p.c[k:]=[cor(x,z) for x,e in perfil for z in zs]
    j=random.Random(SEM[0]*77+int(x0*31)+3); off=[(j.random(),j.random(),j.choice((-1,1))) for _ in range(12)]   # cada chapa de 1 m é outra chapa
    for q in range(len(p.uv)-len(f),len(p.uv)): a=[p.v[i] for i in p.f[q]]; o=off[int((sum(i[0] for i in a)/4-x0)/1.0)%12]; p.uv[q]=[((i[0]*o[2]+i[1]*.7)/M+o[0],i[2]/M+o[1]) for i in a]
    if verso: w=perfil[-1][0]; X=[w*i/3 for i in range(4)]; k=len(p.v); p.add([(x0+x,y0+.004,z) for x in X for z in(z0,z1)],[(i*2+1,(i+1)*2+1,(i+1)*2,i*2) for i in range(3)]); p.c[k:]=[(cor(x,z)[0],cor(x,z)[1],.2) for x in X for z in(z0,z1)]
def lambril(w,passo=.10,fr=.012,fu=.009): n=max(1,round(w/passo)); s=w/n; r=[(0,0)]; [r.extend([(s*(i+1)-fr,0),(s*(i+1)-fr*.7,-fu),(s*(i+1)-fr*.3,-fu),(s*(i+1),0)]) for i in range(n)]; r[-1]=(w,0); return r
def furos(p,x0,x1,z,passo,r,y,cor):   # faixa furada: quadrado com furo oitavado, vazado de verdade
    n=round((x1-x0)/passo); s=(x1-x0)/n
    for i in range(n): cx=x0+s*(i+.5); a=[pi/8+k*pi/4 for k in range(8)]; h=passo/2; ex=[(min(1,max(-1,math.cos(t)*1.4)),min(1,max(-1,math.sin(t)*1.4))) for t in a]; k=len(p.v); p.add([(cx+s/2*u,y,z+h*v) for u,v in ex]+[(cx+r*math.cos(t),y,z+r*math.sin(t)) for t in a]+[(cx+r*math.cos(t),y+.010,z+r*math.sin(t)) for t in a],[(j,(j+1)%8,8+(j+1)%8,8+j) for j in range(8)]+[(8+j,8+(j+1)%8,16+(j+1)%8,16+j) for j in range(8)]); p.c[k:]=[cor(cx-x0,z)]*8+[(.6,.1,.9)]*16
def fita(p,pts,r=.0055,n=5,fecha=False,cor=(.3,.1,.5)):   # vergalhão dobrado no plano da folha, sem emenda aberta
    q=np.array(pts,float); m=len(q); d=np.roll(q,-1,0)-np.roll(q,1,0)
    if not fecha: d[0]=q[1]-q[0]; d[-1]=q[-1]-q[-2]
    d/=np.linalg.norm(d,axis=1)[:,None]; y=np.array([0,1.,0]); v=[q[i]+(np.cross(d[i],y)*math.cos(2*pi*k/n)+y*math.sin(2*pi*k/n))*r for i in range(m) for k in range(n)]; f=[(i*n+k,i*n+(k+1)%n,((i+1)%m)*n+(k+1)%n,((i+1)%m)*n+k) for i in range(m if fecha else m-1) for k in range(n)]; p.add(v,f+([] if fecha else [tuple(range(n))[::-1],tuple(range((m-1)*n,m*n))]),cor,sm=True)
def dobradica(p,x,y,z,s=1): redondo(p,(x,y,z-.055),(x,y,z-.003),.013,8,(.55,.5,.9)); redondo(p,(x,y,z+.003),(x,y,z+.055),.013,8,(.55,.5,.9)); caixa(p,(x+s*.03,y,z+.028),(.05,.008,.045),(.4,.3,.8))
def macaneta(nome,x,y,z,s=1): p=P(nome,(x,y,z),'cromado'); caixa(p,(x,y-.004,z-.03),(.036,.008,.19)); redondo(p,(x,y-.006,z),(x,y-.050,z),.009,8); redondo(p,(x,y-.047,z),(x+s*.115,y-.047,z-.004),.0085,8); redondo(p,(x,y-.0085,z-.085),(x,y-.0105,z-.085),.008,8); return p
def ferrolho(p,x,y,z): caixa(p,(x,y,z),(.09,.006,.05),(.7,.2,.8)); redondo(p,(x-.09,y-.012,z),(x+.07,y-.012,z),.008,8,(.9,.1,.5)); caixa(p,(x-.02,y-.030,z-.018),(.010,.036,.040),(.9,.1,.5))
def corrente(nome,x,y,z): # corrente e cadeado: dá a volta no montante
    p=P(nome,(x,y,z),'cromado')
    for k in range(11): t=2*pi*k/11; c=np.array([x+.050*math.cos(t),y+.045*math.sin(t),z-.022*(math.sin(t)<0)]); d=np.array([-math.sin(t),math.cos(t),.25*(-1)**k]); d/=np.linalg.norm(d); o=np.cross(d,(0,0,1)) if k%2 else np.array([0,0,1.]); o/=np.linalg.norm(o); pt=[c+d*.013*math.cos(a)+o*.008*math.sin(a) for a in np.linspace(0,2*pi,7)[:-1]]; [redondo(p,pt[i],pt[(i+1)%6],.0026,4,tampa=False) for i in range(6)]
    caixa(p,(x,y-.052,z-.062),(.042,.018,.036)); pt=[(x+.013*math.cos(a),y-.052,z-.044+.024*math.sin(a)) for a in np.linspace(0,pi,6)]; [redondo(p,a,b,.0035,5,tampa=False) for a,b in zip(pt,pt[1:])]; return p
def batente(L,H,y=0.,w=.06,topo=True): p=P('batente'); [tubo(p,(x,y,0),(x,y,H+(w if topo else 0)),w,w+.02,.22) for x in(-w/2,L+w/2)]; topo and tubo(p,(-w,y,H+w/2),(L+w,y,H+w/2),w+.02,w,.15); return p
def quadro(p,x0,x1,z0,z1,y,w=.04): [tubo(p,(x,y,z0),(x,y,z1),w) for x in(x0+w/2,x1-w/2)]; [tubo(p,(x0+w,y,z),(x1-w,y,z),w) for z in(z0+w/2,z1-w/2)]
KIT={}
def portao(fn): KIT[fn.__name__]=fn; return fn
@portao
def basculante(L=3.0,H=2.2,seed=1):   # lambril em pé, duas fiadas de furo; sobe inteiro, com braço e contrapeso na caixa
    r=random.Random(seed); b=batente(L,H); g=.012; f=P('folha',(L/2,.03,H*.62)); quadro(f,g,L-g,.03,H-.01,.03); w=L-2*g; am=[(r.uniform(.4,w-.4),r.uniform(.35,.8),r.uniform(.12,.2),r.uniform(.006,.014)) for _ in range(3)]; co=folha_cor(w,H,am,1.,(w*.5,1.0)); zt=H-.24; chapa(f,lambril(w),.035,zt,7,.008,co,am,x0=g); [furos(f,g,L-g,zt+.05+.10*k,.10,.024,.008,co) for k in(0,1)]
    for x in(L*.33,L*.67): tubo(f,(x,.045,.05),(x,.045,zt),.03)
    for x in(-.03,L+.03): caixa(b,(x,.075,H/2),(.10,.09,H-.04),(.3,.2,.3)); redondo(b,(x*.6+L*.2 if 0 else x,.03,H*.62),(x+(.05 if x<0 else -.05),.03,H*.62),.014,8,(.8,.9,1.))
    tubo(f,(L/2-.09,-.014,.62),(L/2+.09,-.014,.62),.022,.022,.9); [tubo(f,(L/2+s*.09,.004,.62),(L/2+s*.09,-.02,.62),.02,.02,.9) for s in(-1,1)]; ferrolho(f,L-.12,-.004,.95); return dict(pecas=[b,f],mexe=[dict(no='folha',tipo='gira',eixo=[1,0,0],graus=[0,-86],desloca='o pivô sobe até H-0,10 e entra 0,55 m',som='contrapeso na caixa e batida seca')],cor=('#b9ab86','#8f8d7c'),idade=.06,camada=.05,metal=0.,limo=.35,lustro=.38)
@portao
def duas_folhas(L=3.2,H=2.4,seed=2):   # galvanizado de almofada em ponta de diamante, faixa de barra em cima, portinhola na folha da direita
    r=random.Random(seed); b=batente(L,H,w=.07); P2=[b]; mx_=[]; m=L/2
    for lado,x0,x1,s in(('esq',.01,m-.004,1),('dir',m+.004,L-.01,-1)):
        px=x0 if s>0 else x1; f=P('folha_'+lado,(px,.0,0)); quadro(f,x0,x1,.05,H-.015,.0,.05); zt=H-.42; tubo(f,(x0+.05,0,zt),(x1-.05,0,zt),.04); w=x1-x0-.10; n=int(round((w)/.125)); [tubo(f,(x0+.05+w*(i+.5)/n,0,zt+.02),(x0+.05+w*(i+.5)/n,0,H-.065),.018,.018,.2) for i in range(n)]
        nx=3; nz=4; co=folha_cor(w,H,(),1.25,(w*.95 if s>0 else w*.05,1.02)); dx,dz=w/nx,(zt-.12)/nz
        for i in range(nx):
            for k in range(nz):
                a,z=x0+.05+dx*i,.10+dz*k; e=.014; q=[(a,z),(a+dx,z),(a+dx,z+dz),(a,z+dz)]; g=.018; q2=[(a+g,z+g),(a+dx-g,z+g),(a+dx-g,z+dz-g),(a+g,z+dz-g)]; cx,cz=a+dx/2,z+dz/2; fu=r.uniform(-.004,.010); k0=len(f.v); v=[(u,-.012,t) for u,t in q]+[(u,-.017,t) for u,t in q2]+[(cx,-.012-.026+fu,cz)]; f.add(v,[(j,(j+1)%4,4+(j+1)%4,4+j) for j in range(4)]+[(4+j,4+(j+1)%4,8) for j in range(4)]); f.c[k0:]=[co(u-x0-.05,t) for u,_,t in v]
        f.add([(x0+.05,-.006,.10),(x1-.05,-.006,.10),(x1-.05,-.006,zt),(x0+.05,-.006,zt)],[(3,2,1,0)],(.3,.3,.3)); tubo(f,((x0+x1)/2,.012,.10),((x0+x1)/2,.012,zt),.03); [dobradica(f,px-s*.012,-.040,z,s) for z in(.30,H*.52,H-.30)]; P2.append(f); mx_.append(dict(no=f.n,tipo='gira',eixo=[0,0,1],graus=[0,100*s],som='dobradiça seca, chapa que treme'))
    f=P2[1]; caixa(f,(m+.012,-.030,1.02),(.05,.012,.62),(.5,.3,.4)); ferrolho(P2[2],m+.10,-.036,1.10); [redondo(P2[k],(m+s*.05,-.034,.03),(m+s*.05,-.034,.46),.008,8,(.8,.6,.6)) for k,s in((1,-1),)]; P2.append(corrente('corrente',m,-.012,1.36)); return dict(pecas=P2,mexe=mx_,cor=('#7d868b','#7d868b'),idade=.13,camada=0.,metal=1.,limo=1.,lustro=.42)
@portao
def correr(L=3.4,H=2.1,seed=3):   # chapa lisa azul, tinta sobre tinta, janelinha para o cachorro; corre no trilho para a direita, por dentro
    r=random.Random(seed); b=P('batente'); tubo(b,(-.04,0,0),(-.04,0,H+.12),.08,.10,.25); tubo(b,(L+.04,-.02,0),(L+.04,-.02,H+.12),.08,.06,.25); [redondo(b,(L+.06,.07+k*.11,H-.02),(L+.06,.07+k*.11,H+.07),.022,10,(.9,.8,.6)) for k in(0,)]; caixa(b,(L+.05,.06,H+.09),(.12,.16,.012),(.4,.2,.8))
    tr=P('trilho'); tr.add([(x,y,z) for x in(-.05,L*1.96) for y,z in((.02,.004),(.050,.004),(.058,.016),(.066,.016),(.074,.004),(.104,.004))],[(i,6+i,7+i,i+1) for i in range(5)],lambda q:(1. if .012<q[2] else .75,.35,.6))
    f=P('folha',(0,.062,0)); w=L+.10; y=.062; quadro(f,0,w,.065,H,y,.05); zt=H-.36; tubo(f,(.05,y,zt),(w-.05,y,zt),.04); n=int(w/.13); [tubo(f,(.05+(w-.10)*(i+.5)/n,y,zt),(.05+(w-.10)*(i+.5)/n,y,H-.05),.020,.020,.25) for i in range(n)]; [redondo(f,(x,y-.014,.050),(x,y+.014,.050),.045,14,(.95,.9,.3)) for x in(.35,w-.35)]
    am=[(r.uniform(.5,w-.5),r.uniform(.4,1.3),r.uniform(.10,.26),r.uniform(.008,.022)) for _ in range(5)]; cx,cz,l,al=.78,.44,.34,.20; co0=folha_cor(w-.08,zt,am,1.15,(.10,1.0)); co=lambda x,z:(min(1,co0(x,z)[0]+.6*math.exp(-(max(0,abs(x+.04-cx)-l/2)**2+max(0,abs(z-cz)-al/2)**2)/.05**2)),co0(x,z)[1],co0(x,z)[2]); B=lambda x,z:sum(q[3]*math.exp(-((x-q[0])**2+(z-q[1])**2)/q[2]**2) for q in am)
    j_=random.Random(SEM[0]*91+7); of=[(j_.random(),j_.random(),j_.choice((-1,1))) for _ in range(3)]
    def lisa(xa,xb,za,zb):
        nx=max(1,round((xb-xa)/.20)); nz=max(1,round((zb-za)/.17)); v=[(xa+(xb-xa)*i/nx,y-.026+B(xa+(xb-xa)*i/nx,za+(zb-za)*j/nz)*.8,za+(zb-za)*j/nz) for i in range(nx+1) for j in range(nz+1)]; k=len(f.v); f.add(v,[(i*(nz+1)+j,(i+1)*(nz+1)+j,(i+1)*(nz+1)+j+1,i*(nz+1)+j+1) for i in range(nx) for j in range(nz)],sm=True); f.c[k:]=[co(q[0]-.04,q[2]) for q in v]
        for q in range(len(f.uv)-nx*nz,len(f.uv)): a=[f.v[i] for i in f.f[q]]; o=of[sum(sum(i[0] for i in a)/4>w*e for e in(.36,.68))]; f.uv[q]=[(i[0]*o[2]/M+o[0],i[2]/M+o[1]) for i in a]
        f.add([(xa,y-.004,za),(xb,y-.004,za),(xb,y-.004,zb),(xa,y-.004,zb)],[(3,2,1,0)],(.3,.3,.3))
    lisa(.03,cx-l/2,.07,zt); lisa(cx+l/2,w-.03,.07,zt); lisa(cx-l/2,cx+l/2,.07,cz-al/2); lisa(cx-l/2,cx+l/2,cz+al/2,zt); quadro(f,cx-l/2-.012,cx+l/2+.012,cz-al/2-.012,cz+al/2+.012,y-.022,.016); [redondo(f,(cx+q,y-.020,cz-al/2),(cx+q,y-.020,cz+al/2),.006,6,(1.,.5,.3)) for q in(-.10,0,.10)]
    for x in(w*.36,w*.68): tubo(f,(x,y+.012,.11),(x,y+.012,zt),.03); f.add([(x-.004,y-.0285,z) for z in(.10,zt)]+[(x+.004,y-.0285,z) for z in(.10,zt)],[(0,2,3,1)],(.8,.3,1.))
    tubo(f,(.13,y-.052,.86),(.13,y-.052,1.12),.022,.022,1.); [tubo(f,(.13,y-.02,z),(.13,y-.055,z),.02,.02,1.) for z in(.87,1.11)]; ferrolho(f,.10,y-.034,1.26); return dict(pecas=[b,tr,f],mexe=[dict(no='folha',tipo='corre',eixo=[1,0,0],metros=[0,round(L*.94,2)],som='roldana no trilho com areia')],cor=('#33617f','#a9b0a4'),idade=.20,camada=.17,metal=0.,limo=.7,lustro=.5)
@portao
def social(L=3.6,H=2.3,seed=4):   # lambril cru de zinco: porta social à esquerda, garagem de uma folha à direita, tudo no mesmo batente
    r=random.Random(seed); b=batente(L,H,w=.07); xs=.92; tubo(b,(xs+.03,0,0),(xs+.03,0,H),.06,.08,.25); P2=[b]; mx_=[]
    for nome,x0,x1,px,s in(('porta_social',.008,xs-.004,.008,1),('folha',xs+.064,L-.008,L-.008,-1)):
        f=P(nome,(px,0,0)); w=x1-x0; quadro(f,x0,x1,.03,H-.012,.0,.04); zt=H-.26; tubo(f,(x0+.04,0,zt),(x1-.04,0,zt),.035); n=max(3,int(w/.095)); [tubo(f,(x0+.04+(w-.08)*(i+.5)/n,0,zt),(x0+.04+(w-.08)*(i+.5)/n,0,H-.05),.016,.030,.2) for i in range(n)]; am=[(r.uniform(.2,w-.2),r.uniform(.3,.9),r.uniform(.1,.2),r.uniform(.004,.012)) for _ in range(2)]; chapa(f,lambril(w,.13,.014,.010),.035,zt,5,-.022,folha_cor(w,H,am,.8,(w*.9 if s>0 else w*.06,1.02)),am,x0=x0); tubo(f,(x0+.04,.006,H*.45),(x1-.04,.006,H*.45),.03); [dobradica(f,px-s*.004,-.042,z,s) for z in(.28,H*.5,H-.28)]; P2.append(f); mx_.append(dict(no=nome,tipo='gira',eixo=[0,0,1],graus=[0,95*s],som='lata fina, mola de porta'))
    ferrolho(P2[2],xs+.17,-.036,1.15); P2.append(macaneta('macaneta',xs-.055,-.034,1.04,-1)); mx_.append(dict(no='macaneta',tipo='gira',eixo=[0,1,0],graus=[0,35],filho_de='porta_social')); return dict(pecas=P2,mexe=mx_,cor=('#979fa2','#979fa2'),idade=.07,camada=0.,metal=1.,limo=.45,lustro=.34)
@portao
def grade_lanca(L=2.6,H=1.9,seed=5):   # serralheiro antigo: barra redonda, lança batida, voluta e anel, saia de chapa embaixo
    b=batente(L,H-.10,w=.06,topo=False); P2=[b]; mx_=[]; m=L/2; [caixa(b,(x,0,H-.09),(.085,.105,.02),(.6,.2,1.)) for x in(-.03,L+.03)]
    for lado,x0,x1,s in(('esq',.01,m-.004,1),('dir',m+.004,L-.01,-1)):
        px=x0 if s>0 else x1; f=P('folha_'+lado,(px,0,0)); w=x1-x0; top=lambda x:H-.34+.20*math.sin(pi/2*min(1,((x-x0) if s>0 else(x1-x))/w)); [tubo(f,(x,0,.05),(x,0,top(x)),.035) for x in(x0+.018,x1-.018)]; [tubo(f,(x0+.035,0,z),(x1-.035,0,z),.030,.012) for z in(.10,.52,1.16)]; pt=[(x0+w*i/6,0,top(x0+w*i/6)) for i in range(7)]; [tubo(f,a,c,.030,.012,.2,.3) for a,c in zip(pt,pt[1:])]; n=round(w/.145)
        for i in range(1,n):
            x=x0+w*i/n; z=top(x); redondo(f,(x,0,.10),(x,0,z+.03),.0075,6,(.22,.15,.4),False); a=z+.03; k=len(f.v); f.add([(x-.008,-.008,a),(x+.008,-.008,a),(x+.008,.008,a),(x-.008,.008,a),(x-.021,0,a+.035),(x,-.007,a+.035),(x+.021,0,a+.035),(x,.007,a+.035),(x,0,a+.115)],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,8),(5,6,8),(6,7,8),(7,4,8)],(.35,0,.3))
        for i in range(n):   # S de vergalhão encostado nas duas barras, e anel embaixo; ponto de solda onde toca
            cx=x0+w*(i+.5)/n; R=w/n/2-.0095; sg=1 if (i%2==0)==(s>0) else -1; C=lambda t,d: (R*(1-.60*t)*math.cos(d-t*5.0),R*(1-.60*t)*math.sin(d-t*5.0))
            cima=[C(u,-pi*.5) for u in np.linspace(1,0,11)]; pts=[(cx-sg*q[0],0,.90+q[1]) for q in cima]+[(cx+sg*q[0],0,.90-2*R-q[1]) for q in cima[::-1][1:]]; fita(f,pts,.0055,4); fita(f,[(cx+R*math.cos(t),0,.60+R*math.sin(t)) for t in np.linspace(0,2*pi,15)[:-1]],.0055,4,True)
            [caixa(f,(cx+q*(R+.004),-.002,z),(.010,.014,.012),(.9,.1,1.)) for q,z in((-1,.90),(-1,.60))]
        co=folha_cor(w-.07,.42,(),1.2); chapa(f,[(0,0),(w*.25,.002),(w*.5,0),(w*.75,.003),(w-.07,0)],.105,.515,4,-.004,co,x0=x0+.035); [dobradica(f,px-s*.006,-.026,z,s) for z in(.28,1.30)]; P2.append(f); mx_.append(dict(no=f.n,tipo='gira',eixo=[0,0,1],graus=[0,100*s],som='ferro batendo em ferro, mola frouxa'))
    ferrolho(P2[2],m+.09,-.030,1.10); P2.append(corrente('corrente',m,0.,1.30)); return dict(pecas=P2,mexe=mx_,cor=('#3f4a45','#7b3a2c'),idade=.16,camada=.08,metal=0.,limo=.3,lustro=.45)
@portao
def aluminio(L=3.0,H=2.2,seed=6):   # branco de ripa: miolo deitado, faixa inclinada em cima, puxador de tubo comprido, corre com motor
    b=batente(L,H,w=.05); tr=P('trilho'); tr.add([(x,y,z) for x in(-.03,L*1.95) for y,z in((.03,.003),(.056,.003),(.064,.012),(.070,.012),(.078,.003),(.104,.003))],[(i,6+i,7+i,i+1) for i in range(5)],(.35,.4,.2)); mo=P('motor',(0,0,0),'plastico'); caixa(mo,(-.20,.20,.16),(.26,.18,.28)); caixa(mo,(-.20,.20,.02),(.30,.22,.03)); caixa(mo,(-.20,.105,.22),(.12,.012,.05))
    y=.067; f=P('folha',(0,y,0)); w=L+.05; quadro(f,0,w,.055,H-.02,y,.055); z1=H-.50; [tubo(f,(.055,y,z),(w-.055,y,z),.045) for z in(z1,.34)]; n=round((z1-.34-.045)/.105); h=(z1-.34-.045)/n
    for i in range(n): z=.3625+h*i; f.add([(x,y+a,z+c) for x in(.055,w-.055) for a,c in((-.012,.004),(-.020,.012),(-.020,h-.010),(-.012,h-.003),(-.006,h-.003))],[(k,5+k,6+k,k+1) for k in range(4)],(.08,.05,.35)); 
    f.add([(.055,y+.012,.36),(w-.055,y+.012,.36),(w-.055,y+.012,z1),(.055,y+.012,z1)],[(3,2,1,0)],(.1,.1,.1))
    za,zb=z1+.022,H-.075; q=zb-za; m=int((w-.11+q)/.085)
    for i in range(m): a=.055-q+.085*(i+.5); u0=max(0,(.055-a)/q); u1=min(1,(w-.055-a)/q); u1-u0>.08 and tubo(f,(a+q*u0,y,za+q*u0),(a+q*u1,y,za+q*u1),.034,.018,.08,.3)
    nb=int((w-.11)/.07); [tubo(f,(.055+(w-.11)*(i+.5)/nb,y,.11),(.055+(w-.11)*(i+.5)/nb,y,.32),.030,.018,.12,.3) for i in range(nb)]
    pu=P('puxador',(0,0,0),'cromado'); [redondo(pu,(.24+k*.10,y-.062,.72-.0*k),(.24+k*.10,y-.062,1.32),.013,10) for k in(0,)]; [redondo(pu,(.24,y-.02,z),(.24,y-.062,z),.009,8) for z in(.80,1.24)]
    k=int(w/.03); cr=P('cremalheira',(0,y,0)); caixa(cr,(w/2,y+.036,.19),(w-.1,.014,.022),(.5,.4,.2)); return dict(pecas=[b,tr,mo,f,pu,cr],mexe=[dict(no='folha',tipo='corre',eixo=[1,0,0],metros=[0,round(L*.94,2)],leva=['puxador','cremalheira'],som='motor de portão, 9 s para abrir; solto do motor corre na mão')],cor=('#d6d6d0','#d6d6d0'),idade=0.,camada=0.,metal=0.,limo=.25,lustro=.30)
def monta(nome,sem=0,**k):   # devolve objetos de Blender e a ficha
    SEM[0]=sem; D=KIT[nome](**k); obs=[]
    for p in D['pecas']:
        me=bpy.data.meshes.new(p.n); me.from_pydata([tuple(q-p.piv) for q in p.v],[],p.f); u=me.uv_layers.new(name='UVMap'); u.data.foreach_set('uv',[x for t in p.uv for q in t for x in q]); c=me.color_attributes.new('Col','FLOAT_COLOR','POINT'); c.data.foreach_set('color',[x for q in p.c for x in(*q,1.)]); me.polygons.foreach_set('use_smooth',p.sm); me.update(); o=bpy.data.objects.new(p.n,me); bpy.context.scene.collection.objects.link(o); o.location=p.piv; o['mat']=p.mat; o['superficie']={'ferro':'chapa_fina','cromado':'aco','plastico':'plastico'}[p.mat]; obs.append(o)
    ks=[o for o in obs]; D['tri']=sum(len(q.vertices)-2 for o in ks for q in o.data.polygons); return obs,D
def material(nome,cor,velha,idade,metal,limo,lustro,camada=.05,listra=True):   # o mesmo cálculo do LEIA.md, em nós: serve de gabarito para a Unreal
    m=bpy.data.materials.new(nome); m.use_nodes=True; T=m.node_tree; N,L=T.nodes,T.links; b=next(x for x in N if x.type=='BSDF_PRINCIPLED'); li=lambda h:[(((int(h[i:i+2],16)/255)+.055)/1.055)**2.4 for i in(1,3,5)]+[1]
    def tx(f,cs): t=N.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(O+f,check_existing=True); t.image.colorspace_settings.name=cs; return t.outputs[0]
    def ma(op,a,b_=None,c=None,cl=False):
        n=N.new('ShaderNodeMath'); n.operation=op; n.use_clamp=cl
        for i,q in enumerate((a,b_,c)):
            if q is None: continue
            if isinstance(q,(int,float)): n.inputs[i].default_value=q
            else: L.new(q,n.inputs[i])
        return n.outputs[0]
    def mi(f,a,c):
        n=N.new('ShaderNodeMix'); n.data_type='RGBA'; L.new(f,n.inputs[0]) if not isinstance(f,(int,float)) else setattr(n.inputs[0],'default_value',f)
        for i,q in((6,a),(7,c)): L.new(q,n.inputs[i]) if not isinstance(q,(list,tuple)) else setattr(n.inputs[i],'default_value',q)
        return n.outputs[2]
    def rampa(x,a,b_): n=N.new('ShaderNodeMapRange'); n.interpolation_type='SMOOTHSTEP'; L.new(x,n.inputs[0]); n.inputs[1].default_value=a; n.inputs[2].default_value=b_; return n.outputs[0]
    def vezes(c,f): n=N.new('ShaderNodeVectorMath'); n.operation='SCALE'; L.new(c,n.inputs[0]); L.new(f,n.inputs[3]); return n.outputs[0]
    s=N.new('ShaderNodeSeparateColor'); L.new(tx('T_kit_ferro_mascara.png','Non-Color'),s.inputs[0]); R,G,B=s.outputs[:3]; va=N.new('ShaderNodeVertexColor'); va.layer_name='Col'; vs=N.new('ShaderNodeSeparateColor'); L.new(va.outputs[0],vs.inputs[0]); vr,vg,vb=vs.outputs[:3]
    # perda = idade x (0,02 + 3,6 x apanha²): nasce no pé, na quina e no trinco; no meio da chapa quase nada. A tinta cai onde R < perda
    pe=ma('MULTIPLY',idade,ma('ADD',ma('MULTIPLY',ma('MULTIPLY',vr,vr),3.6),.02)); d=ma('SUBTRACT',pe,R); nu=rampa(d,-.004,.004); fundo=rampa(ma('ADD',d,ma('MULTIPLY',camada,ma('ADD',.35,ma('MULTIPLY',vr,1.4)))),-.004,.004); halo=rampa(d,-.16,.0)
    fe=tx('T_kit_ferro_ferrugem.jpg','sRGB'); vari=ma('ADD',.62,ma('MULTIPLY',B,.70)); nw=N.new('ShaderNodeRGB'); nw.outputs[0].default_value=li(cor); base=vezes(nw.outputs[0],vari); ol=N.new('ShaderNodeRGB'); ol.outputs[0].default_value=li(velha); velh=vezes(ol.outputs[0],vari)
    c=mi(fundo,base,velh); c=mi(ma('MULTIPLY',halo,min(.45,idade*3)),c,li('#7a4526')); es=ma('MULTIPLY',ma('MULTIPLY',G,ma('ADD',ma('MULTIPLY',vb,1.3),.10)),min(.95,.22+idade*4.5)); c=mi(es,c,vezes(li2(c),.42)) if 0 else mi(es,c,li('#4f2a18')); c=mi(nu,c,fe)
    su=ma('MULTIPLY',ma('MULTIPLY',vg,limo),ma('ADD',.45 if listra else .0,ma('MULTIPLY',G if listra else B,.9 if listra else 1.5)),cl=True); c=mi(su,c,li('#3d3b2a')); c=mi(ma('MULTIPLY',ma('SUBTRACT',1.,B),.10+.12*limo),c,li('#8a7a60')); L.new(c,b.inputs['Base Color'])
    ro=ma('ADD',lustro,ma('MULTIPLY',ma('SUBTRACT',B,.5),.35)); ro=ma('ADD',ro,ma('MULTIPLY',es,.3)); ro=ma('ADD',ma('MULTIPLY',ro,ma('SUBTRACT',1.,nu)),ma('MULTIPLY',nu,.86)); ro=ma('ADD',ro,ma('MULTIPLY',su,.4),cl=True); L.new(ro,b.inputs['Roughness']); L.new(ma('MULTIPLY',ma('SUBTRACT',1.,ma('MAXIMUM',nu,su)),metal*.75),b.inputs['Metallic'])
    nm=N.new('ShaderNodeNormalMap'); nm.inputs[0].default_value=1.; L.new(tx('T_kit_ferro_normal.jpg','Non-Color'),nm.inputs[1]); bu=N.new('ShaderNodeBump'); bu.inputs['Distance'].default_value=.0004; bu.inputs['Strength'].default_value=.8; L.new(ma('SUBTRACT',1.,ma('ADD',ma('MULTIPLY',nu,.7),ma('MULTIPLY',fundo,.3))),bu.inputs['Height']); L.new(nm.outputs[0],bu.inputs['Normal']); L.new(bu.outputs[0],b.inputs['Normal']); return m
FIXO=dict(cromado=dict(cor='#b9b7ae',velha='#b9b7ae',idade=.02,metal=1.,limo=.1,lustro=.26),plastico=dict(cor='#cfcdc4',velha='#cfcdc4',idade=0.,metal=0.,limo=.4,lustro=.5))
MED=dict(basculante=dict(L=3.0,H=2.2),duas_folhas=dict(L=3.2,H=2.4),correr=dict(L=3.4,H=2.1),social=dict(L=3.6,H=2.3),grade_lanca=dict(L=2.6,H=1.9),aluminio=dict(L=3.0,H=2.2))
if __name__=='__main__':
    F={}; from collections import OrderedDict
    for nome in(sys.argv[1:] or KIT):
        bpy.ops.wm.read_factory_settings(use_empty=True); obs,D=monta(nome,list(KIT).index(nome),**MED[nome]); k=MED[nome]; cs=[]
        for o in obs:
            m=bpy.data.materials.new('MI_kit_'+o['mat']); m.use_nodes=True; b=next(x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'); h=D['cor'][0] if o['mat']=='ferro' else FIXO[o['mat']]['cor']; b.inputs['Base Color'].default_value=[(((int(h[i:i+2],16)/255)+.055)/1.055)**2.4 for i in(1,3,5)]+[1]; b.inputs['Roughness'].default_value=.45; o.data.materials.append(m); o.name=nome+'_'+o.name
            v=np.array([q.co for q in o.data.vertices]); lo,hi=v.min(0),v.max(0); n=o.name
            if any(q in n for q in('trilho','macaneta','puxador','cremalheira')): continue
            q=[(lo,hi)] if 'batente' not in n else [((lo[0],lo[1],lo[2]),(0,hi[1],hi[2])),((k['L'],lo[1],lo[2]),hi)]
            for i,(a,c) in enumerate(q): a,c=np.array(a,float),np.array(c,float); me=bpy.data.meshes.new('u'); me.from_pydata([tuple((a,c)[(j>>s)&1][s] for s in range(3)) for j in range(8)],[],[(0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5)]); u=bpy.data.objects.new(f'UCX_{n}_{i:02d}',me); bpy.context.scene.collection.objects.link(u); u.location=o.location; u['superficie']=o['superficie']; u['grade']=nome=='grade_lanca' and 'folha' in n; cs.append(u)
        bpy.ops.export_scene.gltf(filepath=O+nome+'.gltf',export_format='GLTF_SEPARATE',export_yup=True,export_vertex_color='ACTIVE',export_all_vertex_colors=False,export_extras=True,export_animations=False)
        F[nome]=dict(medida=k,muda=dict(L='2,40 a 5,00 (duas_folhas, correr); 2,40 a 3,60 (basculante, aluminio); 3,00 a 5,00 (social); 1,00 a 3,20 (grade_lanca)',H='1,60 a 2,60'),triangulos=D['tri'],material={q:D[q] for q in('cor','idade','camada','metal','limo','lustro')},mexe=D['mexe']); print(nome,D['tri'],[o.name for o in obs],len(cs))
    a=json.load(open(O+'portoes.json')) if os.path.exists(O+'portoes.json') else {}; a.update(F); json.dump(a,open(O+'portoes.json','w'),indent=1,ensure_ascii=False)
