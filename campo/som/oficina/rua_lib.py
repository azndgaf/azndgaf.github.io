"""Som de rua: laco estereo sem emenda, trecho mais parado da gravacao, medida. So gravacao, nenhum ruido gerado."""
import scipy.fft as sf
from scipy.fft import next_fast_len as nf
import numpy as np,subprocess,glob,json,os
S=48000;F='/home/claude/azndgaf.github.io/campo/som/fonte/';O='/home/claude/azndgaf.github.io/campo/unreal/prontos/som-rua/';J=[]
CR={}
for l in open(F+'FREESOUND-OGG.txt'):
    q=[a.strip() for a in l.split(' | ')]
    if q[-1]=='CC0':CR['fs'+q[0]]=(q[1],'CC0',f'https://freesound.org/s/{q[0]}/')
def credito():
    for l in open(F+'CREDITO.txt'):
        q=[a.strip() for a in l.split(' | ')]
        if q[0].startswith('fs ') and not q[2].startswith('NAO'):CR['fs'+q[0][3:]]=(q[1],q[2],f'https://freesound.org/s/{q[0][3:]}/')
credito()
for l in open('/home/claude/som/bsb.txt'):
    q=l.strip().split('|');CR[q[0]]=(q[1]+', Joseph Sardin (BigSoundBank)','CC0',f'https://bigsoundbank.com/detail-{int(q[0]):04d}.html')
def arq(k):
    n=[k+'.ogg',k+'.flac','bsb'+k+'.flac'];return next(p for d in(F,F+'credito/') for x in n if os.path.exists(p:=d+x))
def le(k,t=0,d=None):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-i',arq(k)]+(['-t',str(d)] if d else [])+['-ac','2','-ar',str(S),'-f','f32le','-'],capture_output=True,check=True).stdout,'f4').reshape(-1,2).astype('f4');return x
def filt(x,lo=25,hi=20000,n=2):
    N=nf(len(x)+4800);X=sf.rfft(x.astype('f4'),N,axis=0);f=np.maximum(np.fft.rfftfreq(N,1/S),.1);X*=(1/np.sqrt((1+(lo/f)**(2*n))*(1+(f/hi)**(2*n)))).astype('f4')[:,None];return sf.irfft(X,N,axis=0)[:len(x)]
def niveis(x,p=.25):n=int(p*S);m=len(x)//n;return 10*np.log10((x[:m*n].reshape(m,-1)**2).mean(1)+1e-12)
def agudo(x):return np.diff(x,axis=0)
def parado(x,dur):  # inicio do trecho em que grave e agudo menos mudam
    a=niveis(x);b=niveis(agudo(x));w=int(dur/.25)
    if len(a)<=w:return 0
    n=min(len(a),len(b));return min(range(0,n-w+1,2),key=lambda i:np.ptp(a[i:i+w])*.5+a[i:i+w].std()+np.ptp(b[i:i+w])*.5+b[i:i+w].std())*.25
def laco(x,dur,xf=2.):  # emenda por cruzamento de potencia igual
    n=int(dur*S);k=int(xf*S)
    if len(x)<n+k:n=len(x)-k
    y=x[:n].copy();r=np.linspace(0,np.pi/2,k)[:,None];y[:k]=x[:k]*np.sin(r)+x[n:n+k]*np.cos(r);return y
def norma(y,rms=-23):y=y*10**(rms/20)/np.sqrt((y**2).mean());return y*min(1,.94/np.abs(y).max())
def grava(nome,y,ks,ganho,perto,longe,grupo,lc=True,nota='',**k):
    q=O+nome+'.flac';os.makedirs(os.path.dirname(q),exist_ok=True);mono=k.pop('mono',False);y=y.mean(1,keepdims=True) if mono else y
    subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(S),'-ac',str(y.shape[1]),'-i','-','-sample_fmt','s16','-map_metadata','-1',q],input=y.astype('f4').tobytes(),check=True)
    N=nf(len(y));P=np.abs(sf.rfft(y.mean(1),N))**2;f=np.fft.rfftfreq(N,1/S);l=niveis(y);j=np.abs(y[0]-y[-1]).max()/(np.percentile(np.abs(np.diff(y,axis=0)),99.9)+1e-9)
    s=dict(arquivo=nome+'.flac',grupo=grupo,laco=lc,dur=round(len(y)/S,2),canais=y.shape[1],ganho=ganho,dist_perto_m=perto,dist_longe_m=longe,rms=round(float(10*np.log10((y**2).mean())),1),centro_hz=round(float((P*f).sum()/P.sum())),**({'emenda':round(float(j),2),'onda_db':round(float(np.percentile(l,95)-np.percentile(l,5)),1)} if lc else {}),fontes=[dict(nome=CR[a][0],licenca=CR[a][1],pagina=CR[a][2]) for a in dict.fromkeys(ks)],**({'nota':nota} if nota else {}),**k);J.append(s);print(f"{nome:34s}{s['dur']:6.1f}s c{s['centro_hz']:6d} emenda {s.get('emenda','-')} onda {s.get('onda_db','-')}")
def cama(nome,k,dur,ganho,perto,longe,grupo,lo=30,hi=18000,t=0,ate=None,xf=2.,rms=-23,**a):
    x=filt(le(k,t,min(ate-t,130) if ate else 130),lo,hi);d=min(dur,len(x)/S-xf-.1);i=parado(x,d+xf);grava(nome,norma(laco(x[int(i*S):],d,xf),rms),[k],ganho,perto,longe,grupo,**a)
