# Mais fachada para o kit (Interiores): Centro com loja embaixo, três andares com escada na frente, galpão do Brás, Morumbi e esquina.
# Mesma medida do kit: 0,90 na largura, 2,80 no andar. python3 mais.py [peça ...] -> prontos/kit-fachada-2/*.gltf + mais.json
import sys; from portaria import *; import fachada as FA
OM=OF.replace('kit-fachada','kit-fachada-2'); MI.SUPM.update(pedra='pedra',granito='pedra',madeira='madeira',latao='aco',galvanizado='aco',pintura2='reboco',letreiro='aco',aluminio_velho='aco')
KM={}; CX={}   # CX: colisão própria, caixas (min, max) antes do giro
def mais(fn): KM[fn.__name__]=fn; return fn
def prisma(p,pts,z0,z1,cor=(.3,.45,.2),sm=False): n=len(pts); p.add([(x,y,z) for z in(z0,z1) for x,y in pts],[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],cor,sm=sm); p.add([(x,y,z0) for x,y in pts],[tuple(range(n))[::-1]],cor); p.add([(x,y,z1) for x,y in pts],[tuple(range(n))],cor)
def enrolar(p,a,b,c,d,y,passo=.075):   # porta de aço de enrolar: meia-cana, guia, soleira com trinco no meio
    n=int((d-c-.10)/passo); pr=[(0,0),(-.013,.30),(-.013,.62),(0,.92)]; zs=[(c+.09+passo*(k+t),y+q) for k in range(n) for q,t in pr]+[(d,y)]; m=len(zs); xs=[a,(a+b)/2,b]; p.add([(x,q,z) for x in xs for z,q in zs],[(i*m+k,(i+1)*m+k,(i+1)*m+k+1,i*m+k+1) for i in range(2) for k in range(m-1)],lambda q:(.12+.65*max(0,1-(q[2]-c)/.5),.55*max(0,1-(q[2]-c)/.35),.3))
    caixa(p,((a+b)/2,y,c+.05),(b-a,.045,.10),(.6,.6,.3)); [caixa(p,(x,y-.012,(c+d)/2),(.055,.075,d-c),(.25,.3,.2)) for x in(a+.028,b-.028)]; caixa(p,((a+b)/2,y-.035,c+.075),(.16,.03,.07),(.9,.1,.5)); pano(p.mat,(a,.08,c),(b,.08,c),(b,.08,d),(a,.08,d))
def voluta(f,x,y,z,r,s=1): fita(f,[(x+s*r*(1-t*.82)*math.cos(5.2*t),y,z+r*(1-t*.82)*math.sin(5.2*t)) for t in np.linspace(0,1,14)],.006,5,False)
def rodape(g,L,vaos,h=.55,m='granito'):   # barra de granito, cortada nas portas
    x=0.; w=g(m)
    for a,b in sorted(vaos)+[(L,L)]: a-x>.02 and caixa(w,((x+a)/2,-.012,h/2),(a-x,.024,h),(.35,.4,.2)); x=b
# ---------- CENTRO: loja embaixo (3,40, casa com hall_antigo), andar de porta-janela, topo de cimalha
@mais
def centro_loja(L=2.7,H=3.4,par='pintura',letreiro=False):   # porta de aço baixada: loja fechada de verdade
    D,g=novo(par); a,b=.32,L-.32; parede(g('parede'),L,H,[(a,b,0,2.62)],pe=True); f=g('aco_porta','aluminio_velho'); enrolar(f,a,b,.0,2.40,.09); caixa(f,((a+b)/2,.06,2.51),(b-a,.12,.22),(.3,.4,.4)); q=g('granito'); [caixa(q,(x,-.02,1.31),(.30,.04,2.62),(.3,.45,.2)) for x in(.16,L-.16)]; caixa(g('concreto','cimento'),((a+b)/2,.03,.015),(b-a,.26,.03),(.5,.6,.2)); m=g('moldura','pintura2'); caixa(m,(L/2,-.07,H-.10),(L,.14,.20),(.3,.6,.3)); caixa(m,(L/2,-.045,H-.27),(L,.09,.10),(.3,.45,.3))
    t=g('toldo','letreiro'); caixa(t,(L/2,-.035,2.88),(L-.5,.07,.42),(.15,.4,.2)); [redondo(g('ferro'),(x,-.07,3.12),(x,-.30,3.16),.010,6) for x in(L*.3,L*.7)]; [caixa(g('ferro'),(x,-.32,3.14),(.12,.07,.05)) for x in(L*.3,L*.7)]; return D
