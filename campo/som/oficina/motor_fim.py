#!/usr/bin/env python3
"""Segunda metade: iguala o timbre (filtro largo, fase zero, em circulo), faz o ouvido de dentro, eventos, mede e grava motor.json e motor-tabela.csv."""
import pickle,json,subprocess,glob,os,csv,sys
import motor_novo as mn
from motores import *
R0='/home/claude/azndgaf.github.io/campo/som/';O=R0+'arquivos/motor-novo/';os.makedirs(O,exist_ok=True)
circ=lambda y,e=.5,j=.2:(lambda n:nivel(np.tile(y,3),e,j)[n:2*n])(len(y))
GIROS=[900,1200]+list(range(1500,6501,500));L=pickle.load(open('/tmp/ab/lacos.pkl','rb'));CR={}
for l in open(R0+'fonte/CREDITO.txt'):q=[a.strip() for a in l.split(' | ')];CR[q[0]]=(q[1],q[2],q[3] if len(q)>3 else '')
def credito(k):
    k=k.replace('.flac','')
    if k.startswith('fs'):
        k2='fs '+k[2:]
        if k2 in CR:a=CR[k2];return dict(nome=a[0],licenca=a[1],pagina=a[2])
    p=[x for x in CR if x.startswith('cm ') and re.sub(r'[^A-Za-z0-9]+','-',x[3:])[:len(k)-3]==k[3:]];a=CR[p[0]];return dict(nome=p[0][3:].split(' - ')[0]+', '+a[0],licenca=a[1],pagina=a[2])
import re
for c,m in((c,m) for c in('15','13') for m in('carga','alivio')):
    if (c,m,1200) not in L:
        so={'15':{'carga':[(mn.MZ2,[(3.4,9.9)],1)],'alivio':[(mn.MZ2,[(1.8,9.9)],1)]},'13':{'carga':[(mn.SW,[(20.4,24)],1)],'alivio':[(mn.SW,None,1)]}}[c][m];L[c,m,1200]=mn.laco(c,m,1200,so=so)
        if not L[c,m,1200][1] or np.isscalar(L[c,m,1200][0]):print('1200 vazio',c,m)
# ---- alvo de timbre. 1.5: o Mazda em pe embaixo; 1.3: o proprio Swift
def desvia(k,R):return curva(L[k][0])
AL={'15':np.mean([curva(L['15','carga',R][0]) for R in(2000,2500,3000)],0),'13':np.mean([curva(L['13','alivio',R][0]) for R in(3000,3500,4000)],0)}
ESC=curva(L['ex','carga',2500][0])
FORA={};DENTRO={}
def fora(c,m,R,y,forte=None):
    forte=forte or (.6 if c=='15' else .85)
    cu=curva(y);alvo=AL[c].copy()
    if c=='15':alvo+=np.clip(.45*(ESC-alvo),-5,5)   # o Mazda foi gravado no cofre: puxa um pouco para o escape
    f1=.8*R/30;g=np.clip(forte*(alvo-cu),-9,9);g=np.where(CB<f1,np.minimum(g,0),g);g=np.where(CB>6500,np.minimum(g,2),g)
    if m=='alivio':g=g-np.interp(np.log(CB),np.log([800,2500,8000]),[0,2,4])
    return g
for c in('15','13'):
    for m in('carga','alivio'):
        g={R:fora(c,m,R,L[c,m,R][0]) for R in GIROS}
        for i,R in enumerate(GIROS):
            v=[g[GIROS[max(0,i-1)]],g[R],g[R],g[GIROS[min(len(GIROS)-1,i+1)]]];FORA[c,m,R]=norma(circ(pinta(L[c,m,R][0],np.mean(v,0),32,15000),.5 if c=='15' else .85,.16))
