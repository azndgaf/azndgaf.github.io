import numpy as np,subprocess
from scipy.signal import butter,sosfilt,fftconvolve
R=44100; rng=np.random.default_rng(7)
def le(p,ss=0,t=None):
    c=['ffmpeg','-v','error','-ss',str(ss)]+(['-t',str(t)] if t else [])+['-i',p,'-ac','2','-ar',str(R),'-f','f32le','-']
    return np.frombuffer(subprocess.run(c,capture_output=True).stdout,np.float32).reshape(-1,2).astype(float)
def f(x,k,fr,o=2): return sosfilt(butter(o,np.array(fr)/(R/2),k,output='sos'),x,axis=0)
def poe(m,x,t,g=1):
    i=int(t*R); 
    if i<0: x=x[-i:]; i=0
    n=min(len(x),len(m)-i); m[i:i+n]+=x[:n]*g
def rms(x): return np.sqrt((x**2).mean()+1e-12)
def voz(x,lo=95,hi=9000,alvo=.14):
    x=f(f(x,'highpass',lo),'lowpass',hi); e=np.sqrt(f(x.mean(1)**2,'lowpass',9,1).clip(1e-9)); g=(np.maximum(e,.012)/.14)**-.45   # compressor de radio
    x=x*g[:,None]; ativo=np.abs(x).mean(1)>.02; return x*alvo/rms(x[ativo])
def env(v,at=.05,so=.45):   # nivel da voz para abaixar o fundo
    e=np.abs(v).mean(1); q=441; k=e[:len(e)//q*q].reshape(-1,q).max(1); o=np.zeros_like(k); y=0
    for i,a in enumerate(k):
        a=min(1,a/.06); y+= (a-y)*(q/R/at if a>y else q/R/so); o[i]=y
    return np.interp(np.arange(len(v)),np.arange(len(k))*q,o)[:,None]
def curva(n,*p): return np.interp(np.arange(n)/R,[a for a,_ in p],[b for _,b in p])[:,None]
IR=(rng.normal(size=(int(1.6*R),2))*np.exp(-np.arange(int(1.6*R))/R*3.4)[:,None]); IR/=np.sqrt((IR**2).sum(0))
def sala(x): return np.stack([fftconvolve(x[:,c],IR[:,c])[:len(x)] for c in(0,1)],1)
MU=le('campo/som/arquivos/ambiente/multidao.mp3')
def torcida(T):
    n=int(T*R); o=np.zeros((n,2)); L=len(MU); xf=int(.5*R)
    for s,v in((0,1),(.37,.94),(.71,1.07)):
        idx=np.arange(n)*v+s*L; i=idx.astype(int)%(L-xf); y=MU[i]; w=np.clip(i/xf,0,1)[:,None]; y=y*np.sqrt(w)+MU[np.minimum(i+L-xf,L-1)]*np.sqrt(1-w)*(i<xf)[:,None]; o+=y
    return o/rms(o)
def berro(T):   # gol: rugido largo, sobe em 0,4 s e morre devagar
    n=int(T*R); x=rng.normal(size=(n,2)); a=f(x,'bandpass',[350,900])*1.2+f(x,'bandpass',[900,2300])*.8+f(x,'bandpass',[2600,3600])*.25
    t=np.arange(n)/R; m=1+.18*f(rng.normal(size=(n,1)),'lowpass',6,1)*300
    a=a/rms(a)*np.clip(m,.5,1.6)*(np.clip(t/.4,0,1)*np.exp(-np.maximum(t-3,0)/4.5))[:,None]; return a
def fim(m,p,alvo=-15):
    np.clip(m,-3,3,out=m); m=np.tanh(m*1.15)/1.15
    subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(R),'-ac','2','-i','-','-af',f'loudnorm=I={alvo}:TP=-1.2:LRA=11','-ar','44100','-b:a','160k',p],input=m.astype(np.float32).tobytes(),check=True)