@mais
def centro_andar(L=2.7,H=2.8,seed=1,par='pintura'):   # porta-janela dupla, guarda-corpo de ferro batido, sobreverga
    D,g=novo(par); a,b,c,d=.75,1.95,.22,2.32; parede(g('parede'),L,H,[(a,b,c,d)]); mo=g('moldura','pintura2'); m=g('madeira'); [caixa(mo,(x,-.03,(c+d)/2),(.13,.06,d-c),(.2,.35,.2)) for x in(a-.065,b+.065)]; caixa(mo,(L/2,-.04,d+.07),(b-a+.30,.08,.14),(.3,.5,.3)); caixa(mo,(L/2,-.09,d+.17),(b-a+.44,.18,.06),(.3,.8,.4)); [caixa(mo,(x,-.05,d+.05),(.10,.13,.20),(.3,.5,.3)) for x in(a-.07,b+.07)]; caixa(mo,(L/2,-.035,.07),(L,.07,.14),(.3,.7,.3)); [caixa(mo,(x,-.025,H/2+.07),(.30,.05,H-.14),(.2,.35,.2)) for x in(.0+.15,L-.15)]
    esquadria(m,a,b,c,d-.42,.09,2,.055); esquadria(m,a,b,d-.42,d,.09,3,.04); [tubo(m,(x0+.05,.08,z),(x0+(b-a)/2-.05,.08,z),.025) for x0 in(a,(a+b)/2) for z in(c+.62,c+1.15)]; [caixa(m,(a+(b-a)*(.26+.48*i),.085,c+.30),(.44,.02,.44),(.25,.4,.3)) for i in(0,1)]; recheio(g('vidro_claro'),g('cortina'),g('preto'),a,b,c,d,.095,(.1,.4,.0)[seed%3],seed)
    q=g('concreto','cimento'); caixa(q,(L/2,-.21,c-.05),(b-a+.40,.42,.09),(.3,.7,.3)); [caixa(q,(x,-.15,c-.17),(.10,.26,.15),(.2,.6,.3)) for x in(a,b)]; f=g('ferro'); x0,x1,y,z0=a-.15,b+.15,-.38,c+.05; [tubo(f,(x0,y,z),(x1,y,z),.03,.02) for z in(z0+.03,z0+.86)]; [tubo(f,(x,y,z),(x,0,z),.03,.02) for x in(x0,x1) for z in(z0+.03,z0+.86)]; n=6; w=(x1-x0)/n
    for i in range(n+1): redondo(f,(x0+w*i,y,z0),(x0+w*i,y,z0+.87),.008,5,(.3,.2,.4),False)
    for i in range(n): cx_=x0+w*(i+.5); voluta(f,cx_,y,z0+.62,.075,1); voluta(f,cx_,y,z0+.27,-.075,1); redondo(f,(cx_,y,z0+.33),(cx_,y,z0+.56),.006,5,sm_) if (sm_:=(.3,.2,.4)) else 0
    [redondo(f,(x,y+.38*k/4,z0),(x,y+.38*k/4,z0+.87),.007,5,(.3,.2,.4),False) for x in(x0,x1) for k in(1,2,3)]; seed%3==0 and planta(g('folha'),g('barro'),a+.1,-.2,c,.45,seed); CX['centro_andar']=[((0,0,0),(L,.2,H)),((x0,-.42,c-.1),(x1,0,c+.9))]; [REG.append(('cx','pintura2',(x,-.025,H/2),(.30,.05,H))) for x in(.15,L-.15)]; return D
