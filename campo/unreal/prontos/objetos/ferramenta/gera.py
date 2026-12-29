# python3 gera.py : mede as malhas de campo/unreal/exporta e escreve objetos.json, objetos.csv e tabela.md. Precisa de numpy e trimesh; rode antes: node mede.mjs > medido-gerador.json
import json, math, os, warnings, logging, gc, csv, sys
import numpy as np, trimesh
warnings.filterwarnings('ignore'); logging.disable(50)
AQUI = os.path.dirname(os.path.abspath(__file__)); SAI = os.path.dirname(AQUI); C = os.path.abspath(os.path.join(AQUI, '../../../..')); EX = C + '/unreal/exporta/'
G = json.load(open(AQUI + '/medido-gerador.json')); PEGAS = {o['id']: o for o in json.load(open(C + '/interiores/pegas/objetos.json'))['objetos']}
def nos(f):                                         # nó -> [(material, malha no referencial do nó, translação)]
    s = trimesh.load(EX + f); g = {}; nos.O = {}
    for n in s.graph.nodes_geometry:
        T, k = s.graph[n]; p = s.graph.transforms.parents.get(n); nome = p if p not in (None, 'world') else n; mt = getattr(s.geometry[k].visual, 'material', None); O = s.graph[nome][0] if nome in s.graph.nodes else T; nos.O[nome] = O
        m = s.geometry[k].copy(); m.apply_transform(np.linalg.inv(O) @ T); g.setdefault(nome, []).append((getattr(mt, 'name', ''), m))
    return g
junta = lambda l: np.vstack([m.vertices for m in l]); r4 = lambda v: [round(float(x), 4) for x in v]
def pega(nome, tipo, p, palma, dedos, r, mao='qualquer'): return dict(nome=nome, tipo=tipo, p=r4(p), palma=palma, dedos=dedos, r=round(float(r), 4), mao=mao)
E3 = np.eye(3)
def duas(P):                                        # duas palmas nas pontas de um eixo deitado, em cima da malha; se passa de 1,2 m, usa o outro eixo
    d = np.ptp(P, 0); e = 0 if d[0] >= d[2] else 2
    if d[e] > 1.2 and d[2 - e] > .25: e = 2 - e
    L = []; c = (P.min(0) + P.max(0)) / 2; o = 2 - e
    for s, m in ((1, 'D'), (-1, 'E')):
        lim = P[:, e].max() - .04 if s > 0 else -P[:, e].min() - .04; q = P[s * P[:, e] >= lim]; p = q[np.argmin((q[:, 1] - c[1]) ** 2 + (q[:, o] - c[o]) ** 2)]
        L.append(pega('lado ' + ('direito' if s > 0 else 'esquerdo'), 'palma', p, r4(-s * E3[e]), [0, 0, -1] if e == 0 else [1, 0, 0], .001, m))
    return L
def bandeja(P):                                     # peça larga: as duas mãos por baixo, a 1 m uma da outra no máximo, na linha do meio do peso
    c = (P.min(0) + P.max(0)) / 2; x = min(.5, np.ptp(P[:, 0]) * .36); L = []
    for s, m in ((1, 'D'), (-1, 'E')):
        q = P[(abs(P[:, 0] - c[0] - s * x) < .07)]; z = (q[:, 2].min() + q[:, 2].max()) / 2; n = q[abs(q[:, 2] - z) < max(.05, abs(q[:, 2] - z).min() + .02)]; L.append(pega('por baixo, ' + ('direita' if s > 0 else 'esquerda'), 'palma', n[np.argmin(n[:, 1])], [0, 1, 0], [0, 0, -1], .001, m))
    return L
def caixa(P):                                       # caixa com fio pendurado: ignora as pontas (6%) e segura os dois lados do corpo
    a, b = np.percentile(P[:, 0], [6, 88]); y = P[:, 1].min() + np.ptp(P[:, 1]) * .35; z = np.median(P[:, 2]); a, b = [min(P[:, 0], key=lambda v: abs(v - k)) for k in (a, b)]
    return [pega('lado direito', 'palma', [b, y, z], [-1, 0, 0], [0, 0, -1], .001, 'D'), pega('lado esquerdo', 'palma', [a, y, z], [1, 0, 0], [0, 0, -1], .001, 'E')]
def uma(P, rmax=.045):                              # fatia no eixo comprido e segura na fatia fina mais perto do meio
    d = np.ptp(P, 0); e = int(np.argmax(d)); c = (P.min(0) + P.max(0)) / 2; mel = None
    for k in range(9):
        u = P[:, e].min() + d[e] * (k + .5) / 9; q = P[abs(P[:, e] - u) < d[e] / 14]
        if len(q) < 4: continue
        for a in [i for i in range(3) if i != e]:
            r = np.ptp(q[:, a]) / 2
            if r > rmax: continue
            nota = abs(u - c[e]) / d[e] + r * 2
            if mel is None or nota < mel[0]: p = (q.min(0) + q.max(0)) / 2; p[e] = u; mel = (nota, p, a, max(r, .001))
    if not mel: return None
    _, p, a, r = mel; t = 'pinca' if r <= .006 else 'pinca_larga' if r <= .04 else 'cilindro_grosso'; return [pega('corpo', t, p, r4(-E3[a]), r4(-E3[e] if e != 1 else E3[2 if a == 0 else 0]), r)]