# ---------- BOATO: Gino no estadio
T=74.; n=int(T*R); g=voz(le('gino.mp3')); V=np.zeros((n,2)); poe(V,g,0); ab=env(V)
t0=35.6; c=torcida(T); c=c*.5+sala(c)*.5
c*=curva(n,(0,.03),(4,.035),(9,.05),(12.4,.085),(13.4,.03),(24,.032),(29,.055),(34,.09),(35.6,.13),(41,.1),(50,.075),(55,.085),(58,.1),(66,.07),(70,0),(74,0))
m=c*(1-.35*ab); b=berro(16); poe(m,sala(b)*.5+b*.5,t0-.15,.12); u=berro(2.5); poe(m,sala(u),12.6,-.05)
V+=sala(V)*.10; m+=V
# vinheta da Boato: tres toques e um baque, depois que ele termina
def tom(fr,d,h=6,dec=5):
    t=np.arange(int(d*R))/R; y=sum(np.sin(2*np.pi*fr*k*t+k)/k**1.2 for k in range(1,h)); return np.repeat((y*np.exp(-t*dec)*np.clip(t/.004,0,1))[:,None],2,1)
for k,(fr,q) in enumerate(((523,0),(523,.16),(392,.32),(659,.64))): poe(m,sala(tom(fr,1.2))*.4+tom(fr,1.2),67.6+q,.10)
fim(m[:int(70.6*R)],'boato-jogo.mp3')
# ---------- TETO BAIXO: Kaue, mesma hora, 8 s atras
V=np.zeros((n,2)); a=le('kaue0.mp3'); k=le('kaue.mp3')[int(10.62*R):]
kk=np.concatenate([a[:int(18.45*R)],np.zeros((int(.25*R),2)),k]); vv=voz(kk,110,13000); poe(V,vv,7.75); GOL=7.75+18.45+.25+(28.25-10.62); FIMV=7.75+len(kk)/R; print('gol kaue',GOL,'fim',FIMV,'gol gino',t0)
ab=env(V); B=60/126; ini=GOL-88*B; bed=np.zeros((n,2)); kick=np.zeros(n)
def bumbo(): t=np.arange(int(.34*R))/R; y=np.sin(2*np.pi*(48*t+ 9*(1-np.exp(-t*34))/1.0))*np.exp(-t*8.5); y+=rng.normal(size=len(t))*np.exp(-t*700)*.25; return np.repeat(y[:,None],2,1)
def ruido(d,lo,dec): t=np.arange(int(d*R))/R; return f(rng.normal(size=(len(t),2)),'highpass',lo)*np.exp(-t*dec)[:,None]
bk,ch,oh,cl=bumbo(),ruido(.06,7500,70),ruido(.22,6500,16),f(ruido(.2,900,20),'lowpass',7000)
FA=[41.2,41.2,49.0,36.7]; AC=[[0,3,7,10],[0,3,7,10],[0,4,7,11],[0,5,7,10]]
def baixo(fr,d): t=np.arange(int(d*R))/R; y=np.tanh(2.2*(np.sin(2*np.pi*fr*t)+.5*np.sin(4*np.pi*fr*t)+.22*np.sign(np.sin(2*np.pi*fr*t))))*np.clip(t/.005,0,1)*np.clip((d-t)/.02,0,1); return np.repeat(y[:,None],2,1)
def acorde(fr,ns,d,co): 
    t=np.arange(int(d*R))/R; o=np.zeros((len(t),2))
    for q in ns:
        for j,dt in enumerate((-.12,.0,.11)): p=(fr*8*2**((q+dt)/12)*t+j*.31)%1*2-1; o[:,0]+=p*(1-.25*j); o[:,1]+=p*(.5+.25*j)
    return f(o,'lowpass',co)*(np.exp(-t*7)*np.clip(t/.004,0,1))[:,None]/len(ns)
