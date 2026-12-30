"""O lado de fora, as pontas e o que vai embaixo do trem. Mesmo zero do carro.py."""
from carro import *
import carro as C
HO=1.925
_po=[(1.506,-.280),(1.514,-.05),(1.522,.30),(1.525,.80),(1.523,1.40),(1.516,1.80),(1.500,1.945),(1.455,2.085),(1.350,2.215),(1.170,2.315),(.900,2.385),(.550,2.430),(.250,2.448),(0.,2.452)]
PO=suave(_po,10); QS=np.r_[0,np.cumsum(np.linalg.norm(np.diff(PO,axis=0),axis=1))]; wz=lambda z:float(np.interp(z,PO[:75,1],QS[:75])); wy=lambda y:float(np.interp(-y,-PO[60:,0],QS[60:]))
def SO(s,h=None):
    def S(x,v): x,v=np.broadcast_arrays(np.asarray(x,float),np.asarray(v,float)); y=np.interp(v,QS,PO[:,0]); z=np.interp(v,QS,PO[:,1]); return np.stack([x,s*y,z],-1)
    return S
def corrida(o,s,x0,x1,v0,v1,mat,nerv,alt=.007,larg=.030,nx=5):
    """chapa com nervura corrida: perfil verdadeiro, esticado em x"""
    v=[v0]; h=[0.]
    for c in nerv: v+=[c-larg*.62,c-larg*.40,c-larg*.2,c+larg*.2,c+larg*.40,c+larg*.62]; h+=[0,alt*.35,alt,alt,alt*.35,0]
    v.append(v1); h.append(0.); vv=[]; hh=[]
    for a,b,p,q in zip(v[:-1],v[1:],h[:-1],h[1:]): n=max(1,int((b-a)/.07)); vv+=list(a+(b-a)*np.arange(n)/n); hh+=list(p+(q-p)*np.arange(n)/n)
    vv=np.array(vv+[v1]); hh=np.array(hh+[0.]); S=SO(s); x=np.linspace(x0,x1,nx); X,V=np.meshgrid(x,vv); P=S(X,V); t=norm(S(X,V+.004)-S(X,V-.004)); w=np.cross([1.,0,0],t)*s*-1; w=w*np.sign((w*np.stack([0*X,s*np.ones_like(X),.6*np.ones_like(X)],-1)).sum(-1,keepdims=True)); P=P+w*hh[:,None,None]; o.pele(P,mat,fora=w); [o.pele(np.array([P[:,j],P[:,j]-w[:,j]*.012]),mat,fora=np.broadcast_to(np.array([k,0,0.]),(2,len(vv),3))) for j,k in ((0,-1.),(-1,1.))]
def lado(o,s,x0,x1,porta=None,janelas=()):
    """um trecho de lataria entre portas"""
    l='e' if s>0 else 'd'; o.no='lataria_'+l; S=SO(s); ch=lambda g,m,**k:[o.chapa(S,q,m,sinal=-float(s),**{**dict(vao=.0008,dobra=.003,aba=.012,passo=.30,borda=.06),**k}) for q in o.partes(g)]; a,b=x0,x1
    corrida(o,s,a+.001,b-.001,wz(-.280),wz(.775),'lata',[wz(z) for z in (-.17,-.05,.07,.31,.43,.55,.67)]); ch(rx(a,b,wz(.775),wz(.835)),'faixa_ouro',vao=.0002,dobra=.001)
    J=[quina(rx(p-.006,q+.006,wz(.949),wz(1.806)),.080,6) for p,q in janelas]; ch(rx(a,b,wz(.835),wz(1.905)).difference(unary_union(J)) if J else rx(a,b,wz(.835),wz(1.905)),'faixa_grafite',vao=.0002,passo=.16,borda=.035,dobra=.004,aba=.02)
    for g in J: tunel(o,S,s,g.buffer(-.0005),0,'preto_fosco',ate=1.462); [o.chapa(S,q,'borracha',sinal=-float(s),fundo=.010,dobra=.006,aba=.012,passo=.2,borda=.03) for q in o.partes(g.buffer(-.001).difference(quina(g.buffer(-.024),.058,6)))]
    ch(rx(a,b,wz(1.905),wy(1.40)),'lata',passo=.07,vao=.0004)
