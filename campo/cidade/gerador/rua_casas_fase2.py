#!/usr/bin/env python3
"""Rua de casas da próxima fase: o trecho final, em curva, até a rotatória. 18 casas. Escreve ../dados/rua-casas-fase2.json e ../dados/planta-rua-casas-fase2.png
Medido (GeoSampa / Prefeitura de São Paulo, CC BY-SA 4.0): rua, terreno, recuo, contorno e altura da casa, poste, árvore de calçada. Criação nossa: muro, portão, jardim, fachada, árvore de quintal. Sem número de porta real.
Uso: python3 rua_casas_fase2.py"""
import json, math, numpy as np
from shapely.geometry import Point, Polygon
from shapely.ops import unary_union
from PIL import Image, ImageDraw, ImageFont
B = json.load(open('../dados/rua-frontino-guimaraes.json')); S0, S1 = 214, 296
G = lambda t, w, **k: dict(tipo=t, larg=w, **k)
# fecho: (tipo, altura, material, cor, topo) | garagem | pedestre | jardim | casa: (estilo, década, parede, cor, telhado, cor da esquadria) | estado | detalhes | árvores do terreno (espécie, u 0..1, v em m, altura, copa)
T = {
'd22': dict(f=('muro', 2.1, 'reboco pintado', '#c9b48c', 'cerca elétrica de 4 fios'), g=None, p=('chapa lisa com postigo', '#4a3b30'), casa=('térrea de vila dos anos 50', 1952, 'reboco', '#d9c9a0', 'capa e canal, barro, com limo', '#6b4a35'), est=.55, j='piso de caquinho vermelho e vaso de comigo-ninguém-pode', det=['medidor de luz no muro', 'tubo de PVC cortado para carta', 'cachorro caramelo que aparece no postigo'], a=[('pitangueira', .75, 1.8, 3.2, 2.6)]),
'd23': dict(f=('mureta com grade', 1.9, 'pedra e ferro', '#7d7a72', 'lança'), g=None, p=('grade de ferro trabalhada', '#e8e4da'), casa=('térrea neocolonial', 1946, 'reboco com barrado de pedra', '#e4d6b8', 'capa e canal com beiral de cachorro', '#2f5b46'), est=.4, j='faixa de 1 m com espada-de-são-jorge e roseira', det=['azulejo decorado ao lado da porta', 'arco na varandinha', 'campainha antiga'], a=[]),
'd24': dict(f=('sem muro, fachada no jardim', 1.0, 'mureta de tijolo', '#9a5d47', None), g=None, p=('portinhola baixa', '#33383a'), casa=('sobrado estreito reformado', 1950, 'tijolo à vista pintado', '#e9e6df', 'telha francesa', '#1f2a30'), est=.12, j='pedrisco e lavanda', det=['fechadura eletrônica', 'luz de balizamento', 'bicicleta de carga'], a=[]),
'd25': dict(f=('muro', 2.5, 'cimento queimado', '#8b8a86', 'cerca elétrica de 6 fios'), g=G('deslizante de alumínio ripado', 3.0, cor='#3a2c22'), p=('ripado igual ao da garagem', '#3a2c22'), casa=('sobrado reformado nos anos 2010', 2012, 'massa lisa e madeira', '#ece9e2', 'platibanda, telha escondida', '#17181a'), est=.06, j='uma vaga em piso drenante e jardim vertical', det=['câmera em cima do portão', 'interfone com vídeo', 'ar-condicionado escondido no ripado'], a=[('jabuticabeira', .85, 3.4, 3.4, 2.8)]),
'd26': dict(f=('muro', 2.0, 'reboco chapiscado', '#b9b09c', 'caco de vidro antigo'), g=G('de abrir, chapa com losango, duas folhas', 2.7, cor='#5c6f5e', na_casa=True), p=('chapa com losango', '#5c6f5e'), casa=('térrea moderna simples', 1961, 'pastilha azul-clara até o peitoril', '#dfe3dd', 'uma água de fibrocimento atrás da platibanda', '#c9ccc8'), est=.6, j='corredor cimentado, samambaia pendurada', det=['cobogó na lateral', 'antena parabólica sem uso', 'infiltração no canto do muro'], a=[('mangueira', .5, 26, 9, 8)]),
'd27': dict(f=('grade alta', 2.3, 'ferro chato', '#23272a', None), g=None, p=('grade com chapa atrás', '#23272a'), casa=('sobrado geminado', 1955, 'reboco', '#c58f6a', 'capa e canal', '#e6e1d5'), est=.35, j='degrau de granilite e capacho', det=['par com a vizinha: mesma janela, cor diferente', 'roupa na janela de cima', 'adesivo de provedor no vidro'], a=[]),
'd28': dict(f=('grade alta', 2.3, 'ferro chato', '#e2ded2', None), g=None, p=('grade com tela mosquiteira', '#e2ded2'), casa=('sobrado geminado', 1955, 'reboco', '#8fa79a', 'capa e canal com calha nova', '#f0ece2'), est=.5, j='só o degrau', det=['aparelho de ar na janela', 'fio de telefone solto', 'placa de costureira feita à mão'], a=[]),
'd29': dict(f=('muro', 2.2, 'reboco com textura', '#d8cbb2', None), g=None, p=('madeira maciça', '#5a3a26'), casa=('sobrado com sacada', 1964, 'reboco e tijolinho', '#d8cbb2', 'telha portuguesa', '#4a3022'), est=.3, j='palmeirinha em vaso', det=['sacada com guarda-corpo de ferro curvo', 'toldo verde na janela'], a=[]),
'd30': dict(f=('muro', 2.6, 'pedra canjiquinha e massa', '#a39a8a', 'cerca elétrica de 6 fios'), g=G('basculante de chapa imitando madeira', 4.6, cor='#6a4a34'), p=('igual à garagem', '#6a4a34'), casa=('sobrado grande dos anos 90', 1994, 'textura', '#e3d7bf', 'quatro águas, telha esmaltada', '#ffffff'), est=.2, j='duas vagas, grama e palmeira', det=['guarita de vigia desativada', 'câmeras nos dois cantos', 'refletor com sensor', 'piscina pequena no fundo'], a=[('palmeira-areca', .9, 3.6, 3.5, 2), ('jambeiro', .3, 24, 7, 5)]),
'd31': dict(f=('mureta com grade', 1.7, 'reboco e ferro', '#cfd3cf', 'lança'), g=None, p=('ferro com desenho de sol', '#3c5a7a'), casa=('térrea com varanda lateral, anos 30', 1938, 'reboco com frisos', '#e9e3cf', 'telha francesa, lambrequim de madeira', '#3c5a7a'), est=.45, j='canteiro de couve, manjericão e uma videira na pérgola', det=['número de ferro batido', 'cadeira de fio na varanda', 'gato no muro'], a=[('limoeiro', .2, 2.0 - .6, 2.6, 1.8), ('abacateiro', .6, 28, 10, 7)]),
'd32': dict(f=('muro', 2.4, 'bloco aparente pintado', '#f0efe9', 'cerca elétrica de 4 fios'), g=G('deslizante de chapa perfurada', 2.8, cor='#d9d9d4', na_casa=True), p=('chapa perfurada', '#d9d9d4'), casa=('sobrado de ateliê', 1968, 'concreto e branco', '#efeeea', 'laje com terraço', '#c8402e'), est=.15, j='pedra solta e cacto', det=['grafite nosso na lateral que dá para a rotatória', 'claraboia', 'mesa de trabalho à vista'], a=[('ipê-amarelo', .5, 22, 8, 6)]),
'e13': dict(f=('muro', 1.8, 'reboco descascado', '#bfb7a5', None), g=None, p=('chapa ondulada', '#7a7f80'), casa=('térrea comprida, de esquina de lote', 1948, 'reboco', '#c7a98a', 'capa e canal', '#7b8f86'), est=.75, j='cimento com mato na junta', det=['placa de vende-se de imobiliária inventada', 'cartaz colado no muro', 'portão com cadeado', 'casa fechada, sem luz à noite'], a=[('primavera', .3, .6, 3.4, 3)]),
'e14': dict(f=('mureta com grade', 1.6, 'tijolo e ferro', '#8f5a45', None), g=G('de abrir, grade, duas folhas', 2.6, cor='#e8e6de', na_casa=True), p=('grade', '#e8e6de'), casa=('térrea com varanda', 1957, 'reboco e tijolinho', '#dcd2bb', 'duas águas, telha francesa', '#5b3b2a'), est=.4, j='varanda com piso de ladrilho, rede e filtro de barro', det=['Tor antigo na garagem apertada', 'gaiola vazia', 'vaso no degrau'], a=[]),
'e15': dict(f=('muro', 2.6, 'reboco liso', '#77736b', 'cerca elétrica de 6 fios e concertina'), g=G('deslizante de chapa', 4.8, cor='#2d3032'), p=('chapa com câmera', '#2d3032'), casa=('sobrado caixote', 2004, 'massa e vidro', '#d5d2ca', 'platibanda', '#2d3032'), est=.1, j='duas vagas cobertas por pergolado metálico', det=['placa de vigilância inventada', 'carregador de carro elétrico', 'cachorro grande que late'], a=[('palmeira-fênix', .12, 3.0, 4.5, 3.2)]),
'e16': dict(f=('muro', 2.2, 'pedra moledo', '#8d8577', 'hera por cima'), g=G('basculante de madeira', 2.9, cor='#6f4e33', na_casa=True), p=('madeira com ferragem preta', '#6f4e33'), casa=('térrea modernista', 1959, 'pedra, madeira e vidro', '#d9d4c6', 'laje com beiral reto', '#2a2320'), est=.2, j='jardim de folha grande: costela-de-adão, guaimbê', det=['cobogó de cerâmica', 'luminária globo', 'painel de azulejo abstrato, desenho nosso'], a=[('jacarandá-mimoso', .5, 27, 11, 9)]),
'e17': dict(f=('grade alta', 2.2, 'ferro quadrado', '#1f2224', None), g=G('deslizante de grade', 2.8, cor='#1f2224'), p=('grade', '#1f2224'), casa=('sobrado de vila reformado', 1951, 'reboco', '#6f8a8f', 'telha portuguesa', '#f2efe7'), est=.25, j='uma vaga em paralelepípedo', det=['prancha de surfe na parede', 'horta em caixote'], a=[('pitangueira', .15, 4.6, 3, 2.4)]),
'e18': dict(f=('muro', 2.0, 'reboco pintado', '#d9a441', None), g=G('de abrir, chapa', 2.6, cor='#2f6b57'), p=('chapa', '#2f6b57'), casa=('sobrado de escola de música', 1950, 'reboco', '#e9dcc0', 'telha francesa', '#2f6b57'), est=.35, j='vaga que virou espera, com banco', det=['som de violão às tardes', 'cartaz de aula na janela', 'capa de instrumento no corredor'], a=[]),
'e19': dict(f=('sem muro, corredor de acesso', 0, 'portão no alinhamento', '#4a4d4e', None), g=G('deslizante estreito de grade', 2.4, cor='#4a4d4e'), p=None, casa=('térrea de fundo', 1965, 'reboco', '#d2cabb', 'duas águas', '#8a4b3a'), est=.45, j='corredor de 12 m até a casa, com pedra e mato no meio', det=['porta de pedestre dentro do portão', 'três caixas de correio', 'moto no corredor'], a=[('goiabeira', .5, 9, 4, 3.5)])}
EL = {e['id']: e for e in B['lotes']}; GERAL = [m for m in B['mobilia'] if S0-6 < m['z']+0 < S1 and m['z'] > 212]; ERR = []; L = []
rua = B['ruas'][0]; EIX = np.array([[p[0], p[2]] if len(p) > 3 else [p[0], p[1]] for p in rua['eixo']], float)
ESP = {'calcada': [('resedá', 'cabe em calçada de 1,4 a 1,7 m'), ('falsa-murta', 'copa redonda, podada para o fio'), ('aroeira-salsa', 'galho que pende'), ('ipê-amarelo', 'pelado e florido em agosto')]}
for k, t in T.items():
    e = EL[k]; a, b = (np.array(p, float) for p in e['frente']); W = float(np.hypot(*(b-a))); u = (b-a)/W; cc = np.mean(np.array(e['contorno'], float), 0); n = np.array([-u[1], u[0]]); n = n if (cc-a)@n > 0 else -n
    ya, yb = e['piso_y']; P = lambda s, v=0: [round(float(q), 2) for q in a+u*s+n*v]; Y = lambda s: round(ya+(yb-ya)*s/W, 2); r = (e.get('casa') or {}).get('recuo_m') or 0
    obst = [float((np.array([m['x'], m['z']])-a)@u) for m in GERAL if abs((np.array([m['x'], m['z']])-a)@n) < 2.6]; folga = lambda s0, s1: min([max(s0-o, o-s1) for o in obst] or [9])
    pil, port = .25, []; g = t['g']; wp = .9; ops = []
    if g:
        w = min(g['larg'], W-(.0 if k == 'e19' else wp+3*pil)); c = [(folga(s, s+w), s) for s in ([pil, W-pil-w] if k != 'e19' else [(W-w)/2])]; fo, s = max(c, key=lambda q: (round(min(q[0], 1.2), 1), -q[1])); ops.append(('garagem', s, w, g))
        if fo < .6: ERR.append((k, 'portão a menos de 60 cm de poste ou árvore', round(fo, 2)))
        if e['vagas'] == 0 and not g.get('na_casa'): ERR.append((k, 'garagem sem vaga medida'))
    if t['p']:
        if ops: s, w = ops[0][1], ops[0][2]; s2 = s+w+pil if s < W/2 and s+w+pil+wp <= W-pil+.01 else s-pil-wp
        else: s2 = max(((folga(q, q+wp), q) for q in (pil+.3, W-pil-wp-.3)), key=lambda q: round(min(q[0], .8), 1))[1]
        if s2 < 0 or s2+wp > W: ERR.append((k, 'portão de pedestre não cabe'))
        ops.append(('pedestre', s2, wp, dict(tipo=t['p'][0], cor=t['p'][1])))
    ops.sort(key=lambda o: o[1]); H = t['f'][1]; seg = []; s = 0
    for o in ops+[('fim', W, 0, None)]:
        if o[1]-s > .05 and H: # muro em degrau quando a rua sobe
            nd = max(1, round(abs(Y(o[1])-Y(s))/.25)); 
            for i in range(nd): p0, p1 = s+(o[1]-s)*i/nd, s+(o[1]-s)*(i+1)/nd; seg.append(dict(de=P(p0), ate=P(p1), base_y=[Y(p0), Y(p1)], topo_y=round(max(Y(p0), Y(p1))+H, 2), esp=.15))
        s = o[1]+o[2]
    for tp, s, w, q in ops: port.append(dict(papel=tp, de=P(s), ate=P(s+w), larg=round(w, 2), alt=round(max(2.1 if tp == 'pedestre' else 2.3, min(H, 2.6)) if H >= 1.8 or tp == 'garagem' else max(H, 1.0), 2), base_y=max(Y(s), Y(s+w)), **{x: y for x, y in q.items() if x not in ('larg', 'na_casa')}, **(dict(carro='entra na casa: porta de garagem na fachada, a faixa da frente não cabe carro' if q.get('na_casa') else 'para no recuo', guia_rebaixada=dict(de=P(s-.3), ate=P(s+w+.3))) if tp == 'garagem' else {})))
    d = k[0] == 'd'; fundo = -4.0 if d else 2.5; arv = []
    for nome, uu, v, h, copa in t['a']:
        v2 = min(v, e['fundo']-1); q0 = np.array(P(uu*W, v2)); casa_ = unary_union([Polygon(c).buffer(0) for c in e['casa']['contornos']]); lote_ = Polygon(e['contorno']).buffer(-.45); m_ = .9 if v > 6 else .35
        op = [(math.hypot(dx, dz), dx, dz) for dx in np.arange(-9, 9.1, .3) for dz in np.arange(-9, 9.1, .3) if lote_.contains(Point(q0[0]+dx, q0[1]+dz)) and casa_.distance(Point(q0[0]+dx, q0[1]+dz)) >= m_ and (v > 6 or (np.array([q0[0]+dx, q0[1]+dz])-a)@n < 6)]
        if not op: ERR.append((k, 'árvore sem lugar', nome)); continue
        _, dx, dz = min(op); q0 = q0+[dx, dz]; uu, v2 = float((q0-a)@u)/W, float((q0-a)@n); base = Y(uu*W)+(fundo*max(0, v2-max(r, 2))/max(1, e['fundo']-r) if v2 > 6 else .1); arv.append(dict(especie=nome, em=P(uu*W, v2), y=round(base, 2), altura_m=h, copa_m=copa, onde='quintal' if v2 > 6 else 'frente'))
    L.append(dict(id=k, numero_jogo=e['numero_jogo'], lado=e['lado'], frente=e['frente'], piso_y=e['piso_y'], testada_m=e['testada_m'], fundo_m=e['fundo'], terreno_m2=e['terreno_m2'], contorno=e['contorno'], recuo_m=r, casa=dict(contornos=e['casa']['contornos'], altura_m=e['altura_m'], andares=e['andares'], estilo=t['casa'][0], ano=t['casa'][1], parede=t['casa'][2], cor=t['casa'][3], telhado=t['casa'][4], esquadria=t['casa'][5], geminada=k in ('d27', 'd28')), vagas=e['vagas'], quintal_m=e['quintal_m'], estado=t['est'],
      muro=dict(tipo=t['f'][0], altura_m=H, material=t['f'][2], cor=t['f'][3], topo=t['f'][4], trechos=seg), portoes=port, jardim=t['j'], arvores=arv, detalhes=t['det'], terreno=dict(fundo_em_relacao_a_rua_m=fundo, como='o fundo desce: a casa fica no nível da rua e tem escada ou andar de baixo atrás' if d else 'o fundo sobe: muro de arrimo e escada no quintal', base='lido a olho nas curvas de 1 m'), luz_noite='apagada' if k == 'e13' else 'sala e um quarto até 23h; luz com sensor no portão' if H >= 2.4 else 'sala até 22h30, varanda acesa'))
