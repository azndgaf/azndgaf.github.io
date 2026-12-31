# som da Liberdade: frase curta e nossa em escala japonesa (nao é a melodia pronta de filme), bloco, taiko, prato, e o dragao. tudo sintetizado aqui
import numpy as np,subprocess
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
R=44100; N=int(R*4.6); g=np.random.default_rng(4); M=np.zeros((N,2)); hz=lambda n:440*2**((n-69)/12)
def poe(x,t,v=1,pan=0): i=int(t*R); x=x[:max(0,N-i)]; M[i:i+len(x),0]+=x*v*np.cos((pan+1)*np.pi/4); M[i:i+len(x),1]+=x*v*np.sin((pan+1)*np.pi/4)
f=lambda x,a,b,o=2:sosfilt(butter(o,[a,b],'band',fs=R,output='sos'),x); lp=lambda x,a,o=2:sosfilt(butter(o,a,'low',fs=R,output='sos'),x)
def koto(n,d=1.1,br=.5,pal=.13):   # corda beliscada, com a palheta e a puxadinha de afinacao no ataque
    fr=hz(n); L=R/fr; T=int(d*R); I=int(L); z=g.uniform(-1,1,I); z=lp(np.tile(z,3),2200+5200*br)[I:2*I]; z-=z.mean(); k=max(1,int(I*pal)); z=z-np.roll(z,k); y=np.zeros(T); y[:I]=z; fa=L-I; dec=.9965-.0011*(n-60)/12
    b=y.tolist(); 
    for i in range(I+1,T): b[i]+=dec*((1-fa)*(.62*b[i-I]+.38*b[i-I-1])+fa*(.62*b[i-I-1]+.38*b[i-I-2 if i-I-2>=0 else 0]))
    y=np.array(b); y/=np.abs(y).max(); cl=f(g.normal(0,1,int(.012*R)),1800,7000)*np.linspace(1,0,int(.012*R))**2; y[:len(cl)]+=cl*.16; co=f(y,180,420)*.5+f(y,900,1500)*.35; y=y+co; y*=np.exp(-np.arange(T)/R*2.1); y[-400:]*=np.linspace(1,0,400); return y/np.abs(y).max()