def vao_porta(o,s,d):
    """lataria em volta da porta: batente fundo, calha, estribo, lâmpada"""
    l='e' if s>0 else 'd'; o.no='lataria_'+l; a,b=d-VAO/2-.03,d+VAO/2+.03; S=SO(s); corrida(o,s,a+.001,b-.001,wz(-.280),wz(-.075),'lata',[wz(-.17)]); o.chapa(S,rx(a,b,wz(HO+.012),wy(1.40)),'lata',vao=.0004,dobra=.003,aba=.012,passo=.07,borda=.06,sinal=-float(s))
    for k,x in ((1,a),(-1,b)):
        xi=d-k*VAO/2; z=np.linspace(-.075,HO+.012,12); y=np.interp(z,PO[:,1],PO[:,0]); L=np.array([np.stack([np.full(12,X),s*(y+e if e>-.5 else np.full(12,1.4605)),z],-1) for X,e in ((x,0),(xi-k*.004,0),(xi-k*.0012,-.0012),(xi,-.004),(xi,-1))]); o.pele(L,'lata',fora=np.broadcast_to(np.array([k*.6,s*1.,0]),L.shape)); o.varre(np.stack([np.full(6,xi+k*.004),np.full(6,s*1.466),np.linspace(-.01,HO,6)],-1),oval(.006,.006,8),'borracha')
    for z,sg in ((HO+.012,-1),(-.075,1)):
        y=float(np.interp(z,PO[:,1],PO[:,0])); P=np.array([[(x,s*q,z) for x in (a,b)] for q in (y,1.4605 if sg<0 else 1.36)]); o.pele(P,'lata',fora=np.broadcast_to(np.array([0,0,float(sg)]),P.shape))
    Q=Quadro((d,s*1.50,-.030),(0,0,1),cima=(0,s,0)); o.placa(Q,box(-VAO/2,-.030,VAO/2,.040),'aluminio',alto=0,lado=.045,dobra=.004,passo=.3,borda=.1); [o.placa(Q,ret(VAO-.06,.006,.001,0,k),'aluminio',alto=.0025,lado=.003,dobra=.001,passo=.4,borda=.3,nd=1) for k in (-.016,0,.016,.030)]
    q=Quadro((d+.80,s*float(np.interp(2.0,PO[:,1],PO[:,0])),1.985),(0,s,.35)); o.torno(q,[(.026,-.004),(.026,.006),(.023,.009),(.020,.009)],'plastico_preto',n=24); o.torno(q,[(.0205,.007),(.018,.017),(.010,.022),(1e-5,.0235)],'M_aceso_porta',n=20)
def calha(o,s,x0,x1): o.no='lataria_'+('e' if s>0 else 'd'); z=2.035; y=float(np.interp(z,PO[:,1],PO[:,0])); x=np.linspace(x0,x1,3); L=np.array([[(k,s*(y+a),z+b) for k in x] for a,b in ((-.004,-.012),(.018,-.010),(.026,-.002),(.026,.012),(.022,.013),(.020,.002),(.0,.0))]); o.pele(L,'lata',fora=np.broadcast_to(np.array([0,s*.9,-.2]),L.shape))
def telhado(o,x0,x1):
    o.no='telhado'; [corrida(o,s,x0+.0005,x1-.0005,wy(1.40),wy(.001),'lata_teto',[wy(y) for y in (1.02,.80,.58,.36,.14)],alt=.012,larg=.040,nx=4) for s in (1,-1)]
