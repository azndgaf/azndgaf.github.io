# Lote 10: carro que quebra aos poucos, vidro, fogo, pneu estourando, piso novo e cidade viva. Tudo de gravação CC0; quando é montagem, a nota diz
from oficina import *;from lote5 import src;import random,sys
SO=sys.argv[1:] 
def quer(ev):return not SO or any(ev.startswith(s) for s in SO)
FT=lambda k:('FS:' if k.startswith('fs') else 'BSB:')+k.replace('fs','')
def tr(k,a,b,lo=60,hi=16000):return lp(hp(src(k)[int(a*SR):int(b*SR)],lo,2),hi,1)
def junta(*P):  # P: (onde em s, ganho dB, som)
    n=max(int(t*SR)+len(x) for t,g,x in P);o=np.zeros(n)
    for t,g,x in P:o[int(t*SR):int(t*SR)+len(x)]+=x/(np.abs(x).max()+1e-9)*lin(g)
    return o
def um(ev,nome,tipo,L,pico=-2.,ganho=0,nota=None,**ex):
    if not quer(ev):return
    for i,(ks,x) in enumerate(L):
        id=f'{ev}-{i+1}' if len(L)>1 else ev;r=grava(id,x,tipo,[FT(k) for k in ks],nome,evento=ev,pico=pico,ganho=ganho,**(dict(nota=nota) if nota else {}),**ex);print(id,r['dur'],r['med'])
def roda(ev,nome,tipo,ks,x,dur=None,xf=.4,nivel=-20,ganho=0,nota=None,**ex):
    if not quer(ev):return
    y,q=laco(x,dur,xf,casa=False) if xf>=.2 else laco(x,dur,xf);r=grava(ev,y,tipo,[FT(k) for k in ks],nome,loop=True,nivel=nivel,evento=ev,ganho=ganho,**(dict(nota=nota) if nota else {}),**ex);print(ev,r['dur'],r['emenda'],r['med'])
B=borda
# ---------- motor
roda('biela-bate','Biela batendo, motor de verdade a 1.500 giros','carro',['fs535073'],hp(tr('fs535073',.3,11.3),170,2),None,.16,nivel=-19,giro=1500)
x=hp(src('fs203962'),1250,3);y=tr('fs104026',.15,1.85,950,9000);y=np.concatenate([y,y[::-1]]);y=np.tile(y,3)[:len(x)]
if quer('correia-chia'):
    e=np.abs(S.hilbert(lp(np.abs(x),14)));e=np.clip(e/np.percentile(e,85),.25,1.25);z=x/np.sqrt((x**2).mean())+.55*lp(e[:len(y)],14)*y/np.sqrt((y**2).mean());roda('correia-chia','Correia chiando','carro',['fs203962','fs104026'],z,None,.3,nivel=-21,nota='chiado do motor gasto somado a borracha escorregando; falta gravação só de correia')
roda('agua-ferve','Água fervendo no radiador','carro',['492','805'],lp(tr('492',.2,13.6,70),5200,1)/.05*.05+.10*lp(tr('805',34,47.4,900),7000,1)*(np.sqrt((src('492')**2).mean())/np.sqrt((src('805')**2).mean())),None,.6,nivel=-22)
roda('escape-furado-lenta','Escapamento furado, marcha lenta','carro',['674'],tr('674',16,40,28),None,.3,nivel=-19,giro=1080,kb=112)
roda('escape-furado','Escapamento furado, 2.400 giros','carro',['677'],tr('677',27.6,34.4,28),None,.25,nivel=-18,giro=2400,kb=128)
F3=lambda k,c,a=0:sat(lp(hp(src(k)[int(a*SR):int((a+.42)*SR)],55),c,2),7)
um('escape-estouro','Estouro no escapamento','carro',[(['1139'],B(F3('1139',2600),.0005,.2)),(['1140'],B(F3('1140',2100),.0005,.2)),(['fs843249'],B(sat(lp(hp(src('fs843249'),60),2800,2),5),.0005,.2))],nota='estalo de rojão e estouro de carro em chamas, abafados como dentro do cano')
um('cambio-arranha','Marcha arranhando','carro',[(['fs656203'],B(lp(tr('fs656203',a,a+.62,180),6500),.01,.12)) for a in (7.25,9.25,20.1)],pico=-4,nota='engrenagem de metal real, não é um câmbio de carro')
um('motor-trava','Motor travando','carro',[(['fs216531','fs151624'],junta((0,-5,B(tr('fs216531',10.6,11.9,50,6000),.02,.06)),(1.24,-1,B(lp(tr('fs151624',0,.9,45),1700,2),.001,.3))))],nota='montagem: motor de partida girando e pancada seca')
um('partida-nao-pega','Motor de partida girando sem pegar','carro',[(['fs216531'],B(tr('fs216531',.5,5.95,45),.03,.2)),(['fs216531'],B(tr('fs216531',6.4,12.2,45),.03,.2))],kb=96)
roda('roda-raspa','Pneu raspando na lata','pneu',['163'],hp(tr('163',.6,11.4,120,7000),120),None,.25,nivel=-22,nota='borracha raspando, gravação de estúdio')
def grao(ks,L,dur,seed,lo=120,hi=14000):
    r=random.Random(seed);P=[tr(k,a,b,lo,hi) for k,a,b in L];P=[p/np.sqrt((p**2).mean()) for p in P];n=int(.06*SR);out=None;u=np.linspace(0,1,n);ult=-1
    while out is None or len(out)<(dur+1)*SR:
        i=r.choice([j for j in range(len(P)) if j!=ult or len(P)==1]);ult=i;p=P[i];t=int(min(len(p),r.uniform(.3,.8)*SR));s=r.randrange(0,max(1,len(p)-t));g=p[s:s+t]*lin(r.uniform(-3,2))
        out=g.copy() if out is None else np.concatenate([out[:-n],out[-n:]*np.cos(u*np.pi/2)+g[:n]*np.sin(u*np.pi/2),g[n:]])
    return out
