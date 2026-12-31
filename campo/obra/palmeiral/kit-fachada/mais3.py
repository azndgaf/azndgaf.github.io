# Faria Lima (Interiores). Torre inteira numa peça (a quina inclina, não dá para empilhar), torre média em módulo, praça, árvore e café em que se entra. python3 mais3.py [peça]
from mais2 import *; ANTES3=set(KM); MI.SUPM.update(vidro_fl='vidro_temperado',vidro_flo='vidro_temperado',vidro_fl2='vidro_temperado',vidro_limpo='vidro_temperado',branco='aco',travertino='pedra',tronco='madeira',copa='folha',carpete='tecido')
W_,D_,AN,PE=32.4,21.6,26,6.8   # frente, lado, andares, pé-direito do saguão
cz=lambda z:0. if z<PE+2.8 else 11.5*min(1,(z-PE-2.8)/(AN*2.8-2.8))      # quanto a quina já entrou nesta altura
VAO=(5.4,17.55,15,18)   # jardim: x0, x1, andar de baixo, andar de cima
@mais
def farialima_torre(par='vidro_flo'):
    D,g=novo(par); w=g('parede'); V=g('vidro_fl'); al=g('montante','branco'); la=g('laje','pintura2'); C=g('forro','branco'); K=g('nucleo','cimento'); lz=g('luz','aceso'); pr=g('persiana'); r=random.Random(11); H=PE+AN*2.8; m=1.35
    def faixa(p0,p1,q0,q1,z0,z1,cega,fl):   # um vidro: peitoril cego embaixo, visão em cima
        a=np.array([*p0,z0]);b=np.array([*p1,z0]);c=np.array([*q1,z1]);d_=np.array([*q0,z1]); k=.26; a2,b2=a+(d_-a)*k,b+(c-b)*k; plano(w,a,b,b2,a2); plano(w if cega else V,a2,b2,c,d_)
    for f in range(AN):
        z0,z1=PE+2.8*f,PE+2.8*(f+1); c0,c1=cz(z0),cz(z1); vao=VAO[2]<=f<VAO[3]; B0,B1=W_-c0,W_-c1; xs=[x for x in np.arange(0,W_+.01,m) if x<min(B0,B1)-.25]; aceso=r.random()<.30
        for x0,x1 in zip(xs,xs[1:]):
            if vao and x0>=VAO[0]-.01 and x1<=VAO[1]+.01: continue
            faixa((x0,0),(x1,0),(x0,0),(x1,0),z0,z1,False,f)
        faixa((xs[-1],0),(B0,0),(xs[-1],0),(B1,0),z0,z1,False,f); [tubo(al,(x,-.10,z0),(x,-.10,z1),.05,.24) for x in xs if not(vao and VAO[0]+.1<x<VAO[1]-.1)]
        if c1>.6:   # a quina: plano só, inclinado
            n=7; P0=[(W_-c0+c0*t/n,c0*t/n) for t in range(n+1)]; P1=[(W_-c1+c1*t/n,c1*t/n) for t in range(n+1)]; [faixa(P0[i],P0[i+1],P1[i],P1[i+1],z0,z1,False,f) for i in range(n)]; [redondo(al,(*P0[i],z0),(*P1[i],z1),.045 if 0<i<n else .11,5,(.1,.2,.2),False) for i in range(n+1)]
        ys=[y for y in np.arange(D_,-.01,-m) if y>max(c0,c1)+.25][::-1]; faixa((W_,c0),(W_,ys[0]),(W_,c1),(W_,ys[0]),z0,z1,False,f)
        [faixa((W_,a),(W_,b_),(W_,a),(W_,b_),z0,z1,False,f) for a,b_ in zip(ys,ys[1:])]; [tubo(al,(W_+.10,y,z0),(W_+.10,y,z1),.05,.24) for y in ys]
        # dentro: laje clara, forro, luz em régua; o núcleo no meio fecha a vista
        x=min(B0,B1); prisma(la,[(.12,.14),(x-.1,.14),(W_-.14,max(c0,c1)+.1),(W_-.14,D_-.1),(.12,D_-.1)] if not vao else [(.12,3.4),(W_-.14,3.4+c1*.0+max(0,c1-3.4)),(W_-.14,D_-.1),(.12,D_-.1)],z0-.30,z0,(.1,.2,.1))
        if aceso: [caixa(lz,(q,2.0+c1*.35,z1-.33),(1.2,.10,.03)) for q in np.arange(1.35,x-2,2.7) if not(vao and VAO[0]-1<q<VAO[1]+1)]
        [persiana(pr,x0+.06,x0+m-.06,z0+.75,z1,.16,r.choice((.25,.45,.8)),.11) for x0 in xs[:-1] if r.random()<.13 and not(vao and VAO[0]-.1<x0<VAO[1])]
    caixa(K,(W_/2-3,D_/2+1.5,H/2),(17,8.5,H-.4)); [caixa(K,(q,2.6,PE+AN*1.4),(.8,.8,AN*2.8-.3),(.2,.2,.1)) for q in(2.7,)]
    # jardim suspenso: três andares cavados na frente
    a,b=VAO[0],VAO[1]; z0,z1=PE+2.8*VAO[2],PE+2.8*VAO[3]; md=g('madeira'); caixa(la,((a+b)/2,1.7,z0-.05),(b-a,3.4,.3)); k=int((b-a)/.16); [caixa(md,(a+.08+.16*i,1.7,z1-.16),(.07,3.3,.05),(.1,.15,.1)) for i in range(k)]; caixa(g('preto'),((a+b)/2,1.7,z1-.10),(b-a,3.4,.02))
    [caixa(la,(x,1.7,(z0+z1)/2),(.18,3.4,z1-z0)) for x in(a+.09,b-.09)]; vidraca(V,al,a+.2,b-.2,z0+.1,z1-.2,3.4,9,.05); [plano(V,(a+.2+1.31*i,.06,z0+.1),(a+.2+1.31*(i+1)-.02,.06,z0+.1),(a+.2+1.31*(i+1)-.02,.06,z0+1.2),(a+.2+1.31*i,.06,z0+1.2)) for i in range(9)]; [caixa(lz,(x,1.7,z1-.20),(.16,.16,.03)) for x in np.arange(a+1,b,1.7)]; F=g('folha'); Bz=g('barro'); caixa(g('canteiro','cimento'),((a+b)/2,.75,z0+.30),(b-a-.6,.8,.42)); [planta(F,Bz,a+.6+.62*i,.75,z0+.45,r.uniform(.8,1.9),i,False,13) for i in range(18)]
    # saguão recuado, colunas finas, fundo de travertino ripado aceso
    X=W_-.6; vidraca(V,al,.6,14.9,.02,PE-.7,2.6,9,.05); vidraca(V,al,17.5,X,.02,PE-.7,2.6,9,.05); porta_v(V,al,14.95,16.2,3.0,2.6); porta_v(V,al,16.2,17.45,3.0,2.6); vidraca(V,al,14.95,17.45,3.06,PE-.7,2.6,2,.05); tv=g('travertino'); n=int((W_-2)/.45); [caixa(tv,(1+.45*(i+.5),6.6+.06*(i%2),(PE-.7)/2),(.43,.2,PE-.7),(r.uniform(.1,.9),.1,.1)) for i in range(n)]; pi=g('piso','granito'); pi.add([(0,0,.015),(W_,0,.015),(W_,6.6,.015),(0,6.6,.015)],[(0,1,2,3)],(.1,.05,0)); C.add([(0,0,PE-.62),(0,6.6,PE-.62),(W_,6.6,PE-.62),(W_,0,PE-.62)],[(0,1,2,3)],(.1,.1,.1)); [caixa(lz,(x,yy,PE-.64),(1.6,.10,.03)) for x in np.arange(2.7,W_-1,2.7) for yy in(1.2,4.4)]; caixa(lz,(W_/2,6.44,PE-.72),(W_-2.4,.06,.05)); caixa(la,(W_/2,D_/2,PE-.31),(W_,D_,.56),(.2,.3,.2)); [redondo(al,(x,.7,0),(x,.7,PE-.6),.24,18) for x in(1.2,8.1,24.3,31.2)]; [redondo(al,(W_-.8,y,0),(W_-.8,y,PE-.6),.24,18) for y in(7.5,14,20.4)]
    vidro_l=[(W_-2.2,2.6),(W_-2.2,D_-.4)]; plano(V,(*vidro_l[0],.02),(*vidro_l[1],.02),(*vidro_l[1],PE-.62),(*vidro_l[0],PE-.62)); caixa(al,(16.2,.2,3.35),(5.4,4.4,.14),(.1,.3,.2)); [caixa(lz,(x,-.6,3.27),(.14,.14,.02)) for x in(14.4,16.2,18.)]; bal=g('balcao','travertino'); caixa(bal,(21.8,5.2,.55),(4.2,.8,1.1),(.7,.1,.1)); caixa(md,(21.8,5.05,1.13),(4.4,1.1,.05))
    # coroa: a pele sobe 4 m, aberta atrás; casa de máquinas e antena
    c=cz(H); Q=[(0,0),(W_-c,0),(W_,c),(W_,D_)]
    for (p0,p1) in zip(Q,Q[1:]): l=math.dist(p0,p1); n=max(1,round(l/m)); T=[(p0[0]+(p1[0]-p0[0])*i/n,p0[1]+(p1[1]-p0[1])*i/n) for i in range(n+1)]; [plano(V,(*T[i],H),(*T[i+1],H),(*T[i+1],H+3.4),(*T[i],H+3.4)) for i in range(n)]; [tubo(al,(*q,H),(*q,H+3.4),.05,.10) for q in T]; redondo(al,(*p0,H+3.4),(*p1,H+3.4),.09,8)
    prisma(la,[(0,0),(W_-c,0),(W_,c),(W_,D_),(0,D_)],H-.3,H,(.2,.5,.3)); caixa(K,(11,12,H+1.7),(12,7,3.4),(.3,.5,.4)); q=g('ar','plastico'); [caixa(q,(5+2.6*i,17.2,H+1.0),(2.0,2.0,1.9),(.2,.4,.2)) for i in range(5)]; redondo(al,(9,12,H+3.4),(9,12,H+10),.07,8); redondo(g('farol','aceso'),(9,12,H+10),(9,12,H+10.25),.10,8)
    # fundo e lado de trás: pele cega
    [plano(w,(W_,D_,z),(0,D_,z),(0,D_,z+2.76),(W_,D_,z+2.76)) or plano(w,(0,D_,z),(0,0,z),(0,0,z+2.76),(0,D_,z+2.76)) for z in np.arange(PE,H-.1,2.8)]; [plano(g('sup','cimento'),(W_,D_,0),(0,D_,0),(0,D_,PE),(W_,D_,PE)) , plano(g('sup'),(0,D_,0),(0,0,0),(0,0,PE),(0,D_,PE))]
    REG.clear(); q=lambda mt,*v:REG.append(('pano',mt,v)); zq=PE+2.8; q('vidro_flo',(0,0,PE),(W_,0,PE),(W_,0,zq),(0,0,zq)); q('vidro_flo',(0,0,zq),(W_,0,zq),(W_-c,0,H),(0,0,H)); q('vidro_flo',(W_,0,zq),(W_,0,zq+.01),(W_,c,H),(W_-c,0,H)); q('vidro_flo',(W_,0,PE),(W_,D_,PE),(W_,D_,zq),(W_,0,zq)); q('vidro_flo',(W_,0,zq),(W_,D_,zq),(W_,D_,H),(W_,c,H)); q('vidro_flo',(W_,D_,0),(0,D_,0),(0,D_,H),(W_,D_,H)); q('vidro_flo',(0,D_,0),(0,0,0),(0,0,H),(0,D_,H)); q('cimento',(a,-.05,z0),(b,-.05,z0),(b,-.05,z1),(a,-.05,z1)); q('vidro_fume',(a+.4,-.07,z0+.2),(b-.4,-.07,z0+.2),(b-.4,-.07,z1-1.6),(a+.4,-.07,z1-1.6)); [q('vidro_fl2',(0,-.03,z+1.),(W_-cz(z+2.6)-.05,-.03,z+1.),(W_-cz(z+2.6)-.05,-.03,z+2.6),(0,-.03,z+2.6)) for z in np.arange(PE,H-.1,2.8)]; [q('vidro_fl2',(W_+.03,cz(z+2.6)+.05,z+1.),(W_+.03,D_,z+1.),(W_+.03,D_,z+2.6),(W_+.03,cz(z+2.6)+.05,z+2.6)) for z in np.arange(PE,H-.1,2.8)]; REG.extend([('cx','cimento',(W_/2,D_/2,PE-.31),(W_,D_,.56)),('cx','travertino',(W_/2,6.6,3),(W_-2,.3,6)),('cx','cimento',(11,12,H+1.7),(12,7,3.4))])
    CX['farialima_torre']=[((0,2.55,0),(14.95,2.65,PE)),((17.45,2.55,0),(W_,2.65,PE)),((0,6.5,0),(W_,D_,PE)),((0,0,PE-.6),(W_,D_,PE+2.8)),((0,0,PE+2.8),(W_-c,D_,H)),((W_-c,c,PE+2.8),(W_,D_,H)),((W_-2.25,2.6,0),(W_-2.15,D_,PE)),((14.95,2.55,3.),(17.45,2.65,PE)),((13.5,-2,3.28),(18.9,2.4,3.42))]+[((x-.24,.46,0),(x+.24,.94,PE)) for x in(1.2,8.1,24.3,31.2)]; return D
