# Peças trocáveis da fileira. Cada função recebe onde, tamanho, cor e semente: chamou com outro número, saiu outra peça.
import sys,os; AF=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[AF,AF+'/..']; os.environ['PF_TEX']='/tmp/pf/fi'; import lib; import casas as CS; CS.X0['B']=0.; from coisas import *; import cv2
S='/tmp/pf/fi/'; ZL=2.80; YM=-2.60
for a in('/tmp/pf/ft/','/tmp/pf/tex/'):
    for f in os.listdir(a):
        if f.startswith('T_pf_') and not os.path.exists(S+f): os.symlink(a+f,S+f)
ESC.update(capa=.25,felpa_a=.25,felpa_b=.25,felpa_c=.25,rede=.25,rejunte=.25,folhaj=1.,oleo=1.,oleo_azul=1.)
def eixo(a,b,cortes=(),q=.016): e=sorted({a,b,*cortes}); o=[]; [o.extend(np.linspace(u,w,max(1,int((w-u)/q))+1)[:-1]) for u,w in zip(e,e[1:])]; return np.array(o+[b])
def lamina(p,nome,L,A,X,Z,pos,buraco=lambda x,z:False,ox=0.,oz=0.):
    G=np.load(S+f'alt_{nome}.npy').astype('f4'); h,w=G.shape; U,W=np.meshgrid(X,Z,indexing='ij'); H=cv2.remap(G,((U-ox)/L*(w-1)).astype('f4'),((A-W+oz)/A*(h-1)).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); vs=np.array([pos(x,z,a) for x,z,a in zip(U.ravel(),W.ravel(),H.ravel())]); n=len(Z); f=[];uv=[]; T=lambda i,j:((X[i]-ox)/L,(Z[j]-oz)/A)
    for i in range(len(X)-1):
        for j in range(n-1):
            if not buraco((X[i]+X[i+1])/2,(Z[j]+Z[j+1])/2): f.append((i*n+j,(i+1)*n+j,(i+1)*n+j+1,i*n+j+1)); uv.append([T(i,j),T(i+1,j),T(i+1,j+1),T(i,j+1)])
    a,b,c=(vs[f[0][k]] for k in(0,1,2)); p.add(vs,f,'c'+nome if nome[:4]!='chao' else nome,'#ffffff',uv,True,0)
def parede(p,nome,E,A,z0,vaos,y=0.,cor_vao='#a9a294',larg=3.7):   # parede com vão e a espessura dele
    X=eixo(E,E+larg,[E+q for v in vaos for q in v[:2]]); Z=eixo(z0 if z0 else -.03,z0+A-.05,[z0+q for v in vaos for q in v[2:]]); lamina(p,nome,larg,A,X,Z,lambda x,z,a:(x,y-a,z),lambda x,z:any(E+a<x<E+b and z0+c<z<z0+d for a,b,c,d in vaos),E,z0); requadro(p,E,z0,vaos,cor_vao,y)
def requadro(p,E,z0,vaos,cor,y=0.):
    for a,b,c,d in vaos:
        for x,s in((a,1),(b,-1)): gr(p,lambda u,v:(E+x+.0025*s*dn((x*9,v*14,1)),y+.15*u-.002,z0+c+(d-c)*v),4,30,'reboco',cor,suja=0)
        for z in((c,d) if c>.2 else(d,)): gr(p,lambda u,v:(E+a+(b-a)*u,y+.15*v-.002,z0+z),20,3,'reboco',cor,suja=0)
def peitoril(p,x,w,z,y=0.,cor='#a39e92'): bx(p,(x+w/2,y-.028,z-.020),(w+.17,.115,.040),'cimento',cor,.007,Rx(.05))
def com_vao(fn,x,w,z,h,*a,**k): B=CS.D['B']['janela']; CS.D['B']['janela']=[x,w,z-PI,h]; fn(*a,**k); CS.D['B']['janela']=B
def janela(p,pv,x,w,z,h,cor,aberta=()): com_vao(CS.janela_ferro,x,w,z,h,p,pv,'B',cor,aberta)
def fundo(p,x0,x1,z0,z1,cor,y=.20,ab=0.,prof=.75,n=9,cx='#1b1815'):   # o quarto atrás do vidro: cortina com prega que varia, e um fundo que não é preto
    for a_,b_,s in((x0,x0+(x1-x0)*(.5-ab/2),1),(x1,x0+(x1-x0)*(.5+ab/2),-1)): m=max(24,int(abs(b_-a_)*150)); gr(p,lambda u,v:(a_+(b_-a_)*u*(1+.03*math.sin(v*4)),y+.020*math.sin(u*abs(b_-a_)*n*6.28+.9*math.sin(u*7+s))*(.55+.45*v)+.006*dn((u*6,v*3,s)),z1-.02-(z1-z0-.0)*v),m,14,'pano',cor,suja=0)
    a,b,c,d=x0-.25,x1+.25,z0-.12,z1+.12; q=[((a,.155),(a,.155+prof)),((b,.155+prof),(b,.155)),((a,.155+prof),(b,.155+prof))]
    for u_,w_ in q: gr(p,lambda u,v:(u_[0]+(w_[0]-u_[0])*u,u_[1]+(w_[1]-u_[1])*u,c+(d-c)*v),4,4,'reboco',cx,suja=0)
    for z in(c,d): gr(p,lambda u,v:(a+(b-a)*u,.155+prof*v,z),4,4,'reboco',cx,suja=0)
