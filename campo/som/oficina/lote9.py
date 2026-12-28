# Lote 9: pneu cantando, travado e arrastando, de derrapagens reais, costuradas sem achatar nível nem timbre
from lote5 import src
from motores import *
def pega9(k,L,lo=120):x=hp(src(k),lo,2);return [x[int(a*SR):int(b*SR)] for a,b in L]
def costura(id,nome,Y,ks,dur,seed=1,ganho=0,trat=None,ov=.045,**ex):
    r=random.Random(seed);Y=[y/np.sqrt((y**2).mean()) for y in Y];out=None;n=int(ov*SR);ult=None
    while out is None or len(out)<(dur+.4)*SR:
        i=r.choice([j for j in range(len(Y)) if j!=ult or len(Y)==1]);ult=i;y=Y[i];L=len(y);t=int(min(L,r.uniform(.38,.95)*SR));s=r.randrange(0,max(1,L-t));g=y[s:s+t]
        if out is None:out=g;continue
        c=S.correlate(g[:n*2],out[-n:],'valid',method='fft');j=int(c.argmax());g=g[j:];u=np.linspace(0,1,n);out=np.concatenate([out[:-n],out[-n:]*np.cos(u*np.pi/2)+g[:n]*np.sin(u*np.pi/2),g[n:]])
    if trat is not None:out=trat(out)
    z,q=laco(out,dur,.06);r=grava(id,z,'pneu',[('FS:' if k.startswith('fs') else 'BSB:')+k.replace('fs','') for k in ks],nome,loop=True,nivel=-18,evento=id,ganho=ganho,**ex);print(id,r['dur'],r['emenda'],r['med']['cen'])
seco={'2368':[(.08,1.6)],'2369':[(.1,1.7)],'2370':[(.1,1.6)],'2371':[(4.5,6.1)],'fs76804':[(7.55,9.2)],'fs76806':[(7.25,8.8)]}
costura('pneu-travada','Roda travada no seco',sum([pega9(k,L) for k,L in seco.items()],[]),list(seco),5,seed=5)
leve={'2371':[(1.9,2.65),(2.92,3.5)],'fs71741':[(5.15,5.7),(6.75,7.3)],'fs71738':[(6.05,6.7)]}
costura('pneu-chiado','Chiado leve, pneu no limite',sum([pega9(k,L,500) for k,L in leve.items()],[]),list(leve),4,seed=2,ganho=-6)
gr={'fs438638':[(2.7,5.3),(7.,10.5),(16,18.3)],'fs271337':[(.35,1.25)]}
costura('pneu-arrasto','Arrasto grave, pneu solto',sum([pega9(k,L) for k,L in gr.items()],[]),list(gr),5,seed=3)
# ABS: a mesma derrapagem real, com a força do freio pulsando 11 vezes por segundo, sem calar entre os pulsos
def pulsa(y,f=11.,fundo=.38,seed=4):
    r=np.random.default_rng(seed);n=len(y);v=np.interp(np.arange(n)/SR,np.arange(0,n/SR+1,.25),f+r.normal(0,.7,int(n/SR/.25)+5)[:len(np.arange(0,n/SR+1,.25))]);p=np.cumsum(v)/SR%1;return y*(fundo+(1-fundo)*np.clip(1.25*np.sin(np.pi*p)**1.2,0,1))
S9=sum([pega9(k,L) for k,L in seco.items()],[])+pega9('fs71737',[(4.1,4.7),(5.88,6.25)])+pega9('fs71738',[(6.05,6.6),(6.92,7.25)])
costura('pneu-abs-seco','Freada com ABS no seco',S9,list(seco)+['fs71737','fs71738'],4,seed=8,trat=pulsa,nota='pulso do ABS montado sobre derrapagem real')
costura('pneu-abs-molhado','Freada com ABS no molhado',S9[-3:]+pega9('fs76806',[(7.25,8.8)])+pega9('fs174820',[(24.3,25.5)]),['fs76806','fs71737','fs71738','fs174820'],4,seed=9,trat=lambda x:pulsa(prat(x,2600,3,True),fundo=.5),ganho=-3,nota='pulso do ABS montado sobre derrapagem real')
x=src('fs685230');E=[np.sqrt((hp(x[int(t*SR):int((t+3)*SR)],200)**2).mean()) for t in range(0,55,3)];b=sorted(range(len(E)),key=lambda i:-E[i])[:5];print('brita',[(i*3,round(db(E[i]))) for i in b])
Y=[hp(x[int(i*3*SR):int((i*3+3)*SR)],60,2) for i in sorted(b)];y,_=tece(uniforme(Y,8),9,.01,seed=2,ov=.3);z,q=laco(y,8,.4,casa=False);grava('pneu-areia',z,'pneu',['FS:685230'],'Rodando em terra e brita',loop=True,nivel=-20,evento='pneu-areia',ganho=-4,kb=112)
x=src('fs648786');Y=[hp(x[int(a*SR):int(b*SR)],90,2) for a,b in[(2,4),(38.8,42.6),(77.6,81.6)]];y,_=tece(uniforme(Y,10),9,.01,seed=5,ov=.3);z,q=laco(prat(y,3000,3,True),8,.4,casa=False);grava('pneu-agua',z,'pneu',['FS:648786'],'Pneu cortando água funda',loop=True,nivel=-20,evento='pneu-agua',ganho=-3,kb=112)
x=src('fs591079');E=[np.sqrt((x[int(t*SR):int((t+3)*SR)]**2).mean()) for t in range(0,55,3)];print('rolando',[round(db(e)) for e in E])
z,q=laco(hp(x[int(20*SR):int(33*SR)],45,2),12,.5,casa=False);grava('pneu-pedra',z,'pneu',['FS:591079'],'Rodando em piso ruim, com pancadas',loop=True,nivel=-20,evento='pneu-pedra',kb=112,nota='gravado dentro de um Suzuki Alto')