M = []
for i, m in enumerate(GERAL):
    m = dict(m)
    if m['tipo'] == 'arvore': q = ESP['calcada'][i % 4]; po = m['porte']; m.update(especie=q[0], altura_m=round(2.6+5*po, 1), copa_m=round(2+4*po, 1), nota=q[1], canteiro=[.6, .6], base='posição e tamanho do cadastro; espécie nossa')
    M.append(m)
for m in B['rotatoria']['entorno']: M.append(dict(m, base='cadastro'))
sai = dict(formato='obra-1 + casa-1', sobre='Trecho residencial da próxima fase: 18 casas, 74 m de rua em curva, até a rotatória. Mesmos eixos do rua-frontino-guimaraes.json: z anda pela rua, x para a esquerda de quem anda, y para cima.',
 licenca='Dados: GeoSampa, Prefeitura de São Paulo, CC BY-SA 4.0; este arquivo segue a mesma licença.',
 privacidade='Aqui mora gente. Terreno e volume são do mapa público; muro, portão, cor, jardim, árvore de quintal, detalhe e hábito são inventados e não descrevem a casa que existe ali. numero_jogo é inventado. Sugestão: dar nome inventado à rua no jogo. Não procurar foto das casas.',
 medido=['eixo e largura da rua', 'altura do chão', 'frente, contorno e área do terreno', 'recuo, contorno e altura da casa', 'poste', 'árvore de calçada: posição e porte'], nosso=['muro, portão, guia rebaixada', 'estilo, ano, cor, telhado', 'jardim e árvore do terreno', 'espécie da árvore de calçada', 'detalhes e luz'],
 trecho=dict(s=[S0, S1], usar='ruas, rotatoria, relevo e fundos do rua-frontino-guimaraes.json; aqui só o que muda'), rua=dict(largura='pista de uns 6,5 m, calçada de 1,4 a 1,9 m', piso='asfalto velho com remendo; guia de concreto', calcada='cada casa fez a sua: cimento, caquinho, ladrilho de 9 quadrados, pedra; emenda na divisa', fio='poste de um lado, fio até cada casa', vizinhanca='carro parado dos dois lados, vigia de bicicleta à noite, pardal e bem-te-vi, caminhão de lixo de noite em dias alternados'), casas=L, mobilia=M, rotatoria=B['rotatoria'])
