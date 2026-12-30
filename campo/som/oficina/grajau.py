#!/usr/bin/env python3
"""Trem por dentro e na plataforma, portoes, cancela e o conjunto a noite."""
import som_rua as sr,re
from som_rua import *
from dentro_lib import sala
sr.RUA=ir('fs816877',.004,2.2);CR['513']=('Automatic sliding gate, Joseph Sardin (BigSoundBank)','CC0','https://bigsoundbank.com/detail-0513.html');CR['1044']=('Ball kicked, Joseph Sardin (BigSoundBank)','CC0','https://bigsoundbank.com/detail-1044.html')
t='trem';n0='conjunto';p='portaria'
cama('trem/dentro-andando','fs188170',44,-10,0,0,t,35,14000,t=62,ate=160)
cama('trem/dentro-devagar','fs188170',26,-13,0,0,t,35,14000,t=262,ate=325)
cama('trem/dentro-parado','fs322886',12,-22,0,0,t,35,12000,t=19,ate=35,xf=1.5)
evento('trem/dentro-freando','fs188170',163,56,-9,0,0,t,35,14000,a=2,b=2.5,nota='toca por cima de dentro-andando, que some em 2 s')
evento('trem/dentro-partindo','fs188170',236,40,-10,0,0,t,35,14000,a=.5,b=4,nota='some em 4 s sobre dentro-andando')
evento('trem/plataforma-chega-1','fs250516',0,20,-4,8,140,t,35,15000,a=.6,b=1.5);evento('trem/plataforma-chega-2','fs496169',4,29,-5,8,140,t,35,15000,a=3,b=2.5)
cama('trem/plataforma-parado','fs56625',30,-12,3,30,t,40,14000,t=2,ate=42)
evento('trem/ar-do-freio','fs56625',43.2,7,-9,2,40,t,120,16000,a=.05,b=1)
evento('trem/porta-do-trem','fs250516',20.6,3,-8,1.5,20,t,60,16000,a=.02,b=.6)
evento('trem/plataforma-parte-1','fs250516',23,15,-6,8,140,t,35,14000,a=.8,b=4);evento('trem/plataforma-parte-2','fs496169',72,16.5,-6,8,140,t,35,14000,a=1.5,b=4)
evento('trem/freio-guincha','fs322886',1,16,-9,6,120,t,200,15000,a=1,b=2)
evento('portaria/portao-carro-abre','513',.05,12.7,-6,2,35,p,50,16000,a=.02,b=.3);evento('portaria/portao-carro-fecha','513',15,13.6,-6,2,35,p,50,16000,a=.02,b=.3)
for i,k in enumerate(('2355','2357')):evento(f'portaria/portao-pedestre-abre-{i+1}',k,0,min(5,len(le(k))/S),-9,1.5,18,p,60,16000,a=.01,b=.4)
for i,k in enumerate(('2358','2359','2360')):evento(f'portaria/portao-pedestre-bate-{i+1}',k,0,min(5,len(le(k))/S),-7,1.5,25,p,50,16000,a=.01,b=.4)
# cancela: motor eletrico de verdade (vidro de carro), mais lento, e a haste batendo no fim
for i,(k,c,v) in enumerate((('3511','2358',.62),('1502','2360',.6))):
    x=filt(le(k),70,7000);m=int(len(x)/v);j=np.arange(m)*v;y=np.stack([np.interp(j,np.arange(len(x)),x[:,q]) for q in(0,1)],1);e=np.abs(y).max(1);d=np.where(e>.08*e.max())[0];y=ponta(y[max(0,d[0]-500):d[-1]+500],.02,.15);b=filt(le(c,0,3),60,3500);o=np.abs(b).max(1);b=ponta(b[max(0,int(o.argmax())-200):][:int(1.*S)],.002,.5);z=np.zeros((len(y)+len(b),2));z[:len(y)]+=y/np.abs(y).max()*.5;a=len(y)-int(.12*S);z[a:a+len(b)]+=b/np.abs(b).max()*.6;grava(f'portaria/cancela-{i+1}',z,[k,c],-9,2,22,p,lc=False,nota='motor de vidro de carro mais lento e um portao: nao achei cancela gravada')
