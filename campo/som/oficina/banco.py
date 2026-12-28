# Banco de motor: junta os trechos de uma sessão num arquivo só, com a fase da ignição medida a cada 40 ms. O tocador (motor-grao.js) escolhe ciclos daqui.
from oficina import *
import pickle
from scipy.ndimage import gaussian_filter1d
CICLO1=False
PQ=.02
def fase(x,t,f):
    # fase da ignição: demodula a ordem 1 e a 2 em volta do giro rastreado e corrige a integral
    n=len(x);tt=np.arange(n)/SR;ff=np.interp(tt,t,f);ph=np.cumsum(ff)/SR;z=x*np.exp(-2j*np.pi*ph);w=int(np.clip((2.2 if np.median(f)<20 or CICLO1 else 1.7)/np.median(f),.03,.2)*SR);k=np.hanning(w);k/=k.sum();z=S.fftconvolve(z,k,'same');d=np.unwrap(np.angle(z[::48]))/2/np.pi;d=gaussian_filter1d(d,7);return ph+np.interp(np.arange(n),np.arange(len(d))*48,d)
def ciclo(x,p,a,b,n=512,ordens=20):
    # onda média de um ciclo completo (4 ignições) entre as amostras a e b
    q=p[a:b];i0,i1=int(np.ceil(q[0]/4)),int(q[-1]/4)
    if i1-i0<2:return None
    g=np.interp(np.arange(i0*n,i1*n)*4/n,q,np.arange(a,b));y=np.interp(g,np.arange(len(x)),x).reshape(-1,n).mean(0);Y=np.fft.rfft(y);Y[0]=0;Y[ordens:]=0;return Y/(np.sqrt((np.abs(Y)**2).sum())+1e-9)
def bandas(x,m=None):
    f,_,z=S.stft(x,SR,nperseg=2048,noverlap=1024);ce=np.exp(np.arange(np.log(60),np.log(17000),.25));p=np.abs(z)**2;return ce,np.array([10*np.log10(np.median(p[(f>=c/1.2)&(f<c*1.2+12)].mean(0))+1e-13) for c in ce])
