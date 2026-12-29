# As três fechaduras, as mixas e os três pedaços de porta. Zero = eixo do miolo, na face da porta. Só o que se vê por fora.
from malha import *
def rasgo(P): return laco([(x/1000,z/1000) for x,z in P])
RASGO=dict(comum=rasgo([(-.75,-4.6),(.95,-4.6),(.95,-2.5),(1.75,-1.9),(1.75,-.9),(.55,-.3),(.55,1.0),(1.35,1.6),(1.35,2.5),(.75,3.1),(.75,4.7),(-.85,4.7),(-.85,3.0),(-1.55,2.5),(-1.55,1.7),(-.85,1.1),(-.85,-.9),(-1.45,-1.5),(-1.45,-2.5),(-.75,-3.1)]),
 reforcada=rasgo([(-1.05,-4.4),(.65,-4.7),(1.15,-3.4),(.55,-2.2),(1.65,-1.4),(1.65,-.5),(.65,.2),(1.05,1.6),(.5,2.7),(1.0,3.6),(.75,4.7),(-.75,4.7),(-1.25,3.3),(-.65,2.2),(-1.55,1.1),(-1.55,.2),(-.75,-.5),(-1.25,-2.0),(-.65,-3.2)]),
 multiponto=rasgo([(-1.45,-4.55),(1.45,-4.55),(1.45,-1.1),(.95,-.8),(.95,.4),(1.45,.7),(1.45,4.55),(-1.45,4.55),(-1.45,1.6),(-.95,1.3),(-.95,-.1),(-1.45,-.4)]))
def miolo(nome,r,p1,fund,b=.00035):      # disco que gira com o rasgo aberto; no fundo, só escuro
    m=Peca('miolo'); extr(m,circ(r,72),[RASGO[nome]],p1-.004,p1,b,'miolo',seg=3,dens=3.2,bf=.00022,furo_p0=p1-fund,furo_tipo='vao',dens_furo=1.0); H=RASGO[nome]*1.2; m.poe(np.stack([H[:,0],np.full(len(H),-(p1-fund)),H[:,1]],1),np.tile([0,-1,0],(len(H),1)),H,[t for t in tessellate_polygon([[Vector((*v,0)) for v in H]])],'vao',fundo=fund,dens=.4); return m
def fenda(e,c,p,R,g,l=.0009,al=.0012,tipo='parafuso'):      # parafuso de fenda de verdade: duas meias cabeças sobre um disco
    torno(e,[(R*1.05,p-.0004),(R*.985,p-.0002),(R*.985,p+.0002),(0,p+.0002)],c,tipo+'_fundo',40,dens=.8); a0=math.asin(l/R); 
    for k in(0,1): t=np.linspace(a0,math.pi-a0,26)+k*math.pi; q=np.stack([R*np.cos(t),R*np.sin(t)],1); G=math.radians(g); q=q@A([[math.cos(G),math.sin(G)],[-math.sin(G),math.cos(G)]]); extr(e,fino(q,.0007),[],p,p+al,.00030,tipo,c=c,seg=3,dens=2.2)