end=int((FIMV-ini)/B)+1
for i in range(end):
    q=ini+i*B
    if q<-.4: continue
    cai=i>=88; sub=72<=i<88; comp=(i//4)%4; fr=FA[comp]
    vazio=86<=i<88
    if not vazio and not(sub and i>=80 and False): poe(bed,bk,q,.62 if not sub else .42)
    if not vazio:
        poe(bed,ch,q+B/4,.10); poe(bed,ch,q+B*.75,.10); poe(bed,oh,q+B/2,.13 if cai or not sub else .08)
        if i%2 and not sub: poe(bed,cl,q,.30)
        if not sub:
            for s,l in((.5,.4),(.75,.2)) if not cai else ((.25,.22),(.5,.22),(.75,.22)): poe(bed,baixo(fr*(2 if s==.75 and i%4==3 else 1),l*B),q+s*B,.26 if cai else .18)
        co=900 if i<40 else 1600
        if sub: co=1200+(i-72)*330
        if cai: co=6500
        for s in((0,.75) if i%2==0 else (.5,)): poe(bed,acorde(fr,AC[comp],.4,co),q+s*B,.34 if cai else .24)
    if sub:
        for r in range(1 if i<80 else 2 if i<84 else 4): poe(bed,cl,q+r*B/(1 if i<80 else 2 if i<84 else 4),.08+.012*(i-72))
i0=ini+72*B; d=GOL-i0; t=np.arange(int(d*R))/R; x=rng.normal(size=(len(t),2)); up=np.zeros_like(x)
for j in range(12): w=(np.abs(t/d*12-j-.5)<1)*np.clip(1-np.abs(t/d*12-j-.5),0,1); up+=f(x,'bandpass',[400*1.28**j,700*1.28**j])*w[:,None]
poe(bed,up*(t/d)[:,None]**1.5,i0,.55); poe(bed,ruido(2.6,3000,1.6),GOL,.3)
s=np.arange(int(1.2*R))/R; poe(bed,np.repeat((np.sin(2*np.pi*(38*s+3*(1-np.exp(-s*9))))*np.exp(-s*3))[:,None],2,1),GOL,.7)
bed*=curva(n,(0,.0),(.25,1),(T,1)); nb=rms(bed[int(GOL*R):int((GOL+8)*R)]); bed*=.17/nb
m=bed*(1-.62*ab); m+=V
song=le('mind-your-hands.mp3',0,16); on=int(np.argmax(np.abs(song).mean(1)>.05)); song=song[on:]; song*=.17/rms(song[:R*8]); 
cut=int((FIMV-.12)*R); m[cut:]*=curva(n-cut,(0,1),(.05,0),(99,0)); poe(m,ruido(1.4,2500,3),FIMV-.12,.2); song*=curva(len(song),(0,1),(10,1),(13.5,0),(99,0)); poe(m,song,FIMV-.05,1.12)
fim(m[:int(70.6*R)],'teto-jogo.mp3')
# ---------- MERCADO DA BOLA
g=voz(le('mercado.mp3')); cr=voz(le('craque.mp3'),260,4200); q1=1.55; q2=q1+len(g)/R+.25; T2=q2+len(cr)/R+2.4; n=int(T2*R); m=np.zeros((n,2)); V=np.zeros((n,2)); poe(V,g,q1); poe(V,cr*1.0+sala(cr)*.22,q2); ab=env(V)
for q,fr in((0,196),(.2,196),(.4,196),(.62,311),(T2-1.9,311),(T2-1.7,233),(T2-1.45,392)): 
    for h in(1,1.5,2): poe(m,sala(tom(fr*h,1.1,9,4))*.5+tom(fr*h,1.1,9,4),q,.045)
    poe(m,bk,q,.35)
bed=np.zeros((n,2))
for i in range(int((T2-1.9-q1+.3)/.2727)):
    q=q1-.2+i*.2727
    if i%2==0: poe(bed,baixo([49,49,58.3,43.7][(i//16)%4],.16),q,.12)
    poe(bed,ch,q,.12 if i%4!=2 else .2)
bed*=curva(n,(0,1),(q2-.3,1),(q2,.12),(T2-2.2,.3),(T2,0)); m+=bed*(1-.45*ab)+V
fim(m,'mercado-pronto.mp3')