def pilar(p,x,y,h,l=.17,m='reboco',cor='#8f8a7e',capa=True): bx(p,(x,y,h/2-.06),(l,l,h+.12),m,cor,.012); capa and bx(p,(x,y,h+.022),(l+.04,l+.04,.045),'cimento','#8d8778',.014)
def capa_muro(p,x,y0,y1,z,l=.19,cor='#8a8576'): gr(p,lambda u,v:(lambda q,y:(x+q[0]*l+.003*dn((y*5,q[1]*9,3)),y,z+q[1]+.006*dn((y*2.3,x,4))+.003*dn((y*11,q[0]*20,5))))([(-.5,-.002),(-.52,.030),(-.45,.040),(0,.052),(.45,.040),(.52,.030),(.5,-.002)][int(round(v*6))],y0+(y1-y0)*u),90,6,'cimento',cor)
def testa_laje(p,x0,x1,cor,seed,z0=2.662,z1=2.824,f=.057):
    def fn(u,v): x=x0+(x1-x0)*u; q=[(0,z0),(-f+.005,z0+.002),(-f,z0+.010),(-f,z1-.019),(-f+.007,z1-.008),(0,z1)][int(round(v*5))]; return (x,q[0]-(.004*dn((x*6,q[1]*18,seed))+.0028*(abs(((x/.62)%1)-.5)>.488))*(0<v<1),q[1]+.005*dn((x*3,2,seed)))
    gr(p,fn,200,5,'cimento',cor,suja=.6)
def barra(p,a,b,l,e,m,cor,bev=.001):   # ferro chato entre dois pontos no plano xz
    a,b=np.array(a,float),np.array(b,float); d=b-a; L=np.linalg.norm(d); bx(p,(a+b)/2,(L,e,l),m,cor,bev,Ry(-math.atan2(d[2],d[0])))
def quadro_ferro(p,W,w,z0,z1,cor,tb_=.030,m='ferro',Ra=None):   # moldura; W(u,z)->ponto
    Ra=np.eye(3) if Ra is None else Ra
    for u in(tb_/2,w-tb_/2): bx(p,W(u,(z0+z1)/2),(tb_,tb_,z1-z0),m,cor,.002,Ra)
    for z in(z0+tb_/2,z1-tb_/2): bx(p,W(w/2,z),(w-2*tb_+.004,tb_*.9,tb_),m,cor,.002,Ra)
def grade_losango(p,O,ang,w,z0,z1,cor,n,s=1):   # ferro chato em pé, faixa de losango no meio e bolinha
    Ra=Rz(ang); O=np.array(O,float); W=lambda u,z,y=0.:O+Ra@np.array([s*u,y,0])+np.array([0,0,z]); quadro_ferro(p,W,w,z0,z1,cor,.030,'ferro',Ra); g=(w-.06)/n; za,zb=z0+(z1-z0)*.42,z0+(z1-z0)*.58
    for z in(za,zb): bx(p,W(w/2,z),(w-.056,.018,.018),'ferro',cor,.0015,Ra)
    for i in range(1,n): u=.03+g*i; [bx(p,W(u,(a+b)/2),(.016,.006,b-a),'ferro',cor,.001,Ra) for a,b in((z0+.028,za-.007),(zb+.007,z1-.028))]
    for i in range(n):
        u=.03+g*(i+.5); zm=(za+zb)/2; h=(zb-za)/2-.008; [bx(p,W(u+a_*g/4,zm+b_*h/2),(math.hypot(g/2,h)-.002,.005,.013),'ferro',cor,.0008,Ra@Ry(-math.atan2(b_*h*-1*a_*-1*-1,g/2)*s)) for a_ in(-1,1) for b_ in(-1,1)]; tor(p,[(-.008,0),(-.006,.010),(0,.013),(.006,.010),(.008,0)],W(u,zm),tuple(Ra@np.array([0,1,0])),'ferro',cor,12)
    return W