# ---------- como cada coisa quebra: queda no cimento que estraga (m), quanto cede (mm), o que acontece. queda e cede são ESTIMADOS, menos onde a origem diz
F = dict(fruta_mole=(1.2, 12, 'esmaga'), fruta_dura=(3.5, 7, 'racha'), folha=(9, 30, 'despedaça'), saco_grao=(2.5, 25, 'rasga e espalha'), papel_po=(1.6, 15, 'rasga e solta pó'), pet=(6, 25, 'racha e esguicha'), pet_gas=(4, 20, 'racha e esguicha em jato'), frasco=(3, 12, 'racha e derrama'), lata_cheia=(2.5, 6, 'amassa; na quina fura e esguicha'), lata_aco=(2, 5, 'amassa, não abre'), cartao=(1.6, 14, 'amassa; na quina abre e derrama'), pote=(1.5, 8, 'tampa solta'), macio=(None, 40, 'amassa e volta'), fragil=(1.1, 9, 'esfarela dentro'), sabao=(3, 3, 'marca, não quebra'), ovo=(.3, 10, 'quebra os de baixo'), eletronico=(.8, 3, 'tela trinca, gabinete racha'), acrilico=(1.0, 3, 'racha e espalha o que tem dentro'), barro=(.5, 2, 'quebra em cacos e solta terra'), madeira=(4, 8, 'solta ripa'), ferro=(None, 1, 'marca a tinta'), amassavel=(None, 20, 'amassa'), nada=(None, 5, 'nada'))
D_ = [];
def poe(id, nome, onde, malha, medida, massa, origem, mat, falha, dureza, pegas, maos=None, tem=1, nota='', cd=1.0, cheio=.75, quebra_J=None, amassa_J=None, falta=False, grupo='', alca=False, cabe=None):
    medida = [round(float(x), 3) for x in medida]; m = round(massa, 4 if massa < .1 else 3); umam = [p for p in pegas if p['mao'] == 'qualquer']
    if maos is None: maos = 1 if umam and m <= 3 else 2
    qd, cede, modo = F[falha]; J = quebra_J if quebra_J is not None else (round(m * 9.81 * qd, 3) if qd else None)
    b = math.sqrt(370 / (m + .62)) * (.72 if maos == 2 else 1) * (.75 if m > 15 else 1); v = min(24, b)
    modo_pega = 'empurra' if m > 40 else 'arrasta' if m > 25 else 'pega'; jeito = 'ombro' if maos == 1 and m <= 1.5 else 'lado' if maos == 1 else 'peito' if m <= 8 else 'balanco'
    a, h, c = medida; area = cheio * (a * h + h * c + a * c) / 3; p, E = m * v, .5 * m * v * v; I = p * (.4 + .6 * dureza)
    alc = alcance(m, v, area, cd, {'ombro': 1.75, 'lado': 1.3, 'peito': 1.35, 'balanco': .9}[jeito])
    grau = lambda I, E: 0 if I < .8 else 1 if I < 4.5 else 2 if I < 18 else 3
    corpo = grau(I, E); cabeca = min(4, corpo + (2 if dureza >= .6 and E >= 40 else 1 if I >= .8 and dureza >= .3 else 0))
    D_.append(dict(id=id, nome=nome, grupo=grupo, onde=onde, malha=malha, sem_malha=falta, quantos=tem, medida_m=medida, massa_kg=m, massa_origem=origem, maos=maos, modo=modo_pega, jeito=jeito, material=mat, dureza=dureza,
        levanta_s=round(.25 + 1.15 * (max(0, m - .18) / 26.82) ** .7, 2), arremesso=dict(v_ms=round(v, 2), kmh=round(v * 3.6), alcance_m=round(alc, 1), cd=cd, area_m2=round(area, 4)),
        quebra=dict(modo=modo, amassa_J=amassa_J, energia_J=J, queda_m=round(J / m / 9.81, 2) if J else None, v_ms=round(math.sqrt(2 * J / m), 2) if J else None, cede_mm=cede, forca_N=round(2 * J / (cede / 1000)) if J else None),
        dor=dict(impulso_Ns=round(p, 2), energia_J=round(E, 1), corpo=corpo, cabeca=cabeca), pegas=pegas, nota=nota))
def alcance(m, v, A, cd, h0):
    k = .5 * 1.2 * cd * A / m; mel = 0
    for g in range(10, 56, 5):
        x, y, vx, vy = 0, h0, v * math.cos(math.radians(g)), v * math.sin(math.radians(g))
        while y > 0: s = math.hypot(vx, vy); dt = min(.01, .1 / (k * s + 1e-9)); vx -= k * s * vx * dt; vy -= (9.81 + k * s * vy) * dt; x += vx * dt; y += vy * dt
        mel = max(mel, x)
    return mel