# segundo passe: cada laco puxa para a media de timbre dele com os vizinhos, para a cor nao pular quando um entra no outro
for c in('15','13'):
    for m in('carga','alivio'):
        Z={R:curva(FORA[c,m,R],.6) for R in GIROS};n=len(GIROS);dz=[]
        for i,R in enumerate(GIROS):
            v=np.mean([Z[GIROS[max(0,i-1)]],Z[R],Z[GIROS[min(n-1,i+1)]]],0);f1=.8*R/30;g=np.clip(v-Z[R],-7,5);g[CB<max(f1,250)]*=.4;dz.append(g)
        for g,R in zip(dz,GIROS):FORA[c,m,R]=norma(pinta(FORA[c,m,R],g,32,15000))
cab={'15':'ka','13':'in'}
def dentro(c,m,R,y):
    k=cab[c];D=[(abs(np.log(r/R))+(0 if mm==m else .15),mm,r) for (n,mm,r) in L if n==k];_,mm,r=min(D);cu=curva(y);al=curva(L[k,mm,r][0]);f1=.8*max(R,r)/30
    al=np.where(CB<f1,-60,al);cu2=np.where(CB<f1,-60,cu);p=10*np.log10(np.mean(10**(al[CB>=f1]/10))/np.mean(10**(cu2[CB>=f1]/10)));g=np.clip(al-cu-p,-30,8);g=np.where(CB<f1,np.minimum(g[np.argmax(CB>=f1)],0),g);g=np.minimum(g,np.interp(np.log(CB),np.log([1200,4000,9000]),[8,-4,-16]));n=np.ones(9)/9;return .78*np.convolve(np.pad(g,4,'edge'),n,'valid')
for (c,m,R),y in FORA.items():DENTRO[c,m,R]=norma(circ(pinta(y,dentro(c,m,R,y),28,9000),.85))
# ---- ganhos por giro: medidos nas gravacoes (Golf, SX4, Rover, Kangoo por dentro) e alisados
GF=np.interp(GIROS,[900,1500,2000,3000,4000,5000,6500],[-15.5,-12,-10,-7.5,-5.5,-3,0]);GD=np.interp(GIROS,[900,2000,3000,4000,5000,6500],[-12,-7,-5.5,-4,-2,0])-3
def ganho(p,m,i):
    g=(GF if p=='fora' else GD)[i];R=GIROS[i];return round(float(g-(0 if m=='carga' else np.interp(R,[900,1500,2500,6500],[0,4,5,3]))),1)
S_=[]
def grava(n,y,**k):
    p=O+n+'.flac';subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(S),'-ac','1','-i','-','-sample_fmt','s16','-map_metadata','-1',p],input=np.asarray(y,'f4').tobytes(),check=True);f=k.pop('fontes');S_.append(dict(arquivo=n+'.flac',**k,dur=round(len(y)/S,3),rms=round(20*np.log10(np.sqrt((y**2).mean())),1),fontes=[credito(a) for a in dict.fromkeys(f)]))
NC={'15':'1.5 (Mazda)','13':'1.3 (Swift)'}
def faixa(i):  # some e aparece entre 30% e 70% do caminho ate o vizinho
    R=GIROS;a=R[i-1] if i else None;b=R[i+1] if i+1<len(R) else None;r=R[i];z=lambda x,y,q:round(x+(y-x)*q);return dict(entra_de=z(a,r,.3) if a else 0,entra_ate=z(a,r,.7) if a else 0,sai_de=z(r,b,.3) if b else 9000,sai_ate=z(r,b,.7) if b else 9000)