cama('conjunto/cama-noite','fs410431',50,-16,0,0,n0,60,12000,t=20,ate=150,nota='noite no interior do Brasil')
cama('conjunto/cama-fim-de-tarde','fs410430',34,-11,0,0,n0,50,14000,t=85,ate=170,nota='fim de tarde num morro do Rio')
evento('conjunto/rojao-longe-1','fs410431',1.5,11,-12,40,400,n0,35,9000,a=.02,b=4,nota='fogos a noite, gravado no Brasil')
for i,(k,a,d) in enumerate((('2352',0,9),('916',0,8),('288',0,12))):evento(f'conjunto/cachorro-{i+1}',k,a,min(d,len(le(k))/S),-17,8,110,n0,120,dist=dict(seco=.6,hi=3500),a=.02,b=.8)
x=le('1044');e=np.abs(x).max(1);q=e[:len(e)//2400*2400].reshape(-1,2400).max(1);c=0;i=0
while i<len(q) and c<5:
    if q[i]>.4*q.max():evento(f'conjunto/bola-campo-{c+1}','1044',max(0,i*.05-.05),1.6,-16,10,120,n0,50,dist=dict(seco=1.2,hi=2600),a=.005,b=.9);c+=1;i+=30
    else:i+=1
y=0
for k,a in(('480',6),('526',12)):v=filt(le(k,a,24),420,2300);v=np.pad(v,((0,int(24*S)-len(v)),(0,0)),'wrap')[:int(24*S)];y=y+v/np.sqrt((v**2).mean())
z=longe(np.tanh(y*.6).mean(1,keepdims=True).repeat(2,1),.7,1500)[int(.3*S):int(23.8*S)];grava('conjunto/radio-longe',norma(laco(z,21)),['480','526','fs816877'],-24,3,45,n0,nota='conversa sem palavra e sem musica em caixinha, com eco de predio')
try:
    e_=lambda k,a,d,i:evento(f'conjunto/panela-{i}',k,a,d,-19,4,50,n0,250,dist=dict(seco=.7,hi=4200),a=.01,b=.9,nota='janela da vizinha')
    x=le('fs206163');d=len(x)/S;[e_('fs206163',a,min(2.4,d-a),i+1) for i,a in enumerate((0,d/3,2*d/3))]
except StopIteration:print('panela ainda nao veio')
try:cama('conjunto/panela-de-pressao','fs415287',12,-24,2,25,n0,300,9000,xf=1)
except StopIteration:print('pressao ainda nao veio')
T={'dentro-andando':'Trem por dentro, andando','dentro-devagar':'Trem por dentro, devagar','dentro-parado':'Trem por dentro, parado','dentro-freando':'Trem por dentro, freando','dentro-partindo':'Trem por dentro, partindo','plataforma-chega':'Plataforma: trem chegando','plataforma-parado':'Plataforma: trem parado','ar-do-freio':'Plataforma: ar do freio','porta-do-trem':'Porta do trem','plataforma-parte':'Plataforma: trem partindo','freio-guincha':'Freio guinchando','portao-carro-abre':'Portão dos carros abrindo','portao-carro-fecha':'Portão dos carros fechando','portao-pedestre-abre':'Portão de pedestre abrindo','portao-pedestre-bate':'Portão de pedestre batendo','cancela':'Cancela (motor substituto)','cama-noite':'Conjunto: fundo da noite','cama-fim-de-tarde':'Conjunto: fundo do fim de tarde','rojao-longe':'Rojão longe','cachorro':'Cachorro no conjunto','bola-campo':'Bola no campo','radio-longe':'Rádio longe','panela':'Panela na vizinha','panela-de-pressao':'Panela de pressão'}
for s in J:s['estado']='esperando';s['titulo']=T[re.sub(r'-\d+$','',s['arquivo'].split('/')[-1][:-5])]
json.dump(J,open('/tmp/ab/grajau.json','w'),ensure_ascii=False)
