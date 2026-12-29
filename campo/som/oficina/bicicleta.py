#!/usr/bin/env python3
"""Bicicleta de verdade (arquivos/bicicleta/) e as tres candidatas cruas de motor. So gravacao CC0 ou credito, de fonte/credito/. Nada sintetico, nada montado: cada arquivo sai de uma gravacao so."""
import subprocess,json,os,glob,html,numpy as np
from oficina import laco,borda,hp
from golpes import medida
R='/home/claude/azndgaf.github.io/campo/som/';F=R+'fonte/credito/';O=R+'arquivos/bicicleta/';S=48000;os.makedirs(O,exist_ok=True);C={};L=[]
CR={l.split(' | ')[0]:[a.strip() for a in l.split(' | ')] for l in open(R+'fonte/CREDITO.txt')}
def le(n):
    if n not in C:x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',F+n,'-f','f32le','-ac','2','-ar',str(S),'-'],capture_output=True).stdout,np.float32).reshape(-1,2).astype(float);C[n]=x[:,int((x**2).sum(0).argmax())]
    return C[n]
def grava(nome,y,n,ganho,lc=False,obs=''):
    y=y/np.abs(y).max()*10**(-2/20);subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(S),'-ac','1','-i','-','-sample_fmt','s16','-map_metadata','-1',O+nome+'.flac'],input=y.astype('f4').tobytes(),check=True)
    k='fs '+n[2:-4] if n.startswith('fs') else 'bsb '+n[3:-5];c=CR[k];L.append(dict(arquivo=nome+'.flac',laco=lc,ganho=ganho,dur=round(len(y)/S,3),fonte=c[1],licenca=c[2],pagina=c[3],obs=obs,med={a:float(b) for a,b in medida(y).items()}));print(nome,round(len(y)/S,2),L[-1]['med'])
def lc(nome,n,a,b,g,obs='',lo=90,xf=.03):
    y,r=laco(hp(le(n)[int(a*S):int(b*S)],lo),None,xf,bus=1.2);j=abs(y[0]-y[-1]);m=np.abs(np.diff(y)).max();e=[20*np.log10(np.sqrt((y[i:i+S//4]**2).mean())+1e-9) for i in range(0,len(y)-S//4,S//4)];grava(nome,y,n,g,True,obs);print('   emenda',round(r,2),'salto ok' if j<=m else 'SALTO','onda',round(max(e)-min(e),1),'dB')
def um(nome,n,a,b,g,obs='',lo=60,s=.08):grava(nome,borda(hp(le(n)[int(a*S):int(b*S)],lo),.002,s),n,g,obs=obs)
def ritmo(x,lo=5,hi=70):  # cliques por segundo, pelo envelope
    e=np.abs(hp(x,2500));n=48;e=e[:len(e)//n*n].reshape(-1,n).mean(1);e=np.log(e+1e-5);e-=np.convolve(e,np.ones(150)/150,'same');E=np.abs(np.fft.rfft(e*np.hanning(len(e)),32768));f=np.fft.rfftfreq(32768,.001);q=(f>lo)&(f<hi);return float(f[q][E[q].argmax()])
def firme(nome,n,a,b,obs):  # roda solta sempre perde velocidade, e um laco disso "pula". Aqui a propria gravacao toca um pouco mais rapido no fim, para o clique ficar igual do comeco ao fim
    x=le(n);d=(b-a)/6;t=np.array([(i+.5)*d for i in range(6)]);r=np.array([ritmo(x[int((a+i*d)*S):int((a+(i+1)*d)*S)]) for i in range(6)]);p=np.polyfit(t,np.log(r),1);m=np.exp(np.polyval(p,(b-a)/2));u=[0.];y=x[int(a*S):int(b*S)]
    v=m/np.exp(np.polyval(p,np.arange(len(y))/S));q=np.cumsum(v);q=q[q<len(y)-2];z=np.interp(q,np.arange(len(y)),y);k=.8/m;print('   ritmo antes',r.round(1),'depois',[round(ritmo(z[int(i*len(z)/4):int((i+1)*len(z)/4)]),1) for i in range(4)]);w,g=laco(hp(z,90),None,min(.012,k),bus=.6);e=[20*np.log10(np.sqrt((w[i:i+S//4]**2).mean())+1e-9) for i in range(0,len(w)-S//4,S//4)];E=np.repeat(1.,len(w));grava(nome,w,n,-10,True,obs);L[-1]['cliques_por_segundo']=round(m,1);print('   emenda',round(g,2),'onda',round(max(e)-min(e),1))
firme('catraca-livre-lenta','fs218302.ogg',5,11,'roda traseira solta, microfone perto')
firme('catraca-livre-media','fs218302.ogg',35.5,42,'roda traseira solta, microfone perto')
firme('catraca-livre-rapida','fs218302.ogg',26,32.5,'roda traseira solta, microfone perto')
um('catraca-para','fs218302.ogg',26,49.2,-10,'a roda girando solta e perdendo velocidade, inteira',s=.3)
um('catraca-andando-1','fs719482.ogg',9.5,12.85,-10,'para de pedalar e a bicicleta segue',s=.05);um('catraca-andando-2','fs719482.ogg',22.2,25.9,-10,'para de pedalar e a bicicleta segue',s=.05)
lc('corrente-forca-1','fs719482.ogg',2.8,8.9,-12,'pedalando de verdade')
lc('corrente-forca-2','fs719482.ogg',13.7,21.4,-12,'a mesma bicicleta, outra pedalada')
lc('corrente-forca-3','fs181137.ogg',11.5,18.5,-12,'outra bicicleta, corrente que bate na capa')
for i,n in enumerate(('1087','1088','1089','1090')):
    x=le(f'bsb{n}.flac');um(f'freio-aro-{i+1}',f'bsb{n}.flac',.03,len(x)/S-.02,-4,'freada que chia; a pagina nao diz se o aro estava molhado')
um('freio-para','fs719482.ogg',25.7,26.6,-6,'a roda para no freio')
um('raio-tilinta','fs337079.ogg',.02,5.0,-10,'raios de bicicleta velha, a roda desacelera ate parar',s=.05)
def sinos(n,pre,q):  # cada toque de campainha ate sumir
    x=hp(le(n),300);h=480;e=20*np.log10(np.sqrt((x[:len(x)//h*h].reshape(-1,h)**2).mean(1))+1e-9);on=e>e.max()-46;i=0;R=[]
    while i<len(on):
        if on[i]:
            j=i
            while j<len(on) and on[j:j+12].any():j+=1
            if j-i>25:R.append((i/100-.006,min(j/100+.1,len(x)/S)))
            i=j
        else:i+=1
    return R[:q]
z=1
for n,q in (('fs405628.ogg',4),('fs688055.ogg',3)):
    for a,b in sinos(n,'',q):um(f'campainha-{z}',n,max(0,a),b,-4,'',300,.1);z+=1
um(f'campainha-{z}','bsb275.flac',0,1.18,-4,'trim-trim',300);um(f'campainha-{z+1}','bsb1042.flac',.05,1.6,-4,'trim-trim',300)
json.dump(dict(sobre='Bicicleta. FLAC mono 48 kHz. ganho em dB sobre o arquivo, que vem com o pico em -2 dB. Nos lacos de catraca, velocidade de reproducao = cliques desejados / cliques_por_segundo.',nao_achei=['pneu fino no asfalto seco','pneu fino no asfalto molhado','tombo de bicicleta de verdade','freio com o aro comprovadamente molhado','descanso'],sons=L),open(O+'bicicleta.json','w'),ensure_ascii=False,indent=1)
