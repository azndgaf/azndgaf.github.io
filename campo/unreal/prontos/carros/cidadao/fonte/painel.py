"""Painel do Cidadão: a chapa de cima, a capela em montanha, a torre do meio, difusores, porta-luvas. Tudo em peça separada, com fresta."""
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','comum'))
from forma import *
X0=.3695                                                   # meio do volante
# ---------- a superfície: x para os lados, v desce do vidro até o joelho
PF=suave([(-1.045,.957),(-.99,.968),(-.92,.9765),(-.85,.980),(-.79,.9775),(-.738,.969),(-.706,.954),(-.692,.936),(-.690,.915),(-.695,.892),(-.699,.862),(-.698,.835),(-.703,.800),(-.713,.755),(-.730,.700),(-.756,.645),(-.795,.600),(-.850,.572),(-.930,.560)],10)
PS=np.r_[0,np.cumsum(np.linalg.norm(np.diff(PF,axis=0),axis=1))]
vz=lambda z:float(np.interp(-z,-PF[60:,1],PS[60:]))        # v na altura z, da beirada para baixo
vy=lambda y:float(np.interp(y,PF[:60,0],PS[:60]))
def S(x,v):
    x=np.asarray(x,float); v=np.asarray(v,float); y=np.interp(v,PS,PF[:,0]); z=np.interp(v,PS,PF[:,1]); u=np.abs(x)/.735; la=np.interp(y,[-1.06,-1.0,-.93,-.86,-.78,-.7],[.612,.650,.694,.704,.716,.737])
    y=y-.040*u**2.6*ss(-1.03,-.8,y); z=z-.016*u**2.2*ss(-.95,-1.05,y)-.004*u**2; return np.stack([x/.735*la,y,z],-1)
def Sz(x,y):                                              # altura do pano de cima em (x,y)
    v=np.interp(y,PF[:60,0],PS[:60]); return S(x,v)[...,2]
T_=.735; V0,V1=.004,vz(.913)
rx=lambda x0,x1,v0,v1:box(min(x0,x1),min(v0,v1),max(x0,x1),max(v0,v1))
def difusor(o,Q,w,h,nl=5,nv=6,caid=0.,giro=0.,fundo=.055,aba=.006):
    """moldura, duas camadas de aleta de verdade, rodinha e pino"""
    r=min(h*.22,.009); g=ret(w,h,r); o.placa(Q,ret(w+.012,h+.012,r+.005).difference(g),'friso',alto=.0030,lado=.006,dobra=.0012,passo=.02,borda=.004)
    o.placa(Q,ret(w+.019,h+.019,r+.008).difference(ret(w+.0125,h+.0125,r+.005)),'capela',alto=.0012,lado=aba,dobra=.0008,passo=.02,borda=.005)
    o.poco(Q,g,fundo,'capela','preto',alto=.003,borda=.006,afunila=.004)
    for i in range(nv):                                     # aletas em pé, atrás
        a=(i-(nv-1)/2)*w/nv; q=Q.em(a,0,-.030,lado=giro); s=oval(.0008,.0105,8,3); n=2; b=np.linspace(-h/2+.0005,h/2-.0005,n); P=q(np.tile(s[:,0],(n,1)),np.repeat(b[:,None],8,1),np.tile(s[:,1],(n,1))); o.pele(P,'baixo',fecha=True,fora=P-q(0*b,b)[:,None])
    for i in range(nl):                                     # aletas deitadas, na frente, com queda própria
        b=(i-(nl-1)/2)*h/nl; q=Q.em(0,b,-.0085,inc=caid+(.06 if i==1 else 0)); s=oval(.0095,.00105,14,2.6); t=np.r_[0,.004,.996,1]*(w-.0022)-(w-.0022)/2; e=np.ones(len(t)); e[[0,-1]]=.6; P=q(np.repeat(t[:,None],14,1),np.tile(s[:,1],(len(t),1))*e[:,None],np.tile(s[:,0],(len(t),1))); o.pele(P,'baixo',fecha=True,fora=P-q(t,0*t)[:,None]); o.tampa(P[0],'baixo',-q.u); o.tampa(P[-1],'baixo',q.u)
    q=Q.em(0 if nl%2 else 0,0,-.0005,inc=caid); o.placa(q,ret(.011,.0095,.002),'cromo_fosco',alto=.0035,lado=.011,dobra=.0012,borda=.0015,passo=.004); [o.placa(q,ret(.008,.0007,.0003,0,b),'preto',alto=.0037,lado=.001,dobra=.0002,borda=.001,passo=.01) for b in (-.002,0,.002)]
