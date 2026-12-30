# Gera a receita da Fatia 1: fatia1.json, as duas folhas do portão com dobradiça e o chão da rua cortado onde a fileira entra.
#   python campo/unreal/fatia1/receita.py        (qualquer PC, sem Unreal)
import sys, os, json, math, struct
A = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(A, '..', 'ferramentas')); import importa_trecho as I
P = I.PRONTOS; R4 = 'base/conjunto-rua-4'
# ONDE A CASA ENTRA. No lote 77 (como diz o bloco.json) as casas 17 e 18 caem na Rua do Meio. No 94 cabem as seis, e a horta da 13 cai na esquina.
LOTE = 94; ANCORAS = {94: ((111.146, 10.5, -194.62), 14.0), 77: ((117.446, 10.5, -184.648), 194.0)}; ANCORA, GIRO = ANCORAS[LOTE]
SALA = (.075, .1, -.15)                                  # encaixe da sala dentro da frente
RECORTE = [((-7.83, 0.), (18.42, 6.6)), ((-7.83, -8.3), (-3.78, 0.))]      # chão que a fileira traz, no espaço dela (x, z)
g = math.radians(GIRO); QG = (0, math.sin(g/2), 0, math.cos(g/2)); mundo = lambda p: tuple(a+b for a, b in zip(I.aplica(I.mat(QG), (0, 0, 0), p), ANCORA)); local = lambda p: I.aplica(I.mat((0, -QG[1], 0, QG[3])), (0, 0, 0), tuple(a-b for a, b in zip(p, ANCORA)))

def le(gl, i):
    n = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4}[gl.j['accessors'][i]['type']]; v = gl._ler(i); a = gl.j['accessors'][i]; k = {5121: 255., 5123: 65535.}.get(a['componentType'], 1.) if a.get('normalized') else 1.; return [tuple(x/k for x in v[j:j+n]) for j in range(0, len(v), n)]
def grava(nome, nos, base):                              # nos: [(nome, translação, [(material, {atributo: [tuplas]}, índices)])]. Materiais e texturas são os do arquivo de origem
    b = bytearray(); V, C, M, N = [], [], [], []; mats = []
    def poe(fmt, dados, tipo, comp, extra={}):
        while len(b) % 4: b.append(0)
        o = len(b); chato = [x for t in dados for x in (t if isinstance(t, tuple) else (t,))]; b.extend(struct.pack('<%d%s' % (len(chato), fmt), *chato)); V.append(dict(buffer=0, byteOffset=o, byteLength=len(b)-o)); C.append(dict(bufferView=len(V)-1, componentType=comp, count=len(dados), type=tipo, **extra)); return len(C)-1
    for no, t, ps in nos:
        pr = []
        for mt, at, ix in ps:
            if not ix: continue
            if mt not in mats: mats.append(mt)
            d = {}
            for k, v in at.items(): d[k] = poe('f', v, 'VEC%d' % len(v[0]), 5126, dict(min=[min(x[i] for x in v) for i in range(3)], max=[max(x[i] for x in v) for i in range(3)]) if k == 'POSITION' else {})
            pr.append(dict(attributes=d, indices=poe('I', ix, 'SCALAR', 5125), material=mats.index(mt)))
        if pr: M.append(dict(name=no, primitives=pr)); N.append(dict(name=no, mesh=len(M)-1, translation=list(t)))
    j = base.j; im = []; tx = []; ms = []
    def tex(o):
        t = j['textures'][o['index']]; u = os.path.relpath(os.path.normpath(os.path.join(os.path.dirname(base.f), j['images'][t['source']]['uri'])), A).replace(os.sep, '/')
        if u not in im: im.append(u); tx.append(dict(sampler=0, source=len(im)-1))
        return {**o, 'index': im.index(u)}
    def anda(o): return tex(o) if isinstance(o, dict) and 'index' in o else {k: anda(v) for k, v in o.items()} if isinstance(o, dict) else o
    for m in mats: ms.append(anda(json.loads(json.dumps(j['materials'][m]))))
    json.dump(dict(asset=dict(version='2.0', generator='campo/unreal/fatia1/receita.py'), scene=0, scenes=[dict(nodes=list(range(len(N))))], nodes=N, meshes=M, materials=ms, textures=tx, images=[dict(uri=u) for u in im], samplers=[dict(wrapS=10497, wrapT=10497)], accessors=C, bufferViews=V, buffers=[dict(uri=nome+'.bin', byteLength=len(b))], **{k: j[k] for k in ('extensionsUsed',) if k in j}), open(os.path.join(A, nome+'.gltf'), 'w')); open(os.path.join(A, nome+'.bin'), 'wb').write(b)