def modulo(o):
    """o trecho que se repete: x de 1,87 a 6,97"""
    for s in (1,-1): lado(o,s,3.23,6.97,janelas=[(3.36,5.02),(5.18,6.84)] if 0 else [(3.23+.13,3.23+1.79),(6.97-1.79,6.97-.13)]); vao_porta(o,s,2.55); calha(o,s,1.87,6.97)
    telhado(o,1.87,6.97)
def ponta(o):
    """x de 8,33 a 10,2: por dentro e por fora, com a parede da passagem"""
    C.LIM[:]=[8.33,10.2]; piso(o); teto(o)
    for s in (1,-1): parede(o,s); bancos(o,s,8.44,10.02,n=3); anteparo(o,s,8.375,1); lado(o,s,8.33,10.2,janelas=[(8.46,10.07)]); calha(o,s,8.33,10.2); tubo(o,[(8.43,s*.690,2.18),(8.43,s*.690,1.905),(10.19,s*.690,1.905)],.0165,raio=.10,na=8,cima=(0,1,0)); flange(o,Quadro((10.18,s*.690,1.905),(-1,0,0)),.0165); [alca(o,s,x,.690,1.905,.0165,'e' if s>0 else 'd',0) for x in (8.86,9.28,9.70)]
    for p in o.p:
        for q in ('parede','bancos','piso','teto','luz','lataria','alca','barras','anteparo'):
            if p['no'].startswith(q) and not p['no'].endswith('_pt'): p['no']+='_pt'; break
    for k in list(o.piv):
        if not k.endswith('_pt'): o.piv[k+'_pt']=o.piv.pop(k)
    telhado(o,8.33,10.2); [p.__setitem__('no','telhado_pt') for p in o.p if p['no']=='telhado']; VP=box(-.62,-.01,.62,1.985); vg=quina(box(-.62,-.3,.62,1.985),.10,6).intersection(box(-1,0,1,3)); o.no='testeira'
    pi=np.vstack([PF*[1,1],(PF*[-1,1])[::-1]]); PI_=Polygon(pi).buffer(-.001); pe=np.vstack([PO,(PO*[-1,1])[::-1]]); PE=Polygon(pe).buffer(-.001)
    Qi=Quadro((10.195,0,0),(-1,0,0)); Qe=Quadro((10.23,0,0),(1,0,0)); o.placa(Qi,PI_.difference(vg),'grp',alto=0,lado=.004,dobra=.0006,passo=.25,borda=.05); g=PE.difference(vg.union(box(-.62,-.02,.62,.5))); o.placa(Qe,g,'lata',alto=0,lado=.03,dobra=.006,passo=.3,borda=.06)
    a=passo_(shapely.geometry.polygon.orient(vg,1.).exterior,.05); k=a[:,1]>.002; a=np.roll(a,-int(np.argmax(~k)),0); a=a[a[:,1]>-.001]; o.varre(Qi(a[:,0],a[:,1],np.full(len(a),.004)),oval(.016,.012,10,3),'inox',cima=(-1,0,0),fecha=True)
    # a sanfona: dobras de borracha por dentro e por fora, até o meio do engate
    f=vg.buffer(.0); b=passo_(shapely.geometry.polygon.orient(quina(box(-.60,.012,.60,1.965),.10,6),1.).exterior,.06); d=norm(np.roll(b,-1,0)-np.roll(b,1,0)); de=np.stack([d[:,1],-d[:,0]],-1); o.no='sanfona'
    for sg,base in ((1,.045),(-1,.0)):
        L=[]; 
        for i,x in enumerate(np.linspace(10.20,10.62,29)): h=base+(.030 if i%4 in(1,2) else 0)*(1 if sg>0 else -1)*1.; h=h if sg>0 else .012-(.022 if i%4 in(1,2) else 0)*0-(.0 if i%4 in(1,2) else -.014); L.append(np.stack([np.full(len(b),x),b[:,0]+de[:,0]*h,b[:,1]+de[:,1]*h],-1))
        L=np.array(L); cc=L.mean(1,keepdims=True); o.pele(L,'sanfona',fecha=True,fora=(L-cc)*sg)
    r=np.stack([np.full(len(b),10.62),b[:,0]+de[:,0]*.03,b[:,1]+de[:,1]*.03],-1); o.varre(r,oval(.045,.012,12,4),'aluminio',cima=(1,0,0),fecha=True)
    Q=Quadro((10.40,0,.004),(0,0,1),cima=(0,1,0)); o.placa(Q,box(-.21,-.56,.22,.56),'aluminio',alto=.006,lado=.008,dobra=.002,passo=.2,borda=.08); [o.placa(Q,ret(.40,.010,.003,0,y),'aluminio',alto=.0085,lado=.003,dobra=.001,passo=.3,borda=.2,nd=1) for y in np.arange(-.52,.53,.052)]
    # armário e extintor na parede da ponta
    o.no='testeira'; q=Quadro((10.195,.985,1.05),(-1,0,0)); o.placa(q,ret(.52,1.50,.012,0,.05),'grp',alto=.012,lado=.012,dobra=.003,passo=.2,borda=.05); [o.torno(q.em(.215 if q.u[1]<0 else .215,z,.012),[(.013,0),(.013,.002),(.010,.004),(.004,.004),(1e-5,.002)],'inox',n=20) for z in (-.35,.45)]; arte(o,q,'proibido',.20,0,.48,c=.0128,mat='M_adesivo'); arte(o,q,'colado2',.14,-.10,.12,c=.0128,mat='M_adesivo',gira=.05)
    q=Quadro((10.195,-.985,.72),(-1,0,0)); o.torno(Quadro((10.10,-.985,.42),(0,0,1),cima=(0,1,0)),[(1e-5,0),(.060,.0),(.071,.008),(.074,.020),(.074,.40),(.068,.44),(.045,.475),(.022,.49),(.020,.52),(.024,.525),(.024,.55),(1e-5,.555)],'vermelho',n=36); [o.placa(Quadro((10.10,-.985,z),(0,0,1),cima=(0,1,0)),circ(.079,n=9).union(box(.0,-.03,.095,.03)).difference(circ(.0745,n=9)),'inox',alto=.012,lado=.024,dobra=.001,passo=.1,borda=.02) for z in (.52,.80)]; tubo(o,[(10.10,-.985,.955),(10.06,-.985,.975),(10.03,-.985,.90),(10.03,-.96,.60)],.009,'plastico_preto',raio=.04); o.placa(Quadro((10.07,-.985,.985),(0,0,1),cima=(0,1,0)),ret(.11,.022,.006),'preto_fosco',alto=.006,lado=.012,dobra=.002,passo=.05,borda=.01); arte(o,q,'extintor',.20,0,.62,c=.0006,mat='M_adesivo')
    arte(o,Quadro((10.195,0,2.085),(-1,0,0)),'gangway',.30,c=.0006,mat='M_adesivo')
    # por fora, na ponta: engate, mangueira, tomada, degrau
    o.no='engate'; Q=Quadro((10.23,0,-.50),(1,0,0)); o.placa(Q,ret(.62,.30,.03),'ferro',alto=.05,lado=.08,dobra=.01,passo=.2,borda=.06); o.torno(Q,[(.095,.05),(.095,.09),(.062,.10),(.062,.40),(.10,.41),(.105,.44),(.105,.470),(.02,.470),(1e-5,.470)],'ferro',n=28); [tubo(o,[(10.24,y,-.42),(10.42,y*1.05,-.47),(10.60,y*1.02,-.62),(10.72,y,-.60)],.019,'borracha',raio=.12,na=8,n=12) for y in (-.42,.42,-.30)]; [o.placa(Quadro((10.23,y,-.18),(1,0,0)),ret(.18,.14,.01),'ferro',alto=.06,lado=.06,dobra=.006,passo=.1,borda=.02) for y in (-.95,.95)]
