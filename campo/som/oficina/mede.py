# mede(x, sr): números de um som. LUFS por ITU BS.1770 (K-weighting, porta), pico, fator de crista, ataque, cauda, centroide, corte de agudos, emenda.
import numpy as np, subprocess, sys, json
from scipy import signal as S
def le(p, sr=48000, mono=False):
    a=['ffmpeg','-v','error','-i',p,'-f','f32le','-ar',str(sr)]+(['-ac','1'] if mono else [])
    ch=1 if mono else int(subprocess.run(['ffprobe','-v','error','-select_streams','a:0','-show_entries','stream=channels','-of','csv=p=0',p],capture_output=True,text=True).stdout.strip().split('\n')[0].strip(',') or 1)
    x=np.frombuffer(subprocess.run(a+['-'],capture_output=True).stdout,np.float32)
    return x.reshape(-1,ch).astype(np.float64)
def kw(x,sr):
    f0,G,Q=1681.974450955533,3.999843853973347,.7071752369554196;K=np.tan(np.pi*f0/sr);Vh=10**(G/20);Vb=Vh**.4996667741545416;a0=1+K/Q+K*K
    y=S.lfilter([(Vh+Vb*K/Q+K*K)/a0,2*(K*K-Vh)/a0,(Vh-Vb*K/Q+K*K)/a0],[1,2*(K*K-1)/a0,(1-K/Q+K*K)/a0],x,axis=0)
    f0,Q=38.13547087602444,.5003270373238773;K=np.tan(np.pi*f0/sr);a0=1+K/Q+K*K
    return S.lfilter([1,-2,1],[1,2*(K*K-1)/a0,(1-K/Q+K*K)/a0],y,axis=0)
def lufs(x,sr):
    if x.ndim==1:x=x[:,None]
    y=kw(x,sr);n=int(.4*sr);h=n//4
    if len(y)<n:y=np.vstack([y,np.zeros((n-len(y),y.shape[1]))])
    c=np.vstack([np.zeros((1,y.shape[1])),np.cumsum(y*y,axis=0)]);i=np.arange(0,len(y)-n+1,h);p=((c[i+n]-c[i])/n).sum(1);l=-.691+10*np.log10(p+1e-12)
    g=p[l>-70]
    if not len(g):return -99.
    r=-.691+10*np.log10(g.mean())-10;g=p[(l>-70)&(l>r)];return float(-.691+10*np.log10(g.mean()))
def mede(x,sr):
    if x.ndim==1:x=x[:,None]
    m=x.mean(1);pk=np.abs(x).max()+1e-12;tp=np.abs(S.resample_poly(x[max(0,np.abs(x).max(1).argmax()-2000):][:4000],4,1,axis=0)).max()
    e=np.sqrt(np.convolve(m*m,np.ones(48)/48,'same'));ip=int(e.argmax());th=e[ip]
    b=ip
    while b>0 and e[b]>th*.1:b-=1
    a=ip;w=sr//50;E=np.sqrt(np.add.reduceat(m*m,np.arange(0,len(m),w))/w);k=ip//w;t=k
    while t<len(E) and E[t:].max()>E.max()*.001:t+=1
    f,P=S.welch(m,sr,nperseg=min(8192,len(m)));cen=float((f*P).sum()/(P.sum()+1e-20));cs=np.cumsum(P)/(P.sum()+1e-20)
    sm=np.convolve(10*np.log10(P+1e-16),np.ones(5)/5,'same');alto=f[np.where(sm>sm.max()-70)[0][-1]]
    rms=np.sqrt((m*m).mean());piso=20*np.log10(np.percentile(E,5)+1e-9)
    flat=float(np.exp(np.log(P+1e-16)[(f>100)&(f<10000)].mean())/(P[(f>100)&(f<10000)].mean()+1e-16))
    salto=float(np.abs(x[0]-x[-1]).max()/(np.abs(np.diff(m)).max()+1e-9))
    return dict(dur=round(len(m)/sr,2),lufs=round(lufs(x,sr),1),pico=round(20*np.log10(pk),1),tp=round(20*np.log10(tp),1),crista=round(20*np.log10(pk/(rms+1e-12)),1),ataque_ms=round((ip-b)/sr*1000,1),cauda60_s=round((t-k)*w/sr,2),cen=round(cen),e85=int(f[np.searchsorted(cs,.85)]),teto=int(alto),piso=round(piso,1),plano=round(flat,3),salto=round(salto,2),clip=int((np.abs(x)>=.999*pk).sum() if pk>.98 else 0))
if __name__=='__main__':
    for p in sys.argv[1:]:
        print(p.split('/')[-1],json.dumps(mede(le(p),48000)))
