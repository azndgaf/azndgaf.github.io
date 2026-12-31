# Kit de fachada: casa de 5 m e prédio de módulo 3 x 3. Medida por número. python3 fachada.py -> prontos/kit-fachada/*.gltf + fachada.json
# Origem: canto esquerdo de baixo, na face da parede. X direita de quem olha da rua, -Y rua, Z cima.
import sys,os; AF_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,AF_+'/../kit-portao'); from miudos import *; import miudos as MI
OF=os.path.abspath(AF_+'/../../../unreal/prontos/kit-fachada')+'/'
MI.SUPM.update(pintura='reboco',pastilha='azulejo',bloco='reboco',aluminio='aco',vidro_claro='vidro_comum',vidro_fume='vidro_comum',cortina='tecido',preto='reboco',folha='folha',barro='louca',fibro='concreto',agua='plastico',persiana='plastico')
REG=[]   # o que a versão de longe precisa saber: paredes com vão, caixas grandes, panos
caixa0=caixa; muro0=muro
def caixa(p,c,s,cor=(.15,0,.2),R=None):
    d=sorted(s); R is None and d[1]>.30 and d[2]>.8 and REG.append(('cx',p.mat,tuple(c),tuple(s))); return caixa0(p,c,s,cor,R) if R is not None else caixa0(p,c,s,cor)
def muro(nome,x0,x1,z0,z1,y=0.,e=.14,**k): REG.append(('cx',k.get('mat','muro'),((x0+x1)/2,y,(z0+z1)/2),(x1-x0,e,z1-z0))); return muro0(nome,x0,x1,z0,z1,y,e,**k)
def pano(mat,*q): REG.append(('pano',mat,q))
def longe():   # até 300 triângulos: parede com o vão recortado, vidro escuro no fundo do vão, volumes grandes
    S={}; g=lambda m:S.setdefault(m,P(m,(0,0,0),m)); q4=lambda m,q:g(m).add(list(q),[(0,1,2,3)],(.2,.3,.1),[((a[0]+a[1])/M,a[2]/M) for a in q])
    for r in REG:
        if r[0]=='pa':
            _,m,L,H,V_,y,x0,z0=r; V_=[w for w in V_]; xs=sorted({x0,x0+L}|{a for w in V_ for a in w[:2]}); zs=sorted({z0,z0+H}|{a for w in V_ for a in w[2:]})
            for a,b in zip(xs,xs[1:]):
                ini=None
                for c,d in zip(zs,zs[1:]):   # junta em pé para gastar pouco
                    fu=any(w[0]-1e-4<=a and b<=w[1]+1e-4 and w[2]-1e-4<=c and d<=w[3]+1e-4 for w in V_)
                    if fu and ini is not None: q4(m,((a,y,ini),(b,y,ini),(b,y,c),(a,y,c))); ini=None
                    elif not fu and ini is None: ini=c
                if ini is not None: q4(m,((a,y,ini),(b,y,ini),(b,y,zs[-1]),(a,y,zs[-1])))
            for a,b,c,d in V_: q4('preto',((a,y+.1,c),(b,y+.1,c),(b,y+.1,d),(a,y+.1,d))); [q4(m,t) for t in(((a,y,c),(a,y+.1,c),(a,y+.1,d),(a,y,d)),((b,y+.1,c),(b,y,c),(b,y,d),(b,y+.1,d)))]
        elif r[0]=='cx': c,s=r[2],r[3]; x0,x1,y0,y1,z0,z1=c[0]-s[0]/2,c[0]+s[0]/2,c[1]-s[1]/2,c[1]+s[1]/2,c[2]-s[2]/2,c[2]+s[2]/2; [q4(r[1],t) for t in(((x0,y0,z0),(x1,y0,z0),(x1,y0,z1),(x0,y0,z1)),((x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)),((x0,y1,z0),(x0,y0,z0),(x0,y0,z1),(x0,y1,z1)),((x1,y0,z0),(x1,y1,z0),(x1,y1,z1),(x1,y0,z1)),((x0,y1,z0),(x1,y1,z0),(x1,y0,z0),(x0,y0,z0)))]
        else: q4(r[1],r[2])
    return S
