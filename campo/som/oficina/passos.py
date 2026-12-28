# Passos: acha cada pisada numa caminhada longa, corta calcanhar e ponta juntos e escolhe as mais limpas e diferentes entre si
from lote5 import src
from oficina import *
import glob
def acha(x,per=(.35,1.1),lo=150):
    y=hp(x,lo,2);n=240;e=np.sqrt((y[:len(y)//n*n].reshape(-1,n)**2).mean(1));e=np.convolve(e,np.ones(9)/9,'same');d=int(per[0]*200);pk,_=S.find_peaks(e,distance=d,prominence=np.percentile(e,70)*.8);o=[]
    for p in pk:
        a=max(0,p-24);j=e[a:p+1];q=a+int(np.argmax(j>e[p]*.18));o.append(q*n)
    return o,e
def anda(ev,nome,ks,quer,dur=.46,ganho=-18,lo=70,hi=15000,limpo=0,ini=1,trecho=None,pico=-3.,tipico=.65):
    C=[]
    for k in ks:
        t0,t1=(trecho or {}).get(k,(0,60));x=src(k)[int(t0*SR):int(t1*SR)]
        if limpo:x=limpa(x,limpo)
        o,_=acha(x)
        for i,a in enumerate(o):
            prox=o[i+1] if i+1<len(o) else len(x);n=min(int(dur*SR),prox-a-int(.03*SR))
            if n<.22*SR or a<.03*SR:continue
            y=x[a-int(.012*SR):a+n];antes=x[max(0,a-int(.12*SR)):a-int(.03*SR)];r=np.sqrt((y**2).mean())/(np.sqrt((antes**2).mean())+1e-6)
            f=np.abs(np.fft.rfft(y,16384));b=np.array([np.log((f[int(u*16384/SR):int(u*1.6*16384/SR)]**2).sum()+1e-12) for u in(80,130,210,340,550,900,1450,2300,3700,6000,9600)]);C.append((r,y,b-b.mean(),k,np.sqrt((y**2).mean())))
    if not C:print('NADA',ev);return
    m=np.median([c[4] for c in C]);C=[c for c in C if .4*m<c[4]<2.4*m];cen={k:np.median([c[2] for c in C if c[3]==k],0) for k in ks if any(c[3]==k for c in C)};C.sort(key=lambda c:np.abs(c[2]-cen[c[3]]).mean());C=C[:max(quer,int(len(C)*tipico))];C.sort(key=lambda c:-c[0]);E=[C.pop(0)]
    while C and len(E)<quer:j=int(np.argmax([min(np.abs(c[2]-e[2]).mean() for e in E) for c in C]));E.append(C.pop(j))
    ref=np.median([e[4] for e in E])
    for i,(r,y,b,k,rm) in enumerate(E):
        y=lp(hp(y,lo,2),hi,1);grava(f'{ev}-{i+ini}',borda(y,.003,.09),'passo',[('FS:' if k.startswith('fs') else 'BSB:')+k.replace('fs','')],nome,evento=ev,pico=pico+max(-5,min(0,db(rm/ref)*.6)),ganho=ganho)
    print(ev,len(E),'de',len(C)+len(E),'pisadas')
def apaga(ev):
    for f in glob.glob(REG+ev+'-*.json'):
        if json.load(open(f))['evento']==ev:os.remove(RAIZ+'/'+json.load(open(f))['arquivo']);os.remove(f)
if __name__=='__main__':
    for e in('passo-calcada','passo-concreto-tenis','passo-concreto-sapato','passo-concreto-salto','passo-brita'):apaga(e)
    anda('passo-calcada','Tênis na calçada, ao ar livre',['fs244310'],16,trecho={'fs244310':(0,52)},dur=.54)
    anda('passo-concreto-tenis','Tênis no concreto',['514'],16)
    anda('passo-concreto-sapato','Sapato no concreto',['1318','fs205748'],18,trecho={'fs205748':(0,25)})
    anda('passo-concreto-salto','Salto no concreto',['166'],14,dur=.5)
    anda('passo-brita','Passo na brita',['510'],10)
