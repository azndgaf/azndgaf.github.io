# Kit de portaria: do hall de 1955 à guarita de vidro de hoje. python3 portaria.py -> prontos/kit-portaria
from bairros import *
KP={}
def por(fn): KP[fn.__name__]=fn; return fn
def vidraca(V,Q,x0,x1,z0,z1,y,n=1,l=.05): 
    w=(x1-x0)/n; [tubo(Q,(x0+w*i,y,z0),(x0+w*i,y,z1),l,.07) for i in range(n+1)]; [tubo(Q,(x0,y,z),(x1,y,z),.07,l) for z in(z0+l/2,z1-l/2)]; [plano(V,(x0+w*i+l/2,y,z0+l),(x0+w*(i+1)-l/2,y,z0+l),(x0+w*(i+1)-l/2,y,z1-l),(x0+w*i+l/2,y,z1-l)) for i in range(n)]
def porta_v(V,Q,x0,x1,H,y): vidraca(V,Q,x0+.05,x1-.05,.02,H,y,1,.07); redondo(Q,(x1-.16,y-.06,.75),(x1-.16,y-.06,1.55),.015,8); [redondo(Q,(x1-.16,y-.06,z),(x1-.16,y,z),.009,6) for z in(.85,1.45)]; caixa(Q,((x0+x1)/2,y-.04,H-.09),(.24,.05,.07))
@por
def guarita(L=3.6,H=2.8,par='pintura'):   # vidro escuro, passa-volume, marquise, câmera, interfone, floreira
    D,g=novo(par); a,b,c,d=.45,2.95,1.10,2.15; w=g('parede'); parede(w,L,H,[(a,b,c,d)],pe=True); [w.add([(x,0,0),(x,2.4,0),(x,2.4,H),(x,0,H)],[(0,1,2,3) if x else (3,2,1,0)],(.2,.4,.2)) for x in(0.,L)]; q=g('concreto','cimento'); laje_(q,-.5,L+.5,-.9,2.5,H+.16,.16); al=g('aluminio'); vidraca(g('vidro_fume'),al,a+.03,b-.03,c+.03,d-.03,.08,3); plano(g('preto'),(a-.3,.9,c-.3),(b+.3,.9,c-.3),(b+.3,.9,d+.3),(a-.3,.9,d+.3)); caixa(g('luz','aceso'),(1.7,.75,2.12),(.6,.1,.03)); caixa(al,(2.55,-.02,.80),(.52,.05,.30),(.3,.2,.4)); caixa(al,(2.55,-.05,.80),(.44,.02,.22),(.5,.2,.6)); D['campainha']=interfone(.24,1.35,0.); camera(g('camera','plastico'),.24,0,2.55); camera(g('camera','plastico'),3.18,0,2.55,-1); [caixa(g('luz','aceso'),(x,-.45,H-.012),(.14,.14,.02)) for x in(.5,1.7,2.9)]; B=g('floreira','cimento'); caixa(B,(1.5,-.45,.20),(2.4,.45,.40),(.3,.5,.3)); [planta(g('folha'),g('barro'),.5+.25*k,-.45+.06*(-1)**k,.38,.42,k,False,12) for k in range(9)]; return D
def folha_p(D,nome,x0,x1,z0,z1,y,l=.06,lado=1,vidro=True):   # porta de vidro com quadro, nó próprio, gira na dobradiça
    pv=(x0 if lado>0 else x1,y,0); q=D[nome]=P(nome,pv,'aluminio'); V=D[nome+'_vidro']=P(nome+'_vidro',pv,'vidro_claro'); vidraca(V,q,x0,x1,z0,z1,y,1,l); xp=(x1-.13) if lado>0 else (x0+.13); redondo(q,(xp,y-.06,.80),(xp,y-.06,1.50),.014,8); [redondo(q,(xp,y-.06,z),(xp,y,z),.009,6) for z in(.9,1.4)]; REG.append(('pano','vidro_fume',((x0,y,z0),(x1,y,z0),(x1,y,z1),(x0,y,z1)))); CAIXAS.append(((x0,y-.03,z0),(x1,y+.03,z1),'vidro_temperado',nome)); return [nome,nome+'_vidro']
