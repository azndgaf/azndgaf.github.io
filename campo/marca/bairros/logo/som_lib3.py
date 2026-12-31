# Liberdade: motivo classico tocado nota por nota com amostras de instrumento (xilofone, koto, gongo) e um leao. nada sintetizado
import numpy as np,subprocess,sys
from scipy.io import wavfile
from scipy.signal import resample_poly
from fractions import Fraction
R=44100
def le(n): _,z=wavfile.read(f'am/{n}.wav'); return z.astype(float)/32768
def ataque(z,lim=.12): m=np.abs(z).max(1); i=int(np.argmax(m>m.max()*lim)); return z[max(0,i-60):]
def tom(z,de,para): f=Fraction(de/para).limit_denominator(400); return resample_poly(z,f.numerator,f.denominator,axis=0)
hz=lambda n:440*2**((n-69)/12); XI=ataque(le('xilo2')); KO=ataque(le('koto2')); GO=ataque(le('gongo1'))[:int(3.6*R)]; no=lambda z:z/np.abs(z).max(); XI,KO,GO=no(XI),no(KO),no(GO)
D=.150; N=int(5.6*R)
def monta(leao,a,b,sai):
    M=np.zeros((N,2)); g=np.random.default_rng(2)
    def poe(z,t,v,pan=0): i=max(0,int(t*R)); z=z[:N-i]; M[i:i+len(z)]+=z*v*np.array([np.cos((pan+1)*np.pi/4),np.sin((pan+1)*np.pi/4)])*1.3
    t=.04
    for k,(n,d) in enumerate(((81,1),(81,1),(81,1),(81,1),(79,2),(79,2),(76,2),(76,2),(79,4))):
        v=(.80 if k<4 else 1)*g.uniform(.94,1.04); j=g.uniform(-.005,.005); poe(tom(XI,888,hz(n)),t+j,.62*v,-.12); poe(tom(XI,888,hz(n-5)),t+j+.004,.46*v,.14); poe(tom(KO,130.8,hz(n-24)),t+j,.50*v,-.3); poe(tom(KO,130.8,hz(n-29)),t+j+.007,.42*v,.3); u=t; t+=d*D
    poe(GO,u+.01,.55); z=leao[int(a*R):int(b*R)].copy(); z=no(z); f1,f2=int(.03*R),int(sai*R); z[:f1]*=np.linspace(0,1,f1)[:,None]; z[-f2:]*=(np.linspace(1,0,f2)**1.5)[:,None]; poe(z,u+.62,.98); X=np.tanh(M*1.05); X*=.9/np.abs(X).max(); X[-int(.6*R):]*=(np.linspace(1,0,int(.6*R))**1.5)[:,None]; return X,u
for k,(n,a,b,s) in enumerate((('leao1',.95,2.75,.6),('leao2',.25,2.05,.6)),1):
    X,u=monta(le(n),a,b,s); wavfile.write('t.wav',R,(X*32767).astype('i2')); subprocess.run(f'ffmpeg -y -loglevel error -i t.wav -b:a 224k liberdade-tema-{"AB"[k-1]}.mp3',shell=True); m=X.mean(1); print(n,'ultima nota',round(u,2),[int(20*np.log10(np.sqrt((m[int(q*R):int((q+.2)*R)]**2).mean())+1e-6)) for q in np.arange(0,5.3,.3)])
    if k==1:
        t=.04
        for nn,d in((81,1),(81,1),(81,1),(81,1),(79,2),(79,2),(76,2),(76,2),(79,4)): q=m[int((t+.01)*R):int((t+.12)*R)]; s_=np.abs(np.fft.rfft(q*np.hanning(len(q)),1<<17)); F=np.fft.rfftfreq(1<<17,1/R); z=(F>hz(nn)*.93)&(F<hz(nn)*1.07); print(nn,round(hz(nn)),round(F[z][s_[z].argmax()]),end=' | '); t+=d*D
        print()
