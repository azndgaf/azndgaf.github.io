# Lote 5: eventos soltos da avenida, cada um com lugar no mapa, e leitos com a variação de nível da rua real
from oficina import *
from rua_mede import abre,vida,curva
import glob
def src(k):
    p=F+k+'.ogg' if os.path.exists(F+k+'.ogg') else F+k+'.flac';return canal(abre(p))
def corta(ev,nome,k,L,lo=60,hi=16000,limpo=0,a=.05,s=.4,tipo='veiculo',pico=-2.,ganho=0,inicio=1,**ex):
    x=src(k) if isinstance(k,str) else None
    for i,(t0,t1) in enumerate(L):
        y=x[int(t0*SR):int(t1*SR)]
        if limpo:y=limpa(y,limpo,x[int(limpo_am[k][0]*SR):int(limpo_am[k][1]*SR)] if k in limpo_am else None)
        y=lp(hp(y,lo,2),hi,1);y=borda(y,a,s);id=f'{ev}-{i+inicio}';f=grava(id,y,tipo,[('FS:' if k.startswith('fs') else 'BSB:')+k.replace('fs','')],nome,evento=ev,pico=pico,ganho=ganho,**ex);print(id,f['dur'],f['med'])
if __name__!="__main__":corta=lambda *a,**k:0
limpo_am={'fs640629':(20,22),'fs607820':(5,5.8),'fs187920':(5,7),'fs323143':(47,51)}
for g in () if __name__!='__main__' else ('freio-a-ar*','apito-guarda*','obra-rompedor*','passarinho*','onibus-passa*','moto-corredor*','aviao*','portao*'):
    for f in glob.glob(REG+g+'.json'):
        os.remove(RAIZ+'/'+json.load(open(f))['arquivo']);os.remove(f)
corta('freio-a-ar','Ônibus solta o ar','fs454420',[(3.5,6.4),(10.0,12.9),(36.6,38.7)],lo=60,a=.15,s=.6);corta('freio-a-ar','Ônibus solta o ar','fs607820',[(2.5,6.0)],lo=60,a=.15,s=.9,inicio=4)
corta('apito-guarda','Apito de guarda noturno (gravado em São Paulo)','fs640629',[(49.1,52.0)],lo=1150,hi=5200,limpo=.55,a=.03,s=.7,tipo='sirene')
corta('obra-rompedor','Rompedor quebrando concreto','fs187920',[(1.45,4.6),(7.35,16.4)],lo=70,a=.01,s=.12,tipo='veiculo');corta('obra-rompedor','Rompedor quebrando concreto','fs323143',[(52.7,57.3),(59.4,63.8),(64.7,68.9),(82.,88.4)],lo=70,a=.01,s=.12,inicio=3)
corta('passarinho','Passarinho na árvore da calçada','fs607820',[(1.55,2.4),(6.55,7.1),(8.0,8.5),(9.3,10.4),(12.3,12.8),(14.3,15.2),(15.95,17.4)],lo=2600,limpo=1.,a=.02,s=.12,tipo='ambiente',canais_=1)
corta('onibus-passa','Ônibus passa','fs238965',[(.3,29),(37.5,51.8)],lo=40,a=.6,s=2.)
corta('moto-corredor','Moto passa no corredor','fs450702',[(19.5,26.5)],lo=60,a=.3,s=1.2);corta('moto-corredor','Moto passa no corredor','fs3190',[(1.2,4.7),(4.75,8.6)],lo=60,a=.4,s=.6,inicio=2);corta('moto-corredor','Moto passa no corredor','fs425170',[(.2,10)],lo=60,a=.5,s=2,inicio=4)
corta('aviao','Avião na descida para Congonhas','fs251966',[(.1,27.6)],lo=40,a=2,s=4);corta('aviao','Avião na descida para Congonhas','fs51490',[(.1,17.6)],lo=40,a=1.5,s=3,inicio=2)
if __name__=='__main__':
    # leitos: o nível respira como na gravação; só o que denunciaria a volta do laço é contido
    from lote4 import nivela
    def leito(id,k,a,b,nome,af,ganho,**ex):
        x=abre(F+k+('.ogg' if os.path.exists(F+k+'.ogg') else '.flac'))[int(a*SR):int(b*SR)];x=hp(x,38);y,q=laco(nivela(x,af,1.2),None,3.,casa=False);r=grava(id,y,'ambiente',['FS:'+k[2:]],nome,loop=True,nivel=-20,ganho=ganho,evento=id,**ex);print(id,r['dur'],r['emenda'],vida(y),curva(y))
    leito('paulista-dia','fs255142',2,109,'Paulista de dia (gravada em São Paulo)',.28,4)
    # de 25 a 128 s: o único trecho longo sem sirene (o juiz aponta sirene em quase todo o resto)
    leito('paulista-noite','fs590763',25,128,'Avenida de madrugada',0.2,-6,nota='gravação de outra cidade')
    r=json.load(open(REG+'paulista-domingo.json'));x=abre(RAIZ+'/'+r['arquivo']);x=x[int(r['ini']*SR):int(r['fim']*SR)]
    if r['dur']<40:
        # domingo: o murmúrio vai e vem com a mesma respiração medida na rua real
        e=lp(hp(abre(F+'fs255142.flac').mean(1),150),8000)**2;n=SR//4;e=10*np.log10(e[:len(e)//n*n].reshape(-1,n).mean(1)+1e-12);from scipy.ndimage import gaussian_filter1d;e=gaussian_filter1d(e,5);e=e[40:40+240];e=e-np.median(e);e=np.clip(e*.75,-5,6)
        y=np.concatenate([x,x[::1]])[:60*SR];e=np.interp(np.arange(len(y)),np.arange(len(e))*n,e);y=y*lin(1)**0*(10**(e/20))[:,None];y,q=laco(y,None,2.,casa=False);r2=grava('paulista-domingo',y,'ambiente',r['fontes'],r['nome'],loop=True,nivel=-20,ganho=-9,evento='paulista-domingo',nota=r.get('nota'));print('domingo',r2['dur'],r2['emenda'],vida(y))
    