@mais
def centro_topo(L=2.7,H=1.7,par='pintura'):   # cimalha com dentículo e platibanda de balaústre
    D,g=novo(par); parede(g('parede'),L,.55); m=g('moldura','pintura2'); caixa(m,(L/2,-.05,.10),(L,.10,.10),(.3,.5,.3)); n=round(L/.15); [caixa(m,(L*(i+.5)/n,-.09,.27),(.075,.18,.11),(.25,.45,.3)) for i in range(n)]; caixa(m,(L/2,-.14,.38),(L,.28,.10),(.3,.6,.3)); caixa(m,(L/2,-.21,.48),(L,.42,.09),(.4,.8,.4)); caixa(m,(L/2,-.05,.60),(L,.26,.15),(.4,.8,.4)); pf=[(.050,.68),(.050,.73),(.028,.78),(.070,.96),(.034,1.22),(.026,1.34),(.050,1.41),(.050,1.45)]; k=int((L-.40)/.20); [torno(m,pf,(.20+(L-.40)*(i+.5)/k,.05,0),8,(.2,.6,.2)) for i in range(k)]; [caixa(m,(x,.05,1.06),(.20,.24,.80),(.3,.6,.3)) for x in(.10,L-.10)]; caixa(m,(L/2,.05,1.51),(L,.28,.12),(.4,.9,.4)); REG.append(('cx','pintura2',(L/2,.05,1.08),(L,.16,.96))); return D
@mais
def centro_brise(L=2.7,H=2.8,seed=1,par='pastilha'):   # o Centro moderno: fita de vidro atrás de lâmina de concreto
    D,g=novo(par); a,b,c,d=.0,L,.92,2.50; parede(g('parede'),L,H,[(a+.04,b-.04,c,d)],esp=.12); q=g('brise','pintura2'); [caixa(q,(L/2,-.32,z),(L,.62,.055),(.3,.75,.4)) for z in(.90,1.43,1.96,2.49)]; [caixa(q,(x,-.32,1.70),(.06,.62,1.62),(.25,.5,.3)) for x in(.03,L-.03)]; al=g('aluminio'); esquadria(al,.04,L-.04,c,d,.09,4,.04); recheio(g('vidro_claro'),g('cortina'),g('preto'),.04,L-.04,c,d,.09,(.5,.15,.9)[seed%3],seed); g('preto').v=[np.array([min(L-.01,max(.01,x)),y,z]) for x,y,z in g('preto').v]; seed%2 and condensador(g('ar','plastico'),1.5+.4*(seed%3-1),0,.36); CX['centro_brise']=[((0,-.63,.86),(L,0,2.52)),((0,0,0),(L,.2,H))]; return D
# ---------- TRÊS ANDARES sem elevador: a escada sai na calçada
@mais
def tres_entrada(L=2.7,H=2.8,n=5,par='pintura'):   # a soleira é o zero da peça; a escada desce n degraus de 17,5 até a calçada
    D,g=novo(par); a,b,c,d=.80,1.90,.0,2.15; parede(g('parede'),L,H,[(a,b,c,d)]); f=g('ferro'); V=g('vidro_fume'); q=g('concreto','cimento'); vidraca(V,f,a+.03,b-.32,c+.03,d-.03,.09,1,.06); vidraca(V,f,b-.30,b-.03,c+.03,d-.03,.09,1,.05); [redondo(f,(a+.12+.085*k,.05,c+.10),(a+.12+.085*k,.05,d-.10),.007,5,(.3,.15,.4),False) for k in range(8)]; redondo(g('latao'),(b-.40,.02,.90),(b-.40,.02,1.25),.014,8); plano(g('preto'),(a-.4,1.2,c),(b+.4,1.2,c),(b+.4,1.2,d+.3),(a-.4,1.2,d+.3))
    caixa(q,(L/2,-.45,2.42),(1.9,.90,.10),(.3,.8,.4)); [caixa(q,(L/2,-.45-.14-.28*k-.45+.45,(-.175*k-1.2)/2) if 0 else (L/2,-.59-.28*k-.14+.14,(-.175*(k+1)-1.3)/2),(1.5,.28,1.3-.175*(k+1)),(.55,.6,.3)) for k in range(n-1)]; caixa(q,(L/2,-.225,-.66),(1.5,.45,1.32),(.5,.5,.3)); y1=-.45-.28*(n-1); mu=g('mureta','pintura2')
    for x in(L/2-.80,L/2+.80):
        z=lambda y:-.175*max(0,(-.45-y)/.28); v=[(x+s*.05,y,zz) for s in(-1,1) for y,zz in((0,-1.3),(y1,-1.3),(y1,z(y1)+.16),(-.45,.16),(0,.16))]; mu.add(v,[(0,4,3,2,1)[::-1],(5,9,8,7,6),(0,5,6,1)[::-1],(1,6,7,2)[::-1],(2,7,8,3)[::-1],(3,8,9,4)[::-1]],(.35,.5,.2)); h=.92; [redondo(f,(x,y,z(y)+.14),(x,y,z(y)+h),.011,6,(.4,.3,.4)) for y in(-.05,-.45,(-.45+y1)/2,y1+.05)]; [redondo(f,(x,-.02,zz),(x,-.45,zz),.019,8) or redondo(f,(x,-.45,zz),(x,y1+.02,z(y1)+zz),.019,8) for zz in(h,.50)]
    D['campainha']=interfone(.62,1.35,0.); D['luz_']=luminaria(.42,2.05,0.)[0]; D['luz_v']=luminaria(.42,2.05,0.)[1]; co=caixa; r=g('medidores','galvanizado'); caixa(r,(2.28,-.02,1.15),(.52,.04,.95),(.3,.3,.3)); [caixa(r,(2.28+.13*i,-.045,1.15+.30*k),(.20,.012,.24),(.4,.2,.4)) for i in(-1,1) for k in(-1,0,1)]; CX['tres_entrada']=[((0,0,0),(L,.2,H)),((L/2-.95,-.9,2.37),(L/2+.95,0,2.47)),((L/2-.75,-.45,-1.3),(L/2+.75,0,0))]+[((L/2-.75,-.73-.28*k,-1.3),(L/2+.75,-.45-.28*k,-.175*(k+1))) for k in range(n-1)]+[((L/2+s*.80-.05,y1,-1.3),(L/2+s*.80+.05,0,.9)) for s in(-1,1)]; return D