def bloco(fr=1050): t=np.arange(int(.12*R))/R; return (np.sin(2*np.pi*fr*t)*np.exp(-t*62)+.5*np.sin(2*np.pi*fr*2.41*t)*np.exp(-t*95)+.2*f(g.normal(0,1,len(t)),900,4000)*np.exp(-t*220))
def taiko(fr=62,d=1.3): t=np.arange(int(d*R))/R; ph=2*np.pi*np.cumsum(fr*(1+.75*np.exp(-t*26)))/R; x=np.sin(ph)*np.exp(-t*4.4)+.45*np.sin(ph*1.59+.4)*np.exp(-t*8)+.25*np.sin(ph*2.3)*np.exp(-t*13); x+=lp(g.normal(0,1,len(t)),900)*np.exp(-t*48)*1.3; return np.tanh(x*1.5)
def prato(d=1.8): t=np.arange(int(d*R))/R; x=sum(np.sin(2*np.pi*q*t+g.uniform(0,6))*np.exp(-t*g.uniform(2,5)) for q in g.uniform(700,6800,42))/12; return (x+.35*f(g.normal(0,1,len(t)),3000,9000)*np.exp(-t*5))*(1-np.exp(-t*300))
def rugido(d=1.75):   # garganta: pulso grave rouco, tres ressonancias que abrem e fecham, ar por cima
    n=int(d*R); t=np.arange(n)/R; u=t/d; fr=(58+44*np.exp(-((u-.24)/.20)**2)-14*u)*(1+.05*lp(g.normal(0,1,n),14)*9); ph=np.cumsum(fr)/R; pul=(1-(ph%1))**3.2-.24; pul+=.55*((1-((ph*.5)%1))**3.5-.22); jit=1+.75*np.clip(lp(g.normal(0,1,n),42)*13,-1,1); ar=g.normal(0,1,n); src=pul*jit*1.0+ar*(.20+.32*np.clip(pul,0,1)); out=np.zeros(n); B=2048; w=np.hanning(B)
    for i in range(0,n-B,B//2):
        q=u[i+B//2]; ab=np.exp(-((q-.30)/.26)**2); F=np.fft.rfftfreq(B,1/R); S=np.fft.rfft(src[i:i+B]*w)*np.clip(F/260,.06,3.2)**.95; G=sum(a/(1+((F-c)/b)**2) for a,c,b in((1.0,210+330*ab,120),(.75,640+620*ab,190),(.42,1750+700*ab,420),(.13,3300,900),(.3,95,60))); out[i:i+B]+=np.fft.irfft(S*G,B)
    en=(1-np.exp(-t*16))*np.exp(-np.clip(u-.42,0,1)*5.2)*(1-np.clip((u-.93)/.07,0,1)); out=np.tanh(out/np.abs(out).max()*4.2)*en; return out+.22*np.sin(2*np.pi*np.cumsum(fr*.5)/R)*en
# ta-ra-ra-ra-ran  tan tan  tan tan : re mib sol la sib
P=[(0,74),(.095,74),(.19,74),(.285,75),(.38,74),(.60,70),(.76,69),(.98,67),(1.20,69)]
for k,(t,n) in enumerate(P): v=(.72 if k<4 else 1); poe(koto(n,1.3,.65),t,.52*v,-.18); poe(koto(n-12,1.2,.4,.2),t+.006,.30*v,.22); k>=4 and poe(koto(n-5 if n!=75 else n-7,1.1,.5),t+.012,.24,.08)
for t in(.38,.60,.76,.98,1.20): poe(bloco(1050 if t<1 else 860),t,.20,.45)
poe(taiko(66),0,.42); poe(taiko(74,.6),.98,.34,-.2); poe(taiko(56,1.6),1.20,.72); poe(prato(),1.20,.12,.3); poe(taiko(46,1.6),1.86,.66); poe(rugido(),1.90,.80); poe(rugido(1.6),1.915,.26,-.7); poe(rugido(1.7),1.925,.26,.7)
n=int(1.5*R); t=np.arange(n)/R; ir=np.stack([lp(g.normal(0,1,n),5200)*np.exp(-t*4.2) for _ in(0,1)],1); ir[:int(.012*R)]=0; ir/=np.sqrt((ir**2).sum(0)); MO=np.stack([fftconvolve(M[:,k],ir[:,k])[:N] for k in(0,1)],1); X=M+MO*.20; X=np.tanh(X*1.15); X*=.89/np.abs(X).max(); X[-int(.35*R):]*=np.linspace(1,0,int(.35*R))[:,None]**1.5
wavfile.write('liberdade_som.wav',R,(X*32767).astype('i2')); subprocess.run('ffmpeg -y -loglevel error -i liberdade_som.wav -b:a 224k liberdade-som.mp3',shell=True)
e=np.sqrt(np.convolve((X.mean(1))**2,np.ones(2205)/2205,'same')); print('volume a cada 0,25 s:',[round(20*np.log10(e[int(q*R)]+1e-6)) for q in np.arange(.05,4.5,.25)])
for a,b in((1.95,2.5),(2.5,3.2)): s=np.abs(np.fft.rfft(X[int(a*R):int(b*R)].mean(1)))**2; F=np.fft.rfftfreq(int(b*R)-int(a*R),1/R); print('rugido centro',round((s*F).sum()/s.sum()),'grave<150',round(s[F<150].sum()/s.sum(),2),'medio 150-1500',round(s[(F>150)&(F<1500)].sum()/s.sum(),2))
for tt,n in P: q=X[int((tt+.02)*R):int((tt+.09)*R)].mean(1); s=np.abs(np.fft.rfft(q*np.hanning(len(q)),65536)); F=np.fft.rfftfreq(65536,1/R); m=(F>380)&(F<700); print(n,round(hz(n)),round(F[m][s[m].argmax()]),end=' | ')
