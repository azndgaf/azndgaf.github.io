#!/usr/bin/env python3
"""Escreve dados/augusta-exemplo.json: a primeira quadra da Augusta (da Paulista à primeira transversal, sentido centro).
Frente, fundo e altura marcados "osm" saíram dos contornos do OpenStreetMap (ODbL). O resto está marcado "exemplo": é proposta minha até o Urbanista levantar."""
import json, os
import math
EIXO = [[571,70],[570.8,72],[570.2,78],[567.6,92],[568,99.5],[566.3,140],[565.2,178.5],[564.4,214]]
# relevo: média medida de 2,0% no sentido centro (relevo-paulista.json), com a saída plana em z = 70, onde encosta no chão que já existe
def y(z):
    d = max(0, z-72); return -(0.02*d*d/(2*26) if d < 26 else 0.02*(d-13))
def fr(a, b): return [[round(a[0],2),round(a[1],2)],[round(b[0],2),round(b[1],2)]]
L = []
def lote(i, lado, a, b, fundo, tipo, dec, and_, alt, uso, mat, cor, est, terreo, fonte, **k):
    L.append(dict(id=i, rua='augusta', lado=lado, frente=fr(a,b), fundo=fundo, tipo=tipo, decada=dec, andares=and_, altura_m=alt, uso=uso, material=mat, cor=cor, estado=est, terreo=terreo, fonte=fonte, **k))
loja = lambda w, ramo, **k: dict(tipo='loja', larg=w, ramo=ramo, **k)
porta = lambda w=1.8, **k: dict(tipo='portaria', larg=w, **k)
# frente: do ponto da esquerda para o da direita de quem olha da rua para o prédio
# ---- lado oeste (x menor): de frente para +x, a esquerda é o z maior
X = lambda z: 559.2+(z-58.4)*(557.8-559.2)/33.3 if z < 92 else 559.5+(z-92)*(557.0-559.5)/78
W = lambda a,b: ((X(b),b),(X(a),a))
o = 'osm'; e = 'exemplo'
lote('aug-o1','oeste',*W(66.8,91.6),33,'comercial',1985,6,21.6,'escritorio','granilite','#b9ad97',.35,[loja(6.2,'farmacia'),porta(3.4),loja(5.2,'cafe'),loja(5.4,'otica'),loja(4.6,'roupa')],{'medidas':o,'uso':e})
lote('aug-o2','oeste',*W(91.8,114.4),40,'vidro',2016,4,16,'escritorio','vidro','#6f8791',.05,[loja(7.5,'roupa'),porta(5),loja(10.1,'restaurante')],{'medidas':o,'uso':e})
lote('aug-o3','oeste',*W(114.6,122.8),40,'anos40',1944,5,18.5,'residencial','reboco','#cdbb94',.6,[loja(5.6,'boteco',aberta=True),porta(1.9)],{'medidas':'osm (altura exemplo)','uso':e})
lote('aug-o4','oeste',*W(122.9,132.0),11,'sobrado',1932,2,8.2,'comercio','reboco','#9c4a3c',.65,[loja(4.7,'tatuagem'),porta(1.2),loja(3.2,'brecho')],{'medidas':o,'uso':e})
lote('aug-o5','oeste',*W(132.1,140.2),36,'anos60',1962,4,14.2,'residencial','pastilha','#7fa6a0',.5,[loja(5.4,'livraria'),porta(2.1)],{'medidas':o,'uso':e})
lote('aug-o6','oeste',*W(140.3,154.8),36,'estacionamento',1970,1,4.2,'estacionamento','reboco','#d2cdbf',.7,[],{'medidas':o,'uso':e})
lote('aug-o7','oeste',*W(154.9,162.6),20,'sobrado',1928,2,7.6,'comercio','reboco','#d9c9a3',.45,[loja(5.6,'barbearia'),porta(1.3)],{'medidas':o,'uso':e})
lote('aug-o8','oeste',*W(162.7,170.0),18,'sobrado',1938,2,7.9,'bar','reboco','#3f5f57',.35,[loja(6.6,'boteco',aberta=True)],{'medidas':o,'uso':e}, esquina='esquerda')
# ---- lado leste: de frente para -x, a esquerda é o z menor
XL = lambda z: 581.4 if z < 84 else 576.0+(z-84)*(572.9-576.0)/86
E_ = lambda a,b: ((XL(a),a),(XL(b),b))
lote('aug-l1','leste',(581.4,71.9),(581.4,83.7),7,'sobrado',1950,2,8.4,'comercio','reboco','#e4dccb',.4,[loja(5.4,'cafe'),porta(1.3),loja(4.2,'papelaria')],{'medidas':o,'uso':e})
lote('aug-l2','leste',*E_(84.0,103.6),32,'galeria',1964,4,15.4,'galeria','pastilha','#c9c2ae',.45,[loja(5.4,'discos'),dict(tipo='galeria',larg=6.2),loja(6.6,'roupa')],{'medidas':'osm (altura exemplo)','uso':e})
lote('aug-l3','leste',*E_(103.8,114.0),30,'hotel',1948,7,24.5,'hotel','reboco','#b98d6a',.55,[porta(4.2,hotel=True),loja(5.2,'lanchonete',aberta=True)],{'medidas':'osm (divisão do lote e altura exemplo)','uso':e})
lote('aug-l4','leste',*E_(114.2,124.7),30,'atual',2019,17,55,'residencial','reboco','#dedad2',.08,[porta(3.6),loja(6.0,'mercado')],{'medidas':'osm (divisão do lote e altura exemplo)','uso':e})
lote('aug-l5','leste',*E_(125.0,136.0),28,'anos60',1958,8,27.2,'residencial','pastilha','#b7a07c',.5,[loja(4.0,'salao'),porta(2.3),loja(3.9,'bar',aberta=True)],{'medidas':o,'uso':e})
lote('aug-l6','leste',*E_(136.1,144.6),22,'sobrado',1935,3,10.5,'comercio','reboco','#5d6f86',.5,[loja(4.9,'instrumentos'),porta(1.4)],{'medidas':'osm (divisão do lote exemplo)','uso':e})
lote('aug-l7','leste',*E_(144.7,153.0),26,'sobrado',1930,2,9.0,'comercio','reboco','#c7a24e',.6,[porta(1.2),loja(5.6,'brecho',fechada=True)],{'medidas':'osm (divisão do lote exemplo)','uso':e})
lote('aug-l8','leste',*E_(153.1,161.4),26,'anos40',1941,3,10.5,'comercio','reboco','#a8a493',.7,[loja(3.4,'lanchonete',aberta=True),porta(1.3),loja(2.8,'chaveiro',fechada=True)],{'medidas':'osm (divisão do lote exemplo)','uso':e})
lote('aug-l9','leste',*E_(161.5,170.1),26,'sobrado',1936,3,10.5,'bar','tijolo','#8e4b38',.4,[loja(7.6,'bar',aberta=True)],{'medidas':'osm (divisão do lote exemplo)','uso':e}, esquina='direita')
D = dict(formato='obra-1', sobre='Primeira quadra da Rua Augusta, da Paulista à primeira transversal, sentido centro. Eixos do jogo: x rumo à Consolação, z rumo ao centro, y para cima, metros.',
 licenca='Contornos e alturas: © colaboradores do OpenStreetMap, ODbL 1.0', provisorio=True, emenda=dict(z=70, y=0, x=[561,581], nota='o chão da Paulista (ground.js) vai plano até z = 70; aqui começa a ladeira com inclinação zero'),
 ruas=[dict(id='augusta', nome='Rua Augusta', tipo='secundaria', piso='asfalto', faixas=3, mao='unica', sentido=1, eixo=[[a,b,round(y(b),3)] for a,b in EIXO],
   # por ponto do eixo: meia pista à esquerda (x menor) e à direita, e calçada de cada lado
   meia=[[7.5,7.5],[7.4,7.3],[7.0,6.4],[5.6,5.4],[5.6,5.4],[5.5,5.4],[5.5,5.4],[5.5,5.4]], calcada=[[2.5,2.5],[2.6,2.8],[3.2,5],[3.2,3.2],[3.2,3.2],[3.2,3.2],[3.2,3.2],[3.2,3.2]]),
  dict(id='transversal-1', nome='', nota='nome a confirmar pelo Urbanista', tipo='local', piso='asfalto', faixas=2, mao='unica', sentido=1, eixo=[[504,175.6,round(y(177),3)+.4],[565.2,178.5,round(y(178.5),3)],[628,180.6,round(y(178.5),3)-.9]], meia=[[4.5,4.5]]*3, calcada=[[2.8,2.8]]*3)],
 lotes=L, mobilia=[])
