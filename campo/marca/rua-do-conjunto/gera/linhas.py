# tubo de LED da tabacaria: linha de centro da letra, em mm (x à direita, y para cima, meio da placa)
import sys,json
sys.path[:0]=['../../ferramentas']
from oficina import *
g=T('Nuvem Baixa','nunito-300',300,150,40);L_=[[list(p) for p in l.coords] for l in neon(g).geoms]
b=g.bounds;import math
x0=b[0]-520;nu=[(x0-250,-110)]
for cx,cy,r,a0,a1 in((x0-190,0,125,250,95),(x0-35,95,165,165,35),(x0+150,5,130,75,-70)): nu+=[(cx+r*math.cos(math.radians(a0+(a1-a0)*i/18)),cy+r*math.sin(math.radians(a0+(a1-a0)*i/18))) for i in range(19)]
nu=nu[1:]+[nu[1]]
json.dump(dict(letra=L_,nuvem=[[list(p) for p in nu]],caixa=list(b)),open('../tubos_tabacaria.json','w'));print(b,len(L_),[round(l[0][0]) for l in L_])
