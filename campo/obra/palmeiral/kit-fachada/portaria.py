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
@por
def gaiola(L=2.7,H=2.6,F=1.8,par='pintura'):   # a eclusa: uma porta só abre quando a outra fecha
    D,g=novo(par); D.pop('parede',0); q=g('aluminio'); V=g('vidro_claro')
    for y in(0,F): porta_v(V,q,.05,1.15,H,y); vidraca(V,q,1.2,L-.05,.02,H,y,1); tubo(q,(0,y,H+.03),(L,y,H+.03),.08,.10); [tubo(q,(x,y,0),(x,y,H),.10) for x in(0,1.175,L)]
    for x in(0.,L): [tubo(q,(x,F*k/2,0),(x,F*k/2,H),.06) for k in(1,)]; [tubo(q,(x,0,z),(x,F,z),.06) for z in(.08,H)]; [plano(V,(x,F*k/2+.05,.1),(x,F*(k+1)/2-.05,.1),(x,F*(k+1)/2-.05,H-.05),(x,F*k/2+.05,H-.05)) for k in(0,1)]
    laje_(g('concreto','cimento'),-.1,L+.1,-.5,F+.1,H+.22,.12); [caixa(g('leitor','plastico'),(1.175,y-.06,1.15),(.08,.03,.15)) for y in(0,F)]; caixa(g('luz','aceso'),(L/2,F/2,H+.09),(.4,.12,.02)); return D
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
    D,g=novo(par); a,b=.5,4.9; parede(g('parede'),L,H+.7,[(a,b,0,H)],pe=True); q=g('aluminio'); [caixa(q,((a+b)/2,.09,.10+.105*k),(b-a-.04,.03,.09),(.1,.15,.2)) for k in range(24)]; pano('aluminio',(a,.09,0),(b,.09,0),(b,.09,H),(a,.09,H)); [tubo(q,(a+(b-a)*i/4*.98+.04,.12,.03),(a+(b-a)*i/4*.98+.04,.12,H-.02),.06) for i in range(5)]; s=g('sinaleira','plastico'); caixa(s,(.24,-.05,2.6),(.16,.10,.34)); [redondo(g(n_,n_),(.24,-.10,z),(.24,-.115,z),.055,14) for n_,z in(('sinal_vermelho',2.68),('sinal_verde',2.52))]; camera(g('camera','plastico'),5.15,0,2.95,-1); caixa(g('concreto','cimento'),(L/2,.05,.012),(b-a,.3,.024)); return D
if __name__=='__main__': exporta(KP,OF.replace('kit-fachada','kit-portaria'),'portaria.json')
