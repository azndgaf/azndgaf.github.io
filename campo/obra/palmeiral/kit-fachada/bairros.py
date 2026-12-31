# Do Jardins a Heliópolis: módulos de casa que faltavam no kit. Só olhei a rua; nenhuma casa copiada. Entram em KF, de fachada.py
from fachada import *
MI.SUPM.update(baiano='tijolo',madeira='madeira',hera='folha',telha='ceramica',latao='aco',concreto_ap='concreto',tijolinho='tijolo',marmore='pedra',pintura2='reboco',galvanizado='aco',agua2='plastico',sinal_vermelho='vidro_comum',sinal_verde='vidro_comum')
def telhado(p,L,z,sobe,fundo,y0=-.45,passo=.21,fiada=.38,x0=0.):   # capa e canal, fiada por fiada, com a boca à vista
    REG.append(('pano','telha',((x0,y0,z),(x0+L,y0,z),(x0+L,y0+fundo,z+sobe),(x0,y0+fundo,z+sobe)))); n=round(L/passo); s=L/n; nf=round(fundo/fiada); m=8; an=math.atan2(sobe,fundo)
    for k in range(nf):
        a,b=k*fiada,(k+1)*fiada+.05; v=[]
        for t,al in((a,.030),(b,.004)):
            for i in range(n*m+1): x=x0+s*i/m; h=.052*abs(math.sin(pi*i/m))**.7*(1 if (i//m)%2==0 else -.35); v.append((x,y0+t*math.cos(an),z+t*math.sin(an)+h+al))
        N_=n*m+1; r=random.Random(k*7+3); tom=[r.uniform(.05,.6) for _ in range(n)]; p.add(v,[(i,i+1,N_+i+1,N_+i) for i in range(N_-1)],lambda q,t=tom:(t[min(n-1,int((q[0]-x0)/s))],.35,.1),sm=True); p.add([(q[0],q[1],q[2]-d) for d in(.022,0) for q in v[:N_]],[(i,i+1,N_+i+1,N_+i) for i in range(N_-1)],(.4,.6,.2))
def veneziana(p,x0,x1,z0,z1,y,abre=0.,lado=1):   # folha de madeira com palheta; gira na dobradiça
    w=x1-x0; c,s=math.cos(abre),math.sin(abre); piv=x0 if lado>0 else x1; Q=np.array([[c,lado*s,0],[-lado*s,c,0],[0,0,1]]); B=lambda cc,ss,R=np.eye(3):caixa(p,Q@np.array([lado*cc[0],cc[1],cc[2]])+np.array([piv,y,0]),ss,(.25,.35,.2),Q@R)
    [B((x,0,(z0+z1)/2),(.06,.035,z1-z0)) for x in(.03,w-.03)]; [B((w/2,0,z),(w-.12,.035,.07)) for z in(z0+.035,(z0+z1)/2,z1-.035)]; t=.6; R=np.array([[1,0,0],[0,math.cos(t),-math.sin(t)],[0,math.sin(t),math.cos(t)]]); n=int((z1-z0-.2)/.045)
    for k in range(n):
        z=z0+.10+.045*k
        if abs(z-(z0+z1)/2)>.05: B((w/2,0,z),(w-.12,.040,.007),R)
def hera(p,x0,x1,z0,z1,y,dens=150,seed=1,corte=None,g=.10):   # folha a folha, cheia no alto e rala embaixo
    r=random.Random(seed); n=int((x1-x0)*(z1-z0)*dens); corte is not None and REG.append(('pano','hera',((x0,y-.1,z1-(z1-z0)*.42),(x1,y-.1,z1-(z1-z0)*.42),(x1,y-.1,z1),(x0,y-.1,z1))))
    for _ in range(n):
        x,z=r.uniform(x0,x1),r.uniform(z0,z1); f=(z-z0)/(z1-z0)
        if corte and r.random()>corte(x,z,f): continue
        q=np.array([x,y-r.uniform(.01,g),z]); a=r.uniform(0,6.28); s=r.uniform(.045,.085); u=np.array([math.cos(a),-.25*r.random(),math.sin(a)]); w=np.array([-math.sin(a)*.8,-.5*r.random(),math.cos(a)*.8]); d=np.array([0,-s*.25,0]); s*=.88; p.add([q-u*s*.7,q-u*s*.5-w*s*.7,q+u*s*.15-w*s*.62+d,q+u*s*1.1,q+u*s*.15+w*s*.62+d,q-u*s*.5+w*s*.7],[(0,1,2,3,4,5)],(r.uniform(.05,1),0,0),sm=True)
def cerca(f,B,x0,x1,z,y):   # cerca elétrica: haste, isolador, quatro fios
    n=max(1,round((x1-x0)/2.4)); X=[x0+.06+(x1-x0-.12)*i/n for i in range(n+1)]
    for x in X: redondo(f,(x,y,z),(x,y,z+.72),.008,6,(.4,.1,.3)); [redondo(B,(x,y-.012,z+.14+.17*k),(x,y-.035,z+.14+.17*k),.013,6,(.1,0,.1)) for k in range(4)]
    [redondo(f,(X[0],y-.030,z+.14+.17*k),(X[-1],y-.030,z+.14+.17*k),.0016,3,(.1,0,.1),False) for k in range(4)]
def camera(p,x,y,z,s=1): caixa(p,(x,y-.01,z),(.07,.02,.07)); redondo(p,(x,y-.02,z),(x+.03*s,y-.13,z-.02),.011,6); redondo(p,(x+.0*s,y-.10,z-.03),(x+.06*s,y-.30,z-.085),.036,12,(.1,.2,.1)); caixa(p,(x+.03*s,y-.2,z-.012),(.09,.22,.006),(.2,.3,.2))
def balizador(q,A,x,y,z): caixa(q,(x,y-.05,z),(.10,.10,.20),(.2,.3,.2)); caixa(A,(x,y-.05,z-.104),(.07,.07,.008))
# ---------- Jardins
@mod
def jardins_muro(L=5.4,H=3.2,seed=1,par='pintura'):   # muro cego, hera que pende, cerca elétrica
    D,g=novo(par); w=g('parede'); parede(w,L,H,pe=True); D['capa']=pingadeira('capa',0,L,H,.08,.16); cerca(g('ferro'),g('isolador','plastico'),0,L,H+.05,.10); on=lambda x:.42+.30*math.sin(x*1.1+seed)+.16*math.sin(x*2.9+1); hera(g('hera'),0,L,.35,H+.12,0,430,seed,lambda x,z,f:1 if f>1-on(x)*.95 else .10*(f>1-on(x)*1.25),.16); hera(g('hera'),0,L,H-.02,H+.22,.06,420,seed+5,None,.20); return D
@mod
def jardins_portao(L=6.3,H=3.2,seed=1,par='pintura'):   # carro 3,60 e gente 1,00, chapa cega com friso fino, luz de embutir, câmera
    D,g=novo(par); v=[(.45,4.05,.0,2.75),(4.55,5.55,.0,2.75)]; parede(g('parede'),L,H,v,pe=True); D['capa']=pingadeira('capa',0,L,H,.08,.16); f=g('ferro')
    for a,b,c,d in v:
        nz=7; h=(d-.04)/nz; [caixa(f,((a+b)/2,.09,.03+h*(k+.5)),(b-a-.02,.04,h-.012),(.10,.05+.25*(k==0),.12)) for k in range(nz)]; caixa(f,((a+b)/2,.115,(c+d)/2),(b-a,.02,d-.02),(.3,.3,.5))
    q=g('cromado','aluminio'); redondo(q,(4.72,.02,.55),(4.72,.02,2.1),.018,10); [redondo(q,(4.72,.02,z),(4.72,.07,z),.010,6) for z in(.7,1.95)]; [balizador(f,g('luz','aceso'),x,0,2.35) for x in(.22,4.30,5.78)]; camera(g('camera','plastico'),4.30,0,2.95,-1); D['campainha']=interfone(4.30,1.35,0.); cerca(f,g('isolador','plastico'),0,L,H+.05,.10); q=g('concreto','cimento'); caixa(q,(L/2,.08,.012),(L,.18,.024),(.3,.5,.2)); return D
@mod
def jardins_casa(L=11.7,H=7.,seed=1,par='concreto_ap'):   # caixa de concreto sobre vidro, brise de madeira. Vai recuada, atrás do muro
    D,g=novo(par); z=3.4; parede(g('parede'),L,H-z,[(.8,6.8,z+.55,H-.75)],z0=z); w=g('parede'); [w.add([(x,0,z),(x,6,z),(x,6,H),(x,0,H)],[(0,1,2,3) if x>0 else (3,2,1,0)],(.2,.35,.2)) for x in(0.,L)]; w.add([(0,0,z),(L,0,z),(L,6,z),(0,6,z)],[(3,2,1,0)],(.2,.2,.1)); D['capa']=pingadeira('capa',0,L,H,.08,.2); a,b,c,d=.8,6.8,z+.55,H-.75; esquadria(g('aluminio'),a,b,c,d,.13,4,.04); recheio(g('vidro_claro'),g('cortina'),g('preto'),a,b,c,d,.14,.3,seed); m=g('madeira'); n=22
    for i in range(n): x=7.3+(L-.6-7.3)*i/(n-1); caixa(m,(x,-.06,z+(H-z)/2),(.045,.10,H-z-.5),(.2+.5*((i*7)%5)/5,.3,.2))
    esquadria(g('aluminio'),1.2,L-1.2,.05,z-.05,1.5,6,.05); recheio(g('vidro_claro'),g('cortina'),g('preto'),1.2,L-1.2,.05,z-.05,1.5,.5,seed+2); q=g('concreto','cimento'); [caixa(q,(x,1.3,z/2),(.3,.3,z),(.2,.3,.2)) for x in(.9,L-.9)]; [planta(g('folha'),g('barro'),x,-.5,0,1.5,seed+k,False,16) for k,x in enumerate((.6,3.6,8.,10.9))]; return D
# ---------- Ipiranga: sobrado geminado dos anos 40
@mod
def ipiranga_sobrado(L=5.4,H=5.9,seed=1,abre=(1.9,2.1),platibanda=False,par='pintura'):   # telhado à vista ou platibanda em degrau
    D,g=novo(par); v=[(.55,1.45,.45,2.65),(2.35,4.25,1.25,2.60),(.65,1.80,3.75,5.05),(3.20,4.35,3.75,5.05)]; parede(g('parede'),L,H,v,pe=True,topo=True); q=g('concreto','cimento'); m=g('madeira'); mo=g('moldura','pintura2')
    for a,b,c,d in v: y=-.03; [caixa(mo,(x,y,(c+d)/2),(.12,.06,d-c+.24),(.2,.3,.2)) for x in(a-.06,b+.06)]; caixa(mo,((a+b)/2,y-.01,d+.06),(b-a+.34,.09,.12),(.3,.45,.2))
    for i,(a,b,c,d) in enumerate(v[1:]): peitoril(q,a,b,c); esquadria(m,a,b,c,d,.11,2+(i==0),.045); recheio(g('vidro_claro'),g('cortina'),g('preto'),a,b,c,d,.115,.15*i,seed+i)
    for i,(a,b,c,d) in enumerate(v[2:]): w=(b-a)/2; veneziana(m,a,a+w-.005,c+.02,d-.01,-.085 if abre[0]>.3 else .03,abre[(i+seed)%2],1); veneziana(m,b-w+.005,b,c+.02,d-.01,-.085,abre[(i+seed+1)%2],-1)
    a,b,c,d=v[0]; caixa(m,((a+b)/2,.10,(c+d)/2),(b-a,.04,d-c),(.2,.25,.2)); [caixa(m,(a+(b-a)*(.27+.46*i),.075,c+z),(.28,.02,h),(.3,.4,.3)) for i in(0,1) for z,h in((.45,.55),(1.12,.5))]; [caixa(g('preto'),(a+(b-a)*(.27+.46*i),.078,c+1.78),(.24,.014,.50)) for i in(0,1)]; f=g('ferro'); [redondo(f,(a+.16+.06*k+.41*i,.055,c+1.52),(a+.16+.06*k+.41*i,.055,c+2.04),.005,5,(.3,.1,.3),False) for i in(0,1) for k in range(4)]; [caixa(q,((a+b)/2,-.15-.14*k,.375-.15*k),(1.3,.3+.28*k,.15),(.4,.7,.4)) for k in range(3)]
    [caixa(mo,(L/2,-.05,z),(L,.10,h),(.3,.6,.3)) for z,h in((3.15,.14),(5.72,.22))]; topo_(D,g,L,H,m,mo,platibanda); redondo(f,(L-.12,-.06,5.75),(L-.12,-.06,.1),.04,10,(.3,.3,.4)); platibanda or balaus(g('forro','pintura'),L,H); return D
def topo_(D,g,L,H,m,mo,plat):
    if not plat: telhado(g('telha'),L,H-.02,1.5,3.6); caixa(m,(L/2,-.42,H-.06),(L,.03,.14),(.4,.6,.4)); return
    w=g('parede')
    for k,(a,b,h) in enumerate(((0,L,.55),(L*.18,L*.82,.32),(L*.34,L*.66,.22))): z=H+(0,.55,.87)[k]; caixa(w,((a+b)/2,.08,z+h/2),(b-a,.16,h),(.25,.5,.2)); caixa(mo,((a+b)/2,.06,z+h+.025),(b-a+.06,.26,.05),(.4,.8,.3))
    fita(mo,[(L/2+.17*math.cos(t),-.01,H+.62+.17*math.sin(t)) for t in np.linspace(0,2*pi,20,endpoint=False)],.025,6,True); caixa(mo,(L/2,-.005,H+.62),(.10,.03,.10),(.4,.5,.3))
def balaus(p,L,H): plano(p,(0,-.43,H-.10),(0,0,H-.10),(L,0,H-.10),(L,-.43,H-.10),(.3,.4,.2))
@mod
def ipiranga_mureta(L=5.4,seed=1,par='pintura'):   # mureta baixa de 60, pilarete e grade: do tempo em que portão batia no joelho
    D,g=novo(par); D.pop('parede',0); D['parede']=muro('parede',0,4.1,0,.62,mat=par); D['capa']=pingadeira('capa',0,4.1,.62); q=[muro('pilar_%d'%i,x,x+.3,0,1.55,0,.3,mat=par) for i,x in enumerate((4.1,5.1))]; [D.__setitem__(p.n,p) for p in q]; f=g('ferro'); [redondo(f,(.1+.115*k,0,.66),(.1+.115*k,0,1.38),.007,6,(.3,.2,.5),False) for k in range(35)]; [tubo(f,(0,0,z),(4.1,0,z),.03,.012) for z in(.80,1.28)]; [fita(f,[(.157+.23*k+.05*math.cos(t),0,1.04+.09*math.sin(t)) for t in np.linspace(0,2*pi,12,endpoint=False)],.005,5,True) for k in range(17)]; [redondo(f,(4.45+.10*k,0,.08),(4.45+.10*k,0,1.30+.12*math.sin(pi*k/6)),.007,6,(.4,.3,.5),False) for k in range(7)]; [tubo(f,(4.42,0,z),(5.08,0,z),.03,.012) for z in(.16,.72,1.22)]; return D
def massa(p,a,b,c,d,seed):   # massa jogada em volta do vão, borda de colher
    r=random.Random(seed); n=9; e=lambda k:r.uniform(-.05,.05)
    def tira(x0,x1,z0,z1,deit):
        A=[((x0+(x1-x0)*i/n,-.006,z0+e(i)),(x0+(x1-x0)*i/n,-.006,z1)) if deit else ((x0+e(i),-.006,z0+(z1-z0)*i/n),(x1,-.006,z0+(z1-z0)*i/n)) for i in range(n+1)]; v=[q for t in A for q in t]; f=[(i*2,i*2+2,i*2+3,i*2+1) for i in range(n)]
        if not deit: f=[t[::-1] for t in f] if x0<x1 else f
        p.add(v,f,(.25,.4,.3))
    tira(a,b,c,c+.24,True); tira(a,a+.13,c+.24,d,False); tira(b,b-.15,c+.24,d,False)
# ---------- Heliópolis: a casa que sobe conforme dá
@mod
def heliopolis_terreo(L=4.5,H=2.8,seed=1,par='pintura'):   # o térreo já rebocou e pintou; em cima ainda é bloco
    D,g=novo(par); v=[(.40,1.20,.05,2.12),(1.95,3.25,1.05,2.05)]; parede(g('parede'),L,H,v,pe=True); f=g('ferro'); q=g('concreto','cimento'); a,b,c,d=v[0]; caixa(f,((a+b)/2,.08,(c+d)/2),(b-a,.03,d-c),(.2,.2,.2)); [caixa(f,(a+.07+.095*k,.058,.75),(.04,.018,1.1),(.3,.3,.4)) for k in range(8)]; caixa(g('preto'),((a+b)/2,.062,1.72),(.6,.012,.55)); [redondo(f,(a+.14+.074*k,.045,1.42),(a+.14+.074*k,.045,2.0),.005,5,(.3,.1,.3),False) for k in range(8)]; peitoril(q,*v[1][:3]); esquadria(f,*v[1],.09,4,.03); recheio(g('vidro_claro'),g('cortina'),g('preto'),*v[1],.09,.1,seed); [redondo(f,(1.95+.13*k,-.02,1.03),(1.95+.13*k,-.02,2.07),.0065,5,(.3,.2,.4),False) for k in range(11)]; [tubo(f,(1.91,-.02,z),(3.29,-.02,z),.024,.010) for z in(1.09,1.55,2.01)]
    caixa(q,(.80,-.18,.02),(1.0,.36,.06),(.4,.6,.3)); caixa(q,(.80,-.25,2.28),(1.25,.5,.06),(.3,.6,.3)); [(D.__setitem__(p.n,p),setattr(p,'mat','galvanizado') if p.mat=='ferro' else 0) for p in relogio(4.02,1.45,0.)]; planta(g('folha'),g('barro'),1.5,-.22,0,.6,seed); planta(g('folha'),g('barro'),3.4,-.2,0,.4,seed+2); return D
@mod
def heliopolis_andar(L=4.5,H=2.8,seed=1,esc=0,par='baiano'):   # bloco à vista, pilar e viga de concreto, janela sem peitoril, conduíte, varal
    D,g=novo(par); v=[(.75,1.75,1.0,2.0),(2.45,3.35,1.0,2.0)][:1+(seed%3>0)]; parede(g('parede'),L,H,v); q=g('concreto','cimento'); r=random.Random(seed); caixa(q,(L/2,.05,.0),(L,.16,.26),(.4,.7,.4)); [caixa(q,(x,.05,H/2),(.19,.13,H),(.3,.55,.3)) for x in(.095,L/2+.1,L-.095)]
    for i,(a,b,c,d) in enumerate(v): massa(g('massa_%d'%i,'cimento'),a-.13,b+.15,c-.24,d+.02,seed+i); caixa(q,((a+b)/2,.04,d+.07),(b-a+.36,.13,.14),(.3,.5,.3)); esquadria(g('aluminio'),a,b,c,d,.06,2,.03); recheio(g('vidro_claro'),g('cortina'),g('preto'),a,b,c,d,.065,.15,seed*3+i)
    k=g('conduite','agua2'); redondo(k,(L-.32,-.02,.1),(L-.32,-.02,H-.2),.014,6); f=g('ferro'); xs=(.45,1.95); z=.82; [redondo(f,(x,0,z),(x,-.55,z+.02),.008,5,(.6,.2,.6)) for x in xs]; [redondo(f,(xs[0],-.18-.17*j,z+.012),(xs[1],-.18-.17*j,z+.012),.002,3,(.1,0,0),False) for j in range(3)]; C=g('cortina')
    for j in range(3): x=xs[0]+.08+.45*j; h=r.uniform(.4,.7); n=6; vv=[(x+.36*i/n,-.18-.17*j+.02*math.sin(i*1.7+j)*u,z+.012-h*u) for i in range(n+1) for u in(0,.5,1.)]; C.add(vv,[(i*3+t+1,(i+1)*3+t+1,(i+1)*3+t,i*3+t) for i in range(n) for t in range(2)],(.1,0,0),sm=True)
    return D
@mod
def heliopolis_cobertura(L=4.5,seed=1,par='baiano'):   # laje com puxadinho de fibrocimento, caixa-d'água, antena
    D,g=novo(par); parede(g('parede'),L,.95,topo=True); q=g('concreto','cimento'); parede(g('parede'),L,.95,y=.14); caixa(q,(L/2,.07,.97),(L,.17,.05),(.3,.8,.4)); caixa(q,(L/2,2.1,-.06),(L-.02,3.8,.12)); T=g('fibro'); n=80; x0,x1=-.15,2.35
    v=[(x0+(x1-x0)*i/n,y,2.35+.12*(y+.35)+.025*math.sin(2*pi*(x0+(x1-x0)*i/n)/.177)) for y in(-.35,1.6,3.5) for i in range(n+1)]; T.add(v,[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(2) for i in range(n)],lambda p:(.3,.6,.1),sm=True); T.add([(a,b,c-.008) for a,b,c in v],[(j*(n+1)+i,(j+1)*(n+1)+i,(j+1)*(n+1)+i+1,j*(n+1)+i+1) for j in range(2) for i in range(n)],(.3,.4,.1),sm=True); f=g('ferro'); [tubo(f,(x,y,z),(x,y,z+h),.05) for x in(.05,2.2) for y,z,h in((.07,.99,1.36),(3.3,0,2.72))]; [tubo(f,(-.05,y,z),(2.3,y,z),.05) for y,z in((.07,2.355),(3.3,2.74))]
    A=g('agua'); caixa(q,(3.2,1.6,.6),(1.1,1.1,1.2)); torno(A,[(.46,0),(.49,.10),(.545,.55),(.575,.57),(.575,.61),(.58,.61),(.56,.66),(.30,.73),(0,.75)],(3.2,1.6,1.20),28,(.1,.35,.1)); redondo(f,(2.6,.10,.95),(2.6,.10,2.9),.016,6); [redondo(f,(2.6-.32+.03*k,.10,2.55+.09*k),(2.6+.32-.03*k,.10,2.55+.09*k),.005,4,(.2,0,.1),False) for k in range(4)]; return D
# ---------- lateral, fundo e laje: fecham a caixa. Lado direito: gire 90 graus, origem em (L,0). Esquerdo: -90, origem em (0,fundo)
@mod
def lateral_cega(L=2.7,H=2.8,par='pintura'): D,g=novo(par); parede(g('parede'),L,H); q=g('concreto','cimento'); par!='pintura' and caixa(q,(L/2,.05,H-.10),(L,.13,.20),(.3,.6,.4)); return D
@mod
def lateral_janelinha(L=2.7,H=2.8,seed=1,par='pintura'):   # banheiro e poço: vitrô alto, cano de queda, saída do chuveiro a gás
    D,g=novo(par); v=[(.95,1.55,1.45,2.05)]; parede(g('parede'),L,H,v); peitoril(g('concreto','cimento'),*v[0][:3]); esquadria(g('aluminio'),*v[0],.09,1,.03); recheio(g('vidro_claro'),g('cortina'),g('preto'),*v[0],.09,0.,seed); f=g('ferro'); [tubo(f,(.98,.075,z),(1.52,.075,z),.02,.012) for z in(1.65,1.85)]; k=g('cano','plastico'); redondo(k,(2.3,-.07,0),(2.3,-.07,H),.05,10,(.2,.4,.4),False); [caixa(k,(2.3,-.04,z),(.14,.08,.03),(.4,.3,.3)) for z in(.6,2.0)]; redondo(f,(1.95,0,2.3),(1.95,-.22,2.3),.05,10); redondo(f,(1.95,-.22,2.24),(1.95,-.22,2.42),.05,10); return D
@mod
def fundo_area(L=2.7,H=2.8,seed=1,par='pintura'):   # fundo: área de serviço aberta com mureta, tanque e varal de teto
    D,g=novo(par); a,b,c,d=.35,2.35,.95,2.45; w=g('parede'); parede(w,L,H,[(a,b,c,d)]); parede(w,b-a+.6,H,[],y=1.35,x0=a-.3); [plano(w,*(t if s>0 else t[::-1])) for x,s in((a-.3,1),(b+.3,-1)) for t in[((x,.16,0),(x,1.35,0),(x,1.35,H),(x,.16,H))]]; plano(w,(a-.3,1.35,H-.05),(b+.3,1.35,H-.05),(b+.3,.16,H-.05),(a-.3,.16,H-.05)); q=g('concreto','cimento'); plano(q,(a-.3,.16,.02),(b+.3,.16,.02),(b+.3,1.35,.02),(a-.3,1.35,.02)); plano(w,(b+.3,.16,0),(a-.3,.16,0),(a-.3,.16,c),(b+.3,.16,c)); peitoril(q,a,b,c); K=g('tanque','plastico'); caixa(K,(.75,1.12,.80),(.60,.44,.30),(.2,.2,.1)); caixa(K,(.75,1.2,.35),(.2,.25,.64)); f=g('ferro'); [redondo(f,(a,.55+.16*k,2.32),(b,.55+.16*k,2.32),.003,4,(.1,0,0),False) for k in range(4)]; r=random.Random(seed); C=g('cortina')
    for k in range(3): x=a+.15+.6*k; h=r.uniform(.5,.9); y=.55+.16*k; C.add([(x+.4*i/5,y+.02*math.sin(i*1.8)*u,2.32-h*u) for i in range(6) for u in(0,.5,1.)],[(i*3+t+1,(i+1)*3+t+1,(i+1)*3+t,i*3+t) for i in range(5) for t in(0,1)],(.1,0,0),sm=True)
    k=g('cano','plastico'); redondo(k,(2.55,-.07,0),(2.55,-.07,H),.05,10,(.2,.4,.4),False); return D
@mod
def laje_topo(L=2.7,F=2.7,par='cimento'):   # manta e cimento no alto do prédio; repita até fechar
    D,g=novo(par); caixa(g('parede'),(L/2,F/2,-.06),(L,F,.12),(.25,.7,.1)); CAIXAS.append(((0,0,-.12),(L,F,0),'concreto')); return D
if __name__=='__main__': exporta(KF,OF,'fachada.json',True)