@mais
def farialima_andar(L=2.7,H=2.8,seed=1,luz=None,par='vidro_flo'):   # a torre média: vidro claro inteiro e duas lâminas brancas
    D,g=novo(par); parede(g('parede'),L,H,[(.0,L,.36,2.62)],esp=.05,q=1.4); V=g('vidro_fl'); b=g('lamina','branco'); r=random.Random(seed*7+1); [plano(V,(x+.01,.02,.36),(x+1.34,.02,.36),(x+1.34,.02,2.62),(x+.01,.02,2.62)) for x in(0,1.35)]; [prisma(b,[(0,-e),(L,-e),(L,0),(0,0)],z,z+.07,(.1,.4,.2)) for z,e in((2.60,.62),(1.75,.34))]; [tubo(b,(x,.05,0),(x,.05,H),.035,.09) for x in(.02,1.35,L-.02)]; caixa(g('laje','pintura2'),(L/2,1.6,2.72),(L,3.0,.12)); d_=r.choice((0,0,.2,.5)); d_ and persiana(g('persiana'),.05,1.30,.36,2.70,.14,d_,.10)
    plano(g('fundo','cimento'),(0,3.1,0),(L,3.1,0),(L,3.1,H),(0,3.1,H)); (r.random()<.35 if luz is None else luz) and caixa(g('luz','aceso'),(L/2,1.4,2.645),(1.6,.10,.02)); pano('vidro_flo',(0,.0,.36),(L,.0,.36),(L,.0,2.62),(0,.0,2.62)); REG.extend([('cx','branco',(L/2,-.31,2.63),(L,.62,.07)),('cx','branco',(L/2,-.17,1.78),(L,.34,.07))]); return D
