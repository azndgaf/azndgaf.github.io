# Calçada de concreto e canteiro: texturas repetidas (2 m) e mapas de distância por quadrado, 12,5 mm por ponto. python3 piso.py
from planta import *; from sai import *; from PIL import Image,ImageDraw
import scipy.ndimage as nd
S=os.path.join(AQ,'..'); png=lambda n,a:cv2.imwrite(f'{S}/{n}.png',a,[cv2.IMWRITE_PNG_COMPRESSION,9]); perto=lambda d,m=.06:u8(1-np.clip(d/m,0,1)); sg=lambda d:u8(.5+d/.16)
deg=lambda a,k=5:(np.round(u8(cv2.GaussianBlur(a.astype(f4),(0,0),1.5))/k)*k).astype(np.uint8); PANO=2.4; FAIXA=.95
# x0,x1,z0,z1,giro,tom,degrau mm
REM=[(-24.5,-23.9,-8.6,4.1,.8,.92,3),(-13.6,-12.2,-6.1,-5.0,1.5,.20,-3),(-41.2,-40.4,-9.2,-2.0,.8,.70,2),(27.2,27.85,-7.9,4.1,-.6,.30,-4),(44.8,46.9,-5.4,-3.7,.8,.95,4),(16.4,17.6,-7.3,-6.3,3.,.25,3),(-20.2,-18.7,-44.4,-42.7,.8,.85,3),(-34.9,-34.2,-47.3,-38.2,1.2,.35,-3),(33.6,34.5,-47.3,-37.3,-.5,.88,3),(22.6,24.2,-41.0,-39.8,2.,.22,3),(47.6,49.0,-46.6,-44.9,.8,.75,-2),(-5.9,-4.7,-45.6,-44.6,5.,.28,3)]
HIST=dict(x=-12.0,z=-1.35,l=1.8,c=1.5,giro=.045)      # o remendo com as patas: malha própria
ARV=[(a['pos'][0],a['pos'][2]) for a in json.load(open(BASE+'/bloco.json'))['pecas'] if a['tipo']=='arvore']; GOLA=.62      # meia largura da gola da árvore
def panos(X,Z,sd=None):      # distância à junta, à de dilatação, e número do pano
    D=d_(X,Z); a=np.abs(D)-14.15-FAIXA; sd=sd_pista(X,Z) if sd is None else sd; e=.05; rx=np.abs(sd_pista(X+e,Z)-sd_pista(X-e,Z))>np.abs(sd_pista(X,Z+e)-sd_pista(X,Z-e))
    ix=np.floor(X/PANO); iz=np.floor(a/PANO); jx=np.abs((X/PANO+.5)%1-.5)*PANO; jz=np.where(np.abs(a)<PANO/2,9,np.abs((a/PANO+.5)%1-.5)*PANO); fx=np.where(sd<FAIXA,1.,0.); dj=np.minimum(np.where((fx>0)&rx,9,jx),np.where((fx>0)&~rx,9,jz)); dj=np.minimum(dj,np.abs(sd-FAIXA)); dd=np.where((fx>0)&rx,9,np.abs((X/(PANO*4)+.5)%1-.5)*PANO*4)
    izp=np.where(np.abs(a)<PANO/2,0,iz); par=np.where(fx>0,np.where(rx,izp,ix)+1,ix+izp); dj=dj*np.where(par%2==0,1,-1); dd=dd*np.where(np.floor(X/(PANO*4))%2==0,1,-1)      # troca de sinal ao cruzar a junta: a linha não se perde entre dois pontos
    n=(ix*73856093+np.where(fx>0,0,iz)*19349663+(D>0)*83492791+np.where((fx>0)&rx,iz,0)*7919).astype(np.int64); return dj,dd,n,D
def sorte(n,s): n=np.atleast_1d(n) if np.ndim(n)==0 else n; q=(n*2654435761+s*40503)&0xffffffff; q=((q>>15)^q)*2246822519&0xffffffff; q=((q>>13)^q)*3266489917&0xffffffff; return (((q>>16)^q)&0xffff).astype(f4)/65535
def relevo_piso(X,Z):      # mm: pano que assentou torto, remendo, onda
    dj,dd,n,D=panos(X,Z); u=(X/PANO)%1-.5; w=((np.abs(D)-14.15-FAIXA)/PANO)%1-.5; h=(sorte(n,1)-.5)*4+(sorte(n,2)-.5)*5*u+(sorte(n,3)-.5)*5*w; h=np.where(np.abs(D)<3,(nuvem(X,Z,3.,71,3)-.5)*8,h+(nuvem(X,Z,1.7,72,3)-.5)*4)
    for a,b,c,e,g,t,k in REM: r=dentro(X,Z,a,b,c,e,g); h=np.where(r>0,k+(nuvem(X,Z,.6,73,3)-.5)*5,h)
    return h