# ---------- Quitanda: produto a produto
L = json.load(open(EX + 'loja/quitanda/loja.json')); M = nos('loja/quitanda/mercadoria.gltf'); Q = 'loja/quitanda/mercadoria.gltf'
R = lambda t: 'rótulo: ' + t
P_ = dict(  # id: massa, origem, material (12 do Som), falha, dureza, cd, preenchimento
 arroz_5kg=(5.03, R('5 kg + saco'), 'saco', 'saco_grao', .25), acucar_5kg=(5.03, R('5 kg + saco'), 'saco', 'saco_grao', .3), refrigerante_2l=(2.13, R('2 L a 1,04 + 50 g de PET'), 'plastico_mole', 'pet_gas', .5), papel_higienico=(.45, 'estimado: 4 rolos de 30 m', 'saco', 'macio', .02), feijao_kg=(1.01, R('1 kg'), 'saco', 'saco_grao', .3), farinha_trigo_kg=(1.01, R('1 kg'), 'papelao', 'papel_po', .25), sabao_po_kg=(1.05, R('1 kg + caixa'), 'papelao', 'papel_po', .35), agua_sanitaria=(1.08, R('1 L a 1,03 + 50 g'), 'plastico_mole', 'frasco', .5), cafe_po_500=(.51, R('500 g'), 'papelao', 'papel_po', .45), macarrao_500=(.505, R('500 g'), 'saco', 'fragil', .4), detergente=(.54, R('500 ml + 30 g'), 'plastico_mole', 'frasco', .5), amaciante_2l=(2.09, R('2 L + 90 g'), 'plastico_duro', 'frasco', .5), extrato_tomate=(.39, R('340 g + lata de aço'), 'lata', 'lata_aco', .95), oleo_900=(.85, R('900 ml a 0,92 + 22 g'), 'plastico_mole', 'pet', .5), sabao_barra=(None, 1.04, 'plastico_duro', 'sabao', .8), multiuso=(.54, R('500 ml + 40 g'), 'plastico_mole', 'frasco', .5), biscoito_maisena=(.2, 'estimado: pacote de 200 g', 'saco', 'fragil', .25), biscoito_recheado=(.14, 'estimado: pacote de 140 g', 'saco', 'fragil', .25), pao_de_forma=(.5, 'estimado: pacote de 500 g', 'saco', 'macio', .03), ovos_duzia=(.71, 'estimado: 12 x 55 g + estojo', 'plastico_mole', 'ovo', .15), agua_500=(.53, R('510 ml + 15 g'), 'plastico_mole', 'pet', .5), cerveja_lata=(.367, R('350 ml a 1,01 + 13 g'), 'lata', 'lata_cheia', .9), refrigerante_lata=(.377, R('350 ml a 1,04 + 13 g'), 'lata', 'lata_cheia', .9), leite_litro=(1.06, R('1 L a 1,03 + 30 g'), 'papelao', 'cartao', .5), margarina_250=(.265, R('250 g + pote'), 'plastico_mole', 'pote', .6), manteiga_200=(.215, R('200 g + pote'), 'plastico_mole', 'pote', .65))
for p in L['produtos']:
    if p['id'] not in P_: continue
    mm = junta([m for _, m in M['P_' + p['id']]]); d = np.ptp(mm, 0); q = P_[p['id']]; o = PEGAS.get('produto-' + p['id'] + '-2') or PEGAS['produto-' + p['id']]; pg = [dict(x) for x in o['pegas']]
    if q[0] is None: vol = abs(sum(m.volume for _, m in M['P_' + p['id']] if m.is_watertight or 1)); q = (.52 * 1.04, 'medido: 0,52 L x 1.040 kg/m³', *q[2:])
    if p['id'] == 'farinha_trigo_kg': pg.insert(0, pega('corpo', 'cilindro_grosso', [0, .085, 0], [0, 0, -1], [-1, 0, 0], d[2] / 2))
    if p['id'] == 'margarina_250': pg.insert(0, pega('tampa e fundo', 'pinca_larga', [0, d[1] / 2, .015], [0, -1, 0], [0, 0, -1], d[1] / 2))
    malha = trimesh.util.concatenate([trimesh.Trimesh(m.vertices, m.faces, process=False) for _, m in M['P_' + p['id']]])
    for g in pg:                                    # acerta o meio e o raio pela malha de verdade: tiro para os dois lados da pega
        if g['mao'] != 'qualquer':                  # palma: sai do meio e para 1 mm antes da casca
            h = np.array(g['palma'], float); o3 = np.array(g['p']) * (h == 0) + [.0011, .0007, .0013]; x = malha.ray.intersects_location([o3], [-h])[0]
            if len(x): g['p'] = r4(np.array(g['p']) * (h == 0) - h * (max(np.dot(k, -h) for k in x) - .001))
            continue
        h = np.array(g['palma'], float); o3 = np.array(g['p']) + [.0011, .0007, .0013]; ds = [min([np.linalg.norm(x - o3) for x in malha.ray.intersects_location([o3], [k * h])[0]], default=0) for k in (-1, 1)]
        if min(ds) > .004: g['p'] = r4(np.array(g['p']) + h * (ds[1] - ds[0]) / 2); g['r'] = round(sum(ds) / 2, 4)
        if g['tipo'] == 'pinca_larga' and g['r'] > .04: g['tipo'] = 'cilindro_grosso'
    poe(p['id'], p['nome'], 'Quitanda', [Q, 'P_' + p['id']], d, *q[:5], pg, tem=p['tem'], grupo='mercadoria', cd=.8 if 'giro' in o['forma'] else 1.05)

