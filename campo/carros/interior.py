# Interior: painel, volante, bancos, forros, console, cintos. Esculpido por função, com medidas de carro compacto.
import numpy as np
from casca import *
from pecas import *
def rot(p,o,a):                      # gira em torno do eixo y (inclina para trás)
    q=p-np.array(o); c,s=np.cos(a),np.sin(a); return np.stack([q[...,0]*c-q[...,2]*s,q[...,1],q[...,0]*s+q[...,2]*c],-1)
def banco(M,x,y,z,passo,peca,tras=False,larg=.255,apoio=True,baixa=0.):
    """x: quadril, z: assoalho. Assento + encosto com abas + encosto de cabeça + costuras em calha"""
    M.peca=peca; ja=y if not tras else 0
    def f(p):
        s=rot(p,(x+.18,y,z+.235),.21); u,v,w=s[:,0],s[:,1],s[:,2]
        as_=caixa(s,(0,0,0),(.255,larg,.070),.055); aba=.030*degrau((np.abs(v)-larg*.55)/(larg*.35)); as_=as_-aba*degrau((w+.02)/.05)+.006*np.exp(-((np.abs(v)-larg*.60)/.007)**2)*degrau((w+.02)/.04)+.005*np.exp(-((u-.02)/.007)**2)*(np.abs(v)<larg*.6)*degrau((w+.02)/.04)
        e=rot(p,(x-.075,y,z+.27),-.36); u2,v2,w2=e[:,0],e[:,1],e[:,2]; lg=larg-.035*degrau((w2-.30)/.30)
        q=np.stack([u2,v2*larg/lg,w2],-1); en=caixa(q,(0,0,.30-baixa/2),(.062,larg-.01,.325-baixa/2),.055)*.96; aba2=.034*degrau((np.abs(v2)-lg*.52)/(lg*.36))*degrau((w2-.02)/.1)*degrau((.60-baixa-w2)/.12); en=en-aba2*degrau((u2+.045)/.045)+.006*np.exp(-((np.abs(v2)-lg*.58)/.007)**2)*degrau((u2+.01)/.03)+.005*np.exp(-((w2-.42+baixa*.6)/.007)**2)*(np.abs(v2)<lg*.58)*degrau((u2+.01)/.03)+.004*np.exp(-((w2-.22)/.007)**2)*(np.abs(v2)<lg*.58)*degrau((u2+.01)/.03)
        c=caixa(e,(.012,0,.735 if not tras else .665),(.042,.125,.075),.040); return np.minimum(suave_min(as_,en,.02),c) if apoio else suave_min(as_,en,.02)
    lo=(x-.45,y-larg-.07,z+.10); hi=(x+.50,y+larg+.07,z+1.10)
    def mt(c):
        e=rot(c,(x-.075,y,z+.27),-.36); s=rot(c,(x+.18,y,z+.235),.21); A=np.maximum.reduce([np.abs(e[:,1])-larg*.56,-e[:,0],.04-e[:,2],e[:,2]-.60+baixa]); B_=np.maximum.reduce([np.abs(s[:,1])-larg*.58,.02-s[:,2],-.2-s[:,0]]); return np.minimum(A,B_)
    esculpe(M,f,lo,hi,passo,'tecido',uv=lambda v:v[:,[1,2]]*4,mats=(mt,'tecido2','tecido'))
    for sg in ((-1,1) if apoio else ()): e=np.array([[.0,sg*.055,.60-(.07 if tras else 0)],[.006,sg*.055,.70-(.07 if tras else 0)]]); a=-.36; c,s=np.cos(-a),np.sin(-a); P=np.stack([e[:,0]*c-e[:,2]*s,e[:,1],e[:,0]*s+e[:,2]*c],-1)+np.array([x-.075,y,z+.27]); varre(M,np.array([P[0],P.mean(0),P[1]]),oval(.0055,.0055,10),'cromado',cima=(0,1,0),tampas=False)
