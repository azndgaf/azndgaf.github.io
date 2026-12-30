"""As seis poses paradas de cada um. Ângulos em graus; r = direita dele. poses.py ele|ela [pose,...]"""
from vivo import *; from scipy.spatial.transform import Rotation as Ro; import time
def mist(A,B,t): d=Ro.from_matrix(A.T@B).as_rotvec(); return A@Ro.from_rotvec(d*t).as_matrix()
def eul(y,x,z): return RY(y*G)@RX(x*G)@RZ(z*G)
def tronco(C,p,dy=0.,dt=None):
    """p: quadril (yaw, tomba p/ frente, inclina: + sobe a esquerda), peito, cabeca, desl (x,z do quadril), pes"""
    d=dict(p); 
    if dt: d.update({k:[a+b for a,b in zip(d[k],v)] for k,v in dt.items() if k in d})
    n=len(C.nomes); Gs=np.repeat(np.eye(3)[None],n,0); ix=C.ix; Gp=eul(*d['quadril']); Gc=eul(*d['peito']); Gh=eul(*d['cabeca']); Gs[0]=Gp
    for i,t in enumerate((.12,.32,.55,.80,1.)): Gs[ix[f'spine_0{i+1}']]=mist(Gp,Gc,t)
    Gs[ix['neck_01']]=mist(Gc,Gh,.35); Gs[ix['neck_02']]=mist(Gc,Gh,.65); Gs[ix['head']]=Gh
    for s,k in(('l',1),('r',-1)): u=d.get('ombro_'+s,(0,0)); Gs[ix['clavicle_'+s]]=Gc@RZ(k*u[0]*G)@RY(-k*u[1]*G)       # sobe, vem para a frente
    for s in 'lr':
        for x in C.nomes:
            if x.endswith('_'+s) and any(k in x for k in('upperarm','lowerarm','hand','thumb','index','middle','ring','pinky')): Gs[ix[x]]=Gs[ix['clavicle_'+s]]
    pes=d['pes']; J=C.J; y0=J[ix['foot_r']][1]
    def alvos(P0):
        O=C.fk(Gs,P0); r={}
        for s in 'lr':
            q=pes[s]; yaw=q[2]*G; c=(q[3] if len(q)>3 else 0)*G; pe=J[ix['ball_'+s]]-J[ix['foot_'+s]]; L=np.hypot(pe[0],pe[2]); h=J[ix['foot_'+s]][1]-J[ix['ball_'+s]][1]
            if 'fixo' in p and s in p['fixo']: a,Rf=p['fixo'][s]; r[s]=(np.array(a,float),yaw,c,Rf); continue
            fr=np.array([np.sin(yaw),0,np.cos(yaw)]); bola=np.array([q[0],0,q[1]])+fr*L; bola[1]=J[ix['ball_'+s]][1]; r[s]=(bola-fr*(L*np.cos(c)-h*np.sin(c))+np.array([0,h*np.cos(c)+L*np.sin(c),0]),yaw,c,None)
        return O,r
    P0=np.array([d['desl'][0],1.0*J[0][1],d['desl'][1]]); ap=p['peso']; ext=p.get('ext',.9965)
    for _ in range(30):
        O,r=alvos(P0); D=O[ix['thigh_'+ap]]-r[ap][0]; P0[1]+=np.sqrt(max((ext*sum(C.L))**2-D[0]**2-D[2]**2,.01))-D[1]
    P0[1]+=dy; O,r=alvos(P0); info={}
    for s in 'lr': a,yaw,c,Rf=r[s]; info[s]=C.perna(Gs,O,s,a,yaw+(p.get('joelho_'+s,0)*G),c if Rf is None else Rf,polo=None,ponta=0)
    for s in 'lr':
        a,yaw,c,Rf=r[s]; pe0=J[ix['ball_'+s]]-J[ix['foot_'+s]]; y_=np.arctan2(pe0[0],pe0[2]); Gs[ix['foot_'+s]]=RY(yaw)@RX(c if Rf is None else Rf)@RY(-y_); Gs[ix['ball_'+s]]=RY(yaw)@RX(0 if Rf is None else Rf)@RY(-y_)
    return Gs,C.fk(Gs,P0),info