ARR=[('fs321488',.1,2.3),('fs321488',.5,2.4),('fs104361',.1,1.9),('fs104361',11.0,11.9)];roda('escape-arrasta','Cano arrastando no asfalto','batida',['fs321488','fs104361','fs422431'],grao(0,ARR+[('fs422431',.05,.95)],9,12,210,10000),9,.2,nivel=-19,nota='machado e cano arrastados no concreto')
# ---------- vidro
um('vidro-lam-trinca','Para-brisa trinca em estrela','impacto',[(['fs806423'],B(tr('fs806423',0,1.1,90),.0005,.25)),(['2205','fs784151'],junta((0,-1,B(tr('fs784151',0,.55,140),.0005,.2)),(.06,-9,B(tr('2205',0,.8,400),.001,.3)))),(['2208','fs806423'],junta((0,-2,B(tr('fs806423',.0,.6,130),.0005,.2)),(.1,-7,B(tr('2208',0,.8,500),.001,.3))))],nota='espelho e placa quebrando, com gelo trincando: não há CC0 de laminado')
um('vidro-lam-cresce','A trinca anda no para-brisa','impacto',[([k],B(tr(k,0,d,500),.0008,.12)) for k,d in (('2205',.6),('2206',.55),('2207',.5),('2208',.6))],pico=-5,nota='gelo trincando')
um('vidro-lam-cede','Para-brisa cede e pende','impacto',[(['fs669718','2205'],junta((0,-3,B(lp(tr('fs669718',5.4,6.3,60),3800),.001,.3)),(.09,-4,B(tr('2205',0,1.7,350),.001,.4)),(.2,-9,B(tr('fs511784',.0+5.0,6.4,900),.05,.4)))),(['387','2206'],junta((0,-1,B(lp(tr('387',0,1.3,70),6500),.0005,.5)),(.25,-7,B(tr('2206',0,1.2,350),.001,.3))))])
um('vidro-temp-estoura','Vidro temperado estoura (janela de carro real)','impacto',[(['fs669718'],B(tr('fs669718',8.6,10.4,60),.0006,.5)),(['fs669718','fs591069'],junta((0,-1,B(tr('fs669718',8.62,9.4,60),.0006,.3)),(.05,-5,B(tr('fs591069',20.72,22.6,1200),.002,.6)))),(['fs591069'],B(tr('fs591069',7.28,9.6,110),.0006,.6)),(['fs591069'],B(tr('fs591069',2.82,4.9,110),.0006,.6))],pico=-1.5)
um('vidro-graos','Grãos de vidro caindo','impacto',[(['fs591069'],B(tr('fs591069',a,b,1500),.02,.5)) for a,b in ((3.45,5.0),(8.4,9.9),(12.15,13.4),(17.1,18.4))],pico=-6)
roda('vento-janela','Vento entrando pela janela','carro',['fs50911','fs361487'],(lambda a,b:a/np.sqrt((a**2).mean())+.55*lp(b,3500)[:len(a)]/np.sqrt((lp(b,3500)**2).mean()))(tr('fs50911',49,66,45),tr('fs361487',.4,19.4,60)),None,1.2,nivel=-20,kb=112)
# ---------- fogo
roda('fogo-pequeno','Fogo pequeno estalando','ambiente',['987'],hp(tr('987',6,38,90),90),None,1.2,nivel=-24,etapa=3,kb=96)
roda('fogo-medio','Fogo na grade e no capô','ambiente',['fs181563','1342'],(lambda a,b:a/np.sqrt((a**2).mean())+.8*b[:len(a)]/np.sqrt((b**2).mean()))(tr('fs181563',.5,27,50),tr('1342',4,31,35)),None,1.5,nivel=-21,etapa=3,kb=112)
roda('fogo-grande','Carro em chamas','ambiente',['fs563765','fs181563','1342'],(lambda a,b:a/np.sqrt((a**2).mean())+.35*lp(b,900)[:len(a)]/np.sqrt((lp(b,900)**2).mean()))(tr('fs563765',.3,17.2,35)+1.6*tr('fs181563',8,24.9,60)*(np.sqrt((tr('fs563765',.3,17.2,35)**2).mean())/np.sqrt((tr('fs181563',8,24.9,60)**2).mean()))*.5,tr('1342',20,40,60)),None,1.5,nivel=-17,etapa=3,kb=128)
um('fogo-pega','O fogo pega','ambiente',[(['fs244926'],B(tr('fs244926',0,3.7,35),.01,1.2)),(['1340'],B(tr('1340',0,2.2,35),.02,.9)),(['1341'],B(tr('1341',0,2.4,35),.02,.9))],etapa=3,fmt='mp3',kb=96)
roda('extintor','Extintor','carro',['fs457443'],tr('fs457443',.3,5.0,140),None,.4,nivel=-15,etapa=3)
# ---------- pneu
def esp(a,b):return B(tr('1486',a,b,160),.004,.45)
um('pneu-estoura','Pneu estoura (estouro de carro em chamas real)','pneu',[(['fs843249','1486'],junta((0,-1,B(sat(tr('fs843249',0,.6,40),4),.0004,.25)),(.03,-13,esp(1,1.8)))),(['1139','fs843249','1486'],junta((0,-2,B(lp(tr('1139',0,.5,45),5200),.0004,.2)),(0,-4,B(lp(tr('fs843249',0,.6,40),2500),.0004,.25)),(.03,-14,esp(5,5.7)))),(['551','fs843249','1486'],junta((0,-5,B(tr('551',0,.5,60),.0004,.2)),(0,-2,B(tr('fs843249',.0,.6,40),.0004,.25)),(.02,-12,esp(9,10))))],pico=-1.)
roda('pneu-esvazia','Pneu esvaziando','pneu',['1486'],tr('1486',2,14,250),None,.5,nivel=-22)
if quer('pneu-murcho'):
    r=random.Random(4);H=[2.53,3.09,3.70,4.61,4.95,5.47,6.21,7.18,8.21,8.49];out=np.zeros(int(7*SR))
    t=0
    while t<6.7:h=r.choice(H);p=B(lp(tr('fs138066',h,h+.17,45),1500,2),.002,.07);out[int(t*SR):int(t*SR)+len(p)]+=p/np.abs(p).max()*lin(r.uniform(-4,0));t+=.142+r.uniform(-.006,.006)
    roda('pneu-murcho','Pneu vazio batendo no asfalto','pneu',['fs138066'],out,6.,.05,nivel=-18,nota='sola de borracha batendo no piso, no ritmo da roda; não há CC0 de pneu vazio')
