# lista os golpes de cada gravação: quando, quanto dura, força, brilho, grave e quanto tine
import sys,os,subprocess,numpy as np
from scipy.signal import butter,sosfilt
S=48000;F='/home/claude/azndgaf.github.io/campo/som/fonte/';_c={}
def le(k):
    if k not in _c:
        f=next(p for p in (F+(k+'.ogg' if k.startswith('fs') else k+'.flac'),F+'credito/'+(k+'.ogg' if k.startswith('fs') else 'bsb'+k+'.flac')) if os.path.exists(p));x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','2','-ar',str(S),'-'],capture_output=True).stdout,np.float32).reshape(-1,2).astype(float);_c[k]=x[:,int((x**2).sum(0).argmax())]
    return _c[k]
def fil(x,a=None,b=None,o=2):
    if a:x=sosfilt(butter(o,a,'hp',fs=S,output='sos'),x)
    if b:x=sosfilt(butter(o,min(b,23000),'lp',fs=S,output='sos'),x)
    return x
def env(x,h=240):n=len(x)//h;return 20*np.log10(np.sqrt((x[:n*h].reshape(n,h)**2).mean(1))+1e-7)
def tine(x):  # segundos que o som acima de 700 Hz leva para cair 20 dB depois do pico: chapa pintada cai logo, sino não
    e=env(fil(x,700));p=int(e.argmax());r=np.nonzero(e[p:]<e[p]-20)[0];return (r[0] if len(r) else len(e)-p)*240/S
def medida(x):
    P=np.abs(np.fft.rfft(x*1.))**2;q=np.fft.rfftfreq(len(x),1/S);t=P[q>20].sum()+1e-20;b=lambda a,c:100*P[(q>=a)&(q<c)].sum()/t
    a=np.sort(P[(q>200)&(q<9000)])[::-1];tom=100*a[:max(3,int(len(a)*.002))].sum()/(a.sum()+1e-20)
    return dict(grave=round(b(20,120)),medio=round(b(120,1000)),alto=round(b(1000,4000)),brilho=round(b(4000,20000)),centro=int((P*q).sum()/P.sum()),tine=round(tine(x),2),tom=round(tom))
def golpes(k,gap=.18,sobe=9,piso=-38,a=0,b=1e9):
    x=le(k);e=env(fil(x,40));M=e.max();O=[];i=3;g=int(gap*200)
    while i<len(e)-2:
        if e[i]>M+piso and e[i]-np.median(e[max(0,i-8):i-1] if i>8 else e[:i])>sobe and a<=i*240/S<=b:
            p=i+int(e[i:i+10].argmax());O.append((i*240/S,e[p]));i=max(i+g,p+g)
        else:i+=1
    R=[]
    for j,(t,p) in enumerate(O):
        f=O[j+1][0] if j+1<len(O) else len(x)/S;s=x[int(t*S):int(min(f,t+1.5)*S)];q=env(s);z=np.nonzero(q>q.max()-30)[0][-1]*240/S if len(q) else 0;R.append((round(t,2),round(min(f-t,z+.03),2),round(p),medida(s)))
    return R
if __name__=='__main__':
    for k in sys.argv[1:]:
        try:R=golpes(k)
        except Exception as z:print(k,'ERRO',z);continue
        print(f'## {k} {len(le(k))/S:.1f}s, {len(R)} golpes')
        for t,d,p,m in R[:28]:print(f"  {t:6.2f}+{d:.2f} {p:4d}dB <120:{m['grave']:3d} med:{m['medio']:3d} alto:{m['alto']:3d} br:{m['brilho']:3d} c{m['centro']} tine{m['tine']} tom{m['tom']}")