def volante(M,o,inc,passo,R=.187):
    M.peca='volante'; e=np.array([-np.cos(inc),0,np.sin(inc)]); B=base(e); o=np.array(o,float); a=np.linspace(0,2*np.pi,73)[:-1]; b=np.linspace(0,2*np.pi,15)[:-1]; r=.0155+.0022*np.exp(-((np.abs(np.abs(a-np.pi/2)-1.15))/.22)**2)
    V=np.stack([((R+r[:,None]*np.cos(b))*np.cos(a)[:,None]),((R+r[:,None]*np.cos(b))*np.sin(a)[:,None]),r[:,None]*np.sin(b)],-1); N=np.stack([np.cos(b)*np.cos(a)[:,None],np.cos(b)*np.sin(a)[:,None],np.broadcast_to(np.sin(b),(72,14))],-1); F=[]
    for i in range(72):
        for j in range(14): p,q=(i+1)%72,(j+1)%14; F+=[[i*14+j,p*14+j,p*14+q],[i*14+j,p*14+q,i*14+q]]
    poe_ori(M,V.reshape(-1,3)@B+o,N.reshape(-1,3)@B,np.array(F),'couro')
    def f(p):
        q=(p-o)@B.T; u,v,w=q[:,0],q[:,1],q[:,2]; al=np.sqrt((u/.082)**2+((v+.006)/.074)**2+1e-9); cub=np.maximum((np.abs(u/.082)**2.6+np.abs((v+.006)/.072)**2.6+1e-12)**(1/2.6)*.075-.075,np.abs(w-.006)-.024+.010*al**2); d=1e9
        for (dx,dy) in ((-1,.10),(1,.10),(-.42,-1),(.42,-1)):
            L=np.hypot(dx,dy); t=np.array([dx/L*(R-.004),dy/L*(R-.004),-.002]); d=np.minimum(d,capsula(np.stack([u,v,(w)*1.7],-1),(dx/L*.05,dy/L*.05,-.01),t,.0145))
        return suave_min(rmax(cub,-.001-w*0-.05,.004),d,.014)
    esculpe(M,f,o-.21,o+.21,passo,'painel'); revolve(M,[[(.026,.020),(.026,.0315)],[(.026*np.cos(t),.0315+.002*np.sin(t)) for t in np.linspace(0,1.57,5)]],o,e,'miolo',n=36)
    varre(M,np.array([o-e*.02,o-e*.12,o-e*.26]),oval(.036,.036,18),'painel',cima=(0,1,0))
