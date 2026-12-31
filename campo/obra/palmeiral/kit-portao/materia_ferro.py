# Uma folha de ferro para o kit inteiro. Repete a cada 1,20 m, sem emenda. Cor, idade e metal são número. python3 materia_ferro.py
# mascara: R = ordem em que a tinta cai (0 cai primeiro), G = escorrido, B = variação da tinta/zinco | ferrugem: cor do ferro nu | normal (OpenGL)
import numpy as np,cv2,os; O=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../../../unreal/prontos/kit-portao')+'/'; N=3072; M=1.20; g=np.random.default_rng(118); fy=np.fft.fftfreq(N,M/N)[:,None].astype('f4'); fx=np.fft.rfftfreq(N,M/N)[None].astype('f4')
def ru(tam,exp=1.8,ex=1.,ey=1.,corte=None):   # ruído que emenda: tam = mancha maior em metros; ex/ey esticam
    f=np.sqrt((fx*ex)**2+(fy*ey)**2); a=np.where(f<1/tam*.5,0,1/(f+1/tam)**exp); a=a if corte is None else a*np.exp(-(f*corte)**2); r=np.fft.irfft2(np.fft.rfft2(g.standard_normal((N,N),dtype='f4'))*a,s=(N,N)).astype('f4'); r-=r.mean(); r/=r.std(); return r
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1)); lin=lambda h:np.array([((int(h[i:i+2],16)/255+.055)/1.055)**2.4 for i in(0,2,4)],'f4'); mx=lambda a,b,m:a+(b-a)*m[...,None]; bl=lambda a,s:cv2.GaussianBlur(cv2.copyMakeBorder(a,64,64,64,64,cv2.BORDER_WRAP),(0,0),s*N/M)[64:-64,64:-64]
def igual(a): q=np.quantile(a[::4,::4],np.linspace(0,1,513)); return np.interp(a,q,np.linspace(0,1,513)).astype('f4')   # 30% de idade = 30% de ferro nu
# ordem de queda: ilha com contorno quebradiço + pipoco isolado + risco de uso
q=1.1*ru(.60,2.5)+.75*ru(.16,2.1)+.50*ru(.05,1.9)+.16*ru(.012,1.6); pip=ru(.016,2.4); q-=2.6*ss(2.1,2.9,pip); ris=ru(.5,1.5,14.,.35); q-=1.1*ss(2.5,3.2,ris); R=igual(q)
esc=ru(.9,1.9,.18,11.)*.7+ru(.4,1.8,.22,30.)*.55; G=np.clip(ss(-.2,1.7,esc)*(.55+.45*ss(-1,1,ru(.10,1.8))),0,1)
v=.5+.16*ru(.5,2.2)+.07*ru(.06,1.8); esp=ru(.022,2.2); esp=np.round(igual(esp)*7)/7; B=np.clip(.6*v+.4*(.5+.5*(esp-.5)),0,1)
gr=ru(.0022,1.2,corte=.0006); pin=ru(.012,1.7,1.,7.); on=ru(.35,2.6); H=.000010*gr+.000014*pin+.00016*on; H+=.00010*ss(.0,.03,R-.02)-.00010   # grão, cerda de pincel, chapa que ondula
ch=np.stack([np.roll(H,1,1)-np.roll(H,-1,1),np.roll(H,1,0)-np.roll(H,-1,0)],-1)*(N/M/2); ch[...,1]*=-1; n=np.dstack([ch,np.ones((N,N),'f4')]); n/=np.linalg.norm(n,axis=2)[...,None]
f1,f2,f3=ru(.06,1.9),ru(.010,1.6),ru(.0028,1.2); c=np.broadcast_to(lin('54301f'),(N,N,3)).copy(); c=mx(c,lin('6e3e22'),ss(.2,1.6,f1+.5*f2)*.75); c=mx(c,lin('2c1a14'),ss(.3,1.7,-f1+.6*f2)*.75); c=mx(c,lin('8f5529'),ss(1.0,2.2,f2+.5*f3)*.55); c*=(1+.14*f3)[...,None]; c*=.80*(1+.10*f2)[...,None]
sr=lambda a:(np.where(np.clip(a,0,1)<=.0031308,a*12.92,1.055*np.clip(a,1e-6,1)**(1/2.4)-.055)); w=lambda n_,a,q_=92:cv2.imwrite(O+n_,(np.clip(a[...,::-1],0,1)*255+.5).astype('u1'),[1,q_])
w('T_kit_ferro_mascara.png',np.dstack([R,G,B])); w('T_kit_ferro_normal.jpg',n*.5+.5,93); w('T_kit_ferro_ferrugem.jpg',sr(c),90); print({f:os.path.getsize(O+f)>>10 for f in os.listdir(O)})