def embaixo(o):
    """longarina, caixas de equipamento, cilindros de ar, aparelho de ar no teto"""
    o.no='chassi'; g=np.random.default_rng(4)
    for s in (1,-1): L=np.array([[(x,s*y,z) for x in np.linspace(-10.2,10.2,9)] for y,z in ((1.50,-.275),(1.47,-.285),(1.40,-.285),(1.40,-.40),(1.32,-.42),(1.24,-.42),(1.24,-.20))]); o.pele(L,'ferro',fora=np.broadcast_to(np.array([0,s*.6,-1.]),L.shape))
    P=np.array([[(x,y,-.21) for x in np.linspace(-10.2,10.2,13)] for y in (-1.26,-.4,.4,1.26)]); o.pele(P,'ferro',fora=np.broadcast_to(np.array([0,0,-1.]),P.shape))
    for x in np.arange(-9.9,10,.85): o.pele(np.array([[(x+a,y,z) for y in (-1.25,0,1.25)] for a,z in ((-.03,-.21),(-.03,-.34),(.03,-.34),(.03,-.21))]),'ferro',fora=np.array([[(a,0,b)]*3 for a,b in ((-1,0),(-1,-1),(1,-1),(1,0))],float))
    cx=[(-3.95,1.3,.62,.95),(-2.45,1.1,.50,.95),(-.95,1.5,.66,.95),(1.0,1.8,.60,.95),(2.75,1.2,.52,.95),(4.15,1.1,.62,.95)]
    for x,w,h,p in cx:
        for s in (1,-1):
            hh=h*g.uniform(.86,1.); z0=-.36; c=np.array([x,s*(1.36-p/2),z0-hh/2])
            for (a,b,q) in ((w,hh,Quadro(c+[0,s*p/2,0],(0,s,0))),(w,hh,Quadro(c-[0,s*p/2,0],(0,-s,0))),(p,hh,Quadro(c+[w/2,0,0],(1,0,0))),(p,hh,Quadro(c-[w/2,0,0],(-1,0,0))),(w,p,Quadro(c-[0,0,hh/2],(0,0,-1),cima=(0,1,0)))): o.placa(q,ret(a,b,.006),'ferro',alto=0,lado=.02,dobra=.008,passo=.4,borda=.12,nd=2)
            q=Quadro(c+[0,s*p/2,0],(0,s,0)); 
            if g.random()<.55: [o.placa(q,ret(w*.72,.016,.004,0,k),'ferro',alto=.010,lado=.010,dobra=.004,passo=.4,borda=.2,nd=2) for k in np.arange(-hh*.32,hh*.33,.045)]
            else: o.placa(q,ret(w*.84,hh*.80,.02),'ferro',alto=.010,lado=.010,dobra=.004,passo=.4,borda=.1); [o.placa(q,ret(.05,.022,.004,k*w*.36,hh*.33),'inox',alto=.022,lado=.012,dobra=.003,passo=.1,borda=.02) for k in (-1,1)]
            [o.placa(Quadro((x+k*w*.42,s*(1.36-p*.5),-.32),(k,0,0)),ret(p*.9,.10,.004),'ferro',alto=.004,lado=.008,dobra=.002,passo=.4,borda=.2,nd=1) for k in (-1,1)]
    for y in (-.28,.28): o.torno(Quadro((-.2,y,-.62),(1,0,0)),[(1e-5,-.72),(.10,-.71),(.155,-.66),(.165,-.60),(.165,.60),(.155,.66),(.10,.71),(1e-5,.72)],'ferro',n=28)
    for y,z in ((-1.19,-.33),(-1.15,-.37),(1.19,-.33),(1.13,-.345)): o.varre(np.array([(x,y,z+.006*math.sin(x*3)) for x in np.linspace(-10,10,25)]),oval(.016,.016,8),'borracha',cima=(0,0,1))
    o.no='ar_teto'
    for x in (-5.1,5.1):
        z0=2.44; pl=quina(box(-1.45,-.86,1.45,.86),.10); Q=Quadro((x,0,z0),(0,0,1),cima=(0,1,0)); fu=[circ(.27,k,0,10) for k in (-.62,.62)]; o.placa(Q,pl.difference(unary_union(fu)),'lata_teto',alto=.235,lado=.30,dobra=.035,passo=.3,borda=.05,nd=4)
        for c in fu: k=c.centroid.x; o.poco(Q,c,.14,'ferro','preto',alto=.233,borda=.05); [o.torno(Q.em(k,0,.236),[(r-.004,0),(r-.004,.006),(r+.004,.006),(r+.004,0)],'ferro',n=32) for r in (.07,.12,.17,.22,.268)]; [o.placa(Q.em(k,0,.236,gira=a),ret(.53,.010,.002),'ferro',alto=.004,lado=.006,dobra=.001,passo=.3,borda=.2,nd=1) for a in (0,PI/2)]; [o.placa(Q.em(k,0,.17,gira=a,inc=.5),ret(.40,.09,.02,.0,0),'ferro',alto=.002,lado=.004,dobra=.001,passo=.3,borda=.08,nd=1) for a in np.arange(4)*PI/4]
        for s in (1,-1): q=Quadro((x,s*.862,z0+.10),(0,s,0)); [o.placa(q,ret(2.3,.012,.003,0,k),'ferro',alto=.004,lado=.006,dobra=.002,passo=.6,borda=.4,nd=1) for k in np.arange(-.05,.09,.028)]
