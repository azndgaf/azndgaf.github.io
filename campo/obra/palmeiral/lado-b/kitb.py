# Peças do lado B: portão de chapa, grade de ventilador, ventilador, porta de ferro com vidro, telhado leve, piso rachado, colisão. Chamou com outro número, saiu outra peça.
import sys,os; AB=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[AB+'/../fileira',AB+'/../frente']; from kit import *; from roupa import pregador,malha_molde,veste,arred; from shapely.geometry import Polygon,LineString,box as sbox; from shapely.ops import split as corta_l
ESC.update(cimento_rua=1.6,asfalto_rua=1.6,chapa_gol=1.); GER[:]=[20,2]; eixo.__defaults__=((),.030)
d_=list(folhaj.__defaults__); d_[1:3]=[13,4]; folhaj.__defaults__=tuple(d_)   # peso de rua: parede a cada 3 cm, folha com 13 x 4
FX=[]   # ficha de cada peça: nome, tipo (fixo|mexe|quebra), superficie, e o resto
UCX=[]  # colisão simples: (nome, centro, tamanho, giro Z, superficie, tipo)
def ficha(p,tipo,sup,**k): FX.append(dict(no=p.nome,tipo=tipo,superficie=sup,**k)); return p
def cx(nome,x0,x1,y0,y1,z0,z1,sup,tipo='fixo',rz=0.,**k): UCX.append(dict(nome=nome,c=((x0+x1)/2,(y0+y1)/2,(z0+z1)/2),s=(x1-x0,y1-y0,z1-z0),rz=rz,superficie=sup,tipo=tipo,**k))
def tub(p,P,r,cor,n=8,m='ferro',**k): tb(p,P,r,m,cor,n,**k)
def rac(a,b,sd,n=16,t=.05): g=np.random.default_rng(sd); a,b=np.array(a,float),np.array(b,float); L=np.linalg.norm(b-a); no=np.array([-(b-a)[1],(b-a)[0]])/L; w=np.cumsum(g.normal(0,1,n)); w=w-np.linspace(w[0],w[-1],n); w=w/(abs(w).max()+1e-6)*t+g.normal(0,.006,n); return LineString([tuple(a+(b-a)*i/(n-1)+no*w[i]) for i in range(n)])
def giro_uv(sd): q=random.Random(sd); a,b,k=q.random(),q.random(),q.randrange(4); R=((1,0,0,1),(0,1,-1,0),(-1,0,0,-1),(0,-1,1,0))[k]; return lambda x,y:((x*R[0]+y*R[1])/1.6+a,(x*R[2]+y*R[3])/1.6+b)
def placa(p,pol,alt,cor,dz=0,tx=0,ty=0,h=.13,uv=None,bev=.005,fundo_=.04,m='cimento_rua'):   # pedaço de piso com beirada comida; cor(x,y)->rgb
    P=np.array(pol.exterior.coords)[:-1]; P=P if pol.exterior.is_ccw else P[::-1]; V,F,nb=malha_molde(P,h); c=V[:nb].mean(0); up=lambda x,y:alt(x,y)+dz+tx*(x-c[0])+ty*(y-c[1]); no=np.roll(V[:nb],-1,0)-np.roll(V[:nb],1,0); no=np.stack([no[:,1],-no[:,0]],-1); no/=np.linalg.norm(no,axis=1)[:,None]+1e-9
    q=[bev*(.55+.9*abs(dn((v[0]*23,v[1]*23,4)))) for v in V[:nb]]; top=[(x,y,up(x,y)) for x,y in V]; r1=[(V[i,0]+no[i,0]*q[i],V[i,1]+no[i,1]*q[i],up(*V[i])-q[i]*.8) for i in range(nb)]; r2=[(a[0],a[1],a[2]-fundo_) for a in r1]; vs=np.array(top+r1+r2); n=len(V); f=[tuple(t) for t in F]; [f.extend([(i,n+i,n+(i+1)%nb,(i+1)%nb),(n+i,n+nb+i,n+nb+(i+1)%nb,n+(i+1)%nb)]) for i in range(nb)]; cs=np.array([cor(a[0],a[1]) for a in vs]); cs[n:n+nb]*=.80; cs[n+nb:]*=.42; U=uv or giro_uv(1); p.add(vs,f,m,np.clip(cs,0,1.2),[[U(vs[j][0],vs[j][1]) for j in t] for t in f],True,0)
