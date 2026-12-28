# Lote 11: contato da mão, porta, cinto, guarda-chuva, e os piores refeitos (pneu que estoura, motor que trava, estouro de escape, tampa, correia, emenda)
from oficina import *;from lote5 import src;import sys,random
SO=sys.argv[1:];sys.argv=['x','__nada__'];import lote10 as Q
Q.SO[:]=SO;um,roda,tr,junta,B=Q.um,Q.roda,Q.tr,Q.junta,borda
def vel(x,r):return S.resample(x,int(len(x)/r))
def cai(x,de,ate,t):  # rotação que despenca: a própria gravação, cada vez mais lenta
    n=int(t*SR);v=de*(ate/de)**(np.arange(n)/n);p=np.cumsum(v);p=p[p<len(x)-2];return np.interp(p,np.arange(len(x)),x)
def at(k,a,b,d,antes=.001,**f):  # do ataque em diante
    x=src(k);i=ataque(x,max(0,a),b,.12);return tr(k,max(0,i-antes),i+d,**f)
FA,FB=.0006,.12
# ---------- porta: maçaneta que cede e trinco; range; borracha que descola; bate conforme a época
um('porta-macaneta-antiga','Maçaneta de puxar, trinco de ferro','carro',[(['fs361823'],B(tr('fs361823',.0,.40,70),.004,.1)),(['1524'],B(tr('1524',.05,.30,90),.003,.08)),(['1526'],B(tr('1526',.06,.32,90),.003,.08)),(['fs416963'],B(tr('fs416963',.68,1.15,90),.003,.12))],pico=-6,ganho=-8)
um('porta-macaneta-moderna','Maçaneta de aba, trinco macio','carro',[(['fs558146'],B(tr('fs558146',a,a+.34,60),.003,.1)) for a in (.08,1.12,2.22)]+[(['fs329624'],B(tr('fs329624',.38,.72,60),.003,.1))],pico=-6,ganho=-9)
um('porta-range','Dobradiça de carro velho','carro',[(['fs361823'],B(tr('fs361823',.57,1.0,120),.01,.12)),(['1524'],B(tr('1524',.47,.80,120),.01,.1)),(['1159'],B(tr('1159',.9,1.9,250,9000),.04,.25)),(['1160'],B(tr('1160',.6,1.7,250,9000),.04,.25)),(['fs322353'],B(tr('fs322353',40.26,41.5,250,9000),.03,.3))],pico=-7,ganho=-14,nota='as três últimas são porta de casa')
um('porta-borracha','Borracha da porta descola','carro',[(['fs805167'],B(lp(tr('fs805167',.45,.85,60),2600),.02,.12)),(['fs536187'],B(lp(tr('fs536187',.9,1.25,120),3000),.02,.12)),(['fs630005'],B(tr('fs630005',.05,.36,90,3500),.01,.1))],pico=-8,ganho=-17,nota='couro e porta reais; a borracha sozinha ninguém gravou em CC0')
um('porta-bate-antiga','Porta de lata que bate','carro',[(['fs361823'],B(at('fs361823',1.75,1.95,.45,.004,lo=45),.001,.2)),(['fs387982'],B(at('fs387982',2.95,3.3,.6,.01,lo=45),.002,.25)),(['1524'],B(tr('1524',2.40,3.0-.15,40),.002,.2)),(['fs416963'],B(at('fs416963',2.75,2.95,.4,.004,lo=45),.001,.2)),(['fs483191'],B(tr('fs483191',1.0,1.6,45),.004,.25)),(['1276'],B(at('1276',2.9,3.1,.32,.003,lo=45),.001,.15)),(['1276'],B(at('1276',10.5,10.7,.32,.003,lo=45),.001,.15))],pico=-2,ganho=-4)
um('porta-bate-moderna','Porta pesada, vedada','carro',[(['fs213563'],B(at('fs213563',.25,.45,.42,.004,lo=30),.001,.2)),(['fs840870'],B(tr('fs840870',7.67,8.05,30),.002,.18)),(['fs840870'],B(tr('fs840870',15.52,15.95,30),.002,.2)),(['fs819669'],B(tr('fs819669',2.87,3.3,30),.002,.2)),(['fs558146'],B(tr('fs558146',3.76,4.1,35),.002,.15)),(['971'],B(tr('971',4.37,4.75,30),.002,.18))],pico=-2,ganho=-5)
um('porta-bate-dentro','Porta batendo, ouvida do banco','carro',[(['fs819669'],B(lp(tr('fs819669',13.97,14.5,28),2400,1),.002,.25)),(['fs840870'],B(lp(tr('fs840870',18.05,18.5,28),2400,1),.002,.2)),(['655'],B(tr('655',6.92,7.3,35),.002,.18)),(['655'],B(tr('655',17.05,17.42,35),.002,.18))],pico=-3,ganho=-5)
# ---------- mão no aro. As batidinhas são de mão num volante de verdade (fs34331)
def tapas(n,forte):
    x=hp(src('fs34331'),45);h=480;e=20*np.log10(np.sqrt((x[:len(x)//h*h].reshape(-1,h)**2).mean(1))+1e-9);L=[i for i in range(12,len(e)-30) if e[i]==e[i-10:i+11].max() and e[i]-e[i-6:i-2].mean()>9];L.sort(key=lambda i:-e[i]);L=L[:n] if forte else L[len(L)//3:len(L)//3+n];return [x[int((i/100-.03)*SR):int((i/100+.19)*SR)] for i in L]
um('mao-pega','Mão encosta e fecha no aro','carro',[(['fs34331'],B(x,.004,.09)) for x in tapas(5,False)],pico=-8,ganho=-17)
um('mao-aro','Mão escorrega no aro','carro',[(['fs382658'],B(tr('fs382658',.42,1.1,160,9000),.05,.2)),(['163'],B(tr('163',1.,1.7,160,8000),.06,.25)),(['163'],B(tr('163',3.2,3.8,160,8000),.06,.25)),(['fs536187'],B(tr('fs536187',7.6,8.3,160,9000),.05,.2))],pico=-8,ganho=-19,nota='mão na mão, borracha e couro; mão no aro ninguém gravou em CC0')
um('mao-aperta','Couro cede na mão com força','carro',[(['fs536187'],B(tr('fs536187',a,b,160,8000),.04,.18)) for a,b in ((.3,.9),(1.5,2.1),(6.1,6.8),(2.6,3.3))],pico=-9,ganho=-22)
P=lambda a:at('fs151470',a-.05,a+.1,.13,lo=70)
um('mao-painel','Tapa no painel','carro',[(['fs151470','fs771247'],junta((0,-1,B(P(p),FA,.06)),(0,-7,B(lp(at('fs771247',t-.05,t+.1,.12),4200),FA,.06)))) for p,t in ((4.39,7.48),(6.25,15.64),(10.13,9.59),(12.17,12.65))],pico=-4,ganho=-8,nota='tapa na mão e plástico oco, juntos')
um('testa-volante','Testa no aro','carro',[(['fs34331','fs151470','fs275160'],junta((0,-3,B(lp(x,1800),.002,.08)),(0,-6,B(lp(P(p),900),FA,.06)),(0,-8,B(lp(hp(src('fs275160')[int(.03*SR):int(.2*SR)],55),220),.004,.1)))) for x,p in zip(tapas(3,True),(4.39,6.25,14.41))],pico=-3,ganho=-7,nota='mão num volante real, plástico oco e baque surdo')
um('roupa-agarra','Mão agarra a roupa e puxa','luta',[(['1104'],B(tr('1104',a,b,150,13000),.01,.15)) for a,b in ((.25,.9),(1.4,2.0),(4.5,5.0))]+[(['13'],B(tr('13',.1,.62,120,13000),.01,.15)),(['13'],B(tr('13',2.2,2.7,120,13000),.01,.15))],pico=-6,ganho=-12)
# ---------- cinto
um('cinto-puxa','Cinto saindo da bobina','carro',[(['fs170743'],B(tr('fs170743',1.6,3.2,250,9000),.05,.2)),(['fs170743'],B(tr('fs170743',.2,1.6,250,9000),.05,.2))],pico=-8,ganho=-16)
um('cinto-fivela','Fivela entra e trava','carro',[(['fs50900'],B(tr('fs50900',.22,.32,200),.0006,.04)),(['fs429948'],B(tr('fs429948',.99,1.18,200),.001,.06)),(['fs383348'],B(tr('fs383348',14.36,14.50,200),.001,.05)),(['fs383348'],B(tr('fs383348',10.55,10.75,200),.001,.06))],pico=-5,ganho=-14)
um('cinto-solta','Botão do cinto e a lingueta que sai','carro',[(['fs383348'],B(tr('fs383348',2.45,2.95,200),.002,.12)),(['fs383348'],B(tr('fs383348',6.18,6.60,200),.002,.12))],pico=-6,ganho=-15)
um('cinto-recolhe','Cinto volta para a bobina','carro',[(['fs170743'],B(tr('fs170743',16.2,18.0,250,9000),.04,.2)),(['fs170743'],B(tr('fs170743',6.2,8.0,250,9000),.04,.2))],pico=-8,ganho=-17)
# ---------- guarda-chuva
um('guarda-chuva-abre','Guarda-chuva abre','passo',[(['fs369322'],B(tr('fs369322',3.14,3.85,90),.004,.2)),(['fs369322'],B(tr('fs369322',7.9,8.5,90),.004,.2)),(['fs871028'],B(tr('fs871028',1.3,1.85,90),.004,.2)),(['fs148918'],B(tr('fs148918',.65,1.14,90),.004,.12))],pico=-5,ganho=-10)
um('guarda-chuva-fecha','Guarda-chuva fecha','passo',[(['fs871028'],B(tr('fs871028',2.6,3.35,90),.01,.2)),(['fs871028'],B(tr('fs871028',3.88,4.72,90),.01,.2)),(['fs369322'],B(tr('fs369322',4.7,5.5,90),.01,.2))],pico=-6,ganho=-12)
# ---------- os piores
def furo(k,a,r,kt,g):  # borracha esticada que rasga de uma vez: balão real, mais lento porque o pneu é maior; a cauda é de um estouro real ao ar livre
    p=B(sat(lp(vel(at(k,a-.03,a+.2,.16,.0005,lo=60),r),9000),6),.0003,.1);x=src(kt)[:int(2*SR)];return junta((0,0,p),(0,g,B(lp(x,3500),.0003,.6)),(0,-10,B(lp(p,170),.001,.05)),(.02,-19,B(tr('fs457443',1,2.2,900,9000)*np.exp(-np.arange(int(1.2*SR))/SR*3.5),.02,.3)))
um('pneu-estoura','Pneu estoura','pneu',[(['551','1139','fs457443'],furo('551',.71,.42,'1139',-3)),(['551','1140','fs457443'],furo('551',.01,.40,'1140',-3)),(['fs76801','1139','fs457443'],furo('fs76801',1.38,.45,'1139',-4))],pico=-1,nota='balão de verdade, tocado mais lento, com cauda de rojão; pneu de carro ninguém gravou em CC0')
def rms_(x):return np.sqrt((x**2).mean())
PE=src('fs151624')[:int(.6*SR)];LT=at('1266',0,3,.4)
def trava(k,ini,para,fim,a,seco,g=-9):  # motor de verdade desligando; a biela bate cada vez mais devagar e dá a pancada no instante em que ele para
    x=hp(src(k)[int(ini*SR):int(fim*SR)],35);d=para-ini;b=tr('fs535073',a,a+d+1,70,8000);b=cai(b,1.,.45,d);return junta((0,-1,B(x,.02,.3)),(0,g,B(b,.03,.03)),(d,-4,B(lp(seco,3200),.0005,.25)))
um('motor-trava','Motor funde e trava','carro',[(['fs500193','fs535073','fs151624'],trava('fs500193',14.9,16.45,17.3,4.,PE)),(['fs405322','fs535073','fs151624'],trava('fs405322',9.3,10.9,11.9,17.,PE)),(['fs500193','fs535073','1266'],trava('fs500193',14.5,16.5,17.3,9.,LT))],pico=-2,nota='motores reais desligando, com biela batendo e uma pancada por cima; não é um motor fundindo')
um('escape-estouro','Estouro no escapamento','carro',[(['551','1140'],junta((0,0,B(sat(lp(vel(at('551',a-.03,a+.2,.14,.0005,lo=60),r),6000),6),.0003,.1)),(.003,-5,B(lp(src('1140')[:int(1.2*SR)],2600),.0003,.6)))) for a,r in ((.71,.62),(.01,.55),(1.46,.6))],pico=-2,nota='balão mais lento e rojão; estouro de escape ninguém gravou em CC0')
um('baque-tampa','Roda na tampa de ferro','pneu',[(['fs62532','fs151624'],junta((0,0,B(tr('fs62532',a,a+.4,40,7000),.002,.12)),(.01,g,B(lp(PE[:int(.3*SR)],1500),.001,.15)),(d,g-3,B(lp(PE[:int(.3*SR)],900),.001,.15)))) for a,g,d in ((10.92,-3,.12),(10.92,-1,.09),(14.89,0,.14))],pico=-3,nota='pneu num buraco de verdade, com chapa; tampa de bueiro não existe em CC0')