# ---------- fruta solta: uma unidade. Medida no gerador da Quitanda, que é a mesma forma da malha exportada
FR = dict(tomate=('Tomate', .99, 'fruta_mole', .12, 'P_tomate_kg: 7 por malha'), batata=('Batata', 1.08, 'fruta_dura', .6, 'P_batata_kg: 6 por malha'), cebola=('Cebola', .97, 'fruta_dura', .5, 'P_cebola_kg: 7 por malha'), alho=('Cabeça de alho', 1.0, 'fruta_dura', .35, 'P_alho_kg: 14 por malha'), banana=('Penca de 6 bananas', .96, 'fruta_mole', .15, 'P_banana_duzia: 2 por malha'), laranja=('Laranja', .95, 'fruta_dura', .45, 'fundida em `salao`'), limao=('Limão', .98, 'fruta_dura', .5, 'fundida em `salao`'), maca=('Maçã', .83, 'fruta_dura', .55, 'fundida em `salao`'), mamao=('Mamão', .93, 'fruta_mole', .2, 'fundido em `salao`'), melancia=('Melancia', .95, 'fruta_mole', .4, 'fundida em `salao`'), abacaxi=('Abacaxi', .95, 'fruta_dura', .55, 'fundido em `salao`'))
for t, (n, den, fa, du, ond) in FR.items():
    g = G[t]; vol = g['litros'] / (2 if t == 'melancia' else 1); d = g['medida']; b = np.array(g['base']); c = b + np.array(d) / 2; rr = min(d[0], d[2]) / 2
    if t == 'banana': pg = [pega('cabo da penca', 'pinca_larga', [0, .063, -.095], [-1, 0, 0], [0, -1, 0], .025)]
    elif t == 'abacaxi': pg = [pega('coroa', 'cilindro_grosso', [0, .185, 0], [-1, 0, 0], [0, 0, -1], .020)]
    elif t in ('mamao',): pg = [pega('ponta fina', 'cilindro_grosso', [0, .058, -.108], [-1, 0, 0], [0, -1, 0], .040), pega('lado direito', 'palma', [.0609, .058, 0], [-1, 0, 0], [0, 0, -1], .001, 'D'), pega('lado esquerdo', 'palma', [-.0609, .058, 0], [1, 0, 0], [0, 0, -1], .001, 'E')]
    elif t == 'melancia': pg = [pega('lado direito', 'palma', [.121, .10, 0], [-1, 0, 0], [0, 0, -1], .001, 'D'), pega('lado esquerdo', 'palma', [-.121, .10, 0], [1, 0, 0], [0, 0, -1], .001, 'E')]
    else: pg = [pega('corpo', 'pinca_larga', [c[0], c[1], c[2]], [-1, 0, 0], [0, 0, -1], d[0] / 2)]
    solto = ond.startswith('P_'); poe(t, n, 'Quitanda', [Q, ond.split(':')[0]] if solto else ['loja/quitanda/comodo.gltf', 'salao'], d, vol * den, f'medido: {vol:.3f} L x {int(den * 1000)} kg/m³ (densidade estimada)', 'saco', fa, du, pg, grupo='fruta', cd=.5 if t not in ('banana', 'abacaxi') else .9, quebra_J=60 if t == 'melancia' else None, nota=ond + (': separe em unidades' if solto else ': precisa sair do salão para ser pega'), falta=not solto)
g = G['alface']; poe('alface', 'Pé de alface', 'Quitanda', ['loja/quitanda/comodo.gltf', 'salao'], g['medida'], .3, 'estimado: pé médio', 'saco', 'folha', .02, [pega('talo', 'pinca_larga', [0, .02, 0], [-1, 0, 0], [0, -1, 0], .02)], grupo='fruta', nota='fundida em `salao`', falta=True)
for id, n, k, q, cheio in [('caixote_vazio', 'Caixote de feira vazio', 'caixote_vazio', 8, 0), ('caixote_estoque', 'Caixote do estoque, vazio', 'caixote_estoque', 3, 0), ('caixote_banca', 'Caixote da banca, cheio', 'caixote_banca', 8, 9.2)]:
    g = G[k]; m = g['litros'] * .5; w, h, z = g['medida']; e = 0 if w > z else 2; W = max(w, z) / 2
    pg = [pega('cabeceira ' + l, 'palma', [s * W if e == 0 else 0, h * .62, 0 if e == 0 else s * W], [-s, 0, 0] if e == 0 else [0, 0, -s], [0, 0, -1] if e == 0 else [1, 0, 0], .001, 'D' if s > 0 else 'E') for s, l in ((1, 'direita'), (-1, 'esquerda'))]
    poe(id, n, 'Quitanda', ['loja/quitanda/comodo.gltf', 'salao' if q == 8 else 'estoque'], g['medida'], m + cheio, f"medido: {g['litros']:.1f} L de pinho x 500 kg/m³" + (' + 9,2 kg de fruta' if cheio else ''), 'madeira', 'madeira', .85, pg, tem=q, quebra_J=110, grupo='mobiliário', nota='fundido no cômodo: precisa virar objeto', falta=True)