@por
def gaiola(L=2.7,H=2.5,F=1.8,par='pintura'):   # a eclusa: uma porta só abre quando a outra fecha
    D,g=novo(par); D.pop('parede',0); q=g('aluminio'); V=g('vidro_claro')
    for i,y in enumerate((0.,F)): n=folha_p(D,('porta_rua','porta_dentro')[i],.07,1.10,.02,H-.06,y); MEXE.append(dict(nos=n,tipo='gira',eixo=[0,1,0],graus=[0,85],som='mola e fecho magnetico',regra='so abre com a outra fechada')); vidraca(V,q,1.23,L-.06,.02,H,y,1); tubo(q,(0,y,H+.03),(L,y,H+.03),.08,.10); [tubo(q,(x,y,0),(x,y,H),.10) for x in(.0,1.17,L)]; CAIXAS.append(((1.14,y-.05,0),(L,y+.05,H),'vidro_temperado')); caixa(q,(.6,y-.055,H-.03),(.24,.05,.05))
    for x in(0.,L): tubo(q,(x,F/2,0),(x,F/2,H),.06); [tubo(q,(x,0,z),(x,F,z),.06) for z in(.08,H)]; [plano(V,(x,F*k/2+.05,.1),(x,F*(k+1)/2-.05,.1),(x,F*(k+1)/2-.05,H-.05),(x,F*k/2+.05,H-.05)) for k in(0,1)]; CAIXAS.append(((x-.04,0,0),(x+.04,F,H),'vidro_temperado'))
    laje_(g('concreto','cimento'),-.1,L+.1,-.5,F+.1,H+.22,.12); CAIXAS.append(((-.1,-.5,H+.1),(L+.1,F+.1,H+.22),'concreto')); [caixa(g('leitor','plastico'),(1.17,y-.06,1.15),(.08,.03,.15)) for y in(0,F)]; caixa(g('luz','aceso'),(L/2,F/2,H+.09),(.4,.12,.02)); return D
@por
def gradil_vidro(L=2.7,H=2.4,par='pintura'):   # mureta e pano de vidro com perfil: a frente dos prédios novos
    D,g=novo(par); D['parede']=muro('parede',0,L,0,.45,mat=par); vidraca(g('vidro_claro'),g('aluminio'),.03,L-.03,.45,H,0,3); [planta(g('folha'),g('barro'),.2+.29*k,-.30,0,.55,k,False,13) for k in range(9)]; return D
@por
def gradil_ferro(L=2.7,H=2.4,par='pintura'):   # barra chata em pé, sem ponta
    D,g=novo(par); D['parede']=muro('parede',0,L,0,.30,mat=par); f=g('ferro'); n=round(L/.115); [caixa(f,(L*(i+.5)/n,0,(H+.3)/2),(.012,.045,H-.3),(.15,.15+.0,.2)) for i in range(n)]; [tubo(f,(0,0,z),(L,0,z),.04,.05) for z in(.42,H-.03)]; tubo(f,(.03,.05,.3),(.03,.05,H),.06); return D