roda('aro-asfalto','Aro nu no asfalto','pneu',['fs321488','fs104361','fs422431'],grao(0,ARR+[('fs422431',.05,.95)],8,7,260),8,.2,nivel=-18,nota='metal arrastado no concreto')
um('baque-junta','Pneu passando na junta','pneu',[(['fs62532'],B(lp(tr('fs62532',a-.03,a+.32,35),2600),.003,.12)) for a in (10.95,14.92,14.59)],pico=-5)
um('baque-tampa','Pneu na tampa de ferro','pneu',[(['fs62532','2358'],junta((0,-2,B(lp(tr('fs62532',10.92,11.3,35),2600),.003,.12)),(.01,-10,B(lp(tr('2358',a,a+.5,160),4200),.001,.3)))) for a in (.0,.6)]+[(['fs62532','1771'],junta((0,-2,B(lp(tr('fs62532',14.89,15.25,35),2600),.003,.12)),(.01,-12,B(lp(tr('1771',0,.5,160),3600),.001,.3))))],pico=-4,nota='baque de buraco real com chapa de ferro')
# ---------- cidade
um('porta-aco-sobe','Porta de aço subindo','veiculo',[(['918'],B(tr('918',9,16.5,70),.15,.4)),(['918'],B(tr('918',20,27,70),.15,.4)),(['2471'],B(tr('2471',.1,7.8,80),.05,.5))],pico=-2.5,etapa=2,kb=96)
um('porta-aco-desce','Porta de aço descendo','veiculo',[(['fs403715'],B(tr('fs403715',15.0,20.9,70),.05,.4)),(['2475'],B(tr('2475',.1,10.2,80),.05,.4)),(['2472'],B(tr('2472',8.8,18.2,80),.05,.4))],pico=-2.5,etapa=2,kb=96)
um('pombo-arrulha','Pombos arrulhando','ambiente',[(['fs778143'],B(lp(tr('fs778143',a,b,190),7000),.12,.4)) for a,b in ((42,45.2),(63,66.4),(72,75),(103,106.2))]+[(['fs271038'],B(tr('fs271038',.2,3.4,190),.1,.4))],pico=-8,ganho=-2,etapa=2,fmt='mp3',kb=96)
um('pombo-voa','Pombo levanta voo','ambiente',[(['fs438259'],B(limpa(tr('fs438259',a,b,180,9000),.7),.03,.4)) for a,b in ((9.6,11.2),(14.5,16.4),(17.0,19.0))]+[(['840'],B(tr('840',.05,1.1,140),.01,.3)),(['2891'],B(tr('2891',.05,1.5,140),.01,.3))],pico=-5,etapa=2)
roda('bar-gente','Bar cheio, ninguém se entende','ambiente',['fs828867'],tr('fs828867',.3,30.6,110,9000),None,1.5,nivel=-22,etapa=2,kb=112)
if quer('bar-radio'):
    x=tr('fs400698',.05,21.6,260,4200);x=sat(x,4);x=x+sino(x,1700,5,1.2)*.4;roda('bar-radio','Violão no radinho do bar','ambiente',['fs400698'],x,None,.35,nivel=-20,etapa=2,kb=96,nota='violão de bossa CC0 passado por alto-falante pequeno')