for l in L:                                  # confere: portão e muro fecham a frente; tronco longe do carro
    tot = sum(math.dist(q['de'], q['ate']) for q in l['muro']['trechos']+l['portoes']); w = math.dist(*l['frente'])
    if l['muro']['altura_m'] and abs(tot-w) > .3: ERR.append((l['id'], 'frente não fecha', round(tot, 2), round(w, 2)))
    for g in l['portoes']:
        for t in l['arvores']:
            if g['papel'] == 'garagem' and l['vagas'] and math.dist(t['em'], np.mean([g['de'], g['ate']], 0)) < g['larg']/2+.4: ERR.append((l['id'], 'árvore na vaga', t['especie']))
json.dump(sai, open('../dados/rua-casas-fase2.json', 'w'), ensure_ascii=False, indent=1); print(len(L), 'casas', 'ERROS', ERR, len(M))
# ---------- desenho: planta e as duas fachadas de rua ----------
F = lambda n: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', n); K = 15; pts = np.array([p for c in L for p in c['contorno']]+[[38, 304]]); x0, z0 = pts.min(0)-2; x1, z1 = pts.max(0)+2
WP, HP = int((z1-z0)*K), int((x1-x0)*K); im = Image.new('RGB', (WP, HP), '#eceae4'); d = ImageDraw.Draw(im); p = lambda q: ((q[1]-z0)*K, (x1-q[0])*K)
eix = [p(q) for q in EIX if q[1] > 205]; d.line(eix, fill='#cfcdc6', width=int(9.8*K), joint='curve'); d.line(eix, fill='#8d8d8d', width=int(6.6*K), joint='curve'); c = B['rotatoria']; q = p(c['centro']); 
for R_, col in ((13.6, '#cfcdc6'), (12, '#8d8d8d'), (3.6, '#8fb573')): d.ellipse([q[0]-R_*K, q[1]-R_*K, q[0]+R_*K, q[1]+R_*K], fill=col)
for l in L:
    d.polygon([p(q) for q in l['contorno']], fill='#dfe5d2', outline='#777')
    for q in l['casa']['contornos']: d.polygon([p(v) for v in q], fill=l['casa']['cor'], outline='#444')
    for s in l['muro']['trechos']: d.line([p(s['de']), p(s['ate'])], fill='#222', width=6)
    for g in l['portoes']: d.line([p(g['de']), p(g['ate'])], fill='#d0342c' if g['papel'] == 'garagem' else '#1f6fd0', width=7)
    for a in l['arvores']: q = p(a['em']); r = a['copa_m']/2*K; d.ellipse([q[0]-r, q[1]-r, q[0]+r, q[1]+r], outline='#2f7a35', width=3)
    q = p(np.mean(l['casa']['contornos'][0], 0)); d.text((q[0]-14, q[1]-10), l['id'], fill='#111', font=F(18))
