"""rosto.py [uv|folhas] -> a pele do rosto e do pescoço. Base de cada região: ../regioes.json (Direção). O desenho por cima é daqui.
Prova na cabeça neutra CC0; a entrega é a folha projetada, que serve em qualquer rosto pelos pontos fixos."""
import numpy as np,cv2,sys,json,os; from ruido import *; from ruido import h3; from numba import njit,prange; from scipy.spatial import cKDTree
O='/tmp/pv/r/'; os.makedirs(O,exist_ok=True); A=os.path.dirname(os.path.abspath(__file__)); z=np.load('/tmp/pv/cabeca0.npz'); X,F,uv,N=[z[k] for k in('X','F','uv','N')]; RG=json.load(open(A+'/../regioes.json'))['regioes']
nor=lambda a:a/np.maximum(np.linalg.norm(a,axis=-1,keepdims=True),1e-9); g=lambda x,s:np.exp(-(x/s)**2)
PES=os.environ.get('PESSOA','molde')
# ---- a ficha de cada um. Tudo que é "dele" está aqui; o resto é igual para todo mundo
FICHA=dict(
 molde=dict(tom=.164,desl=0.,verm=1.,oleo=1.,olheira=1.,barba=dict(bigode=1.,queixo=1.,mandibula=1.,pescoco=1.),falha=.25,couro=0.,poro=1.,sarda=1.,marcas=[(-4.9,152.6,.10,2.2),(2.1,148.6,.075,2.)],esp=[(-3.6,149.,.17),(4.4,149.6,.14),(1.2,161.6,.15),(-5.6,153.4,.13)],cic=None,labio=(1.,1.)),
 # ELE 2: moreno escuro, cabeça raspada, bigode e cavanhaque, pele de quem trabalha no sol
 ele2=dict(tom=.275,desl=41.3,verm=.75,pelo=.965,oleo=1.22,olheira=.55,barba=dict(bigode=1.35,queixo=1.25,mandibula=.80,pescoco=.55),falha=.62,couro=1.,poro=1.10,sarda=.8,marcas=[(5.2,154.6,.11,2.0),(-2.2,149.4,.07,1.8),(3.0,162.6,.08,1.9)],esp=[(-4.8,150.6,.16),(-4.1,151.9,.12),(5.0,150.2,.13)],cic=((-3.0,148.3),(-3.9,147.2)),labio=(1.34,.82)),
 # ELE 3: claro, bochecha cheia que cora, barba cerrada
 ele3=dict(tom=.108,desl=87.9,verm=.62,pelo=.95,oleo=.95,olheira=.70,barba=dict(bigode=1.,queixo=1.2,mandibula=1.15,pescoco=.9),falha=.35,couro=.6,poro=1.15,sarda=.7,marcas=[(-5.4,151.2,.12,1.9),(4.2,156.1-1.4,.07,1.7),(1.1,146.9,.08,1.8)],esp=[(3.9,151.0,.15),(-1.8,162.4,.13),(-4.6,149.2,.14),(5.3,152.7,.11)],cic=((1.9,159.9),(2.7,160.5)),labio=(1.,1.)))[PES]