@mais
def farialima_arvore(h=7.5,seed=3,par='tronco'):   # árvore de praça, copa em nuvem de folha
    D,g=novo(par); r=random.Random(seed); t=g('parede'); pts=[]; base=np.array([0,0,0.]); topo=np.array([.15,.1,h*.42]); redondo(t,base,topo*.5+[.05,0,0],.13,9,(.4,.5,.2)); redondo(t,topo*.5+[.05,0,0],topo,.105,9,(.3,.4,.2))
    for i in range(7):
        a=2*pi*i/7+r.uniform(-.3,.3); e=topo+np.array([math.cos(a)*h*.20,math.sin(a)*h*.20,h*r.uniform(.14,.26)]); redondo(t,topo,e,.055,6,(.3,.4,.2)); pts.append(e)
        for k in range(3): b_=a+r.uniform(-.9,.9); e2=e+np.array([math.cos(b_)*h*.12,math.sin(b_)*h*.12,h*r.uniform(.05,.16)]); redondo(t,e,e2,.025,5,(.3,.4,.2),False); pts.append(e2)
    c=g('copa')
    for p in pts:
        for _ in range(105):
            q=p+np.array([r.gauss(0,1) for _ in range(3)])*[h*.075,h*.075,h*.052]; u=np.array([r.gauss(0,1),r.gauss(0,1),r.gauss(0,.5)]); u/=np.linalg.norm(u); v=np.cross(u,[r.gauss(0,.5),r.gauss(0,.5),1]); v/=np.linalg.norm(v)+1e-6; s=r.uniform(.13,.22); luzf=min(1,max(0,.35+.5*(q[2]-topo[2])/(h*.4)+r.uniform(-.2,.2))); c.add([q-u*s,q-v*s*.45,q+u*s,q+v*s*.45],[(0,1,2,3)],(luzf,.3,.2))
    REG.clear(); [REG.append(('cx','copa',(*(topo+[0,0,h*.22]),),(h*.55*k,h*.55*k,h*q))) for k,q in((1,.20),(.72,.34))]; REG.append(('cx','tronco',(.08,.05,h*.21),(.24,.24,h*.42))); CX['farialima_arvore']=[((-.13,-.13,0),(.15,.15,h*.42))]; return D