def piso(p,pols,alt,cor,riscos=(),seed=1,h=.13):   # polígonos cortados por rachaduras, cada pedaço assentado do seu jeito
    r=random.Random(seed)
    for k,pol in enumerate(pols):
        pd=[pol]
        for l in riscos: pd=[g for q in pd for g in(corta_l(q,l).geoms if q.intersects(l) else [q])]
        for q in pd:
            q=q.buffer(-.0018,join_style=2) if len(pd)>1 else q
            for w in([q] if q.geom_type=='Polygon' else list(q.geoms)):
                if w.area>.0008: placa(p,w.simplify(.002),alt,cor,r.gauss(0,.0018)-(.005 if w.area<.10 else 0),r.gauss(0,.003),r.gauss(0,.003),h,giro_uv(seed*50+k))
def fila_telha(p,x0,x1,ini,ti,i,sd,cor='#ad8069',w=.205,e=.36):   # uma fiada de telha de barro numa malha
    q=random.Random(sd*100+i); nc=int(round((x1-x0)/w)); ww=(x1-x0)/nc; U=(0,.10,.25,.40,.50,.74,1.02); vs=[];cs=[];f=[]; ca,sa=math.cos(ti),math.sin(ti)
    for j in range(nc):
        dx,dy,up=q.gauss(0,.003),q.gauss(0,.008),abs(q.gauss(0,.003)); c=lin(cor)*q.uniform(.66,1.12)*np.array([1,q.uniform(.94,1.05),q.uniform(.9,1.06)]); mu=min(1,max(0,dn((j*.23,i*.4,sd))-.12)*1.6); c=c*(1-.55*mu)+lin('#4a4c38')*.55*mu; b=len(vs)
        for t,ex in((0,-.014),(0,0),(e+.05,-.004)):
            for u in U: h=.012+.052*math.sin(pi*min(1,u/.50))**.8 if u<=.5 else .012-.010*math.sin(pi*(u-.5)/.52); s=i*e+t+dy; o=h+ex+.024*(1-t/e)+up; vs.append((x0+(j+u)*ww+dx,ini[0]+s*ca-o*sa,ini[1]+s*sa+o*ca)); cs.append(c)
        m=len(U); f+=[(b+a*m+k,b+a*m+k+1,b+(a+1)*m+k+1,b+(a+1)*m+k) for a in range(2) for k in range(m-1)]
    p.add(vs,f,'barro',np.clip(cs,0,1),None,True,0)
