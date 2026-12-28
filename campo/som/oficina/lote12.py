# Lote 12: moto que cai, corpo que escorrega, capacete, e o fogo do trânsito
from oficina import *;from lote5 import src;import sys,random
SO=sys.argv[1:];sys.argv=['x','__nada__'];import lote11 as W,lote10 as Q
Q.SO[:]=SO;um,roda,tr,junta,B,grao,vel,cai,at=Q.um,Q.roda,Q.tr,Q.junta,borda,Q.grao,W.vel,W.cai,W.at
PE=src('fs151624')[:int(.6*SR)];PESO=lambda c=420:B(lp(PE,c),.0008,.3)
BK=lambda a,d,r=.72,lo=70,hi=12000:B(vel(at('fs533914',a,a+.45,d*r,.002,lo=lo,hi=hi),r),.0008,.25)  # queda de bicicleta de verdade, mais lenta: a moto pesa dez vezes mais
# ---------- moto
um('moto-tomba','Moto tomba no asfalto','batida',[(['fs151624','fs533914'],junta((0,-1,PESO()),(.004,-4,BK(a,d)),(.13+.02*i,-11,BK(b,.5,.8)))) for i,(a,d,b) in enumerate(((3.29,1.0,25.72),(5.05,.6,8.86),(7.58,.5,18.63),(26.68,.7,5.05)))],pico=-2,ganho=1,nota='bicicleta caindo, mais lenta, com uma pancada pesada por baixo; moto caindo não existe em CC0')
um('moto-cai','Moto bate no chão correndo','batida',[(['fs151624','fs533914','fs587443','fs703248'],junta((0,-2,PESO(600)),(.0,-2,BK(a,1.2,.75)),(.02,-6,B(tr('fs587443',c,c+1.0,90,9000),.001,.4)),(.03,-8,B(tr('fs703248',.0+p,1.5+p,150,10000),.002,.6)))) for a,c,p in ((10.26,4.59,0),(27.53,10.82,.5),(31.86,0.,.9),(37.26,15.25,.2))],pico=-1.5,ganho=3,nota='bicicleta, lataria e plástico reais, montados')
KD=[('fs545562',8.0,8.5),('fs545562',8.85,11.6),('fs545562',12.75,13.1),('fs545562',13.7,16.3),('fs545562',19.42,19.85),('fs545562',20.8,21.4),('fs545562',25.27,25.7),('fs545562',25.99,26.5)];CH=[('fs104351',.4,3.7)]
def mist(a,b,g):n=min(len(a),len(b));return a[:n]/np.sqrt((a[:n]**2).mean())+lin(g)*b[:n]/np.sqrt((b[:n]**2).mean())
if Q.quer('moto-raspa'):roda('moto-raspa','Moto raspando no asfalto','pneu',['fs104351','fs545562','fs321488'],mist(grao(0,CH+[('fs321488',.1,1.6)],10,31,160,11000),grao(0,KD,10,32,70,6000),-3),9,.25,nivel=-17,ganho=2,nota='cadeira de metal e ferro pesado arrastados no concreto')
um('moto-assenta','Moto assenta e para','batida',[(['fs533914'],junta((0,-2,BK(a,.45,.85)),(t,-9,BK(b,.35,.95)))) for a,b,t in ((25.03,35.35,.21),(7.58,25.03,.17),(36.30,7.58,.26))],pico=-6,ganho=-8)
def solta(k,a,d,r0,t):x=hp(src(k)[int(a*SR):int((a+d)*SR)],300);return cai(limpa(x,.8),r0,.22,t)
um('roda-livre','Roda girando solta até parar','carro',[(['fs494328'],B(solta('fs494328',1,9,.95,4.2),.05,.8)),(['fs218300'],B(solta('fs218300',9.0,8,.9,3.6),.05,.7)),(['fs494328'],B(solta('fs494328',6,9,.8,3.4),.05,.7))],pico=-8,ganho=-16,kb=96,nota='roda de bicicleta girando solta, desacelerada')
um('capacete-bate','Capacete bate no chão','impacto',[([k],B(at(k,a,b,d,.002,lo=70),.0008,.15)) for k,a,b,d in (('fs550295',4.6,5.0,.7),('fs550295',17.9,18.1,.6),('fs550295',21.2,21.5,.6),('fs614200',13.05,13.25,.5),('fs614200',11.9,12.1,.35))],pico=-3,ganho=-3)
if Q.quer('corpo-escorrega'):roda('corpo-escorrega','Corpo e jaqueta escorregando no chão','luta',['1104','163','fs321488'],mist(grao(0,[('1104',.25,.9),('1104',1.4,2.0),('1104',4.5,5.0),('13',.1,.6),('13',2.2,2.7)],9,41,150,9000),grao(0,[('fs321488',.1,1.6),('163',1.,5.)],9,42,200,5000),-5),8,.25,nivel=-21,ganho=-2,nota='tecido grosso e pedra arrastada')
# ---------- fogo
um('fogo-gas','Gás escapando antes da bola','carro',[(['fs457443'],B(tr('fs457443',.45,5.3,500,14000),.25,.4))],pico=-7,ganho=-6,etapa=3,kb=96,nota='ar comprimido de verdade')
um('fogo-labareda','Labareda sobe de uma vez','ambiente',[(['fs244926'],B(tr('fs244926',.12,2.4,40,11000),.02,1.1)),(['1340'],B(tr('1340',.03,1.9,35),.01,.8)),(['1342'],B(tr('1342',.08,1.6,35),.01,.7)),(['fs539972','1341'],junta((0,-3,B(tr('fs539972',0,.75,35),.002,.3)),(.05,-3,B(tr('1341',.05,1.8,60),.02,.9))))],pico=-2,ganho=2,etapa=3)
def bola(k,a,r):  # o estouro é de um carro queimando de verdade; o corpo é gasolina acendendo, mais lenta porque a bola é maior
    e=src('fs843249');return sat(junta((0,-1,B(sat(vel(hp(e,35),r),4),.0004,.25)),(.0,-2,B(sat(lp(vel(src('fs539972'),.55),500),3),.001,.7)),(.03,-3,B(vel(tr(k,a,a+1.7,30),.6),.02,1.4)),(.25,-9,B(tr('fs563765',.5,3.4,50),.3,1.8))),10)
