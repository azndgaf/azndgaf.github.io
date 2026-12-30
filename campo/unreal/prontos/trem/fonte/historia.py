"""A história do pedaço: o Júnior levava o bolo de 70 anos da vó Cida, dormiu e desceu correndo. Ficou a caixa no banco amarelo, com o bilhete da mãe; o guarda-chuva; o jornal de quem sentou na frente; o miúdo do dia no chão."""
from carro import *
def caixa_de_lado(o,Q,w,h,nome,u=(0,1),c=0.):
    u0,v0,u1,v1,_=A.casa(nome); a=np.array([-1,1,1,-1])*w/2; b=np.array([0,0,1,1])*h; o.poe(Q(a,b,np.full(4,c)),[[0,1,2],[0,2,3]],'M_arte',N=np.tile(Q.w,(4,1)),uv=np.stack([u0+(u1-u0)*np.array([u[0],u[1],u[1],u[0]]),v0+(v1-v0)*np.array([0,0,1,1.])],-1))
def poe_tudo(o):
    o.no='bolo'; B=Quadro((4.17,1.075,.4335),(0,-.14,1),cima=(-.12,1,0)); w,h=.27,.125; o.piv['bolo']=dict(pivo=B.o,eixo=[0,0,1.],de=0,ate=0,unidade='objeto solto')
    for k in range(4): a=k*PI/2; q=Quadro(B(math.sin(a)*w/2,-math.cos(a)*w/2,0),B.u*math.sin(a)-B.v*math.cos(a),cima=B.w); caixa_de_lado(o,q,w,h,'caixa_lado')
    o.placa(B,ret(w+.006,w+.006,.004),'papelao',alto=h+.003,lado=.028,dobra=.0012,passo=.04,borda=.02,h=lambda a,b:-.005*(1-(a/.138)**2)*(1-(b/.138)**2))
    u0,v0,u1,v1,_=A.casa('fita')                            # fita em cruz, com laço
    for ax in (0,1):
        t=np.linspace(-1,1,13); p=np.vstack([[(-w/2-.0042,z) for z in (.0,.05,.10)],np.stack([t*(w/2+.0040),h+.0042-.005*(1-t**2)],-1),[(w/2+.0042,z) for z in (.10,.05,.0)]]); L=np.array([[B(*( (a,s*.009) if ax==0 else (s*.009,a)),z+(.0005 if ax else 0)) for s in (-1,1)] for a,z in p]); uv=np.stack([np.broadcast_to((u0+(u1-u0)*np.linspace(0,.35,len(p)))[:,None],(len(p),2)),np.broadcast_to(np.array([v0,v1])[None],(len(p),2))],-1); o.pele(L,'M_arte',fora=L-B(0,0,.04),uv=uv)
    for k,(a0,r) in enumerate(((.35,.052),(PI+.2,.048),(1.1,.030),(PI+1.2,.028))):
        t=np.linspace(0,TAU if k<2 else 1.6,19); d=np.array([math.cos(a0),math.sin(a0)]); n=np.array([-d[1],d[0]])
        c=np.stack([r*(1-np.cos(t))/1.0 if k<2 else t*r*1.4,0*t,(.004+.030*np.maximum(np.sin(t),0)**.8+.004*(1-np.cos(t))*(t<PI)) if k<2 else .010*np.sin(t*2.0)+.001],-1); L=np.array([[B(*(d*x+n*s*(.0085 if k<2 else .009)),h+z) for s in (-1,1)] for x,_,z in c]); uv=np.stack([np.broadcast_to((u0+(u1-u0)*np.linspace(.4,.6,len(t)))[:,None],(len(t),2)),np.broadcast_to(np.array([v0,v1])[None],(len(t),2))],-1)
        for f in (1,-1): j=np.gradient(L.mean(1),axis=0); m=norm(np.cross(j,L[:,1]-L[:,0]))*f; o.pele(L+m[:,None]*.0002,'M_arte',fora=np.broadcast_to(m[:,None],L.shape),uv=uv)
    q=B.em(.045,-.078,h+.0032); arte(o,q,'recado',.115,c=.0008,curva=lambda X,Y:.012*np.maximum(.15-X-Y*.4,0)**1.6,gira=-.22)
    # guarda-chuva dobrado, caído embaixo do banco da frente
    o.no='guarda_chuva'; p0=np.array([5.62,-.99,.034]); d=norm([1.,.20,-.012]); Q=Quadro(p0,d,cima=(0,0,1)); n=48; a=np.arange(n)/n*TAU; L=[]
    for z in np.linspace(0,.52,20): t=z/.52; r=.030*(1-.62*t**1.6)*ss(-.03,.05,t); f=r*(1+.13*np.cos(a*8+t*5)+.05*np.sin(a*3+t*9)); L.append(Q(f*np.cos(a),f*np.sin(a),np.full(n,z)))
    L=np.array(L); o.pele(L,'tecido_guarda',fecha=True,fora=L-L.mean(1,keepdims=True)); o.tampa(L[0],'tecido_guarda',-d); o.torno(Q,[(.010,.515),(.009,.535),(.004,.54),(.0032,.585),(1e-5,.587)],'inox',n=14); o.torno(Q.em(0,0,.21),[(.0265,-.012),(.0278,-.010),(.0278,.010),(.0265,.012)],'cinta',n=24); tubo(o,[p0+d*.01,p0-d*.10,p0-d*.115+Q.u*.0,p0-d*.165+Q.u*.005,p0-d*.165+Q.u*.055,p0-d*.115+Q.u*.055],.0085,'plastico_preto',raio=.030,na=7,cima=(0,0,1))
    # jornal aberto no banco da frente, dobrado no meio
    o.no='jornal'; q=Quadro((4.62,-1.085,.4365),(0,.10,1),cima=(.25,-1,0)); arte(o,q,'jornal',.35,c=.002,curva=lambda X,Y:.016*np.abs(X)**1.5+.010*np.maximum(Y-.2,0)); q2=q.em(.0,.0,0); arte(o,q2,'jornal',.352,c=.0010,gira=.05)
    # chão
    o.no='chao_miudo'; f=lambda x,y,g=0:Quadro((x,y,0),(0,0,1),cima=(math.sin(g),math.cos(g),0)); arte(o,f(3.62,.52,.7),'bilhete',.066,c=.0006,curva=lambda X,Y:.006*np.maximum(X,0)**1.5); arte(o,f(5.18,-.63,2.2),'papel_bala',.050,c=.0008,curva=lambda X,Y:.010*np.abs(np.sin(X*7+Y*3))); arte(o,f(2.1,-.72,4.1),'papel_bala',.047,c=.0008,curva=lambda X,Y:.012*np.abs(np.cos(X*6-Y*4)))
    [arte(o,f(x,y,g),n_,w,c=.0004,mat='M_adesivo') for x,y,g,n_,w in ((5.75,.42,.4,'chiclete',.075),(2.25,.35,2.4,'chiclete',.060),(2.75,.62,3.3,'passo',.155),(3.05,.16,3.05,'passo',.150),(3.72,-.18,1.75,'passo',.150))]
    o.no='rabiscos'; [arte(o,noparede(s,x,z,.0007),n_,w,mat='M_adesivo',gira=g) for s,x,z,n_,w,g in ((1,5.10,.66 if 0 else 1.40,'caneta1',.155,1.52),(-1,3.40,.915,'caneta2',.17,.0),(-1,5.10,1.42,'colado1',.115,.12),(1,6.98 if 0 else 5.10,1.10,'colado2',.12,-.06),(-1,5.10,1.16,'rasgado',.13,.3))]
    # garrafa de água pela metade, deitada no pé do anteparo
    o.no='garrafa'; q=Quadro((3.44,-.80,.0325),(.35,1.,0),cima=(0,0,1)); pf=[(1e-5,.004),(.018,.002),(.029,.004),(.0318,.012),(.0318,.045),(.0300,.050),(.0318,.055),(.0318,.080),(.0300,.085),(.0318,.090),(.0318,.125),(.028,.150),(.017,.172),(.0135,.180),(.0135,.188)]; o.torno(q,pf,'M_pet',n=36); o.torno(q,[(.0155,.186),(.0158,.188),(.0158,.201),(.0148,.203),(1e-5,.203)],'azul_tampa',n=32)