M = D['mobilia']
def m(t, x, z, **k): M.append(dict(tipo=t, x=round(x,2), z=round(z,2), **k))
def eixo(z):
    for (a,b),(c,d) in zip(EIXO, EIXO[1:]):
        if b <= z <= d: return a+(c-a)*(z-b)/(d-b)
def meia(z,s):
    ms=D['ruas'][0]['meia']
    for i in range(len(EIXO)-1):
        if EIXO[i][1] <= z <= EIXO[i+1][1]:
            t=(z-EIXO[i][1])/(EIXO[i+1][1]-EIXO[i][1]); return ms[i][s]+(ms[i+1][s]-ms[i][s])*t
G = lambda z,d=.45: eixo(z)-meia(z,0)-d      # junto da guia oeste
H = lambda z,d=.45: eixo(z)+meia(z,1)+d      # junto da guia leste
for z in (74,102,131,161): m('poste', G(z), z, giro=90, luz=True)
for z in (88,117,146,169): m('poste', H(z), z, giro=-90, luz=True)
for z,p in ((82,.5),(111,.9),(150,1)): m('arvore', G(z,.75), z, porte=p)
for z,p in ((79,1),(96,.8),(127,.55),(157,.9)): m('arvore', H(z,.85), z, porte=p)
m('banca', H(74.6,2.2), 76, giro=-90); m('ponto', G(120.5,1.0), 120.5, giro=90)
m('orelhao', H(108.5,.6), 108.5, giro=90); m('orelhao', G(137.5,.6), 137.5, giro=-90)
for z in (90,126,157.5): m('lixeira', G(z,.4), z, giro=90)
for z in (86,121,150): m('lixeira', H(z,.4), z, giro=-90)
m('semaforo', H(169.3,.5), 169.3, giro=90); m('semaforo_ped', G(169.6,.4), 169.6, giro=90)
m('placa_rua', H(171.5,1.2), 171.6, giro=0, nomes=['RUA AUGUSTA','']); m('placa_rua', G(171.5,1.2), 171.6, giro=0, nomes=['RUA AUGUSTA',''])
m('placa', G(95,.4), 95, giro=0, qual='proibido_estacionar'); m('placa', H(133,.4), 133, giro=0, qual='velocidade_40'); m('placa', G(145,.4), 145, giro=0, qual='carga')
m('caixa_eletrica', G(114,.5), 113, giro=90); m('hidrante', H(141,.5), 141, giro=0); m('fradinhos', G(143.0,.35), 143, n=0)
json.dump(D, open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','dados','augusta-exemplo.json'),'w'), ensure_ascii=False, indent=1)
print(len(L),'lotes',len(M),'peças')