# ---------- o portão: uma malha com as duas folhas abertas -> duas folhas fechadas, cada uma com a dobradiça no zero
FOLHAS = [dict(no='portao_esq', x=.975, giro=1.52), dict(no='portao_dir', x=2.625, giro=-1.50)]
def portao():
    G = I.Gltf(P+'/palmeiral-frente/pecas.gltf'); o = G.nos['portao']; z = None; sai = []
    pr = [(p['material'], {k: le(G, a) for k, a in p['attributes'].items()}, list(G._ler(p['indices']))) for p in G.prims('portao')]; zs = [v[2] for _, a, _ in pr for v in a['POSITION']]; z = -YM()-.02
    for f in FOLHAS:
        piv = (f['x'], 0., z); f['pivo'] = piv; m = I.mat((0, math.sin(-f['giro']/2), 0, math.cos(f['giro']/2))); ps = []
        for mt, at, ix in pr:
            mapa = {}; N = {k: [] for k in at}; X = []
            for t in range(0, len(ix), 3):
                if (sum(at['POSITION'][i][0] for i in ix[t:t+3])/3 < 1.8) != (f['x'] < 1.8): continue
                for i in ix[t:t+3]:
                    if i not in mapa:
                        mapa[i] = len(mapa)
                        for k, v in at.items(): w = v[i]; N[k].append(I.aplica(m, (0, 0, 0), tuple(a-b for a, b in zip(w, piv))) if k == 'POSITION' else I.aplica(m, (0, 0, 0), w) if k == 'NORMAL' else I.aplica(m, (0, 0, 0), w[:3])+(w[3],) if k == 'TANGENT' else w)
                    X.append(mapa[i])
            ps.append((mt, N, X))
        sai.append((f['no'], piv, ps))
    grava('portao', sai, G); return z
def YM():
    import re; t = open(os.path.join(I.RAIZ, '..', 'obra', 'palmeiral', 'frente', 'monta.py')).read()+open(os.path.join(I.RAIZ, '..', 'obra', 'palmeiral', 'frente', 'parede.py')).read(); m = re.search(r'\bYM\s*=\s*(-?[\d.]+)', t) or re.search(r'YM\s*,?.*?=\s*(-?\d\.\d+)', t); return float(m.group(1))

# ---------- o chão da rua, com o buraco da fileira. Corta triângulo por triângulo: base e detalhe não dividem o mesmo lugar
def chao():
    G = I.Gltf(P+'/'+R4+'/chao.gltf'); nos = []; antes = depois = 0
    for n, o in G.nos.items():
        ps = []
        for p in G.prims(n):
            at = {k: le(G, a) for k, a in p['attributes'].items()}; ks = list(at); ix = G._ler(p['indices']); N = {k: [] for k in ks}; X = []
            for t in range(0, len(ix), 3):
                pol = []
                for i in ix[t:t+3]: w = tuple(a+b for a, b in zip(at['POSITION'][i], o['t'])); l = local(w); pol.append(((l[0], l[2]), tuple(x for k in ks for x in at[k][i])))
                antes += 1; resto = [pol]
                for (x0, z0), (x1, z1) in RECORTE: resto = [q for r in resto for q in fora(r, x0, z0, x1, z1)]
                for q in resto:
                    b = len(N['POSITION'])
                    for _, v in q:
                        c = 0
                        for k in ks: d = len(at[k][0]); N[k].append(tuple(v[c:c+d])); c += d
                    for k in range(1, len(q)-1): X += [b, b+k, b+k+1]; depois += 1
            ps.append((p['material'], N, X))
        nos.append((n, o['t'], ps))
    grava('chao', nos, G); return antes, depois