@mais
def tres_escada(L=2.7,H=2.8,par='pintura'):   # caixa da escada: cobogó em pé, do piso ao teto, patamar aparecendo atrás
    D,g=novo(par); a,b=.90,1.80; parede(g('parede'),L,H,[(a,b,0,H)],esp=.14); q=g('cobogo','cimento'); nx,nz=4,12; dx,dz=(b-a)/nx,H/nz; [caixa(q,(a+dx*i,.06,H/2),(.028,.10,H),(.2,.4,.2)) for i in range(nx+1)]; [caixa(q,((a+b)/2,.06,dz*k),(b-a,.096,.028),(.2,.65,.2)) for k in range(nz+1)]
    for i in range(nx):
        for k in range(nz): x,z=a+dx*(i+.5),dz*(k+.5); fita(q,[(x+.075*math.cos(t),.06,z+.078*math.sin(t)) for t in np.linspace(0,2*pi,12,endpoint=False)],.017,4,True)
    plano(g('preto'),(a-.6,1.6,0),(b+.6,1.6,0),(b+.6,1.6,H),(a-.6,1.6,H)); caixa(g('concreto','cimento'),((a+b)/2,.9,H/2),(2.,1.3,.14)); m=g('moldura','pintura2'); [caixa(m,(x,-.05,H/2),(.12,.10,H),(.2,.35,.2)) for x in(a-.06,b+.06)]; return D
@mais
def tres_janela(L=2.7,H=2.8,seed=1,grade=True,par='pintura'):   # janela de correr com grade barriguda (só no andar de baixo)
    D,g=novo(par); a,b,c,d=.60,2.10,1.0,2.15; parede(g('parede'),L,H,[(a,b,c,d)]); peitoril(g('concreto','cimento'),a,b,c); esquadria(g('aluminio'),a,b,c,d,.09,3); recheio(g('vidro_claro'),g('cortina'),g('preto'),a,b,c,d,.09,(.1,.3,0)[seed%3],seed); m=g('moldura','pintura2'); caixa(m,(L/2,-.03,.05),(L,.06,.10),(.3,.6,.3))
    if grade:
        f=g('ferro'); pr=[(-.02,d+.05),(-.05,d-.15),(-.06,c+.55),(-.24,c+.22),(-.24,c+.02),(-.02,c-.05)]
        for k in range(13): x=a-.04+(b-a+.08)*k/12; [redondo(f,(x,*p0),(x,*p1),.007,5,(.3,.2,.4),False) for p0,p1 in zip(pr,pr[1:])]
        [tubo(f,(a-.05,y,z),(b+.05,y,z),.022,.012) for y,z in(pr[0],pr[2],pr[3],pr[4])]
    return D