def portao_chapa(p,O,ang,w,h,cor,s=1,hb=1.12,n=9,amassos=(),seed=1):   # chapa embaixo com vinco, tubo em cima; a chapa guarda a bolada
    Ra=Rz(ang); O=np.array(O,float); W=lambda u,z,y=0.:O+Ra@np.array([s*u,y,0])+np.array([0,0,z]); quadro_ferro(p,W,w,.05,h,cor,.040,'ferro',Ra); bx(p,W(w/2,hb),(w-.076,.034,.040),'ferro',cor,.002,Ra); m_=int((w-.08)/.0115); k_=int((hb-.09)/.0115); c0=lin(cor); vs=[];cs=[]
    for i in range(m_+1):
        for j in range(k_+1): u,z=.04+(w-.08)*i/m_,.09+(hb-.11)*j/k_; f=(u/.115)%1; y=-.006*(f<.12 or f>.88)+.0016*dn((u*3,z*3,seed))+sum(a*math.exp(-((u-x)**2+(z-q)**2)/r_**2) for x,q,r_,a in amassos); vs.append(W(u,z,y)); fe=max(0,.20-z)/.20*(.5+1.3*dn((u*9,z*9,seed))+.7*dn((u*31,z*31,seed)))+.9*max(0,sum(math.exp(-((u-x)**2+(z-q)**2)/(r_*.55)**2) for x,q,r_,_ in amassos)*.8+.5*dn((u*28,z*28,seed+3))-.55)+.35*math.exp(-min(f,1-f)/.03)*max(0,dn((u*3,z*8,seed+7))); fe=min(1,max(0,fe*1.5)); po_=.10*(.5+.5*dn((u*2,z*2,7))); c=c0*(1+.12*dn((u*2.5,z*1.2,2)))*(1-fe)+lin('#5a3322')*fe; cs.append(c*(1-po_)+lin('#8d8168')*po_)
    p.add(vs,[(i*(k_+1)+j,(i+1)*(k_+1)+j,(i+1)*(k_+1)+j+1,i*(k_+1)+j+1) for i in range(m_) for j in range(k_)],'casca',np.clip(cs,0,1))
    g=(w-.08)/n; [bx(p,W(.04+g*i,(hb+h-.02)/2),(.020,.020,h-hb-.05),'ferro',cor,.0015,Ra) for i in range(1,n)]; return W
def ondulada(p,x0,x1,ini,fim,cor,seed,m='cimento'):   # telha de fibrocimento, folha por folha, com musgo na onda de baixo
    r=random.Random(seed); d=np.array(fim)-np.array(ini); L=np.linalg.norm(d); d/=L; n=np.array([-d[1],d[0]]); lf=1.05; k=int(math.ceil((x1-x0)/lf)); w=(x1-x0)/k; c0=lin(cor)
    for i in range(k):
        a=r.gauss(0,.006); e=.004*i+r.uniform(0,.004); esc=r.uniform(.8,1.1); vs=[];cs=[]; N=84
        for lado in(0,1):
            for j in range(11):
                for q in range(N+1): u=q/N; x=x0+w*i-.03+(w+.06)*u; o=.026*math.sin(u*(w+.06)/.177*2*pi)+e-.007*lado; s=L*j/10+a*(u-.5)-.0; y,z=np.array(ini)+d*s+n*(o+.02); vs.append((x,y,z)); b=max(0,-math.sin(u*(w+.06)/.177*2*pi)); mu=min(1,max(0,b*.7+.9*dn((x*3,s*3,seed))-.25)); cs.append(c0*esc*(1+.15*dn((x*7,s*7,1)))*(1-.6*mu)+lin('#3f4430')*.6*mu)
        g=lambda l,j,q:l*11*(N+1)+j*(N+1)+q; f=[(g(0,j,q),g(0,j,q+1),g(0,j+1,q+1),g(0,j+1,q)) for j in range(10) for q in range(N)]+[(g(1,j,q),g(1,j+1,q),g(1,j+1,q+1),g(1,j,q+1)) for j in range(10) for q in range(N)]+[(g(0,0,q),g(1,0,q),g(1,0,q+1),g(0,0,q+1)) for q in range(N)]; p.add(vs,f,m,np.clip(cs,0,1),None,True,0)