def allen(e,c,p,R,g,tipo='parafuso'): h=laco([(R*.46*math.cos(math.radians(g+60*k)),R*.46*math.sin(math.radians(g+60*k))) for k in range(6)]); extr(e,circ(R,44),[fino(h,.0006)],p-.001,p+.0009,.00045,tipo,c=c,seg=3,dens=2.2,bf=.00012,furo_p0=p-.0022,furo_tipo='vao',dens_furo=.8); H=h*1.2; e.poe(np.stack([H[:,0]+c[0],np.full(6,-(p-.0022)),H[:,1]+c[1]],1),np.tile([0,-1,0],(6,1)),H,[(0,1,2),(0,2,3),(0,3,4),(0,4,5)],'vao',fundo=.004,dens=.5)
def comum():      # latão gasto, cano de casa antiga: espelho de ponta redonda com degrau, maçaneta curva de caracol
    e=Peca('espelho'); W,H=.046,.212; cz=.022; C=fino(ret(W,H,.0228,16,(0,cz)),.0045); f=euro(.00055); ci=ret(W-.0092,H-.0092,.0180,16,(0,cz)); extr(e,C,[fino(ci,.012)],0,.0026,.0011,'chapa',seg=4,bf=.0001,dens_furo=.05); ci=ret(W-.0072,H-.0072,.0190,16,(0,cz)); extr(e,fino(ci,.0045),[f],.0022,.0037,.0007,'chapa',seg=3,furo_tipo='chapa_vao',bf=.0005)
    for z,g in((.114,28),(-.070,-52)): fenda(e,(0,z),.0037,.0039,g)
    HZ=.070; torno(e,[(.0150,.0034),(.0150,.0050),(.0143,.0062),(.0126,.0068),(.0121,.0082),(.0113,.0092),(.0098,.0096)],(0,HZ),'rosca',64,dens=1.6)
    extr(e,euro(),[circ(.00665,64)],-.004,.0072,.0006,'cilindro',seg=3,dens=2.6,bf=.0003,furo_p0=.0015); m=miolo('comum',.0065,.0069,.015)
    h=Peca('macaneta',(0,0,HZ)); torno(h,[(.0092,.0070),(.0092,.0125),(.0101,.0135),(.0107,.0150),(.0101,.0165),(.0088,.0175),(.0080,.0200)],(0,HZ),'macaneta',48,dens=1.5)
    P=curva([(0,-.0185,0),(0,-.034,0),(-.0045,-.0480,.0004),(-.0190,-.0545,.0022),(-.0450,-.0560,.0050),(-.0750,-.0545,.0030),(-.0980,-.0520,-.0040),(-.1130,-.0500,-.0105),(-.1200,-.0490,-.0085),(-.1205,-.0485,-.0020),(-.1160,-.0485,.0008)],66); u=np.linspace(0,1,66); a=np.interp(u,[0,.10,.22,.42,.62,.80,.90,1],[.0078,.0074,.0082,.0098,.0094,.0068,.0052,.0044]); b=np.interp(u,[0,.10,.22,.42,.62,.80,.90,1],[.0078,.0074,.0078,.0070,.0066,.0058,.0048,.0042]); P,a,b=redonda(P,a,b,.0042); varre(h,P+[0,0,HZ],a,b,2.15,'macaneta',30,dens=1.25,mao=lambda P:smo(-.022,-.050,P[:,0]))
    return e,m,h
def reforcada():      # aço escovado, chapa grossa de canto vivo, copo cônico em volta do miolo, quatro allen
    e=Peca('espelho'); W,H=.056,.232; cz=.026; furo=circ(.0128,72); extr(e,fino(ret(W,H,.0045,8,(0,cz)),.006),[furo],0,.0085,.0011,'chapa',seg=4,bf=.0004,furo_tipo='chapa_vao')
    for x in(-.0205,.0205):
        for z,g in((.1335,8),(-.0815,37)): allen(e,(x,z),.0085,.0040,g+x*900)
    HZ=.085; torno(e,[(.0170,.0084),(.0170,.0105),(.0163,.0112),(.0112,.0112),(.0109,.0109),(.0109,.0090)],(0,HZ),'rosca',72,dens=1.5)
    torno(e,[(.0222,.0084),(.0222,.0098),(.0217,.0105),(.0166,.0172),(.0160,.0176),(.0109,.0176),(.0104,.0171),(.0098,.0125)],(0,0),'copo',84,dens=2.0); extr(e,circ(.0099,72),[circ(.00700,72)],.004,.0136,.0004,'cilindro',seg=2,dens=2.8,bf=.0003,furo_p0=.008); m=miolo('reforcada',.00685,.0139,.016)
    h=Peca('macaneta',(0,0,HZ)); torno(h,[(.0098,.0095),(.0098,.0150),(.0104,.0156),(.0104,.0172),(.0098,.0178),(.0095,.0190)],(0,HZ),'macaneta',56,dens=1.3)
    C=canto([(0,-.0185,0),(0,-.0600,0),(-.1330,-.0600,0),(-.1330,-.0330,0)],[.0150,.0150],.0030,12); C,a,b=redonda(C,np.full(len(C),.0095),np.full(len(C),.0095),.0011,4); varre(h,C+[0,0,HZ],a,b,2.,'macaneta',36,dens=1.,mao=lambda P:smo(-.020,-.045,P[:,0])*smo(-.135,-.110,P[:,0])); return e,m,h