# ---------- BRÁS: galpão de fábrica que virou atacado de roupa. 5,40 de frente, 5,60 de altura, numa peça
@mais
def bras_galpao(L=5.4,H=5.6,porta=3.4,par='pintura'):
    D,g=novo(par); a,b=.70,.70+porta; v=[(a,b,0,3.30),(4.45,5.0+.0,.0,2.15)]+[(.70+1.36*i,.70+1.36*i+1.16,3.95,5.05) for i in range(3)]; parede(g('parede'),L,H,v,pe=True,esp=.22); f=g('aco_porta','aluminio_velho'); enrolar(f,a,b,0,3.08,.12); caixa(f,((a+b)/2,.08,3.19),(porta,.18,.22),(.3,.4,.4)); fe=g('ferro'); caixa(fe,(4.725,.10,1.075),(.55,.04,2.15),(.4,.3,.3)); [caixa(fe,(4.725,.07,z),(.50,.03,.05),(.4,.3,.3)) for z in(.25,1.05,1.95)]; redondo(fe,(4.92,.03,1.0),(4.92,.03,1.12),.012,6); w=g('parede')
    [caixa(w,(x,-.07,H/2),(.40,.14,H),(.25,.4,.2)) for x in(.20,L-.20)]; m=g('moldura','pintura2'); caixa(m,(L/2,-.09,3.60),(L,.18,.16),(.3,.8,.4)); caixa(m,(L/2,-.10,H-.09),(L,.20,.18),(.3,.8,.4)); V=g('vidro_fume')
    for x0,x1,c,d in v[2:]:
        peitoril(g('concreto','cimento'),x0,x1,c); n=4; [tubo(fe,(x0+(x1-x0)*i/n,.10,c),(x0+(x1-x0)*i/n,.10,d),.028,.03) for i in range(n+1)]; [tubo(fe,(x0,.10,c+(d-c)*k/3),(x1,.10,c+(d-c)*k/3),.028,.03) for k in range(4)]; r=random.Random(int(x0*50)); 
        for i in range(n):
            for k in range(3): t=(-.16 if k==1 and r.random()<.45 else 0); xa,xb=x0+(x1-x0)*i/n+.014,x0+(x1-x0)*(i+1)/n-.014; za,zb=c+(d-c)*k/3+.014,c+(d-c)*(k+1)/3-.014; plano(g('vidro_remendo','pintura2') if r.random()<.10 else V,(xa,.10+t,za),(xb,.10+t,za),(xb,.10,zb),(xa,.10,zb))
        plano(g('preto'),(x0-.2,.6,c-.2),(x1+.2,.6,c-.2),(x1+.2,.6,d+.2),(x0-.2,.6,d+.2)); caixa(m,((x0+x1)/2,-.03,d+.08),(x1-x0+.2,.06,.12),(.3,.6,.3))
    g_=g('galvanizado'); redondo(g_,(L-.46,-.06,H-.2),(L-.46,-.06,.1),.045,10,(.3,.3,.4)); caixa(g('concreto','cimento'),((a+b)/2,-.10,.02),(porta,.50,.05),(.6,.6,.2)); [(redondo(fe,(x,-.45,0),(x,-.45,.75),.055,10,(.6,.5,.3))) for x in(a-.12,b+.12)]; CX['bras_galpao']=[((0,0,0),(L,.25,H)),((0,-.14,0),(.4,0,H)),((L-.4,-.14,0),(L,0,H))]; [REG.append(('cx','pintura2',(L/2,-.09,z),(L,.18,.17))) for z in(3.60,H-.09)]; return D
