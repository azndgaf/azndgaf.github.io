# Motor de batida da Direcao: tudo sintetizado aqui, menos a guitarra (amostras Karoryfer, via tonejs-instruments, CC BY 3.0).
import numpy as np, soundfile as sf, glob, os, re
from scipy.signal import butter, sosfilt, fftconvolve, resample_poly
from pedalboard import Pedalboard, Chorus, Limiter, Compressor, HighpassFilter, LowpassFilter, LowShelfFilter, HighShelfFilter, PeakFilter, Delay, Gain
SR=44100; R=np.random.default_rng(7)
hz=lambda m:440*2**((m-69)/12)
NOTA={n:i for i,n in enumerate(['C','C#','D','D#','E','F','F#','G','G#','A','A#','B'])}
def N(s): m=re.match(r'([A-G]#?)(-?\d)',s); return NOTA[m[1]]+12*(int(m[2])+1)
def T(d): return np.arange(int(d*SR))/SR
def filt(x,t,f,o=2): return sosfilt(butter(o,np.array(f)/(SR/2),t,output='sos'),x,axis=0)
def fim(x,ms=5): k=min(len(x),int(ms*SR/1000)); x=x.copy(); x[-k:]*=(np.linspace(1,0,k) if x.ndim==1 else np.linspace(1,0,k)[:,None]); return x
def est(x,p=0): a=(p+1)*np.pi/4; return np.stack([x*np.cos(a),x*np.sin(a)],1)*1.414
def sat(x,d): return np.tanh(x*d)/np.tanh(d)
# ---------- bateria
def kick(f0=170,f1=48,d=.32,cl=.35,dr=1.8):
    t=T(d); f=f1+(f0-f1)*np.exp(-t*38)+90*np.exp(-t*260); x=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*8.5)
    x+=cl*filt(R.normal(0,1,len(t)),'high',2500)*np.exp(-t*420)*.5; return fim(sat(x,dr),20)
def b808(m,d,desliza=None,dr=2.2,ataque=.45,queda=1.1):
    t=T(d+.06); f=np.full(len(t),hz(m))
    if desliza:
        q,alvo,dur=desliza; r=np.clip((t-q)/dur,0,1); r=r*r*(3-2*r); f=hz(m+(alvo-m)*r)
    f=f*(1+1.6*np.exp(-t*55)); ph=2*np.pi*np.cumsum(f)/SR; e=np.exp(-t*queda)*np.minimum(1,t/.002)
    x=np.sin(ph)*e; y=sat(x+.05*np.sin(2*ph)*e,dr); y=.72*y+.28*np.sin(ph)*e
    y+=ataque*filt(R.normal(0,1,len(t)),'low',3500)*np.exp(-t*230)*.25
    y=filt(y,'low',min(9000,1400+dr*900)); e2=np.ones(len(t)); k=int(.055*SR); e2[-k:]=np.linspace(1,0,k)**1.5; return y*e2
def snare(tom=188,br=1.0,d=.26):
    t=T(d); x=np.sin(2*np.pi*tom*t*(1+.25*np.exp(-t*90)))*np.exp(-t*26)*.75+np.sin(2*np.pi*tom*1.78*t)*np.exp(-t*34)*.35
    n=filt(R.normal(0,1,len(t)),'high',1300); n=n+.6*filt(n,'band',[3200,8200]); x=x+br*.42*n*(np.exp(-t*21)*.8+np.exp(-t*120)*.8); return fim(sat(x,1.7),20)
def clap(d=.3):
    t=T(d); n=filt(R.normal(0,1,len(t)),'band',[900,5200]); e=sum(np.exp(-np.maximum(t-q,0)*260)*(t>=q) for q in(0,.0105,.021))+1.1*np.exp(-np.maximum(t-.03,0)*19)*(t>=.03); return fim(sat(n*e*.8,1.5),20)
def rim():
    t=T(.09); return fim(sat((np.sin(2*np.pi*1720*t)*np.exp(-t*110)+.8*np.sin(2*np.pi*455*t)*np.exp(-t*85)+.2*R.normal(0,1,len(t))*np.exp(-t*300)),1.4),8)
def metal(t,esc): return sum(np.sign(np.sin(2*np.pi*f*esc*t+i)) for i,f in enumerate((205.3,304.4,369.6,522.7,540,800)))/6
def hat(d=.045,esc=1.55,br=1.0):
    t=T(d*4 if d<.1 else d*2.2); x=.6*metal(t,esc)+.5*R.normal(0,1,len(t)); x=filt(x,'high',6800,4); return fim(x*np.exp(-t/d*1.25)*br,4)
