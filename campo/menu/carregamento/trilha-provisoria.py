# Trilha provisória do carregamento: ré menor, 78 BPM, 24 compassos em laço. Instrumentos FluidR3 GM (licença MIT); bateria, chuva e vinil sintetizados aqui.
import numpy as np, subprocess, os, urllib.request
from scipy.signal import butter, sosfilt, fftconvolve
SR=44100; BPM=78; T=60/BPM; BAR=4*T; NB=24; L=int(NB*BAR*SR); rng=np.random.default_rng(11)
N=['C','Db','D','Eb','E','F','Gb','G','Ab','A','Bb','B']; nome=lambda m:f"{N[m%12]}{m//12-1}"
os.makedirs('am',exist_ok=True); C={}
def am(inst,m):
    k=(inst,m)
    if k in C: return C[k]
    f=f'am/{inst}-{nome(m)}.mp3'
    if not os.path.exists(f): urllib.request.urlretrieve(f'https://raw.githubusercontent.com/gleitz/midi-js-soundfonts/gh-pages/FluidR3_GM/{inst}-mp3/{nome(m)}.mp3',f)
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).copy()
    p=np.argmax(np.abs(a).max(1)>.004); C[k]=a[p:]; return C[k]
def faixa(): return np.zeros((L,2),np.float32)
def poe(b,s,t,g=1,pan=0):
    i=int(t*SR)%L; s=s*np.array([np.sqrt((1-pan)/2),np.sqrt((1+pan)/2)],np.float32)*1.414*g; n=len(s)
    while n>0:
        k=min(n,L-i); b[i:i+k]+=s[:k]; s=s[k:]; n-=k; i=0      # o rabo volta para o começo: laço sem emenda
def nota(inst,m,dur,rel=.18):
    a=am(inst,m); n=min(len(a),int((dur+rel)*SR)); a=a[:n].copy(); r=min(n,int(rel*SR)); a[n-r:]*=np.linspace(1,0,r)[:,None]**1.5; return a
def filt(x,tipo,f,o=2): return sosfilt(butter(o,f,tipo,fs=SR,output='sos'),x,axis=0).astype(np.float32)
sw=lambda b:(int(b)+ (.0 if b%1==0 else (.61 if abs(b%1-.5)<.01 else (b%1)*1.08)))*T   # balanço
hum=lambda s=.008: rng.normal(0,s)
# harmonia: Dm9 | Bbmaj9 | Gm9 | Em7b5 A7b13  (ii-V menor, com substituta na volta)
AC={'Dm9':([53,57,60,64],38),'Bb':([53,57,60,62],34),'Gm9':([53,57,58,62],31),'Em7':([52,55,58,62],40),'A7':([49,55,58,61+0],33),'Eb':([53,55,58,62],39),'Dm6':([53,57,59,64],38)}
PROG=[['Dm9'],['Dm6'],['Bb'],['Bb'],['Gm9'],['Gm9'],['Em7','A7'],['Dm9','Eb']]
rh,bx,tp,vi,dr=[faixa() for _ in range(5)]
for c in range(NB):
    p=PROG[c%8]; t0=c*BAR; intro=c<4; ult=c>=22
    for j,a in enumerate(p):
        v,b=AC[a]; ini=j*2; dur=(4/len(p))
        for g,(tt,d,am_) in enumerate([(ini,dur*T*.96,.34)]+([(ini+1.5,T*.45,.16),] if len(p)==1 and c%2 else [])+([(ini+2.5,T*1.2,.2)] if len(p)==1 and c%4==2 else [])):
            for k,m in enumerate(v): poe(rh,nota('electric_piano_1',m,d,.5),t0+sw(tt)+k*.012+abs(hum()),am_*rng.uniform(.85,1.05),-.15+.1*k)
        if not intro and not ult:
            q=b+7 if b+7<48 else b-5; ln=[(0,b,1.35,1),(1.5,b,.4,.6),(2,q,.9,.8),(3.5,b+(1 if c%2 else -1)+0,.35,.5)] if len(p)==1 else [(0,b,1.1,1),(1.5,q,.4,.6)]
            for (o,m,d,g) in ln: poe(bx,nota('acoustic_bass',m,d*T,.09),t0+sw(ini+o)+abs(hum(.006)),.62*g*rng.uniform(.9,1.05))
        elif c>=2 or ult: poe(bx,nota('acoustic_bass',b,dur*T*.9,.3),t0+ini*T,.45)
    # violão: batida de samba canção, só de vez em quando
    if c%8 in(2,3,6,7) and c>=8 and not ult:
        v=AC[p[0]][0]
        for o in(.5,1.5,2,3.25):
            vv=AC[p[-1]][0] if o>=2 else v
            for k,m in enumerate(vv[1:]): poe(vi,nota('acoustic_guitar_nylon',m+ (12 if m<56 else 0),T*.4,.15),t0+sw(o)+k*.009+abs(hum()),.15*rng.uniform(.7,1),.42)