@mais
def bras_empena(L=10.8,H=1.9,par='pintura'):   # frontão que esconde o telhado de dois galpões
    D,g=novo(par); w=g('parede'); m=g('moldura','pintura2'); pt=[(0,0),(L,0),(L,.55),(L*.80,.55),(L*.5,H),(L*.20,.55),(0,.55)]; REG.append(('pano',par,((0,0,0),(L,0,0),(L,0,.55),(0,0,.55)))); REG.append(('pano',par,((L*.2,0,.55),(L*.8,0,.55),(L*.5,0,H),(L*.5,0,H-.001)))); [w.add([(x,y,z) for x,z in pt],[tuple(range(7))] if y==0 else [tuple(range(7))[::-1]],(.2,.6,.3),[(x/M,z/M) for x,z in pt]) for y in(0,.22)]
    for (x0,z0),(x1,z1) in zip(pt[2:],pt[3:]): l=math.hypot(x1-x0,z1-z0); c=(x0-x1)/l; s=(z0-z1)/l; caixa(m,((x0+x1)/2,.09,(z0+z1)/2+.04),(l+.06,.36,.10),(.4,.9,.4),np.array([[c,0,-s],[0,1,0],[s,0,c]]))
    [fita(m,[(L/2+r*math.cos(t),-.01,.98+r*math.sin(t)) for t in np.linspace(0,2*pi,28,endpoint=False)],.035,6,True) for r in(.36,)]; n=24; q=g('preto'); q.add([(L/2+.34*math.cos(2*pi*i/n),-.004,.98+.34*math.sin(2*pi*i/n)) for i in range(n)],[tuple(range(n))],(.1,0,0)); [tubo(g('ferro'),(L/2-.34,-.02,.98),(L/2+.34,-.02,.98),.03) or tubo(g('ferro'),(L/2,-.02,.64),(L/2,-.02,1.32),.03)]; return D
# ---------- MORUMBI: pedra, madeira, vidro. Nada disto parece o Jardins, que é muro liso com hera
@mais
def morumbi_muro(L=5.4,H=3.2,seed=1,par='pintura'):   # canjiquinha de verdade, lasca por lasca, faixa lisa e jardim em cima
    D,g=novo(par); parede(g('parede'),L,H,pe=True); r=random.Random(seed); q=g('pedra'); a,b=.0,L*.67; z=.0
    while z<H-.02:
        h=min(r.choice((.035,.05,.05,.075)),H-z); x=a
        while x<b-.01: l=min(r.uniform(.18,.62),b-x); l=b-x if b-x-l<.10 else l; s=r.uniform(.02,.062); caixa0(q,(x+l/2,-s/2,z+h/2),(l-.004,s,h-.004),(r.uniform(.05,1),.35*max(0,1-z/.6),.1)); x+=l
        z+=h
    caixa(g('concreto','cimento'),(L/2,.04,H+.03),(L,.30,.06),(.3,.8,.3)); [planta(g('folha'),g('barro'),.25+.42*k,.20,H+.02,.75+.3*(k%3==0),seed*7+k,False,13) for k in range(int(L/.42))]; [balizador(g('ferro'),g('luz','aceso'),x,0,2.5) for x in(b+.45,L-.45)]; n=int((L-b)/.14); m=g('madeira'); [caixa(m,(b+.10+(L-b-.2)*(i+.5)/n,-.02,1.25),(.045,.04,2.1),(.2,.3,.2)) for i in range(n) if 0]; REG.append(('pano','pedra',((a,-.05,0),(b,-.05,0),(b,-.05,H),(a,-.05,H)))); return D
