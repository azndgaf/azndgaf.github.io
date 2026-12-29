# Materiais miúdos, um diferente do outro: papelão, papel, papel de pão, isopor, juta, sacola, caixote. Nossos, sem foto. Repetem sem emenda.
import numpy as np
from PIL import Image
N=2048; F=np.fft.fft2; I=lambda x:np.fft.ifft2(x).real; fx=np.fft.fftfreq(N)*N; KX,KY=np.meshgrid(fx,fx); R=np.random.default_rng(5); Y,X=np.mgrid[0:N,0:N]
nn=lambda x:(x-x.mean())/x.std()
def banda(a,b,ax=1,ay=1): k=np.hypot(KX*ax,KY*ay); return nn(I(F(R.standard_normal((N,N)))*np.exp(-(k/b)**2)*(1-np.exp(-(k/a)**2))))      # a..b ciclos por peça
def nuvem(p=1.6,lo=1): k=np.hypot(KX,KY); k[0,0]=1; return nn(I(F(R.standard_normal((N,N)))*np.where(k>=lo,k**-p,0)))
def fibras(n,comp,larg,ang=None,esp=.4,curva=0):   # fibra curta em muitas direções
    o=np.zeros((N,N)); D=14
    for d in range(D):
        a=(ang+R.normal(0,esp)) if ang is not None else np.pi*d/D; s=np.zeros((N,N)); m=n//D; s[R.integers(0,N,m),R.integers(0,N,m)]=R.normal(0,1,m); u=KX*np.cos(a)+KY*np.sin(a); v=-KX*np.sin(a)+KY*np.cos(a); o+=I(F(s)*np.exp(-(np.pi*u*comp/N)**2*.5-(np.pi*v*larg/N)**2*.5))
    return nn(o)
def vor(cel,junto=1.):   # distância às duas sementes mais próximas, sem emenda
    from scipy.spatial import cKDTree
    n=int(cel); g=(np.stack(np.meshgrid(np.arange(n),np.arange(n)),-1).reshape(-1,2)+.5+R.uniform(-.5,.5,(n*n,2))*junto)*N/n; q=np.concatenate([g+[i*N,j*N] for i in(-1,0,1) for j in(-1,0,1)]); d,i=cKDTree(q).query(np.stack([X,Y],-1).reshape(-1,2),k=2,workers=-1); return d[:,0].reshape(N,N),d[:,1].reshape(N,N),(i[:,0]%(n*n)).reshape(N,N),n*n
def lisa(x,c): return I(F(x)*np.exp(-(np.hypot(KX,KY)/c)**2))
def dobra(b,n,s0=0):   # papel amassado: plano liso que quebra em quina viva, cada dobra num rumo
    o=np.zeros((N,N))
    for i in range(n): a=R.uniform(.5,2.2); o+=np.abs(banda(b*.4,b,a,1/a))*R.uniform(.5,1)*(1 if i%3 else -1)
    return o/n**.5
def salva(nome,cor,alt_mm,rug,lado,oclu=None,alfa=None):   # lado em metros; altura em mm
    p=lado*1000/N; gx=(np.roll(alt_mm,-1,1)-np.roll(alt_mm,1,1))/(2*p); gy=(np.roll(alt_mm,-1,0)-np.roll(alt_mm,1,0))/(2*p); z=1/np.sqrt(1+gx**2+gy**2); nr=np.stack([-gx*z,gy*z,z],-1)*.5+.5
    if oclu is None: d=alt_mm-I(F(alt_mm)*np.exp(-(np.hypot(KX,KY)/60)**2)); oclu=np.clip(1+d/(3*d.std()+1e-6)*.25,.45,1)
    s=lambda x:np.clip(np.where(x<=.0031308,x*12.92,1.055*np.clip(x,1e-6,None)**(1/2.4)-.055),0,1)
    c=(s(np.clip(cor,0,1))*255).astype('u1'); 
    if alfa is not None: Image.fromarray(np.dstack([c,(np.clip(alfa,0,1)*255).astype('u1')])).save(f'T_{nome}_cor.png',optimize=True)
    else: Image.fromarray(c).save(f'T_{nome}_cor.jpg',quality=90)
    Image.fromarray((nr*255).astype('u1')).save(f'T_{nome}_normal.jpg',quality=92); Image.fromarray((np.stack([oclu,np.clip(rug,.04,1),np.zeros((N,N))],-1)*255).astype('u1')).save(f'T_{nome}_orm.jpg',quality=88); h=(alt_mm-alt_mm.min())/np.ptp(alt_mm); Image.fromarray((h*255).astype('u1')).resize((1024,1024),Image.LANCZOS).save(f'T_{nome}_altura.jpg',quality=90); print(nome,'relevo',round(float(np.ptp(alt_mm)),2),'mm, lado',lado,'m')