@mais
def farialima_banco(par='granito2'):   # banco em arco, assento de ripa, canteiro no meio com lugar para a árvore
    D,g=novo(par); w=g('parede'); md=g('madeira'); n=40; ar=lambda R,z:[(R*math.cos(2*pi*i/n),R*math.sin(2*pi*i/n),z) for i in range(n)]
    for R0,R1,h in((1.75,1.95,.50),):
        for i in range(n): j=(i+1)%n; A_,B_,C_,E=ar(R1,0),ar(R1,h),ar(R0,h),ar(R0,.2); w.add([A_[i],A_[j],B_[j],B_[i]],[(0,1,2,3)],(.3,.4,.2)); w.add([B_[i],B_[j],C_[j],C_[i]],[(0,1,2,3)],(.3,.7,.3)); w.add([C_[i],C_[j],E[j],E[i]],[(0,1,2,3)],(.2,.5,.2))
    te=g('terra','terra'); te.add(ar(1.76,.40),[tuple(range(n))],(.2,.2,.1)); m=62
    for i in range(int(m*.72)): a=2*pi*i/m+.5; c,s=math.cos(a),math.sin(a); caixa(md,(c*2.17,s*2.17,.45),(.46,.17,.045),(.4,.3,.1),np.array([[c,-s,0],[s,c,0],[0,0,1]]))
    [caixa(g('ferro'),(math.cos(a)*2.17,math.sin(a)*2.17,.21),(.40,.05,.42),(.4,.4,.2),np.array([[math.cos(a),-math.sin(a),0],[math.sin(a),math.cos(a),0],[0,0,1]])) for a in np.linspace(.55,.5+2*pi*.71,8)]; F=g('folha'); Bz=g('barro'); r=random.Random(4); [planta(F,Bz,math.cos(a)*q,math.sin(a)*q,.38,r.uniform(.35,.6),i,False,11) for i,(a,q) in enumerate((r.uniform(0,6.28),r.uniform(.6,1.5)) for _ in range(16))]; REG.append(('cx','granito2',(0,0,.25),(3.6,3.6,.5))); CX['farialima_banco']=[((-1.9,-1.35,0),(1.9,1.35,.5)),((-1.35,-1.9,0),(1.35,1.9,.5))]; return D
