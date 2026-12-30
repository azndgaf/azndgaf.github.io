# Esmalte de azulejo 15 x 15: pano de 8 x 8 peças (1,20 m) que repete. Peça é malha; o fininho é relevo. python3 esmalte.py
from base import *; from scipy.spatial import Voronoi; import scipy.ndimage as nd
L=1.2; NP=8; PA=.15; VAO=.0024; ME=PA/2-VAO/2; n=2048; px=L/n; R0=np.random.default_rng(77)
TOM=R0.random((NP,NP)); GI=R0.integers(0,4,(NP,NP)); DE=R0.random((NP,NP,2)); INC=R0.normal(0,.22,(NP,NP,2)); FORA=R0.normal(0,.00018,(NP,NP))      # tom, giro e deslocamento do fino, inclinação em graus, altura da peça
INC[2,5]=(.95,-.7); FORA[2,5]=.0007; INC[5,1]=(-.7,.6)      # duas mal assentadas
LASCA=[(1,6,1,1,.011),(4,2,-1,1,.0075),(4,2,.2,1,.004),(6,5,1,-.35,.006),(3,3,-1,-1,.0045),(6,0,.5,-1,.0035),(0,3,-1,.6,.004)]      # linha, coluna, onde na borda, tamanho
def mapas():
    g=(np.arange(n)+.5)*px; X,Y=np.meshgrid(g,g); ix=(X/PA).astype(int); iy=(Y/PA).astype(int); u=X-(ix+.5)*PA; v=Y-(iy+.5)*PA; bo=ME-np.maximum(np.abs(u),np.abs(v)); sd=np.full((n,n),-.02,np.float32); a,b,c=ruido(n,L,.010,1,4),ruido(n,L,.003,2,3),ruido(n,L,.12,3,4)
    for i,j,s,t,r in LASCA: cx,cy=(j+.5)*PA+s*ME,(i+.5)*PA+t*ME; e=1+.5*np.random.default_rng(i*8+j).random(); d=np.hypot((X-cx)*e,(Y-cy)/e)-r*(1+.9*(a-.5)+.35*(b-.5)); sd=np.maximum(sd,np.where((ix==j)&(iy==i),-d,-.02))
    png('M_azulejo',np.dstack([u8(TOM[iy,ix]),u8(np.clip(bo,0,.010)/.010),u8(.5+sd/.010)]))
    # uso: craquelado (quanto e com que sujeira), película de gordura com pano e dedo, encardido e escorrido
    cr=ss(.52,.80,.62*TOM[(iy*3+ix)%8,(ix*5+iy)%8]+.38*c); pel=.18+.35*ss(.4,.8,ruido(n,L,.30,5,4)); r=np.random.default_rng(8); ar=np.zeros((n,n),np.float32)
    for cx,cy,ra,a0,a1 in((.55,1.05,.34,3.6,5.6),(.98,.50,.26,2.2,4.4),(.2,.55,.22,4.2,6.2)):      # pano em arco: muitas linhas finas
        for k in range(46): im=np.zeros((n,n),np.uint8); 
        im=np.zeros((n,n),np.float32)
        for k in range(60): rr=ra+r.normal(0,.030); q=np.linspace(a0+r.normal(0,.12),a1+r.normal(0,.12),50); cv2.polylines(im,[np.round(np.stack([cx+rr*np.cos(q),cy+rr*np.sin(q)],1)/px*16).astype(np.int32)],False,float(r.uniform(.25,1)),int(r.integers(1,3)),cv2.LINE_AA,4)
        ar=np.maximum(ar,cv2.GaussianBlur(im,(0,0),1.0))
    dedo=np.zeros((n,n),np.float32)
    for cx,cy,g_ in((.70,.42,.3),(.722,.405,.35),(.744,.41,.42),(.765,.428,.5),(.31,.86,-.4),(.115,.31,1.1)):      # digitais
        p=(X-cx)*math.cos(g_)+(Y-cy)*math.sin(g_); q=-(X-cx)*math.sin(g_)+(Y-cy)*math.cos(g_); e=np.hypot(p/.0075,q/.0105); lin=.5+.5*np.sin(np.hypot(p*1.25,q+.004)/.00068*np.pi/1.+1.5*(a-.5)); dedo=np.maximum(dedo,ss(1.05,.8,e)*(.45+.55*lin)*ss(.2,.5,c+.3))
    pi=np.zeros((n,n),np.float32)
    for _ in range(420): cx,cy,ra=r.uniform(0,L),r.beta(3.2,1.5)*L,r.gamma(2.2,.0011)+.0006; m=int(ra/px)+4; x0,y0=int(cx/px),int(cy/px); yy,xx=np.mgrid[-m:m+1,-m:m+1]; e=np.hypot(xx,yy)*px/ra; k=np.exp(-((e-.88)/.16)**2)+.35*(e<.9); iy_,ix_=(y0+np.arange(-m,m+1))%n,(x0+np.arange(-m,m+1))%n; s_=np.ix_(iy_,ix_); pi[s_]=np.maximum(pi[s_],k*r.uniform(.4,1))      # respingo que secou: anel
    pel=np.clip(pel*(1-.75*ar)+.25*ar*(b-.2)+.55*dedo+.8*pi,0,1); enc=np.clip(ss(.0085,.0,bo)*ss(.25,.75,.6*c+.4*a)*.9+.10*pi,0,1); png('M_azulejo_uso',np.dstack([u8(enc),u8(pel),u8(cr)])); return sd