def dentro(X,Z,a,b,c,e,g): cx,cz=(a+b)/2,(c+e)/2; q=math.radians(g); u=(X-cx)*math.cos(q)+(Z-cz)*math.sin(q); w=-(X-cx)*math.sin(q)+(Z-cz)*math.cos(q); return np.minimum((b-a)/2-np.abs(u),(e-c)/2-np.abs(w))      # positivo dentro
def concreto(n=2048,L=2.):      # calçada desempenada e varrida, com a areia aparecendo onde o pé gastou
    r=lambda e,s,o=4,**k:ruido(n,L,e,s,o,**k); a,b,c,d=r(.7,1,5),r(.11,2),r(.012,3,3),r(.0028,4,2); gas=ss(.42,.66,.6*a+.4*b); var=r(.0045,5,3,ax=26.); po=ss(.90,.98,r(.008,6,2)); pe=ss(.60,.76,r(.0075,7,2)); pc=r(.0105,8,1)
    cor=mx(A3(.262,.250,.226),A3(.190,.182,.166),ss(.25,.8,b)); cor=cor*(.80+.40*a)[...,None]*(.86+.28*c)[...,None]*(.84+.32*d)[...,None]; cor=mx(cor,mx(A3(.140,.132,.122),A3(.330,.318,.290),ss(.35,.65,pc)),pe*gas*.20); cor=mx(cor,A3(.07,.064,.058),po*.6)
    q=np.random.default_rng(3).random((90,2)); from scipy.spatial import Voronoi; P=np.concatenate([q+[i,j] for i in(-1,0,1) for j in(-1,0,1)]); vo=Voronoi(P); im=np.zeros((n,n),np.uint8); rg=np.random.default_rng(4)
    for i,j in vo.ridge_vertices:
        if i>=0 and j>=0:
            p,w=vo.vertices[i],vo.vertices[j]
            if min(p.min(),w.min())>-.2 and max(p.max(),w.max())<1.2: cv2.polylines(im,[np.round((p+(w-p)*np.linspace(0,1,9)[:,None]+nd.gaussian_filter1d(np.random.default_rng(int(1e6*((p%1).sum()%1))).normal(0,.004,(9,2)),1,axis=0)*np.sin(np.linspace(0,np.pi,9))[:,None])*n*16).astype(np.int32)],False,255,1,cv2.LINE_8,4)
    fio=np.exp(-(cv2.distanceTransform((im==0).astype(np.uint8),cv2.DIST_L2,5)/1.1)**2)*ss(.52,.68,r(.5,9)); cor=cor*(1-.55*fio)[...,None]; h=.0012*(b-.5)+.0007*(c-.5)*(1-.4*gas)+.00035*(d-.5)+.0008*(var-.5)*(1-gas)+.0006*pe*gas-.0014*po-.0007*fio
    textura('concreto',cor,h,.80+.10*(c-.5)-.10*gas,0,L/n,L/n,emenda=True); jpg('T_cruz_concreto_altura',cv2.resize(u8((h-h.min())/(h.max()-h.min())),(1024,1024),interpolation=cv2.INTER_AREA),86)
def bicicleta(W,cx,cz,s):      # desenho nosso, 1,3 m de comprimento, lida por quem vem
    q=lambda *P:W.linha([(cx+s*x,eixo(cx)+cz+s*z) for x,z in P],255,max(1,int(.05*W.e))); ro=lambda x,z,r=.24:q(*[(x+r*math.cos(t),z+r*math.sin(t)) for t in np.linspace(0,2*math.pi,30)])
    # corpo para cima = rumo: x ao longo da ciclovia
    ro(0,-.36); ro(0,.36); q((0,-.36),(.02,-.05),(.30,-.16),(0,-.36)); q((.30,-.16),(.32,.20),(.02,-.05)); q((0,.36),(.42,.18),(.42,.28)); q((.38,-.24),(.38,-.10)); q((.30,-.16),(.38,-.17))
    q((.75,0),(1.35,0)); q((1.12,-.17),(1.35,0),(1.12,.17))