S = nos('loja/quitanda/moveis_que_mexem.gltf'); P = junta([m for _, m in S['sacola']]); poe('sacola', 'Sacola plástica, vazia', 'Quitanda, balcão', ['loja/quitanda/moveis_que_mexem.gltf', 'sacola'], np.ptp(P, 0), .006, 'estimado: sacola de mercado', 'saco', 'nada', 0, PEGAS['sacola-de-boca']['pegas'], grupo='mobiliário', cd=1.3, nota='com compras, some a massa do que está dentro; acima de 6 kg a alça rasga (estimado)')
bx = lambda w, h, z: np.array([[a * w / 2, b * h, c * z / 2] for a in (-1, 1) for b in (0, 1) for c in (-1, 1)])
for id, n, med, m, mat, fa, du, pg, nota in [
  ('caixa_registradora', 'Caixa com monitor', (.38, .48, .36), 6.5, 'plastico_duro', 'eletronico', .8, [pega('base direita', 'palma', [.189, .05, 0], [-1, 0, 0], [0, 0, -1], .001, 'D'), pega('base esquerda', 'palma', [-.189, .05, 0], [1, 0, 0], [0, 0, -1], .001, 'E')], 'tem fio: solta com 60 N (estimado)'),
  ('balanca', 'Balança de ponteiro com prato', (.304, .344, .304), 7, 'ferro', 'ferro', .95, [pega('base direita', 'palma', [.119, .03, 0], [-1, 0, 0], [0, 0, -1], .001, 'D'), pega('base esquerda', 'palma', [-.119, .03, 0], [1, 0, 0], [0, 0, -1], .001, 'E')], 'o prato de inox é solto e cai primeiro'),
  ('maquininha', 'Maquininha de cartão', (.078, .036, .17), .3, 'plastico_duro', 'eletronico', .8, [pega('corpo', 'pinca_larga', [0, .012, .03], [-1, 0, 0], [0, 0, -1], .039)], ''),
  ('baleiro', 'Baleiro de balcão', (.21, .22, .23), 1.3, 'plastico_duro', 'acrilico', .6, [pega('lado direito', 'palma', [.104, .11, .03], [-1, 0, 0], [0, 0, -1], .001, 'D'), pega('lado esquerdo', 'palma', [-.104, .11, .03], [1, 0, 0], [0, 0, -1], .001, 'E')], 'os pacotinhos caem'),
  ('vaso', 'Vaso de barro com espada-de-são-jorge', (.21, .16, .21), 5.4, 'garrafa', 'barro', .95, [pega('lado direito', 'palma', [.098, .10, 0], [-1, 0, 0], [0, 0, -1], .001, 'D'), pega('lado esquerdo', 'palma', [-.098, .10, 0], [1, 0, 0], [0, 0, -1], .001, 'E')], 'medida do vaso; a planta sobe mais. Não há som de barro nos 12: `garrafa` é o mais perto, uma oitava abaixo')]:
    poe(id, n, 'Quitanda, balcão' if id != 'vaso' else 'Quitanda, ilha', ['loja/quitanda/comodo.gltf', 'salao'], med, m, 'estimado pelo tamanho' if id != 'vaso' else 'estimado: 3,6 L de terra úmida a 1.200 + 1,1 kg de barro', mat, fa, du, pg, grupo='mobiliário', nota=('fundido em `salao`: precisa virar objeto. ' + nota).strip(), falta=True)

# ---------- rua
B = nos('bicicleta/magrela.glb'); P = junta([m for l in B.values() for _, m in l])   # rodas e garfo têm eixo próprio; aqui basta a caixa do conjunto, medida no referencial do mundo
sb = trimesh.load(EX + 'bicicleta/magrela.glb'); PB = np.vstack([trimesh.transform_points(sb.geometry[sb.graph[n][1]].vertices, sb.graph[n][0]) for n in sb.graph.nodes_geometry if 'tranca' not in n and 'tranca' not in str(sb.graph.transforms.parents.get(n))])
np.random.seed(1); PT = trimesh.sample.sample_surface([m for k, m in B['quadro'] if k == 'pintura'][0], 60000)[0]
def tubo(x, y0, y1): return PT[(abs(PT[:, 0] - x) < .008) & (PT[:, 1] > y0) & (PT[:, 1] < y1) & (abs(PT[:, 2]) < .03)]      # a casca do tubo de cima, naquela vertical
poe('magrela', 'Magrela, a bicicleta', 'rua, 6 pontos', ['bicicleta/magrela.glb', '*'], np.ptp(PB, 0), 15, 'ficha da peça', 'ferro', 'ferro', .9, [], maos=2, tem=6, grupo='rua', cheio=.2, nota='amassado por peça: `campo/unreal/BICICLETA.md`. Com `corrente_tranca` visível, não sai do lugar')
D_[-1]['_quadro'] = True
P = np.vstack([m.vertices for k, m in B['quadro'] if k == 'garrafa']); c = (P.min(0) + P.max(0)) / 2; ax = np.linalg.svd(P - P.mean(0), full_matrices=False)[2][0]; ax = ax * (1 if ax[1] > 0 else -1)
poe('garrafa_da_magrela', 'Garrafinha da Magrela', 'rua', ['bicicleta/magrela.glb', 'quadro (material garrafa)'], [.071, .158, .071], .33, 'medido: 0,52 L por dentro, meia cheia, + 70 g', 'plastico_mole', 'pet', .4, [pega('corpo', 'cilindro_grosso', c, [0, 0, -1], r4(ax), .0355)], tem=6, grupo='rua', cd=.8, nota='presa no `quadro`: separe pelo material; as pegas estão no zero da bicicleta')
for k, n, m in (('roda_f', 'Roda da frente da Magrela', 1.9), ('roda_t', 'Roda de trás da Magrela', 2.6)):
    P = junta([q for _, q in B[k]]); poe('magrela_' + k, n, 'rua', ['bicicleta/magrela.glb', k], np.ptp(P, 0), m, 'estimado: parte dos 15 kg', 'borracha', 'amassavel', .7, [pega('pneu', 'cilindro_grosso', [0, .3198, 0], [0, -1, 0], [0, 0, -1], .017)], tem=6, grupo='rua', cheio=.25, nota='só depois de solta por batida')