@por
def hall_antigo(L=4.5,H=3.4,par='pastilha'):   # pedra na parede, porta de ferro e latão, marquise curva, degraus
    D,g=novo(par); a,b,c,d=1.1,3.1,.30,2.75; parede(g('parede'),L,H,[(a,b,c,d)],x0=-.15); f=g('latao'); V=g('vidro_claro'); y=.12; nome=[(a,(a+b)/2-.01),((a+b)/2+.01,b)]
    for j,(x0,x1) in enumerate(nome):
        vidraca(V,f,x0+.03,x1-.03,c+.02,d-.45,y,1,.055); m=(x0+x1)/2; [redondo(f,(x0+.09+(x1-x0-.18)*k/6,y-.03,c+.10),(x0+.09+(x1-x0-.18)*k/6,y-.03,d-.52),.006,5,(.3,.1,.3),False) for k in range(7)]; [fita(f,[(m+r*math.cos(t),y-.036,c+1.0+r*math.sin(t)) for t in np.linspace(0,2*pi,22,endpoint=False)],.007,5,True) for r in(.13,.22,.31)]; s=1 if j==0 else -1; xx=(x1-.07) if j==0 else (x0+.07); redondo(f,(xx,y-.075,c+.75),(xx,y-.075,c+1.45),.017,10); [redondo(f,(xx,y-.075,z),(xx,y,z),.010,6) for z in(c+.82,c+1.38)]
    vidraca(V,f,a+.03,b-.03,d-.42,d-.02,y,4,.04); plano(g('hall','pintura'),(a-.6,2.2,0),(b+.6,2.2,0),(b+.6,2.2,3.2),(a-.6,2.2,3.2)); caixa(g('luz','aceso'),(2.1,1.3,2.95),(.7,.7,.05)); q=g('concreto','cimento'); [caixa(q,(2.1,-.17-.15*k,.225-.15*k),(2.6+.5*k,.34+.30*k,.15),(.4,.6,.3)) for k in range(2)]
    h_=g('hall','pintura'); [plano(h_,*(t if s>0 else t[::-1])) for x,s in((a-.6,1),(b+.6,-1)) for t in[((x,.17,0),(x,2.2,0),(x,2.2,3.2),(x,.17,3.2))]]; plano(h_,(a-.6,.17,.30),(b+.6,.17,.30),(b+.6,2.2,.30),(a-.6,2.2,.30)); plano(h_,(a-.6,2.2,3.0),(b+.6,2.2,3.0),(b+.6,.17,3.0),(a-.6,.17,3.0)); n=20; W=1.75; v=[(2.1+W*math.cos(t),-1.25*math.sin(t)**.6 if math.sin(t)>1e-6 else 0,z) for z in(H-.50,H-.32) for t in np.linspace(pi,0,n+1)]; N_=n+1; q.add(v,[(i,i+1,N_+i+1,N_+i) for i in range(n)]+[tuple(range(N_))[::-1],tuple(range(N_,2*N_))],(.3,.55,.3)); [caixa(g('luz','aceso'),(2.1+x,-.5,H-.505),(.16,.16,.02)) for x in(-.8,.8)]; [planta(g('folha'),g('barro'),x,-.28,0,1.0,int(x*9)) for x in(.42,3.82)]
    for p in D.values(): p.v[:]=[tuple(np.array(q,float)+np.array([.15,0,0])) for q in p.v]
    REG[:]=[(r[0],*r[1:6],r[6]+.15,r[7]) if r[0]=='pa' else (r[0],r[1],tuple(np.array(r[2],float)+(.15,0,0)),r[3]) if r[0]=='cx' else (r[0],r[1],tuple(tuple(np.array(q,float)+(.15,0,0)) for q in r[2])) for r in REG]; return D
@por
def portao_garagem(L=5.4,H=2.6,par='pintura'):   # carro do prédio: ripa de alumínio, sinaleira e espelho
    D,g=novo(par); a,b=.5,4.9; parede(g('parede'),L,H+.7,[(a,b,0,H)],pe=True); q=D['folha']=P('folha',(a,.09,H-.03),'aluminio'); MEXE.append(dict(nos=['folha'],tipo='gira',eixo=[1,0,0],graus=[0,86],som='motor e corrente',segundos=9)); CAIXAS.extend([((0,0,0),(a,.2,H),'reboco'),((b,0,0),(L,.2,H),'reboco'),((0,0,H),(L,.2,H+.7),'reboco'),((a,.05,0),(b,.14,H-.02),'aco','folha')]); [caixa(q,((a+b)/2,.09,.10+.105*k),(b-a-.04,.03,.09),(.1,.15,.2)) for k in range(24)]; pano('aluminio',(a,.09,0),(b,.09,0),(b,.09,H),(a,.09,H)); [tubo(q,(a+(b-a)*i/4*.98+.04,.12,.03),(a+(b-a)*i/4*.98+.04,.12,H-.02),.06) for i in range(5)]; s=g('sinaleira','plastico'); caixa(s,(.24,-.05,2.6),(.16,.10,.34)); [redondo(g(n_,n_),(.24,-.10,z),(.24,-.115,z),.055,14) for n_,z in(('sinal_vermelho',2.68),('sinal_verde',2.52))]; camera(g('camera','plastico'),5.15,0,2.95,-1); caixa(g('concreto','cimento'),(L/2,.05,.012),(b-a,.3,.024)); return D