@mais
def morumbi_entrada(L=7.2,H=3.8,par='pintura'):   # portão de ripa de madeira, porta de vidro, marquise em balanço, palmeirinha
    D,g=novo(par); v=[(.6,4.4,0,2.9),(5.1,6.3,0,2.9)]; parede(g('parede'),L,H,v,pe=True); m=g('madeira'); f=g('ferro'); n=34; [caixa(m,(.62+3.76*(i+.5)/n,.10,1.46),(.078,.035,2.86),(.15,.25,.2)) for i in range(n)]; caixa(f,(2.5,.14,1.46),(3.8,.03,2.9),(.2,.2,.2)); pano('madeira',(.6,.09,0),(4.4,.09,0),(4.4,.09,2.9),(.6,.09,2.9)); porta_v(g('vidro_fume'),f,5.13,6.27,2.88,.10); plano(g('preto'),(4.8,1.6,0),(6.6,1.6,0),(6.6,1.6,3.1),(4.8,1.6,3.1)); q=g('concreto','cimento'); caixa(q,(L/2+.4,-.80,3.22),(L-.2,1.9,.22),(.25,.7,.4)); k=26; [caixa(m,(L/2+.4,-1.68+1.62*i/k,3.09),(L-.4,.045,.03),(.15,.2,.1)) for i in range(k)]; [caixa(g('luz','aceso'),(x,-.85,3.085),(.13,.13,.03)) for x in(1.4,2.5,3.6,5.7)]; r=random.Random(4); w=g('pedra'); z=0
    while z<H-.02:
        h=min(r.choice((.05,.075)),H-z)
        for a,b in((4.4,5.1),(6.3,L)): x=a; 
        for a,b in((4.4,5.1),(6.3,L)):
            x=a
            while x<b-.01: l=min(r.uniform(.2,.6),b-x); l=b-x if b-x-l<.1 else l; s=r.uniform(.02,.06); caixa0(w,(x+l/2,-s/2,z+h/2),(l-.004,s,h-.004),(r.uniform(.05,1),.2,.1)); x+=l
        z+=h
    D['campainha']=interfone(4.75,1.35,-.062); camera(g('camera','plastico'),.3,0,2.95); [planta(g('folha'),g('barro'),x,-.38,0,h,k,True,15) for k,(x,h) in enumerate(((6.85,1.3),(.25,1.1)))]; CX['morumbi_entrada']=[((0,0,0),(L,.2,H)),((.5,-1.75,3.06),(L+.3,0,3.34))]; return D
@mais
def morumbi_torre(L=5.4,H=2.8,seed=1,av=1.9,par='pintura'):   # um por andar: varanda em arco de ponta a ponta, vidro do chão ao teto
    D,g=novo(par); v=[(.35,L-.35,.02,2.52)]; parede(g('parede'),L,H,v); esquadria(g('aluminio'),*v[0],.09,4,.05); recheio(g('vidro_claro'),g('cortina'),g('preto'),*v[0],.09,(.8,.55,.95)[seed%3],seed); n=18; arc=lambda e,q=0:[(L*i/n if 0<i<n else (0 if i==0 else L),-(av-.75+.75*math.sin(pi*i/n)+e)) for i in range(n+1)]; q=g('laje','pintura2'); A=arc(0); prisma(q,[(L,0),(0,0)]+A,-.20,0.,(.25,.55,.35)); V=g('vidro_fume'); al=g('aluminio'); B_=arc(-.06)
    for (x0,y0),(x1,y1) in zip(B_,B_[1:]): plano(V,(x0,y0,.04),(x1,y1,.04),(x1,y1,1.05),(x0,y0,1.05)); redondo(al,(x0,y0,1.08),(x1,y1,1.08),.022,8,(.2,.1,.2))
    [(redondo(al,(x,y,0),(x,y,1.08),.018,6)) for x,y in B_[::3]]; [plano(V,*(t if x>1 else t[::-1])) for x in(.03,L-.03) for t in[((x,-(av-.75)+.06,.04),(x,-.02,.04),(x,-.02,1.05),(x,-(av-.75)+.06,1.05))]]; [redondo(al,(x,-(av-.75)+.06,1.08),(x,0,1.08),.022,8) for x in(.03,L-.03)]
    [planta(g('folha'),g('barro'),x,-.55,0,h,seed+k,True,13) for k,(x,h) in enumerate(((.55,1.35),(L-.55,1.),(1.05,.6))[:2+seed%2])]; m=g('madeira'); s=1.7+1.2*(seed%2); caixa(m,(s,-1.05,.73),(1.3,.75,.04),(.2,.2,.1)); [redondo(m,(s+a,-1.05+b,0),(s+a,-1.05+b,.72),.025,6) for a in(-.55,.55) for b in(-.3,.3)]; [caixa(m,(s+a,-1.05+b,.44),(.44,.44,.04),(.2,.2,.1)) or caixa(m,(s+a,-1.05+b*1.45,.68),(.42,.03,.46),(.2,.2,.1)) for a in(-.35,.35) for b in(-.62,)]; caixa(g('luz','aceso'),(L/2,-.7,H-.215),(.5,.12,.02)); CX['morumbi_torre']=[((0,0,0),(L,.2,H)),((0,-av+.35,-.2),(L,0,0)),((0,-av,-.2),(L,-av+.25,1.08))]; REG.append(('cx','pintura2',(L/2,-(av-.25)/2,-.1),(L*.86,av-.25,.2))); return D