# trompete com surdina, frases curtas e espaço entre elas
for c,fr in {4:[(1.5,69,.5),(2,72,.45),(2.5,74,1.6)],6:[(2.5,70,.45),(3,69,.5),(3.5,65,2)],10:[(0.5,77,.9),(1.5,76,.4),(2,74,1.9)],12:[(1.5,70,.4),(2,69,.45),(2.5,67,.4),(3,65,2.2)],14:[(1,64,.45),(1.5,67,.45),(2,70,.8),(3,69,2)],18:[(0.5,72,.5),(1,74,2.4)],20:[(1.5,77,.45),(2,74,.45),(2.5,72,.45),(3,70,1.8)],22:[(1,69,.9),(2,65,.9),(3,62,3)]}.items():
    for o,m,d in fr:
        a=nota('muted_trumpet',m,d*T,.22); n=len(a); q=np.arange(n)/SR; vb=.0016*np.sin(2*np.pi*5.1*q)*np.clip((q-.25)*3,0,1); ix=np.clip(np.arange(n)+vb*SR*.18,0,n-1); a=np.stack([np.interp(ix,np.arange(n),a[:,k]) for k in(0,1)],1).astype(np.float32); a*=np.clip(q/.035,0,1)[:,None]
        poe(tp,a,c*BAR+sw(o)+.02+abs(hum()),.3,.22)
# bateria
def bumbo():
    n=int(.34*SR);q=np.arange(n)/SR;f=47+75*np.exp(-q*34);s=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-q*11)+.12*rng.normal(size=n)*np.exp(-q*260);return np.tanh(np.stack([s,s],1).astype(np.float32)*1.5)
def caixa(g=1):
    n=int(.3*SR);q=np.arange(n)/SR;r=filt(rng.normal(size=(n,2)),'bandpass',[900,6500]);c=np.sin(2*np.pi*183*q)*np.exp(-q*30)*.6+np.sin(2*np.pi*331*q)*np.exp(-q*42)*.3;return np.tanh((r*np.exp(-q*19)[:,None]*.75+c[:,None])*1.3).astype(np.float32)*g
def chim(d): n=int(.12*SR);q=np.arange(n)/SR;return filt(rng.normal(size=(n,2)),'highpass',6500)*np.exp(-q*d)[:,None].astype(np.float32)
def vass():
    n=int(.42*SR);q=np.linspace(0,1,n);return filt(rng.normal(size=(n,2)),'bandpass',[1500,7500])*(np.sin(np.pi*q)**1.6)[:,None].astype(np.float32)
def pand(): n=int(.09*SR);q=np.arange(n)/SR;s=filt(rng.normal(size=(n,2)),'bandpass',[4200,9500])*(np.exp(-q*40)*(1+.6*np.sin(2*np.pi*61*q)))[:,None];return s.astype(np.float32)
for c in range(4,22):
    t0=c*BAR; at=.012
    for o,g in [(0,1),(1.5 if c%2 else 2.5,.7),(2.5 if c%2 else 3.75,.5 if c%4==3 else .0 if c%2==0 else .75)]:
        if g: poe(dr,bumbo(),t0+sw(o),.62*g)
    for o in(1,3): poe(dr,caixa(),t0+o*T+at+abs(hum(.004)),.34*rng.uniform(.92,1.05),.05)
    if c%4==3: poe(dr,caixa(.35),t0+sw(3.5)+.01,.3)
    for h in range(8): poe(dr,chim(55 if h%2==0 else 38),t0+sw(h/2)+hum(.004),(.085 if h%2==0 else .055)*rng.uniform(.75,1.1),-.3)
    for h in range(4): poe(dr,vass(),t0+h*T-.05+ (T*.5 if h%2 else 0),.05,.3)
    if c>=8:
        for h in range(16): poe(dr,pand(),t0+(h/4+(.04 if h%2 else 0))*T,.03*(1.5 if h%4 in(0,3) else .7),.5)
