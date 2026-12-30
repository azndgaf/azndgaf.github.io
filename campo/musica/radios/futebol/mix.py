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

def tom(fr,d,h=6,dec=5):
    t=np.arange(int(d*R))/R; y=sum(np.sin(2*np.pi*fr*k*t+k)/k**1.2 for k in range(1,h)); return np.repeat((y*np.exp(-t*dec)*np.clip(t/.004,0,1))[:,None],2,1)
def bordas(x,a=.02,b=.06): n=len(x); t=np.arange(n)/R; return x*(np.clip(t/a,0,1)*np.clip((n/R-t)/b,0,1))[:,None]
def tr(p,a,b=None): x=le(p); return bordas(x[int(a*R):int(b*R) if b else None])
T=86.; n=int(T*R); tor=le('v2/torcida.mp3'); tor/=rms(tor); rug=le('v2/rugido.mp3'); rug/=rms(rug[int(7*R):int(12*R)])
def loop(x,T):
    o=np.zeros((int(T*R),2)); q=0; xf=2.
    while q<T: y=bordas(x,xf if q else .01,xf); poe(o,y,q); q+=len(x)/R-xf
    return o
GG=50.45
# ---- Gino: tudo no mesmo tratamento, para soar um microfone so
g1,g2,g3=le('v2/g1.mp3'),le('v2/g2.mp3'),le('v2/g3.mp3'); r=le('v2/r.mp3')
def vz(x,lo,hi,alvo): # compressor mais leve que a v1: mantem sussurro baixo e grito alto
    x=f(f(x,'highpass',lo),'lowpass',hi); e=np.sqrt(f(x.mean(1)**2,'lowpass',7,1).clip(1e-9)); x=x*((np.maximum(e,.02)/.14)**-.33)[:,None]; return x*alvo/rms(x[np.abs(x).mean(1)>.02])