def roda_dentada(o,Q,r,esp,mat='borracha',n=26):            # rodinha que abre o difusor: só o pedaço de fora aparece
    a=np.linspace(-.95,.95,n*2+1); rr=np.where(np.arange(len(a))%2,r,r-.0009); P=[Q(np.full(len(a),c),rr*np.sin(a),rr*np.cos(a)-r+.0030) for c in np.r_[-esp/2,-esp/2+.0004,esp/2-.0004,esp/2]]; o.pele(np.array(P),mat,fora=np.array(P)-Q(0,0,-r))
SIM={}                                                     # nome do símbolo -> casa no atlas 8x8 (preenchido em desenho.py)
def simbolo(o,Q,nome,tam,a=0.,b=0.,c=.00012,mat='M_simbolo'):
    import desenho; i=desenho.CASA[nome]; l,k=divmod(i,8); x=np.array([-1,1,1,-1])*tam/2; y=np.array([-1,-1,1,1])*tam/2; u=(k+.5+np.array([-1,1,1,-1])*.48)/8; v=1-(l+.5-np.array([-1,-1,1,1])*.48)/8; P=Q(a+x,b+y,np.full(4,c)); o.poe(P,[[0,1,2],[0,2,3]],mat,N=np.tile(Q.w,(4,1)),uv=np.stack([u,v],-1))
def botao(o,Q,g,sim=None,tam=.009,alto=.0032,mat='botao',fundo=.0025,conc=.0004,vao=.0006,dobra=.0008):
    """tecla de verdade: rebaixo preto em volta, topo côncavo, símbolo aceso"""
    c=np.array(g.centroid.coords[0]); q=Q.em(*c); g=affinity.translate(g,-c[0],-c[1]); x0,y0,x1,y1=g.bounds; R=max(x1-x0,y1-y0)/2; h=lambda a,b:-conc*(1-np.clip((a**2+b**2)/R**2,0,1)); o.placa(q,g.buffer(-vao),mat,alto=alto,lado=alto+.003,dobra=dobra,borda=.002,passo=.004,h=h)
    if sim: simbolo(o,q,sim,tam,c=alto-conc+.00025)
def knob(o,Q,r,alto,nome=None,pivo=None,dentes=36,anel='cromo_fosco'):
    """botão de girar: saia, serrilha, anel de metal, risco branco"""
    no=o.no
    if nome: o.no=nome; o.piv[nome]=dict(pivo=Q.o,eixo=Q.w,de=-135,ate=135,unidade='graus')
    n=dentes*4; a=np.arange(n)/n*TAU; se=np.clip(np.cos(a*dentes)*1.8,-1,1)*.00035; z=[0,.0006,.0012,alto*.62,alto*.64]; rr=[r+.0012,r+.0014,r+.0002,r-.0005,r-.0012]; P=np.array([Q((q+se*(1 if 1<i<4 else 0))*np.cos(a),(q+se*(1 if 1<i<4 else 0))*np.sin(a),np.full(n,h)) for i,(q,h) in enumerate(zip(rr,z))]); o.pele(P,'botao',fecha=True,fora=P-Q(0,0,alto/2))
    o.torno(Q,[(r-.0009,alto*.62),(r-.0007,alto*.70),(r-.0008,alto*.90),(r-.0013,alto*.97),(r-.0022,alto),(r-.0032,alto*.985),(r-.0036,alto*.95)],anel,n=56); o.torno(Q,[(r-.0034,alto*.955),(r-.0040,alto*.958),(r*.55,alto*.930),(r*.2,alto*.920),(1e-5,alto*.918)],'botao',n=48)
    q=Q.em(0,r*.62,alto*.945); o.placa(q,ret(.0011,r*.42,.0005),'risco',alto=.0004,lado=.001,dobra=.0002,borda=.002,passo=.01); o.no=no
