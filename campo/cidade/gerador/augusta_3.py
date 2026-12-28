"""Terceira quadra da Augusta, da Antônio Carlos à Matias Aires, já emendada no arquivo que a Obra usa hoje (obra/dados/augusta.json). Grava ../dados/augusta-1-2-3.json (obra-1).
Uso: python3 augusta_3.py && node augusta_3.mjs"""
import json, math, numpy as np
from shapely.geometry import Polygon
from relevo import ajusta, bs
A = json.load(open('../../obra/dados/augusta.json')); B = json.load(open('../dados/quadra3.json')); a, b = A['ruas'][0], B['ruas'][0]; assert math.dist(a['eixo'][-1], b['eixo'][0]) < .02
FIM = 407
for k in ('eixo', 'meia', 'calcada'): a[k] = a[k]+b[k][1:]
def T(tipo, larg, ramo=None, nome=None, atlas=None, **o): return {k: v for k, v in dict(tipo=tipo, larg=larg, ramo=ramo, nome=nome, atlas=atlas, **o).items() if v is not None}
# nome: marca nossa que já tem ficha no Marca (letreiros.json ou marcas.json). ramo: o mais perto que o gerador conhece; ramo_real: o de verdade
TER = {
 'p1428': [T('loja', 4.6, 'papelaria', 'Lavanderia Varal', ramo_real='lavanderia', marca='lavanderia-varal'), T('portaria', 2.4), T('garagem', 3.4)],
 'p1414': [T('portaria', 1.3), T('loja', 4.3, 'farmacia', 'Farmácia Dona Cotinha', marca='farmacia-dona-cotinha')],
 'p1406': [T('portaria', 2.4), T('garagem', 3.4)],
 'p1388': [T('portaria', 1.3), T('loja', 5.6, 'cafe', 'Sorvetes Itaúna', ramo_real='sorveteria', marca='sorvetes-itauna', aberta=True)],
 'p1372': [T('loja', 4.4, 'cafe', 'Café Compasso', marca='cafe-compasso'), T('portaria', 1.3), T('loja', 4.4, 'salao', 'Salão Dona Iracy', marca='salao-dona-iracy'), T('loja', 3.6, 'banco', 'IOWNU', atlas='IOWNU')],
 'p1360': [T('loja', 6.4, 'restaurante', 'Grão de Sal', marca='grao-de-sal'), T('portaria', 1.3), T('sala', 4.4)],
 'p1346': [T('sala', 5.4), T('portaria', 2.6), T('garagem', 3.4), T('cobogo', 2.6)],
 'i1411': [T('loja', 4.2, 'tatuagem', 'Casa Nanquim', marca='casa-nanquim'), T('sala', 4.6), T('portaria', 1.6), T('loja', 3.8, 'roupa', 'Sapataria Cadarço', ramo_real='sapataria', marca='sapataria-cadarco'), T('cobogo', 2.4), T('garagem', 3.4)],
 'i1405': [T('portaria', 1.3), T('loja', 2.4, 'chaveiro', 'Chaveiro Volta e Meia', marca='chaveiro-volta-e-meia')],
 'i1403': [T('portaria', 1.3), T('loja', 3.4, 'papelaria', 'Viva-Voz', ramo_real='celular', marca='viva-voz')],
 'i1393': [T('portaria', 1.3), T('loja', 4.8, 'brecho', 'Cupim', ramo_real='móveis', marca='cupim')],
 'i1385': [T('portaria', 1.4), T('sala', 3.6)],
 'i1371': [T('loja', 8.2, 'lanchonete', 'Golden Ronalds', marca='golden-ronalds'), T('portaria', 1.6), T('loja', 5.4, 'instrumentos', 'Academia Segunda-Feira', ramo_real='academia', marca='academia-segunda-feira')],
 'i1365': [T('portaria', 1.3), T('loja', 3.2, 'papelaria', 'Taquara', ramo_real='celular', marca='taquara')],
 'i1351': [T('portaria', 2.4), T('sala', 3.4)],
 'i1343': [T('portaria', 1.3), T('loja', 6.4, 'mercado', 'Boxxo', marca='boxxo')]}