def truque(o):
    """um truque inteiro no zero do carro (pivô no centro dele): quadro em H, quatro rodas de 914 mm, bitola 1,60, mola, amortecedor, sapata"""
    zr=-1.335+.457; E=1.25; B=.80
    for x in (-E,E):
        o.no='rodeiro_%s'%('n' if x>0 else 's'); o.piv[o.no]=dict(pivo=[x,0,zr],eixo=[0,1.,0],de=0,ate=360,unidade='graus'); o.torno(Quadro((x,0,zr),(0,1,0)),[(1e-5,-1.13),(.075,-1.13),(.080,-1.0),(.095,-.90),(.095,-.70),(.082,-.62),(.082,.62),(.095,.70),(.095,.90),(.080,1.0),(.075,1.13),(1e-5,1.13)],'ferro',n=24)
        for s in (1,-1): q=Quadro((x,s*(B+.035),zr),(0,s,0)); o.torno(q,[(.095,-.07),(.13,-.06),(.20,-.030),(.36,-.045),(.405,-.062),(.484,-.066),(.4875,-.055),(.4855,-.036),(.470,-.028),(.4595,-.018),(.4575,.0),(.4545,.066),(.450,.070),(.405,.070),(.385,.050),(.30,.030),(.20,.038),(.135,.085),(.095,.09)],'roda',n=56)
    o.no='truque'
    for s in (1,-1):
        y=s*1.12; pf=suave([(-1.62,-.84),(-1.25,-.72),(-.85,-.70),(-.45,-.88),(0,-.92),(.45,-.88),(.85,-.70),(1.25,-.72),(1.62,-.84)],6); al=.085+.045*np.exp(-(pf[:,0]/.6)**2); k=np.array([[1,.6],[1,-.6],[.85,-.9],[-.85,-.9],[-1,-.6],[-1,.6],[-.85,.9],[.85,.9]]); P=np.array([[(x,y+a*.095,z+b*h) for a,b in k] for (x,z),h in zip(pf,al)]); o.pele(P,'ferro',fecha=True,fora=P-P.mean(1,keepdims=True)); [o.tampa(P[j],'ferro',(q,0,0)) for j,q in ((0,-1),(-1,1))]
        for x in (-E,E):
            q=Quadro((x,s*1.13,zr),(0,s,0)); o.torno(q,[(.17,-.08),(.17,.06),(.155,.085),(.12,.095),(.11,.105),(.045,.110),(1e-5,.110)],'ferro',n=28); [parafuso(o,q.em(.135*math.cos(a),.135*math.sin(a),.090),.014,'ferro') for a in np.arange(6)*TAU/6]
            for k in (-1,1): t=np.linspace(0,TAU*4,72); o.varre(np.stack([x+k*.215+.062*np.cos(t),y+.062*np.sin(t),-.955+.145*t/t[-1]],-1),oval(.0135,.0135,8),'ferro'); o.torno(Quadro((x+k*.215,y,-.975),(0,0,1),cima=(0,1,0)),[(.085,0),(.085,.018),(.03,.020)],'ferro',n=20)
            o.placa(Quadro((x+(-1 if x>0 else 1)*.475,s*.835,zr-.02),(-1 if x>0 else 1,0,0)),ret(.11,.26,.015),'ferro',alto=.05,lado=.07,dobra=.008,passo=.1,borda=.03); tubo(o,[(x+(-1 if x>0 else 1)*.49,s*.835,zr+.09),(x+(-1 if x>0 else 1)*.55,s*.835,-.60)],.022,'ferro',na=1)
        for z,r in ((-.76,.235),(-.68,.260),(-.60,.260),(-.52,.235)): o.torno(Quadro((0,s*.96,z),(0,0,1),cima=(0,1,0)),[(r-.05,-.036),(r-.012,-.034),(r,-.012),(r,.012),(r-.012,.034),(r-.05,.036)],'borracha',n=36)
        o.torno(Quadro((0,s*.96,-.47),(0,0,1),cima=(0,1,0)),[(.24,-.02),(.25,0),(.24,.02),(.18,.20)],'ferro',n=32); q=[(-.42,s*1.27,-.86),(-.20,s*1.27,-.43)]; tubo(o,q,.032,'ferro',na=1); tubo(o,[q[0],tuple(np.array(q[0])*.45+np.array(q[1])*.55)],.045,'ferro',na=1); tubo(o,[(.30,s*1.24,-.78),(.95,s*1.24,-.78)],.026,'ferro',na=1)
    P=np.array([[(a,y,b) for a,b in ((-.22,-.80),(-.25,-.86),(-.22,-1.0),(.22,-1.0),(.25,-.86),(.22,-.80))] for y in np.linspace(-1.05,1.05,5)]); o.pele(P,'ferro',fecha=True,fora=P-P.mean(1,keepdims=True)); [tubo(o,[(x,-.75,-.86),(x,.75,-.86)],.045,'ferro',na=1) for x in (-.62,.62)]