def faz(o=None):
    o=o or Obra(); o.no='painel'
    # ----- pano de cima, com o corte da capela e da torre
    cap=rx(X0-.166,X0+.166,vy(-.800),V1+.02); tor=rx(-.116,.116,vy(-.775),2); topo=rx(-T_,T_,V0,V1)
    lab=lambda s:rx(s*.553,s*.690,vz(.914),vz(.838))         # vão dos difusores da ponta
    o.chapa(S,quina(topo.difference(cap).difference(tor),.004),'topo',dobra=.0022,aba=.012,passo=.024,borda=.010)
    # costura falsa no pano do carona e o risco do airbag
    f0,f1=V1+.0012,vz(.866)
    fr=[g for g in Obra.partes(rx(-T_,T_,f0,f1).difference(tor.buffer(.0)).difference(lab(1)).difference(lab(-1)).difference(rx(X0-.166,X0+.166,0,vz(.9165))))]
    [o.chapa(S,quina(g,.002),'friso',vao=.0004,dobra=.0014,aba=.008,passo=.03,borda=.010) for g in fr]
    o.chapa(S,rx(-T_+.004,T_-.004,V0,PS[-1]-.01).difference(tor).difference(cap).difference(lab(1).buffer(-.004)).difference(lab(-1).buffer(-.004)).difference(rx(-.612,-.158,vz(.812),vz(.662))),'M_preto',dobra=0,aba=.0001,fundo=.0065,passo=.04,borda=.03)
    # ----- pano de baixo em quatro peças
    b0,b1=f1+.0010,PS[-1]-.004; luv=quina(rx(-.606,-.164,vz(.808),vz(.668)),.012); baixo=rx(-T_,T_,b0,b1).difference(tor).difference(lab(1)).difference(lab(-1))
    cor=[rx(-T_,-.112,0,9).difference(luv),rx(.112,.165,0,9),rx(.165,.560,0,9),rx(.560,T_,0,9)]
    [o.chapa(S,quina(baixo.intersection(k),.004),'baixo',vao=.0005,dobra=.0016,aba=.010,passo=.024,borda=.009) for k in cor]
    # tampa do fusível, no pano do motorista
    # ----- porta-luvas: tampa que abre, forro por dentro e caixa de verdade
    xl=np.array([-.385]); hz=S(xl,np.array([vz(.668)]))[0]+[0,-.006,.002]; o.piv['porta_luvas']=dict(pivo=hz,eixo=[-1,0,0],de=0,ate=62,unidade='graus'); o.no='porta_luvas'
    pux=ret(.082,.026,.008,-.385,vz(.787)); o.chapa(S,luv.difference(pux),'baixo',vao=.0008,dobra=.0018,aba=.007,passo=.022,borda=.008); fo=luv.buffer(-.008); o.chapa(lambda a,b:S(a,b),fo,'baixo',dobra=.001,aba=.001,fundo=.0165,passo=.03,borda=.012,sinal=-1. if False else None)
    c=S(np.array([-.385]),np.array([vz(.787)]))[0]; nn=np.cross(S(np.array([-.384]),np.array([vz(.787)]))[0]-c,S(np.array([-.385]),np.array([vz(.787)+1e-3]))[0]-c); nn=norm(nn*np.sign(nn[1])); Q=Quadro(c,nn); g=ret(.082,.026,.008); o.poco(Q,g,.014,'capela','capela',alto=-.0012,afunila=.10); o.placa(Q,ret(.076,.0125,.004,0,.0052),'cromo_fosco',alto=-.0015,lado=.005,dobra=.0015,borda=.004,passo=.008); o.torno(Q.em(.057,0,.0002),[(.0072,-.002),(.0072,0),(.0066,.0007),(.0058,.0007),(.0054,.0002),(.0020,.0002),(1e-5,.0002)],'cromo_fosco',n=28); o.placa(Q.em(.057,0,.0004),ret(.0013,.0068,.0005),'preto',alto=.0001,lado=.001,dobra=.0001,borda=.002,passo=.01)
    a_=shapely.geometry.polygon.orient(fo,1.).exterior; k=passo_(a_,.014); p=S(k[:,0],k[:,1]); e=2e-4; n_=norm(np.cross(S(k[:,0]+e,k[:,1])-p,S(k[:,0],k[:,1]+e)-p)); n_*=np.sign(n_[:,1:2]); o.pele(np.array([p-n_*.004,p-n_*.0165]),'baixo',fecha=True,fora=np.array([p-p.mean(0)]*2)); o.tampa(p-n_*.0167,'baixo',-n_.mean(0))
    o.no='painel'; lp=luv.buffer(-.010); k=passo_(shapely.geometry.polygon.orient(lp,1.).exterior,.012); p=S(k[:,0],k[:,1]); cz=p.mean(0); L=[]
    for t in (0,.05,.4,1.): q=p.copy(); q[:,1]=q[:,1]*(1-t)+(-.985+.10*ss(.80,.66,p[:,2]))*t if t else q[:,1]; q[:,1]-=.006*(1-t); q[:,0]=cz[0]+(q[:,0]-cz[0])*(1-.05*t); q[:,2]=cz[2]+(q[:,2]-cz[2])*(1-.10*t)+.018*t; L.append(q)
    L=np.array(L); o.pele(L,'baixo',fecha=True,fora=np.broadcast_to(cz,L.shape)-L); o.tampa(L[-1],'baixo',(0,1,0))
    # ----- capela em montanha
    Q=Quadro((X0,-.756,.973),(0,.697,.150)); O=quina(Polygon([(-.172,-.058),(.172,-.058),(.172,.006),(.118,.058),(.032,.079),(-.032,.079),(-.118,.058),(-.172,.006)]),.016,8); O=shapely.geometry.polygon.orient(O,1.); k=passo_(O.exterior,.0105); cc=lambda b:.064+.40*(b+.058); n=len(k); d=norm(np.roll(k,-1,0)-np.roll(k,1,0)); de=np.stack([d[:,1],-d[:,0]],-1)
    P=[]; R=[]
    for t in np.linspace(0,1,7): esc=.915+.085*t; P.append(Q(k[:,0]*esc,k[:,1]*esc+.001*(1-t),.004+(cc(k[:,1])-.004)*t)); R.append(np.zeros((n,3)))
    r=.0042
    for a in np.linspace(0,PI/2,5)[1:]: P.append(Q(k[:,0]+de[:,0]*r*(1-math.cos(a)),k[:,1]+de[:,1]*r*(1-math.cos(a)),cc(k[:,1])+r*math.sin(a))); R.append(np.zeros((n,3)))
    lip=k+de*r
    for a in np.linspace(0,PI/2,5)[1:]: P.append(Q(lip[:,0]+de[:,0]*r*math.sin(a),lip[:,1]+de[:,1]*r*math.sin(a),cc(k[:,1])+r*math.cos(a))); R.append(np.repeat((de[:,:1]*Q.u+de[:,1:]*Q.v),1,0))
    B=P[-1].copy(); zr=Sz(B[:,0],np.full(n,-.72))
    for t in np.linspace(0,1,16)[1:]:
        y=B[:,1]-t*(B[:,1]+.930); x=X0+(B[:,0]-X0)*(1-.10*t); hh=np.maximum(B[:,2]-zr,-.03); z=Sz(x,np.minimum(y,-.715))-.0045*ss(.75,1,t)+hh*(1-ss(0.02,1,t))**1.1; alto_=k[:,1]>-.045; z=np.where(alto_,z,np.minimum(z,B[:,2]-.02*t)); P.append(np.stack([x,y,z],-1)); R.append(np.tile([0,0,1.],(n,1)))
    P=np.array(P); o.pele(P,'topo',fecha=True,fora=np.array(R))
    # fundo da capela, com os furos dos relógios
    esc=.915; mk=Polygon(np.stack([k[:,0]*esc,k[:,1]*esc+.001],-1)); D=.079; rd=.0475; tft=ret(.050,.062,.004,0,.002); o.placa(Q,mk.buffer(.002).difference(circ(rd,-D,.0,24)).difference(circ(rd,D,.0,24)).difference(tft),'capela',alto=.0045,lado=.006,dobra=.0008,passo=.02,borda=.004)
    for s,nome in ((-1,'vel'),(1,'rpm')):
        q=Q.em(s*D,0,0); o.torno(q,[(rd+.0022,.0040),(rd+.0021,.0066),(rd+.0012,.0076),(rd-.0002,.0076),(rd-.0014,.0066),(rd-.0036,.0010),(rd-.0040,.0002)],'cromo_fosco',n=72); a=np.linspace(0,TAU,65)[:-1]; V=np.vstack([[0,0],np.stack([np.cos(a),np.sin(a)],-1)*(rd-.003)]); uv=np.stack([(.25 if s<0 else .75)+V[:,0]/(rd-.003)*.245,.5+V[:,1]/(rd-.003)*.49],-1); F=[[0,i+1,(i+1)%64+1] for i in range(64)]; o.poe(q(V[:,0],V[:,1],np.full(65,.0004)),F,'M_mostrador',N=np.tile(q.w,(65,1)),uv=uv)
        ponteiro(o,q.em(0,0,.0012),'ponteiro_'+nome,.0365,.0062,-135 if False else 0,270); 
        for sg in ((-1,) if s<0 else (1,)):                    # combustível e temperatura, embaixo de cada relógio
            qq=q.em(0,-.0255,.0008); ponteiro(o,qq,'ponteiro_'+('comb' if s<0 else 'temp'),.0125,.0028,0,100,fino=.55)
    x=np.array([-1,1,1,-1])*.0245; y=np.array([-1,-1,1,1])*.0305+.002; o.poe(Q(x,y,np.full(4,.0012)),[[0,1,2],[0,2,3]],'M_tela',N=np.tile(Q.w,(4,1)),uv=[(0,.0),(.4375,0),(.4375,.40),(0,.40)])
    o.no='vidro_painel'; gv=mk.buffer(-.001); f=lambda a,b:Q(a,b,.020+.34*(b+.055)-.10*a*a); o.chapa(f,gv,'M_vidro_painel',dobra=.0003,aba=.001,passo=.03,borda=.012,sinal=1.); o.no='painel'
    # hastes de zerar
    [o.torno(Q.em(a,-.040,.0045),[(.0036,-.001),(.0036,.0085),(.0031,.0096),(.0020,.0099),(1e-5,.0098)],'botao',n=18) for a in (-.022+.0,)]
    # ----- torre do meio
    W=Quadro((0,-.682,.900),(0,.970,.242)); torre(o,W)
    # ----- difusores das pontas
    for s in (1,-1):
        c=S(np.array([s*.622]),np.array([vz(.876)]))[0]; q=Quadro(c+[0,.0035,0],(-s*.30,.95,.10)); difusor(o,q,.104,.056,caid=-.10 if s>0 else .16,giro=.25*s,aba=.034); roda_dentada(o,q.em(-s*.0605,0,.0012),.013,.0055)
    # ----- lado esquerdo do motorista: farol, espelhos, tampa cega
    c=S(np.array([.622]),np.array([vz(.790)]))[0]; q=Quadro(c+[0,.0008,0],(-.24,.95,-.05)); g=ret(.104,.064,.008); o.placa(q,g,'capela',alto=.0022,lado=.006,dobra=.0012,passo=.02,borda=.004)
    knob(o,q.em(.024,.0,.0022),.0165,.0150,'botao_farol'); [simbolo(o,q,k_,.0085,.024+.0240*math.sin(a),.0235*math.cos(a),.0025) for k_,a in (('farol',.0),('lanterna',-.80),('desliga',-1.60))]
    for i,(sim,b) in enumerate((('espelho',.016),('esc',-.0005),(None,-.017))): botao(o,q.em(0,0,.0022),ret(.030,.0145,.002,-.026,b),sim,.0095,alto=.0022 if sim else .0008,mat='botao' if sim else 'baixo')
    # partida
    c=S(np.array([.198]),np.array([vz(.826)]))[0]; q=Quadro(c+[0,.001,0],(.10,.97,.05)); o.torno(q,[(.0215,-.004),(.0215,.0014),(.0206,.0024),(.0190,.0026),(.0180,.0018),(.0176,-.002)],'cromo_fosco',n=56); o.torno(q,[(.0170,-.002),(.0170,.0016),(.0163,.0026),(.0150,.0028),(.006,.0022),(1e-5,.0021)],'botao',n=48); simbolo(o,q,'partida',.024,c=.0031)
    return o