def cadeira_fio(p,c,ang,cor,cano='#2a2c2e',seed=1):   # cadeira de fio: ferro redondo e macarrão esticado, dois fios já trocados por outra cor
    r=random.Random(seed); Ra=Rz(ang); W=lambda x,y,z:np.array(c)+Ra@np.array([x,y,z]); A=lambda t:(.25*math.sin(t),.25*math.cos(t))
    enc=[(-.23,-.17,.40)]+[(-.25*math.cos(t),.20+.10*math.sin(t)*.9,.42+.47*math.sin(t)) for t in np.linspace(.12,pi-.12,15)]+[(.23,-.17,.40)]; ass=[(-.23,-.19,.40),(-.24,0,.385),(-.22,.17,.375),(0,.215,.37),(.22,.17,.375),(.24,0,.385),(.23,-.19,.40),(0,-.23,.405)]
    tb(p,[W(*q) for q in curva(enc,3)],.0085,'ferro',cano,9); Q=curva(ass+[ass[0]],6); tb(p,[W(*q) for q in Q[:-1]],.0085,'ferro',cano,9,True)
    for s in(-1,1): tb(p,[W(*q) for q in curva([(s*.23,-.19,.40),(s*.235,-.215,.20),(s*.24,-.23,.012),(s*.24,-.10,.010),(s*.24,.16,.010),(s*.235,.21,.012),(s*.225,.18,.20),(s*.22,.16,.375)],4)],.0085,'ferro',cano,9)
    E=np.array(curva(enc,8)); E=E[(E[:,2]>.44)]; n=26
    for i in range(n):   # encosto: de cima para baixo, fio por fio
        x=-.215+.43*i/(n-1); q=E[np.argmin(np.abs(E[:,0]-x)-E[:,2]*.0+(E[:,2]<.5)*9*(abs(x)<.19))]; k=lin(cor if i not in(7,19) else '#c9c2ae')*r.uniform(.85,1.08); m=(x*1.0,.175,.385); tb(p,[W(*(np.array(q)*(1-t)+np.array(m)*t+np.array([0,.028*math.sin(pi*t),0]))) for t in np.linspace(0,1,8)],.0033,'casca',k,6)
    for i in range(24): y=-.20+.385*i/23; l=.225*(1-max(0,(y-.10)/.13)**2*.55); tb(p,[W(l*t,y,.392-.02*(y+.2)/.4-.018*(1-t*t)) for t in np.linspace(-1,1,9)],.0033,'casca',lin(cor if i!=11 else '#c9c2ae')*r.uniform(.85,1.08),6)
def saco(p,c,rot,cor,txt,seed):   # saco de papel de 50 kg, barrigudo, com a boca dobrada
    r=random.Random(seed); Ra=Rz(rot); L,l,h=.62,.42,.125
    def fn(u,v): a=2*pi*v; x=(u-.5)*L; e=max(.02,1-abs(2*u-1)**5); cx=math.copysign(abs(math.cos(a))**.55,math.cos(a)); cz=math.copysign(abs(math.sin(a))**.8,math.sin(a)); q=np.array([x,cx*l/2*(.90+.10*e),h/2+cz*h/2*e*(1+.10*dn((x*7,cx*3,seed)))]); q[2]=max(.002,q[2]+.006*dn((x*16,cx*9,seed))-.0045*max(0,1-abs(dn((x*13+cx*4,cx*7-x*5,seed+3)))*6)*e-.003*max(0,1-abs(dn((x*24,cx*13,seed+5)))*6)*e); return np.array(c)+Ra@q
    gr(p,fn,110,84,'capa',lin(cor)*4.2,suja=1.3); [tb(p,[fn(u_,v_/40)+0 for v_ in range(41)],.0016,'pano','#8d7f66',4) for u_ in(.035,.965)]; T=lambda u,w:np.array(c)+Ra@np.array([u,w,(lambda e,x:(lambda cx:h/2+max(0,1-cx**(2/.55))**.4*h/2*e*(1+.10*dn((x*7,math.copysign(cx,w)*3,seed)))+.006*dn((x*16,math.copysign(cx,w)*9,seed))+.0022)(min(1,abs(w)/(l/2*(.90+.10*e)))))(max(.02,1-abs(2*u/L)**5),u)]); letra(p,txt,(0,.05),.085,T,'casca','#7a2b22','archivo-black-400-normal',gasto=1.0,s=seed,passo=.012,larg=.42); letra(p,'50 kg',(0,-.06),.06,T,'casca','#2b2b2b','archivo-black-400-normal',gasto=1.0,s=seed+1,passo=.012)
