# Mooca: so estadio, tudo gravado. bumbo de arquibancada tum.. tum.. tum-tum-tum = 5 plaquinhas; apito, silencio, chute, madeira, torcida
import numpy as np,subprocess,glob,sys
from scipy.io import wavfile
from scipy.signal import butter,sosfilt,resample_poly,fftconvolve
R=44100
def le(n): z=wavfile.read(f'mo/{n}.wav')[1].astype(float)/32768; return z if z.ndim>1 else np.stack([z,z],1)
no=lambda z:z/np.abs(z).max(); at=lambda z,l=.1:z[max(0,int(np.argmax(np.abs(z).max(1)>l*np.abs(z).max()))-40):]
fi=lambda z,a,b,t='band':sosfilt(butter(3,[a,b] if t=='band' else a,t,fs=R,output='sos'),z,axis=0)
def env(z,a,b): z=z.copy(); a,b=int(a*R),int(b*R); z[:a]*=np.linspace(0,1,a)[:,None]; z[-b:]*=(np.linspace(1,0,b)**1.5)[:,None]; return z
tom=lambda z,k:resample_poly(z,int(round(100*k)),100,axis=0)   # k>1 desce
g=np.random.default_rng(5); ir=g.standard_normal((int(1.1*R),2))*np.exp(-np.arange(int(1.1*R))/R/.17)[:,None]; ir[:int(.018*R)]=0; ir=fi(ir,200,4200)
def campo_(z,m=.25): s=np.stack([fftconvolve(z[:,c],ir[:,c]) for c in(0,1)],1); s*=m/np.abs(s).max()*np.abs(z).max(); s[:len(z)]+=z; return s   # eco de arquibancada pequena
BT=[.05,.53,1.01,1.25,1.49]; AP=2.10; CH=3.02; BA=3.24; TO=3.30; DUR=6.9
def bumbo(k): a=no(at(le('x_BDrumNew_hit_v7_rr%d_Sum'%(1+k%2))))[:int(1.1*R)]; b=no(at(le('x_bassdrum_hit_ff')))[:int(1.1*R)]; n=min(len(a),len(b)); z=a[:n]*.9+b[:n]*.75; z=np.tanh(z*1.9); return campo_(env(no(z)[:int(.8*R)],.001,.5),.22)
def plaquinha(k): z=no(at(le(CHAPA[k%len(CHAPA)])))[:int(.45*R)]; return env(fi(tom(z,.72),900,10000),.001,.25)
CHAPA=[f[3:-4] for f in sorted(glob.glob('mo/c?.wav'))]
def monta(qual,saida):
    N=int(DUR*R); M=np.zeros((N,2))
    def poe(z,t,v,pan=0): i=int(t*R); z=z[:N-i]; M[i:i+len(z)]+=z*v*np.array([np.cos((pan+1)*np.pi/4),np.sin((pan+1)*np.pi/4)])*1.41
    fundo=env(no(le('t189821')[int(6*R):int(6*R)+int(3.4*R)]),.5,.25); poe(fundo,0,.10)
    for k,t in enumerate(BT):
        poe(bumbo(k),t,[.80,.84,.86,.90,1.0][k])
        if CHAPA: poe(plaquinha(k),t+.012,.22,(k-2)*.3)
    ap=no(at(le('x_Main_BallWhistle_Long-001')))[:int(.62*R)]; poe(campo_(env(ap,.004,.10),.30),AP,.34,.15)
    sobe=no(le('t237684')[int(1.35*R):int(2.95*R)]); sobe=sobe*np.linspace(.1,1,len(sobe))[:,None]**1.3; poe(env(sobe,.1,.03),BA-1.02,.20)          # a arquibancada prendendo o ar
    ch=no(at(le('k2')))*.8; ch2=tom(no(at(le('x_BDrumNew_hit_v7_rr1_Sum')))[:int(.22*R)],.62); n=max(len(ch),len(ch2)); q=np.zeros((n,2)); q[:len(ch)]+=ch; q[:len(ch2)]+=env(ch2,.001,.12)*.9; poe(campo_(no(q),.2),CH,.62,.45)
    md=[('w391961',1.12,.95),('w66777',1.0,.75),('w343164',1.05,.55)]
    for nme,k,v in md: z=tom(no(at(le(nme))),k)[:int(1.7*R)]; poe(env(z,.001,.7),BA,v*.80,-.25)
    lp=no(at(le('x_bassdrum_hit_ff')))[:int(.9*R)]; poe(env(np.tanh(lp*2),.001,.6),BA,.55)
    if CHAPA: poe(env(no(at(le(CHAPA[0])))[:int(.7*R)],.001,.4),BA+.23,.22,.5)       # o A soltando do gancho
    if qual=='A': z=no(le('t189821')[int(23.16*R):int(27.34*R)])
    else: z=no(le('t196461')[int(4.42*R):int(8.6*R)])
    z=np.tanh(z*1.4); poe(env(z,.05,1.9),TO,.92 if qual=='A' else .86)
    X=np.tanh(M*.95); X*=.72/np.abs(X).max(); X[-int(1.2*R):]*=(np.linspace(1,0,int(1.2*R))**1.4)[:,None]; wavfile.write('t.wav',R,(X*32767).astype('i2')); subprocess.run(f'ffmpeg -y -loglevel error -i t.wav -b:a 224k {saida}.mp3 && ffmpeg -y -loglevel error -loop 1 -framerate 25 -i mooca-placar.jpg -i {saida}.mp3 -vf crop=1400:706 -c:v libx264 -tune stillimage -pix_fmt yuv420p -c:a aac -b:a 224k -shortest -movflags +faststart {saida}.mp4',shell=True)
    m=X.mean(1); print(saida,[int(20*np.log10(np.sqrt((m[int(q*R):int((q+.15)*R)]**2).mean())+1e-6)) for q in np.arange(0,DUR-.2,.15)]); return X
if __name__=='__main__':
    a=monta('A','mooca-som-1'); b=monta('B','mooca-som-2')
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    fig,ax=plt.subplots(2,1,figsize=(18,10))
    for x,q in zip(ax,(a,b)): x.specgram(q.mean(1)+1e-9,NFFT=1024,Fs=R,noverlap=700,vmin=-120,vmax=-35); x.set_ylim(0,6000); [x.axvline(t,color='w',lw=.5) for t in BT+[AP,CH,BA,TO]]
    plt.tight_layout(); plt.savefig('conf.png',dpi=55)