def ponteiro(o,q,nome,comp,cubo,de,ate,fino=1.):
    """agulha em cunha, com o eixo no zero: parada no começo da escala (225 graus nos grandes, 140 nos pequenos)"""
    no=o.no; o.no=nome; a0=math.radians(225 if ate>200 else 140); o.piv[nome]=dict(pivo=q.o,eixo=-q.w,de=0,ate=ate,unidade='graus'); d=np.array([math.cos(a0),math.sin(a0)]); t=np.array([-d[1],d[0]]); w0,w1=.00135*fino,.00035
    p=np.array([-comp*.12,0,comp*.55,comp*.98,comp]); w=np.array([w0*1.15,w0,(w0+w1)/2,w1,w1*.4]); L=[]
    for x,e in zip(p,w): c=d*x; L.append([q(*(c+t*s*e),z) for s,z in ((-1,.0022),(-.55,.0031),(.55,.0031),(1,.0022),(.5,.0016),(-.5,.0016))])
    L=np.array(L); m=L.mean(1,keepdims=True); o.pele(L,'M_aceso_ponteiro',fecha=True,fora=L-m); o.tampa(L[0],'M_aceso_ponteiro',-(d[0]*q.u+d[1]*q.v)); o.tampa(L[-1],'M_aceso_ponteiro',d[0]*q.u+d[1]*q.v)
    o.torno(q,[(cubo,.0010),(cubo,.0040),(cubo*.92,.0050),(cubo*.75,.0054),(cubo*.3,.0050),(1e-5,.0049)],'botao',n=32); o.no=no