def grade_(a,b,q): n=max(1,round((b-a)/q)); return [a+(b-a)*i/n for i in range(n+1)]
def parede(p,L,H,vaos=(),y=0.,x0=0.,z0=0.,esp=.16,q=.5,pe=False,topo=False):   # parede com vãos (x0,x1,z0,z1); requadro de 16 cm; água que escorre das pontas do peitoril
    REG.append(('pa',p.mat,L,H,list(vaos),y,x0,z0)); xs=sorted({round(v,4) for v in grade_(x0,x0+L,q)+[a for w in vaos for a in w[:2]]}); zs=sorted({round(v,4) for v in grade_(z0,z0+H,q)+[a for w in vaos for a in w[2:]]}); I=lambda i,k:i*len(zs)+k; v=[(x,y,z) for x in xs for z in zs]; off=round(R_(x0,z0,L)*4)*.3
    f=[(I(i,k),I(i+1,k),I(i+1,k+1),I(i,k+1)) for i in range(len(xs)-1) for k in range(len(zs)-1) if not any(a-1e-4<=xs[i] and xs[i+1]<=b+1e-4 and c-1e-4<=zs[k] and zs[k+1]<=d+1e-4 for a,b,c,d in vaos)]
    def cor(Q):
        x,_,z=Q; es=max([0]+[1.0 for a,b,c,d in vaos if (abs(x-a)<.02 or abs(x-b)<.02) and c-1.0<z<=c+.01 and z0+.02<z]); return(.15+.5*pe*max(0,1-(z-z0)/.5),min(1,.9*pe*max(0,1-(z-z0)/.6)+.45*topo*max(0,1-(z0+H-z)/.6)+.30*es),.25*es)
    p.add(v,f,cor,[((q_[0]+off)/M,q_[2]/M) for q_ in v])
    for a,b,c,d in vaos:
        for A,B,C,D in(((a,y,c),(a,y+esp,c),(a,y+esp,d),(a,y,d)),((b,y+esp,c),(b,y,c),(b,y,d),(b,y+esp,d)),((a,y+esp,d),(b,y+esp,d),(b,y,d),(a,y,d)),((a,y,c),(b,y,c),(b,y+esp,c),(a,y+esp,c))): p.add([A,B,C,D],[(0,1,2,3)],(.15,.12,.1))
def plano(p,a,b,c,d,cor=(.1,0,0),sm=False): p.mat in('pintura','vidro_fume') and REG.append(('pano',p.mat,(a,b,c,d))); p.add([a,b,c,d],[(0,1,2,3)],cor,sm=sm)
def peitoril(p,a,b,z,y=0.): caixa(p,((a+b)/2,y+.045,z-.012),(b-a+.08,.20,.028),(.3,.5,.2))
def esquadria(px,a,b,c,d,y,folhas=2,l=.035):   # quadro e folhas de correr
    [tubo(px,(x,y,c),(x,y,d),l,.06,.05,.1) for x in(a+l/2,b-l/2)]; [tubo(px,(a+l,y,z),(b-l,y,z),.06,l,.05,.1) for z in(c+l/2,d-l/2)]; w=(b-a)/folhas
    for i in range(1,folhas): tubo(px,(a+w*i,y-.012*(-1)**i,c+l),(a+w*i,y-.012*(-1)**i,d-l),.045,.028,.05,.1)
def recheio(V,C,PR,a,b,c,d,y,aberta=.25,seed=1):   # vidro, cortina com prega e o escuro atrás. Nunca cômodo de mentira
    plano(V,(a+.03,y,c+.03),(b-.03,y,c+.03),(b-.03,y,d-.03),(a+.03,y,d-.03)); r=random.Random(seed); m=(a+b)/2; g=(b-a)*aberta/2
    for x0,x1 in((a-.12,m-g),(m+g,b+.12)):
        n=max(8,int((x1-x0)/.045)); x1=max(x1,x0+.12); v=[(x0+(x1-x0)*i/n,y+.13+.022*math.sin(i*1.9+r.random()*.6),z) for i in range(n+1) for z in(c-.05,d+.06)]; C.add(v,[(i*2,(i+1)*2,(i+1)*2+1,i*2+1) for i in range(n)],(.1,.05,0),sm=True)
    plano(PR,(a-.5,y+.42,c-.4),(b+.5,y+.42,c-.4),(b+.5,y+.42,d+.4),(a-.5,y+.42,d+.4)); 
    for x,s in((a-.5,1),(b+.5,-1)): t=[(x,y+.10,c-.4),(x,y+.42,c-.4),(x,y+.42,d+.4),(x,y+.10,d+.4)]; plano(PR,*(t if s<0 else t[::-1]))