def painel_(M,C,c,passo,g):
    """painel inteiro (os dois lados), depois cada peça"""
    M.peca='painel'; x0,zt,yl=g['x'],g['z'],g['y']   # face do painel, altura do topo, meia largura
    yv=g['yv']
    def corpo(p):
        x,y,z=p[:,0],p[:,1],p[:,2]; rec=.10*(y/yl)**2*0+.055*(y/yl)**4; topo=zt-.018*(y/yl)**2-.16*np.maximum(x-x0-.10,0)**1.2+.020*np.exp(-((y-yv)/.19)**4)*np.exp(-((x-x0-.04)/.10)**2)
        face=x0+rec+.055*degrau((zt-.10-z)/.12)+.05*degrau((zt-.24-z)/.10)-.018*np.exp(-(y/.17)**6)*degrau((zt-.02-z)/.05)*degrau((z-zt+.36)/.1); a=rmax(face-x,z-topo,.030); a=np.maximum(a,(zt-.40)-z); a=np.maximum(a,np.abs(y)-yl); a=np.maximum(a,x-(x0+g['prof']))
        cap=np.maximum(caixa(p,(x0-.012,yv,zt+.004),(.085,.150,.052),.035),-caixa(p,(x0-.07,yv,zt-.006),(.095,.128,.040),.022)); a=suave_min(a,cap,.018)
        gl=caixa(p,(x0-.0+.055,-yv-.02,zt-.215),(.05,.155,.058),.012); sulco=np.abs(caixa(p,(x0+.03,-yv-.02,zt-.215),(.12,.165,.068),.018))-.0014; a=np.maximum(a,-np.maximum(sulco,x-(x0+.075)))
        return a
    esculpe(M,corpo,(x0-.13,-yl-.01,zt-.42),(x0+g['prof']+.01,yl+.01,zt+.085),passo,'painel',uv=lambda v:v[:,[1,2]]*6)
    # quadro de instrumentos
    M.peca='quadro'; o=np.array([x0-.030,yv,zt-.004]); e=norm(np.array([-1,0,.22])); B=base(e); relevo(M,Polygon(oval(.124,.038,60,3)),lambda x,y:0*x,o,B,'mostrador',passo=.03,lado=.02)
    for (u,R) in ((-.062,.034),(.036,.034),(.092,.019)):
        q=o+np.array([u,.0,.001])@B; revolve(M,[[(R,.0),(R*.985,.005),(R*.95,.005),(R*.94,.0005)]],q,e,'cromado',n=44); s=[(0,-.0012),(R*.78,-.0005),(R*.78,.0005),(0,.0012)]; ang=np.radians(215); r_=np.array([[np.cos(ang),np.sin(ang)],[-np.sin(ang),np.cos(ang)]]); relevo(M,Polygon(np.array(s)@r_),lambda x,y:0*x+.003,q,B,'ponteiro',passo=.05,lado=.002,bisel=.0002,borda=.02)
        for k in range(11): a=np.radians(225-27*k); n_=np.array([np.cos(a),np.sin(a)]); t=np.array([-n_[1],n_[0]]); relevo(M,Polygon([n_*R*.80+t*.0006,n_*R*.90+t*.0006,n_*R*.90-t*.0006,n_*R*.80-t*.0006]),lambda x,y:0*x+.0012,q,B,'marca',passo=.05,lado=.001,bisel=.0001,borda=.02)
    # centro: difusores, rádio/tela, comandos
    M.peca='centro'; e=norm(np.array([-1,0,.10])); B=base(e); xf=lambda z:x0-.021+.055*degrau((zt-.10-z)/.12)+.05*degrau((zt-.24-z)/.10)
    def difusor(y,z,w,h,x):
        o=np.array([x,y,z]); ext=Polygon(oval(w,h,40,4)); relevo(M,ext.difference(Polygon(oval(w-.007,h-.007,40,4))),lambda a,b:0*a+.005,o,B,'painel_claro' if g.get('claro') else 'preto_liso',passo=.02,lado=.012,bisel=.0012); relevo(M,Polygon(oval(w-.006,h-.006,40,4)),lambda a,b:0*a-.010,o,B,'preto',passo=.05,lado=.002)
        for k in np.linspace(-1,1,4): varre(M,o+np.array([[-(w-.010),k*(h-.014),.0],[0,k*(h-.014),0],[(w-.010),k*(h-.014),0]])@B,oval(.0016,.0065,8,3),'painel',cima=tuple(B[1]),tampas=False)
    for s in (-1,1): difusor(s*.062,zt-.060,.052,.030,xf(zt-.060)-.001); difusor(s*(yl-.10),zt-.085,.050,.036,x0+.055*((yl-.10)/yl)**4+.002)
    zr=zt-.165; o=np.array([xf(zr)-.006,0,zr]); rel=lambda w,h,m,q,l=.012,r=.006:relevo(M,Polygon([(-w,-h),(w,-h),(w,h),(-w,h)]).buffer(-r).buffer(r),lambda a,b:0*a+.004,q,B,m,passo=.04,lado=l,bisel=.0012)
    if g.get('tela'): rel(.115,.066,'preto_liso',np.array([xf(zt-.06)-.03,0,zt+.012]),.012); rel(.105,.056,'tela',np.array([xf(zt-.06)-.0325,0,zt+.012]),.003)
    rel(.090,.026,'preto_liso',o); rel(.046,.009,'tela',o+np.array([0,.010,.010])@B+e*.002,.002,.002)
    for s in (-1,1): revolve(M,[[(.0135,0),(.0135,.013)],[(.0135,.013),(.012,.015),(.001,.0152)]],o+np.array([s*.072,-.002,.004])@B,e,'painel',n=28)
    for k in range(6): rel(.0062,.0036,'painel',o+np.array([-.04+.016*k,-.014,.002])@B,.003,.0012)
    zc=zt-.262; o=np.array([xf(zc)-.004,0,zc])
    for s in (-1,0,1): q=o+np.array([s*.058,0,0])@B; revolve(M,[[(.0235,0),(.0225,.006)],[(.0185,.002),(.0175,.019)],[(.0175,.019),(.016,.021),(.001,.0212)]],q,e,'painel',n=36); rel(.0012,.008,'marca',q+np.array([0,.009,.0182])@B,.001,.0004)
    # retrovisor interno e para-sóis
    M.peca='teto_int'
