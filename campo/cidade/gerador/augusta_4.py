"""Quarta quadra da Augusta, da Matias Aires à Fernando de Albuquerque, já emendada no arquivo que a Obra usa hoje (obra/dados/augusta.json). Grava ../dados/augusta-1-a-4.json (obra-1).
Uso: python3 augusta_4.py && node augusta_4.mjs"""
import json, math, numpy as np
from shapely.geometry import Polygon
from relevo import ajusta, bs
A = json.load(open('../../obra/dados/augusta.json')); B = json.load(open('../dados/quadra4.json')); a, b = A['ruas'][0], B['ruas'][0]; assert math.dist(a['eixo'][-1], b['eixo'][0]) < .02
FIM = 519
for k in ('eixo', 'meia', 'calcada'): a[k] = a[k]+b[k][1:]
def T(tipo, larg, ramo=None, nome=None, atlas=None, **o): return {k: v for k, v in dict(tipo=tipo, larg=larg, ramo=ramo, nome=nome, atlas=atlas, **o).items() if v is not None}
# nome: marca nossa que já tem ficha no Marca (letreiros.json ou marcas.json). ramo: o mais perto que o gerador conhece; ramo_real: o de verdade
TER = {
 'p1298': [T('portaria', 2.2), T('sala', 2.2)],
 'p1290': [T('loja', 5.8, 'roupa', 'Várzea Preta', marca='varzea-preta'), T('portaria', 1.3)],
 'p1274': [T('loja', 5.2, 'restaurante', 'Barranco', marca='barranco', aberta=True), T('portaria', 1.3), T('sala', 3.8)],
 'p1272': [T('portaria', 4.2, hotel=True, atlas='HOTEL ATLÂNTIDA'), T('loja', 5.6, 'lanchonete', 'Duas Mãos', marca='duas-maos')],
 'p1260': [T('loja', 6.2, 'roupa', 'Brás 1140', marca='bras-1140')],
 'p1246': [T('portaria', 1.3), T('loja', 3.8, 'papelaria', 'Jabuca', ramo_real='celular', marca='jabuca')],
 'p1240': [T('portaria', 1.3), T('sala', 2.8)],
 'p1236': [T('portaria', 1.3), T('loja', 4.6, 'instrumentos', 'Ferro Velho', ramo_real='academia', marca='ferro-velho')],
 'i1305': [T('loja', 6.4, 'discos', 'Telinha', ramo_real='eletrodoméstico', marca='telinha'), T('portaria', 1.6), T('loja', 4.8, 'papelaria', 'Linha Cruzada', ramo_real='celular', marca='linha-cruzada'), T('sala', 4.4), T('garagem', 3.4)],
 'i1283': [T('portaria', 1.3), T('loja', 5.6, 'livraria', 'Verbo To Be', ramo_real='escola de inglês', marca='verbo-to-be')],
 'i1275': [T('portaria', 1.3), T('sala', 4.2)],
 'i1273': [T('portaria', 1.3), T('loja', 4.2, 'brecho', 'Casa Própria', ramo_real='móveis', marca='casa-propria')],
 'i1267': [T('portaria', 1.3), T('sala', 3.0)],
 'i1259': [T('portaria', 1.3), T('sala', 2.6)],
 'i1255': [T('portaria', 4.0, hotel=True, atlas='Hotel Palácio Novo'), T('sala', 3.4)],
 'i1239': [T('loja', 5.0, 'livraria', 'Vai Cair', ramo_real='cursinho', marca='vai-cair'), T('portaria', 1.4), T('garagem', 3.4)],
 'i1227': [T('loja', 4.8, 'discos', 'Ventania', ramo_real='eletrodoméstico', marca='ventania'), T('portaria', 1.3), T('sala', 3.0)],
 'i1221': [T('loja', 5.2, 'roupa', 'Casa Esteves', ramo_real='loja de departamento', marca='casa-esteves'), T('portaria', 1.4), T('sala', 2.4)]}
for l in B['lotes']:
    if l['id'] in TER: l['terreo'] = TER[l['id']]; l['comercio_no_terreo'] = any(t['tipo'] == 'loja' for t in l['terreo']); l['fonte'] = dict(l['fonte'], terreo='criação nossa: ramo e nome; o cadastro não diz a loja')
    tot = sum(t['larg'] for t in l.get('terreo', [])); assert tot <= math.dist(*l['frente'])-.5, (l['id'], tot, math.dist(*l['frente']))