# ---------- ESQUINA em chanfro: ocupa 1,80 x 1,80. Origem no fim da fachada da frente; vira 45 graus e entrega a da rua do lado
E_=1.8*2**.5; GIRO=[0]
def esq(nome,fn,**k): f=lambda:(GIRO.__setitem__(0,1),fn(L=E_,**k))[1]; f.__name__=nome; KM[nome]=f
esq('esquina_loja',centro_loja); esq('esquina_andar',centro_andar,seed=2); esq('esquina_topo',centro_topo); esq('esquina_brise',centro_brise,seed=2)
def gira(D):
    c=2**-.5
    for p in D.values(): p.v=[np.array([c*(x-y),c*(x+y),z]) for x,y,z in p.v]; x,y,z=p.piv; p.piv=np.array([c*(x-y),c*(x+y),z])
    return D
def apara(D):   # o fundo escuro da janela não pode passar da lateral do prédio
    if 'preto' in D and D['preto'].v: X=[q[0] for q in D['parede'].v]; a,b=min(X)+.02,max(X)-.02; D['preto'].v=[np.array([min(b,max(a,x)),y,z]) for x,y,z in D['preto'].v]
def pega(nome,**k):   # a peça pronta para a cena, já girada se for esquina
    REG.clear(); GIRO[0]=0; D=KM[nome](**k); nome!='morumbi_casa' and apara(D); D=longe() if os.environ.get('LONGE') else D; return gira(D) if GIRO[0] else D
def exporta_mais(nomes):
    os.makedirs(OM,exist_ok=True); J=OM+'mais.json'; FI=json.load(open(J)) if os.path.exists(J) else {}
    for nome in nomes:
        bpy.ops.wm.read_factory_settings(use_empty=True); D=pega(nome); PL=longe(); g_=GIRO[0]; PL=gira(PL) if g_ else PL; base=nome.replace('esquina_','centro_'); al={'parede':1}; t={}; dupla_={'hera','folha','cortina','vidro_claro','vidro_fume','pintura2'}
        for k,p in D.items():
            if not p.f: continue
            p.n=k; o=MI.faz(p); o.name=nome+'_'+k; m=bpy.data.materials.new('MI_kit_'+p.mat); m.use_nodes=True; m.use_backface_culling=p.mat not in dupla_; o.data.materials.append(m); t[k]=sum(len(f)-2 for f in p.f)
        v=np.array(D['parede'].v); lo,hi=v.min(0),v.max(0); bx=CX.get(nome) or (g_ and CX.get(base)) or ([((0,0,0),(E_,.2,hi[2]))] if g_ else [((lo[0],0,lo[2]),(hi[0],.2,hi[2]))])
        for i,(a,c) in enumerate(bx): me=bpy.data.meshes.new('u'); w=[[float((a,c)[(j>>s)&1][s]) for s in range(3)] for j in range(8)]; w=[(2**-.5*(x-y),2**-.5*(x+y),z) if g_ else (x,y,z) for x,y,z in w]; me.from_pydata(w,[],[(0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5)]); u=bpy.data.objects.new(f'UCX_{nome}_{i:02d}',me); bpy.context.scene.collection.objects.link(u); u['superficie']=MI.SUPM[D['parede'].mat]
        X=dict(export_format='GLTF_SEPARATE',export_yup=True,export_vertex_color='ACTIVE',export_all_vertex_colors=False,export_extras=True,export_animations=False); bpy.ops.export_scene.gltf(filepath=OM+nome+'.gltf',**X); bpy.ops.wm.read_factory_settings(use_empty=True); tl=0
        for k,p in PL.items(): p.n=nome+'_longe_'+k; o=MI.faz(p); m=bpy.data.materials.new('MI_kit_'+p.mat); m.use_nodes=True; m.use_backface_culling=True; o.data.materials.append(m); tl+=sum(len(f)-2 for f in p.f)
        bpy.ops.export_scene.gltf(filepath=OM+nome+'_longe.gltf',**X); FI[nome]=dict(triangulos=sum(t.values()),longe=tl,pecas=t); print(nome,sum(t.values()),tl)
    json.dump(FI,open(J,'w'),indent=1,ensure_ascii=False)
if __name__=='__main__': exporta_mais(sys.argv[1:] or list(KM))