# ---- mãos: cada jeito diz onde, para onde e o que encosta. Referência = osso que a carrega
EXTRA={}
P_SOLTA=dict(no=(24,28,34,40),meio=(30,36,42,46),ponta=(18,22,26,28))
TRAVA=np.r_[np.ones(6),np.tile([2.5,4,2.5,2.5],4),np.ones(2),np.full(5,2.),2,1,1,1]; FIXA=np.r_[np.full(3,3.5),np.full(3,3.),np.tile([6,4,6,6],4),np.ones(2),np.full(5,2.2),6,1,1,1]; PINCA=np.r_[np.full(3,1.9),np.full(3,1.7),np.tile([1,2,1,1],4),np.ones(7),2.4,1,1,1]
def caixa(a,b): X=np.array([[x,y,z] for x in(a[0],b[0]) for y in(a[1],b[1]) for z in(a[2],b[2])],float); F=np.array([[0,1,3],[0,3,2],[4,6,7],[4,7,5],[0,4,5],[0,5,1],[2,3,7],[2,7,6],[0,2,6],[0,6,4],[1,5,7],[1,7,3]]); return X,F
def jeito(C,nome,s,Gs,O):
    ix=C.ix; k=1 if s=='l' else -1; Gp=Gs[0]; Gc=Gs[ix['spine_05']]; e=1. if C.q=='ele' else .93; cr=O[0]+Gp@(np.array([0,C.cos,0])-C.J[0]); pc=lambda x,y,z:cr+Gp@(np.array([k*x,y,z])*e); v=lambda a:Gp@np.array([k*a[0],a[1],a[2]]); nk=O[ix['neck_01']]; pp=lambda x,y,z:nk+Gc@(np.array([k*x,y,z])*e); w=lambda a:Gc@np.array([k*a[0],a[1],a[2]])      # x + = para o lado da mão
    if nome=='bolso':          # dedos dentro, polegar para fora
        return dict(osso='thigh_'+s,f=v((-.05,-.985,.15)),p=v((-.93,.02,-.36)),H=pc(.196,-.105,.030),x0=pose((14,16,18,20),(16,18,20,22),(10,11,12,13),abre=(0,0,0,0),p2=(10,14)),px=FIXA,con={'palma_nos':(.6,.8),'palma_meio':(.4,.5),'middle_02':(.5,.5),'ring_02':(.5,.5)},dentro=1,swi=2.8)
    if nome=='cos':            # polegar enfiado no cós, dedos caídos por fora
        return dict(osso='pelvis',f=v((-.22,-.95,.22)),p=v((-.82,.05,-.57)),H=pc(.196,.004,.060),x0=pose((26,30,36,42),(34,40,46,52),(18,22,26,28),abre=(2,0,-1,-3),p2=(10,10)),px=FIXA,con={'index_02':(.6,.7),'middle_02':(.6,.7),'middle_03':(.5,.5),'ring_03':(.5,.5),'thumb_03':(.4,.8)},swi=2.7)
    if nome=='quadril':        # mão na cintura, dedos para a frente
        return dict(osso='pelvis',f=v((-.30,-.52,.80)),p=v((-.88,-.38,-.28)),H=pc(.200,.040,-.035),x0=pose((16,20,24,30),(22,26,30,34),(12,14,16,18),abre=(3,1,-2,-5),p2=(6,8)),px=FIXA,con={'palma_meio':(1.2,1.),'palma_nos':(1.2,1.),'tenar':(1.,.8),'index_03':(.8,.8),'middle_03':(.8,.8),'ring_03':(.8,.7),'thumb_03':(.6,.5)},swi=2.2)
    if nome=='cruza_baixo':    # braço de baixo: a mão entra entre o outro braço e a costela
        return dict(osso='spine_04',f=w((-.93,.16,-.34)),p=w((.32,-.05,-.94)),H=pp(-.045,-.335,.180),x0=pose((14,16,18,22),(18,20,22,24),(10,12,13,14),abre=(1,0,-1,-2),p2=(10,12)),px=TRAVA,con={'palma_nos':(.8,.7),'middle_02':(.6,.6),'middle_03':(.6,.6)},swi=.35)
    if nome=='cruza_cima':     # braço de cima: a mão pousa no outro braço
        o='r' if s=='l' else 'l'; E=O[ix['lowerarm_'+o]]; Sx=O[ix['upperarm_'+o]]; alvo=E+(Sx-E)*(.30 if C.q=='ele' else .40); f=un(w((-.95,.12,-.28))); return dict(osso='spine_04',f=f,p=w((.28,-.10,-.95)),H=alvo-f*(.118 if C.q=='ele' else .088)*e+w((0,.01,.075 if C.q=='ele' else .098)),nst=16,x0=pose((26,28,30,34),(26,30,32,36),(16,18,20,22),abre=(2,0,-2,-4),p2=(8,12)),px=FIXA,con={'palma_nos':(1.2,1.),'index_02':(1.,.8),'middle_02':(1.,.8),'ring_02':(1.,.8),'middle_03':(1.,1.),'index_03':(1.,1.),'ring_03':(1.,.8),'thumb_03':(.8,.7)},swi=.35)
    if nome=='cotovelo':       # a mão ampara o outro cotovelo
        o='r' if s=='l' else 'l'; E=O[ix['lowerarm_'+o]]; f=un(w((-.90,.20,.10))); p=w((.10,.72,-.55)); return dict(osso='spine_04',f=f,p=p,H=E-f*.085*e-un(p)*.055,x0=pose((20,24,28,34),(28,32,36,40),(18,20,22,24),abre=(3,1,-1,-4),p2=(10,14)),px=TRAVA,con={'palma_nos':(1.2,1.),'palma_meio':(1.,.7),'middle_02':(1.,.8),'ring_02':(1.,.8),'index_03':(.8,.8),'middle_03':(.8,.8),'thumb_03':(.8,.7)},swi=.25,viz=1)
    if nome=='fone':
        olho=O[ix['head']]+Gs[ix['head']]@np.array([0,.075,.09]); c=pp(*( (.02,-.235,.335) if C.q=='ele' else (.035,-.17,.33))); z=un(olho-c); x=np.array([-1.,0,0]); x=un(x-z*(x@z)); y=np.cross(z,x); A=np.stack([x,y,z],1); q=lambda a:A@np.array([-k*a[0],a[1],a[2]]); X,F=caixa((-.036,-.074,-.0043),(.036,.074,.0043)); P=X@A.T+c; EXTRA['x']=[('fone',np.c_[F,F[:,2]],P),('tela',np.array([[0,1,2,3]]),np.array([[-.033,-.070,.0045],[.033,-.070,.0045],[.033,.070,.0045],[-.033,.070,.0045]])@A.T+c)]
        return dict(osso='spine_05',f=q((-.62,.76,-.12)),p=q((.18,.10,.97)),H=c+q((.062,-.098,-.022)),x0=pose((26,30,36,44),(34,38,42,46),(18,20,22,24),abre=(3,1,-2,-5),p2=(12,18)),con={'index_03':(.8,1.),'middle_03':(1.,1.2),'ring_03':(1.,1.2),'pinky_03':(.6,.6),'palma_nos':(.8,.8),'thumb_03':(1.,1.4),'index_02':(.6,.5),'middle_02':(.6,.5)},extra=(P,F),so=1,swi=.15,h=.0025,ru=-1.,objeto=dict(nome='celular',P=P,F=F))
    if nome=='gola':           # segura a beira da jaqueta e ajeita
        a=(np.radians(38)); A=Gc@RY(k*a); c=pp(.070,-.205,.142 if C.q=='ele' else .150); X,F=caixa((-.013,-.075,-.0025),(.013,.075,.0025)); P=X@A.T+c; EXTRA.setdefault('x',[]).append(('jaqueta',np.c_[F,F[:,2]],P))
        return dict(osso='spine_05',f=w((-.52,.70,-.48)),p=w((-.45,-.62,-.64)),H=c+w((.080,-.070,.048)),x0=pose((42,46,50,54),(52,58,62,66),(28,30,32,34),abre=(0,0,0,0),p2=(12,18)),px=PINCA,con={'index_03':(1.,1.4),'middle_03':(1.,1.4),'thumb_03':(1.2,1.6),'ring_03':(.6,.5)},extra=(P,F),so=1,h=.0025,swi=.75,ru=.045,nst=14)