um('cachorro','Cachorro latindo longe','ambiente',[(['2954'],B(tr('2954',.08,.95,150),.004,.2)),(['2954'],B(tr('2954',8.02,8.95,150),.004,.2)),(['288'],B(tr('288',.05,3.9,150),.02,.4)),(['916'],B(tr('916',12.2,16.4,150),.05,.4)),(['2352'],B(tr('2352',.05,3.0,150),.02,.4))],pico=-6,etapa=2,fmt='mp3',kb=96)
um('gari-varre','Gari varrendo','ambiente',[(['163'],B(tr('163',a,b,170),.05,.3)) for a,b in ((.5,4.2),(4.4,8.0),(8.1,11.6))],pico=-8,etapa=2,fmt='mp3',kb=96)
um('caminhao-lixo','Caminhão de lixo','veiculo',[(['3577'],B(tr('3577',5,17.5,40),.8,2.2)),(['3578'],B(tr('3578',20,38,40),1.,2.))],pico=-3,etapa=2,kb=96)
um('papel-vento','Papel e sacola que o vento leva','ambiente',[(['785'],B(tr('785',9.0,11.2,350),.1,.5)),(['785'],B(tr('785',13.8,15.6,350),.1,.5)),(['1251'],B(tr('1251',40.5,42.6,300),.1,.5)),(['fs614995'],B(tr('fs614995',21,23.4,500),.2,.5))][:3],pico=-8,etapa=2,fmt='mp3',kb=96)
um('pinga-ar','Ar-condicionado pingando','ambiente',[(['1384'],B(tr('1384',a,a+.45,180),.004,.15)) for a in (.0,3.05,9.95)]+[(['1386'],B(tr('1386',7.0,7.5,180),.004,.15))],pico=-6,etapa=2)
um('camelo-mexe','Camelô mexendo na mercadoria','ambiente',[(['670'],B(tr('670',a,b,220),.05,.35)) for a,b in ((26.2,28.6),(29,31.2))]+[(['1251'],B(tr('1251',36.8,39.4,220),.05,.4)),(['619'],B(tr('619',16.3,18.2,250),.03,.4))],pico=-6,etapa=2,fmt='mp3',kb=96)
um('camelo-monta','Camelô montando a banca','ambiente',[(['773'],B(tr('773',.8,2.9,90),.02,.3)),(['773'],B(tr('773',12.7,15.4,90),.02,.3)),(['2895','1523'],junta((0,-2,B(tr('2895',0,.9,80),.005,.2)),(.7,-6,B(tr('1523',1.2,3.0,80),.03,.4)))),(['2902','2896'],junta((0,-3,B(tr('2902',0,.9,80),.005,.2)),(.55,-4,B(tr('2896',0,.9,80),.005,.2))))],pico=-5,etapa=2)
# ---------- passo
if quer('passo-'):
    from passos import anda,apaga
    for e in ('passo-ladrilho','passo-caco','passo-folha'):apaga(e)
    anda('passo-ladrilho','Tênis em ladrilho',['fs50725','fs630020'],14,trecho={'fs50725':(1.5,18)});anda('passo-caco','Passo em caco de vidro',['fs511784'],10,ganho=-19,trecho={'fs511784':(12.5,29)});anda('passo-folha','Folha seca no chão',['2889','137'],10,ganho=-21,lo=200)