V=np.zeros((n,2)); poe(V,bordas(vz(g1,90,8500,.13)),0.6); poe(V,bordas(vz(g2,90,8500,.14)),29.3); G3=vz(g3,90,8500,.115); poe(V,bordas(G3[:int(4.05*R)]),56.0); poe(V,bordas(G3[int(5.3*R):]),67.3)
rr=vz(r,320,3600,.12); rr=np.tanh(rr*2.4)/2.0; W=np.zeros((n,2)); poe(W,bordas(rr[:int(7.35*R)]),22.75); poe(W,bordas(rr[int(8.25*R):]),59.6)
ab=env(V+W); amb=loop(tor,T)*curva(n,(0,0),(.5,.040),(12,.045),(16,.075),(18,.03),(28,.035),(40,.05),(49,.075),(60,.07),(70,.05),(80,.06),(83,0),(86,0))
m=amb*(1-.25*ab); u=bordas(rug[int(3.0*R):int(6.3*R)],.6,1.6); poe(m,u,14.2,.10); g=rug*curva(len(rug),(0,0),(3,.2),(6.4,.8),(6.7,1),(10,.9),(16,.6),(22,0)); poe(m,g,GG-6.62,.115*1.0)
chi=f(rng.normal(size=(n,2)),'bandpass',[500,3200]); lig=np.zeros((n,1)); 
for a,b in((22.6,30.2),(59.5,67.2)): lig[int(a*R):int(b*R)]=1
m+=chi*lig*.006+loop(tor,T)*lig*.05          # microfone do reporter aberto no campo
m+=V+sala(V)*.045+W
for k,(fr,q) in enumerate(((523,0),(523,.16),(392,.32),(659,.64))): poe(m,sala(tom(fr,1.2))*.4+tom(fr,1.2),81.6+q,.09)
fim(m[:int(84.6*R)],'boato-jogo.mp3',-16)
# ---- Kaue
GK=GG+8.4; V=np.zeros((n,2)); k1,k2,a0,old=le('v2/k1.mp3'),le('v2/k2.mp3'),le('kaue0.mp3'),le('kaue.mp3'); vk=lambda x:vz(x,100,13000,.13)
Q2=GK-11.42; K1=8.1; poe(V,bordas(vk(k1)),K1); poe(V,bordas(vk(old)[int(14.75*R):int(21.05*R)]),K1+26.8+1.6); K2=vk(k2); K2*=curva(len(K2),(0,1),(16.5,1),(19,1.75),(30,1.75)); poe(V,bordas(K2),Q2); FIMV=Q2+len(k2)/R
print('k1',K1,'velho',K1+27.5,K1+27.5+21.05-14.75,'k2',Q2,'gol',GK,'fim',FIMV)
vin=vk(a0)[:int(2.75*R)]; vin=bordas(f(vin,'highpass',200)); D=np.zeros((n,2)); 
for i in range(5): poe(D,vin,3.4+i*.357,.9*.42**i)
ab=env(V+D*.7); B=60/126; ini=GK-120*B; bed=np.zeros((n,2))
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
for i in range(-4,end):
    q=ini+i*B
    if q<-.4: continue
    cai=i>=120; sub=104<=i<113; vazio=113<=i<120; comp=(i//4)%4; fr=FA[comp]
    if vazio:
        if i%2: poe(bed,bk,q,.22)
        continue
    poe(bed,bk,q,.55); poe(bed,ch,q+B/4,.08); poe(bed,ch,q+B*.75,.08); poe(bed,oh,q+B/2,.12)
    if i%2: poe(bed,cl,q,.24)
    for s,l in((.5,.4),(.75,.2)) if not cai else ((.25,.22),(.5,.22),(.75,.22)): poe(bed,baixo(fr*(2 if s==.75 and i%4==3 else 1),l*B),q+s*B,.20 if cai else .17)
    co=700 if i<60 else 1100
    if sub: co=1200+(i-104)*420
    if cai: co=6000
    for s in((0,.75) if i%2==0 else (.5,)): poe(bed,acorde(fr,AC[comp],.4,co),q+s*B,.32 if cai else .2)
i0=ini+112*B; d=GK-i0; t=np.arange(int(d*R))/R; x=rng.normal(size=(len(t),2)); up=np.zeros_like(x)
for j in range(12): w=np.clip(1-np.abs(t/d*12-j-.5),0,1); up+=f(x,'bandpass',[400*1.28**j,700*1.28**j])*w[:,None]
poe(bed,up*(t/d)[:,None]**2,i0,.35); poe(bed,ruido(2.6,3000,1.6),GK,.3); s=np.arange(int(1.2*R))/R; poe(bed,np.repeat((np.sin(2*np.pi*(38*s+3*(1-np.exp(-s*9))))*np.exp(-s*3))[:,None],2,1),GK,.6)
bed*=.142/rms(bed[int(GK*R):int((GK+8)*R)]); bed*=curva(n,(0,0),(.25,1),(GK+9,1),(GK+13,.45),(T,.45)); m=bed*(1-.80*ab)
pr=f(rug,'lowpass',420); poe(m,sala(pr)*.5+pr*.6,GG-6.62,.075)                       # o predio grita antes dele
for q in(0,.21,.40): t=np.arange(int(.18*R))/R; poe(m,sala(np.repeat((np.sin(2*np.pi*95*t)*np.exp(-t*38))[:,None],2,1)),Q2+14.0+q,.30)   # a mae bate na parede
m+=V+sala(V)*.03+D*.8+sala(D)*.15
song=le('mind-your-hands.mp3',0,14); on=int(np.argmax(np.abs(song).mean(1)>.05)); song=song[on:]; song*=.17/rms(song[:R*7]); cut=int((FIMV-.1)*R); m[cut:]*=curva(n-cut,(0,1),(.05,0),(99,0)); poe(m,ruido(1.4,2500,3),FIMV-.1,.2); z=84.6-FIMV; song*=curva(len(song),(0,1),(z-2.2,1),(z,0),(99,0)); poe(m,song,FIMV-.05,1.1)
fim(m[:int(84.6*R)],'teto-jogo.mp3',-15)