for l in B['lotes']:
    if l['id'] in TER: l['terreo'] = TER[l['id']]; l['comercio_no_terreo'] = any(t['tipo'] == 'loja' for t in l['terreo']); l['fonte'] = dict(l['fonte'], terreo='criação nossa: ramo e nome; o cadastro não diz a loja')
    tot = sum(t['larg'] for t in l.get('terreo', [])); assert tot <= math.dist(*l['frente'])-.5, (l['id'], tot, math.dist(*l['frente']))
ids = {l['id'] for l in B['lotes']}; assert not ids & {l['id'] for l in A['lotes']}
for l in B['lotes']:                                                                  # esquinas: vista de quem olha da rua
    if l['id'] in ('p1428', 'i1343'): l['esquina'] = 'esquerda'
    if l['id'] in ('p1346', 'i1411'): l['esquina'] = 'direita'
LOT = [Polygon(l['contorno']).buffer(0) for l in B['lotes']]; fun = []
for k, f in enumerate(A['fundos']+B['fundos']):
    P = Polygon(f['contorno']).buffer(0)
    if any(P.intersection(q).area > .3*P.area for q in LOT) or any(P.intersection(Polygon(g['contorno']).buffer(0)).area > .3*P.area for g in fun): continue
    fun.append(f)
mob = [m for m in A['mobilia'] if not (m['tipo'] == 'tapume' and m['z'] > 290)]
for m in B['mobilia']:
    if m['z'] > FIM-1: continue
    if any(math.hypot(q['x']-m['x'], q['z']-m['z']) < (3 if q['tipo'] == m['tipo'] else 1.3) for q in mob if q['tipo'] != 'tapume'): continue
    m = dict(m); m.setdefault('giro', -90 if m['x'] > 563 else 90); mob.append(m)
mob += [dict(tipo='tapume', x=x, z=FIM+1.6+(x-560)*.03, giro=180, larg=10) for x in range(521, 612, 10)]+[dict(tipo='tapume', x=522.5, z=391.9, giro=90, larg=16), dict(tipo='tapume', x=612.5, z=394.2, giro=-90, larg=16)]
R = A.pop('relevo'); x = np.arange(R['x0']+4, R['x0']+(R['nx']-4)*2, 3.); z = np.arange(R['z0']+4, 286, 3.); X, Z = (v.ravel() for v in np.meshgrid(x, z)); u, v = (X-R['x0'])/2, (Z-R['z0'])/2; iu, iv = u.astype(int), v.astype(int); bu, bv = bs(u-iu), bs(v-iv); mm = np.array(R['mm']).reshape(R['nz'], R['nx'])
Y = R['y0']+sum(bv[:, j]*bu[:, i]*mm[iv+j, iu+i] for j in range(4) for i in range(4))/1000            # o chão de hoje, para não mexer no que está pronto
D = dict(A, sobre='Rua Augusta, da Paulista à Rua Matias Aires: quadras 1, 2 e 3. As duas primeiras são as da Obra, sem mudança. Eixos do jogo: x rumo à Consolação, z rumo ao centro, y para cima, metros.', ruas=A['ruas']+[B['ruas'][1]], lotes=A['lotes']+B['lotes'], fundos=fun, mobilia=mob, vaos=B['vaos'], fim='z=%d' % FIM,
  quadra3=dict(medido='frente, contorno, altura, ladeira, largura da rua, árvore, poste, ponto e semáforo: GeoSampa', nosso='década, material, cor, térreo, loja', marcas='nome de cada loja já tem ficha em campo/marca; falta entrar no atlas da Obra. Enquanto isso o gerador põe um nome do mesmo ramo'))
A1 = '../dados/augusta-1-2-3.json'; json.dump({k: v for k, v in D.items() if k != 'relevo'}, open(A1, 'w'), ensure_ascii=False)
D['relevo'] = dict(ajusta(A1, mais=np.stack([X, Z, Y, np.full(len(X), 4000.)], 1).tolist()), nota=R['nota']+' Terceira quadra somada pelo Urbanista.'); json.dump(D, open(A1, 'w'), ensure_ascii=False, separators=(',', ':'))
print(len(B['lotes']), 'lotes novos', len(D['lotes']), 'no total', len(fun), 'fundos', len(mob), 'peças', D['relevo']['nx'], D['relevo']['nz'])