def adesivos_fora(o,x=5.10):
    o.no='viga_engate'; L=np.array([[(X,y,z) for y,z in ((-.24,-.20),(-.24,-.60),(-.20,-.64),(.20,-.64),(.24,-.60),(.24,-.20))] for X in (-10.24,-8.9,8.9,10.24)]); [o.pele(L[i:i+2],'M_preto',fecha=True,fora=L[i:i+2]-L[i:i+2].mean(1,keepdims=True)) for i in (0,2)]; [o.tampa(L[i],'M_preto',(k,0,0)) for i,k in ((1,1),(2,-1))]
    o.no='adesivos_fora'; f=lambda s,x,z:(lambda y:Quadro((x,s*(y+.0075),z),(0,s,0)))(float(np.interp(z,PO[:,1],PO[:,0]))); [arte(o,f(s,x-s*.9,.19),'num',.42,c=.0004,mat='M_adesivo') for s in (1,-1)]; [arte(o,Quadro((x,s*(1.5249),1.38),(0,s,0)),'linha9',.105,c=.0012,mat='M_adesivo') for s in (1,-1)]
if __name__=='__main__':
    for f in (modulo,ponta,embaixo,truque): o=Obra(); f(o); print(f.__name__,sum(len(p['F']) for p in o.p),sorted({p['no'] for p in o.p})[:30],{p['mat'] for p in o.p})