def maior(q,t=.028):
    """abre a forma (some o que for mais fino que 2t) e fica com o pedaço maior"""
    q=q.buffer(-t).buffer(t); return max(q.geoms,key=lambda g:g.area) if hasattr(q,'geoms') and len(q.geoms) else q
def monta(M,C,c,r):
    p=c.get('passo_int',.0135); g=dict(x=.60,z=.965,y=.665,yv=.345,prof=.34); g.update(c.get('painel',{})); z0=c.get('piso_int',.215); K=dict(M=M,passo=.045)
    xb=c.get('xbanco',-.13)
    banco(M,xb,.345,z0,p,'banco_f'); banco(M,c.get('xbanco_t',-.94),.33,z0+.045,p,'banco_t',True,.32,c.get('apoio_t',True),c.get('encosto_baixa',0.))
    # forro das portas, laterais e teto (casca deslocada para dentro)
    por=r['pd'].union(r['ptr'].buffer(.004)); fx=lambda a,b:Polygon(C.volta('l',C.da_lateral(densa([(c['tras_x']+.27,a),(c['parabrisa'][0][0]+.115,a),(c['parabrisa'][0][0]+.115,b),(c['tras_x']+.27,b)],.02,True)))).buffer(0)
    PE={}
    def forra(q,folga,**k):               # chapa do forro que nunca passa do peitoril: junto da janela a carroceria vira para cima e a chapa recuada virava espinho
        n0=len(M.v); painel(C,'l',q,**k,**K); T=C.vai('l',np.stack([PE['X'],PE['a']*PE['X']+PE['b']],1)); i=np.argsort(T[:,0]); X_,Z_=T[i,0],T[i,2]
        for j in range(n0,len(M.v)): V=M.v[j]; zt=np.interp(V[:,0],X_,Z_)+folga; V[:,2]=np.minimum(V[:,2],zt)
    def peitoril(q,porta):                   # tudo o que fica abaixo da linha reta de baixo da janela: some a lasca que subia pela moldura
        w=r['dlo'].intersection(porta.buffer(-.03)); x0,y0,x1,y1=q.bounds
        if w.is_empty: return q
        a0,_,a1,_=w.bounds; X=np.linspace(a0+.12*(a1-a0),a1-.12*(a1-a0),24); Z=[]
        for x in X: h=w.intersection(Polygon([(x-.001,-9),(x+.001,-9),(x+.001,9),(x-.001,9)])); Z.append(h.bounds[1] if not h.is_empty else np.nan)
        Z=np.array(Z); k=~np.isnan(Z); a,b_=np.polyfit(X[k],Z[k],1); b_=np.nanmin(Z-a*X)-.006; PE.update(X=np.linspace(x0,x1,60),a=a,b=b_); return q.intersection(Polygon([(x0-.2,-9),(x1+.2,-9),(x1+.2,a*(x1+.2)+b_),(x0-.2,a*(x0-.2)+b_)]))
    for nome,q in (('porta_f',r['pd']),('porta_t',r['ptr'])):
        if q.is_empty: continue
        M.peca=nome; b=q.buffer(-.022).difference(r['dlo'].buffer(.004)); mol=b; b=peitoril(b,q); painel(C,'l',mol.difference(b.buffer(.004)),mat='forro',fundo=.030,vao=0,aba=.012,dobra=.004,**K); forra(maior(b.intersection(fx(.24,.985))),-.012,mat='painel',fundo=.062,vao=0,dobra=.010,aba=.03); forra(maior(b.intersection(fx(.62,.86)),.03).buffer(-.045).buffer(.02),-.05,mat='tecido2',fundo=.0655,vao=0,dobra=.004,aba=.006); forra(b.difference(fx(.0,.985)),.0,mat='forro',fundo=.030,vao=0,aba=.02,dobra=.006)
        # peitoril: régua lisa que fecha do vidro ao forro
        X_=np.linspace(*maior(b).bounds[::2],26)[1:-1]; T=C.vai('l',np.stack([X_,PE['a']*X_+PE['b']],1)); T=T[np.argsort(T[:,0])]; q2=np.polyfit(T[:,0],T[:,2],2); q1=np.polyfit(T[:,0],T[:,1],2); X3=np.linspace(T[0,0]+.012,T[-1,0]-.012,24); varre(M,np.stack([X3,np.polyval(q1,X3)-.047,np.polyval(q2,X3)-.020],1),oval(.034,.0095,18,5),'painel',cima=(0,1,0))
    # coluna do meio e lateral do pé: capa de plástico, sem lata à mostra
    M.peca='teto_int'; ZB=np.linspace(.30,1.24,12); Pb=C.da_lateral([[c['colb']-.030,z] for z in ZB]); Pb[:,1]-=np.interp(ZB,[.3,.90,1.00,1.24],[.070,.074,.046,.036]); varre(M,Pb,oval(.009,.034,18,5),'forro',cima=(1,0,0))
    M.peca='porta_f'
    for (xa,xb_,z,pc) in [(c['colb']+.10,c['colb']+.49,.700,'porta_f'),(c['colb']-.63,c['colb']-.27,.715,'porta_t')][:1 if r['ptr'].is_empty else 2]:
        M.peca=pc; s=C.da_lateral([[xa,z],[(xa+xb_)/2,z+.012],[xb_,z+.03]]); s[:,1]-=.085; a_=s; esculpe(M,lambda q:np.minimum(capsula(q*[1,1,1.35],a_[0]*[1,1,1.35],a_[1]*[1,1,1.35],.030),capsula(q*[1,1,1.35],a_[1]*[1,1,1.35],a_[2]*[1,1,1.35],.028)),a_.min(0)-.05,a_.max(0)+.05,p*.8,'painel'); m=C.da_lateral([[xb_-.02,z+.12]])[0]; m[1]-=.072; revolve(M,[[(.030,0),(.030,-.004),(.026,-.007)],[(.026,-.007),(.001,-.003)]],m,(0,1,0),'preto_liso',n=30); varre(M,m+np.array([[.018,-.010,0],[-.01,-.013,0],[-.035,-.010,0]]),oval(.0045,.008,10,3),'cromado')
    M.peca='teto_int'; painel(C,'l',r['teto'].buffer(.05).intersection(Polygon([(-9,-9),(9,-9),(9,cen_),(-9,cen_)])),mat='forro',fundo=.030,vao=0,meio=True,aba=.01,**K); painel(C,'l',r['corpo'].buffer(-.012).difference(fx(-.1,.50)),mat='forro',fundo=.032,vao=0,aba=.012,**K)
    # moldura inteira por trás dos forros da porta: fecha a emenda entre porta, coluna e teto, que de dentro deixava ver a rua
    U=r['corpo'].union(por).buffer(.018).buffer(-.024).difference(r['dlo'].buffer(.003)).difference(fx(-.1,.93)); painel(C,'l',U,mat='forro',fundo=.022,vao=0,aba=.006,dobra=.003,**K)
    M.peca='cinto'; xc=c['colb']-.02; t=C.da_lateral([[xc,1.08]])[0]; t[1]-=.050; bx=np.array([xb-.13,.345+.225,z0+.10]); om=np.array([xb-.10,.345+.150,.985 if c.get('cinto_z') is None else c['cinto_z']]); fita=[t,(t+om)/2+[0,-.004,-.02],[xb-.105,.530,z0+.52],[xb-.115,.560,z0+.30],bx]; varre(M,np.array([np.array(q,float) for q in fita]),oval(.0235,.0011,12,4),'tecido',cima=(1,0,0),tampas=False); esculpe(M,lambda q:caixa(q,t,(.032,.010,.022),.008),t-.05,t+.05,.0055,'preto_liso')
    fv=np.array([xb-.02,.345-.262,z0+.285]); esculpe(M,lambda q:suave_min(caixa(q,fv,(.012,.0085,.034),.005),capsula(q,fv-[0,0,.03],fv-[.03,0,.16],.007),.01),fv-[.06,.03,.20],fv+[.03,.03,.05],.0045,'preto_liso')
    if not r['pd'].is_empty:
        M.peca='porta_f'; s=C.da_lateral([[c['colb']+.60,.475]])[0]; s[1]-=.069; aro=Polygon(oval(.074,.074,40)); relevo(M,aro.difference(Polygon(oval(.067,.067,40))),lambda a,b:0*a+.004,s,base((0,-1.,0)),'preto_liso',passo=.05,lado=.006,bisel=.0015); relevo(M,Polygon(oval(.067,.067,40)),lambda a,b:.0016+.0012*np.cos(np.hypot(a,b)*520),s,base((0,-1.,0)),'preto',passo=.0045,lado=.004)
    xt_=c['parabrisa'][1][0]; s=C.de_cima([[xt_-.115,.33]])[0]; s[2]-=.040; relevo(M,Polygon([(-.16,-.07),(.16,-.07),(.16,.07),(-.16,.07)]).buffer(-.03).buffer(.03),lambda a,b:.004+0*a,s,np.array([[0,1.,0],[1.,0,-.42],[-.0,0,-1.]]),'forro',passo=.05,lado=.018,bisel=.007)
    # assoalho e túnel
    M.peca='chassi'; relevo(M,Polygon([(g['x']+.42,0),(g['x']+.42,.62),(c.get('xbanco_t',-.94)-.36,.62),(c.get('xbanco_t',-.94)-.36,0)]),lambda x,y:.055*np.exp(-(y/.11)**4)*degrau((x-c.get('xbanco_t',-.94)+.11)/.2)+.10*degrau((x-g['x']-.20)/.25),(0,0,z0+.008),np.eye(3),'carpete',passo=.045,lado=.01)
    # banheira: laterais e corta-fogo por dentro, sem fresta de luz
    x1,x2=g['x']+.40,c.get('xbanco_t',-.94)-.36
    w1,w2=min(x1,c['ed']-c['ra']-.01),max(x2,c['et']+c['ra']+.01)
    for P_,nn in (([(x1,.0,z0-.01),(x1,.49,z0-.01),(x1,.49,g['z']-.10),(x1,0,g['z']-.10)],(-1.,0,0)),([(w1,.735,z0-.02),(w2,.735,z0-.02),(w2,.735,z0+.36),(w1,.735,z0+.36)],(0,-1.,0)),([(x1+.02,0,z0+.004),(x1+.02,.49,z0+.004),(x2,.49,z0+.004),(x2,0,z0+.004)],(0,0,1.)),([(w1,.49,z0+.004),(w1,.735,z0+.004),(w2,.735,z0+.004),(w2,.49,z0+.004)],(0,0,1.)),([(x2,0,z0),(x2,.49,z0),(x2-.04,.49,z0+.62),(x2-.04,0,z0+.62)],(1.,0,0)),([(w1-.02,.738,z0-.012),(x1+.004,.485,z0-.012),(x1+.004,.485,g['z']-.10),(w1-.02,.738,g['z']-.10)],(-.72,-.69,0)),([(w1-.02,.486,z0+.005),(w1-.02,.738,z0+.005),(x1+.004,.60,z0+.005),(x1+.004,.486,z0+.005)],(0,0,1.))): poe_ori(M,np.array(P_,float),np.tile(nn,(4,1)),np.array([[0,1,2],[0,2,3]]),'carpete')
