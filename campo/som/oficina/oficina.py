# Oficina: corta, trata, nivela e registra cada som. Tudo parte de gravação; nada de oscilador aqui.
import sys,os,json,subprocess,numpy as np
sys.path.insert(0,'/home/claude')
from scipy import signal as S
from mede import le,lufs,mede
SR=48000;RAIZ='/home/claude/azndgaf.github.io/campo/som';F=RAIZ+'/fonte/';G='/home/claude/ffsl/repo/Master Tracks/'
REG='/home/claude/som/reg/';os.makedirs(REG,exist_ok=True)
db=lambda x:20*np.log10(max(x,1e-12))
lin=lambda d:10**(d/20)
def mono(x):return x if x.ndim==1 else x.mean(1)
def canal(x):  # canal mais forte: evita o pente de somar microfones separados
    return x[:,int((x**2).sum(0).argmax())] if x.ndim>1 else x
def hp(x,f,o=2):return S.sosfilt(S.butter(o,f,'hp',fs=SR,output='sos'),x,axis=0)
def lp(x,f,o=2):return S.sosfilt(S.butter(o,min(f,23000),'lp',fs=SR,output='sos'),x,axis=0)
def bp(x,a,b,o=2):return S.sosfilt(S.butter(o,[a,b],'bp',fs=SR,output='sos'),x,axis=0)
def sino(x,f,g,q=1.):
    A=10**(g/40);w=2*np.pi*f/SR;a=np.sin(w)/2/q;c=np.cos(w)
    b=np.array([1+a*A,-2*c,1-a*A]);d=np.array([1+a/A,-2*c,1-a/A]);return S.lfilter(b/d[0],d/d[0],x,axis=0)
def prat(x,f,g,alto=False):
    A=10**(g/40);w=2*np.pi*f/SR;c=np.cos(w);al=np.sin(w)/2*np.sqrt(2);s=-1 if alto else 1;r=2*np.sqrt(A)*al
    b=np.array([A*((A+1)-s*(A-1)*c+r),2*s*A*((A-1)-s*(A+1)*c),A*((A+1)-s*(A-1)*c-r)]);d=np.array([(A+1)+s*(A-1)*c+r,-2*s*((A-1)+s*(A+1)*c),(A+1)+s*(A-1)*c-r]);return S.lfilter(b/d[0],d/d[0],x,axis=0)
def sat(x,g):  # aperta a dinâmica como fita, com sobreamostragem para não criar aliasing
    p=np.abs(x).max();y=S.resample_poly(x/p*lin(g),4,1,axis=0);return S.resample_poly(np.tanh(y),1,4,axis=0)