um('fogo-bola','Bola de fogo do tanque','ambiente',[(['fs843249','fs539972',k,'fs563765'],bola(k,a,r)) for k,a,r in (('1340',.04,.62),('1341',.05,.7),('1342',.1,.56))],pico=-1,ganho=6,etapa=3,kb=128,nota='montagem de estouro de carro em chamas e gasolina acendendo, mais lentos')
if Q.quer('fogo-estala'):
    L=[]
    for k in ('987','fs181563'):  # os estalos mais fortes e isolados da fogueira
        x=hp(src(k),200);h=96;e=20*np.log10(np.sqrt((x[:len(x)//h*h].reshape(-1,h)**2).mean(1))+1e-9);c=[i for i in range(60,len(e)-200) if e[i]==e[i-50:i+51].max() and e[i]-np.median(e[i-60:i-4])>16];c.sort(key=lambda i:-e[i]);L+=[([k],B(x[max(0,i*h-int(.004*SR)):i*h+int(.22*SR)],.0006,.12)) for i in c[:4]]
    um('fogo-estala','Estalo do fogo','ambiente',L,pico=-4,ganho=-5,etapa=3)
if Q.quer('fogo-grande'):
    a=hp(sat(tr('fs386560',5,30,45,14000),1),45);b=tr('fs483318',5,30,70);c=tr('fs181563',5,30,150);r=lambda x:x/np.sqrt((x**2).mean());roda('fogo-grande','Carro em chamas','ambiente',['fs386560','fs483318','fs181563'],r(a)+.8*r(b)+.35*r(c),None,1.5,nivel=-17,etapa=3,kb=128,nota='incêndio grande de verdade, com madeira estalando por cima')