cen_=.8*np.pi/2
def centro(M,C,c):
    """peças que não se espelham"""
    p=c.get('passo_int',.0135); g=dict(x=.60,z=.965,y=.665,yv=.345,prof=.34); g.update(c.get('painel',{})); z0=c.get('piso_int',.215); xb=c.get('xbanco',-.13)
    painel_(M,C,c,p*.85,g); volante(M,(g['x']-.205,g['yv'],g['z']-.030),np.radians(24),p*.55)
    M.peca='console'; cx=g['x']-.30
    esculpe(M,lambda q:np.maximum(suave_min(caixa(q,(cx,0,z0+.095),(.34,.085,.075),.035),caixa(q,(cx+.26,0,z0+.20),(.12,.095,.17),.04),.05),-np.minimum(caixa(q,(cx-.02,0,z0+.19),(.075,.052,.03),.02),np.maximum(np.hypot(q[:,0]-cx+.17,q[:,1])-.036,-(q[:,2]-z0-.10)))),(cx-.36,-.11,z0),(cx+.40,.11,z0+.40),p*.8,'painel')
    # chaves de seta e de limpador, chave no contato
    M.peca='volante'; vo=np.array([g['x']-.205,g['yv'],g['z']-.030]); ei=np.array([-np.cos(np.radians(24)),0,np.sin(np.radians(24))]); BB=base(ei); hs=vo-ei*.062
    for sg in (-1,1):
        q=lambda a,b,d:hs+a*BB[0]*sg+b*BB[1]+d*ei; P=np.array([q(.035,.004,0),q(.080,.010,.002),q(.125,.022,.006),q(.158,.030,.010)]); varre(M,P,oval(.0068,.0050,14,3),'preto_liso',cima=tuple(ei)); esculpe(M,lambda w,A=P[2],Z=P[3]:capsula(w,A,Z,.0098),np.minimum(P[2],P[3])-.02,np.maximum(P[2],P[3])+.02,.0042,'preto_liso')
    M.peca='console'
    # freio de mão: punho, botão e rasgo com coifa
    fb=np.array([xb+.02,0,z0+.205]); fd=norm(np.array([1.,0,.24])); esculpe(M,lambda w:suave_min(capsula(w*[1,1.12,1],fb*[1,1.12,1],(fb+fd*.235)*[1,1.12,1],.0165),capsula(w,fb+fd*.10,fb+fd*.225,.0185),.01),fb+[-.03,-.035,-.03],fb+fd*.235+[.035,.035,.035],.0052,'preto_liso'); revolve(M,[[(.0078,0),(.0078,.012)],[(.0078,.012),(.0062,.0145),(.0005,.015)]],fb+fd*.250,fd,'cromado',n=20)
    esculpe(M,lambda w:caixa(w,(xb+.0,0,z0+.115),(.215,.072,.095),.030),(xb-.24,-.09,z0),(xb+.24,.09,z0+.24),p*.8,'painel')
    a=np.array([cx+.09,0,z0+.16]); revolve(M,[[(.048,0),(.040,.022),(.026,.050),(.014,.075)]],a,(-.18,0,1),'couro',n=28); b=a+norm(np.array([-.18,0,1]))*.165; varre(M,np.array([a+norm(np.array([-.18,0,1]))*.05,(a+b)/2+[0,0,.02],b]),oval(.0055,.0055,10),'cromado',cima=(0,1,0)); esculpe(M,lambda q:np.linalg.norm((q-b)*[1,1.05,.78],axis=1)-.0225,b-.035,b+.035,.005,'preto_liso')
    M.peca='teto_int'; pb=C.de_cima([[c['parabrisa'][1][0]+.085,0]])[0]; o=pb+np.array([-.045,0,-.075]); esculpe(M,lambda q:rmax((np.abs((q[:,1])/.120)**3+np.abs((q[:,2]-o[2])/.033)**3+1e-12)**(1/3)*.033-.033,np.abs(q[:,0]-o[0]-.012)-.015,.006),o+[-.03,-.14,-.05],o+[.05,.14,.05],.007,'preto_liso'); relevo(M,Polygon(oval(.113,.028,44,3)),lambda a,b:0*a,o+np.array([-.0045,0,0]),base((-1,0,0)),'espelho',passo=.05,lado=.002); varre(M,np.array([o+[.02,0,.02],(o+pb)/2+[.012,0,.012],pb+[0,0,-.004]]),oval(.007,.007,10),'preto_liso',cima=(0,1,0))