def folha_chapa(p,w,h,s,u0,cor='#7d2a21',seed=1,am=(),L=1.80,A=1.86,m='chapa_gol'):   # folha na origem do pivô, aberta em +X*s; chapa na frente (-Y), quadro de tubo atrás
    x=lambda u:s*u; q=.04; [bx(p,(x(u),0,h/2+.05),(q,q,h),'ferro',cor,.002) for u in(q/2,w-q/2)]; [bx(p,(x(w/2),0,z),(w-2*q+.004,q*.95,q),'ferro',cor,.002) for z in(.07,h*.54,h+.03)]; bx(p,(x(w/2),.004,h*.30),(math.hypot(w-.08,h*.46),.018,.022),'ferro',cor,.001,Ry(s*math.atan2(h*.46,w-.08)))
    X=np.linspace(.0,w,34); Z=np.linspace(.055,h+.045,52); vs=[(x(a),-.0300-.0016*dn((a*4,b*3,seed))-.0045*math.exp(-((a-w/2)/.010)**2)+sum(d*math.exp(-((a-c)**2+(b-e)**2)/R**2) for c,e,R,d in am),b) for a in X for b in Z]; n=len(Z); f=[(i*n+j,(i+1)*n+j,(i+1)*n+j+1,i*n+j+1) for i in range(len(X)-1) for j in range(n-1)]; f=f if s>0 else [t[::-1] for t in f]; T=lambda k:((u0+(X[k//n] if s>0 else -X[k//n]))/L,(Z[k%n]-.055)/(h-.01)); uv=[[T(k) for k in t] for t in f]; p.add(vs,f,m,'#ffffff',uv,True,0); p.add([(a,b+.0012,c) for a,b,c in vs],[t[::-1] for t in f],m,'#b5aaa5',[t[::-1] for t in uv],True,0)
def grade_vent(p,c,R,cor,eixo_=(0,-1,0),nr=34,prof=.07,r=.0016,costas=False,torto=0,seed=1):   # cesto de arame: raios que barrigam e aros; c = centro
    e=np.array(eixo_,float); e/=np.linalg.norm(e); a=np.cross(e,(0,0,1)); a=a/np.linalg.norm(a) if np.linalg.norm(a)>.1 else np.array([1.,0,0]); b=np.cross(a,e); c=np.array(c,float); q=random.Random(seed); k_=q.uniform(0,6)
    P=lambda t,ro:c+(a*math.cos(t)+b*math.sin(t))*ro*R*(1-torto*max(0,math.cos(t-k_))**8)+e*prof*(1-ro**3.2)
    for i in range(nr):
        t=2*pi*i/nr+q.gauss(0,.006); 
        if torto and q.random()<.10: continue
        tb(p,[P(t+.10*(1-ro),ro) for ro in(.24,.55,.80,.94,1.)],r,'zinco',cor,4,suja=0)
    for ro,w in((1.,.0035),(.62,.0018),(.25,.0022)): tb(p,[P(2*pi*i/40,ro) for i in range(40)],w,'zinco',cor,5,True,suja=0)
    tor(p,[(0,.24*R),(.004,.235*R),(.006,0)],c+e*prof*.985,tuple(e),'casca',cor,24)
def helice(p,c,R,cor,eixo_=(0,-1,0),pas=3,g0=0.,m='casca'):
    e=np.array(eixo_,float); e/=np.linalg.norm(e); a=np.cross(e,(0,0,1)); a/=np.linalg.norm(a); b=np.cross(a,e); c=np.array(c,float); tor(p,[(-.02,.0),(-.02,R*.15),(.012,R*.15),(.026,R*.09),(.028,0)],c,tuple(e),m,cor,20)
    for k in range(pas):
        t=g0+2*pi*k/pas
        def pa(u,v,s=0): ro=R*(.12+.86*u); la=R*(.16+.34*math.sin(pi*min(1,.12+u*.80)))*(1-.55*max(0,u-.80)/.2); x=(v-.42)*la; d=a*math.cos(t)+b*math.sin(t); n=-a*math.sin(t)+b*math.cos(t); return c+d*ro+n*x+e*(.35*x*(1-.35*u)+.010*math.sin(pi*v)+s)
        gr(p,lambda u,v:pa(u,v,.0012),12,7,m,cor,suja=0); gr(p,lambda u,v:pa(u,1-v,-.0012),12,7,m,cor,suja=0)
def ventilador(nome,c,alt_,cor,ang=0.,frente=True,R=.205,seed=1):   # de coluna; volta (corpo, helice) com pivô próprio
    x,y,z=c; d=np.array([math.sin(ang),-math.cos(ang),.0]); p=Peca(nome,(x,y,z)); tor(p,[(0,.0),(0,.19),(.012,.20),(.030,.19),(.045,.05),(.060,.024),(.061,0)],(x,y,z),(0,0,1),'casca',cor,36); tb(p,[(x,y,z+.05),(x,y,z+alt_-.10)],.012,'zinco','#c9ccca',12); tor(p,[(0,.012),(.004,.024),(.05,.026),(.056,.013)],(x,y,z+alt_*.52),(0,0,1),'casca',cor,18); k=np.array([x,y,z+alt_])
    bx(p,(x,y,z+alt_-.085),(.05,.06,.08),'casca',cor,.010,Rz(ang)); tor(p,[(0,0),(0,.035),(.02,.058),(.10,.062),(.13,.050),(.14,0)],k-d*.13,tuple(d),'casca',cor,24); grade_vent(p,k+d*.035,R,'#c9ccca',tuple(-d),30,.05,seed=seed); frente and grade_vent(p,k+d*.045,R,'#c9ccca',tuple(d),30,.055,seed=seed+1)
    h=Peca(nome+'_helice',tuple(k+d*.045)); helice(h,k+d*.045,R*.86,'#6f9aa5',tuple(d),3,.5); tb(p,curva([k-d*.12,k-d*.20+np.array([0,0,-.10]),(x+.03,y+.05,z+alt_*.45),(x+.06,y+.14,z+.03),(x+.25,y+.17,z+.006)],6),.0035,'casca','#dcd8ca',5); return p,h
def porta_ferro(nome,x,w,z0,h,cor,pv,seed=1):   # postigo de vidro canelado com barra, almofada de chapa embaixo; pivô na dobradiça
    p=Peca(nome,(x+.015,.07,z0)); y=.07; e=.045
    for a in(x+.02+e/2,x+w-.02-e/2): bx(p,(a,y,z0+h/2),(e,.034,h-.02),'ferro',cor,.002)
    for z in(z0+.035,z0+h*.42,z0+h-.035): bx(p,(x+w/2,y,z),(w-.12,.034,.055),'ferro',cor,.002)
    a,b=z0+.06,z0+h*.42-.027; 
    for i in range(5): u=x+.065+(w-.13)*(i+.5)/5; gr(p,lambda s,t:(u+(w-.13)/10*(2*s-1),y-.004-.011*(1-abs(2*s-1)**3),a+(b-a)*t),8,4,'ferro',cor,suja=.6)
    gr(p,lambda s,t:(x+w-.065-(w-.13)*s,y+.008,a+(b-a)*t),4,4,'ferro',cor); c0,c1=z0+h*.42+.027,z0+h-.062; bx(pv,(x+w/2,y+.004,(c0+c1)/2),(w-.13,.004,c1-c0),'vidro_canelado','#ffffff',.0006,suja=0)
    for i in range(1,5): tub(p,[(x+.065+(w-.13)*i/5,y-.018,c0),(x+.065+(w-.13)*i/5,y-.018,c1)],.006,cor)
    for z in(c0+.22,c1-.22): bx(p,(x+w/2,y-.018,z),(w-.13,.005,.018),'ferro',cor,.001)
    for i in range(1,5): u=x+.065+(w-.13)*i/5; tb(p,[(u+.035*math.sin(t),y-.022,(c0+c1)/2+.035*math.cos(t)) for t in np.linspace(0,2*pi,17)[:-1]],.004,'ferro',cor,5,True)
    [tor(p,[(-.045,.0),(-.045,.010),(.045,.010),(.045,0)],(x+.018,y-.020,z),(0,0,1),'ferro',cor,10) for z in(z0+.25,z0+h-.25)]; bx(p,(x+w-.045,y-.019,z0+.98),(.034,.005,.17),'zinco','#b9b5a8',.002); tor(p,[(0,.007),(.004,.007),(.004,0)],(x+w-.045,y-.021,z0+.925),(0,-1,0),'casca','#15110f',12)
    q=Peca(nome+'_macaneta',(x+w-.045,y-.022,z0+1.02)); tb(q,curva([(x+w-.045,y-.020,z0+1.02),(x+w-.045,y-.055,z0+1.02),(x+w-.075,y-.062,z0+1.02),(x+w-.155,y-.058,z0+1.012)],5),.0085,'zinco','#c5c1b2',10); return p,q
def batente_ferro(p,x,w,z0,h,cor): [bx(p,(a,.075,z0+h/2),(.03,.11,h),'ferro',cor,.002) for a in(x+.004,x+w-.004)]; bx(p,(x+w/2,.075,z0+h-.004),(w-.03,.11,.03),'ferro',cor,.002)
def placa_tabua(p,x,z,w,h,rot,linhas,cor,tinta,seed=1,y=-.03,m='oleo'):   # duas tábuas pregadas, letra de pincel
    q=random.Random(seed); Ra=Ry(rot); O=np.array([x,y,z]); W=lambda u,v,d=0.:O+Ra@np.array([u,0,v])+np.array([0,d,0]); n=2
    for i in range(n): bx(p,W(q.uniform(-.012,.012),h*((i+.5)/n-.5)),(w*q.uniform(.98,1.02),.018,h/n-.006),m,lin(cor)*q.uniform(.85,1.1),.003,Ra)
    [bx(p,W(u,0,.013),(.05,.016,h*.94),'madeira','#8a7050',.003,Ra) for u in(-w*.36,w*.36)]; [tor(p,[(0,.005),(.0015,.004),(.002,0)],W(u,v,-.0095),(0,-1,0),'ferro','#6d4a34',8) for u in(-w*.36,w*.36) for v in(-h*.28,h*.28)]
    for t,v,tm,f in linhas: letra(p,t,(0,0),tm,lambda u,k:W(u,v+k,-.0102),'casca',tinta,f,gasto=.62,s=seed,passo=.03,larg=w*.92)
# ===== lote 1, segunda casa
ESP['poli_fume']=dict(c=(.42,.36,.30),r=.16,t=.85); ESP['aluminio']=dict(c=(.74,.74,.73),r=.24,m=1); ESP['frasco']=dict(c=(.86,.90,.90),r=.14,t=.8); ESC.update(ceramica=1.23)
def pedra(p,x0,x1,z0,z1,y,q=.034,ox=0.,nome='b2p',vaos=()):   # canjiquinha com relevo
    lamina(p,nome,3.7,1.10,eixo(x0,x1,[v for a in vaos for v in a],q),eixo(z0,z1,(),q*.8),lambda x,z,a:(x,y-a,z),lambda x,z:any(a<x<b for a,b in vaos),ox)
def persiana(p,x,w,z,h,y,cor,tortas=(),passo=.045,aberto=0.):   # de enrolar: ripa de PVC encaixada; `tortas` escaparam do trilho
    n=int((h-aberto)/passo); c=lin(cor)
    for i in range(n):
        zt=z+h-passo*i; k=dict(tortas).get(i,0.); q=random.Random(i*7+n); cc=c*q.uniform(.90,1.04)*(1-.10*(i%5==0)); gr(p,lambda u,v:(x+.012+(w-.024)*u,y-.007*math.sin(pi*v)-.003*(v>.9)+k*.12*u,zt-passo*v-k*u*u),3,5,'casca',cc,suja=.5); gr(p,lambda u,v:(x+w-.012-(w-.024)*u,y+.004+k*.12*(1-u),zt-passo*v-k*(1-u)**2),3,2,'casca',cc*.7,suja=.5)
    bx(p,(x+w/2,y,z+h-passo*n-.008),(w-.02,.018,.026),'casca',c*.85,.003); [bx(p,(a,y,z+h/2),(.030,.035,h),'casca',c*.95,.003) for a in(x+.012,x+w-.012)]
def gradil(p,x0,x1,z0,z1,y,cor,n,ponta=True,l=.020):   # tubo quadrado em pé com lança; duas travessas
    [bx(p,((x0+x1)/2,y,z),(x1-x0,.022,.032),'ferro',cor,.002) for z in(z0+.10,z1-.16)]
    for i in range(n+1):
        x=x0+(x1-x0)*i/n; bx(p,(x,y-.001,(z0+z1)/2),(l,l,z1-z0),'ferro',cor,.0015)
        if ponta: tor(p,[(0,.012),(.006,.017),(.018,.013),(.030,.020),(.085,.0)],(x,y,z1),(0,0,1),'ferro',cor,6)
def fibro(p,x0,x1,ini,fim,cor,seed,inv=False):   # telha ondulada leve, duas faces
    a,b=np.array(ini,float),np.array(fim,float); d=b-a; L=np.linalg.norm(d); d/=L; n=np.array([-d[1],d[0]]); n=n if n[1]>0 else -n; nu=int((x1-x0)/.177*9); c0=lin(cor); fh=1.05; k=int((x1-x0)/fh)+1
    for lado in(1,-1):
        vs=[];cs=[]
        for i in range(nu+1):
            for j in range(9):
                x=x0+(x1-x0)*i/nu; s=L*j/8; e=.006*(int((x-x0)/fh)%2)+.004*dn((x*.7,s*.6,seed)); o=.026*math.sin(x/.177*2*pi)+e+(.0 if lado>0 else -.008); y,z=a+d*s+n*(o+.03); vs.append((x,y,z)); f_=max(0,-math.sin(x/.177*2*pi)); mu=min(1,max(0,f_*.7+.9*dn((x*3,s*2,seed))-.20)); cs.append((c0*(.86+.16*(int((x-x0)/fh)%2))*(1+.18*dn((x*5,s*1.5,1)))*(1-.62*mu)+lin('#3b3f2e')*.62*mu)*(1 if lado>0 else .7))
        f=[(i*9+j,(i+1)*9+j,(i+1)*9+j+1,i*9+j+1) for i in range(nu) for j in range(8)]; cima=(lado>0)!=(d[0]<0); p.add(vs,f if cima else [t[::-1] for t in f],'cimento_rua',np.clip(cs,0,1),None,True,0)
def roseta(p,c,R,cor,seed=1,n=16,sobe=.5):   # suculenta: folha gorda em espiral
    q=random.Random(seed); c=np.array(c,float)
    for i in range(n):
        t=i*2.399; k=1-i/n; l=R*(.35+.75*k); w=l*.42; el=(1-k)*1.15+.15*sobe; d=np.array([math.cos(t)*math.cos(el),math.sin(t)*math.cos(el),math.sin(el)]); s=np.array([-math.sin(t),math.cos(t),0]); up=np.cross(d,s)*-1; up=up if up[2]>0 else -up; cc=lin(cor)*q.uniform(.85,1.1)
        P=lambda u,v:c+d*l*u+s*w*(2*v-1)*math.sin(pi*min(.97,.16+.80*u))**.7+up*(.10*l*math.sin(pi*u)*(1-(2*v-1)**2)+.05*l*u*u); vs=[P(a/4,b/3) for a in range(5) for b in range(4)]; cs=[cc*(1-.0*a)+(lin('#b06a5a')*.5 if a==4 else 0) for a in range(5) for b in range(4)]; f=[(a*4+b,(a+1)*4+b,(a+1)*4+b+1,a*4+b+1) for a in range(4) for b in range(3)]; p.add(vs,f,'folha' if 0 else 'casca',np.clip(cs,0,1),None,True,0); p.add([v-up*.004 for v in vs],[t_[::-1] for t_ in f],'casca',np.clip(np.array(cs)*.7,0,1),None,True,0)
def folha_papel(p,W,w,h,cor,seed=1,curl=.006):   # papel preso: W(u,v,d)->ponto, u e v em metros a partir do centro
    gr(p,lambda u,v:W(w*(u-.5),h*(.5-v),.0012+curl*(abs(2*u-1)**3)*v+.001*dn((u*3,v*3,seed))),16,10,'casca',cor,suja=0); return lambda u,v:W(u,v,.0022+curl*(abs(2*u/w)**3)*(.5-v/h)+.001*dn(((u/w+.5)*3,(.5-v/h)*3,seed)))   # onde a tinta assenta
def veste_cor(nome,mol,abre,h,pinos,LN,xc,mat,cor,p,**k):   # roupa no molde, com cor pintada por cor(u,v,costas)
    R,pin,A=veste(nome,mol,abre,h,pinos,lambda u:LN(xc+u),lambda u,v,l:(u/.5,v/.5),p,**k); b=p.b[-1]; F=len(b[1])//2; n=len(R); tr=np.zeros(n)
    for f in b[1][F:]: tr[list(f)]=1
    for f in b[1][:F]: tr[list(f)]=0
    p.b[-1]=(b[0],b[1],mat,np.array([lin(cor(*A[i],tr[i])) if isinstance(cor(*A[i],tr[i]),str) else cor(*A[i],tr[i]) for i in range(n)]))+tuple(b[4:]); return R