REFC=un(np.array([0,-.5,-1.]))
def ang_cotovelo(S,H,E,rv): n=un(H-S); a=rv-n*(n@rv); a=un(a); b=np.cross(n,a); r=E-S; return np.arctan2(r@b,r@a)
def acha_cotovelo(S,H,ang,bra,rv):
    u,f=bra; D=H-S; L=np.linalg.norm(D); n=D/L; L=min(L,(u+f)*.999); c=(u*u-f*f+L*L)/(2*L); h=np.sqrt(max(u*u-c*c,1e-9)); a=un(rv-n*(n@rv)); b=np.cross(n,a); return S+n*c+(a*np.cos(ang)+b*np.sin(ang))*h
def prende(C,Gs,O,s,r,osso):
    i=C.ix[osso]; S=O[C.ix['upperarm_'+s]]; return dict(osso=osso,H=Gs[i].T@(r['H']-O[i]),Rh=Gs[i].T@r['Rh'],ang=ang_cotovelo(S,r['H'],r['El'],Gs[C.ix['spine_05']]@REFC),dedos=r['dedos'])
def solta(C,Gs,O,s,b,dang=0.):
    i=C.ix[b['osso']]; H=O[i]+Gs[i]@b['H']; Rh=Gs[i]@b['Rh']; E=acha_cotovelo(O[C.ix['upperarm_'+s]],H,b['ang']+dang,C.bra,Gs[C.ix['spine_05']]@REFC); return C.braco(Gs,O,s,H,Rh,E,b['dedos'])