def multiponto():      # preta fosca, chapa lisa e comprida sem parafuso à vista, maçaneta em lâmina, miolo de níquel acetinado
    e=Peca('espelho'); W,H=.040,.262; cz=.020; extr(e,fino(ret(W,H,.0030,6,(0,cz)),.006),[circ(.0112,72)],0,.0100,.0008,'chapa',seg=4,bf=.0005,furo_tipo='chapa_vao'); HZ=.085
    torno(e,[(.0150,.0099),(.0150,.0112),(.0145,.0117),(.0102,.0117),(.0099,.0114),(.0097,.0085)],(0,0),'copo',84,dens=2.); torno(e,[(.0142,.0099),(.0142,.0114),(.0137,.0119),(.0108,.0119),(.0105,.0116),(.0105,.0098)],(0,HZ),'rosca',72,dens=1.5)
    extr(e,circ(.0098,72),[circ(.00715,72)],.004,.0104,.0004,'cilindro',seg=2,dens=2.8,bf=.0003,furo_p0=.005); m=miolo('multiponto',.0070,.0107,.016)
    h=Peca('macaneta',(0,0,HZ)); C=canto([(0,-.0100,0),(0,-.0560,0),(-.1360,-.0560,0)],[.0105],.0032,12); d=-C[:,1]; s=np.maximum(smo(.034,.052,d),smo(-.002,-.012,C[:,0])); a=.0092+(.0112-.0092)*s; b=.0092+(.0043-.0092)*s; ex=2.+4.5*s; C,a,b=redonda(C,a,b,.0010,4); ex=np.r_[ex,np.full(len(C)-len(ex),6.5)]; varre(h,C+[0,0,HZ],a,b,ex,'macaneta',44,dens=1.,mao=lambda P:smo(-.020,-.045,P[:,0])); return e,m,h
# ------------------------------------------------ mixa: tira de aço dobrada no cabo de fita. Zero = boca do rasgo
def linha_mixa(n=120): return curva([(0,.0085,.0016),(0,.0030,.0009),(0,-.0060,.0006),(.0006,-.0150,-.0008),(.0030,-.0260,-.0065),(.0075,-.0370,-.0190),(.0120,-.0470,-.0360),(.0165,-.0570,-.0550),(.0235,-.0720,-.0850),(.0320,-.0890,-.1190)],n)
def aco_mixa(pc,C,fim=False,ini=False):
    n=len(C); a=np.full(n,.00105); b=np.full(n,.00036); return varre(pc,C,a,b,5.,'mixa',16,lado=(0,0,1),dens=2.2)
def cabo_mixa(pc,C):
    C=np.r_[C[:-4],np.stack([np.interp(np.linspace(0,3,12),np.arange(4),C[-4:,k]) for k in range(3)],1)]
    s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))]; L=s[-1]; r=np.interp(s/L,[0,.03,.10,.5,.9,.955,.975,.99,1],[.0016,.0031,.0036,.0041,.0041,.0040,.0036,.0025,.00001]); r=r*(1+.035*(((s/.0085)%1)>.12)+.02*np.sin(s*900)); return varre(pc,C,r*1.12,r*.80,2.3,'fita',20,lado=(0,0,1),dens=1.,pontas=True)