cil_hz=lambda c:1. if c==4 else c/30   # 4: popular (30 rpm por Hz). Nos outros, cil = rpm por Hz de ignição; a fase sai sempre em rpm/30, quatro por ciclo do motor
def faz(o,id,cil,nivel,timbre=1.,ref=None,extra=None):
    Z=[]
    for k,a,b,x,t,f,c in o:
        ok=np.isfinite(f);i0,i1=np.where(ok)[0][[0,-1]];t0,t1=t[i0]-a+.02,t[i1]-a-.02;f=np.interp(t-a,(t-a)[ok],f[ok]);x=hp(x,min(48,float(np.median(f))*(.85 if cil in(4,30) else .6)),4);p=fase(x,t-a,f)*cil_hz(cil);A,B=int(t0*SR),int(t1*SR);x=x[A:B];p=p[A:B]-p[A];hz=np.gradient(gaussian_filter1d(p,400))*SR;cg=np.interp(np.arange(A,B)/SR,t-a,c.astype(float))>.5
        Z.append(dict(k=k,x=x,p=p,hz=hz,c=cg))
    # timbre: cada trecho segue a curva do conjunto de mesma carga, por gravação (só o que é do microfone, até 9 dB)
    G={}
    for carga in(True,False):
        L=[(z,z['x'][z['c']==carga]) for z in Z];L=[(z,y) for z,y in L if len(y)>SR*.5]
        if not L:continue
        Bz=[bandas(y/np.sqrt((y**2).mean())) for _,y in L];ce=Bz[0][0];alvo=np.average([b for _,b in Bz],axis=0,weights=[min(len(y)/SR,8) for _,y in L]) if ref is None else ref
        for (z,_),(_,b) in zip(L,Bz):
            g=np.clip(gaussian_filter1d(alvo-b,1.2),-9,9)*timbre;z.setdefault('eq',[]).append((g,ce))
    for z in Z:
        g=np.mean([q[0] for q in z['eq']],0);ce=z['eq'][0][1];fr=np.linspace(0,1,1025)*SR/2;h=S.firwin2(2047,fr/(SR/2),10**(np.interp(np.log(np.maximum(fr,20)),np.log(ce),g)/20));z['x']=S.fftconvolve(z['x'],h,'same')
        # nível: o volume por giro e carga quem manda é o jogo; aqui cada trecho fica parado em -20 LUFS aproximado (curva A simplificada)
        w=lp(hp(z['x'],110,1),9000,1)**2;n=int(.35*SR);e=np.sqrt(S.fftconvolve(np.pad(w,n,mode='reflect'),np.hanning(n)/np.hanning(n).sum(),'same')[n:-n]+1e-12);z['x']=z['x']/e*lin(nivel)
    # casa a fase dos trechos: começa no mais longo e vai juntando o que mais se parece no mesmo giro
    def faixas(z):
        o={};R=np.log(z['hz']*30)/.05
        for r in np.unique(R.astype(int)[::480]):
            m=np.where(R.astype(int)==r)[0]
            if len(m)<2000:continue
            br=np.split(m,np.where(np.diff(m)>1)[0]+1);m=max(br,key=len)
            if len(m)<2000:continue
            q=ciclo(z['x'],z['p'],m[0],m[-1])
            if q is not None:o[r]=q
        return o
    for z in Z:z['f']=faixas(z);z['d']=None
    M={};falta=sorted(Z,key=lambda z:-len(z['x']));z=falta.pop(0);z['d']=0.;K=np.arange(257)[:20]
    def poe(z,d):
        for r,q in z['f'].items():M.setdefault(r,[]).append(q*np.exp(2j*np.pi*np.arange(257)*(-d/4)))
    poe(z,0.);D=np.arange(0,4,.02);E=np.exp(2j*np.pi*np.outer(D,np.arange(257))*(-1/4))
    while falta:
        best=None
        for z in falta:
            s=np.zeros(len(D));n=0
            for r,q in z['f'].items():
                for v in(0,-1,1):
                    if r+v in M:T_=np.mean(M[r+v],0);s+=np.real(E@(q*np.conj(T_)));n+=1;break
            if n:
                j=int(s.argmax());v=s[j]/n
                if best is None or v+min(n,6)*.03>best[0]:best=(v+min(n,6)*.03,v,n,z,D[j])
        if best is None:
            z=falta.pop();z['d']=0.;print('  sem vizinho de giro:',z['k']);poe(z,0.);continue
        _,v,n,z,d=best;z['d']=d;poe(z,d);falta=[q for q in falta if q is not z];print('  %s casou %.2f em %d faixas'%(z['k'],v,n))
    # grava: trechos em fila com 30 ms de silêncio entre eles
    pos=0;Y=[];tr=[]
    for z in Z:
        x=z['x'];Y+=[x,np.zeros(int(.03*SR))];s=int(PQ*SR);ix=np.arange(0,len(x),s);ph=z['p'][ix]-z['d'];ph=ph-np.floor(ph[0]/4)*4
        tr.append(dict(a=pos,n=len(x),f=[round(float(v),3) for v in ph],c=''.join('1' if v else '0' for v in z['c'][ix])));pos+=len(x)+int(.03*SR)
    y=np.concatenate(Y);y=limita(y,-2.);print(id,'%.1f s de motor, pico %.2f'%(len(y)/SR,np.abs(y).max()));return y,dict(id=id,sr=SR,cil=cil,passo=int(PQ*SR),trechos=tr)
if __name__=='__main__':
    import soundfile as sf
    o=pickle.load(open('pop.pkl','rb'));y,m=faz(o,'popular',4,-20);os.makedirs('/tmp/b',exist_ok=True);sf.write('/tmp/b/popular.wav',y.astype(np.float32),SR,subtype='FLOAT');json.dump(m,open('/tmp/b/popular.json','w'),separators=(',',':'))
