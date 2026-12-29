"""Rastreia o giro de um motor de 4 cilindros (explosao = giro/30) por soma de harmonicos + Viterbi, e estica o tempo para o giro ficar parado."""
import numpy as np,subprocess,glob,sys
S=48000;C='/home/claude/azndgaf.github.io/campo/som/fonte/credito/'
def le(k,ch=None):
    p=k if k[0]=='/' else (glob.glob(C+k+'*') or glob.glob(C.replace('credito/','')+k+'*'))[0]
    n=int(subprocess.run(['ffprobe','-v','error','-select_streams','a','-show_entries','stream=channels','-of','csv=p=0',p],capture_output=True,text=True).stdout.strip().split()[0])
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ar',str(S),'-'],capture_output=True).stdout,'f4').reshape(-1,n).astype(float)
    if ch is not None:return x[:,ch]
    return x[:,int((x**2).sum(0).argmax())]   # um canal so: somar os dois cancela agudo
def giro(x,lo=650,hi=7200,passo=.01,jan=.12,anda=.03,meio=.5,pr=None,denso=None):
    h=int(passo*S);n=int(jan*S);N=1<<16;w=np.hanning(n);T=np.arange(0,len(x)-n,h);R=np.exp(np.arange(np.log(lo),np.log(hi),.006));f=R/30
    P=np.zeros((len(T),len(R)));fr=S/N;m=int(3000/fr)
    # espectro branqueado
    for i,t in enumerate(T):
        s=np.log(np.abs(np.fft.rfft(x[t:t+n]*w,N))[:m]+1e-7);k=int(160/fr);c=np.convolve(np.pad(s,k,'edge'),np.ones(2*k+1)/(2*k+1),'valid');s=np.maximum(s-c,-1.)
        for o,g in((1,1),(2,1),(3,.8),(4,.7),(5,.5),(6,.5),(.5,meio*.5),(1.5,meio*.5),(2.5,meio*.4)):
            q=np.minimum((f*o/fr).round().astype(int),m-1);P[i]+=g*s[q]*(f*o<2900)
        for o in(.75,1.25,1.33,1.67):P[i]-=.25*np.maximum(s[np.minimum((f*o/fr).round().astype(int),m-1)],0)
    if pr is not None:
        for t0,r in pr:
            i=min(len(T)-1,int(t0/passo));P[i]-=80*np.minimum(np.abs(np.log(R/r)),.5)
    if denso:
        pt=np.interp(T/S,[q[0] for q in denso],np.log([q[1] for q in denso]));P-=60*np.maximum(np.abs(np.log(R)[None]-pt[:,None])-.05,0)
    M=max(1,int(anda/.006));A=P[0].copy();B=np.zeros(P.shape,int);pen=.12*np.abs(np.arange(-M,M+1))
    for i in range(1,len(T)):
        Z=np.stack([np.pad(A,M,constant_values=-1e9)[j:j+len(R)]-pen[j] for j in range(2*M+1)]);b=Z.argmax(0);B[i]=np.arange(len(R))+b-M;A=Z.max(0)+P[i]
    j=int(A.argmax());o=np.zeros(len(T),int)
    for i in range(len(T)-1,-1,-1):o[i]=j;j=B[i][j] if i else j
    r=R[o];k=np.hanning(9);k/=k.sum();r=np.exp(np.convolve(np.pad(np.log(r),4,'edge'),k,'valid'));return (T+n/2)/S,r,P[np.arange(len(T)),o]
def folha(k,o,pr=None,t0=0,t1=None,**a):
    import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as p
    x=le(k).astype("f4");x=x[int(t0*S):int((t1 or t0+110)*S)];t,r,c=giro(x,pr=pr,**a);p.figure(figsize=(18,6));p.specgram(x,8192,S,noverlap=7200,cmap='magma',vmin=-130,vmax=-40);p.ylim(0,900)
    for q,l in((1,'c'),(2,'w')):p.plot(t,r/30*q,l+':',lw=.8)
    p.twinx().plot(t,r,'lime',lw=1.2);p.title(k);p.tight_layout();p.savefig(o,dpi=60);p.close();return t,r,c
if __name__=='__main__':
    for k in sys.argv[2:]:
        t,r,c=folha(k,f"{sys.argv[1]}/{k.replace('/','_')[:22]}.png");i=np.arange(0,len(t),50);print(k,round(t[-1],1),'s conf',round(c.mean(),1),' '.join(f'{r[j]:.0f}' for j in i))