def torre(o,W):
    w1,w2=.136,.120; T1,T2=.110,-.262; pl=quina(Polygon([(-w1,T1),(-w2-.006,-.075),(-w2,T2),(w2,T2),(w2+.006,-.075),(w1,T1)]),.012,6); vt=.086; vh=.044; vb=-.049; va=.0615
    clima=quina(ret(.226,.056,.007,0,-.1115),.003); nicho=ret(.190,.074,.012,0,-.2125); furo=unary_union([ret(vt,vh,.006,s*va,vb) for s in (-1,1)]+[nicho]); o.placa(W,pl.difference(furo),'capela',alto=0,lado=.125,dobra=.0045,passo=.02,borda=.006,nd=5)
    # filete em volta
    a=passo_(shapely.geometry.polygon.orient(pl.buffer(-.0075),1.).exterior,.007); o.varre(W(a[:,0],a[:,1],np.full(len(a),.0002)),oval(.0011,.0009,8),'friso',cima=W.w,fecha=True,tampas=False)
    # tela de 7 polegadas: vidro preto, a imagem um dedo para dentro
    t=ret(.184,.099,.007,0,.0510); o.placa(W,t,'piano',alto=.0040,lado=.005,dobra=.0014,passo=.03,borda=.006); x=np.array([-1,1,1,-1])*.0775; y=np.array([-1,-1,1,1])*.0436+.0530; o.poe(W(x,y,np.full(4,.00425)),[[0,1,2],[0,2,3]],'M_tela',N=np.tile(W.w,(4,1)),uv=[(0,.4375),(1,.4375),(1,1),(0,1)])
    # fileira do rádio
    knob(o,W.em(-.103,-.0125,.0002),.0085,.0110,'botao_volume',dentes=24); [botao(o,W,ret(.0265,.0105,.0018,-.070+i*.0302,-.0125),k,.0085,alto=.0020,vao=.0004,conc=.0002) for i,k in enumerate(('casa','volta','avanca','fone','menu'))]; botao(o,W,ret(.0265,.0105,.0018,.0815,-.0125),'fonte',.0085,alto=.0020,vao=.0004,conc=.0002); o.placa(W,ret(.0105,.0105,.0016,.1065,-.0125),'M_led',alto=.0006,lado=.001,dobra=.0003,borda=.003,passo=.01) if False else None
    # difusores do meio, um caído e outro virado para o dono; alerta no meio
    for s in (-1,1): difusor(o,W.em(s*va,vb,0),vt,vh,nl=4,nv=5,caid=.22 if s>0 else -.05,giro=-.35 if s<0 else .1)
    al=ret(.0250,.036,.004,0,vb); botao(o,W,al,None,alto=.0034,mat='vermelho',conc=.0008,vao=.0005); simbolo(o,W.em(0,vb,0),'alerta',.019,c=.0030)
    # clima: três botões
    o.placa(W,clima,'piano',alto=.0010,lado=.003,dobra=.0008,passo=.03,borda=.006)
    for i,(a,nm) in enumerate(((-.0745,'temp'),(0,'vento'),(.0745,'modo'))):
        q=W.em(a,-.1105,.0010); knob(o,q,.0185,.0170,'botao_'+nm); [simbolo(o,q,k,.0072,.0238*math.sin(math.radians(g)),.0238*math.cos(math.radians(g)),.0003) for k,g in {'temp':(('frio',-125),('ponto',-85),('ponto',-42),('ponto',0),('ponto',42),('ponto',85),('quente',125)),'vento':(('zero',-125),('ponto',-70),('ponto',-25),('ponto',25),('ponto',70),('ventoinha',125)),'modo':(('rosto',-110),('rosto_pe',-55),('pe',0),('pe_vidro',55),('desembaca',110))}[nm]]
    [botao(o,W.em(0,0,.0006),ret(.0310,.0125,.0018,-.0885+i*.0354,-.1555),k,.0098,alto=.0024,vao=.0004,conc=.0003) for i,k in enumerate(('ac','recircula','tras','banco_e','banco_d','trava'))]
    # nicho: borracha com estrias, duas tomadas USB e a de 12 V
    o.placa(W,ret(.198,.082,.015,0,-.2125).difference(nicho.buffer(.0005)),'friso',alto=.0016,lado=.003,dobra=.0008,passo=.03,borda=.006); o.poco(W,nicho,.105,'baixo','baixo',alto=.001,afunila=.05,borda=.008,n=5)
    q=Quadro(W(0,-.2480,-.050),W.v); q=Quadro(W(0,-.2468,-.052),W.v,cima=-W.w); o.placa(q,ret(.176,.086,.010),'borracha',alto=.0010,lado=.002,dobra=.0008,passo=.03,borda=.008); [o.placa(q,ret(.0022,.076,.001,a,0),'borracha',alto=.0018,lado=.001,dobra=.0005,passo=.03,borda=.012,nd=2) for a in np.linspace(-.078,.078,20)]
    q=W.em(0,-.200,-.103)
    for a in (-.030,0): o.placa(q,ret(.0165,.0095,.0015,a,0).difference(ret(.0125,.0052,.0006,a,0)),'capela',alto=.0022,lado=.003,dobra=.0006,passo=.02,borda=.002); o.poco(q.em(a,0),ret(.0125,.0052,.0006),.009,'cromo_fosco','preto',alto=.0018,borda=.003); o.placa(q.em(a,.0008,-.004),ret(.0105,.0016,.0002),'risco',alto=0,lado=.004,dobra=.0002,passo=.02,borda=.003); simbolo(o,q,'usb',.007,a,.0098,.0003)
    q2=q.em(.045,0,0); o.torno(q2,[(.0142,-.001),(.0142,.0022),(.0132,.0032),(.0116,.0032),(.0108,.0022),(.0106,-.014),(1e-5,-.014)],'capela',n=40); o.torno(q2.em(0,0,-.012),[(.0030,0),(.0030,.003),(.0022,.0038),(1e-5,.0038)],'cromo_fosco',n=16)