def fino(m=1024):      # 15 cm: ondinha, casca de laranja leve, poro; craquelado em distância
    e=PA/m; r=np.random.default_rng(5); on=ruido(m,PA,.045,11,2,.4); ca=ruido(m,PA,.0065,12,2,.5); po=np.zeros((m,m),np.float32); g=np.arange(m)
    for _ in range(46):
        x,y,ra=r.integers(m),r.integers(m),r.gamma(3,.00008)+.00012; k=int(ra*3/e)+2; yy,xx=np.mgrid[-k:k+1,-k:k+1]; d=np.hypot(xx,yy)*e/ra; s_=np.ix_((y+np.arange(-k,k+1))%m,(x+np.arange(-k,k+1))%m); po[s_]=np.maximum(po[s_],np.exp(-d**2.2))
    h=(ca*.0000045+on*.000004-po*.00002)*8;      # inclinação guardada 8 vezes maior: 8 bits não veem casca tão rasa
    textura('esmalte_fino',np.ones((m,m,3),np.float32),h,.1,0,e,e,emenda=True,q=94); 
    for x in('cor','orm'): os.remove(f'{S}/T_esmalte_fino_{x}.jpg')
    # craquelado: células de 6 a 15 mm, com trinca de segunda geração que morre na primeira
    def rede(k,sem,torto): q=np.random.default_rng(sem).random((k,2)); P=np.concatenate([q+[i,j] for i in(-1,0,1) for j in(-1,0,1)]); vo=Voronoi(P); im=np.zeros((m*2,m*2),np.uint8); [curva((lambda p,w:p+(w-p)*np.linspace(0,1,8)[:,None]+np.random.default_rng(int(abs(((p+w)%1).sum())*1e5)).normal(0,torto,(8,2))*np.sin(np.linspace(0,np.pi,8))[:,None])(vo.vertices[i],vo.vertices[j]),m*2,im=im) for i,j in vo.ridge_vertices if i>=0 and j>=0 and vo.vertices[i].min()>-.1 and vo.vertices[i].max()<1.1 and vo.vertices[j].min()>-.1 and vo.vertices[j].max()<1.1]; return cv2.resize(perto(im,e/2,.0016).astype(np.float32),(m,m),interpolation=cv2.INTER_AREA)
    d1,d2=rede(95,3,.004),rede(420,4,.0015); png('M_craquelado',np.dstack([u8(po),u8(1-np.clip(d2/.0012,0,1)),u8(1-np.clip(d1/.0012,0,1))]))
def rejunte(m=1024,l=.3):
    e=l/m; r=lambda x,s,o=4:ruido(m,l,x,s,o); a,b,c,d=r(.06,1),r(.008,2),r(.0024,3,3),r(.0009,4,2); po=ss(.86,.94,r(.0016,5,2)); cor=mx(A3(.50,.475,.43),A3(.36,.33,.285),ss(.3,.75,.6*a+.4*b))*(.92+.16*d)[...,None]; cor=mx(cor,A3(.22,.19,.155),po*.45); textura('rejunte',cor,.0005*(b-.5)+.0003*(c-.5)+.00008*d-.0003*po,.93,0,e,e,emenda=True); jpg('T_barro_cor',u8(np.clip(mx(A3(.42,.20,.115),A3(.30,.13,.075),b)*(.75+.5*d)[...,None],0,1)**(1/2.2)))