def mixas():
    C=linha_mixa(120); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))]; L=s[-1]; ic=np.searchsorted(s,L*.56); iq=np.searchsorted(s,.0205); rg=np.random.default_rng(5); T=nz(np.gradient(C,axis=0))
    def ponta(pc,q,sinal,sem):      # face da quebra: grão claro, dente torto
        an=np.linspace(0,2*math.pi,17)[:-1]; t=T[q]*sinal; S=nz(A([0,0,1.])-t*t[2]); B=np.cross(t,S); P=[C[q]+t*.0002]; 
        for k,(rr) in enumerate((.5,1.)): P+=[C[q]+S*np.sign(math.cos(x))*abs(math.cos(x))**.4*.00104*rr+B*np.sign(math.sin(x))*abs(math.sin(x))**.4*.00035*rr+t*(rg.normal(0,.00016)+sinal*.00034*math.cos(x))*(1 if rr<1 else .6) for x in an]
        F=[(0,1+i,1+(i+1)%16) for i in range(16)]+[(1+i,17+i,17+(i+1)%16,1+(i+1)%16) for i in range(16)]; P=A(P); U=np.stack([(P-C[q])@S,(P-C[q])@B],1); pc.poe(P,np.tile(t,(33,1))+rg.normal(0,.28,(33,3)),U,F,'quebra',dens=6.)
    i=Peca('mixa_inteira'); D,a,b=C[::-1],0,0; n=len(C); a=np.full(n,.00105); b=np.full(n,.00036); a[-9:]*=np.linspace(1,.35,9)**.7; b[-9:]*=np.linspace(1,.6,9); a=np.r_[a[:-1],1e-6]; b=np.r_[b[:-1],1e-6]; varre(i,D,a,b,5.,'mixa',16,dens=2.2); cabo_mixa(i,C[ic:])
    c=Peca('mixa_partida_cabo'); D=C[iq:][::-1].copy(); k=smo(.050,.0205,s[iq:][::-1])[:,None]; D=D+k*A([-.0010,0,.0022]); m=len(D); varre(c,D,np.full(m,.00105),np.full(m,.00036),5.,'mixa',16,dens=2.2); C0=C.copy(); C[iq]=D[-1]; ponta(c,iq,-1,1); C[:]=C0; cabo_mixa(c,C[ic:])
    t=Peca('mixa_partida_toco',C[iq//2]); D=C[:iq+1][::-1]; m=len(D); a=np.full(m,.00105); b=np.full(m,.00036); a[-9:]*=np.linspace(1,.35,9)**.7; a[-1]=b[-1]=1e-6; varre(t,D,a,b,5.,'mixa',16,dens=2.2); ponta(t,iq,1,2); return i,c,t
# ------------------------------------------------ pedaço de porta: frente em grade com relevo de verdade, quina viva do lado da fechadura
def grade(x0,x1,marcas,larg,passo):      # linhas mais juntas onde há moldura
    P=[x0,x1]+[m+d*larg for m in marcas for d in np.linspace(-1.25,1.25,21)]; P=sorted(p for p in P if x0<=p<=x1); O=[P[0]]
    for a in P[1:]: 
        if a-O[-1]<2e-5: continue
        k=max(1,int(math.ceil((a-O[-1])/passo))); b=O[-1]; O+=[b+(a-b)*j/k for j in range(1,k+1)]
    return A(O)
def porta(nome):
    X0,X1,Z0,Z1=-.205,.060,-.180,.185; ESP=dict(comum=.035,reforcada=.045,multiponto=.070)[nome]; r=dict(comum=.0022,reforcada=.0012,multiponto=.0009)[nome]
    if nome=='comum':      # montante, travessa e duas almofadas com moldura
        def f(x,z): 
            og=lambda d:-.0095*smo(0,.0065,d)-.0025*smo(.0075,.0125,d)+.0022*np.exp(-((d-.0078)/.0018)**2)+.0050*smo(.030,.046,d)
            return og(np.minimum(-.088-x,z+.098))*(z>-.13)+og(np.minimum(-.088-x,-.160-z))*(z<=-.13)
        gx=grade(X0,X1-r,[-.096,-.127],.011,.012); gz=grade(Z0,Z1,[-.090,-.168,-.060],.011,.014)
    elif nome=='reforcada':      # madeira maciça lisa com dois frisos em V
        f=lambda x,z:-.0040*np.maximum(0,1-np.abs(z-.150)/.0042)-.0040*np.maximum(0,1-np.abs(z+.128)/.0042); gx=grade(X0,X1-r,[],.01,.030); gz=grade(Z0,Z1,[.150,-.128],.0035,.030)
    else:      # blindada: laca lisa, filete de aço embutido na vertical
        f=lambda x,z:-.0012*smo(.0046,.0040,np.abs(x+.118))+.0006*smo(.0036,.0030,np.abs(x+.118)); gx=grade(X0,X1-r,[-.118],.0045,.030); gz=grade(Z0,Z1,[],.01,.040)
    x,z=np.meshgrid(gx,gz); p=f(x,z); e=1e-5; N=np.stack([-(f(x+e,z)-f(x-e,z))/2/e,-np.ones_like(x),-(f(x,z+e)-f(x,z-e))/2/e],-1); n,m=x.shape; pc=Peca('porta'); idx=np.arange(n*m).reshape(n,m); Q=lambda I:[(I[i,k],I[i,k+1],I[i+1,k+1],I[i+1,k]) for i in range(I.shape[0]-1) for k in range(I.shape[1]-1)]
    # quina do lado da fechadura entra na mesma ilha da frente
    t=np.linspace(0,math.pi/2,6)[1:]; xs=np.r_[X1-r+r*np.sin(t),X1]; ps=np.r_[-r+r*np.cos(t),-ESP]; us=np.r_[X1-r+r*t,X1-r+r*math.pi/2+ESP-r]; nx=np.r_[np.sin(t),1.]; ny=np.r_[-np.cos(t),0.]; k=len(xs)
    P=np.concatenate([np.stack([x,-p,z],-1),np.stack([np.broadcast_to(xs,(n,k)),np.broadcast_to(-ps,(n,k)),np.broadcast_to(gz[:,None],(n,k))],-1)],1); NN=np.concatenate([nz(N),np.stack([np.broadcast_to(nx,(n,k)),np.broadcast_to(ny,(n,k)),np.zeros((n,k))],-1)],1); U=np.concatenate([np.stack([x,z],-1),np.stack([np.broadcast_to(us,(n,k)),np.broadcast_to(gz[:,None],(n,k))],-1)],1); I=np.arange(n*(m+k)).reshape(n,m+k)
    lap=(-f(x+.0012,z)-f(x-.0012,z)-f(x,z+.0012)-f(x,z-.0012)+4*p)/.0012; K=np.concatenate([np.clip(lap*1.2,0,1),np.broadcast_to(np.r_[np.sin(2*t)[:-1],0,0][:k],(n,k))],1); pc.poe(P.reshape(-1,3),NN.reshape(-1,3),U.reshape(-1,2),Q(I),'frente',quina=K.ravel(),fundo=np.concatenate([-p,np.zeros((n,k))],1).ravel())
    for a,b,nn in(((X0,Z0),(X1,Z0),(0,0,-1)),((X1,Z1),(X0,Z1),(0,0,1)),((X0,Z1),(X0,Z0),(-1,0,0))):      # cortes
        l=math.hypot(b[0]-a[0],b[1]-a[1]); w=gx if abs(nn[2]) else gz; w=np.r_[w,X1] if abs(nn[2]) else w; pp=f(w,np.full_like(w,Z0+1e-6 if nn[2]<0 else Z1)) if abs(nn[2]) else f(np.full_like(w,X0),w); q=len(w); V=[(v if abs(nn[2]) else X0,-pv,(Z0 if nn[2]<0 else Z1) if abs(nn[2]) else v) for v,pv in zip(w,pp)]+[(v if abs(nn[2]) else X0,ESP,(Z0 if nn[2]<0 else Z1) if abs(nn[2]) else v) for v in w]; pc.poe(V,np.tile(nn,(2*q,1)),[(v,pv) for v,pv in zip(w,pp)]+[(v,-ESP) for v in w],[(i,i+1,q+i+1,q+i) for i in range(q-1)],'corte',dens=.35)
    pc.poe([(X0,ESP,Z0),(X1,ESP,Z0),(X1,ESP,Z1),(X0,ESP,Z1)],np.tile([0,1,0],(4,1)),[(X0,Z0),(X1,Z0),(X1,Z1),(X0,Z1)],[(0,1,2,3)],'corte',dens=.16); return pc
if __name__=='__main__':
    for n in('comum','reforcada','multiponto'):
        L=globals()[n](); print(n,[(p.nome,p.tri()) for p in L],sum(p.tri() for p in L),'porta',porta(n).tri(),'px/mm',round(empacota([i for p in L for i in p.I],2048)/1000,2),round(empacota(porta(n).I,2048)/1000,2))
    print([(p.nome,p.tri()) for p in mixas()])
