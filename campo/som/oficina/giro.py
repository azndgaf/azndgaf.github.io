# Giro: acha a frequência de ignição ao longo da gravação e estica o tempo para o giro ficar constante. O timbre é o da gravação.
from oficina import *
def pontos(x,fmin,fmax,harm=6,jan=.13,passo=.01,meio=True):
    n=int(jan*SR);nf=1<<17;h=int(passo*SR);w=S.get_window('hann',n);T=range(0,max(1,len(x)-n),h)
    fr=np.fft.rfftfreq(nf,1/SR);kmax=np.searchsorted(fr,fmax*(harm+.6));F=np.exp(np.linspace(np.log(fmin),np.log(fmax),int(np.log(fmax/fmin)/.004)))
    P=[]
    for t in T:
        A=np.abs(np.fft.rfft(x[t:t+n]*w,nf)[:kmax]);L=np.log(A+1e-9);b=int(fmin/fr[1]*.9)|1
        from scipy.ndimage import uniform_filter1d
        L=L-uniform_filter1d(L,b*2+1);s=np.zeros(len(F))
        for k in range(1,harm+1):s+=np.interp(F*k,fr[:kmax],L)/k**.45-(.45*np.interp(F*(k-.5),fr[:kmax],L)/k**.45 if meio else 0)
        P.append(s)
    return F,np.array(P),passo,jan
def trilha(x,fmin,fmax,vel=3.,**k):
    F,P,passo,jan=pontos(x,fmin,fmax,**k);mx=max(1,int(vel*passo/.004));C=P[0].copy();B=[]
    for p in P[1:]:
        best=np.full(len(C),-1e9);arg=np.zeros(len(C),int)
        for d in range(-mx,mx+1):
            v=np.roll(C,d);
            if d>0:v[:d]=-1e9
            if d<0:v[d:]=-1e9
            v=v-abs(d)*.05;m=v>best;best[m]=v[m];arg[m]=np.arange(len(C))[m]-d
        C=best+p;B.append(arg)
    i=int(C.argmax());o=[i]
    for a in B[::-1]:i=a[i];o.append(i)
    f=F[np.array(o[::-1])];f=S.savgol_filter(f,9,2) if len(f)>9 else f;return np.arange(len(f))*passo+jan/2,f
def plano(x,t,f,t0,t1,alvo):
    # reamostra o trecho t0..t1 para que a ignição fique em "alvo" Hz do começo ao fim
    a,b=int(t0*SR),int(t1*SR);tt=np.arange(a,b)/SR;ff=np.interp(tt,t,f);fase=np.concatenate([[0],np.cumsum(ff[:-1]/SR)]);n=int(fase[-1]/alvo*SR);q=np.interp(np.arange(n)*alvo/SR,fase,np.arange(b-a))
    seg=x[max(0,a-64):b+64];from scipy.ndimage import map_coordinates
    y=S.resample_poly(seg,4,1);return map_coordinates(y,[(q+min(a,64))*4],order=3)
if __name__=='__main__':
    import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as P,json,warnings;warnings.filterwarnings('ignore')
    J=json.loads(sys.argv[1]);f_,a=P.subplots(-(-len(J)//2),2,figsize=(20,3.4*(-(-len(J)//2))),squeeze=False)
    for i,(k,t0,t1,lo,hi) in enumerate(J):
        x=canal(le(F+k+'.flac'))[int(t0*SR):int(t1*SR)];t,f=trilha(x,lo,hi);y=S.decimate(x,20,ftype='fir');ff,tt,Z=S.spectrogram(y,2400,nperseg=300,noverlap=260,nfft=2048);Z=10*np.log10(Z+1e-14);q=a.flat[i];q.pcolormesh(tt+t0,ff,Z,vmin=np.percentile(Z,30),vmax=np.percentile(Z,99.7));q.plot(t+t0,f,'r',lw=1);q.plot(t+t0,2*f,'r:',lw=.7);q.set_ylim(0,600);q.set_title(k);q.locator_params(axis='x',nbins=25)
    P.tight_layout();P.savefig('/tmp/o.png',dpi=48)
