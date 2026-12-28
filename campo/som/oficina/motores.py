from giro import *
import random
def guiada(x,guia,harm=6,meio=False,tol=.1,passo=.01):
    gt=np.array([g[0] for g in guia],float);gf=np.array([g[1] for g in guia],float);jan=.12
    F_,P,ps,jan=pontos(x,gf.min()*(1-tol)*.98,gf.max()*(1+tol)*1.02,harm=harm,jan=jan,passo=passo,meio=meio)
    T=np.arange(len(P))*ps+jan/2;al=np.exp(np.interp(T,gt,np.log(gf)));P=P.copy()
    for i in range(len(P)):P[i][np.abs(np.log(F_/al[i]))>tol]=-1e6
    C=P[0].copy();B=[];mx=14
    for p in P[1:]:
        best=np.full(len(C),-1e12);arg=np.zeros(len(C),int);ix=np.arange(len(C))
        for d in range(-mx,mx+1):
            v=np.full(len(C),-1e12)
            if d>=0:v[d:]=C[:len(C)-d]
            else:v[:d]=C[-d:]
            v=v-abs(d)*.12;m=v>best;best[m]=v[m];arg[m]=ix[m]-d
        C=best+p;B.append(arg)
    i=int(C.argmax());o=[i]
    for a in B[::-1]:i=a[i];o.append(i)
    f=np.exp(S.savgol_filter(np.log(F_[np.array(o[::-1])]),min(15,len(o)//2*2-1),2));f[(T<gt[0])|(T>gt[-1])]=np.nan;return T,f
TR={}
def fonte(k,t0,t1,guia,harm=6,meio=False,canal_=None):
    ch=(k,t0,t1)
    if ch in TR:return TR[ch]
    x=le(F+k+'.flac');x=(canal(x) if canal_ is None else x[:,canal_])[int(t0*SR):int(t1*SR)];t,f=guiada(x,[(a-t0,b) for a,b in guia],harm,meio);TR[ch]=(x,t,f,k);return TR[ch]
def fatias(src,alvo,sinal,tol,minimo=.18):
    x,t,f,k=src;d=np.gradient(np.log(np.nan_to_num(f,nan=1e-3)),t);d=np.convolve(d,np.ones(9)/9,'same');ok=np.isfinite(f)&(np.abs(np.log(np.nan_to_num(f,nan=1)/alvo))<tol)
    if sinal>0:ok&=d>.03
    if sinal<0:ok&=d<-.03
    o=[];i=0
    while i<len(ok):
        if ok[i]:
            j=i
            while j+1<len(ok) and ok[j+1]:j+=1
            if t[j]-t[i]>=minimo:o.append(plano(x,t,np.nan_to_num(f,nan=alvo),t[i],t[j],alvo))
            i=j+1
        else:i+=1
    return o
def tece(Y,dur,Tc,seed=1,ov=.07):
    # junta pedaços da gravação (já em giro constante) em ordem sorteada; cada emenda procura o ponto em que a onda casa
    r=random.Random(seed);n=int(ov*SR);bus=int(min(Tc,.09)*SR);Y=[y/np.sqrt((y**2).mean()) for y in Y if len(y)>n*2+bus*2+200]
    if not Y:return None
    out=np.array(Y[r.randrange(len(Y))][:]);G=int(.5*SR);out=out[:max(n*2,min(len(out),G))];ult=None;R=[]
    while len(out)<(dur+.5)*SR:
        y=r.choice(Y);lim_=len(y)-n-bus-n;s=r.randrange(0,max(1,lim_));
        if ult is not None and len(Y)*len(y)>3*G and ult[0] is y and abs(s-ult[1])<G//2:continue
        ult=(y,s);cau=out[-n:];seg=y[s:s+n+bus];c=S.correlate(seg,cau,'valid',method='fft');e=np.concatenate([[0],np.cumsum(seg**2)]);en=np.sqrt((e[n:n+len(c)]-e[:len(c)])*(cau**2).sum())+1e-9;c=c/en;j=int(c.argmax());R.append(c[j]);s+=j
        g=y[s:s+r.randrange(int(.28*SR),G+n)]
        if len(g)<n*2:continue
        q=max(0,min(1,R[-1]));u=np.linspace(0,1,n);fi=np.sin(u*np.pi/2)**2;fo=1-fi;d=np.sqrt(fi**2+fo**2+2*q*fi*fo);out=np.concatenate([out[:-n],cau*fo/d+g[:n]*fi/d,g[n:]])
    return out,float(np.mean(R)) if R else 1.
def uniforme(Y,mx=14.):
    # iguala o timbre dos pedaços: cada faixa de 1/3 de oitava segue a mediana do conjunto, devagar (0,2 s), sem tocar na batida do motor
    from scipy.ndimage import gaussian_filter1d
    N=2048;H=512;fr=np.fft.rfftfreq(N,1/SR);ce=np.exp(np.arange(np.log(35),np.log(20000),.13));W=np.exp(-.5*((np.log(np.maximum(fr,10))[None]-np.log(ce)[:,None])/.13)**2);W/=W.sum(1,keepdims=True);Z=[];B=[]
    for y in Y:
        y=y/np.sqrt((y**2).mean());p=np.pad(y,(N,N),mode='reflect') if len(y)>N else np.pad(y,(N,N));f,t,z=S.stft(p,SR,nperseg=N,noverlap=N-H);Z.append((z,len(y)));B.append(10*np.log10(W@(np.abs(z)**2)+1e-12))
    alvo=np.median(np.concatenate(B,1),1);o=[]
    for (z,n),b in zip(Z,B):
        g=np.clip(alvo[:,None]-gaussian_filter1d(b,max(1,.09*SR/H),axis=1),-mx,mx);G=np.stack([np.interp(np.log(np.maximum(fr,10)),np.log(ce),g[:,i]) for i in range(g.shape[1])],1);y=S.istft(z*10**(G/20),SR,nperseg=N,noverlap=N-H)[1];o.append(y[N:N+n])
    return o
CIL={3:40,4:30,6:20,1:120,'1x2':60}   # rpm = CIL × ignição (Hz)
AP={}
def anima(x,g=.55):  # grave puro some em caixa pequena: soma os harmônicos que a própria gravação gera quando satura
    r=np.sqrt((x**2).mean());h=hp(sat(x/np.abs(x).max(),16),140);return x+h*(g*r/(np.sqrt((h**2).mean())+1e-9))
def camada(motor,nome,cil,carga,rpm,srcs,sinal,tol=.13,dur=3.2,trat=None,ganho=0,minimo=.18,ov=.07,cru=False,**ex):
    alvo=rpm/CIL[cil];Y=[]
    for s in srcs:Y+=[s[0]] if cru else fatias(s,alvo,sinal,tol,minimo)
    seg=sum(len(y) for y in Y)/SR
    if seg<.22:print('POUCO',motor,carga,rpm,round(seg,2));return
    cy=1/alvo*(cil if isinstance(cil,int) else 1)
    if not cru:Y=uniforme(Y)
    r=tece(Y,dur,cy,seed=rpm,ov=ov)
    if r is None:print('CURTO',motor,carga,rpm);return
    y,c=r;y=hp(y,28)
    if trat:y=trat(y)
    z,q=laco(y,dur,.07);id=f'motor-{motor}-{carga}-{rpm}'
    f=grava(id,z,'motor',sorted({('BSB:' if s[3].isdigit() else 'FS:')+s[3].replace('fs','') for s in srcs}),f'{nome}, {rpm} rpm, '+('pé embaixo' if carga=='pe' else 'aliviando'),loop=True,nivel=-20,motor=motor,carga=carga,giro=rpm,evento=id,segundos_reais=round(seg,2),ganho=ganho,**ex)
    print(id,'material %.1f s'%seg,'casamento %.2f/%.2f'%(c,q),f['med']['lufs'],f['med']['cen'],'emenda',f['emenda'])