def persiana(px,a,b,c,d,y,desce=.4,passo=.05):   # de enrolar, com caixa
    caixa(px,((a+b)/2,y,d-.075),(b-a-.01,.13,.15),(.1,.2,.1)); n=int((d-.15-c)*desce/passo); z1=d-.15
    if n<1: return
    v=[]; [v.extend([(x,y-.004,z1-passo*k),(x,y-.013,z1-passo*(k+.5)),(x,y-.004,z1-passo*(k+.92)),(x,y+.004,z1-passo*(k+.96))]) for x in(a+.02,b-.02) for k in range(n)]; N_=4*n; p0=len(px.v); px.add(v,[(i,i+1,N_+i+1,N_+i) for i in range(N_-1)],lambda q:(.08,.10+.12*max(0,1-(q[2]-c)/.8),.1)); caixa(px,((a+b)/2,y-.004,z1-passo*n-.012),(b-a-.04,.02,.03),(.2,.2,.1))
def condensador(p,x,y,z): caixa(p,(x,y-.17,z),(.72,.26,.50),(.1,.3,.2)); [caixa(p,(x-.10,y-.303,z-.18+.045*k),(.44,.006,.012),(.2,.4,.1)) for k in range(9)]; [caixa(p,(x+s*.26,y-.15,z-.27),(.03,.32,.03),(.7,.4,.8)) for s in(-1,1)]; redondo(p,(x+.39,y-.10,z-.1),(x+.39,y-.02,z-.9),.016,6,(.1,.3,.2))
def torno(p,perfil,c,n=8,cor=(.15,.2,.1),tampa=False): c=np.array(c,float); m=len(perfil); v=[c+np.array([r*math.cos(2*pi*i/n),r*math.sin(2*pi*i/n),z]) for r,z in perfil for i in range(n)]; p.add(v,[(k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for k in range(m-1) for i in range(n)]+([tuple(range((m-1)*n,m*n))] if tampa else []),cor,sm=True)
def planta(pf,pv,x,y,z,h=.7,seed=1,vaso=True,n=11):   # folha de arco, vaso de barro
    r=random.Random(seed); z0=z
    if vaso: torno(pv,[(.09,0),(.13,.22),(.145,.23),(.145,.26),(.12,.26),(.11,.22),(0,.22)],(x,y,z),10,(.2,.5,.1)); z0=z+.22
    for i in range(n):
        a=2*pi*i/n+r.uniform(-.3,.3); l=h*r.uniform(.6,1.1); w=.022+.035*r.random(); d=np.array([math.cos(a),math.sin(a),0]); s=np.array([-d[1],d[0],0]); pt=[np.array([x,y,z0])+d*l*(.10+.62*t*t)*(1 if t else .05)+np.array([0,0,l*(1.05*t-.55*t*t*t)]) for t in(0,.35,.7,1)]; v=[]; [v.extend([q-s*w*k,q+s*w*k]) for q,k in zip(pt,(.5,1.,.8,.05))]; pf.add(v,[(k*2,k*2+1,k*2+3,k*2+2) for k in range(3)],(r.uniform(.2,.9),0,0),sm=True)
def laje_(p,x0,x1,y0,y1,z,e=.12): caixa(p,((x0+x1)/2,(y0+y1)/2,z-e/2),(x1-x0,y1-y0,e),(.3,.45,.2)); [caixa(p,((x0+x1)/2,y0+.05,z-e-.004),(x1-x0,.02,.012),(.3,.8,.3))]
KF={}
def mod(fn): KF[fn.__name__]=fn; return fn
def novo(par='pintura'): D={}; g=lambda n,m=None:D.setdefault(n,P(n,(0,0,0),m or n)); g('parede',par); return D,g
# ---------- prédio: módulo de 3 x 3
@mod
def predio_quarto(L=2.7,H=2.8,desce=.45,ac=True,seed=1,par='pastilha'): D,g=novo(par); a,b,c,d=.75,2.25,1.0,2.35; parede(g('parede'),L,H,[(a,b,c,d)]); peitoril(g('concreto','cimento'),a,b,c); esquadria(g('aluminio'),a,b,c,d,.09); recheio(g('vidro_claro'),g('cortina'),g('preto'),a,b,c,d,.09,(.0,.25,.5)[seed%3],seed); persiana(g('persiana'),a,b,c,d,.035,desce); ac and condensador(g('ar','plastico'),1.5,0.,.55); return D
@mod
def predio_servico(L=2.7,H=2.8,seed=1,par='pastilha'):   # cozinha, vitrô do banheiro e cobogó da área de serviço com roupa atrás
    D,g=novo(par); v=[(.35,1.15,1.15,2.05),(1.60,2.45,1.05,2.25)]; parede(g('parede'),L,H,v); [peitoril(g('concreto','cimento'),q[0],q[1],q[2]) for q in v]; esquadria(g('aluminio'),*v[0],.09); recheio(g('vidro_claro'),g('cortina'),g('preto'),*v[0],.09,.1,seed); a,b,c,d=v[1]; co=g('cobogo','cimento'); nx,nz=5,6; dx,dz=(b-a)/nx,(d-c)/nz
    for i in range(nx+1): caixa(co,(a+dx*i,.07,(c+d)/2),(.026,.09,d-c),(.2,.35,.2))
    for k in range(nz+1): caixa(co,((a+b)/2,.07,c+dz*k),(b-a,.086,.026),(.2,.55,.2))
    for i in range(nx):
        for k in range(nz): x,z=a+dx*(i+.5),c+dz*(k+.5); [caixa(co,(x,.07,z),(.018,.07,math.hypot(dx,dz)*.86),(.2,.35,.2),np.array([[math.cos(t),0,math.sin(t)],[0,1,0],[-math.sin(t),0,math.cos(t)]])) for t in((.72,) if (i+k)%2 else (-.72,))]
    plano(g('preto'),(a-.4,.75,c-.4),(b+.4,.75,c-.4),(b+.4,.75,d+.4),(a-.4,.75,d+.4)); r=random.Random(seed); [plano(g('cortina'),(a+.05+.3*k,.34,d-.15-r.uniform(.45,.75)),(a+.27+.3*k,.36,d-.15-.55),(a+.27+.3*k,.36,d-.15),(a+.05+.3*k,.34,d-.15)) for k in range(3)]; return D
@mod
def predio_sacada(L=2.7,H=2.8,tipo='grade',av=1.1,seed=1,par='pastilha'):   # tipo: parede | grade | vidro
    D,g=novo(par); a,b,c,d=.30,L-.30,.02,2.25; parede(g('parede'),L,H,[(a,b,c,d)]); esquadria(g('aluminio'),a,b,c,d,.09,2,.05); recheio(g('vidro_claro'),g('cortina'),g('preto'),a,b,c,d,.09,(.6,.2,.0,.35)[seed%4],seed); q=g('concreto','cimento'); laje_(q,0.02,L-.02,-av,0,0.); y=-av+.05; f=g('ferro'); h=1.08
    if tipo=='parede': w=g('guarda','pintura'); s=.10; v=[(.02,-av,-.12),(L-.02,-av,-.12),(L-.02,-av-s,h),(.02,-av-s,h),(L-.02,-av-s+.10,h),(.02,-av-s+.10,h),(L-.02,-av+.10,0),(.02,-av+.10,0)]; w.add(v,[(0,1,2,3),(3,2,4,5),(5,4,6,7)],lambda q_:(.2,.55 if q_[2]>1 or q_[2]<0 else .3,.3)); [w.add([(x,-av,-.12),(x,0,-.12),(x,0,h),(x,-av-s,h),(x+t,-av,0),(x+t,0,0),(x+t,0,h),(x+t,-av-s,h)],[(3,2,1,0),(4,5,6,7),(2,3,7,6)] if t>0 else [(0,1,2,3),(7,6,5,4),(6,7,3,2)],(.2,.35,.2)) for x,t in((.02,.09),(L-.02,-.09))]
    else:
        for x in(.05,L/2,L-.05): tubo(f,(x,y,0),(x,y,h),.04)
        tubo(f,(.03,y,h),(L-.03,y,h),.055,.03); [tubo(f,(x,y,h),(x,0,h),.055,.03) for x in(.05,L-.05)]
        if tipo=='grade': tubo(f,(.05,y,.10),(L-.05,y,.10),.03); n=22; [redondo(f,(.05+(L-.10)*i/n,y,.10),(.05+(L-.10)*i/n,y,h),.007,5,(.25,.15,.4),False) for i in range(1,n)]; [redondo(f,(x,y+(av-.05)*k/6,.03),(x,y+(av-.05)*k/6,h),.007,5,(.25,.15,.4),False) for x in(.05,L-.05) for k in range(1,6)]
        else: V=g('vidro_fume'); [plano(V,(x0,y,.07),(x1,y,.07),(x1,y,h-.05),(x0,y,h-.05)) for x0,x1 in((.09,L/2-.04),(L/2+.04,L-.09))]; [plano(V,(x,y+.05,.07),(x,-.03,.07),(x,-.03,h-.05),(x,y+.05,h-.05)) for x in(.05,L-.05)]
    r=random.Random(seed); F=g('folha'); B=g('barro'); [planta(F,B,x,y+.24,.0,h_,seed+k) for k,(x,h_) in enumerate(((.38,1.0),(L-.40,.7),(.78,.5))[:1+seed%3])]; return D
@mod
def predio_pilar(L=.9,H=2.8,saca=.14,par='pintura'): D,g=novo(par); w=g('parede'); parede(w,L,H,y=-saca); [w.add([(x,-saca,0),(x,0,0),(x,0,H),(x,-saca,H)],[(0,1,2,3) if x==0 else (3,2,1,0)] if 0 else [(3,2,1,0) if x==0 else (0,1,2,3)],(.2,.3,.2)) for x in(0.,L)]; return D
@mod
def predio_topo(L=2.7,H=1.1,par='pintura'): D,g=novo(par); parede(g('parede'),L,H,topo=True); D['rufo']=pingadeira('rufo',0,L,H,.07,.16); return D
@mod
def predio_pilotis(L=2.7,H=2.8,fundo=3.0,par='pintura'):   # térreo aberto: coluna, forro, parede lá atrás
    D,g=novo(par); parede(g('parede'),L,H,y=fundo,pe=True); q=g('concreto','cimento'); caixa(q,(.20,.35,H/2-.15),(.36,.60,H-.3),(.25,.3,.2)); caixa(q,(L/2,.12,H-.17),(L,.24,.34),(.3,.5,.3)); plano(g('forro','pintura'),(0,0,H-.30),(L,0,H-.30),(L,fundo,H-.30),(0,fundo,H-.30)); A=g('luz','aceso'); caixa(A,(L/2+.2,fundo*.5,H-.33),(.5,.12,.04)); return D
# ---------- casa: andar de cima de 5 m, senta em cima do portão
@mod
def casa_janelas(L=4.5,H=2.8,seed=1,par='pintura'): D,g=novo(par); v=[(.7,1.9,.95,2.05),(3.0,4.3,.95,2.05)]; w=g('parede'); parede(w,L,H,v,topo=True); [(peitoril(g('concreto','cimento'),*q[:3]),esquadria(g('aluminio'),*q,.09,2+(i==1)),recheio(g('vidro_claro'),g('cortina'),g('preto'),*q,.09,.2*i,seed+i)) for i,q in enumerate(v)]; f=g('ferro'); [redondo(f,(v[0][0]+.12*k,-.035,v[0][2]-.02),(v[0][0]+.12*k,-.035,v[0][3]+.02),.0065,5,(.3,.2,.4),False) for k in range(1,10)]; [tubo(f,(v[0][0]-.04,-.035,z),(v[0][1]+.04,-.035,z),.024,.010) for z in(1.0,1.5,2.0)]; condensador(g('ar','plastico'),2.45,0,1.75); D['rufo']=pingadeira('rufo',0,L,H,.06,.16); return D
@mod
def casa_balaustre(L=4.5,H=2.8,av=.75,seed=2,par='pintura'):   # sacada de balaústre de cimento, porta e janela
    D,g=novo(par); v=[(.6,1.5,.02,2.15),(2.4,3.9,.95,2.10)]; parede(g('parede'),L,H,v,topo=True); esquadria(g('aluminio'),*v[0],.09,2); recheio(g('vidro_claro'),g('cortina'),g('preto'),*v[0],.09,.0,seed); esquadria(g('aluminio'),*v[1],.09,3); peitoril(g('concreto','cimento'),*v[1][:3]); recheio(g('vidro_claro'),g('cortina'),g('preto'),*v[1],.09,.3,seed+3); q=g('concreto','cimento'); laje_(q,0,L,-av,0,0.,.14); laje_(q,0,L,-av-.05,0.,H+.12,.12); y=-av+.11; B=g('balaustre','pintura'); pf=[(.045,.10),(.045,.14),(.025,.18),(.062,.34),(.030,.56),(.022,.66),(.045,.72),(.045,.76)]; n=int((L-.7)/.19); [torno(B,pf,(.35+(L-.7)*(i+.5)/n,y,0),7) for i in range(n)]; caixa(B,(L/2,y,.05),(L-.02,.16,.10),(.4,.7,.3)); caixa(B,(L/2,y,.80),(L-.02,.18,.09),(.4,.6,.3)); [caixa(B,(x,y,.44),(.24,.20,.88),(.3,.4,.2)) for x in(.13,L/2,L-.13)]; planta(g('folha'),g('barro'),1.95,-.38,0,.9,seed); [planta(g('folha'),g('barro'),x,y,.845,.35,seed+k,True,9) for k,x in enumerate((.9,3.4))]; return D
@mod
def casa_laje(L=4.5,H=1.5,seed=3,par='bloco'):   # a obra parou aqui: mureta de bloco, espera de ferro, caixa-d'água, varal
    D,g=novo(par); parede(g('parede'),L,1.05,topo=True); q=g('concreto','cimento'); caixa(q,(L/2,2.2,-.06),(L,4.7,.12),(.3,.5,.2)); caixa(q,(L/2,.07,.0),(L,.20,.14),(.3,.7,.3)); w=g('parede'); parede(w,L,1.05,y=.14,topo=True); f=g('ferro')
    for x in(.12,L/2,L-.12): caixa(q,(x,.08,.75),(.20,.20,1.5),(.3,.6,.3)); [redondo(f,(x+a,.08+b,1.45),(x+a*(1.2+c),.08+b*1.3,2.05+.09*c),.005,5,(.95,.2,.5),False) for a,b,c in((-.06,-.06,0),(.06,-.06,1.),(-.06,.06,-.6),(.06,.06,.4))]
    A=g('agua'); caixa(q,(3.6,2.4,.55),(1.2,1.2,1.1),(.3,.5,.3)); torno(A,[(.46,0),(.49,.10),(.545,.55),(.575,.57),(.575,.61),(.58,.61),(.56,.66),(.30,.73),(0,.75)],(3.6,2.4,1.10),28,(.1,.35,.1)); redondo(A,(3.05,2.4,1.55),(2.98,2.4,.05),.02,6,(.1,.2,0)); [redondo(f,(x,1.1,0),(x,1.1,1.95),.018,7,(.5,.2,.4)) for x in(.4,2.7)]; redondo(f,(.4,1.1,1.9),(2.7,1.1,1.9),.003,4,(.1,0,0),False); r=random.Random(seed); C=g('cortina')
    for k in range(4): x=.6+.55*k; h=r.uniform(.5,.85); n=6; v=[(x+.42*i/n,1.1+.03*math.sin(i*1.7+k)*z_,1.9-h*z_) for i in range(n+1) for z_ in(0,.5,1.)]; C.add(v,[(i*3+j+1,(i+1)*3+j+1,(i+1)*3+j,i*3+j) for i in range(n) for j in range(2)],(.1,0,0),sm=True)
    return D
@mod
def embasamento(L=.9,H=3.,par='pintura'):   # desce da soleira para dentro da ladeira: enterre o que sobrar, nunca aparece vão
    D,g=novo(par); parede(g('parede'),L,H,z0=-H,q=.45); w=g('parede'); [w.add([(x,0,-H),(x,3.,-H),(x,3.,0),(x,0,0)],[(0,1,2,3) if x else (3,2,1,0)],(.4,.6,.2),[(q/M,z/M) for q,z in((0,-H),(3,-H),(3,0),(0,0))]) for x in(0.,L)]; caixa(g('concreto','cimento'),(L/2,.07,-.06),(L,.18,.12),(.3,.7,.3)); return D
@mod
def embasamento_degraus(L=.9,n=6,par='pintura'):   # escada de cimento para a porta que ficou no alto; cada degrau 17,5 x 28
    D,g=novo(par); D.pop('parede',0); q=g('parede',par); [caixa(q,(L/2,-.14-.28*k,(-.175*k-3.)/2-.0),(L,.28,3.-.175*k),(.4,.6,.3)) for k in range(n)]; return D
def dupla(nome):   # material de duas faces, com vidro de verdade
    m=bpy.data.materials.new(nome); m.use_nodes=True; return m,m.node_tree.nodes['Principled BSDF']
hx=lambda h:[(((int(h[i:i+2],16)/255)+.055)/1.055)**2.4 for i in(1,3,5)]+[1]
def liso(nome,cor,r=.6,metal=0.,emite=0.,alfa=1.): m,b=dupla(nome); b.inputs['Base Color'].default_value=hx(cor); b.inputs['Roughness'].default_value=r; b.inputs['Metallic'].default_value=metal; b.inputs['Alpha'].default_value=alfa; b.inputs['Emission Color'].default_value=hx(cor); b.inputs['Emission Strength'].default_value=emite; return m
def pastilha(nome,cor,limo=.6):
    m=mat_muro(nome,'#ffffff','#ffffff',0.,limo,0.,'pastilha',True); T=m.node_tree; i=next(n for n in T.nodes if n.type=='TEX_IMAGE' and n.image.name.endswith('pastilha.jpg')); al=[l.to_socket for l in i.outputs[0].links]; x=T.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs[0].default_value=1; x.inputs[7].default_value=hx(cor); T.links.new(i.outputs[0],x.inputs[6]); [T.links.new(x.outputs[2],s) for s in al]
    for n in T.nodes:
        if n.type=='BUMP': n.inputs['Strength'].default_value=0
    b=next(n for n in T.nodes if n.type=='BSDF_PRINCIPLED'); s=b.inputs['Roughness'].links[0].from_socket; k=T.nodes.new('ShaderNodeMath'); k.operation='MULTIPLY'; k.inputs[1].default_value=.42; T.links.new(s,k.inputs[0]); T.links.new(k.outputs[0],b.inputs['Roughness']); return m
def basicos(noite): d=dict(aluminio=liso('F_al','#b5b5b0',.35,.6),vidro_claro=liso('F_vc','#1a2326',.05,0,0,.42),vidro_fume=liso('F_vf','#14181a',.06,0,0,.74),preto=liso('F_pr','#0b0b0c',.9),barro=liso('F_ba','#a0593a',.8),folha=liso('F_fo','#38552a',.55),agua=liso('F_ag','#2c5f92',.45),persiana=liso('F_pe','#bdb9ab',.55),ferro=K_mat('F_fe','#2f3336'),cimento=K_mat('F_ci','#98917f',1.),plastico=liso('F_pl','#c9c7bd',.5)); return d
def K_mat(n,cor,limo=.5): return material(n,cor,cor,.03 if limo<1 else 0.,0.,limo,.45 if limo<1 else .85,0.,False)
MEXE=[]; CAIXAS=[]   # peça que mexe: dict(nos,tipo,...); caixa de colisão própria: (min,max,superficie[,no])
def cacos(q,seed,n=None):   # quebra um pano de vidro (4 cantos, deitado em x ou y) em cacos convexos; cada um com origem no meio
    a,b,c,d=[np.array(k,float) for k in q]; U,W=b-a,d-a; lu,lw=np.linalg.norm(U),np.linalg.norm(W); U/=lu; W/=lw; N=np.cross(U,W); r=random.Random(seed); n=n or max(9,min(24,int(9+lu*lw*7))); ip=(lu*r.uniform(.3,.7),lw*r.uniform(.35,.7)); S=[]
    while len(S)<n: e=min(lu,lw)*.75*r.random()**1.6; t=r.uniform(0,6.28); p=(ip[0]+e*math.cos(t)*lu/min(lu,lw),ip[1]+e*math.sin(t)*lw/min(lu,lw)); 0<p[0]<lu and 0<p[1]<lw and S.append(p)
    out=[]
    for i,s in enumerate(S):
        pol=[(0,0),(lu,0),(lu,lw),(0,lw)]
        for j,o in enumerate(S):
            if j==i or not pol: continue
            m=((s[0]+o[0])/2,(s[1]+o[1])/2); nx,ny=o[0]-s[0],o[1]-s[1]; f=lambda p:(p[0]-m[0])*nx+(p[1]-m[1])*ny; nv=[]
            for k in range(len(pol)):
                p,q_=pol[k],pol[(k+1)%len(pol)]; fp,fq=f(p),f(q_)
                if fp<=0: nv.append(p)
                if fp*fq<0: t=fp/(fp-fq); nv.append((p[0]+(q_[0]-p[0])*t,p[1]+(q_[1]-p[1])*t))
            pol=nv
        if len(pol)<3: continue
        ar=abs(sum(pol[k][0]*pol[(k+1)%len(pol)][1]-pol[(k+1)%len(pol)][0]*pol[k][1] for k in range(len(pol))))/2; g=(sum(p[0] for p in pol)/len(pol),sum(p[1] for p in pol)/len(pol)); borda=any(min(p[0],p[1],lu-p[0],lw-p[1])<1e-6 for p in pol); L3=[a+U*p[0]+W*p[1] for p in pol]; out.append(dict(v=[p+N*.002 for p in L3]+[p-N*.002 for p in L3],n=len(pol),c=a+U*g[0]+W*g[1],kg=round(ar*.004*2500,3),preso=borda and r.random()<.4))
    return out
def exporta(KF,OF,arqj,quebra=False,junta=False):
    os.makedirs(OF,exist_ok=True); FI=json.load(open(OF+arqj)) if junta and os.path.exists(OF+arqj) else {}; sai=lambda arq:bpy.ops.export_scene.gltf(filepath=OF+arq+'.gltf',export_format='GLTF_SEPARATE',export_yup=True,export_vertex_color='ACTIVE',export_all_vertex_colors=False,export_extras=True,export_animations=False)
    def mt(o,p,dois): m=bpy.data.materials.new('MI_kit_'+p.mat); m.use_nodes=True; m.use_backface_culling=not dois; o.data.materials.append(m)
    for nome,fn in KF.items():
        for var in(('parede','grade','vidro') if nome=='predio_sacada' else (None,)):
            bpy.ops.wm.read_factory_settings(use_empty=True); REG.clear(); MEXE.clear(); CAIXAS.clear(); D=fn(tipo=var) if var else fn(); PL=longe(); arq=nome+('_'+var if var else ''); t={}; panos=[]
            for k,p in D.items():
                if not p.f: continue
                if quebra and p.mat=='vidro_claro' and all(len(f)==4 for f in p.f):   # cada pano é um nó, para sumir sozinho
                    for n_,f in enumerate(p.f): u=P(f'{k}_{n_}',p.piv,p.mat); u.add([p.v[j] for j in f],[tuple(range(4))],(.1,0,0)); o=MI.faz(u); o.name=f'{arq}_{k}_{n_}'; mt(o,p,True); panos.append((f'{k}_{n_}',[p.v[j] for j in f],p))
                else: p.n=k; o=MI.faz(p); o.name=arq+'_'+k; mt(o,p,p.mat in("hera","fibro","telha",'folha','cortina','vidro_claro','vidro_fume'))
                t[k]=sum(len(f)-2 for f in p.f)
            base=D.get('parede') or D.get('aluminio') or next(iter(D.values())); v=np.array([q for q in base.v]); a,c=v.min(0),v.max(0); bx_=[((a[0],0,a[2]),(c[0],.2,c[2]))] if 'pilotis' not in nome else [((.02,.05,0),(.38,.65,2.7)),((0,3.,0),(3,3.2,3))]
            if 'sacada' in arq or 'balaustre' in arq: L_=c[0]; w=1.1 if 'sacada' in arq else .75; bx_+=[((0,-w,-.13),(L_,0,0)),((0,-w,0),(L_,-w+.1,1.08 if w>1 else .88))]
            bx_=[(a,c,MI.SUPM[base.mat],None) for a,c in bx_] if not CAIXAS else [(q+(None,))[:4] for q in CAIXAS]
            for i,(a,c,su,no) in enumerate(bx_): pv=np.array(D[no].piv if no else (0,0,0),float); me=bpy.data.meshes.new('u'); me.from_pydata([tuple(float((a,c)[(j>>s)&1][s]-pv[s]) for s in range(3)) for j in range(8)],[],[(0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5)]); u=bpy.data.objects.new(f'UCX_{arq}_{no+"_" if no else ""}{i:02d}',me); u.location=pv; bpy.context.scene.collection.objects.link(u); u['superficie']=su
            sai(arq); FI[arq]=dict(triangulos=sum(t.values()),pecas=t); print(arq,sum(t.values()))
            if MEXE: FI[arq]['mexe']=[dict(m,pivo=[round(float(x),3) for x in(D[m['nos'][0]].piv[0],D[m['nos'][0]].piv[2],-D[m['nos'][0]].piv[1])]) for m in MEXE]
            if panos:
                bpy.ops.wm.read_factory_settings(use_empty=True); Q={}; T_=0
                for w,(no,q,p) in enumerate(panos):
                    Q[no]=[]
                    for j,c in enumerate(cacos(q,w*31+len(arq))): n=c['n']; u=P('c',c['c'],p.mat); u.add(c['v'],[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(k,n+k,n+(k+1)%n,(k+1)%n) for k in range(n)],(.3,0,0)); o=MI.faz(u); o.name=f'{no}__caco_{j:02d}'; mt(o,p,False); T_+=sum(len(f)-2 for f in u.f); Q[no].append(dict(no=o.name,kg=c['kg'],fica_no_quadro=c['preso']))
                os.makedirs(OF+'cacos',exist_ok=True); sai('cacos/'+arq); FI[arq]['quebra']=dict(arquivo=f'cacos/{arq}.gltf',triangulos=T_,panos=Q)
            bpy.ops.wm.read_factory_settings(use_empty=True); tl=0
            for k,p in PL.items(): p.n=arq+'_longe_'+k; o=MI.faz(p); mt(o,p,False); tl+=sum(len(f)-2 for f in p.f)
            sai(arq+'_longe'); FI[arq]['longe']=tl
    json.dump(FI,open(OF+arqj,'w'),indent=1,ensure_ascii=False)