def limita(x,teto=-3.,solta=.05):
    t=lin(teto);m=np.abs(x).max(1) if x.ndim>1 else np.abs(x);w=int(.003*SR)
    from scipy.ndimage import maximum_filter1d
    n=np.minimum(1,t/(maximum_filter1d(m,2*w+1)+1e-9));g=np.empty_like(n);k=np.exp(-1/(solta*SR));c=1.
    # solta em passos de 1 ms (rápido em numpy)
    b=48;q=n[:len(n)//b*b].reshape(-1,b).min(1);kk=k**b;o=np.empty_like(q)
    for i,v in enumerate(q):c=min(v,1-(1-c)*kk);o[i]=c
    from scipy.ndimage import minimum_filter1d,uniform_filter1d
    o=np.repeat(o,b);o=np.concatenate([o,np.full(len(n)-len(o),o[-1] if len(o) else 1)]);g=uniform_filter1d(minimum_filter1d(o,2*b+1),2*b+1)
    return x*(g[:,None] if x.ndim>1 else g)
def borda(x,a=.001,s=.03):
    x=x.copy();n=max(2,int(a*SR));m=min(len(x)//2,max(2,int(s*SR)));f=np.sin(np.linspace(0,np.pi/2,n))**2;h=np.cos(np.linspace(0,np.pi/2,m))**2
    if x.ndim>1:f=f[:,None];h=h[:,None]
    x[:n]*=f;x[-m:]*=h;return x
def pega(x,t,d,antes=.002):
    a=max(0,int((t-antes)*SR));return x[a:a+int(d*SR)]
def ataque(x,t0=0.,t1=None,lim=.15):  # instante em que passa de lim do pico no trecho
    a=int(t0*SR);b=len(x) if t1 is None else int(t1*SR);m=np.abs(canal(x)[a:b]);k=int(m.argmax());p=m[k]*lim;i=int(np.argmax(m>p));return (a+i)/SR
def limpa(x,forca=1.,amostra=None):  # reduz o chiado de fundo: porta espectral suave, com o piso medido na própria gravação
    if x.ndim>1:return np.stack([limpa(x[:,c],forca,amostra) for c in range(x.shape[1])],1)
    f,t,Z=S.stft(x,SR,nperseg=2048,noverlap=1536);M=np.abs(Z);N=np.quantile(M,.1,axis=1,keepdims=True)*1.3 if amostra is None else np.abs(S.stft(amostra,SR,nperseg=2048,noverlap=1536)[2]).mean(1,keepdims=True)
    g=np.maximum(1-forca*(N/(M+1e-12))**2*1.5,.06);from scipy.ndimage import uniform_filter
    g=uniform_filter(g,(3,3));y=S.istft(Z*g,SR,nperseg=2048,noverlap=1536)[1];return y[:len(x)]
def laco(x,dur=None,xf=.08,ini=0.,casa=True,bus=.12):
    # fecha em laço: procura o ponto em que o fim casa com o começo e cruza os dois
    x=x[int(ini*SR):];n=int(xf*SR);L=int(dur*SR) if dur else len(x)-n-1;L=min(L,len(x)-n-1);m=x if x.ndim==1 else x.mean(1);r=0
    if casa:
        busca=min(int(bus*SR),L//4);a=m[:n];best=-9;bl=L
        seg=m[L-busca:L+n];c=S.correlate(seg,a,'valid',method='fft');e=np.concatenate([[0],np.cumsum(seg**2)]);en=np.sqrt((e[n:n+len(c)]-e[:len(c)])*(a**2).sum())+1e-9;c=c/en;k=int(c.argmax());L=L-busca+k;r=float(c[k])
    p=.5 if r<.3 else .5+.5*min(1,r);u=np.linspace(0,1,n);fi=np.sin(u*np.pi/2)**2;fo=1-fi;d=(fi**2+fo**2+2*max(0,r)*fi*fo)**.5;fi=fi/d;fo=fo/d
    if x.ndim>1:fi=fi[:,None];fo=fo[:,None]
    y=x[:L].copy();y[:n]=x[:n]*fi+x[L:L+n]*fo;return y,r
FOLGA=int(.06*SR)
def grava(id,x,tipo,fontes,nome,ganho=0.,loop=False,forca=None,nivel=None,pico=-1.5,fmt=None,**ex):
    # nivel: LUFS (laços); pico: dBFS (curtos). ganho em dB, só vai para a ficha
    x=np.asarray(x,float);x=x-x.mean(0)
    if nivel is not None:
        x=x*lin(nivel-lufs(x,SR));x=limita(np.concatenate([x[-FOLGA*4:],x,x[:FOLGA*4]]),-3.)[FOLGA*4:-FOLGA*4] if loop else limita(x,-3.)
    else:x=x/np.abs(x).max()*lin(pico)
    fmt=fmt or ('mp3' if loop or len(x)>4*SR else 'flac');ch=1 if x.ndim==1 else x.shape[1]
    d=RAIZ+'/arquivos/'+tipo;os.makedirs(d,exist_ok=True);arq=f'{d}/{id}.{fmt}';y=np.concatenate([x[-FOLGA:],x,x[:FOLGA]]) if loop else x
    kb=ex.pop('kb',128 if ch==1 else 176)
    c=['-c:a','libmp3lame','-b:a',f'{kb}k','-compression_level','0'] if fmt=='mp3' else ['-c:a','flac','-compression_level','12','-sample_fmt','s16','-dither_method','triangular_hp']
    p=subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac',str(ch),'-i','-','-map_metadata','-1']+c+[arq],input=y.astype(np.float32).tobytes(),capture_output=True)
    assert p.returncode==0,p.stderr.decode()[-400:]
    m=mede(x if x.ndim>1 else x[:,None],SR);r=dict(id=id,arquivo=arq.replace(RAIZ+'/',''),tipo=tipo,nome=nome,forca=forca or [0,1],loop=loop,ganho=round(lin(ganho),3),dur=round(len(x)/SR,3),canais=ch,fontes=fontes,**ex)
    if loop:
        r['ini']=round(FOLGA/SR,6);r['fim']=round((FOLGA+len(x))/SR,6)
        j=np.concatenate([x[-480:],x[:480]]);j=j if j.ndim==1 else j.mean(1);dd=np.abs(np.diff(j));r_e=float(dd[478:481].max()/(max(np.percentile(dd,99),.002)+1e-9))
        r['emenda']=round(r_e,2)
    r['med']={k:m[k] for k in('lufs','tp','crista','ataque_ms','cen','teto')};json.dump(r,open(REG+id+'.json','w'),ensure_ascii=False);return r