T = nos('bicicleta/magrela.glb')['corrente_tranca']; P = junta([q for _, q in T]); capa = np.vstack([q.vertices for k, q in T if k == 'capa_corrente'])
poe('cadeado', 'Corrente com cadeado', 'rua', ['bicicleta/magrela.glb', 'corrente_tranca'], np.ptp(P, 0), 1.1, 'estimado: corrente de 8 mm, 70 cm', 'ferro', 'ferro', .9, uma(capa, .02) or [pega('corrente', 'cilindro_fino', capa[np.argmax(capa[:, 0])], [-1, 0, 0], [0, 0, -1], .012)], tem=3, grupo='rua', cheio=.4, nota='só depois de cortada')
LX = nos('rua/lixeira.glb')['lixeira']
for id, n, med, m, mat, fa, du, r, q, nota in [('lata_amassada', 'Lata vazia amassada', (.101, .053, .081), .013, 'lata', 'amassavel', .3, .0265, 2, 'medida da lata do chão'), ('copo_de_papel', 'Copo de café vazio, com tampa', (.097, .113, .102), .014, 'papelao', 'amassavel', .02, .040, 1, 'dentro da lixeira'), ('papel_amassado', 'Bola de papel', (.083, .079, .090), .005, 'papelao', 'nada', 0, .040, 10, 'dentro da lixeira e no chão')]:
    poe(id, n, 'lixeira e chão em volta', ['rua/lixeira.glb', 'lixeira'], med, m, 'estimado', mat, fa, du, [pega('corpo', 'pinca_larga', [0, med[1] / 2, 0], [0, -1, 0] if id == 'lata_amassada' else [-1, 0, 0], [0, 0, -1], r)], tem=q, grupo='rua', nota=nota + ': separe da peça', falta=True, cd=1.0)
v = .355 * .204 * .415; poe('maco_de_jornal', 'Maço de jornal amarrado', 'banca, na porta', ['rua/banca.glb', 'banca (papel_jornal, jornal, barbante)'], (.355, .204, .415), v * 500, f'medido: {v * 1000:.0f} L x 500 kg/m³ (papel dobrado, estimado)', 'papelao', 'saco_grao', .4, [pega('barbante', 'gancho', [0, .207, 0], [0, -1, 0], [0, 0, -1], .002), pega('lado direito', 'palma', [.1765, .10, 0], [-1, 0, 0], [0, 0, -1], .001, 'D'), pega('lado esquerdo', 'palma', [-.1765, .10, 0], [1, 0, 0], [0, 0, -1], .001, 'E')], grupo='rua', nota='zero embaixo, no meio do maço, em (0,58; 0; 1,20) da banca: separe. Arrebentou o barbante, os jornais se espalham', falta=True)