def rodinha(p,c,R0,l,eixo_): tor(p,[(-l/2,R0*.55),(-l/2,R0*.86),(-l*.30,R0*.98),(0,R0),(l*.30,R0*.98),(l/2,R0*.86),(l/2,R0*.55),(l*.2,R0*.50),(l*.2,R0*.2),(l/2,R0*.18),(l/2,0)],c,eixo_,'casca','#232326',40); tor(p,[(-l/2-.001,0),(-l/2-.001,R0*.16),(-l*.22,R0*.2),(-l*.22,R0*.52),(-l/2,R0*.56)],c,eixo_,'ferro','#8a5a2c',32)
def carrinho(p,c,ang,cor='#8a6a2c',seed=1):   # carrinho de mão virado de frente, com crosta de massa
    Ra=Rz(ang); W=lambda x,y,z:np.array(c)+Ra@np.array([x,y,z])
    def ca(u,v): a=2*pi*u; k=.62+.38*min(1,v*1.25); sx=math.copysign(abs(math.cos(a))**.45,math.cos(a)); sy=math.copysign(abs(math.sin(a))**.45,math.sin(a)); q=(min(1,v*1.25)); return W(.02+sx*.40*k+(.07 if sx>0 else 0)*q,sy*.29*k,.34+.21*q+(.05*sx*q)+.004*dn((a*3,v*4,seed)))
    k0=len(p.b); gr(p,ca,72,14,'ferro',cor); v,f,m,cs,*rs=p.b[k0]; cs=np.array([lin(cor)*(1-t)+lin('#b0aca0')*t for t in(min(1,max(0,.35+1.1*dn((q[0]*6,q[1]*6,q[2]*6)))) for q in v)]); p.b[k0]=(v,f,m,np.clip(cs,0,1),*rs); ce=np.mean([ca(q/72,0.) for q in range(72)],0); gr(p,lambda u,w:ce+(ca(u,0.)-ce)*w,72,6,'cimento','#a9a598'); gr(p,lambda u,w:(lambda q:q+np.array([0,0,-.004+.060*(1-w**2.2)*(1+.6*dn((q[0]*9,q[1]*9,3)))]))(ce+(ca(u,.10)-np.array([0,0,ca(u,.10)[2]-ce[2]-.022])-ce)*w*1.0),72,12,'cimento','#a5a194')
    tb(p,[ca(i/72,1.) for i in range(72)],.008,'ferro',cor,8,True); rodinha(p,W(.66,0,.175),.175,.075,tuple(Ra@np.array([0,1,0])))
    for s in(-1,1): tb(p,[W(*q) for q in curva([(.66,s*.055,.175),(.40,s*.12,.30),(.0,s*.20,.335),(-.45,s*.25,.40),(-.86,s*.27,.50)],5)],.0145,'ferro','#4a4d4f',10); tb(p,[W(-.72,s*.262,.468),W(-.87,s*.272,.503)],.0185,'casca','#1d1e20',12); tb(p,[W(*q) for q in curva([(-.10,s*.205,.34),(-.22,s*.22,.10),(-.26,s*.22,.012),(-.36,s*.22,.012),(-.34,s*.235,.36)],5)],.012,'ferro','#4a4d4f',9)
def escada_mao(p,a,b,l,cor,n=9,seed=1):   # escada que ele mesmo pregou: caibro e ripa, um degrau trocado
    a,b=np.array(a,float),np.array(b,float); d=b-a; L=np.linalg.norm(d); d/=L; ax=math.atan2(d[1],d[2]); Ra=Rx(-ax); r=random.Random(seed)
    for s in(-1,1): bx(p,(a+b)/2+np.array([s*l/2,0,0]),(.045,.075,L),'madeira',lin(cor)*r.uniform(.85,1.05),.004,Ra)
    for i in range(n): c=a+d*(.22+(L-.4)*i/(n-1))+Ra@np.array([0,-.046,0]); bx(p,c,(l+.075+r.uniform(-.02,.02),.020,.060),'madeira',lin(cor if i!=4 else '#d0b88f')*r.uniform(.8,1.1),.003,Ra@Ry(r.gauss(0,.014))); [parafuso(p,c+Ra@np.array([s*l/2+e,-.0105,.006*e]),tuple(Ra@np.array([0,-1,0])),.0035,'#5a4a40') for s in(-1,1) for e in(-.01,.012)]
