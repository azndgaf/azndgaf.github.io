"""rosto.py [uv|folhas] -> a pele do rosto e do pescoço. Base de cada região: ../regioes.json (Direção). O desenho por cima é daqui.
Prova na cabeça neutra CC0; a entrega é a folha projetada, que serve em qualquer rosto pelos pontos fixos."""
import numpy as np,cv2,sys,json,os; from ruido import *; from ruido import h3; from numba import njit,prange; from scipy.spatial import cKDTree
O='/tmp/pv/r/'; os.makedirs(O,exist_ok=True); A=os.path.dirname(os.path.abspath(__file__)); z=np.load('/tmp/pv/cabeca0.npz'); X,F,uv,N=[z[k] for k in('X','F','uv','N')]; RG=json.load(open(A+'/../regioes.json'))['regioes']
nor=lambda a:a/np.maximum(np.linalg.norm(a,axis=-1,keepdims=True),1e-9); g=lambda x,s:np.exp(-(x/s)**2)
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
soma(pega('pescoco_frente','pescoco'),[(La(262,1000),2.6),(La(300,1120),3.)]); 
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
def labio(P):
    """1 dentro do vermelhão. Arco do cupido em cima, cheio embaixo"""
    x=np.abs(P[:,0]); u=np.clip(x/3.08,0,1.3); linha=BOCA-.05+.10*g(x,.5)-.06*u**2+.03*np.sin(P[:,0]*2.1); cima=linha+(.60*(1-u**2.1)+.07*g(x-.62,.32)-.13*g(x,.30)).clip(0); baixo=linha-(.92*(1-u**2.0)**.85 if False else .92*np.clip(1-u**2.,0,1)**.85); d=np.minimum(cima-P[:,2],P[:,2]-baixo); fr=sm(-.2,-.5,P[:,1]*0+-.6); return d*(u<1.02)-9*(u>=1.02),linha,u
MARCAS=[(Fr(-4.9,152.6),.10,2.2),(Fr(2.1,148.6),.075,2.),(La(300,560),.11,2.1),(La(330,960),.13,2.)]      # pintas: ponto, raio, força
ESP=[(Fr(-3.6,149.),.17),(Fr(4.4,149.6),.14),(Fr(1.2,161.6),.15),(Fr(-5.6,153.4),.13),(La(240,790),.16)]        # marca de espinha antiga: vermelha e lisa
def zonas(P): 
    q=np.c_[np.abs(P[:,0]),P[:,1:]]+.18*np.stack([ruido(P.astype('f4'),.9,2,300+i) for i in range(3)],1); W=[]; 
    for _,_,p in R: W.append(sum(np.exp(-(((q-c)**2).sum(1)/s**2)) for c,s in p)+1e-6*sum(1/(1+((q-c)**2).sum(1)) for c,s in p))
    W=np.stack(W,1); W=W**1.15; return W/W.sum(1,keepdims=True)