def aberto(d=.26): t=T(.42); x=filt(.6*metal(t,1.5)+.5*R.normal(0,1,len(t)),'high',6200,4); return fim(x*np.exp(-t/d*1.9),30)
def cowbell(m,d=.42,dr=1.6,des=0):
    t=T(d); f=hz(m+des); a=2*np.abs(2*((f*t)%1)-1)-1; q=lambda g:np.tanh(6*np.sin(2*np.pi*g*t)); x=.62*q(f)+.5*q(f*1.4815)+.12*a
    x=filt(x,'band',[max(150,f*.75),min(9500,f*7.5)]); e=.62*np.exp(-t*38)+.42*np.exp(-t*7.5); return fim(sat(x*e*1.25,dr),25)
# ---------- melodia
def sino(m,d=2.2,r=3.51,ind=2.4,cents=0):
    t=T(d); f=hz(m+cents/100); mod=np.sin(2*np.pi*f*r*t)*ind*np.exp(-t*5.5); x=np.sin(2*np.pi*f*t+mod)*np.exp(-t*2.3)+.28*np.sin(2*np.pi*f*2.003*t)*np.exp(-t*3.6); return fim(x*np.minimum(1,t/.0015)*.7,60)
def caixinha(m,d=1.6):
    t=T(d); f=hz(m); x=np.sin(2*np.pi*f*t)*np.exp(-t*3.8)+.35*np.sin(2*np.pi*f*3.0*t)*np.exp(-t*9)+.12*np.sin(2*np.pi*f*6.27*t)*np.exp(-t*24); return fim(x*np.minimum(1,t/.001),60)
def pluck(m,d=1.1,corte=2600):
    t=T(d); f=hz(m); x=sum(((f*(1+c)*t+p)%1*2-1) for c,p in((0,0),(.0045,.3),(-.0052,.7)))/3; lento=filt(x,'low',650); med=filt(x,'low',corte); e=np.exp(-t*9); return fim((med*e+lento*(1-e))*np.exp(-t*2.6)*np.minimum(1,t/.002),60)
def pad(ms,d,corte=1100,ataque=.5,coro=0.):
    t=T(d+.8); o=np.zeros((len(t),2))
    for m in ms:
        for c in(-9,-4,1,5,11):
            f=hz(m+c/100)*(1+.0012*np.sin(2*np.pi*(.21+.05*c/10)*t+c)); s=((np.cumsum(f)/SR+R.random())%1)*2-1; o+=est(s,c/13)
    o=o/len(ms)/5
    if coro>0:
        v=sum(g*filt(o,'band',[a,b],1) for a,b,g in((560,860,1.6),(980,1320,1.0),(2350,2900,.55))); o=(1-coro)*filt(o,'low',corte)+coro*v*1.7
    else: o=filt(o,'low',corte)
    e=np.minimum(1,t/ataque)*np.clip((d+.8-t)/.8,0,1); return o*e[:,None]
AM={}
for p in glob.glob(os.path.dirname(os.path.abspath(__file__))+'/ti/samples/guitar-electric/*.wav'):
    x,s=sf.read(p); x=x if x.ndim==1 else x.mean(1); n=os.path.basename(p)[:-4].replace('s','#'); 
    if s!=SR: x=resample_poly(x,SR,s)
    i=np.argmax(np.abs(x)>.02*np.abs(x).max()); AM[N(n)]=(x[max(0,i-60):]/np.abs(x).max())
AM.pop(37,None)
def guitarra(m,d,vel=1.0,abafa=0):
    b=min(AM,key=lambda k:abs(k-m)); r=2**((m-b+R.normal(0,.025))/12); x=AM[b]; n=min(int(len(x)/r)-2,int((d+.25)*SR)); q=np.arange(n)*r; y=np.interp(q,np.arange(len(x)),x)
    y=filt(y,'low',min(9000,1800+5200*vel)); t=np.arange(n)/SR
    if abafa: y=y*np.exp(-t*abafa)
    e=np.ones(n); k=min(n,int(.22*SR)); e[-k:]=np.linspace(1,0,k)**1.3; return y*e*vel
# ---------- efeito
def ir(d,agudo=.45,pre=.012,seed=1):
    g=np.random.default_rng(seed); t=T(d); o=[]
    for c in range(2):
        n=g.normal(0,1,len(t)); lo=filt(n,'low',900); mi=filt(n,'band',[900,4000]); hi=filt(n,'high',4000); o.append(lo*np.exp(-t*6.9/d)+mi*np.exp(-t*8.5/d)+agudo*hi*np.exp(-t*15/d))
    x=np.stack(o,1); x=np.vstack([np.zeros((int(pre*SR),2)),x]); return filt(x/np.sqrt((x**2).sum(0)),'high',160)
def reverb(x,d,mix,agudo=.45,seed=1):
    w=np.stack([fftconvolve(x[:,c],ir(d,agudo,seed=seed)[:,c])[:len(x)] for c in(0,1)],1); return x*(1-mix*.35)+w*mix*1.9
