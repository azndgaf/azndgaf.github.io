# Matéria de perto (Interiores): uma textura de 30 cm que emenda, 2048. python3 materia_perto.py
# T_kit_perto: R = risco fino e gasto, G = mancha de dedo e graxa, B = flor do zinco | T_kit_esmalte_normal: cerda, casca de laranja e gota | T_kit_flor_normal: relevo da flor (OpenGL)
import numpy as np,cv2,os; O=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../../../unreal/prontos/kit-portao')+'/'; N=2048; M=.30; g=np.random.default_rng(31); fy=np.fft.fftfreq(N,M/N)[:,None]; fx=np.fft.rfftfreq(N,M/N)[None]
def ru(tam,exp=1.8,ex=1.,ey=1.,corte=None): f=np.sqrt((fx*ex)**2+(fy*ey)**2); a=np.where(f<1/tam*.5,0,1/(f+1/tam)**exp); a=a if corte is None else a*np.exp(-(f*corte)**2); r=np.fft.irfft2(np.fft.rfft2(g.standard_normal((N,N)))*a,s=(N,N)); return (r-r.mean())/r.std()
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
# risco: fios retos, quase deitados, de tamanhos e forças diferentes, que passam da borda e voltam
ri=np.zeros((N,N),'f4')
for _ in range(620):
    x,y=g.random(2)*N; l=g.lognormal(4.6,.8); a=g.normal(0,.13) if g.random()<.75 else g.uniform(-1.5,1.5); t=np.zeros((N,N),'f4') if 0 else None; q=(int(x+l*np.cos(a)),int(y+l*np.sin(a))); f=float(g.uniform(.15,1)**1.6)
    for dx in((0,-N) if q[0]>=N else (0,N) if q[0]<0 else (0,)):
        for dy in((0,-N) if q[1]>=N else (0,N) if q[1]<0 else (0,)): cv2.line(ri,(int(x)+dx,int(y)+dy),(q[0]+dx,q[1]+dy),f,1,cv2.LINE_AA)
R=np.clip(ri+.18*ss(.3,2.2,ru(.05,1.2,.03,1.)),0,1)
G=np.clip(.55*ss(-.8,1.6,ru(.06,2.4))+.45*ss(-.5,1.8,ru(.014,2.0)),0,1)
# flor do zinco: cristal com direção própria; cada um tem um tom e um ramo dentro
n=44; J=(np.stack(np.meshgrid(np.arange(n),np.arange(n)),-1)+g.uniform(.05,.95,(n,n,2))).reshape(-1,2)/n; pe=g.uniform(0,.35,n*n)/n; yy,xx=np.mgrid[0:N,0:N]/N; wx,wy=xx+.004*ru(.03,2.),yy+.004*ru(.03,2.); D=np.full((N,N),9.);D2=D.copy();I=np.zeros((N,N),int)
for i,(a,b) in enumerate(J): dx=(wx-a+.5)%1-.5; dy=(wy-b+.5)%1-.5; d=np.hypot(dx,dy)+pe[i]; m=d<D; D2=np.where(m,D,np.minimum(D2,d)); I=np.where(m,i,I); D=np.where(m,d,D)
to=g.random(n*n); an=g.uniform(0,np.pi,n*n); dx=(wx-J[I,0]+.5)%1-.5; dy=(wy-J[I,1]+.5)%1-.5; u=dx*np.cos(an[I])+dy*np.sin(an[I]); v=-dx*np.sin(an[I])+dy*np.cos(an[I]); ramo=.5+.5*np.sin((np.abs(v)*1.0+np.abs(u)*.6)*2*np.pi*230+2*ru(.01,1.5)); bo=ss(.0,.0035,D2-D); B=np.clip(.30+.30*to[I]+.22*ramo*(.4+.6*to[I])+.05*ru(.004,1.),0,1)*(.80+.20*bo)
nor=lambda H:(lambda c:(np.dstack([c,np.ones((N,N))])/np.sqrt((c**2).sum(-1)+1)[...,None]))(np.stack([(np.roll(H,1,1)-np.roll(H,-1,1))*(N/M/2),-(np.roll(H,1,0)-np.roll(H,-1,0))*(N/M/2)],-1))
w=lambda n_,a,q=93:cv2.imwrite(O+n_,(np.clip(a[...,::-1],0,1)*255+.5).astype('u1'),[1,q])
H=.0000105*ru(.0045,2.6,corte=.0022)+.000006*ru(.02,1.7,1.,.10,corte=.0007)+.000045*ru(.09,3.)       # casca de laranja, cerda em pé, onda larga
for _ in range(5):      # tinta que escorreu e parou
    x,y=g.random(2); l=g.uniform(.06,.16); r_=g.uniform(.0035,.006); dx=(xx-x+.5)%1-.5; dy=(yy-y)%1; t=np.clip(dy/l,0,1); H+=.00013*np.exp(-(dx/(r_*(.55+.45*t)))**2)*ss(0,.4,t)*(dy<l)+.00020*np.exp(-((dx/r_)**2+(((dy-l+.5)%1-.5)/(r_*1.5))**2))
w('T_kit_esmalte_normal.jpg',nor(H)*.5+.5); w('T_kit_flor_normal.jpg',nor(.000010*B+.000004*bo+.00004*ru(.08,3.))*.5+.5,90); w('T_kit_perto.jpg',np.dstack([R,G,B]),93); print({f:os.path.getsize(O+f)>>10 for f in('T_kit_perto.jpg','T_kit_esmalte_normal.jpg','T_kit_flor_normal.jpg')})