def campo_mao(C,Gs,O,s,H,sem,extra=None,dentro=0,h=.0055,so=0):
    V=C.folga(calca=.001 if dentro else .009,blusa=.010); P,T=C.malha(Gs,O,sem=sem,V=V); lado=1 if s=='l' else -1; H=np.array(H)
    X=None
    if extra is not None: X=extra
    if s=='l': P=P*[-1,1,1]; T=T[:,::-1]; H=H*[-1,1,1]; X=X and (X[0]*[-1,1,1],X[1][:,::-1])
    m=(.20,.24) if h>.004 else (.10,.17); lo,hi=H-np.array([m[0],m[1],m[0]]),H+m[1]; hi=lo+h*np.ceil((hi-lo)/h); k=((P>lo-.25)&(P<hi+.25)).all(1); T=T[k[T].any(1)]
    if X is None: return campo(P,T,lo,hi,h=h)
    g2=campo(*X,lo,hi,h=h); g1=campo(P,T,lo,lo+.008*np.ceil((hi-lo)/.008),h=.008); n=g2['g'].shape; Pq=np.stack(np.meshgrid(*[lo[i]+h*np.arange(n[i]) for i in range(3)],indexing='ij'),-1).reshape(-1,3); from scipy.ndimage import map_coordinates; g=map_coordinates(g1['g'],((Pq-lo)/.008).T,order=1,mode='nearest').reshape(n); return dict(g=np.minimum(g,g2['g']).astype(np.float32),g2=g2['g'],o=g2['o'],h=g2['h'])
def arma(C,p,bra=None,v=True):
    """resolve a pose parada inteira; devolve o corpo e como cada mão está presa"""
    Gs,O,inf=tronco(C,p); pres={}; feitos=[]
    for s in p.get('ordem','rl'):
        q=jeito(C,p['mao_'+s],s,Gs,O); outro='l' if s=='r' else 'r'; sem=(s,) if outro in feitos else ('l','r'); cp=campo_mao(C,Gs,O,s,q['H'],sem,q.get('extra'),q.get('dentro',0),q.get('h',.0055)); r=C.resolve_mao(s,Gs,cp,q['con'],q['x0'],q['f'],q['p'],q['H'],O[C.ix['upperarm_'+s]],marca=q.get('marca'),swi=q.get('swi',0),nst=q.get('nst',5),px=q.get('px'),ru=q.get('ru',.045),viz=1. if q.get('so') else 5.); pres[s]=prende(C,Gs,O,s,r,q['osso']); pres[s]['objeto']=q.get('objeto'); tw=solta(C,Gs,O,s,pres[s]); O=C.fk(Gs,O[0]); feitos.append(s)
        if v: print('   ',s,p['mao_'+s],'custo',round(r['custo'],1),'punho',r['punho'],'giro do antebraço',r['pron'],'falta',r['falta'],'mudou o punho',np.round((r['H']-q['H'])*1000).astype(int).tolist(),flush=True)
    return Gs,O,pres,inf