def eco(x,s,fb=.35,mix=.25,corte=3000):
    k=int(s*SR); w=np.zeros_like(x); g=1.; src=filt(x,'low',corte)
    for i in range(1,7):
        g*=fb if i>1 else 1.
        if k*i>=len(x): break
        z=np.zeros_like(x); z[k*i:]=src[:-k*i]*g; w+=z[:,::-1] if i%2 else z
    return x+w*mix
def fita(x,wow=.0011,flut=.00025,corte=8200,chia=.0016,dr=1.35,seed=3):
    g=np.random.default_rng(seed); t=np.arange(len(x))/SR; d=wow*SR*.9*np.sin(2*np.pi*.55*t+1)+wow*SR*.5*np.sin(2*np.pi*1.31*t)+flut*SR*np.sin(2*np.pi*6.7*t); q=np.arange(len(x))+d; y=np.stack([np.interp(q,np.arange(len(x)),x[:,c]) for c in(0,1)],1)
    y=sat(y,dr); y=filt(filt(y,'low',corte),'high',45); return y+filt(g.normal(0,1,y.shape),'high',1200)*chia
def vinil(n,g=.02,seed=5):
    r=np.random.default_rng(seed); x=np.zeros((n,2)); k=int(n/SR*9); i=r.integers(0,n-60,k); 
    for a in i: x[a:a+40]+=(r.normal(0,1,(40,1))*np.exp(-np.arange(40)/6)[:,None])*r.random()**3*np.array([[r.random(),r.random()]])
    return filt(x,'high',900)*g*6+filt(r.normal(0,1,x.shape),'band',[300,2500])*g*.06
def fx(x,*p): return Pedalboard(list(p))(x.T.astype(np.float32),SR).T.astype(float)
PESO={'hat':2.5,'caixa':1.5,'caixa2':1.5,'808':.58,'kick':1.0}
class Mesa:
    def __init__(s,bpm,compassos,swing=0.): s.b=60/bpm; s.n=int((compassos*4*s.b+5)*SR); s.c={}; s.sw=swing; s.bomba=[]
    def t(s,beat): 
        k=round(beat*4); 
        return (beat+(s.sw*.25 if abs(beat*4-k)<1e-3 and k%2 else 0))*s.b
    def poe(s,canal,x,beat,g=1.,p=0.,hum=.0):
        o=s.c.setdefault(canal,np.zeros((s.n,2))); i=int((s.t(beat)+R.normal(0,hum))*SR); i=max(0,i); y=est(x,p) if x.ndim==1 else x; k=min(len(y),s.n-i)
        if k>0: o[i:i+k]+=y[:k]*g*PESO.get(canal,1)
    def bombeia(s,x,q=.5,rel=.16):
        e=np.ones(s.n); 
        for b in s.bomba:
            i=int(s.t(b)*SR); k=int(rel*2.5*SR); t=np.arange(k)/SR; c=1-q*np.exp(-t/rel); j=min(k,s.n-i); e[i:i+j]=np.minimum(e[i:i+j],c[:j])
        return x*filt(e-1,'low',60,1)[:,None]+x
def mestre(x,alvo=-10.5,brilho=0.,grave=0.,pres=0.):
    import pyloudnorm as pl
    x=filt(x,'high',26); x=fx(x,LowShelfFilter(90,grave),HighShelfFilter(7500,brilho),PeakFilter(3300,pres,.7),PeakFilter(260,-1.5,.9),Compressor(-14,1.5,25,160)); 
    lo=filt(x,'low',130); mono=lo.mean(1,keepdims=True); x=x-lo+mono  # grave no centro
    m=pl.Meter(SR); lim=Limiter(-1.0,120)
    def fim_(g): y=x*g; y=np.where(np.abs(y)<.6,y,np.sign(y)*(.6+.36*np.tanh((np.abs(y)-.6)/.36))); return fx(y,Gain(-.3)) 
    lo_,hi_=-30.,30.
    for _ in range(14):
        md=(lo_+hi_)/2; l=m.integrated_loudness(fim_(10**(md/20)))
        if l<alvo: lo_=md
        else: hi_=md
    y=fim_(10**(lo_/20)); pk=np.abs(resample_poly(y,4,1,axis=0)).max(); y=y*min(1,10**(-1/20)/pk); return y,m.integrated_loudness(y)
def salva(nome,x,titulo):
    e=int(3.5*SR); x=x.copy(); x[-e:]*=(np.linspace(1,0,e)**1.5)[:,None]; sf.write(nome+'.wav',x,SR,subtype='PCM_24'); os.system(f'ffmpeg -v error -y -i {nome}.wav -b:a 256k -metadata title="{titulo}" -metadata artist="Asen Studios" {nome}.mp3')