C=lambda *v:np.array(v)[None,None]; mix=lambda a,b,t:a*(1-t[...,None])+b*t[...,None]; cl=lambda x,a,b:np.clip((x-a)/(b-a),0,1)
def papelao():   # 0,4 m: a onda de dentro marca a capa, fibra comprida, pinta de reciclado, vinco e canto batido
    on=np.sin(2*np.pi*X*56/N+.25*nuvem(2)); fi=fibras(90000,46,2.2,0,.55); fl=fibras(26000,30,1.6); nu=nuvem(1.5,2); pin=cl(banda(60,300),2.6,3.4); am=np.minimum(0,nuvem(2.2,2)+.9); vin=np.exp(-(np.abs(banda(1,5))/.035)**2)*cl(nuvem(2,2),.3,1.2)
    a=.055*on+.028*fi+.014*fl+.22*am-.16*vin; c=C(.375,.232,.118)*(1+.085*nu+.075*fi+.05*fl+.030*on)[...,None]; c=mix(c,C(.12,.07,.035),pin*.55); c=mix(c,C(.50,.34,.19),np.clip(vin+cl(fl,2.2,3.2)*.6,0,1)*.6); salva('papelao',c,a,.86-.05*cl(on,.3,1)+.04*fi*.5,.4)
def papel():   # 0,3 m: nuvem de fibra, dobra que quebra em quina e nunca volta a ser lisa
    fi=fibras(120000,26,1.4); nu=nuvem(1.1,18); g=dobra(4,5); m=dobra(13,6); r=lisa(g*1.0+m*.28,420); q=r-lisa(r,26); q=q/q.std()
    a=.62*r+.012*fi+.010*nu; c=C(.735,.705,.63)*(1+.016*nu+.014*fi+.018*q)[...,None]; c=mix(c,C(.56,.51,.41),np.clip(cl(-q,1.4,4)*.55+cl(nuvem(1.8,2),1.2,2.6)*.35,0,1)); salva('papel',c,a,.74+.03*fi+.03*nu,.3)
def pao():   # 0,3 m: kraft fino de saco de pão: amassado miúdo, listra de máquina, mancha de gordura
    r=lisa(dobra(5,5)+.45*dobra(16,6)+.16*dobra(44,5),520); q=r-lisa(r,34); q/=q.std(); ln=banda(110,420,30,1); fi=fibras(80000,40,1.8,0,.35); go=cl(nuvem(2.3,2),1.1,1.35)
    a=.80*r+.010*ln+.012*fi; c=C(.44,.285,.155)*(1+.035*ln+.06*fi+.06*nuvem(1.5,2)+.05*np.clip(q,-3,3))[...,None]; c=mix(c,C(.25,.145,.065),go*.7); salva('papel_pao',c,a,np.clip(.70+.04*ln-.28*go,0,1),.3)
def isopor():   # 0,25 m: bolinha a bolinha, algumas arrancadas
    d1,d2,i,n=vor(66,1.); raio=N/66*.62; b=np.sqrt(np.clip(1-(d1/(raio*1.25))**2,0,1)); fo=lisa((R.random(n)[i]<.028)*1.,340); sulco=lisa(np.exp(-((d2-d1)/4.)**2),300); lev=R.normal(0,1,n)[i]; a=.26*b+.04*lisa(lev,300)-.11*sulco-1.1*fo*(1-.5*b)+.010*banda(200,700)+.25*np.minimum(0,nuvem(2.2,2)+.8); c=C(.79,.79,.775)*(1+.010*lisa(lev,300)+.012*nuvem(1.4,2))[...,None]; c=mix(c,C(.40,.385,.35),np.clip(sulco*.16+cl(nuvem(1.7,2),.7,2.4)*.42+fo*.30+cl(banda(60,400),3,4)*.5,0,1)); salva('isopor',c,a,.56+.02*lev+.10*sulco,.25)
