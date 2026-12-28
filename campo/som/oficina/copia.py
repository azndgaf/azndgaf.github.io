# onde só há gravação boa com carga: o laço de alívio é o mesmo som com menos agudo. Fica escrito na ficha
from oficina import *
from rua_mede import abre
def copia(de,para,giro):
    r=json.load(open(REG+de+'.json'));x=abre(RAIZ+'/'+r['arquivo'])[:,0][int(r['ini']*SR):int(r['fim']*SR)];y=np.concatenate([x,x,x]);y=prat(y,1600,-5,True)[len(x):2*len(x)];m=r['motor']
    grava(para,y,'motor',r['fontes'],r['nome'].replace('pé embaixo','aliviando'),loop=True,nivel=-20,motor=m,carga='alivio',giro=giro,evento=para,segundos_reais=r['segundos_reais'],kb=96,nota='mesma gravação do pé embaixo, com menos agudo')
def tira(n):
    if os.path.exists(REG+n+'.json'):r=json.load(open(REG+n+'.json'));os.remove(RAIZ+'/'+r['arquivo']);os.remove(REG+n+'.json')
tira('motor-moto160-alivio-4000');tira('motor-gasto-alivio-1300');copia('motor-moto160-pe-4200','motor-moto160-alivio-4200',4200);copia('motor-gasto-pe-1200','motor-gasto-alivio-1200',1200)
# elétrico: BMW i3 andando. O carro quase não tem motor audível; o que se ouve é pneu, vento e um assobio leve
import glob
x=abre(F+'fs405285.ogg')[:,0]
E=[round(db(np.sqrt((hp(x[int(t*SR):int((t+5)*SR)],60)**2).mean()))) for t in range(0,280,10)];print(E)
for g,t in((1500,203),(3000,18),(6000,138)):
    z,q=laco(hp(x[int(t*SR):int((t+11)*SR)],55,2),10,.5,casa=False)
    for c in('pe','alivio'):
        n=f'motor-eletrico-{c}-{g}';tira(n);grava(n,z if c=='pe' else prat(z,1500,-4,True),'motor',['FS:405285'],f'Elétrico, {g} rpm',loop=True,nivel=-22,motor='eletrico',carga=c,giro=g,evento=n,kb=96,segundos_reais=10,nota='BMW i3 andando, gravado por dentro')