for m in M: q = p((m['x'], m['z'])); r = m.get('copa_m', 3)/2*K if m['tipo'] == 'arvore' else 6; d.ellipse([q[0]-r, q[1]-r, q[0]+r, q[1]+r], fill='#7fb06a' if m['tipo'] == 'arvore' else '#e02020', outline='#222')
E = 26
def corrida(ids):
    W = sum(next(l for l in L if l['id'] == i)['testada_m'] for i in ids); o = Image.new('RGB', (int(W*E)+40, 12*E), '#cfe0ea'); dd = ImageDraw.Draw(o); x = 20; g0 = o.height-1.2*E; dd.rectangle([0, g0, o.width, o.height], fill='#a9a7a0'); cam = []
    for i in ids:
        l = next(v for v in L if v['id'] == i); w = l['testada_m']; a = np.array(l['frente'][0], float); b = np.array(l['frente'][1], float); u = (b-a)/np.hypot(*(b-a)); esq = i[0] == 'e'; U = lambda q: (lambda s: s if esq else w-s)(float((np.array(q)-a)@u))   # visto da rua
        n = np.array([-u[1], u[0]]); n = n if (np.mean(np.array(l['contorno'], float), 0)-a)@n > 0 else -n; vs = [U(q) for c in l['casa']['contornos'] for q in c if (np.array(q)-a)@n < l['recuo_m']+9]; c0, c1 = max(0, min(vs)), min(w, max(vs)); H = l['casa']['altura_m']; X = lambda s: x+s*E; Yy = lambda h: g0-h*E
        for t in l['arvores']:
            if t['onde'] == 'quintal': s = U(t['em']); r = t['copa_m']/2; dd.ellipse([X(s-r), Yy(t['altura_m']-1), X(s+r), Yy(t['altura_m']-1-2*r*.8)], fill='#6f9a62')
        tel = 'platibanda' not in l['casa']['telhado'] and 'laje' not in l['casa']['telhado']; hb = H-max(.5, min(1.4, H-2.5*l['casa']['andares'])) if tel else H; dd.rectangle([X(c0), Yy(hb), X(c1), g0], fill=l['casa']['cor'], outline='#555')
        if tel: dd.polygon([(X(c0-.3), Yy(hb)), (X(c1+.3), Yy(hb)), (X(c1-(c1-c0)*.22), Yy(H)), (X(c0+(c1-c0)*.22), Yy(H))], fill='#a5583c', outline='#5d2f20')
        for an in range(l['casa']['andares']):
            nj = max(1, int((c1-c0)/2.6))
            for j in range(nj): s = c0+(c1-c0)*(j+.5)/nj; y = 1+an*2.8; dd.rectangle([X(s-.65), Yy(min(y+1.2, hb-.15)), X(s+.65), Yy(y)], fill='#3d4a55', outline=l['casa']['esquadria'], width=3)
        for t in l['muro']['trechos']: s0, s1 = sorted((U(t['de']), U(t['ate']))); gr = 'grade' in l['muro']['tipo']; h = l['muro']['altura_m']; hm = .6 if 'mureta' in l['muro']['tipo'] else 0 if gr else h; dd.rectangle([X(s0), Yy(hm), X(s1), g0], fill=l['muro']['cor'], outline='#444'); [dd.line([X(s), Yy(h), X(s), Yy(hm)], fill='#33383a', width=2) for s in np.arange(s0, s1, .14) if gr]
        if l['muro']['topo'] and 'elétrica' in l['muro']['topo']: [dd.line([X(0), Yy(l['muro']['altura_m']+.15*q), X(w), Yy(l['muro']['altura_m']+.15*q)], fill='#555') for q in range(1, 5)]
        for t in l['portoes']:
            s0, s1 = sorted((U(t['de']), U(t['ate']))); gr = 'grade' in t['tipo'] and 'chapa' not in t['tipo']
            if gr: dd.rectangle([X(s0), Yy(t['alt']), X(s1), g0], outline=t['cor'], width=4); [dd.line([X(s), Yy(t['alt']), X(s), g0], fill=t['cor'], width=2) for s in np.arange(s0, s1, .15)]
            else: dd.rectangle([X(s0), Yy(t['alt']), X(s1), g0], fill=t['cor'], outline='#111', width=2)
        for t in l['arvores']:
            if t['onde'] == 'frente': s = U(t['em']); r = t['copa_m']/2; dd.ellipse([X(s-r), Yy(t['altura_m']), X(s+r), Yy(max(1, t['altura_m']-1.8*r))], fill='#5d8f4f', outline='#2c4a26')
        dd.line([X(0), g0, X(0), Yy(.0)-6], fill='#d00', width=2); dd.text((X(w/2)-14, g0+6), i, fill='#111', font=F(18)); x += w*E
    return o
f1 = corrida(['e%02d' % i for i in range(13, 20)]); f2 = corrida(['d%02d' % i for i in range(32, 21, -1)]); W = max(im.width, f1.width, f2.width); o = Image.new('RGB', (W, im.height+f1.height+f2.height+80), '#ffffff'); y = 0
for f, t in ((im, 'Planta. Preto: muro. Vermelho: garagem. Azul: pedestre. Verde: árvore. Terreno, casa, poste e árvore de calçada: GeoSampa / Prefeitura de São Paulo, CC BY-SA 4.0'), (f1, 'Lado de cima (e13 a e19), visto da rua. Fachada, muro e portão: criação nossa'), (f2, 'Lado de baixo (d32 a d22), visto da rua')): o.paste(f, (0, y)); ImageDraw.Draw(o).text((10, y+f.height+2), t, fill='#111', font=F(17)); y += f.height+26
o.save('../dados/planta-rua-casas-fase2.png'); print(o.size)