PISO = dict(p1298='geometrico', p1290='desempenado', p1274='caquinho', p1272='mosaico', p1260='ladrilho', p1246='miracema', p1240='remendo', p1236='intertravado', i1305='granilite', i1291='desempenado', i1283='ladrilho', i1275='miracema', i1273='caquinho', i1267='remendo', i1259='geometrico', i1255='mosaico', i1239='concreto', i1227='desempenado', i1221='granito')      # vizinho nunca repete; escolha nossa por época
for l in B['lotes']: l['piso'] = PISO[l['id']]
ids = {l['id'] for l in B['lotes']}; assert not ids & {l['id'] for l in A['lotes']}
for l in B['lotes']:                                                                  # esquinas: vista de quem olha da rua
    if l['id'] in ('p1298', 'i1221'): l['esquina'] = 'esquerda'
    if l['id'] in ('p1236', 'i1305'): l['esquina'] = 'direita'
LOT = [Polygon(l['contorno']).buffer(0) for l in B['lotes']]; fun = []
for k, f in enumerate(A['fundos']+B['fundos']):
    P = Polygon(f['contorno']).buffer(0)
    if any(P.intersection(q).area > .3*P.area for q in LOT) or any(P.intersection(Polygon(g['contorno']).buffer(0)).area > .3*P.area for g in fun): continue
    fun.append(f)
mob = [m for m in A['mobilia'] if not (m['tipo'] == 'tapume' and m['z'] > 400)]
for m in B['mobilia']:
    if m['z'] > FIM-1: continue
    if any(math.hypot(q['x']-m['x'], q['z']-m['z']) < (3 if q['tipo'] == m['tipo'] else 1.3) for q in mob if q['tipo'] != 'tapume'): continue
    m = dict(m); m.setdefault('giro', -90 if m['x'] > 563 else 90); mob.append(m)
mob += [dict(tipo='tapume', x=x, z=FIM+1.6+(x-560)*.03, giro=180, larg=10) for x in range(537, 612, 10)]+[dict(tipo='tapume', x=611, z=501.9, giro=-90, larg=16)]
R = A.pop('relevo'); x = np.arange(R['x0']+4, R['x0']+(R['nx']-4)*2, 3.); z = np.arange(R['z0']+4, 398, 3.); X, Z = (v.ravel() for v in np.meshgrid(x, z)); u, v = (X-R['x0'])/2, (Z-R['z0'])/2; iu, iv = u.astype(int), v.astype(int); bu, bv = bs(u-iu), bs(v-iv); mm = np.array(R['mm']).reshape(R['nz'], R['nx'])
Y = R['y0']+sum(bv[:, j]*bu[:, i]*mm[iv+j, iu+i] for j in range(4) for i in range(4))/1000            # o chão de hoje, para não mexer no que está pronto
D = dict(A, sobre='Rua Augusta, da Paulista à Rua Fernando de Albuquerque: quadras 1 a 4. As três primeiras são as da Obra, sem mudança. Eixos do jogo: x rumo à Consolação, z rumo ao centro, y para cima, metros.', ruas=A['ruas']+[B['ruas'][1]], lotes=A['lotes']+B['lotes'], fundos=fun, mobilia=mob, vaos=A.get('vaos', [])+B['vaos'], fim='z=%d' % FIM,
  quadra4=dict(medido='frente, contorno, altura, ladeira, largura da rua, árvore, poste, ponto e semáforo: GeoSampa', nosso='década, material, cor, térreo, loja', marcas='nome de cada loja já tem ficha em campo/marca; falta entrar no atlas da Obra. Enquanto isso o gerador põe um nome do mesmo ramo'))
A1 = '../dados/augusta-1-a-4.json'; json.dump({k: v for k, v in D.items() if k != 'relevo'}, open(A1, 'w'), ensure_ascii=False)
D['relevo'] = dict(ajusta(A1, mais=np.stack([X, Z, Y, np.full(len(X), 4000.)], 1).tolist()), nota=R['nota']+' Quarta quadra somada pelo Urbanista.'); json.dump(D, open(A1, 'w'), ensure_ascii=False, separators=(',', ':'))
print(len(B['lotes']), 'lotes novos', len(D['lotes']), 'no total', len(fun), 'fundos', len(mob), 'peças', D['relevo']['nx'], D['relevo']['nz'])