if __name__=='__main__':
    concreto(); r=np.random.default_rng(12); L=[]
    for x0,x1,z0,z1,k in((-46,-8,-8.5,4,26),(12,56,-8,4,28),(-46,-6,-47,-39,24),(12,56,-47,-38,26)):      # trincas: do canto do pano, da tampa, da guia
        for _ in range(k): x,z=r.uniform(x0,x1),r.uniform(z0,z1); g=r.choice([0,1.57,.78,-.78])+r.normal(0,.25); l=r.uniform(.8,2.6); L+=anda((x,z),(x+l*math.cos(g),z+l*math.sin(g)),int(r.integers(1e6)),.16,int(20+l*14),int(r.integers(0,4)))
    for x in(-44.2,-30.1,-24.7,-18.3,-13.,18.6,25.4,31.8,37.7,42.3,53.4): L+=anda((x,eixo(x)-2.05),(x+r.uniform(-.4,.4),eixo(x)+2.05),int(r.integers(1e6)),.09,60,2)
    quad=[t[:,[0,2]] for t in deitado(triangulos('chao',('M_reboco',))) if abs(d_(t[0,0],t[0,2]))<2.1 and t[0,2]<-19 and -47<t[0,0]<57]
    for i,nome in enumerate(('oeste','leste')):
        M=Mapa(4096,QX[i]); X,Z=[a.copy() for a in np.broadcast_arrays(M.X,M.Z)]; sd=sd_pista(X,Z); dj,dd,n,D=panos(X,Z,sd); can=np.abs(D)<3; a1,a2,a3=nuvem(X,Z,2.8,61),nuvem(X,Z,.55,62),nuvem(X,Z,.14,63,3); dR=np.full(X.shape,-9.,f4); tom=.50+.62*(sorte(n,4)-.5); novo=sorte(n,5)>.94; tom=np.where(novo,.90,tom); tom=np.where(sorte(n,6)>.95,.22,tom)
        for a,b,c,e,g,t,k in REM: q=dentro(X,Z,a,b,c,e,g)+.03*(a2-.5); tom=np.where(q>0,t,tom); dR=np.maximum(dR,q)
        dj=np.where(dR>-.004,9,dj); dd=np.where(dR>-.004,9,dd); xc=np.abs((X/5.+.5)%1-.5)*5.*np.where(np.floor(X/5.)%2==0,1,-1); dj=np.where(can,xc,dj); dd=np.where(can,9,dd)
        T=Mapa(8192,QX[i],24); [T.linha(q) for q in L]; dT=cv2.resize(T.dist().astype(f4),(4096,4096),interpolation=cv2.INTER_AREA); W=Mapa(8192,QX[i],24); Y=Mapa(8192,QX[i],24)
        for t in quad: (W if np.ptp(t[:,0])>3 else Y).poli(t)
        for cx,cz,s in((-36.+6,-1.0,1),(-15,1.0,-1),(-42.5,1.,-1),(19,-1.,1),(40.5,1.,-1),(31,-1.,1)): bicicleta(W,cx,cz,s)
        dW,dY=[cv2.resize(q.sinal().astype(f4),(4096,4096),interpolation=cv2.INTER_AREA) for q in(W,Y)]; rel=relevo_piso(X[::4,::4],Z[::4,::4]).astype(f4); li=cv2.GaussianBlur(rel,(0,0),.8*20); fu=cv2.resize(np.clip((li-cv2.GaussianBlur(rel,(0,0),2)-.6)/4.,0,1),(4096,4096),interpolation=cv2.INTER_LINEAR)
        agua=np.maximum(fu,.45*ss(.05,.0,np.abs(dj))); agua=np.where(can,np.maximum(fu,.8*ss(1.55,2.05,np.abs(D)+.15*(a2-.5))),agua)
        man=np.zeros_like(X)      # gordura da carrocinha, xixi no pé do poste, café, óleo de moto
        for cx,cz,ra,f in((15.6,-5.9,.9,1.),(-15.4,-39.6,.8,.7),(33.5,-7.4,.9,.6),(-28.9,-8.3,.5,.9),(39.,-7.3,.5,.9),(23.,-38.2,.5,.9),(-43.4,-39.2,.5,.9),(15.2,-7.7,.45,.8),(-12.,-8.2,.35,.7),(-9.6,-3.9,.8,.6),(50.2,-6.3,.7,.6),(-38.6,-41.,.9,.6),(8.9+1.6,-44.,.5,.8)): man=np.maximum(man,f*ss(1.25,.35,np.hypot(X-cx,Z-cz)/ra+.9*(a2-.5)+.4*(a3-.5)))
        tri=np.where(can,.75*(np.exp(-((np.abs(D)-.62-.25*(a1-.5))/.30)**2)),ss(.35,.75,a1)*ss(.6,1.8,sd)*ss(9.,4.,np.abs(D)-14))      # por onde o pé (e a roda) passa
        png(f'M_cruz_{nome}_piso_a',np.dstack([u8(tom),sg(dR),sg(dj)])); png(f'M_cruz_{nome}_piso_b',np.dstack([perto(dT),deg(man),deg(agua)])); png(f'M_cruz_{nome}_piso_c',np.dstack([sg(dd),sg(dY),sg(dW)])); png(f'M_cruz_{nome}_piso_d',cv2.resize(u8(tri),(2048,2048),interpolation=cv2.INTER_AREA)); print(nome,len(quad),flush=True)
