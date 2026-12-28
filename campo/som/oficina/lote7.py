# Lote 7: trovão perto com estalo, pneu na rua molhada, chuva no teto do carro e bueiro escorrendo
from lote5 import src,abre,lp,hp
from motores import *
import glob
for f in glob.glob(REG+'trovao-perto*'):os.remove(f)
for i,(k,a,b) in enumerate([('fs534023',.45,12.5),('fs347853',.9,16),('fs243778',.9,20),('fs523905',7.95,26),('fs397952',.3,17),('fs243614',7.3,30)],1):
    x=src(k)[int(a*SR):int(b*SR)];f0={'fs523905':150}.get(k);x=hp(x,26);t=ataque(x,0,3,.3);x=x[max(0,int((t-.35)*SR)):]
    z=sat(x,3);f=grava(f'trovao-perto-{i}',borda(z,.02,4),'trovao',['FS:'+k[2:]],f'Trovão perto {i}',evento='trovao-perto',pico=-1.5,kb=128)
    ff,p=S.welch(z[:SR*3],SR,nperseg=4096);print(f['id'],f['dur'],f['med']['crista'],'acima de 8 kHz: %.0f dB'%(10*np.log10(p[ff>8000].sum()/p.sum())))
Y=[]
for k,L in {'fs399822':[(14.2,18.6),(19.5,23.1)],'fs174820':[(12,16.5),(24.2,25.6),(50.2,51.6),(75,76.6),(95.2,96.3),(102.2,103.8)],'fs648786':[(2,4),(7.6,9.4),(38.8,42.6),(57.2,59.4),(65.6,67.6),(77.6,81.6)]}.items():
    x=src(k)
    for a,b in L:Y.append(hp(x[int(a*SR):int(b*SR)],130,2))
y,_=tece(uniforme(Y,16),15,.01,seed=6,ov=.35);z,q=laco(y,14,.5,casa=False);r=grava('pneu-molhado',z,'pneu',['FS:399822','FS:174820','FS:648786'],'Pneu rolando na rua molhada',loop=True,nivel=-20,evento='pneu-molhado',ganho=-3,kb=112);print(r['id'],r['med']['cen'],r['emenda'])
x=abre(F+'1294.flac');m=x.mean(1);print('1294',len(x)/SR);x=x[int(31*SR) if len(x)>62*SR else SR:];x=hp(x,110,1);x=prat(x,1500,5,True);z,q=laco(x[:28*SR],None,1.,casa=False);r=grava('chuva-teto-carro',z,'chuva',['BSB:1294'],'Chuva no teto do carro',loop=True,nivel=-20,evento='chuva-teto-carro',ganho=-4);print(r['id'],r['med']['cen'])
x=abre(F+'fs455679.ogg')[int(18*SR):int(40.5*SR)];x=hp(x,120,2);z,q=laco(x,None,1.2,casa=False);r=grava('chuva-bueiro',z,'chuva',['FS:455679'],'Água escorrendo no bueiro e pingando',loop=True,nivel=-20,evento='chuva-bueiro',ganho=-4);print(r['id'],r['dur'],r['med']['cen'])