def pinta(P,Nn):
    P=P.astype('f4'); m=len(P); W=zonas(P); v=lambda c:sum(W[:,i]*r[c] for i,(k,r,_) in enumerate(R)); w={k:W[:,i] for i,(k,_,_) in enumerate(R)}; ze=np.zeros(m,'f4'); pe=w.get(pega('pescoco_frente','pescoco'),ze)
    n1,n2,n3,n4=ruido(P,.55,3,1),ruido(P,1.7,3,5),ruido(P,6.,2,9),ruido(P,3.2,3,7); x=P[:,0]; ax=np.abs(x); zz=P[:,2]; dl,lin,u=labio(P); frente=sm(.1,-.3,Nn[:,1])*(P[:,1]<-7); lb=sm(-.055,.055,dl+.030*n3)*frente
    na,bo,te,ol,pa=[w[k] for k in('nariz','bochecha','testa','olheira','palpebra')]; barba=np.clip(v('pelo')/45,0,1.15)*(1-lb)*sm(.4,-.4,zz-153.3-.6*n2+2.2*g(ax,1.2)*0)
    # ---- poro: cada lugar tem o seu tamanho, forma e direção
    por=v('poro'); wp=np.stack([ruido(P,8.,2,31+i) for i in range(3)],1)*.03; q=P+wp; q1=q.copy(); q1[:,2]*=1-.24*bo-.0*na; q1[:,2]*=1+.30*te; q1[:,0]*=1-.18*te
    d1,i1=ponto((q1*8.6).astype('f4'),11); d2,i2=ponto((q*15.).astype('f4'),12); r1=.10+.20*por*(.55+.9*i1); r2=.12+.12*por*i2; p1=1-sm(r1*.35,r1*1.15,d1); p2=1-sm(r2*.3,r2*1.2,d2); lig=(1-lb)
    h=-lig*(p1*(.030+.120*por)*(.5+.8*i1)+p2*(.014+.036*por)*i2)
    # ---- malha fina entre os poros
    a1,c1=celula((q*np.array([13.,13.,13.+5*0],'f4')).astype('f4'),3); s1=1-sm(0,.30,a1); a2,c2=celula((q*27.).astype('f4'),4); s2=1-sm(0,.32,a2); fz=.5+.5*sm(-.6,.6,n4)
    h+=lig*(-(.024+.012*pe+.010*pa)*s1*fz-.014*s2+.010*(c1-.5))+.045*ruido(P,2.6,2,60)*lig*(1-.6*na)+.028*n3*lig
    # testa: linha fina e deitada, quase nada em repouso
    t1=ruido(np.stack([x*.28,zz*2.1+.30*n1+.05*ax,ze],1).astype('f4'),1.,2,70); h-=te*.045*(1-sm(0,.10,np.abs(t1))); t2=ruido(np.stack([x*.9,zz*9.,ze],1).astype('f4'),1.,2,71); h-=te*.014*(1-sm(0,.25,np.abs(t2)))
    # pé de galinha e pálpebra: linhas que saem do canto do olho
    cx,cz=ax-5.0,zz-157.0; rr=np.hypot(cx,cz); an=np.arctan2(cz,cx); pg=sm(.1,.5,rr)*sm(2.3,.9,rr)*sm(1.5,.9,np.abs(an)); l1=ruido(np.stack([an*3.1,rr*.35,ze+3],1).astype('f4'),1.,2,72); h-=pg*.055*(1-sm(0,.16,np.abs(l1))); l2=ruido(np.stack([ax*1.1+zz*.4,zz*9.,ze+5],1).astype('f4'),1.,2,73); h-=(ol*.75+pa)*.030*(1-sm(0,.28,np.abs(l2)))
    # lábio: risco em pé, fundo, que abre em leque; meio seco
    vx=x*(1-.10*np.sign(zz-lin)*0); l3=ruido(np.stack([vx*5.2+.35*n2,(zz-lin)*.9,ze+7],1).astype('f4'),1.,2,74); l4=ruido(np.stack([vx*12.+.3*n2,(zz-lin)*1.6,ze+9],1).astype('f4'),1.,2,75); s3=1-sm(0,.20,np.abs(l3)); s4=1-sm(0,.30,np.abs(l4)); seco=lb*sm(-.1,.5,n4+.35*g(ax,1.4)-.2)*sm(.08,.35,np.abs(zz-lin))
    h+=lb*(-.085*s3*(.35+.65*fz)-.034*s4+.03*n3)+seco*.030*(c2>.62)*(1-s2); h+=.05*g(dl-.02,.055)*frente*(1-.5*lb)      # a beira do vermelhão sobe
    # pescoço: dois colares e a rede
    for k,(z0,a) in enumerate(((144.6,.20),(142.3,.15))): dz=zz-z0-.30*np.sin(x*.5+k)-.22*n1-.10*n2-.012*x*x; h-=pe*a*(.62*g(dz,.16)+.30*g(dz+.05*n3,.05)*sm(-.4,.5,n4)+.22*g(dz-.34-.1*n2,.10)*sm(-.2,.6,n2))*sm(7.5,4,ax)
    # ---- barba feita: a raiz aparece como ponto azulado por baixo da pele
    db,ib=ponto((q*8.6).astype('f4'),21); fio=(1-sm(.08,.19,db))*(.35+.65*ib)*(ib<.95); h+=barba*(.030*g(db-.20,.10)-.02*fio)
    # ================ mapas
    mel=v('mapa_melanina'); san=v('mapa_sangue'); ole=v('oleo')
    moq=np.clip(n4*1.3,-1,1); mel=mel*(1+.09*n1+.075*n2+.045*n3)+.020*s1*lig+.05*na*p1+.05*te*n2
    sar=ruido(P,5.,2,320); mel+=.07*(bo+na)*sm(.35,.8,sar)*lig      # sarda de sol, miúda
    mel+=.09*ol*(.6+.4*n2)+.06*pa
    # sangue: mancha irregular, vaso fino, asa do nariz, pálpebra
    asa=g(np.hypot(ax-1.75,(zz-153.4)*.8),.55)*frente; ves=(1-sm(0,.055,np.abs(ruido(P+wp*3,2.4,3,330))))*sm(.1,.6,ruido(P,1.1,2,331)+.35)*np.clip(bo*.8+asa+na*.5,0,1)
    san=san*(1+.10*moq*(bo+na*.6+.5)+.07*n3+.10*n2)+.10*asa*(.8+.3*n2)+.022*ves+.035*bo*sm(-.6,.8,n1+.3*n2)+.03*g(dl+.12,.14)*frente
    lp=np.where(zz>lin,1,0); ml=RG['labio_cima']['mapa_melanina']*lp+RG['labio_baixo']['mapa_melanina']*(1-lp); sl=RG['labio_cima']['mapa_sangue']*lp+RG['labio_baixo']['mapa_sangue']*(1-lp)
    mel=mel*(1-lb)+lb*(ml*(1+.14*n2+.06*n3)+.10*g(dl,.09)); san=san*(1-lb)+lb*(sl*.92*(1+.14*moq)+.012*s3-.07*seco); ole=ole*(1-lb)+lb*(.30+.55*g(zz-lin,.16)-.22*seco)
    ole=ole*(1+.18*n2+.10*n3)-.18*p1*lig-.05*s1*lig; ole+=.10*na*g(zz-154.1,.9)
    for c,r,f in MARCAS: d=np.linalg.norm(P-c,axis=1)*(1+.18*n3); k=1-sm(.65,1.05,d/r); mel=mel*(1-k)+k*(.62+.24*(f-1)); h+=k*.05
    for c,r in ESP: d=np.linalg.norm(P-c,axis=1)+.03*n3; k=g(d,r); san+=.13*k; mel+=.10*k; h=h*(1-.6*k)-.035*k
    vei=np.clip(.22*ol*(.6+.5*moq)+.10*pa+.26*barba+.34*barba*fio,0,1)
    if 'tempora' in w: tv=ruido(P,.75,2,340); vei+=.20*w['tempora']*(1-sm(0,.045,np.abs(tv)))
    cav=np.clip(lig*(p1*por*.9+.25*s1*fz)+lb*(.22*s3+.10*s4),0,1); pel=np.clip(barba,0,1); po=np.clip(p1*por*1.2,0,1)
    return h.astype('f4'),np.stack([mel,san,np.full(m,.5)],1).clip(0,1),np.stack([ole,po,pel],1).clip(0,1),np.stack([vei,lb*0,lb*0],1).clip(0,1),np.stack([cav,lb,barba*fio],1).clip(0,1)