# acabamento
q=np.arange(L)/SR; k=round(4.4*L/SR)/(L/SR); tr=np.sin(2*np.pi*k*q)*.16; rh*=np.stack([1+tr,1-tr],1).astype(np.float32); rh=filt(rh,'lowpass',3400)
def sala(x,seg,bri,g):
    n=int(seg*SR); ir=rng.normal(size=(n,2))*np.exp(-np.arange(n)/SR*(6.9/seg))[:,None]; ir=filt(filt(ir,'lowpass',bri),'highpass',250); ir/=np.sqrt((ir**2).sum(0)); y=np.stack([fftconvolve(x[:,j],ir[:,j]) for j in(0,1)],1); o=y[:L].copy(); o[:len(y)-L]+=y[L:]; return o.astype(np.float32)*g
tp=filt(tp,'lowpass',4200)*.55+sala(tp,2.8,3200,.5); rh=rh+sala(rh,1.8,2600,.2); vi=vi*.9+sala(vi,1.6,3500,.25); dr=filt(dr,'lowpass',8200); dr=dr+sala(dr,.5,5000,.12); bx=filt(bx,'lowpass',1500)
def laco(x,n):       # ruído contínuo que emenda no laço
    f=np.linspace(0,1,n)[:,None]; x[:n]=x[:n]*np.sqrt(f)+x[L:L+n]*np.sqrt(1-f); return x[:L]
ch=laco(filt(filt(rng.normal(size=(L+SR,2)),'highpass',500,1),'lowpass',5200,1),SR)*.016*(1+.25*np.sin(2*np.pi*3*q/(L/SR)))[:,None]
for _ in range(900):
    n=int(.03*SR); p=np.arange(n)/SR; f=rng.uniform(1100,3600); s=(np.sin(2*np.pi*f*p*(1+p*6))*np.exp(-p*190))[:,None]*np.ones((1,2)); poe(ch,s.astype(np.float32),rng.uniform(0,L/SR),rng.uniform(.004,.02),rng.uniform(-.9,.9))
vn=np.zeros((L,2),np.float32)
for _ in range(620):
    i=rng.integers(0,L-60); vn[i:i+rng.integers(2,9)]+=rng.normal(0,1)*rng.uniform(.01,.07)
vn=filt(vn,'bandpass',[600,7000])+laco(filt(rng.normal(size=(L+SR,2)),'lowpass',900,1),SR).astype(np.float32)*.0035
for n,x in dict(rhodes=rh,baixo=bx,trompete=tp,violao=vi,bateria=dr,chuva=ch,vinil=vn).items(): print(n,'rms dB',round(20*np.log10(np.sqrt((x**2).mean())+1e-9),1),'pico',round(float(np.abs(x).max()),2))
alvo=dict(rh=-21.5,bx=-21,tp=-27,vi=-32,dr=-24,ch=-35,vn=-47); lv=lambda x,d:x*(10**(d/20)/np.sqrt((x**2).mean()))
m=sum(lv(x,alvo[k]) for k,x in dict(rh=rh,bx=bx,tp=tp,vi=vi,dr=dr,ch=ch,vn=vn).items())
m=np.tanh(m*1.15)/1.0; m=filt(m,'lowpass',12500); m*=.84/np.abs(m).max()
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-c:a','libmp3lame','-b:a','144k','trilha-provisoria.mp3'],input=m.astype(np.float32).tobytes(),check=True); np.save('/tmp/m.npy',m.astype(np.float32)); print(L/SR,'s')