@mais
def farialima_cafe(L=8.1,P_=5.4,H=3.4,par='madeira'):   # quiosque de vidro na praça: entra-se pela frente, três paredes de vidro, balcão no fundo
    D,g=novo(par); V=g('vidro_limpo'); al=g('ferro'); md=g('parede'); lz=g('luz','aceso'); la=g('laje','cimento'); caixa(la,(L/2,P_/2,.03),(L,P_,.06),(.3,.4,.2)); caixa(la,(L/2,P_/2-.5,H+.12),(L+1.2,P_+1.8,.24),(.2,.6,.3)); n=int((L+1)/.15); [caixa(md,(-.45+.15*i,P_/2-.5,H-.03),(.06,P_+1.6,.05),(.1,.15,.1)) for i in range(n+1)]; [tubo(al,(x,y,0),(x,y,H),.09) for x in(.05,L-.05) for y in(.05,P_-.05)]
    vidraca(V,al,.1,2.7,.08,H-.06,.05,2,.05); vidraca(V,al,4.5,L-.1,.08,H-.06,.05,2,.05); [tubo(al,(x,.05,0),(x,.05,H),.05) for x in(2.7,4.5)]; vidraca(V,al,2.7,4.5,2.4,H-.06,.05,1,.04)
    for x,s in((.05,-1),(L-.05,1)):
        q=[(x,.1,.08),(x,P_-1.4,.08),(x,P_-1.4,H-.06),(x,.1,H-.06)]; plano(V,*(q if s>0 else q[::-1])); [tubo(al,(x,y,0),(x,y,H),.05) for y in(2.0,P_-1.4)]; caixa(md,(x,P_-.7,H/2),(.12,1.4,H),(.2,.3,.2))
    caixa(md,(L/2,P_-.06,H/2),(L,.12,H),(.2,.3,.2)); t=g('travertino'); caixa(t,(L/2+.6,P_-1.75,.52),(5.2,.62,.98),(.6,.1,.1)); caixa(g('tampo','granito'),(L/2+.6,P_-1.78,1.04),(5.4,.78,.05)); r=random.Random(6); lo=g('louca','branco')
    # máquina, moinho, vitrine de doce, xícaras, prateleira
    mq=g('maquina','aluminio'); caixa(mq,(3.3,P_-1.62,1.27),(.95,.50,.40),(.2,.2,.2)); caixa(mq,(3.3,P_-1.70,1.52),(1.0,.56,.08),(.2,.2,.2)); [redondo(al,(2.98+.32*i,P_-1.9,1.22),(2.98+.32*i,P_-2.02,1.16),.022,7) for i in range(3)]; [torno(lo,[(.03,0),(.042,.02),(.045,.055)],(2.95+.09*i,P_-1.62,1.56),10,(.1,.1,.1)) for i in range(8)]; caixa(al,(4.15,P_-1.62,1.22),(.18,.24,.30)); torno(g('vidro_fume'),[(.05,0),(.10,.20),(.10,.24)],(4.15,P_-1.62,1.37),12)
    vt=(5.35,P_-1.85); caixa(V,(vt[0],vt[1],1.27),(1.3,.5,.42)); [caixa(lo,(vt[0]-.45+.30*i,vt[1],z),(.24,.34,.012)) for i in range(4) for z in(1.09,1.27)]; dc=g('doce','barro'); [torno(dc,[(.0,.055),(.03,.05),(.045,.02),(.03,0)],(vt[0]-.51+.30*i+.12*k,vt[1]+r.uniform(-.1,.1),z+.006),9,(r.random(),.3,.1),False) for i in range(4) for z in(1.09,1.27) for k in(0,1)]
    for z in(1.75,2.15,2.55): caixa(al,(L/2+.4,P_-.24,z),(5.6,.26,.03)); [torno(g('pote',r.choice(('branco','barro','vidro_fume'))) if 0 else r.choice((lo,dc,dc,g('garrafa','vidro_fume'),g('lata','latao'))),r.choice(([(.05,0),(.055,.10),(.04,.15),(.042,.18)],[(.045,0),(.045,.13),(.045,.135)],[(.035,0),(.037,.16),(.014,.21),(.014,.27)],[(.06,0),(.06,.08),(.062,.085)])),(2.0+.31*i,P_-.24,z+.015),9,(r.random(),.2,.1)) for i in range(17) if r.random()<.75]; caixa(lz,(L/2+.4,P_-.13,z-.04),(5.5,.02,.02))
    [caixa(lz,(x,y,H-.065),(.16,.16,.02)) for x in(1.4,3.1,4.9,6.7) for y in(1.1,2.7)]; caixa(g('lousa','ferro'),(1.05,P_-.14,2.0),(1.25,.03,1.4),(.1,.1,.1)); [(redondo(al,(x,P_-1.75,H-.05),(x,P_-1.75,2.42),.006,5),torno(g('pendente','latao'),[(.02,.20),(.05,.18),(.13,.02),(.14,0)],(x,P_-1.75,2.24),14),caixa(lz,(x,P_-1.75,2.26),(.08,.08,.05))) for x in(2.7,4.2,5.7,7.0)]
    def mesa(x,y,z=.06):
        redondo(al,(x,y,z),(x,y,z+.72),.028,8); torno(al,[(.24,0),(.24,.02),(.03,.035)],(x,y,z),18); torno(g('tampo'),[(0,.75),(.34,.75),(.34,.72),(0,.72)],(x,y,z),24)
        for a in(r.uniform(-.3,.3),pi+r.uniform(-.3,.3)): X,Y=x+math.cos(a)*.62,y+math.sin(a)*.62; R=np.array([[math.cos(a),-math.sin(a),0],[math.sin(a),math.cos(a),0],[0,0,1]]); caixa(md,(X,Y,z+.45),(.40,.40,.03),(.3,.2,.1),R); bx=np.array([X,Y,z])+R@np.array([.19,0,.70]); caixa(md,bx,(.025,.38,.20),(.3,.2,.1),R); [redondo(al,np.array([X,Y,z])+R@np.array([i*.17,j*.17,.44]),np.array([X,Y,z])+R@np.array([i*.20,j*.19,0]),.011,6) for i in(-1,1) for j in(-1,1)]; [redondo(al,np.array([X,Y,z])+R@np.array([.18,j*.17,.44]),np.array([X,Y,z])+R@np.array([.19,j*.17,.78]),.010,6) for j in(-1,1)]
        r.random()<.8 and (torno(lo,[(.0,0),(.06,.008),(.065,.014)],(x+.1,y,z+.752),12),torno(lo,[(.025,0),(.036,.02),(.038,.05)],(x+.1,y,z+.762),10))
    mesa(1.35,1.5); mesa(6.6,1.5); [mesa(x,-1.5+(i%2)*.3,0.) for i,x in enumerate((.9,5.6,7.6))]; F=g('folha'); Bz=g('barro'); planta(F,Bz,.5,P_-2.0,.06,1.5,2,True,15); planta(F,Bz,L-.45,.6,.06,1.2,5,True,14); lt=g('placa','letreiro'); caixa(lt,(L/2,-1.32,H+.12),(2.4,.05,.34),(.1,.2,.1))
    CX['farialima_cafe']=[((0,0,0),(2.7,.1,H)),((4.5,0,0),(L,.1,H)),((0,0,0),(.1,P_,H)),((L-.1,0,0),(L,P_,H)),((0,P_-.12,0),(L,P_,H)),((0,0,0),(L,P_,.06)),((-.6,-1.4,H),(L+.6,P_+.4,H+.24)),((L/2-2.1,P_-2.15,0),(L/2+3.3,P_-1.4,1.07))]; return D
if __name__=='__main__': exporta_mais(sys.argv[1:] or [k for k in KM if k not in ANTES3])
