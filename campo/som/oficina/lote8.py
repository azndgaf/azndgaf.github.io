# Lote 8: passos que faltavam, buzinas e porta de enrolar, com gravações novas
from passos import *
for e in('passo-grama','passo-lama','passo-poca','passo-madeira'):apaga(e)
anda('passo-grama','Passo na grama',['fs206030','fs94341'],14,dur=.6,tipico=.7)
anda('passo-lama','Passo na lama',['fs231317','495'],12,dur=.65,tipico=.8)
anda('passo-poca','Passo na poça',['690','fs531571'],14,dur=.6,tipico=.75)
anda('passo-madeira','Passo em piso de madeira',['fs331446'],14,dur=.6,tipico=.85)
def limpa_ev(ev):
    for f in glob.glob(REG+ev+'*.json'):
        r=json.load(open(f))
        if r['evento']==ev:os.remove(RAIZ+'/'+r['arquivo']);os.remove(f)
def bz(ev,nome,k,L,lo=180,pico=-2.,g=0):
    limpa_ev(ev);x=src(k)
    for i,(a,b) in enumerate(L,1):
        y=borda(hp(x[int(a*SR):int(b*SR)],lo,2),.004,.06);r=grava(ev if len(L)==1 else f'{ev}-{i}',y,'buzina',['FS:'+k[2:]],nome,evento=ev,pico=pico,ganho=g);print(r['id'],r['dur'])
bz('buzina-popular','Buzina, carro popular','fs434878',[(0,.8),(.215,.8)])
bz('buzina-sedan','Buzina, sedã','fs349922',[(1.455,1.68),(1.735,1.99),(2.52,3.05)])
bz('buzina-antiga','Buzina, carro velho','fs571317',[(0.02,1.55)])
def sg(ev,nome,k,a,b,lo=180):
    limpa_ev(ev);x=hp(src(k),lo,2)[int(a*SR):int(b*SR)];y,q=laco(x,None,.08);r=grava(ev,y,'buzina',['FS:'+k[2:]],nome,loop=True,nivel=-16,evento=ev);print(ev,r['dur'],round(q,2),r['emenda'])
sg('buzina-sedan-segura','Buzina segurada, sedã','fs349922',2.56,2.93)
sg('buzina-popular-segura','Buzina segurada, carro popular','fs182474',1.68,2.52)
sg('buzina-antiga-segura','Buzina segurada, carro velho','fs684521',2.95,5.3,300)
limpa_ev('portao');x=src('fs403715')
for i,(a,b) in enumerate([(5.2,8.3),(13.05,15.8)],1):grava(f'portao-{i}',borda(hp(x[int(a*SR):int(b*SR)],50,2),.02,.4),'veiculo',['FS:403715'],'Porta de enrolar',evento='portao',pico=-2.)