BASE_R=dict(peso='r',quadril=(6,-3,-6.5),peito=(2,2,3.5),desl=(-.055,-.005),pes=dict(r=(-.105,-.045,-14),l=(.135,.035,24)),ombro_r=(2,2),ombro_l=(4,3),joelho_l=6)
BASE_L=dict(peso='l',quadril=(-8,-4,7),peito=(-2,-2,-4),desl=(.06,.0),pes=dict(l=(.105,-.05,12),r=(-.15,.05,-30)),ombro_r=(3,0),ombro_l=(1,2),joelho_r=-6)
ELA_L=dict(peso='l',quadril=(-10,-5,8),peito=(-3,-3,-4.5),desl=(.062,.0),pes=dict(l=(.075,-.045,10),r=(-.13,.06,-26)),ombro_r=(3,0),ombro_l=(1,0),joelho_r=2)
ELA_R=dict(peso='r',quadril=(9,-5,-7.5),peito=(3,-2,4),desl=(-.060,.0),pes=dict(r=(-.075,-.045,-8),l=(.115,.085,20)),ombro_r=(1,1),ombro_l=(3,0),joelho_l=-2)
D=lambda b,**k:{**b,**k}
POSES=dict(ele=dict(
 bolsos=D(BASE_R,cabeca=(20,3,-2),mao_r='bolso',mao_l='bolso'),
 cos=D(BASE_L,cabeca=(-16,-2,3),mao_r='cos',mao_l='bolso'),
 bracos_cruzados=D(BASE_R,quadril=(4,-4,-5.5),peito=(0,-4,3),cabeca=(-12,1,3),desl=(-.05,-.005),ombro_r=(0,8),ombro_l=(0,8),mao_r='cruza_baixo',mao_l='cruza_cima',ordem='rl'),
 celular=D(BASE_L,cabeca=(-3,24,2),peito=(-4,5,-4),ombro_r=(1,6),mao_r='fone',mao_l='bolso'),
 jaqueta=D(BASE_R,quadril=(5,-2,-6),cabeca=(14,8,-3),ombro_r=(2,6),ombro_l=(3,6),mao_r='gola',mao_l='gola'),
 parede=dict(peso='l',quadril=(3,-9,5.5),peito=(2,-3,-3),cabeca=(26,6,-2),desl=(.03,0),pes=dict(l=(.075,.17,10),r=(-.10,-.1,-8)),ombro_r=(2,2),ombro_l=(2,2),mao_r='bolso',mao_l='cos',encosta='costas')),
 ela=dict(
 cos=D(ELA_L,cabeca=(-20,-1,5),mao_r='cos',mao_l='quadril'),
 bolso=D(ELA_R,cabeca=(18,2,-5),mao_r='bolso',mao_l='bolso'),
 bracos_cruzados=D(ELA_L,quadril=(-8,-4,7),peito=(0,-3,-4),cabeca=(12,0,-4),ombro_r=(0,8),ombro_l=(0,8),mao_l='cruza_baixo',mao_r='cruza_cima',ordem='lr'),
 celular=D(ELA_R,peito=(4,4,4),cabeca=(8,20,3),ombro_l=(1,4),ombro_r=(0,6),mao_l='fone',mao_r='cotovelo',ordem='lr'),
 jaqueta=D(ELA_L,cabeca=(-14,10,4),ombro_r=(2,6),mao_r='gola',mao_l='bolso'),
 parede=dict(peso='l',quadril=(8,-3,-6),peito=(10,-2,-9),cabeca=(26,2,4),desl=(-.02,0),pes=dict(l=(.135,-.01,14),r=(.245,.115,-6,38)),ombro_r=(2,6),ombro_l=(0,8),mao_l='cruza_baixo',mao_r='cruza_cima',ordem='lr',encosta='ombro')))
def parede(C,p):
    """acha a parede pelo corpo e, de costas, põe a sola nela"""
    Gs,O,_=tronco(C,p); P,_=C.malha(Gs,O,sem=('l','r'),V=C.folga(calca=.012,blusa=.012))
    if p['encosta']=='costas':
        y=P[:,1]; w=float(P[(y>.8)][:,2].min())+.004; a=np.radians(87); h=C.J[C.ix['foot_r']][1]+.016; p=dict(p,fixo={'r':((-.115,.40*C.V[:,1].max()/1.81,w+h*np.sin(a)),a)}); return p,('parede',np.array([[0,1,2,3]]),np.array([[-.9,-.02,w],[.9,-.02,w],[.9,2.05,w],[-.9,2.05,w]]))
    S=O[C.ix['upperarm_r']]; w=S[0]-.062; return p,('parede',np.array([[0,1,2,3]]),np.array([[w,-.02,-.8],[w,-.02,.8],[w,2.05,.8],[w,2.05,-.8]]))
if __name__=='__main__':
    q=sys.argv[1]; C=Corpo(q); ns=sys.argv[2].split(',') if len(sys.argv)>2 else list(POSES[q]); import pickle
    for n in ns:
        t=time.time(); p=POSES[q][n]; mu=None
        if 'encosta' in p: p,mu=parede(C,p)
        EXTRA.clear(); Gs,O,pr,inf=arma(C,p); ex=EXTRA.pop('x',[])+([mu] if mu else []); print(q,n,'joelho',{s:round(float(inf[s][1]),1) for s in inf},'estica',{s:round(float(inf[s][0]),3) for s in inf},round(time.time()-t),'s',flush=True); pickle.dump(dict(ordem=p.get('ordem','rl'),G=Gs,O=O,pres=pr,extra=ex,p=p,bolso=[s for s in 'lr' if POSES[q][n]['mao_'+s]=='bolso']),open(f'p_{q}_{n}.pkl','wb'))