for c in NC:
    for p,Q in(('fora',FORA),('dentro',DENTRO)):
        for m in('carga','alivio'):
            for i,R in enumerate(GIROS):
                C=ciclo(R);y=Q[c,m,R];inf=L[c,m,R][1];z=np.array([baixa(q,1500) for q in y[:len(y)//C*C].reshape(-1,C)]);viz=np.mean([np.corrcoef(z[a],z[(a+1)%len(z)])[0,1] for a in range(len(z))])
                sal=abs(y[0]-y[-1])/np.percentile(np.abs(np.diff(y)),99);e=10*np.log10(np.convolve(np.tile(y,3)**2,np.ones(2*C)/(2*C),'same')[len(y):2*len(y):C]);F=np.abs(np.fft.rfft(y))**2;f=np.fft.rfftfreq(len(y),1/S)
                grava(f'm{c}-{p}-{m}-{R}',y,tipo='laco',carro=NC[c],escuta=p,carga=1 if m=='carga' else 0,giro=round(S*120/C,2),laco=True,ganho=ganho(p,m,i),cruza=faixa(i),fontes=[a[0] for a in inf],med=dict(emenda=round(float(sal),2),onda_db=round(float(e.max()-e.min()),1),ciclos_iguais=round(float(viz),2),centro_hz=round(float((F*f).sum()/F.sum())),segundos_de_gravacao=round(sum(a[1] for a in inf),1),maior_mudanca_de_tom=max(a[2] for a in inf)))
# ---- marcha lenta comprida, com o vaivem de giro medido
t,r=trilha(mn.MZ2);i=(t>3.6)&(t<5.6);print('marcha lenta Mazda, desvio do giro %',round(100*np.std(r[i])/np.mean(r[i]),2));t,r=trilha(mn.SW);i=(t>21.2)&(t<23.8);print('Swift',round(100*np.std(r[i])/np.mean(r[i]),2))
def lenta(c,R,seed):
    G,_=mn.pega(*(mn.MZ2,[(3.4,9.9)]) if c=='15' else (mn.SW,[(20.4,24)]),None,900 if False else R);C=ciclo(R);G=acerta(sorted(G,key=len,reverse=True),C);y=monta(G,C,10,seed,(.5,1.6));N=len(y);g=np.random.default_rng(seed);u=np.arange(N)/N;d=sum(g.normal()/k**.5*np.sin(2*np.pi*(k*u+g.uniform())) for k in range(2,14));d*=.015/d.std();ph=np.cumsum(1+d);ph=ph/ph[-1]*N;y=np.interp(np.arange(N),np.concatenate([[0],ph]),np.concatenate([y,[y[0]]]));return y
trechos0=trechos
for c,R in(('15',950),('13',950)):
    mn.trechos=lambda k,R,m,j,minimo=.1,mx=MAX:trechos0(k,R,None,j,minimo,mx)
    y=lenta(c,R,5);a=norma(pinta(y,FORA and fora(c,'carga',900,y),32,15000));grava(f'm{c}-fora-lenta',a,tipo='marcha-lenta',carro=NC[c],escuta='fora',giro=R,laco=True,ganho=ganho('fora','carga',0),fontes=[mn.MZ2 if c=='15' else mn.SW]);b=norma(pinta(a,dentro(c,'carga',900,a),28,9000));grava(f'm{c}-dentro-lenta',b,tipo='marcha-lenta',carro=NC[c],escuta='dentro',giro=R,laco=True,ganho=ganho('dentro','carga',0),fontes=[mn.MZ2 if c=='15' else mn.SW])
mn.trechos=trechos0
# ---- partida, morrer, passagem de marcha de verdade
def corta(k,a,b,ent=.01,sai=.08):
    y=som(k)[int(a*2*S):int(b*2*S):2].astype(float).copy();n=int(ent*S);y[:n]*=np.linspace(0,1,n);n=int(sai*S);y[-n:]*=np.cos(np.linspace(0,np.pi/2,n))**2;return y
def pinta1(y,db,c=30,t=15000):z=np.concatenate([y,np.zeros(S//2)]);return pinta(z,db,c,t)[:len(y)]
def ponto(n,c,y,fs,ganho,**k):
    y=y*.89/np.abs(y).max();rm=lambda z:20*np.log10(np.sqrt((z**2).mean())+1e-9)
    # partida termina e o morrer comeca no nivel da marcha lenta
    if n=='partida':v=y[int((k['entra_lenta_em']-.5)*S):int(k['entra_lenta_em']*S)];ganho=round(float(globals()['ganho']('fora','carga',0)-20-rm(v)),1)
    if n=='morre':ganho=round(float(globals()['ganho']('fora','carga',0)-20-rm(y[int(.12*S):int(.4*S)])),1)
    grava(f'm{c}-fora-{n}',y,tipo=n,carro=NC[c],escuta='fora',laco=False,ganho=ganho,fontes=fs,**k);d=pinta1(y,dentro(c,'carga',900,FORA[c,'carga',900]),28,9000);d*=.89/np.abs(d).max();grava(f'm{c}-dentro-{n}',d,tipo=n,carro=NC[c],escuta='dentro',laco=False,ganho=round(float(ganho+globals()['ganho']('dentro','carga',0)-globals()['ganho']('fora','carga',0)),1),fontes=fs,**k)
cr=corta(mn.RV,.15,.62,.01,.12);cr*=.5*np.abs(corta(mn.MZ2,.05,3.3)).max()/np.abs(cr).max();mz=corta(mn.MZ2,.04,3.4,.02,1.0);mz=nivel(mz,.35,.3);y=np.zeros(int(.38*S)+len(mz));y[:len(cr)]+=cr;y[int(.38*S):]+=mz;ponto('partida','15',y,[mn.RV,mn.MZ2],-6,entra_lenta_em=2.6)
ponto('partida','13',corta('fs106015',.12,3.3,.01,1.0),['fs106015'],-6,entra_lenta_em=2.2)
ponto('morre','15',corta(mn.RV,23.9,25.22,.12,.1),[mn.RV],-13);ponto('morre','13',corta('fs106015',47.95,49.8,.12,.1),['fs106015'],-13)
ponto('troca-real','15',corta(mn.MZ,9.3,12.3,.15,.3),[mn.MZ],-6,nota='passagem de marcha gravada inteira: referencia para a curva de giro');ponto('troca-real','13',corta(mn.SX,14.0+7-9.0+.0,15.2,.15,.3) if False else corta(mn.SX,12.0,14.6,.15,.3),[mn.SX],-6,nota='passagem de marcha gravada inteira: referencia para a curva de giro')
# ---- corte de giro: alterna ciclos em pe embaixo e aliviando, no compasso medido no Saxo batendo no corte
x=som(mn.SA)[::2].astype(float);w=480;E=[]
for a,b in((.65,1.2),(2.6,3.15),(4.05,4.5),(8.05,8.6),(9.75,10.4),(13.05,13.7),(14.9,15.3)):
    q=x[int(a*S):int(b*S)];e=np.sqrt(np.convolve(q**2,np.ones(w*2)/(w*2),'same'))[::240];e=e-e.mean();P=np.abs(np.fft.rfft(e*np.hanning(len(e)),4096))**2;f=np.fft.rfftfreq(4096,240/S);i=(f>5)&(f<30);E.append((f[i][P[i].argmax()],np.ptp(20*np.log10(np.abs(e+0)+1e-3)) and 20*np.log10((np.percentile(e,95)+np.sqrt((q**2).mean()))/(np.percentile(e,5)+np.sqrt((q**2).mean())))))
BAT=float(np.median([a for a,_ in E]));FU=float(np.median([b for _,b in E]));print('corte no Saxo: batidas/s',[round(a,1) for a,_ in E],'fundo dB',[round(b,1) for _,b in E])
for c in NC:
    for p,Q in(('fora',FORA),('dentro',DENTRO)):
        C=ciclo(6500);a=Q[c,'carga',6500];b=Q[c,'alivio',6500];n=min(len(a),len(b))//C*C;a=a[:n];b=b[:n]*10**(-max(4,FU)/20);g=random.Random(3);m=np.zeros(n);i=0;T=S/BAT
        while i<n-T*.6:
            T2=int(T*g.uniform(.82,1.18));m[i:i+int(T2*g.uniform(.45,.62))]=1;i+=T2
        k=np.hanning(int(.012*S));k/=k.sum();m=np.fft.irfft(np.fft.rfft(m)*np.fft.rfft(np.roll(np.pad(k,(0,n-len(k))),-len(k)//2)),n);grava(f'm{c}-{p}-corte',norma(a*m+b*(1-m)),tipo='corte',carro=NC[c],escuta=p,giro=6500,laco=True,ganho=ganho(p,'carga',len(GIROS)-1),batidas_por_s=round(BAT,1),fontes=[z[0] for z in L[c,'carga',6500][1]+L[c,'alivio',6500][1]])
# ---- re com o assobio da caixa
for c,k,jan,RR in(('15',mn.GF,None,(1200,2000,3000,4000)),('13','fs425648',[(.6,6)],(2000,2500,3000))):
    for R in RR:
        y,inf=mn.laco(c,'carga',R,so=[(k,jan,1)]);C=ciclo(R);F=np.fft.rfft(y);o=np.fft.rfftfreq(len(y),1/S)/(2*S/C);h=10*np.log10(np.abs(F)**2+1e-9)
        ap=[(q,10*np.log10((np.abs(F[np.abs(o-q)<.12])**2).max())-np.median(h[np.abs(o-q)<1.5])) for q in np.arange(7,60,.5)];ap=[(q,round(float(v))) for q,v in ap if q%2>0 or q>16];ap.sort(key=lambda z:-z[1]);print('re',c,R,inf,'notas da caixa (ordem, dB acima do fundo)',ap[:5])
        a=norma(pinta(y,.5*fora(c,'carga',R,y),32,15000));grava(f'm{c}-fora-re-{R}',a,tipo='re',carro=NC[c],escuta='fora',giro=round(S*120/C,2),laco=True,ganho=round(float(np.interp(R,GIROS,GF)),1),fontes=[k]);b=norma(pinta(a,.7*dentro(c,'carga',R,a),28,10000));grava(f'm{c}-dentro-re-{R}',b,tipo='re',carro=NC[c],escuta='dentro',giro=round(S*120/C,2),laco=True,ganho=round(float(np.interp(R,GIROS,GD)),1),fontes=[k])
# ---- sofrendo: um cilindro morto e falhas soltas. Troca a janela daquela explosao pela mesma janela do motor aliviando
for c in NC:
    for p,Q in(('fora',FORA),('dentro',DENTRO)):
        for R in(900,1500,2500,3500):
            C=ciclo(R);a=Q[c,'carga',R];b=Q[c,'alivio',R];n=min(len(a),len(b))//C*C;a=a[:n];b=b[:n]*10**(-(9 if R>900 else 14)/20);g=random.Random(R);m=np.ones(n);q=C/4
            for i in range(n//C):
                for j in range(4):
                    if j==1 and g.random()<.93 or j!=1 and g.random()<.07:m[int((4*i+j)*q):int((4*i+j+1)*q)]=0
            w=max(8,int(q*.3));k=np.hanning(w);k/=k.sum();m=np.fft.irfft(np.fft.rfft(m)*np.fft.rfft(np.roll(np.pad(k,(0,n-w)),-w//2)),n);y=a*m+b*(1-m)
            if R==900:
                N=n;u=np.arange(N)/N;gg=np.random.default_rng(8);d=sum(gg.normal()/kk**.5*np.sin(2*np.pi*(kk*u+gg.uniform())) for kk in range(1,12));d*=.035/d.std();ph=np.cumsum(1+d);ph=ph/ph[-1]*N;y=np.interp(np.arange(N),np.concatenate([[0],ph]),np.concatenate([y,[y[0]]]))
            grava(f'm{c}-{p}-sofre-{R}',norma(y),tipo='sofrendo',carro=NC[c],escuta=p,giro=round(S*120/C,2),laco=True,ganho=round(float(np.interp(R,GIROS,GF if p=='fora' else GD)),1),fontes=[z[0] for z in L[c,'carga',R][1]+L[c,'alivio',R][1]])
pickle.dump((FORA,DENTRO),open('/tmp/ab/fd.pkl','wb'));json.dump(S_,open('/tmp/ab/sons.json','w'),ensure_ascii=False)
print('--- lacos: emenda / onda dB / ciclos iguais / centro Hz')
for c in NC:
    for p in('fora','dentro'):
        for m in(1,0):
            Z=[s for s in S_ if s['tipo']=='laco' and s['carro']==NC[c] and s['escuta']==p and s['carga']==m];print(c,p,'pe' if m else 'al',' '.join(f"{round(s['giro'])}:{s['med']['emenda']}/{s['med']['onda_db']}/{s['med']['ciclos_iguais']}/{s['med']['centro_hz']}" for s in Z))
print(len(S_))
