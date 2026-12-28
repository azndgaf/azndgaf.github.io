# lote de pedestres para o jogo: python3 lote.py [nome ...]; grava em ../../pessoas/<nome>
import sys,json,subprocess,random,os
from f import *
A=os.path.dirname(os.path.abspath(__file__));b=os.path.join(A,'../../pessoas/')
def idn(s,a=.62): r=random.Random(s); return [round(r.gauss(0,a),3) for _ in range(32)]
def P(s,nome,passo='reto',grupo='casual',**k): return nome,{**ficha(semente=s,id=idn(s),**k),'passo':passo,'grupo':grupo,'sob':nome}
R=lambda *l:[dict(zip(('p','cor'),x)) if len(x)==2 else dict(p=x[0],cor=x[1],**x[2]) for x in l]
a_='as'
L=[
P(1,'marina',sexo=1,idade=35,altura=1.63,cabelo=dict(corte='ondulado',cor=2,comp=.35,onda=.5,risca=.3),roupa=R(('jeans','#33475f'),('camiseta','#d9d4c8',dict(estampa='viaduto',corEstampa='#31405a')),('tenis','#e6e2d8'))),
P(6,'nelson',grupo='idoso',sexo=0,idade=63,altura=1.69,af=.3,eu=.5,**{a_:.2},peso=.32,pele=dict(tom=.48,sol=.5),cabelo=dict(corte='social',cor=1,comp=.3,calvicie=.8),barba=dict(tipo='bigode',comp=.3),roupa=R(('jeans','#2c3a50'),('camisa_curta','#8d9a86'),('sapato','#3a2a1e'))),
P(2,'davi',sexo=0,idade=28,altura=1.78,af=.9,eu=.06,**{a_:.04},pele=dict(tom=.88),musc=.35,cabelo=dict(corte='crespo_curto',cor=0,comp=.6),barba=dict(tipo='cavanhaque',comp=.12),roupa=R(('jeans','#1f2a3a'),('polo','#7a2622'),('tenis','#1d1f22'))),
P(3,'lourdes',grupo='idoso',sexo=1,idade=71,altura=1.55,af=.1,eu=.8,peso=.25,pele=dict(tom=.24,verm=.7),cabelo=dict(corte='chanel',cor=2,comp=.0,lados=.0),roupa=R(('calca_social','#3a3d45'),('camisa','#d9c7cf'),('sapatilha','#2a2320'))),
P(4,'sergio',grupo='social',sexo=0,idade=46,altura=1.70,af=.05,eu=.12,**{a_:.83},peso=.15,pele=dict(tom=.34),cabelo=dict(corte='social',cor=0,comp=.5),roupa=R(('calca_social','#24262c'),('camisa','#c9d4e0'),('sapato','#2a1a12'))),
P(5,'taina',sexo=1,idade=24,altura=1.68,af=.85,eu=.1,**{a_:.05},pele=dict(tom=.78),cabelo=dict(corte='black',cor=0,comp=.55,lados=.55),roupa=R(('calca_larga','#6b5a44'),('baby_look','#c99a2e'),('tenis_cano','#d8d2c4'))),
P(8,'caio',sexo=0,idade=21,altura=1.82,af=.55,eu=.35,**{a_:.1},peso=-.6,pele=dict(tom=.63),cabelo=dict(corte='degrade',cor=0,comp=.7),roupa=R(('bermuda','#3c4048'),('camiseta_larga','#17181b',dict(estampa='banda')),('tenis','#e9e6dd'))),
P(9,'rosana',sexo=1,idade=52,altura=1.60,af=.6,eu=.3,**{a_:.1},peso=.8,pele=dict(tom=.70),cabelo=dict(corte='cacheado',cor=1,comp=.2,lados=.2),roupa=R(('jeans','#2b3340'),('camiseta','#b9523c'),('tenis','#2a2a2c'))),
P(12,'osvaldo',grupo='idoso',sexo=0,idade=78,altura=1.67,af=.35,eu=.55,**{a_:.1},peso=-.35,pele=dict(tom=.55,sol=.4),cabelo=dict(corte='social',cor=1,comp=.1,calvicie=.45),barba=dict(tipo='rala',dens=.5),roupa=R(('calca_social','#5a5348'),('camisa','#c6cfd2'),('sapato','#241a14'))),
P(21,'ivone',grupo='idoso',sexo=1,idade=66,altura=1.58,af=.88,eu=.08,**{a_:.04},peso=.5,pele=dict(tom=.90),cabelo=dict(corte='crespo_curto',cor=0,comp=.8),roupa=R(('calca_social','#4a3d5c'),('camiseta','#e2d3b4'),('sapatilha','#2b1f1a'))),
P(22,'tomiko',grupo='idoso',sexo=1,idade=74,altura=1.50,af=.04,eu=.08,**{a_:.88},peso=-.2,pele=dict(tom=.28),cabelo=dict(corte='chanel',cor=0,comp=.0,lados=.0),roupa=R(('calca_social','#2f3a3a'),('polo','#9fb3a8'),('tenis','#d8d2c4'))),
P(23,'ademar',grupo='idoso',sexo=0,idade=69,altura=1.72,af=.8,eu=.15,**{a_:.05},peso=.3,pele=dict(tom=.84),cabelo=dict(corte='maquina',cor=0,comp=.4,calvicie=.6),barba=dict(tipo='bigode',comp=.2),roupa=R(('jeans','#33475f'),('camisa_curta','#c9b48a'),('sapato','#2a1a12'))),
P(24,'neide',grupo='idoso',sexo=1,idade=59,altura=1.61,af=.45,eu=.4,**{a_:.15},peso=.6,pele=dict(tom=.58),cabelo=dict(corte='rabo',cor=1,comp=.2),roupa=R(('jeans','#26303d'),('camiseta','#3f6b62'),('tenis','#6b6660')))]
if __name__=='__main__':
    q=[dict(S=S,exporta=n,pasta=b+n,niveis=[0,1,2,3] if n in('marina','nelson') else [1,2,3],tam=1024 if n in('marina','nelson') else 512) for n,S in L if len(sys.argv)<2 or n in sys.argv[1:]]
    json.dump(q,open('/tmp/lote.json','w'));r=subprocess.run(['node',A+'/foto.mjs','/tmp/lote.json'],capture_output=True,text=True);print(r.stdout,r.stderr[-1500:]);json.dump([n for n,_ in L],open(b+'lista.json','w'))