@por
def cancela(L=3.6,par='cimento'):   # braço de alumínio com faixa, base de concreto; sobe em 3 segundos
    D,g=novo(par); caixa(g('parede'),(.25,0,.08),(.5,.5,.16),(.4,.6,.2)); c=g('corpo','ferro'); caixa(c,(.25,0,.62),(.30,.34,.92),(.2,.3,.2)); caixa(c,(.25,0,1.10),(.34,.38,.05),(.4,.3,.2)); caixa(g('luz','aceso'),(.25,0,1.15),(.10,.10,.06)); pv=(.25,-.23,.95); b=D['braco']=P('braco',pv,'aluminio'); redondo(b,(.25,-.16,.95),(.25,-.25,.95),.06,12); caixa(b,(.25+L/2,-.23,.95),(L,.035,.09),(.1,.2,.1)); f=D['faixa']=P('faixa',pv,'sinal_vermelho'); [caixa(f,(.55+.6*k,-.23,.95),(.28,.037,.092)) for k in range(int((L-.3)/.6))]; MEXE.append(dict(nos=['braco','faixa'],tipo='gira',eixo=[0,0,1],graus=[0,88],som='motor',segundos=3)); CAIXAS.extend([((0,-.25,0),(.5,.25,1.12),'chapa_fina'),((.25,-.26,.89),(.25+L,-.2,1.),'aluminio','braco')]); return D
@por
def caixas_correio(L=.9,par='pintura'):   # doze escaninhos de alumínio na mureta, com fresta
    D,g=novo(par); D['parede']=muro('parede',0,L,0,1.6,0,.3,mat=par); q=g('aluminio'); [caixa(q,(.135+.21*i,-.165,.72+.24*j),(.20,.03,.23),(.3,.25,.3)) for i in range(4) for j in range(3)]; e=g('fresta','preto'); [caixa(e,(.135+.21*i,-.181,.78+.24*j),(.15,.004,.018)) for i in range(4) for j in range(3)]; [redondo(e,(.135+.21*i,-.18,.665+.24*j),(.135+.21*i,-.184,.665+.24*j),.008,8) for i in range(4) for j in range(3)]; return D
@por
def escadaria_social(L=2.7,n=5,par='cimento'):   # cinco degraus, corrimão dos dois lados. A soleira é o zero
    D,g=novo(par); q=g('parede'); f=g('ferro'); h=.17; p=.30
    for k in range(n): caixa(q,(L/2,-p*(k+.5),-(k+1)*h/2-n*h/2+0*k),(L,p,(n-k)*h-0),(.4,.6,.3)) if 0 else caixa(q,(L/2,-p*(k+.5),(-h*k-h*n)/2),(L,p,h*(n-k)),(.4,.6,.3)); CAIXAS.append(((0,-p*(k+1),-h*n),(L,-p*k,-h*k),'concreto'))
    for x in(.06,L-.06): [redondo(f,(x,-p*(k+.5),-h*k),(x,-p*(k+.5),-h*k+.92),.016,8,(.4,.3,.4)) for k in(0,n-1)]; redondo(f,(x,-p*.5,.92),(x,-p*(n-.5),-h*(n-1)+.92),.022,10); redondo(f,(x,-p*.5,.50),(x,-p*(n-.5),-h*(n-1)+.50),.012,8)
    return D
