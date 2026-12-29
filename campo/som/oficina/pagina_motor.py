# Monta campo/som/ouvir-motor.html: tres trechos crus de motor (so corte e volume) e a bicicleta
import json,base64,subprocess,glob,os,numpy as np
R='/home/claude/azndgaf.github.io/campo/som/';D=R+'fonte/credito/';O=R+'arquivos/motor-candidatas/';os.makedirs(O,exist_ok=True);S=48000
b=lambda p:base64.b64encode(open(p,'rb').read()).decode()
M=[('mazda-323','fs19024.ogg',2.5,'Mazda 323, 1.5','Microfone dentro do cofre, carro andando e trocando marcha.',['Com carga: sim','De perto: sim, no cofre','Vai até perto de 3.300 giros (estimado)','51 segundos ao todo, em duas gravações'],'han1, Freesound, crédito (CC BY 4.0)','https://freesound.org/s/19024/'),
('renault-twingo','cm-Renault-Twingo*',9.4,'Renault Twingo 2002, 58 cv','Carro parado, com aceleradas.',['Com carga: não','De perto: parece, mas o autor não diz onde estava o microfone','24 segundos aproveitáveis'],'Sound Effects HD Indie Studios, pelo Wikimedia Commons, crédito (CC BY 3.0)','https://commons.wikimedia.org/wiki/File:Renault_Twingo_(2002)_-_engine_and_exhaust_sound_(YouTube_1iwuiuqE2QY).opus'),
('suzuki-swift','cm-Suzuki-Swift-engine*',19.5,'Suzuki Swift, 1.3','Escape original, carro parado, giro alto.',['Com carga: não','De perto: no escape, segundo o título','17 segundos aproveitáveis'],'Highr Revs, pelo Wikimedia Commons, crédito (CC BY 3.0)','https://commons.wikimedia.org/wiki/File:Suzuki_Swift_-_engine_and_exhaust_sound_(YouTube_kAWnNJYrR6k).opus')]
C=[]
for k,f,t,n,d,L,a,u in M:
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-t','15','-i',glob.glob(D+f)[0],'-f','f32le','-ac','2','-ar','48000','-'],capture_output=True).stdout,np.float32).reshape(-1,2).astype(float);g=min(.95/np.abs(x).max(),10**(-17/20)/np.sqrt((x**2).mean()));x*=g
    p=O+k+'.flac';subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar','48000','-ac','2','-i','-','-sample_fmt','s16','-map_metadata','-1',p],input=x.astype('f4').tobytes(),check=True);m=x[:,int((x**2).sum(0).argmax())];P=np.abs(np.fft.rfft(m))**2;q=np.fft.rfftfreq(len(m),1/S);v=round(100*P[(q>=1000)&(q<5000)].sum()/P[q>25].sum());print(k,len(x)/S,'ganho',round(20*np.log10(g),1),'rms',round(20*np.log10(np.sqrt((x**2).mean())),1),'1-5k',v)
    C.append(dict(n=n,d=d,l=L+[f'Energia entre 1 e 5 kHz no trecho: {v}%'],a=a,u=u,s=b(p)))
J=json.load(open(R+'arquivos/bicicleta/bicicleta.json'))['sons']
G=[('Catraca livre, em laço','roda girando sem pedalar, três velocidades','catraca-livre'),('Catraca, gravação corrida','a roda perdendo velocidade','catraca-p','catraca-andando'),('Corrente sob força, em laço','pedalando de verdade','corrente'),('Freio no aro','quatro freadas que chiam, e a roda parando','freio'),('Campainha','três campainhas diferentes ou mais','campainha'),('Raio que tilinta','bicicleta velha','raio')]
B=[dict(n=g[0],d=g[1],s=[dict(g=f['ganho'],l=f['laco'],d=b(R+'arquivos/bicicleta/'+f['arquivo'])) for f in J if f['arquivo'].startswith(tuple(g[2:]))]) for g in G];assert sum(len(x['s']) for x in B)==len(J)
B[4]['d']='quatro campainhas diferentes'
H=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'pagina-motor-modelo.html')).read().replace('/*DADOS*/','const C='+json.dumps(C,ensure_ascii=False)+',B='+json.dumps(B,ensure_ascii=False)+';')
open(R+'ouvir-motor.html','w').write(H);print(round(len(H)/1e6,1),'MB')