# medidas do PC (equipe/unreal.md, 30/12 20h16) e das fotos limpas, em cm: alturas, distância das pupilas, ponta do nariz e orelha na profundidade; boca = meia largura, lábio de cima, de baixo, quanto o canto cai
MED=dict(ele2=dict(olho=171.85,nariz=166.78,boca=164.65,queixo=160.3,pup=6.57,ponta=13.04,orelha=.94,labios=(2.5,1.28,1.0,.22)),ele3=dict(olho=165.74,nariz=160.73,boca=159.2,queixo=152.9,pup=6.50,ponta=13.27,orelha=-.5,labios=(2.80,.62,.66,-.10))).get(PES) if os.environ.get('ALVO','1')=='1' else None
_r0=ruido
def ruido(P,f,o,s): return _r0((np.asarray(P,'f4')+np.float32(FICHA['desl'])),f,o,s)      # cada pessoa cai noutro pedaço do ruído: nenhuma mancha se repete
def sm(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
T=np.r_[F[:,[0,1,2]],F[:,[0,2,3]]]
kF=X[N[:,1]<-.05]; kL=X[N[:,0]>.05]
def Fr(x,zz): d=np.hypot(kF[:,0]-x,kF[:,2]-zz); j=np.nonzero(d<.25)[0]; return kF[j[kF[j,1].argmin()]]
def La(px,py): y,zz=(px-450)/36-3,156+(575-py)/36; d=np.hypot(kL[:,1]-y,kL[:,2]-zz); j=np.nonzero(d<.35)[0]; return kL[j[kL[j,0].argmax()]]
OLHO,NARIZ,BOCA,QUEIXO,PUP=157.25,152.8,150.17,146.1,6.66
C=dict(testa=[(Fr(0,162),2.2),(Fr(3,161.8),2.),(Fr(4.6,161),1.6)],tempora=[(La(170,440),1.6)],palpebra=[(Fr(3.3,158.35),.75),(Fr(4.3,158),.6)],olheira=[(Fr(2.5,155.9),.75),(Fr(3.7,155.75),.75)],nariz=[(Fr(0,156.2),.95),(Fr(0,154.2),1.),(Fr(1.35,153.7),.7)],bochecha=[(Fr(4.4,154),1.6),(Fr(4.8,152),1.7),(La(190,640),1.9)],orelha=[(La(430,560),1.6),(La(395,680),1.)],queixo=[(Fr(0,147.6),1.6),(Fr(2,147.8),1.4)],bigode=[(Fr(1.4,151.6),.75),(Fr(0,151.6),.6),(Fr(2.6,151.),.7)],mandibula=[(La(210,810),2.),(La(310,750),1.8)])
def pega(*n): 
    for k in n:
        for r in RG:
            if k in r: return r
def soma(nome,pts): 
    if nome: C[nome]=pts
soma('pescoco_frente',[(La(262,1000),2.6),(La(300,1120),2.6),(Fr(0,142.),2.),(Fr(4.,141.5),2.2)]); soma('nuca',[(La(600,850),3.)]); soma('ombro',[(Fr(13.5,137.),3.)]); soma('peito',[(Fr(0,133.),4.2),(Fr(6,134),3.8),(Fr(11,131),3.6)]); soma('couro_',[(Fr(0,166.4),1.5),(La(330,200),3.4),(La(480,300),3.6),(La(520,480),2.6)])
RG['couro_']=dict(RG['testa'],mapa_melanina=RG['testa']['mapa_melanina']*.93,mapa_sangue=.13,oleo=.6,poro=.2,pelo=0,penugem=60)
R=[(k,RG[k],p) for k,p in C.items() if k in RG]; print('regiões:',[r[0] for r in R])
@njit(parallel=True,fastmath=True)
def ponto(P,s):
    """distância ao poro mais perto e número dele"""
    n=len(P); D=np.empty(n,np.float32); I=np.empty(n,np.float32)
    for q in prange(n):
        x,y,z=P[q,0],P[q,1],P[q,2]; i,j,k=int(np.floor(x)),int(np.floor(y)),int(np.floor(z)); a=9.;c=0.
        for u in range(i-1,i+2):
            for v in range(j-1,j+2):
                for w in range(k-1,k+2):
                    h=h3(u,v,w,s); d=(u+.12+.76*(h&1023)/1023.-x)**2+(v+.12+.76*((h>>10)&1023)/1023.-y)**2+(w+.12+.76*((h>>20)&1023)/1023.-z)**2
                    if d<a: a=d;c=((h>>7)&255)/255.
        D[q]=np.sqrt(a); I[q]=c
    return D,I
YN=float(Fr(0,154.1)[1]); YO=-4.1      # ponta do nariz e orelha (terço da frente)
if MED: _s=lambda a,b,c,d:(MED[a]-MED[b])/(c-d); S1,S2,S3=_s('olho','nariz',OLHO,NARIZ),_s('nariz','boca',NARIZ,BOCA),_s('boca','queixo',BOCA,QUEIXO); SX=MED['pup']/PUP; SY=(MED['ponta']-MED['orelha'])/(YO-YN); LB=(MED['labios'][0]/SX,MED['labios'][1]/S2,MED['labios'][2]/S3,MED['labios'][3]/S3); print('escala dele:',np.round([S1,S2,S3,SX,SY],2),'boca',np.round(LB,2))
else: LB=(3.08,.62,.92,.06)
def fis(P):
    """do molde para os centímetros de verdade da pessoa: poro e mancha não esticam"""
    if not MED: return P
    z_=P[:,2]; q=np.where(z_>NARIZ,(z_-NARIZ)*S1,np.where(z_>BOCA,(z_-NARIZ)*S2,np.where(z_>QUEIXO,(BOCA-NARIZ)*S2+(z_-BOCA)*S3,(BOCA-NARIZ)*S2+(QUEIXO-BOCA)*S3+(z_-QUEIXO)*SX)))+NARIZ; return np.stack([P[:,0]*SX,YN+(P[:,1]-YN)*SY,q],1).astype('f4')
def labio(P):
    """1 dentro do vermelhão. Arco do cupido em cima, cheio embaixo"""
    x=np.abs(P[:,0]); hw,up,dn,ca=LB; u=np.clip(x/hw,0,1.3); k=hw/3.08; linha=BOCA-.05+.10*g(x,.5*k)*min(up/.62,1.4)-ca*u**2+.03*np.sin(P[:,0]*2.1); cima=linha+(.93*up*np.clip(1-u**(2.1 if up<1 else 3.2),0,1)**(1 if up<1 else .9)+.11*up*g(x-.62*k,.32*k)-.21*up*g(x,.30*k)).clip(0); baixo=linha-(dn*np.clip(1-u**2.,0,1)**.85); d=np.minimum(cima-P[:,2],P[:,2]-baixo); return d*(u<1.02)-9*(u>=1.02),linha,u
MARCAS=[(Fr(a,b),c_,d_) for a,b,c_,d_ in FICHA['marcas']]      # pintas: ponto, raio, força
ESP=[(Fr(a,b),c_) for a,b,c_ in FICHA['esp']]; CIC=[Fr(*p) for p in FICHA['cic']] if FICHA['cic'] else None
def zonas(P): 
    q=np.c_[np.abs(P[:,0]),P[:,1:]]+.18*np.stack([ruido(P.astype('f4'),.9,2,300+i) for i in range(3)],1); W=[]; 
    for _,_,p in R: W.append(sum(np.exp(-(((q-c)**2).sum(1)/s**2)) for c,s in p)+1e-6*sum(1/(1+((q-c)**2).sum(1)) for c,s in p))
    W=np.stack(W,1); W=W/W.sum(1,keepdims=True); return W
def pinta(P,Nn):
    P=P.astype('f4'); m=len(P); W=zonas(P); Pf=fis(P); zf=Pf[:,2]; xf=Pf[:,0]; v=lambda c:sum(W[:,i]*r[c] for i,(k,r,_) in enumerate(R)); w={k:W[:,i] for i,(k,_,_) in enumerate(R)}; ze=np.zeros(m,'f4'); pe=w.get(pega('pescoco_frente','pescoco'),ze)
    n1,n2,n3,n4=ruido(Pf,.55,3,1),ruido(Pf,1.7,3,5),ruido(Pf,6.,2,9),ruido(Pf,3.2,3,7); x=P[:,0]; ax=np.abs(x); zz=P[:,2]; dl,lin,u=labio(P); frente=sm(.1,-.3,Nn[:,1])*(P[:,1]<-7); lb=sm(-.055,.055,dl+.030*n3)*frente
    na,bo,te,ol,pa=[w[k] for k in('nariz','bochecha','testa','olheira','palpebra')]; fb=FICHA['barba']; barba=sum(w.get(k,ze)*q for k,q in(('bigode',1.2*fb['bigode']),('queixo',fb['queixo']),('mandibula',.92*fb['mandibula']),('pescoco_frente',.34*fb['pescoco']*sm(140.5,145.5,zz))))*(1-lb)*sm(1.1,-1.1,zz-152.6-.35*ax-.7*n2-.5*n1); fl=ruido(Pf,.62,2,350)+.45*ruido(Pf,1.9,2,351); barba=np.clip(barba,0,1.2)*(1-FICHA['falha']*sm(.05,.75,fl)); couro=FICHA['couro']*sm(.10,.98,w['couro_']+(.30*n2+.16*n3+.16*n1)*sm(.02,.30,w['couro_']))**1.25*sm(.30,.06,w['orelha'])
    # ---- poro: cada lugar tem o seu tamanho, forma e direção
    por=v('poro')*FICHA['poro']; wp=np.stack([ruido(Pf,8.,2,31+i) for i in range(3)],1)*.03; q=Pf+wp; q1=q.copy(); q1[:,2]-=.24*bo*(zz-152.8); q1[:,2]+=.30*te*(zz-162.); q1[:,0]*=1-.18*te
    d1,i1=ponto((q1*8.6).astype('f4'),11); d2,i2=ponto((q*15.).astype('f4'),12); r1=.10+.20*por*(.55+.9*i1); r2=.12+.12*por*i2; p1=1-sm(r1*.35,r1*1.15,d1); p2=1-sm(r2*.3,r2*1.2,d2); lig=(1-lb)
    h=-lig*(p1*(.030+.120*por)*(.5+.8*i1)+p2*(.014+.036*por)*i2)
    # ---- malha fina entre os poros
    a1,c1=celula((q*np.array([13.,13.,13.+5*0],'f4')).astype('f4'),3); s1=1-sm(0,.30,a1); a2,c2=celula((q*27.).astype('f4'),4); s2=1-sm(0,.32,a2); fz=.5+.5*sm(-.6,.6,n4)
    h+=lig*(-(.024+.012*pe+.010*pa)*s1*fz-.014*s2+.010*(c1-.5))+.045*ruido(Pf,2.6,2,60)*lig*(1-.6*na)+.028*n3*lig
    # testa: linha fina e deitada, quase nada em repouso
    h-=te*.030*lig*(1-sm(0,.24,a2))*fz; t1=ruido(np.stack([xf*.28,zf*2.1+.30*n1+.05*ax,ze],1).astype('f4'),1.,2,70); h-=te*.045*(1-sm(0,.10,np.abs(t1))); t2=ruido(np.stack([xf*.9,zf*9.,ze],1).astype('f4'),1.,2,71); h-=te*.014*(1-sm(0,.25,np.abs(t2)))
    # pé de galinha e pálpebra: linhas que saem do canto do olho
    cx,cz=ax-5.0,zz-157.0; rr=np.hypot(cx,cz); an=np.arctan2(cz,cx); pg=sm(.1,.5,rr)*sm(2.3,.9,rr)*sm(1.5,.9,np.abs(an)); l1=ruido(np.stack([an*3.1,rr*.35,ze+3],1).astype('f4'),1.,2,72); h-=pg*.055*(1-sm(0,.16,np.abs(l1))); l2=ruido(np.stack([ax*1.1+zf*.4,zf*9.,ze+5],1).astype('f4'),1.,2,73); h-=(ol*.75+pa)*.030*(1-sm(0,.28,np.abs(l2)))
    # lábio: risco em pé, fundo, que abre em leque; meio seco
    vx=x*(1-.10*np.sign(zz-lin)*0); l3=ruido(np.stack([vx*5.2+.35*n2,(zz-lin)*.9,ze+7],1).astype('f4'),1.,2,74); l4=ruido(np.stack([vx*12.+.3*n2,(zz-lin)*1.6,ze+9],1).astype('f4'),1.,2,75); s3=1-sm(0,.20,np.abs(l3)); s4=1-sm(0,.30,np.abs(l4)); seco=lb*sm(-.1,.5,n4+.35*g(ax,1.4)-.2)*sm(.08,.35,np.abs(zz-lin))
    h+=lb*(-.085*s3*(.35+.65*fz)-.034*s4+.03*n3)+seco*.030*(c2>.62)*(1-s2); h+=.05*g(dl-.02,.055)*frente*(1-.5*lb)      # a beira do vermelhão sobe
    # pescoço: dois colares e a rede
    for k,(z0,a) in enumerate(((144.6,.20),(142.3,.15))): dz=zz-z0-.30*np.sin(x*.5+k)-.22*n1-.10*n2-.012*x*x; h-=pe*a*(.62*g(dz,.16)+.30*g(dz+.05*n3,.05)*sm(-.4,.5,n4)+.22*g(dz-.34-.1*n2,.10)*sm(-.2,.6,n2))*sm(7.5,4,ax)
    # ---- barba feita: a raiz aparece como ponto azulado por baixo da pele
    db,ib=ponto((q*8.6).astype('f4'),21); den=np.maximum(barba,couro*1.05); fio=(1-sm(.08,.19,db))*(.45+.55*sm(0,.5,den))*(ib<den*.97); h+=np.clip(den,0,1)*(.030*g(db-.20,.10)-.02*fio)
    # ================ mapas
    mel=v('mapa_melanina'); mel=.72*mel+.28*.76; san=v('mapa_sangue'); ole=v('oleo')*FICHA['oleo']
    moq=np.clip(n4*1.3,-1,1); mel=mel*(1+.09*n1+.075*n2+.045*n3)+.020*s1*lig+.05*na*p1+.05*te*n2
    sar=ruido(Pf,5.,2,320); mel+=.07*FICHA['sarda']*(bo+na)*sm(.35,.8,sar)*lig      # sarda de sol, miúda
    mel+=.09*FICHA['olheira']*ol*(.6+.4*n2)+.02*pa
    # sangue: mancha irregular, vaso fino, asa do nariz, pálpebra
    asa=g(np.hypot(ax-1.75,(zz-153.4)*.8),.55)*frente; ves=(1-sm(0,.055,np.abs(ruido(Pf+wp*3,2.4,3,330))))*sm(.1,.6,ruido(Pf,1.1,2,331)+.35)*np.clip(bo*.8+asa+na*.5,0,1)
    san=san*(1-(bo+.55*na+.3*asa)*(1-FICHA['verm'])*.55)*(1+.13*moq*(bo+na*.6+.5)+.07*n3+.10*n2)+.10*asa*(.8+.3*n2)*FICHA['verm']+.022*ves+.055*FICHA['verm']*bo*sm(.0,.7,n1*.6+.6*n2+.5*n4)+.03*g(dl+.12,.14)*frente
    lp=np.where(zz>lin,1,0); ml=RG['labio_cima']['mapa_melanina']*lp+RG['labio_baixo']['mapa_melanina']*(1-lp); sl=RG['labio_cima']['mapa_sangue']*lp+RG['labio_baixo']['mapa_sangue']*(1-lp)
    mel=mel*(1-lb)+lb*(ml*(np.where(zz>lin,FICHA['labio'][0],1+(FICHA['labio'][0]-1)*.9)-(1-FICHA['labio'][1])*g(ax,1.3)*g(zz-lin+.45,.42)*1.1)*(1+.14*n2+.06*n3)+.17*g(dl,.12)*(FICHA['labio'][0]**1.5)); san=san*(1-lb)+lb*(sl*.92*(1+.14*moq)+.012*s3-.07*seco); ole=ole*(1-lb)+lb*(.30+.55*g(zz-lin,.16)-.22*seco)
    ole=ole*(1+.18*n2+.10*n3)-.18*p1*lig-.05*s1*lig; ole+=.10*na*g(zz-154.1,.9)+.16*te*g(ax,2.6)*(.7+.5*n2)
    for c,r,f in MARCAS: d=np.linalg.norm(P-c,axis=1)*(1+.18*n3); k=1-sm(.65,1.05,d/r); mel=mel*(1-k)+k*(.62+.24*(f-1)); h+=k*.05
    for c,r in ESP: d=np.linalg.norm(P-c,axis=1)+.03*n3; k=g(d,r); san+=.13*k; mel+=.10*k; h=h*(1-.6*k)-.035*k
    som=np.clip(den,0,1)**1.6; vei=np.clip(.22*FICHA['olheira']*ol*(.6+.5*moq)+.10*pa+.17*som*(1+.35*n2)+.38*fio*(den>0),0,1)
    if 'tempora' in w: tv=ruido(Pf,.75,2,340); vei+=.20*w['tempora']*(1-sm(0,.045,np.abs(tv)))
    # sol: acima da gola queimou, embaixo não. A divisa é larga e torta
    gola=sm(132.8,138.6,zz+.9*n1+.035*ax*ax*.6-.5*np.abs(n2)); mel*=np.where(lb>.5,1,.84+.16*gola)
    if CIC: a,b=CIC; q_=np.clip((P-a)@(b-a)/((b-a)@(b-a)),0,1); dc=np.linalg.norm(P-a-q_[:,None]*(b-a)+.03*n3[:,None],axis=1); k=g(dc,.06); mel*=1-.38*k; fio=fio*(1-sm(.13,.07,dc)); vei*=1-.7*k; h=h*(1-.8*k)-.03*k
    cav=np.clip(lig*(p1*por*.9+.25*s1*fz)+lb*(.22*s3+.10*s4),0,1); pel=np.clip(den,0,1); po=np.clip(p1*por*1.2,0,1)
    return h.astype('f4'),np.stack([mel,san,np.full(m,.5)],1).clip(0,1),np.stack([ole,po,pel],1).clip(0,1),np.stack([vei,lb*0,lb*0],1).clip(0,1),np.stack([cav,lb,fio*np.clip(den*1.3,0,1)],1).clip(0,1)
def lote(P,Q,so=None): o=[pinta(P[i:i+1000000],nor(Q[i:i+1000000]))[:so] for i in range(0,len(P),1000000)]; return [np.concatenate(a) for a in zip(*o)]
def estende(H,M,ma,k):
    ke=np.ones((3,3),'u1')
    for _ in range(k):
        nm=cv2.dilate(ma,ke); no=(nm>0)&(ma==0); s=cv2.blur(ma.astype('f4'),(3,3)); hh=cv2.blur(H*ma,(3,3)); H[no]=hh[no]/s[no]
        for a in M: aa=cv2.blur(a.astype('f4')*ma[...,None],(3,3)); a[no]=(aa[no]/s[no][:,None]).clip(0,255)
        ma=nm
def grava(nome,r,yy,xx,o):
    H=np.zeros(r,'f4'); M=[np.zeros(r+(3,),'u1') for _ in range(4)]; H[yy,xx]=o[0]
    for a,v in zip(M,o[1:]): a[yy,xx]=(v*255+.5).astype('u1')
    ma=np.zeros(r,'u1'); ma[yy,xx]=1; estende(H,M,ma,10); cv2.imwrite(O+nome+'_relevo.png',((H+1)/2*65535).clip(0,65535).astype('u2'))
    for a,s in zip(M,('mse','opp','vul','ccl')): cv2.imwrite(f'{O}{nome}_{s}.png',a[...,::-1])
    return H,M
# ---- folhas projetadas. Frente: a mesma régua de prontos/gente/pele, só que mais comprida, até o peito
E=640/PUP      # ponta do nariz, frente da orelha; 96 px por cm
def reguaZ(zz): return 200+np.where(zz>NARIZ,1000+(OLHO-zz)/(OLHO-NARIZ)*450,np.where(zz>BOCA,1450+(NARIZ-zz)/(NARIZ-BOCA)*210,np.where(zz>QUEIXO,1660+(BOCA-zz)/(BOCA-QUEIXO)*440,2100+(QUEIXO-zz)*E)))
def projeta(P,vista): return np.stack([1024+P[:,0]*E if vista=='frente' else 200+(P[:,1]-YN)*930/(YO-YN),reguaZ(P[:,2])],1)
@njit(fastmath=True)
def rasterz(T,U,Z,W,H,ti,ba,zb):
    for t in range(len(T)):
        a,b,c=U[T[t,0]],U[T[t,1]],U[T[t,2]]; x0=max(int(min(a[0],b[0],c[0])-1),0);x1=min(int(max(a[0],b[0],c[0])+2),W);y0=max(int(min(a[1],b[1],c[1])-1),0);y1=min(int(max(a[1],b[1],c[1])+2),H); d=(b[1]-c[1])*(a[0]-c[0])+(c[0]-b[0])*(a[1]-c[1])
        if abs(d)<1e-9: continue
        for y in range(y0,y1):
            for x in range(x0,x1):
                p=((b[1]-c[1])*(x-c[0])+(c[0]-b[0])*(y-c[1]))/d; q=((c[1]-a[1])*(x-c[0])+(a[0]-c[0])*(y-c[1]))/d
                if p>=-.002 and q>=-.002 and p+q<=1.002:
                    zz=p*Z[T[t,0]]+q*Z[T[t,1]]+(1-p-q)*Z[T[t,2]]
                    if zz>zb[y,x]: zb[y,x]=zz; ti[y,x]=t; ba[y,x,0]=p; ba[y,x,1]=q
def enche(a,ma):      # o que a folha não vê ganha a cor de perto, borrada
    p=[(a.astype('f4')*ma[...,None],ma.astype('f4'))]
    while max(p[-1][1].shape)>1: x,m=p[-1]; s=(max(m.shape[1]//2,1),max(m.shape[0]//2,1)); p.append((cv2.resize(x,s,interpolation=3).reshape(s[1],s[0],-1),cv2.resize(m,s,interpolation=3)))
    x=(p[-1][0].reshape(1,1,-1))/np.maximum(p[-1][1].reshape(1,1),1e-6)[...,None]
    for y,m in p[-2::-1]: u=cv2.resize(x,(m.shape[1],m.shape[0]),interpolation=1).reshape(y.shape); x=np.where(m[...,None]>.02,y/np.maximum(m,1e-6)[...,None],u)
    return x
def relevo(v,H,mm):
    H=H.astype('f4'); cv2.imwrite(f'{O}{PES}_{v}_relevo.png',((H+1)/2*65535).clip(0,65535).astype('u2')); R_=np.empty(H.shape+(3,),'u1')
    for i in range(0,len(H),1024):
        a=max(i-1,0); S_=H[a:i+1025]; gx=(np.roll(S_,-1,1)-np.roll(S_,1,1))/(2*mm); gy=np.gradient(S_,axis=0)/mm; q=1/np.sqrt(gx**2+gy**2+1); n=np.stack([q,-gy*q,-gx*q],-1); R_[i:i+1024]=((n*.5+.5)*255+.5).clip(0,255)[i-a:i-a+1024]
    cv2.imwrite(f'{D_}T_{PES}_{v}_n.jpg',R_,[1,91])
def folha(v,k,cor_=True):
    W_,H_=2048*k,4096*k; U=(projeta(X,v)*k-.5).astype('f8'); s=dict(frente=-X[:,1],esq=X[:,0],dir=-X[:,0])[v]; fz_=dict(frente=-N[:,1],esq=N[:,0],dir=-N[:,0])[v]; Tk=T[fz_[T].max(1)>.02]; ti=np.full((H_,W_),-1,np.int32); ba=np.zeros((H_,W_,2),np.float32); zb=np.full((H_,W_),-1e9,np.float32); rasterz(Tk,U,s,W_,H_,ti,ba,zb); yy,xx=np.nonzero(ti>=0); b=ba[yy,xx]; q=Tk[ti[yy,xx]]; mi=lambda V:(V[q[:,0]]*b[:,:1]+V[q[:,1]]*b[:,1:]+V[q[:,2]]*(1-b.sum(1))[:,None]).astype('f4'); Pm,Nm=mi(X),mi(N); del ba,zb,b,q; o=lote(Pm,Nm,None if cor_ else 1); del Pm,Nm; assert all(np.isfinite(a).all() for a in o),'conta quebrada: não grava'; ma=(ti>=0); H=np.zeros((H_,W_),'f4'); H[yy,xx]=o[0]; H=enche(H[...,None],ma)[...,0]; mm=10/E/k
    if cor_: H=None
    if H is not None: relevo(v,H,mm)
    if not cor_: return
    o[1][:,2]=o[3][:,0]      # no rosto a espessura é da Unreal (mapa próprio dela); o azul do mse leva a veia
    for a,nm in zip((o[1],o[2],o[4]),('mse','opp','ccl')): A_=np.zeros((H_,W_,3),'f4'); A_[yy,xx]=a; A_=enche(A_,ma); A_=cv2.resize(A_,(2048,4096),interpolation=3) if k>1 else A_; cv2.imwrite(f'{D_}T_{PES}_{v}_{nm}.jpg',(A_*255+.5).clip(0,255).astype('u1')[...,::-1],[cv2.IMWRITE_JPEG_QUALITY,93,cv2.IMWRITE_JPEG_SAMPLING_FACTOR,cv2.IMWRITE_JPEG_SAMPLING_FACTOR_444])
    print(v,len(yy),flush=True)
D_=A+f'/../{PES}/' if MED or PES=='molde' else f'/tmp/pv/r/prova_{PES}/'
if __name__=='__main__' and sys.argv[1]=='folhas':
    os.makedirs(D_,exist_ok=True); folha('frente',1); folha('frente',2,False); [(folha(l_,1),folha(l_,2,False)) for l_ in('esq','dir')]
elif __name__=='__main__':
    U=np.r_[uv[:,[0,1,2]],uv[:,[0,2,3]]]; tile=np.floor(U.mean(1)).astype(int); r=int(sys.argv[2]) if len(sys.argv)>2 else 4096
    for t in((0,0),(0,2)):
        k=(tile==t).all(1)&(X[T][:,:,2].min(1)>138.2); Tk=T[k]; Up=U[k]-np.array(t); ar=np.linalg.norm(np.cross(X[Tk[:,1]]-X[Tk[:,0]],X[Tk[:,2]]-X[Tk[:,0]]),axis=1).sum(); a=Up; au=np.abs((a[:,1,0]-a[:,0,0])*(a[:,2,1]-a[:,0,1])-(a[:,1,1]-a[:,0,1])*(a[:,2,0]-a[:,0,0])).sum(); print(t,'cm por tile',np.sqrt(ar/au).round(1),'x',X[Tk].mean((0,1)).round(1))
        Up=np.stack([Up[...,0]*r-.5,(1-Up[...,1])*r-.5],-1); ti=np.full((r,r),-1,np.int32); ba=np.zeros((r,r,2),np.float32); raster(Tk,Up,r,ti,ba); yy,xx=np.nonzero(ti>=0); b=ba[yy,xx]; q=Tk[ti[yy,xx]]; mi=lambda V:(V[q[:,0]]*b[:,:1]+V[q[:,1]]*b[:,1:]+V[q[:,2]]*(1-b.sum(1))[:,None]).astype('f4'); o=lote(mi(X),mi(N)); print(len(yy),'relevo',o[0].min().round(3),o[0].max().round(3)); grava(f'cab{t[1]}',(r,r),yy,xx,o)