# ------------------------------------------- malha do pano
def altura(u,v,i,j,sd):      # perfil do esmalte: quase plano, engorda perto da borda, cai redondo
    b=ME-np.maximum(np.abs(u),np.abs(v)); q=np.hypot(np.maximum(np.abs(u)-ME+.004,0),np.maximum(np.abs(v)-ME+.004,0)); b=np.where(q>0,np.minimum(b,.004-q),b); r=np.random.default_rng(i*31+j); k=.00010+.00012*r.random(4); lado=np.stack([ME-u,ME+u,ME-v,ME+v]); po=sum(k[a]*np.exp(-((lado[a]-.0045)/.0022)**2) for a in range(4)); go=r.random()<.12; x0=r.uniform(-.05,.05); po=po+(.00035*np.exp(-((u-x0)/.0035)**2)*ss(.01,.05,v+.03*r.random())*ss(ME,ME-.012,v) if go else 0); R=.0014; bb=np.clip(b,0,R); h=po-(R-np.sqrt(np.maximum(R*R-(R-bb)**2,0)))-np.where(b<0,.0045,0); h=h-np.where(sd>-.0002,.00035+np.minimum(np.maximum(sd,0)*.35,.0022),0); o1=ONDA[(i*3+j)%8]; h=h+cv2.remap(o1,((u+PA/2)/PA*127).astype(np.float32),((v+PA/2)/PA*127).astype(np.float32),cv2.INTER_CUBIC); return h
ONDA=[(ruido(128,PA,.050,200+k,2,.45)-.5)*.00016 for k in range(8)]      # ondinha do forno, na malha
def pano(sdm):
    s=np.r_[-ME-.00005,-ME,-ME+.0002,-ME+.0006,-ME+.0012,-ME+.002,np.linspace(-ME+.0032,ME-.0032,28),ME-.002,ME-.0012,ME-.0006,ME-.0002,ME,ME+.00005]; Pm=[];U0=[];U1=[];Fs=[];b=0; I=np.arange(len(s)**2).reshape(len(s),-1); F=np.stack([I[:-1,:-1],I[1:,:-1],I[1:,1:],I[:-1,1:]],-1).reshape(-1,4); lz=cv2.copyMakeBorder(sdm,2,2,2,2,cv2.BORDER_WRAP)
    for i in range(NP):
        for j in range(NP):
            u,v=np.meshgrid(s,s); X=(j+.5)*PA+u; Y=(i+.5)*PA+v; sd=cv2.remap(lz,(X/px+1.5).astype(np.float32),(Y/px+1.5).astype(np.float32),cv2.INTER_LINEAR); h=altura(u,v,i,j,sd)+np.tan(math.radians(INC[i,j,0]))*u+np.tan(math.radians(INC[i,j,1]))*v+FORA[i,j]; Pm.append(np.stack([X,L-Y,h],-1).reshape(-1,3)); U0.append(np.stack([X/L,Y/L],-1).reshape(-1,2)); g=GI[i,j]*np.pi/2; c_,s_=round(math.cos(g)),round(math.sin(g)); U1.append(np.stack([(c_*u-s_*v)/PA+DE[i,j,0],(s_*u+c_*v)/PA+DE[i,j,1]],-1).reshape(-1,2)); Fs.append(F+b); b+=u.size
    m=480; g=np.linspace(0,L,m+1); X,Y=np.meshgrid(g,g); w=np.abs((X/PA+.5)%1-.5)*PA; z=np.abs((Y/PA+.5)%1-.5)*PA; h=-.0013-.0003*(cv2.remap(cv2.copyMakeBorder(ruido(1024,L,.02,51,4),1,1,1,1,cv2.BORDER_WRAP),(X/L*1024+.5).astype(np.float32),(Y/L*1024+.5).astype(np.float32),cv2.INTER_LINEAR)-.5)*2; I=np.arange(X.size).reshape(X.shape); Fr=np.stack([I[:-1,:-1],I[1:,:-1],I[1:,1:],I[:-1,1:]],-1)[(np.minimum(w,z)[:-1,:-1]<.004)|(np.minimum(w,z)[1:,1:]<.004)]; us,inv=np.unique(Fr,return_inverse=True)
    return dict(P=np.concatenate(Pm),UV=np.concatenate(U0),UV1=np.concatenate(U1),F=np.concatenate(Fs)),dict(P=np.stack([X,L-Y,h],-1).reshape(-1,3)[us],UV=np.stack([X/.3,Y/.3],-1).reshape(-1,2)[us],F=inv.reshape(Fr.shape))
if __name__=='__main__':
    sd=mapas(); fino(); rejunte(); a,b=pano(sd); gltf('azulejo_pano',[dict(nome='azulejo',mat='esmalte',**a),dict(nome='rejunte',mat='rejunte',**b)],{'esmalte':dict(tex=None,cor=[.74,.70,.60,1],metal=0,rug=.09),'rejunte':{}})
