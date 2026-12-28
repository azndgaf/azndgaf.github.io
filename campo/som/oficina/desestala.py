# Tira estalo solto dos bancos de motor: troca o instante do estalo pelo mesmo ponto do ciclo anterior, com cruzamento de 3 ms. Não muda o tamanho nem as marcas de fase.
import json,subprocess,numpy as np,sys
from scipy import signal as S
R='/home/claude/azndgaf.github.io/campo/som/';B=json.load(open(R+'bancos.json'))
def le(p,sr):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','1','-ar',str(sr),'-'],capture_output=True).stdout,np.float32).astype(float)
for k in sys.argv[1:]:
    b=B[k];sr=b['sr'];x=le(R+b['arquivo'],sr);y=x.copy();ps=b['passo'];tot=0
    for volta in range(3):
        d=np.abs(np.diff(y,prepend=y[0]));n=int(sr*.01);m=d[:len(d)//n*n].reshape(-1,n).max(1);v=np.array([np.percentile(m[max(0,i-60):i+61],90) for i in range(len(m))]);r=np.where((m>v*2.4)&(m>.1))[0]
        if not len(r):break
        g=[[r[0],r[0]]]
        for i in r[1:]:
            if i-g[-1][1]<=2:g[-1][1]=i
            else:g.append([i,i])
        for a,c in g:
            i0=max(0,a*n-n//2);i1=min(len(y),(c+1)*n+n//2);T=[t for t in b['trechos'] if t['a']<=i0 and i1<t['a']+t['n']]
            if not T or i1-i0>sr*.12:continue
            t=T[0];F=np.array(t['f'],float);pos=np.arange(len(F))*ps;fase=lambda q:np.interp(q,pos,F);onde=lambda f:np.interp(f,F,pos)
            s=np.arange(i0,i1)-t['a'];f=fase(s);ok=False
            for q in(4,8,-4,-8,12):
                z=onde(f-q)
                if f.min()-q<F[0] or f.max()-q>F[-1]:continue
                w=np.interp(z+t['a'],np.arange(len(y)),y) if False else S.resample(y[int(z[0])+t['a']:int(z[-1])+t['a']+1],len(s))
                if np.abs(np.diff(w)).max()<v[a]*1.6:ok=True;break
            if not ok:continue
            h=int(.003*sr);u=np.ones(len(s));e=np.sin(np.linspace(0,np.pi/2,h))**2;u[:h]=e;u[-h:]=e[::-1];y[i0:i1]=y[i0:i1]*(1-u)+w*u;tot+=1
    print(k,'trocados',tot,'maior salto',round(float(np.abs(np.diff(x)).max()),2),'para',round(float(np.abs(np.diff(y)).max()),2),'mudou',f'{(np.abs(x-y)>1e-6).mean()*100:.2f}%')
    # grava na taxa do arquivo (o som.js conta em b['sr'], o FLAC pode ser menor) e só troca as amostras consertadas
    sa=int(subprocess.run(['ffprobe','-v','error','-show_entries','stream=sample_rate','-of','csv=p=0',R+b['arquivo']],capture_output=True,text=True).stdout);o=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',R+b['arquivo'],'-f','s16le','-ac','1','-'],capture_output=True).stdout,np.int16).copy();q=S.resample_poly(y,1,sr//sa)[:len(o)];muda=np.convolve(np.abs(x-y)>1e-6,np.ones(9),'same')[::sr//sa][:len(o)]>0;o[:len(muda)][muda]=np.clip(np.round(q[:len(muda)][muda]*32768),-32768,32767)
    if tot:subprocess.run(['ffmpeg','-v','error','-y','-f','s16le','-ar',str(sa),'-ac','1','-i','-','-c:a','flac','-compression_level','12',R+b['arquivo']],input=o.tobytes(),check=True)
