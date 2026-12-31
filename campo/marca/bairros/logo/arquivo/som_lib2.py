# Liberdade, versao pedida pelo Victor: o cliche classico (motivo de estoque, de dominio comum desde o seculo 19), devagar, e um bicho rugindo de verdade
exec(open('som_base.py').read()); import sys
D=.158; T=0; S=[]   # semicolcheia
for n,k in((69,1),(69,1),(69,1),(69,1),(67,2),(67,2),(64,2),(64,2),(67,4)): S.append((T,n,k)); T+=k*D
for i,(t,n,k) in enumerate(S):
    v=.80 if i<4 else 1.; d=.75 if k==1 else 1.5
    for q,vv,p in((n,.46,-.16),(n-5,.40,.16)): poe(koto(q,d,.80,.10),t+(0 if p<0 else .004),vv*v,p); poe(koto(q+12,d*.7,.9,.08),t+.002,.13*v,p*2)
    if i>=4: poe(bloco(1180),t,.17,.5)
    if i==0 or i>=4: poe(taiko(78,.55),t,.20,-.25)
FIM=S[-1][0]; poe(taiko(54,1.6),FIM,.60)
def gongo(d=3.0): t=np.arange(int(d*R))/R; x=sum(a*np.sin(2*np.pi*(q*(1+.012*np.exp(-t*2.2)))*t+g.uniform(0,6))*np.exp(-t*z)*(1-np.exp(-t*w)) for q,a,z,w in((98,1,.9,60),(147,.7,1.1,40),(203,.6,1.2,30),(262,.55,1.5,22),(341,.5,1.7,16),(418,.4,2,12),(523,.35,2.3,10),(688,.3,2.7,8),(905,.22,3.2,7),(1240,.16,4,6))); return x/np.abs(x).max()
poe(gongo(),FIM,.46,.1)
if len(sys.argv)>1:
    r,z=wavfile.read(sys.argv[1]); z=z.astype(float); z=z if z.ndim==2 else np.stack([z,z],1); z/=np.abs(z).max(); i=int((FIM+.62)*R); z=z[:N-i]; M[i:i+len(z)]+=z*.95; poe(taiko(44,1.6),FIM+.62,.40)
n=int(1.4*R); t=np.arange(n)/R; ir=np.stack([lp(g.normal(0,1,n),4800)*np.exp(-t*4.4) for _ in(0,1)],1); ir[:int(.012*R)]=0; ir/=np.sqrt((ir**2).sum(0)); MO=np.stack([fftconvolve(M[:,k],ir[:,k])[:N] for k in(0,1)],1); X=np.tanh((M+MO*.16)*1.1); X*=.89/np.abs(X).max(); X[-int(.5*R):]*=np.linspace(1,0,int(.5*R))[:,None]**1.5
wavfile.write('lib2.wav',R,(X*32767).astype('i2')); subprocess.run('ffmpeg -y -loglevel error -i lib2.wav -b:a 224k liberdade-som.mp3',shell=True); print('ultima nota em',round(FIM,2),'dura',N/R)
for t,n,k in S: q=X[int((t+.02)*R):int((t+.13)*R)].mean(1); s=np.abs(np.fft.rfft(q*np.hanning(len(q)),65536)); F=np.fft.rfftfreq(65536,1/R); m=(F>300)&(F<480); print(n,round(hz(n)),round(F[m][s[m].argmax()]),end=' | ')