# ---------- peças soltas dos cinco carros: medida da malha, massa da tabela da Física
PV = {c: json.load(open(EX + f'carros/{c}.json')) for c in G['carros']}
for car, inf in G['carros'].items():
    g = nos(f'carros/{car}-l0.glb'); hatch = inf['tipo'] == 0
    for tipo, ks, mat, fa, du, am, qb, tipo_f in [('porta_frente', ['porta_f_e'], 'chapa', 'amassavel', .9, 11, 405, 'porta_frente'), ('porta_tras', ['porta_t_e'], 'chapa', 'amassavel', .9, 11, 405, 'porta_tras'), ('capo', ['capo_e', 'capo_d'], 'chapa', 'amassavel', .85, 11, 405, 'capo'), ('tampa', ['tampa_e', 'tampa_d'], 'chapa', 'amassavel', .85, 11, 405, 'tampa_traseira'), ('parachoque_frente', ['parachoque_f_e', 'parachoque_f_d'], 'plastico_duro', 'amassavel', .5, 54, 270, None), ('parachoque_tras', ['parachoque_t_e', 'parachoque_t_d'], 'plastico_duro', 'amassavel', .5, 54, 270, None), ('paralama', ['paralama_e'], 'chapa', 'amassavel', .85, 11, 405, 'paralama'), ('roda', ['roda_f_e'], 'borracha', 'nada', .7, None, None, 'roda'), ('retrovisor', ['retrovisor_e'], 'plastico_duro', 'eletronico', .75, None, 15, 'retrovisor'), ('farol', ['farol_e'], 'plastico_duro', 'acrilico', .75, None, 16, 'farol'), ('lanterna', ['lanterna_e'], 'plastico_duro', 'acrilico', .7, None, 14, None), ('placa', ['placa_f'], 'lata', 'amassavel', .8, 3, None, None), ('bateria', ['bateria'], 'plastico_duro', 'frasco', .95, None, 60, 'bateria')]:
        if ks[0] not in g: continue
        P = np.vstack([trimesh.transform_points(m.vertices, nos.O[k]) for k in ks if k in g for _, m in g[k]])      # em metros, no referencial do carro (a malha é guardada comprimida)
        pv = PV[car]['pivos']; Z = np.array(pv.get(ks[0]) or pv.get(ks[0][:-2]) or r4((P.min(0) + P.max(0)) / 2)); P = P - Z
        d = np.ptp(P, 0); m = inf['kg'].get(tipo_f) if tipo_f else {'parachoque_frente': 3.5, 'parachoque_tras': 3.5, 'lanterna': .9, 'placa': .15}[tipo]; org = 'Física, materiais.json (Accord 2011 desmontado, NHTSA), levado ao peso deste carro' if tipo_f else {'parachoque_frente': 'Física: só a capa, que é o que voa', 'parachoque_tras': 'Física: só a capa, que é o que voa', 'lanterna': 'estimado', 'placa': 'estimado: alumínio de 1 mm, 40 x 13 cm'}[tipo]
        if tipo == 'tampa' and hatch: m, org = 20.0, 'Física: quinta porta de hatch com vidro passa de 20 (estimado)'
        u = uma(P) if tipo in ('retrovisor', 'lanterna', 'placa') else None; pg = u or (bandeja(P) if tipo in ('capo', 'tampa', 'parachoque_frente', 'parachoque_tras') else caixa(P) if tipo == 'bateria' else duas(P))
        poe(f'{car}_{tipo}', f"{tipo.replace('_', ' ').replace('tras', 'de trás').replace('capo', 'capô')}, {inf['nome']}", 'carro, quando solta', [f'carros/{car}-l0.glb', '+'.join(ks)], d, m, org, mat, fa, du, pg, tem=2 if '_e' in ks[0][-2:] and len(ks) == 1 and tipo != 'roda' else 4 if tipo == 'roda' else 1, grupo='carro', quebra_J=qb, amassa_J=am, cheio=.6, nota='o lado direito é o espelho (x com sinal trocado)' if len(ks) == 1 and ks[0].endswith('_e') else ''); D_[-1]['zero_no_carro_m'] = r4(Z)
    del g; gc.collect()

# ---------- pedidos no PEGAR.md, ainda sem modelo na demo
for id, n, med, m, org, mat, fa, du, J, r, y in [('garrafa_600_cheia', 'Garrafa de vidro de 600 ml, cheia', (.073, .289, .073), 1.05, 'Física, soltos.js', 'garrafa', 'barro', .95, 4.6, .0365, .10), ('garrafa_600_vazia', 'Garrafa de vidro de 600 ml, vazia', (.073, .289, .073), .43, 'Física, soltos.js', 'garrafa', 'barro', .95, 3.2, .0365, .10), ('long_neck', 'Long neck cheia', (.061, .23, .061), .56, 'Física, soltos.js', 'garrafa', 'barro', .95, 2.6, .0305, .08), ('tijolo', 'Tijolo maciço', (.20, .06, .10), 2.2, 'PEGAR.md; tamanho para dar 1.830 kg/m³, de barro cozido', 'garrafa', 'barro', 1, 25, .03, .03), ('teclado', 'Teclado', (.44, .025, .14), .8, 'PEGAR.md', 'plastico_duro', 'eletronico', .6, None, .0125, .0125)]:
    pg = [pega('corpo', 'cilindro_grosso', [0, y, 0], [-1, 0, 0], [0, 0, -1], r)] if 'arr' in id or 'neck' in id else [pega('por cima e por baixo', 'pinca_larga', [0, y, .02], [0, -1, 0], [0, 0, -1], r)] if id == 'tijolo' else [pega('ponta', 'pinca_larga', [.18, y, 0], [0, -1, 0], [-1, 0, 0], r)]
    poe(id, n, 'sem modelo', None, med, m, org, mat, fa, du, pg, quebra_J=J, grupo='sem modelo', falta=True, cd=.8 if r < .04 and id != 'teclado' else 1.05, nota='' if id != 'tijolo' else 'não há som de tijolo nos 12: falta um seco de cerâmica')
lat = lambda x, y: [pega('lado direito', 'palma', [x, y, 0], [-1, 0, 0], [0, 0, -1], .001, 'D'), pega('lado esquerdo', 'palma', [-x, y, 0], [1, 0, 0], [0, 0, -1], .001, 'E')]
poe('cadeira_de_plastico', 'Cadeira de plástico', 'sem modelo', None, (.48, .85, .48), 2.4, 'Física, soltos.js', 'plastico_duro', 'amassavel', .5, lat(.21, .44), maos=2, grupo='sem modelo', falta=True, cheio=.45, quebra_J=160, nota='pega pelas laterais do assento')
poe('saco_de_lixo', 'Saco de lixo de 50 L, cheio', 'sem modelo', None, (.40, .55, .40), 4, 'PEGAR.md', 'saco', 'saco_grao', .1, [pega('nó', 'cilindro_grosso', [0, .50, 0], [-1, 0, 0], [0, 0, -1], .02)], maos=1, grupo='sem modelo', falta=True, cd=1.1, nota='uma mão, pelo nó, apesar de passar de 3 kg')
poe('botijao_13kg', 'Botijão de 13 kg, cheio', 'sem modelo', None, (.36, .47, .36), 27, 'PEGAR.md (13 de gás + 14 de aço)', 'ferro', 'ferro', 1, lat(.10, .43), maos=2, grupo='sem modelo', falta=True, nota='medida estimada. Pega pelo aro de cima. Não explode ao cair: no jogo, nunca')

