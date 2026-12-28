"""Augusta da Paulista à Antônio Carlos, num arquivo só: quadra 1 da Obra (como está) + quadra 2 do Urbanista, com a Luís Coelho medida no meio. Grava ../dados/augusta-1-2.json (obra-1).
Uso: python3 augusta_1_2.py && node augusta_1_2.mjs"""
import json, math
A = json.load(open('../../obra/dados/quadra1.json')); B = json.load(open('../dados/quadra2.json')); LEV = json.load(open('../dados/augusta-levantamento.json')); LC = json.load(open('entrada/luis-coelho.json'))
a, b = A['ruas'][0], B['ruas'][0]; assert math.dist(a['eixo'][-1], b['eixo'][0]) < .02
for k in ('eixo', 'meia', 'calcada'): a[k] = a[k] + b[k][1:]
AC = B['ruas'][1]
ruas = [a, LC, AC]
# térreo da quadra 2: uma loja por nome, sem repetir a quadra 1. `atlas` = nome que já existe no letreiro da Obra
def T(tipo, larg, ramo=None, atlas=None, **o): return {k: v for k, v in dict(tipo=tipo, larg=larg, ramo=ramo, atlas=atlas, **o).items() if v is not None}
TER = {
 'p1522': [T('loja', 4.6, 'lanchonete', 'Esfiha do Beco'), T('portaria', 1.3), T('loja', 4.6, 'tatuagem', 'Tatuagem Caju'), T('loja', 4.6, 'bar', 'Bar Lombada', aberta=True)],
 'p1508': [T('loja', 4.8, 'restaurante', 'CHURRASCARIA LADEIRA'), T('loja', 4.4, 'salao', 'STUDIO MADEIXA'), T('portaria', 4.2, hotel=True, atlas='HOTEL ATLÂNTIDA'), T('loja', 4.4, 'banco', 'Banco Kafta'), T('loja', 4.8, 'brecho', 'Brechó Vovó Era Punk'), T('sala', 4.2)],
 'p1492': [T('loja', 5.8, 'banco', 'TEDESCO'), T('portaria', 1.3), T('loja', 5.4, 'bar', 'VISCONDE', aberta=True)],
 'p1470': [T('loja', 4.2, 'roupa', 'Costura Reta'), T('portaria', 1.3), T('loja', 4.0, 'boteco', 'Lanches Dois Irmãos', aberta=True)],
 'i1509': [T('loja', 5.8, 'livraria', 'FOLHA DE ROSTO'), T('loja', 5.6, 'barbearia', 'Barbearia Calabrês'), T('portaria', 2.4), T('loja', 6.6, 'mercado', 'Mercado Irmãos Tanaka'), T('loja', 5.6, 'instrumentos', 'MUSICAL SEMITOM'), T('loja', 5.0, 'boteco', 'Bar Meia Dúzia', aberta=True), T('garagem', 3.4)],
 'i1475': [T('galeria', 11.2, atlas='GALERIA MEIO-FIO', cinema=True), T('loja', 4.9, 'discos', 'LADO B DISCOS'), T('loja', 4.6, 'lanchonete', 'PASTEL & CIA LTDA')],
 'i1459': [T('sala', 3.8), T('portaria', 1.3), T('loja', 4.0, 'bar', 'Clube Asfalto', aberta=True)]}
usados = {(t.get('atlas') or '').lower() for l in A['lotes'] for t in l.get('terreo', [])+l.get('terreo_lado', [])} - {''}; rep = [t['atlas'] for v in TER.values() for t in v if t.get('atlas') and t['atlas'].lower() in usados]
for l in B['lotes']:
    if l['id'] in TER: l['terreo'] = TER[l['id']]; l['comercio_no_terreo'] = True; l.setdefault('fonte', {})['terreo'] = 'criação nossa: ramo e nome; o cadastro não diz a loja'
SO = {'poste': dict(luz=True), 'lixeira': {}}; mob = [m for m in A['mobilia'] if not (m['tipo'] == 'tapume' and m['z'] > 185)] + list(B['mobilia'])
for m in LEV['mobilia']:
    if 170 < m['z'] < 205 and m['tipo'] in SO:
        x = m['x']
        if m['tipo'] == 'lixeira': x += (576.1-571.6 if m['lado'] == 'par' else 0) if False else 0; e = min(a['eixo'], key=lambda p: abs(p[1]-m['z'])); i = a['eixo'].index(e); s = 1 if m['lado'] == 'par' else -1; x = e[0]+s*(a['meia'][i][1 if s > 0 else 0]+.45)   # o cadastro empilha papeleira no meio da pista: vai para a guia
        if abs(m['z']-178.7) < 8.6 and m['tipo'] == 'lixeira': continue
        if any(math.hypot(q['x']-x, q['z']-m['z']) < 1.6 for q in mob if q['tipo'] in ('poste', 'arvore', 'lixeira', 'semaforo', 'placa_rua', 'semaforo_ped')): continue
        mob.append(dict(tipo=m['tipo'], x=round(x, 2), z=m['z'], giro=-90 if m['lado'] == 'par' else 90, **SO[m['tipo']], fonte='cadastro'))
mob = [m for m in mob if m['z'] < 292]+[dict(tipo='tapume', x=564, z=296, giro=180, larg=48), dict(tipo='tapume', x=546, z=283.5, giro=90, larg=20), dict(tipo='tapume', x=592, z=284.9, giro=-90, larg=20)]
from shapely.geometry import Polygon
LOT = [Polygon(l['contorno']).buffer(0) for l in A['lotes']+B['lotes'] if l.get('contorno')]; fun = []
for f in A['fundos']+B['fundos']:
    P = Polygon(f['contorno']).buffer(0)
    if any(P.intersection(q).area > .3*P.area for q in LOT) or any(P.intersection(Polygon(g['contorno']).buffer(0)).area > .3*P.area for g in fun): continue
    fun.append(f)
D = dict(formato='obra-1', quadra='1 e 2', sobre='Rua Augusta, da Paulista à Rua Antônio Carlos. Quadra 1 é a da Obra, sem mudança nos lotes; quadra 2 é do Urbanista. '+B['sobre'].split('. ', 1)[1], licenca=A['licenca'], emenda=A['emenda'], ruas=ruas, lotes=A['lotes']+B['lotes'], fundos=fun, mobilia=mob, miudeza=A['miudeza'],
 mudou=['Luís Coelho com largura e ladeira medidas (antes estimadas)', 'saiu o tapume de z = 190; os de fim de rua estão depois da Antônio Carlos', 'lojas da quadra 2 sem nome repetido'], cinema='o i1475 é o cinema, com marca nossa: Cine Curiango, ficha no Marca. O gerador só sabe fazer galeria: trocar o letreiro e pôr bilheteria e cartaz')
A1 = '../dados/augusta-1-2.json'; json.dump(D, open(A1, 'w'), ensure_ascii=False); from relevo import ajusta; D['relevo'] = ajusta(A1, mais=[[x, z, 0., 900.] for x in range(540, 606, 2) for z in (20, 22, 24, 25)])   # uma superfície só: acaba com o salto nas esquinas
json.dump(D, open('../dados/augusta-1-2.json', 'w'), ensure_ascii=False, separators=(',', ':')); print(len(D['lotes']), 'lotes', len(fun), 'fundos', len(mob), 'peças; repetidos com a quadra 1:', rep)