def pipa(p,O,u,w,cor,rabo,seed):   # pipa presa no fio: seda rasgada, vareta e rabiola
    O,u,w=(np.array(q,float) for q in(O,u,w)); P=lambda a,b:O+u*a+w*b; F=[(0,.24),(.21,.03),(0,-.22),(-.21,.03)]; k=14; vs=[];fs=[];cs=[]; n_=np.cross(u,w)
    for i in range(k+1):
        for j in range(k+1): s,t=i/k,j/k; q=(1-s)*(1-t)*np.array(F[0])+s*(1-t)*np.array(F[1])+s*t*np.array(F[2])+(1-s)*t*np.array(F[3]); vs.append(P(*q)+n_*(.012*dn((q[0]*12,q[1]*12,seed))+.02*(1-(q[0]/.21)**2))); cs.append(lin(cor[0] if q[0]*q[1]>=-.0004 else cor[1]))
    for i in range(k):
        for j in range(k):
            if dn((i*.31,j*.31,seed))<.42: fs.append((i*(k+1)+j,(i+1)*(k+1)+j,(i+1)*(k+1)+j+1,i*(k+1)+j+1))
    p.add(vs,fs,'casca',np.array(cs),suja=0); tb(p,[P(0,.24)+n_*.02,P(0,-.22)+n_*.02],.0018,'madeira','#b59a6a',5); tb(p,curva([P(-.21,.03),P(0,.075)+n_*.024,P(.21,.03)],6),.0015,'madeira','#b59a6a',5); Q=curva([P(0,-.22)]+[np.array(q,float) for q in rabo],9); tb(p,Q,.0009,'casca','#d9d5c8',4); r=random.Random(seed)
    for i in range(3,len(Q),2): c=np.array(Q[i]); a=r.uniform(0,6.28); d=np.array([math.cos(a),math.sin(a)*.6,-.5]); [p.add([c,c+s*d*.055+np.array([.006,0,.004]),c+s*d*.06-np.array([.006,0,.006])],[(0,1,2)],'casca',lin(cor[i%2])*r.uniform(.8,1.1),None,True,0) for s in(-1,1)]
def multicaixa(p,x,y,z,l,a,h,cor): bx(p,(x,y,z+h/2),(l,a,h),'casca',cor,.02)