# a Magrela pega pelo tubo de cima e pelo de baixo do selim: acha os dois na malha pintada
o = next(x for x in D_ if x.pop('_quadro', None)); pts = []
for nome, x, mao in (('tubo de cima, na frente', .30, 'D'), ('tubo de cima, atrás', -.04, 'E')):
    q = tubo(x, .72, .86); c = (q.min(0) + q.max(0)) / 2; pts.append(pega(nome, 'cilindro_grosso', [x, c[1], 0], [0, 1, 0], [0, 0, -1], np.ptp(q[:, 2]) / 2, mao))
o['pegas'] = pts

for o in D_:
    for p in o['pegas']: p['unreal'] = dict(p_cm=[round(p['p'][0] * 100, 2), round(p['p'][2] * 100, 2), round(p['p'][1] * 100, 2)], palma=[p['palma'][0], p['palma'][2], p['palma'][1]], dedos=[p['dedos'][0], p['dedos'][2], p['dedos'][1]], r_cm=round(p['r'] * 100, 2))
V2 = lambda a, h, t: round(a * h * t * 2500, 1)
FIX = [dict(id='vitrine_1_a_4', material='temperado', massa_kg=V2(1.132, 2.205, .008), modo='estilhaça em grão', energia_J=13.5, porque='Física: 9 J/cm² em 1,5 cm² de ponta'), dict(id='vidro_porta', material='temperado', massa_kg=V2(1.01, 2.055, .008), modo='estilhaça em grão', energia_J=13.5, porque='igual'),
 dict(id='porta_geladeira_1_a_4', material='temperado', modo='abre; não sai', energia_J=13.5, porque='presa na dobradiça'), dict(id='lixeira', material='plastico_duro', modo='balança, racha; o cano entorta', energia_J=54, porque='presa no cano chumbado'), dict(id='orelhao', material='plastico_duro', modo='a fibra racha', energia_J=54, porque='chumbado'), dict(id='orelhao_fone', material='plastico_duro', massa_kg=.35, maos=1, modo='sai do gancho até o cordão', cordao_m=.6, porque='preso no cordão de aço; larga e fica pendurado, balançando'),
 dict(id='banca', material='chapa', modo='amassa', energia_J=11, porque='mais de 40 kg'), dict(id='revista_da_banca', material='papelao', modo='não alcança', porque='atrás do plástico'), dict(id='poste, semaforo', material='ferro', modo='nada', porque='chumbado'), dict(id='arvore', material='madeira', modo='nada', porque='enraizada'), dict(id='balcao, prateleira, banca de frutas, ilha, geladeira', material='madeira', modo='nada', porque='mais de 40 kg'), dict(id='caco de vidro', material='temperado', modo='não se pega', porque='corta; e são milhares')]
json.dump(dict(sobre='Todo objeto da demo que se pega, medido. Metros, quilos, joules, newtons; Y para cima, zero da própria malha. O bloco `unreal` já vem em cm e (X, Z, Y). Gerado por ferramenta/gera.py: não edite à mão.', campos=dict(modo='pega: até 25 kg; arrasta: 25 a 40; empurra: acima', jeito='ombro, lado, peito, balanco: os quatro do PEGAR.md', dureza='0 travesseiro, 1 pedra: quanto da pancada chega no corpo', dor='0 nada, 1 incomoda, 2 dói e interrompe, 3 derruba, 4 grave; no arremesso cheio', quebra='contra piso duro; forca_N = 2 x energia / cede'), objetos=D_, nao_se_pega=FIX), open(SAI + '/objetos.json', 'w'), ensure_ascii=False, indent=1)
with open(SAI + '/objetos.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow('Name,Nome,Grupo,MassaKg,TamXcm,TamYcm,TamZcm,Maos,Modo,Jeito,Material,Dureza,LevantaS,ArremessoMs,Cd,AreaM2,QuebraJ,QuebraN,AmassaJ,ModoQuebra,DorCorpo,DorCabeca,TemMalha'.split(','))
    for o in D_: a, b, c = o['medida_m']; q = o['quebra']; w.writerow([o['id'], o['nome'], o['grupo'], o['massa_kg'], round(a * 100, 1), round(c * 100, 1), round(b * 100, 1), o['maos'], o['modo'], o['jeito'], o['material'], o['dureza'], o['levanta_s'], o['arremesso']['v_ms'], o['arremesso']['cd'], o['arremesso']['area_m2'], q['energia_J'] if q['energia_J'] else -1, q['forca_N'] if q['forca_N'] else -1, q['amassa_J'] or -1, q['modo'], o['dor']['corpo'], o['dor']['cabeca'], 0 if o['sem_malha'] else 1])
print(len(D_), 'objetos')