def juta():   # 0,2 m: fio grosso e irregular, passa por cima e por baixo, com vão de verdade
    K=44; ux=X*K/N+.30*nuvem(1.7,3); uy=Y*K/N+.30*nuvem(1.7,3); ix=np.floor(ux).astype(int)%K; iy=np.floor(uy).astype(int)%K; gx=R.uniform(.80,1.22,K)[ix]*(1+.12*banda(10,90,4,1)); gy=R.uniform(.80,1.22,K)[iy]*(1+.12*banda(10,90,1,4)); px=(ux%1-.5)*2; py=(uy%1-.5)*2; xa=np.where((ix+iy)%2==0,1,-1); v=np.sqrt(np.clip(1-(px/(.80*gx))**2,0,1)); h=np.sqrt(np.clip(1-(py/(.80*gy))**2,0,1)); hv=np.where(v>0,v*.55+.45*xa*np.cos(py*np.pi/2),-9); hh=np.where(h>0,h*.55-.45*xa*np.cos(px*np.pi/2),-9); top=np.maximum(hv,hh); cima=hv>hh; vao=top<-5; torc=np.where(cima,np.sin((py*1.5+px*1.3)*7),np.sin((px*1.5+py*1.3)*7)); pelo=fibras(60000,60,1.5); a=np.where(vao,-1.5,top*.55+.05*torc)+.035*pelo; c=C(.345,.225,.115)*(1+.12*nuvem(1.4,2)+.16*np.where(cima,gx-1.01,gy-1.01)*2+.10*torc+.10*pelo)[...,None]*(.45+.55*np.clip(top+.6,0,1))[...,None]; salva('juta',c,a,np.full((N,N),.92),.2,alfa=np.where(vao&(pelo<1.4),0,1.))
def sacola():   # 0,3 m: plástico fino, ruga brilhante comprida que puxa da alça
    r=np.zeros((N,N))
    for b,g,s in((5,1.,.10),(12,.5,.09),(30,.22,.08)): q=banda(b*.5,b,1.6,.45); r+=g*(np.exp(-(np.abs(q)/s)**2)+.35*q)
    fi=banda(200,800); c=C(.64,.65,.645)*(1+.02*nuvem(1.6,2))[...,None]; salva('sacola',c,.62*r+.003*fi,np.clip(.27+.05*nuvem(1.6,2)+.03*fi,0,1),.3)
def caixote():   # 0,5 m, veio na horizontal: pinho serrado, nó, risco de serra, farpa, encardido de fruta
    yy=Y/N; dist=.030*banda(1,4,3,1)+.0035*banda(6,40,9,1); nos=np.zeros((N,N)); emp=np.zeros((N,N))
    for _ in range(9):
        cx,cy,r=R.integers(0,N),R.integers(0,N),R.uniform(16,46); dx=(X-cx+N/2)%N-N/2; dy=(Y-cy+N/2)%N-N/2; q=np.hypot(dx/1.5,dy)/r; nos=np.maximum(nos,np.exp(-q**4)); emp+=np.sign(dy)*.010*np.exp(-(dx/(r*5))**2)*np.exp(-np.abs(dy)/(r*2.2))
    an=yy+dist+emp; an=an+.05*np.sin(2*np.pi*Y/N*3+1); fase=an*34; ve=(fase%1)**2.6; ve=lisa(ve,500); ve=np.clip(ve*(1+.35*banda(2,9,6,1)),0,1.3); po=banda(120,700,22,1); se=np.sin(2*np.pi*(X*150/N+.8*nuvem(2,2)*.3))*cl(nuvem(1.8,2),-.4,1); fa=cl(banda(40,300,14,1),2.4,3.4); a=.10*(1-ve)+.05*po+.045*se-.35*fa+.12*nos; c=mix(C(.56,.375,.205),C(.36,.195,.085),ve*.75); c*=(1+.05*po+.06*nuvem(1.5,2))[...,None]; c=mix(c,C(.13,.06,.025),np.clip(nos*.85,0,1)); c=mix(c,C(.11,.085,.055),np.clip(cl(nuvem(1.6,2),.9,2.6)*.35+fa*.5,0,1)); salva('caixote',c,a,.76+.05*po-.10*ve,.5)
if __name__=='__main__': [f() for f in(papelao,papel,pao,isopor,juta,sacola,caixote)]