@por
def portaria_casas(L=5.4,H=2.8,par='pintura'):   # condomínio de casas: guarita no meio das duas pistas, telhado de quatro águas
    D,g=novo(par); a0,a1=1.35,4.05; w=g('parede'); v=[(a0+.35,a1-.35,1.0,2.15)]; parede(w,a1-a0,H,v,x0=a0,pe=True); F=2.7
    for x,s in((a0,-1),(a1,1)): t=[(x,0,0),(x,F,0),(x,F,1.0),(x,0,1.0)]; plano(w,*(t if s>0 else t[::-1])); t=[(x,0,2.15),(x,F,2.15),(x,F,H),(x,0,H)]; plano(w,*(t if s>0 else t[::-1])); al=g('aluminio'); [tubo(al,(x-s*.04,y,1.),(x-s*.04,y,2.15),.06) for y in(.06,F/2,F-.06)]; [plano(g('vidro_fume'),(x-s*.04,y0,1.02),(x-s*.04,y1,1.02),(x-s*.04,y1,2.13),(x-s*.04,y0,2.13)) for y0,y1 in((.09,F/2-.03),(F/2+.03,F-.09))]
    parede(w,a1-a0,H,[],y=F-.16,x0=a0); w.add([(a1,F,0),(a0,F,0),(a0,F,H),(a1,F,H)],[(0,1,2,3)],(.2,.4,.2)); vidraca(g('vidro_fume'),al,v[0][0]+.03,v[0][1]-.03,1.03,2.12,.08,2); b=.85; z=H; cx_,cy=(a0+a1)/2,F/2; X0,X1,Y0,Y1=a0-b,a1+b,-b,F+b; caixa(g('forro','madeira'),(cx_,cy,z+.03),(X1-X0,Y1-Y0,.06),(.3,.3,.1)); T=g('telha'); top=(cx_,cy,z+1.25)
    for A,B in(((X0,Y0),(X1,Y0)),((X1,Y0),(X1,Y1)),((X1,Y1),(X0,Y1)),((X0,Y1),(X0,Y0))):
        A3,B3,C3=np.array((*A,z+.08)),np.array((*B,z+.08)),np.array(top); n=20; m=6; u=(B3-A3); lu=np.linalg.norm(u); u/=lu; nf=9; REG.append(('pano','telha',(tuple(A3),tuple(B3),top,top)))
        for k in range(nf):
            t0,t1=k/nf,min(1,(k+1)/nf+.012); r=random.Random(k+int(A[0]*9)); tom=[r.uniform(.05,.6) for _ in range(n+1)]; vv=[]; N_=n*m
            for t,al_ in((t0,.028),(t1,.004)): P0,P1=A3+(C3-A3)*t,B3+(C3-B3)*t; [vv.append(tuple(P0+(P1-P0)*i/N_+np.array((0,0,al_+.045*abs(math.sin(pi*(((P0-A3)@u)+(np.linalg.norm(P1-P0))*i/N_)/lu*n))**.7*(1-.8*t))))) for i in range(N_+1)]
            T.add(vv,[(i,i+1,N_+1+i+1,N_+1+i) for i in range(N_)],lambda q,t=tom,A3=A3,u=u:(t[max(0,min(n,int(((q-A3)@u)/lu*n)))],.35,.1),sm=True)
    c=np.array(top); p_=g('pilar','madeira'); [tubo(p_,(x,y,0),(x,y,H),.14) for x in(X0+.12,X1-.12) for y in(Y0+.12,Y1-.12)]; CAIXAS.extend([((a0,0,0),(a1,F,H),'reboco')]+[((x-.07,y-.07,0),(x+.07,y+.07,H),'madeira') for x in(X0+.12,X1-.12) for y in(Y0+.12,Y1-.12)]); camera(g('camera','plastico'),a0+.17,0,2.5); [caixa(g('luz','aceso'),(x,-.45,H-.012),(.14,.14,.02)) for x in(a0+.4,a1-.4)]; return D
if __name__=='__main__': exporta(KP,OF.replace('kit-fachada','kit-portaria'),'portaria.json',True)