def lote(P,Q): o=[pinta(P[i:i+1000000],nor(Q[i:i+1000000])) for i in range(0,len(P),1000000)]; return [np.concatenate(a) for a in zip(*o)]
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
if __name__=='__main__':
    U=np.r_[uv[:,[0,1,2]],uv[:,[0,2,3]]]; tile=np.floor(U.mean(1)).astype(int); r=int(sys.argv[2]) if len(sys.argv)>2 else 4096
    for t in((0,0),(0,2)):
        k=(tile==t).all(1)&(X[T][:,:,2].min(1)>138.2); Tk=T[k]; Up=U[k]-np.array(t); ar=np.linalg.norm(np.cross(X[Tk[:,1]]-X[Tk[:,0]],X[Tk[:,2]]-X[Tk[:,0]]),axis=1).sum(); a=Up; au=np.abs((a[:,1,0]-a[:,0,0])*(a[:,2,1]-a[:,0,1])-(a[:,1,1]-a[:,0,1])*(a[:,2,0]-a[:,0,0])).sum(); print(t,'cm por tile',np.sqrt(ar/au).round(1),'x',X[Tk].mean((0,1)).round(1))
        Up=np.stack([Up[...,0]*r-.5,(1-Up[...,1])*r-.5],-1); ti=np.full((r,r),-1,np.int32); ba=np.zeros((r,r,2),np.float32); raster(Tk,Up,r,ti,ba); yy,xx=np.nonzero(ti>=0); b=ba[yy,xx]; q=Tk[ti[yy,xx]]; mi=lambda V:(V[q[:,0]]*b[:,:1]+V[q[:,1]]*b[:,1:]+V[q[:,2]]*(1-b.sum(1))[:,None]).astype('f4'); o=lote(mi(X),mi(N)); print(len(yy),'relevo',o[0].min().round(3),o[0].max().round(3)); grava(f'cab{t[1]}',(r,r),yy,xx,o)