def fora(pol, x0, z0, x1, z1):                           # polígono convexo menos retângulo = até quatro pedaços convexos
    sai = []; r = pol
    for eixo, lim, s in ((0, x0, 1), (0, x1, -1), (1, z0, 1), (1, z1, -1)):
        d = lambda v: s*(v[0][eixo]-lim); dentro, f = [], []
        for a, b in zip(r, r[1:]+r[:1]):
            da, db = d(a), d(b); (dentro if da >= 0 else f).append(a)
            if (da >= 0) != (db >= 0): k = da/(da-db); m = (tuple(p+(q-p)*k for p, q in zip(a[0], b[0])), tuple(p+(q-p)*k for p, q in zip(a[1], b[1]))); dentro.append(m); f.append(m)
        if len(f) > 2: sai.append(f)
        r = dentro
        if len(r) < 3: return sai
    return sai

# ---------- a receita
def tudo():
    z = portao(); na, nd = chao(); c = json.load(open(P+'/palmeiral/casa.json', encoding='utf8')); casa = lambda p: tuple(a+b for a, b in zip(p, SALA)); G = I.Gltf(P+'/palmeiral-frente/porta.gltf')
    mv = []; IN = ['porta', 'geladeira', 'forno']
    for p in c['portas']:
        if p['tipo'] == 'ventilador': continue
        arq = 'palmeiral/'+p['arquivo'].replace('.gltf', ''); lj = []
        for s in p['leva_junto']:
            n = s.split(' (')[0]; lj.append(dict(id=n, qual='baixo' if 'de baixo' in s else 'cima' if 'de cima' in s else None))
        mv.append(dict(id=p['objeto'], pecas=[[arq, p['objeto']]]+([['palmeiral-frente/porta', 'porta_por_fora']] if p['objeto'] == 'porta_rua' else []), pivo=casa(p['pivo']), eixo=p['eixo'], abre=p['abre_graus'], comeca=p['aberta_no_inicio_graus'], leva_junto=lj, seg=1.1 if p['tipo'] == 'porta' and 'porta_' in p['objeto'] and 'gel' not in p['objeto'] else .8, passa=p['objeto'].startswith('porta_'), fecha_encaixa=p['tipo'] != 'forno'))
    mv.append(dict(id='portao', pecas=[['fatia1/portao', 'portao_esq']], pivo=FOLHAS[0]['pivo'], eixo=[0, 1, 0], abre=round(math.degrees(1.52), 1), comeca=0, leva_junto=[], seg=1.4, passa=True, fecha_encaixa=True, par=dict(pecas=[['fatia1/portao', 'portao_dir']], pivo=FOLHAS[1]['pivo'], abre=round(math.degrees(-1.50), 1))))
    for m in mv:                                         # a mão pega na ponta da folha, longe da dobradiça
        for x in [m]+([m['par']] if 'par' in m else []):
            arq, no = x['pecas'][0]; gl = I.Gltf(os.path.join(A, 'portao.gltf') if arq.startswith('fatia1/') else P+'/'+arq+'.gltf'); lo, hi = gl.caixa(no); e = 0 if max(-lo[0], hi[0]) > max(-lo[2], hi[2]) else 2; w = lo[e] if -lo[e] > hi[e] else hi[e]; alt = min(max(1.0-x['pivo'][1]%2.7, lo[1]+.1), hi[1]-.08) if m['id'] != 'forno' else hi[1]; q = [0, alt, 0]; q[e] = w*.92; x['mao'] = [round(v, 4) for v in q] if m['id'] != 'forno' else [round((lo[0]+hi[0])/2, 4), round(alt, 4), 0]; x['folha'] = [0, 0, 0]; x['folha'][e] = round(w, 4)
    int_ = [('sala', (1.22, 1.10, -.007), ['meio', 'mesa']), ('cozinha', (1.32, 1.12, -4.906), ['pia']), ('quintal', (1.27, 1.45, -7.994), ['quintal']), ('quarto', (2.493, 3.80, -3.10), ['quarto', 'quarto_quente']), ('corredor', (1.90, 3.80, -4.994), ['corredor', 'corredor_quente', 'banheiro']), ('fundos', (2.16, 3.80, -5.156), ['fundos']), ('tv', (.19, .81, -1.85), ['tv']), ('abajur', (.147, 3.6413, -.064), ['abajur'])]
    J = dict(leia='Receita da Fatia 1. Metros, eixos do glTF (Y para cima). "ancora" põe a frente e a fileira no mundo da planta; a sala soma "sala" antes. Gerada por receita.py: não edite, mude lá.', lote=LOTE, ancora=dict(pos=ANCORA, giro=GIRO, pos_cm=I.ue(ANCORA), quat_ue=I.ue_quat(QG)), sala=SALA,
        ordem=[dict(pasta='fatia1', arquivos=['chao'], espaco='planta', nota='no lugar do chao.gltf de '+R4), dict(pasta=R4, arquivos=['predios', 'rua', 'mata', 'colisao'], espaco='planta', nota='colisao: caixas UCX, invisíveis, bloqueiam'), dict(pasta='palmeiral-frente', arquivos=['parede', 'porta', 'janela_cima', 'pecas', 'roupa', 'plantas', 'soltos', 'luz'], espaco='ancora'), dict(pasta='fatia1', arquivos=['portao'], espaco='ancora'), dict(pasta='palmeiral-fileira', arquivos=['casas', 'chao', 'esquadrias', 'fios', 'grades', 'luz', 'panos', 'pecas', 'plantas', 'telhados', 'vidros'], espaco='ancora'), dict(pasta='palmeiral-fileira-2', arquivos=['casas', 'chao', 'esquadrias', 'feira', 'fibra', 'fios', 'horta', 'luz', 'panos', 'pecas', 'plantas', 'telhados', 'vidros'], espaco='ancora'), dict(pasta='palmeiral', arquivos=['casca', 'escada', 'moveis', 'mexem', 'cima_casca', 'cima_moveis', 'cima_mexem', 'quintal_casca', 'quintal_moveis'], espaco='sala', nota='soltos e luzes do casa.json, versão "antes"')],
        some={'palmeiral-frente': ['vizinha_esquerda', 'vizinho_direita', 'vidro_vizinhos', 'telhado', 'portao', 'chao', 'vizinhanca'], 'palmeiral-fileira': ['vizinhanca'], R4: ['sobrado_%03d' % n for n in (range(93, 99) if LOTE == 94 else range(74, 79))]}, some_colisao=['UCX_sobrado_%03d' % n for n in (range(93, 99) if LOTE == 94 else range(74, 79))],
        copia=[dict(de=[R4+'/predios', 'sobrado_079'], anda=[-7.18, 0., 1.79], por='a base guardava o lote 77 só com fundo; sem isto sobra um buraco do outro lado da rua')] if LOTE == 94 else [], colisao=dict(caixas='palmeiral/casa.json, bloco "colisao" (73 caixas)', malha=['palmeiral-frente', 'palmeiral-fileira', 'palmeiral-fileira-2', 'fatia1'], sem=['plantas', 'panos', 'fios', 'roupa', 'vidros', 'luz', 'palmeiral (as caixas já bloqueiam)']),
        versao='antes', nao_ligar=['poste_da_rua', 'poste_no_quarto'], comeca=dict(pos=casa((1.95, 2.7, -.75)), olha=[0, 0, -1], nota='ao lado da cama, de pé'), esquina=[-7.0, 0., 4.6],
        abre=mv, interruptores=[dict(id=i, pos=casa(p), luzes=l) for i, p, l in int_], luzes=[dict(l, pos=casa(l['pos'])) for l in c['luzes']])
    json.dump(J, open(os.path.join(A, 'fatia1.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1); print('chão: %d triângulos viram %d; portão em z %.3f; lote %d' % (na, nd, z, LOTE)); return J
if __name__ == '__main__': tudo()