# ---------- folha de verdade: borda curva, calha no meio, duas faces. Substitui a jiboia e o gerânio de coisas.py
def folhaj(p,b,dirz,L,w,cai,cel,seed,torce=0.,ny=24,nx=10,tint=1.,onda=.045,fecha_=.34,furo=False):
    q=random.Random(seed); d=np.array(dirz,float); d/=np.linalg.norm(d); s=np.cross(d,(0,0,1)); s=s/np.linalg.norm(s) if np.linalg.norm(s)>.05 else np.array([1.,0,0]); o=np.array(b,float); u0,v0=(cel%2)*.5,.5-(cel//2)*.5; T_=[(1-math.cos(pi*i/ny))/2 for i in range(ny+1)]; J=[math.sin(pi/2*(2*j/nx-1)) for j in range(nx+1)]; vs=[];uv=[]; ta=0; asp=q.uniform(-.05,.05)
    larg={0:lambda t:max(0,math.sin(pi*t**.60))**.58*(1.10-.34*t),3:lambda t:max(0,math.sin(pi*t**.95))**.50*(.62+.55*t)}[0 if cel<2 else 3]
    for i,t in enumerate(T_):
        dt=t-ta; ta=t; o=o+d*L*dt; d=d+np.array([0,0,-cai*dt*(.6+1.1*t)]); d/=np.linalg.norm(d); a=torce*t; e=np.cross(s,d); s2=s*math.cos(a)+e*math.sin(a); up=np.cross(s2,d); W=max(.0,larg(t))*w
        for v in J:
            lob=-.17*L*math.sin(pi*min(1,abs(v)))*0-.20*L*abs(v)**1.6*max(0,1-t/.42)**1.3 if cel<2 else 0     # os dois lóbulos passam para trás do cabo
            bo=onda*W*math.sin(t*(15 if cel<3 else 24)+v*2.5+seed)*abs(v)**2; vs.append(o+s2*v*W/2*(1+asp*math.sin(t*7+seed))+d*lob+up*(abs(v)**1.25*W*fecha_*.5+bo)); uv.append((u0+.5*(.5+.45*v*larg(t)/1.06),v0+.5*(.02+.96*((t+lob/L+.2)/1.2 if cel<2 else t))))
    n=nx+1; f=[(i*n+j,i*n+j+1,(i+1)*n+j+1,(i+1)*n+j) for i in range(ny) for j in range(nx)]
    if furo: c=q.randrange(5,ny-5)*nx+q.choice((1,nx-2)); f=[x for m,x in enumerate(f) if m not in(c,c+1,c+nx)]
    V_=np.array(vs); N_=np.zeros_like(V_)
    for t in f: a=np.cross(V_[t[1]]-V_[t[0]],V_[t[3]]-V_[t[0]]); N_[list(t)]+=a
    N_/=np.linalg.norm(N_,axis=1)[:,None]+1e-12; g=len(V_); f2=[tuple(x+g for x in t[::-1]) for t in f]; m_=lambda t:[uv[x%g] for x in t]; p.add(np.vstack([V_,V_-N_*.0006]),f+f2,'folhaj',np.vstack([np.full((g,3),min(1,tint)),np.full((g,3),1.)*np.array([.86,.92,.74])*tint]).clip(0,1),[m_(t) for t in f+f2],True,0)
def jiboia(p,c,z,ramos,seed):
    r=random.Random(seed)
    for P in ramos:
        Q=curva(P,9); tb(p,Q,[.0030+.0006*math.sin(i*1.7) for i in range(len(Q))],'folha','#7c8a45',7,suja=0)
        for i in range(1,len(Q),2):
            d=np.array([r.uniform(-1,1),r.uniform(-1.2,-.1),r.uniform(-.3,.5)]); e=Q[i]+d/np.linalg.norm(d)*.05; tb(p,curva([Q[i],(Q[i]+e)/2+np.array([0,0,.010]),e],4),.0015,'folha','#8a9550',6,suja=0); novo=i/len(Q); l=r.uniform(.075,.13)*(1.12-.35*novo); folhaj(p,e,(d[0]*.6,d[1]*.6,-.35),l,l*r.uniform(.70,.82),.9,int(r.random()<.38),seed*131+i*7+int(1e3*abs(P[1][0]))%97,r.uniform(-.5,.5),tint=r.uniform(.78,1.0),furo=r.random()<.16)
GER=[56,5]   # pontos na volta e anéis da folha: baixe longe do chão
def geranio(p,c,z,seed,flor='#c8262e',n=30):
    r=random.Random(seed)
    for _ in range(n):   # folha redonda de sete gomos, plissada, com o anel escuro
        a=r.uniform(0,6.28); q=r.uniform(.02,.13); h=r.uniform(.06,.24); t=np.array([c[0]+q*math.cos(a),c[1]+q*math.sin(a),z+h]); tb(p,curva([(c[0]+q*.25*math.cos(a),c[1]+q*.25*math.sin(a),z-.01),(c[0]+q*.6*math.cos(a),c[1]+q*.6*math.sin(a),z+h*.6),t],5),.0021,'folha','#7d8a4a',6,suja=0); R0=r.uniform(.022,.038); tl=np.array([math.cos(a)*.5,math.sin(a)*.5,1]); tl/=np.linalg.norm(tl); u=np.cross(tl,(0,1,.2)); u/=np.linalg.norm(u); w=np.cross(tl,u); M,K=GER; vs=[];uv=[]
        for k in range(K+1):
            for m in range(M+1): b=.30+(2*pi-.60)*m/M; ro=k/K; lo=1-.10*(1-abs(math.cos(b*3.5)))**2*ro-.02*abs(math.sin(b*14))*ro; vs.append(t+(u*math.sin(b)-w*math.cos(b))*R0*ro*lo+tl*(R0*(.30*ro**2+.055*ro*math.cos(b*7)))); uv.append((.0+.5*(.5+.47*ro*math.sin(b)),.0+.5*(.5-.47*ro*math.cos(b))))
        g=M+1; f=[(k*g+m,k*g+m+1,(k+1)*g+m+1,(k+1)*g+m) for k in range(K) for m in range(M)]; p.add(vs,f,'folhaj',np.full((len(vs),3),r.uniform(.72,1.)),[[uv[x] for x in q_] for q_ in f],True,0)
    for _ in range(5):
        a=r.uniform(0,6.28); q=r.uniform(.03,.10); t=np.array([c[0]+q*math.cos(a),c[1]+q*math.sin(a),z+r.uniform(.24,.33)]); tb(p,curva([(c[0],c[1],z),(c[0]+q*.5*math.cos(a),c[1]+q*.5*math.sin(a),z+.14),t],5),.002,'folha','#8a8a55',6,suja=0)
        for k in range(15):   # pétala de colher, não triângulo
            o=np.array([r.gauss(0,.013),r.gauss(0,.013),r.uniform(0,.018)]); cc=t+o; n_=o+np.array([0,0,.012]); n_/=np.linalg.norm(n_); u=np.cross(n_,(1,.1,.2)); u/=np.linalg.norm(u); w=np.cross(n_,u); vs=[];f=[]; g0=r.uniform(0,1.2)
            for j in range(5):
                g=j*1.2566+g0; e=u*math.cos(g)+w*math.sin(g); s=np.cross(n_,e); b=len(vs); vs+=[cc+e*x+s*y+n_*(.004*(x/.0125)**2+.0014*(abs(y)/.0045)) for x,y in((0,0),(.004,-.0020),(.008,-.0044),(.0112,-.0038),(.0128,-.0014),(.0128,.0014),(.0112,.0038),(.008,.0044),(.004,.0020))]; f.append(tuple(range(b,b+9)))
            p.add(vs,f,'folha',np.minimum(lin(flor)*r.uniform(.75,1.3),1),[[(.5,.5)]*9 for _ in f],True,0)
# ---------- azulejo assentado: peça a peça, cada uma no seu prumo; rejunte de verdade 1,6 mm atrás do esmalte
PERFIL=[(0,-.0052),(.0004,-.0064),(.0010,-.0070),(.0022,-.00738),(.0045,-.00726),(.010,-.0072)]
def azulejar(p,e,L_,H_,vaos,seed,lisos=(),faltam=(),p_=.1535,z_ini=.012):
    rz=random.Random(seed); X=eixo(e,e+L_,[e+q for v in vaos for q in v[:2]],.05); Z=eixo(-.03,H_+.03,[q for v in vaos for q in v[2:] if q],.05); nz=len(Z); ix=lambda i,j:i*nz+j
    vs=[(x,-.0054-.0005*dn((x*31,z*31,seed)) if not any(e+a<x<e+b and c<z<d for a,b,c,d in vaos) else -.0052,z) for x in X for z in Z]; cs=[lin('#ffffff')*(1-.45*max(0,1-z/.5)*(.6+.8*dn((x*4,z*4,2)))-.12*max(0,dn((x*2,z*2,5)))) for x in X for z in Z]
    p.add(vs,[(ix(i,j),ix(i+1,j),ix(i+1,j+1),ix(i,j+1)) for i in range(len(X)-1) for j in range(nz-1) if not any(a<(X[i]+X[i+1])/2-e<b and c<(Z[j]+Z[j+1])/2<d for a,b,c,d in vaos)],'rejunte',np.clip(cs,0,1),None,True,0)
    for i in range(int(L_/p_)+1):
        for j in range(int(H_/p_)+1):
            x0,x1=e+.005+i*p_,min(e+L_-.003,e+.005+i*p_+.150); z0,z1=z_ini+j*p_,min(H_,z_ini+j*p_+.150); cel=rz.randrange(8); tx,tz,dy=rz.gauss(0,.0052),rz.gauss(0,.0052),rz.gauss(0,.00035)
            if x1-x0<.02 or z1-z0<.02: continue
            if(i,j) in faltam:   # caiu: ficou a cama de massa com o risco da desempenadeira
                gr(p,lambda u,v:(x0-.002+(x1-x0+.004)*u,-.0056+.0050*min(1,9*min(u,1-u,v,1-v))-.0013*(math.sin(u*70+3*v)>.2),z0-.002+(z1-z0+.004)*v),40,14,'cimento','#a59f92',suja=0); continue
            u0,v0=(cel%4)*.25,(1-cel//4)*.5; P0=[(x0,x1,z0,z1)]
            for a,b,c,d in vaos:
                n_=[]
                for q in P0:
                    A_=(e+a,e+b,c,d)
                    if q[1]<=A_[0] or q[0]>=A_[1] or q[3]<=A_[2] or q[2]>=A_[3]: n_.append(q); continue
                    if q[0]<A_[0]: n_.append((q[0],A_[0]-.002,q[2],q[3]))
                    if q[1]>A_[1]: n_.append((A_[1]+.002,q[1],q[2],q[3]))
                    w0,w1=max(q[0],A_[0]),min(q[1],A_[1])
                    if q[2]<A_[2]: n_.append((w0,w1,q[2],A_[2]-.002))
                    if q[3]>A_[3]: n_.append((w0,w1,A_[3]+.002,q[3]))
                P0=n_
            for a,b,c,d in P0:
                if b-a<.022 or d-c<.022: continue
                xs=[(a+o,y) for o,y in PERFIL]+[(b-o,y) for o,y in PERFIL[::-1]]; zs=[(c+o,y) for o,y in PERFIL]+[(d-o,y) for o,y in PERFIL[::-1]]; N=len(xs); vs=[(x,max(yx,yz)+dy+tx*(x-(x0+.075))+tz*(z-(z0+.075)),z) for x,yx in xs for z,yz in zs]; f=[(m*N+k,(m+1)*N+k,(m+1)*N+k+1,m*N+k+1) for m in range(N-1) for k in range(N-1)]; T=lambda q:(u0+min(1,max(0,(vs[q][0]-x0)/.150))*.25,v0+min(1,max(0,(vs[q][2]-z0)/.150))*.5); li=(i,j) in lisos; s_=1-.10*max(0,1-(z0+.07)/.5)
                p.add(vs,f,'azul' if not li else 'cromo_verde','#ffffff' if li else lin('#ffffff')*s_*rz.uniform(.94,1),[[T(q) for q in t] for t in f],True,0)
ESP['cromo_verde']=dict(c=(.36,.45,.33),r=.06)
