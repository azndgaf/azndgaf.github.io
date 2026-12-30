# Fatia 1, "sair de casa": da cama até a esquina, montada inteira na Unreal 5.9. Um comando, nenhuma peça arrastada à mão. Guia: montar_fatia1.md
#   No editor (Output Log, em Cmd):   py "D:/.../campo/unreal/montar_fatia1.py"
#   Outros:   ... luz 1|2|3    ... versao antes|depois    ... gama 1.0    ... jogar | parar    ... sempre | nunca    ... desfaz
#   Em qualquer PC, sem Unreal:       python campo/unreal/montar_fatia1.py confere
# Dev: importação, material, colisão, luz e o que faltou. Sistemas: receita (fatia1/fatia1.json) e interação (fatia1/interacao.py), ligada no fim.
# Usa ferramentas/importa_trecho.py, que já rodou no PC. Rodar de novo não duplica: só importa o que mudou e põe no lugar o que saiu.
import sys, os, json, math, re, struct, hashlib, array, time, shutil
try: import unreal
except ImportError: unreal = None
try: AQUI = os.path.dirname(os.path.abspath(__file__))
except NameError: AQUI = os.path.dirname(os.path.abspath(sys.argv[0]))
for _d in ('ferramentas', 'fatia1'):
    if os.path.join(AQUI, _d) not in sys.path: sys.path.insert(0, os.path.join(AQUI, _d))
if unreal: [sys.modules.pop(m, None) for m in ('importa_trecho', 'interacao', 'corpo_dele')]      # depois de um git pull vale o arquivo novo, não o que o editor guardou
import importa_trecho as I, interacao as X, corpo_dele as CD
PRONTOS = os.path.join(AQUI, 'prontos'); JOGO = '/Game/Fatia1'; MAPA = JOGO+'/Fatia1'; TRECHO = 'fatia1'
BASE = 'base/conjunto-rua-4'

# ------------------------------------------------------------------ o que o PC pode querer mudar
ESCOLHAS = dict(
    versao='antes',             # antes ou depois dela chegar
    luz=1,                      # 1 noite de chuva, 2 sol depois da chuva, 3 manhã de sol
    gama_do_vertice=2.2,        # se as paredes pintadas saírem escuras demais, 1.0
    textura_max=2048, textura_max_base=1024,
    modo_de_jogo=None,          # caminho do Blueprint do modo de jogo; None = procura no projeto
    fisica_nos_soltos=True)

# O lugar é o do fatia1.json (Sistemas), e os dois chegaram nele por conta própria. A fileira da Obra foi feita com a 13 e a esquina à ESQUERDA de quem olha da rua. No lote 77 da planta a esquina fica à DIREITA:
# ali as casas 16, 17 e 18 cairiam no meio da Rua do Meio. No lote 94, do outro lado da mesma rua, tudo encaixa. Os lotes trocam de casa.
LOTE, LOTE_VELHO = 'sobrado_094', 'sobrado_077'
FILEIRA = {'sobrado_093': 13, 'sobrado_094': 14, 'sobrado_095': 15, 'sobrado_096': 16, 'sobrado_097': 17, 'sobrado_098': 18}

# ------------------------------------------------------------------ conta (metros, Y para cima, como nos arquivos)
def qy(g): a = math.radians(g)/2; return (0., math.sin(a), 0., math.cos(a))
def qeixo(e, g): a = math.radians(g)/2; n = math.sqrt(sum(x*x for x in e)) or 1; s = math.sin(a)/n; return (e[0]*s, e[1]*s, e[2]*s, math.cos(a))
def gira(q, p): return I.aplica(I.mat(q), (0, 0, 0), p)
def conj(q): return (-q[0], -q[1], -q[2], q[3])
class Lugar:                                             # posição e giro; a composição é da esquerda para a direita, como pai e filho
    def __init__(s, t=(0, 0, 0), q=(0, 0, 0, 1)): s.t, s.q = tuple(t), tuple(q)
    def __mul__(s, o): return Lugar(s.p(o.t), I.qmul(s.q, o.q))
    def p(s, p): return tuple(a+b for a, b in zip(gira(s.q, p), s.t))
    def v(s, v): return gira(s.q, v)
    def inv(s): q = conj(s.q); return Lugar(tuple(-x for x in gira(q, s.t)), q)

def pasta_de(p): return os.path.join(AQUI, 'fatia1') if p == 'fatia1' else os.path.join(PRONTOS, *p.split('/'))
def arq_de(p, a): return os.path.join(pasta_de(p), a+'.gltf')
def le(*c): return json.load(open(os.path.join(PRONTOS, *c), encoding='utf8'))
def planta():
    P = {p['no']: Lugar(p['pos'], qy(p['giro'])) for p in le(BASE, 'bloco.json')['pecas'] if p['tipo'] == 'sobrado'}
    fora = P[LOTE]; e = le('palmeiral-frente', 'encaixe.json')['origem']; return P, fora, fora*Lugar(e)

# ------------------------------------------------------------------ a lista: o que entra, de onde, e o que cada peça é
NAO = {'palmeiral-frente': {'chao', 'vizinhanca', 'vizinhos', 'provisorio'}, 'palmeiral-fileira': {'vizinhanca'}, 'palmeiral-fileira-2': {'vizinhanca'}}
NAO_NO = {'telhado', 'portao'}                           # da palmeiral-frente: entram no lugar o telhado_14 da fileira-2 e as duas folhas de Sistemas
SO = {'fatia1': {'portao'}}                              # o chao.gltf dali não entra: o corte daqui também fecha o degrau com a Rua do Meio
ORDEM = ['palmeiral-frente', 'fatia1', 'palmeiral', 'palmeiral-fileira', 'palmeiral-fileira-2', BASE]
ATRAVESSA = re.compile(r'folha|planta|horta$|fio|pipa|toalha|rede_|avental|roupa|aceso|cortin|voal|varal|flamula|mato|arame|saia_chao|placa_horta|lona|quartos', re.I)
VIDRO = re.compile(r'vidro|fibra|agua', re.I)
SEM_TINTA = re.compile(r'^M_pm_|felpa|_rede$|camiseta|calca|_meia$|avental')      # nestes o vermelho do vértice é o quanto está preso, não é cor
FOLHA = re.compile(r'folha|voal|camiseta|felpa', re.I)
def peca(l, **k): l.append(dict(dict(pasta=None, arq=None, no=None, nome=None, lugar=Lugar(), esc=1., tipo='fixo', corta=None), **k))
def arquivos(pasta): return sorted(n[:-5] for n in os.listdir(pasta_de(pasta)) if n.endswith('.gltf') and n[:-5] not in NAO.get(pasta, ()) and n[:-5] in SO.get(pasta, (n[:-5],)) and n != 'colisao.gltf')
def lista(versao='antes'):
    P, FORA, DENTRO = planta(); L = []; C = le('palmeiral', 'casa.json'); mexe = {(a, no) for m in X.receita()['abre'] for x in [m]+([m['par']] if 'par' in m else []) for a, no in x['pecas']}
    for pasta in ORDEM[:-1]:
        G = DENTRO if pasta == 'palmeiral' else FORA
        for f in arquivos(pasta):
            if f in ('solto_coisas', 'solto_panos', 'solto_casinha', 'cima_solto', 'quintal_solto'): continue      # cada unidade tem lugar próprio no casa.json, logo abaixo
            for no, o in I.Gltf(arq_de(pasta, f)).nos.items():
                if pasta != 'palmeiral-frente' or no not in NAO_NO: peca(L, pasta=pasta, arq=f, no=no, lugar=G*Lugar(o['t'], o['q']), tipo='porta' if (pasta+'/'+f, no) in mexe else 'gira' if no == 'helice' else 'dentro' if pasta == 'palmeiral' else 'fixo')
    for s in C['soltos']:
        for i, u in enumerate(s['unidades']):
            if versao in u['quando']: peca(L, pasta='palmeiral', arq=s['arquivo'][:-5], no=s['malha'], nome='%s_%d' % (s['malha'], i), lugar=DENTRO*Lugar(u['pos'], u['quat']), esc=float(u.get('esc', 1)), tipo='solto', massa=s['massa_kg'], dorme=s['dorme_ate_tocar'], pano=s['pano'], material=s['material'], id=s['id'], nativo=u['pos'])
    # a base: a rua, os vizinhos de longe e o fundo das casas de perto
    CHAO = [((-7.83, 18.42), (0., 6.6)), ((-7.83, -3.78), (-8.3, 0.))]      # onde a Obra já fez chão: a base sai dali, senão os dois brigam na mesma altura
    for f in ('chao', 'predios', 'rua', 'mata'):
        for no, o in I.Gltf(arq_de(BASE, f)).nos.items():
            k = dict(pasta=BASE, arq=f, no=no, lugar=Lugar(o['t'], o['q']), esc=o['s'][0], tipo='base')
            if f == 'chao': k['corta'] = ('tira', FORA.inv()*Lugar(o['t']), CHAO)
            if no == LOTE: k['lugar'] = P[LOTE_VELHO]*P[LOTE].inv()*k['lugar']                              # a casa que estava aqui vai para o lote que ficou vazio
            elif no == LOTE_VELHO: k['corta'] = ('acima', P[no].inv()*Lugar(o['t']), 5.2); k['lugar'] = P[LOTE]*P[LOTE_VELHO].inv()*k['lugar']      # só o telhado de trás
            elif no in FILEIRA: k['corta'] = ('fundo', P[no].inv()*Lugar(o['t']), -8.12 if FILEIRA[no] == 13 else -1.25)
            peca(L, **k)
    for x in L: x['nome'] = x['nome'] or x['no']; x['chave'] = '%s/%s/%s' % (x['pasta'], x['arq'], x['nome'])
    return L

def caixas_da_casa(): D = planta()[2]; return [('casa_%02d_%s' % (i, c['nome']), D*Lugar(c['centro']), tuple(c['meio'])) for i, c in enumerate(le('palmeiral', 'casa.json')['colisao'])]      # quem põe no mapa é a interação
def caixas():                                            # as outras, simples e invisíveis: (nome, Lugar do centro, meio)
    P, FORA, DENTRO = planta(); r = []
    for no, n in FILEIRA.items():
        if n != 14: r.append(('casa_%d' % n, P[no]*Lugar((1.85, 2.75, -4.15 if n != 16 else -4.5)), (1.85, 2.75, 4.15 if n != 16 else 3.8)))      # a porta da 16 fica aberta: a caixa começa 70 cm para dentro
    r.append(('piso_de_seguranca_rua', FORA*Lugar((5.3, -.25, 3.3)), (13.2, .1, 3.35))); r.append(('piso_de_seguranca_canto', FORA*Lugar((-5.8, -.25, -4.15)), (2.05, .1, 4.15)))
    g = I.Gltf(arq_de(BASE, 'colisao')); velho = P[LOTE_VELHO]
    for no, o in g.nos.items():
        h = next((h for h in list(FILEIRA)+[LOTE_VELHO] if h in no), None)
        if h in FILEIRA and h != LOTE or h == LOTE_VELHO: continue
        S = P[h] if h else Lugar(o['t']); inv = S.inv()*Lugar(o['t']); lo, hi = I.caixa([inv.p(p) for x, y, z, _ in g.triangulos(no) for p in zip(x, y, z)]) if h or 'sobrado' not in no else (None, None)
        if lo is None: k = re.search(r'sobrado_\d+', no).group(0); S = P[k]; inv = S.inv()*Lugar(o['t']); lo, hi = I.caixa([inv.p(p) for x, y, z, _ in g.triangulos(no) for p in zip(x, y, z)])
        D = velho if h == LOTE else S; r.append((no[4:], D*Lugar(tuple((a+b)/2 for a, b in zip(lo, hi))), tuple((b-a)/2 for a, b in zip(lo, hi))))
    return r

def luzes():                                             # da rua: frente, vizinhos e postes. As 19 de dentro são da interação, que acende e apaga
    P, FORA, DENTRO = planta(); r = []
    e = le('palmeiral-frente', 'encaixe.json')['luz']; r.append(dict(nome=e['nome'], pos=FORA.p(e['pos']), lumens=e['lumens'], kelvin=e['kelvin'], tipo='PointLight', raio=e['raio_m'], liga='postes'))
    for d in ('palmeiral-fileira', 'palmeiral-fileira-2'):
        for l in le(d, 'encaixe.json')['luzes']: r.append(dict(nome=l['nome'], pos=FORA.p(l['pos']), lumens=l['lumens'], kelvin=l['kelvin'], tipo='PointLight', raio=l['raio_m'], liga='postes'))
    for i, l in enumerate(le(BASE, 'bloco.json')['luzes']): r.append(dict(nome='poste_%d' % i, pos=(l[0], l[1]-.15, l[2]), lumens=9000, kelvin=2700, tipo='SpotLight', raio=.12, cone=72, rumo=(0, -1, 0), liga='postes'))
    return r

CAMINHO = [(1.95, 2.7, -.75), (2.04, 2.7, -3.4), (2.04, 2.7, -4.3), (3.0, 2.7, -4.45), (3.0, 0, -.55), (2.66, 0, -.845), (1.45, 0, -.845), (.70, 0, -.845), (.70, 0, .2)]      # depois da porta segue por fora
CAMINHO_FORA = [(.78, 0, .5), (1.8, 0, 1.6), (1.8, 0, 3.4), (-5.0, 0, 5.2)]

TRES = {1: ('garoa', None, None), 2: ('sol_depois_da_chuva', 'verao-temporal.csv', 17*60+48), 3: ('manha', 'verao-limpo.csv', 9*60+36)}
def luz_do_dia(n):
    id, csv, minuto = TRES[n]; l = next(x for x in le('luz', 'horas.json')['luzes'] if x['id'] == id); fora = 0.; nuvem = 1.
    if csv:
        T = open(os.path.join(PRONTOS, 'luz', 'ceu', 'dia', csv), encoding='utf8').read().split('\n'); c = dict(zip(T[0].split(','), T[1+minuto].split(','))); fora = float(c['sol_fora_lux'])
        if float(c['sol_lux']): m = 1/max(math.sin(math.radians(float(c['sol_altura']))), .05); nuvem = min(1., float(c['sol_lux'])/(fora*.76**(m**.678)))      # quanto a nuvem segura; o ar quem tira é a própria Unreal
    A, h = math.radians(l['sol']['azimute']), l['sol']['altura']
    return dict(nome=l['nome'], hora=l['hora'], yaw=math.degrees(math.atan2(math.cos(A), -math.sin(A))), pitch=-h, sol=fora*nuvem, ceu=l['ceu'], nevoa=l['nevoa_densidade'], molhado=l['molhado'], ev=l['ev100'], postes=l['postes'])      # aqui o X da Unreal é o leste e o Y é o sul

# ------------------------------------------------------------------ prepara os arquivos: só forma, um nome por peça, pivô no zero, sem textura
# Isto resolve os dois defeitos que o PC achou no importador: arquivo de uma malha só, e textura com ../ que a 5.9 recusa.
CT = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4}
def cru(g, i):                                           # bytes de um acessor, sem tocar
    a = g.j['accessors'][i]; v = g.j['bufferViews'][a['bufferView']]
    if g.bins is None: g.bins = [open(os.path.join(os.path.dirname(g.f), b['uri']), 'rb').read() for b in g.j['buffers']]
    t = {5126: 4, 5125: 4, 5123: 2, 5121: 1}[a['componentType']]*CT[a['type']]; o = v.get('byteOffset', 0)+a.get('byteOffset', 0); s = v.get('byteStride') or t; b = g.bins[v['buffer']]
    return b[o:o+t*a['count']] if s == t else b''.join(b[o+k*s:o+k*s+t] for k in range(a['count']))
def abre(g, p):                                          # primitiva -> ([nomes], [vértices como tupla de atributos], [triângulos])
    nomes = sorted(p['attributes']); cols = []
    for n in nomes:
        a = g.j['accessors'][p['attributes'][n]]; c = CT[a['type']]; v = g._ler(p['attributes'][n]); k = {5123: 65535., 5121: 255.}.get(a['componentType'], 1.); cols.append([tuple(v[i*c+j]/k for j in range(c)) for i in range(a['count'])])
    V = list(zip(*cols)); ix = list(g._ler(p['indices'])) if 'indices' in p else list(range(len(V))); return nomes, V, [tuple(ix[i:i+3]) for i in range(0, len(ix), 3)]
def mistura(a, b, t): return tuple(tuple(x+(y-x)*t for x, y in zip(p, q)) for p, q in zip(a, b))
def parte_poligono(pol, dist):                           # divide um polígono pelo plano dist(v)=0: (lado <= 0, lado > 0)
    d = [dist(v) for v in pol]; de, fo = [], []
    for i, v in enumerate(pol):
        w, e = pol[(i+1) % len(pol)], d[(i+1) % len(pol)]; (de if d[i] <= 0 else fo).append(v)
        if (d[i] <= 0) != (e <= 0): m = mistura(v, w, d[i]/(d[i]-e)); de.append(m); fo.append(m)
    return de if len(de) > 2 else [], fo if len(fo) > 2 else []
def recorta(nomes, V, F, corta):
    modo, L, arg = corta; ip = nomes.index('POSITION'); m = I.mat(L.q); loc = lambda v: I.aplica(m, L.t, v[ip]); sai = []
    if modo == 'fundo': regras = [[lambda v: arg-loc(v)[2]]]            # tira o que está na frente de z = arg
    elif modo == 'acima': regras = [[lambda v: loc(v)[1]-arg]]          # tira o que está abaixo de y = arg
    else: zona = arg; regras = [[lambda v, a=a: a[0]-loc(v)[0], lambda v, a=a: loc(v)[0]-a[1], lambda v, b=b: b[0]-loc(v)[2], lambda v, b=b: loc(v)[2]-b[1]] for a, b in arg]
    for t in F:
        ps = [[V[i] for i in t]]
        for planos in regras:                            # dentro de todos os planos = some; o resto fica, cortado
            novo = []
            for pol in ps:
                for f in planos:
                    if not pol: break
                    pol, fora = parte_poligono(pol, f)
                    if fora: novo.append(fora)
            ps = novo
        for pol in ps: sai += [(pol[0], pol[i], pol[i+1]) for i in range(1, len(pol)-1)]+(saia(nomes, pol, L, loc, regras) if modo == 'tira' else [])
    V2, F2, ja = [], [], {}
    for t in sai:
        f = []
        for v in t:
            if v not in ja: ja[v] = len(V2); V2.append(v)
            f.append(ja[v])
        if len(set(f)) == 3: F2.append(tuple(f))
    return V2, F2
def saia(nomes, pol, L, loc, regras, fundo=-.27):        # na beira do corte, uma parede até embaixo: a Rua do Meio sobe 30 cm nos fundos e o canto da horta é plano
    ip = nomes.index('POSITION'); q = conj(L.q); r = []
    for planos in regras:
        for i, f in enumerate(planos):
            n = gira(q, ((1, 0, 0), (-1, 0, 0), (0, 0, 1), (0, 0, -1))[i])
            for a, b in zip(pol, pol[1:]+pol[:1]):
                if abs(f(a)) > 1e-5 or abs(f(b)) > 1e-5 or any(g(a) > 1e-5 or g(b) > 1e-5 for g in planos) or math.dist(a[ip], b[ip]) < 1e-4: continue
                def baixo(v): d = max(0., loc(v)[1]-fundo); return tuple((w[0], w[1]-d, w[2]) if k == ip else tuple(n) if nomes[k] == 'NORMAL' else (w[0], w[1]+d*.5) if nomes[k] == 'TEXCOORD_0' else w for k, w in enumerate(v))
                def topo(v): return tuple(tuple(n) if nomes[k] == 'NORMAL' else w for k, w in enumerate(v))
                A, B, C, D = topo(a), topo(b), baixo(b), baixo(a); u = tuple(x-y for x, y in zip(B[ip], A[ip])); w = tuple(x-y for x, y in zip(D[ip], A[ip])); c = u[1]*w[2]-u[2]*w[1], u[2]*w[0]-u[0]*w[2], u[0]*w[1]-u[1]*w[0]
                r += [(A, B, C), (A, C, D)] if sum(x*y for x, y in zip(c, n)) > 0 else [(A, C, B), (A, D, C)]
    return r
def limpo(n): return re.sub(r'[^0-9A-Za-z_]', '_', n)
def nome_malha(x): return 'F1_%s_%s_%s' % (limpo(x['pasta'].replace('palmeiral', 'pm').replace(BASE, 'base')), limpo(x['arq']), limpo(x['no']))
def prepara(pasta, arq, xs, saida):                      # grava saida/<pasta>_<arq>.gltf com as malhas pedidas. Devolve {nome da malha: (caixa, triângulos, [materiais])}
    f = arq_de(pasta, arq); g = I.Gltf(f); mats = [m['name'] for m in g.j.get('materials', [])]; J = dict(asset={'version': '2.0', 'generator': 'montar_fatia1.py'}, scene=0, scenes=[{'nodes': []}], nodes=[], meshes=[], materials=[{'name': n} for n in mats], accessors=[], bufferViews=[], buffers=[]); B = bytearray(); info = {}
    def poe(b, ct, tipo, n, alvo, cx=None, norm=False):
        while len(B) % 4: B.append(0)
        J['bufferViews'].append({'buffer': 0, 'byteOffset': len(B), 'byteLength': len(b), 'target': alvo}); B.extend(b); a = {'bufferView': len(J['bufferViews'])-1, 'componentType': ct, 'count': n, 'type': tipo}
        if cx: a['min'], a['max'] = list(cx[0]), list(cx[1])
        if norm: a['normalized'] = True
        J['accessors'].append(a); return len(J['accessors'])-1
    feitos = set()
    for x in xs:
        nm = nome_malha(x)
        if nm in feitos: continue
        feitos.add(nm); prims = []; cx = []; tris = 0; usa = []; o = g.nos[x['no']]
        for p in g.prims(x['no']):
            if x['corta']:
                nomes, V, F = abre(g, p); ip = nomes.index('POSITION')
                V, F = recorta(nomes, V, F, x['corta'])
                if not F: continue
                at = {}
                for k, n in enumerate(nomes): c = len(V[0][k]); at[n] = poe(array.array('f', [e for v in V for e in v[k]]).tobytes(), 5126, {2: 'VEC2', 3: 'VEC3', 4: 'VEC4'}[c], len(V), 34962, I.caixa([v[k] for v in V]) if k == ip else None)
                ix = poe(array.array('I', [i for t in F for i in t]).tobytes(), 5125, 'SCALAR', len(F)*3, 34963); cx.append(I.caixa([v[ip] for v in V])); n = len(F)
            else:
                at = {}
                for k, i in p['attributes'].items(): a = g.j['accessors'][i]; at[k] = poe(cru(g, i), a['componentType'], a['type'], a['count'], 34962, (a['min'], a['max']) if k == 'POSITION' else None, a.get('normalized'))
                a = g.j['accessors'][p['indices']]; ix = poe(cru(g, p['indices']), a['componentType'], 'SCALAR', a['count'], 34963); n = a['count']//3; a = g.j['accessors'][p['attributes']['POSITION']]; cx.append((tuple(a['min']), tuple(a['max'])))
            prims.append({'attributes': at, 'indices': ix, 'material': p['material']}); tris += n; usa.append(mats[p['material']])
        if not prims: info[nm] = None; continue
        J['meshes'].append({'name': nm, 'primitives': prims}); J['nodes'].append({'name': nm, 'mesh': len(J['meshes'])-1}); J['scenes'][0]['nodes'].append(len(J['nodes'])-1); info[nm] = dict(caixa=(tuple(min(c[0][i] for c in cx) for i in range(3)), tuple(max(c[1][i] for c in cx) for i in range(3))), tris=tris, mats=usa)
    g.solta(); base = limpo(pasta)+'__'+arq; J['buffers'] = [{'uri': base+'.bin', 'byteLength': len(B)}]; os.makedirs(saida, exist_ok=True)
    if J['meshes']:
        open(os.path.join(saida, base+'.bin'), 'wb').write(B); json.dump(J, open(os.path.join(saida, base+'.gltf'), 'w', encoding='utf8'), separators=(',', ':'))
    return os.path.join(saida, base+'.gltf'), info

def materiais():                                         # todos os materiais da fatia, pelo nome. Conferido: nenhum nome tem duas receitas
    R = {}; faltam = []; tex = {}
    def textura(g, t):
        u = os.path.normpath(os.path.join(os.path.dirname(g.f), g.j['images'][g.j['textures'][t['index']]['source']]['uri'])); n = os.path.basename(u).rsplit('.', 1)[0]
        if not os.path.exists(u): faltam.append(os.path.relpath(u, AQUI)); return None
        h = hashlib.sha1(open(u, 'rb').read()).hexdigest() if u not in tex else tex[u][1]
        if u not in tex:
            if any(n == b and h != c for b, c in tex.values()): n += '_'+limpo(os.path.basename(os.path.dirname(u)))
            tex[u] = (n, h)
        return tex[u][0]
    for pasta in ORDEM:
        for f in arquivos(pasta):
            g = I.Gltf(arq_de(pasta, f))
            for m in g.j.get('materials', []):
                n = m['name']
                if n in R: continue
                p = m.get('pbrMetallicRoughness', {}); e = m.get('extensions', {}); r = dict(nome=n, cor=(p.get('baseColorFactor') or [1, 1, 1, 1]), rug=p.get('roughnessFactor', 1.), met=p.get('metallicFactor', 1.), dois=bool(m.get('doubleSided')), brilho=m.get('emissiveFactor'), T={})
                for k, t in (('Cor', p.get('baseColorTexture')), ('ORM', p.get('metallicRoughnessTexture')), ('Normal', m.get('normalTexture')), ('Brilho', m.get('emissiveTexture'))):
                    if t: x = textura(g, t); x and r['T'].__setitem__(k, x)
                tr = (e.get('KHR_materials_transmission') or {}).get('transmissionFactor'); r['forca'] = (e.get('KHR_materials_emissive_strength') or {}).get('emissiveStrength', 1.); renda = m.get('alphaMode') == 'BLEND' and 'Cor' in r['T']
                r['tipo'] = 'recorte' if m.get('alphaMode') == 'MASK' or renda else 'vidro' if m.get('alphaMode') == 'BLEND' or tr else 'folha' if FOLHA.search(n) else 'opaco'
                r['opaco'] = r['cor'][3] if m.get('alphaMode') == 'BLEND' else {'M_pf_vidro': .10, 'M_pf_vidro_canelado': .32, 'M_pf_fibra': .55, 'M_pf_agua': .25}.get(n, .15); r['tinta'] = not SEM_TINTA.search(n); r['base'] = pasta == BASE; R[n] = r
    det = le('palmeiral', 'casa.json')['detalhe']
    for n in det['materiais']:
        for k, a in (('Rolo', det['normal']), ('RoloMascara', det['mascara'])):
            u = os.path.join(PRONTOS, 'palmeiral', a)
            if os.path.exists(u): tex[u] = (a.rsplit('.', 1)[0], hashlib.sha1(open(u, 'rb').read()).hexdigest()); R[n]['T'][k] = tex[u][0]
            else: faltam.append(os.path.relpath(u, AQUI))
    forca = le('palmeiral', 'casa.json')['forca_do_emissivo_na_foto']
    for n, r in R.items():
        if n in forca: r['forca'] = forca[n]
        # quanto bebe de chuva (MOLHADO.md): dentro de casa nada; T_pf_f_* já veio molhado na textura
        l = n.lower(); r['molha'] = None if (l.startswith('m_pm_') and 'quintal' not in l) or l.startswith('m_pf_f_') or r['tipo'] == 'vidro' or r['brilho'] else (.55, .34) if 'asfalto' in l else (.9, .7) if re.search('azul|ferro|zinco|cromo|metal|capa|cm1|folha', l) else (.60, .45)
    return R, tex, sorted(set(faltam))

# ------------------------------------------------------------------ confere: em qualquer PC, antes de abrir a Unreal
def colide(p, raio, alto, cx):                           # cilindro de pé contra caixa girada; devolve quanto entrou
    n, L, m = cx; q = L.inv().p(p)
    if q[1]+alto <= -m[1]+1e-6 or q[1]+.45 >= m[1]-1e-6: return 0.      # até 45 cm ele sobe andando
    return max(0., raio-math.hypot(max(abs(q[0])-m[0], 0), max(abs(q[2])-m[2], 0)))
def piso(p, cxs, sobe=.45):
    h = None
    for n, L, m in cxs:
        q = L.inv().p(p)
        if abs(q[0]) <= m[0]+.02 and abs(q[2]) <= m[2]+.02:      # o pé tem largura: emenda de degrau não é buraco
            y = p[1]-q[1]+m[1]
            if y <= p[1]+sobe and (h is None or y > h): h = y
    return h
LARGURA = .30                                            # raio do corpo neste mapa. As portas têm 74 cm: a cápsula de 42 da Unreal não passa
def anda(cxs=None, raio=LARGURA, alto=1.80):                 # da cama à esquina, 2 cm por passo, com a porta e o portão abertos
    cxs = cxs or caixas_da_casa()+caixas(); P, FORA, DENTRO = planta(); pts = [DENTRO.p(p) for p in CAMINHO]+[FORA.p(p) for p in CAMINHO_FORA]; p = pts[0]; ruim = []; y = piso((p[0], p[1]+.1, p[2]), cxs); alt = [y]
    for a in pts[1:]:
        n = max(1, int(math.hypot(a[0]-p[0], a[2]-p[2])/.02)); b = p
        for i in range(1, n+1):
            q = (b[0]+(a[0]-b[0])*i/n, y, b[2]+(a[2]-b[2])*i/n); h = piso(q, cxs)
            if h is None or h < y-.5: ruim.append('sem chão em %s (estava a %.2f, agora %s)' % (tuple(round(e, 2) for e in FORA.inv().p(q)), y, h)); h = y if h is None else h
            y = h; q = (q[0], y, q[2]); alt.append(y)
            for c in cxs:
                e = colide(q, raio, alto, c)
                if e > .02: ruim.append('%s segura: entra %.0f cm em %s' % (c[0], e*100, tuple(round(e, 2) for e in FORA.inv().p(q)))); break
            p = q
    return ruim, alt
def confere(so_conta=False):
    t = time.time(); ruim = 0; import tempfile
    for v in ('antes', 'depois'):
        L = lista(v); d = {}
        for x in L: d[x['chave']] = d.get(x['chave'], 0)+1
        rep = [k for k, n in d.items() if n > 1]; print('%s: %d peças, %d soltas, %d folhas de porta' % (v, len(L), sum(x['tipo'] == 'solto' for x in L), sum(x['tipo'] == 'porta' for x in L))); ruim += len(rep); [print('  REPETIDA', k) for k in rep]
    J = X.receita(); P, FORA, _ = planta(); fora = [n for n, a, b in (('lugar da casa', FORA.t, J['ancora']['pos']), ('sala', le('palmeiral-frente', 'encaixe.json')['origem'], J['sala'])) if math.dist(a, b) > 1e-6]; [print('  DIFERENTE da receita de Sistemas:', x) for x in fora]; ruim += len(fora)
    R, tex, faltam = materiais(); print('%d materiais, %d texturas' % (len(R), len(tex))); [print('  FALTA', x) for x in faltam]; ruim += len(faltam)
    r, alt = anda(); print('da cama à esquina: de %.2f a %.2f m de altura, %s' % (max(alt), alt[-1], 'livre' if not r else 'PRESO')); [print('  ', x) for x in list(dict.fromkeys(r))[:12]]; ruim += len(r)
    if not so_conta:
        saida = tempfile.mkdtemp(); tri = 0; L = lista()
        for (pasta, arq), xs in por_arquivo(L): _, info = prepara(pasta, arq, xs, saida); tri += sum(i['tris'] for i in info.values() if i); vazias = [n for n, i in info.items() if not i]; vazias and print('  %s/%s: some inteira no corte: %s' % (pasta, arq, ', '.join(vazias)))
        print('arquivos preparados: %.0f MB, %.2f milhões de triângulos guardados' % (sum(os.path.getsize(os.path.join(saida, f)) for f in os.listdir(saida))/1e6, tri/1e6)); shutil.rmtree(saida)
    print('%.0f s. %s' % (time.time()-t, 'TUDO CERTO' if not ruim else '%d problemas' % ruim)); return ruim
def por_arquivo(L):
    d = {}
    for x in L: d.setdefault((x['pasta'], x['arq']), []).append(x)
    return sorted(d.items(), key=lambda k: (ORDEM.index(k[0][0]), k[0][1]))

# ------------------------------------------------------------------ daqui para baixo, só no editor
R = I.Rel(); AVISO = []
def falta(x): R.faltou.append(x)
def EAL(): return unreal.EditorAssetLibrary
def pasta_salva(): return os.path.join(unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_saved_dir()), 'Fatia1')
def estado():
    f = os.path.join(pasta_salva(), 'estado.json'); e = json.load(open(f, encoding='utf8')) if os.path.exists(f) else {}; e.setdefault('arquivos', {}); e.setdefault('escolhas', {}); return e
def grava(e): os.makedirs(pasta_salva(), exist_ok=True); json.dump(e, open(os.path.join(pasta_salva(), 'estado.json'), 'w', encoding='utf8'), indent=1, ensure_ascii=False)
def escolha(e, k): return e['escolhas'].get(k, ESCOLHAS[k])
def cria(nome, pasta, cls, fab): c = pasta+'/'+nome; return EAL().load_asset(c) if EAL().does_asset_exist(c) else unreal.AssetToolsHelpers.get_asset_tools().create_asset(nome, pasta, cls, fab)

def abre_mapa():
    LES = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem); aqui = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world().get_path_name().split('.')[0]
    if aqui == MAPA: return True
    sujos = [str(p.get_name()) for p in unreal.EditorLoadingAndSavingUtils.get_dirty_map_packages()]
    if sujos: unreal.log_error('FATIA 1: o mapa aberto tem mudança não salva (%s). Salve ou descarte e rode de novo. Não mexi em nada.' % ', '.join(sujos)); return False
    return bool(LES.load_level(MAPA) if EAL().does_asset_exist(MAPA) else LES.new_level(MAPA))

def traz_texturas(tex, usadas, est, mats):
    d = JOGO+'/Tex'; r = {}; tarefas = []; base = {t for m in mats.values() if m['base'] for t in m['T'].values()}
    for u, (n, h) in tex.items():
        if n not in usadas: continue
        if est['arquivos'].get('tex/'+n) == h and EAL().does_asset_exist(d+'/'+n): continue
        t = unreal.AssetImportTask()
        for k, v in dict(filename=u.replace('\\', '/'), destination_path=d, destination_name=n, automated=True, replace_existing=True, save=False).items(): I.poe(t, k, v)
        I.poe(t, 'async_', False); tarefas.append((t, n, h))
    if tarefas: unreal.AssetToolsHelpers.get_asset_tools().import_asset_tasks([t for t, _, _ in tarefas])
    novos = {n for _, n, _ in tarefas}
    for u, (n, h) in tex.items():
        if n not in usadas: continue
        a = EAL().load_asset(d+'/'+n) if EAL().does_asset_exist(d+'/'+n) else None
        if not a: falta('textura %s não entrou' % n); continue
        r[n] = a
        if n in novos:
            l = n.lower(); teto = est['escolhas'].get('textura_max_base' if n in base else 'textura_max', ESCOLHAS['textura_max_base' if n in base else 'textura_max'])
            q = dict(srgb=False, compression_settings=unreal.TextureCompressionSettings.TC_NORMALMAP, flip_green_channel=True, lod_group=unreal.TextureGroup.TEXTUREGROUP_WORLD_NORMAL_MAP) if 'normal' in l else dict(srgb=False, compression_settings=unreal.TextureCompressionSettings.TC_MASKS, flip_green_channel=False) if l.endswith('_orm') or 'mascara' in l else dict(srgb=True, flip_green_channel=False)
            [I.poe(a, k, v) for k, v in dict(q, virtual_texture_streaming=False, max_texture_size=teto).items()]; est['arquivos']['tex/'+n] = h
    if novos: R.entrou.append('%d texturas' % len(novos))
    return r

class Grafo:                                             # monta um material nó por nó
    def __init__(s, m): s.m = m; s.n = 0; s.E = unreal.MaterialEditingLibrary
    def no(s, tipo, **k):
        e = s.E.create_material_expression(s.m, getattr(unreal, 'MaterialExpression'+tipo), -1800+200*(s.n % 8), 160*(s.n//8)); s.n += 1
        for a, b in k.items(): e.set_editor_property(a, b)
        return e
    def liga(s, de, para, entrada='', saida=''):
        if not any(s.E.connect_material_expressions(de, saida, para, e) for e in (entrada,)+{'Exp': ('Exponent',), 'UVs': ('Coordinates',)}.get(entrada, ())): R.api.append('nó de material: %s(%s) não ligou em %s(%s)' % (type(de).__name__, saida, type(para).__name__, entrada))
    def conta(s, tipo, a, b, sa='', sb=''): e = s.no(tipo); s.liga(a, e, 'A', sa); s.liga(b, e, 'B', sb); return e
    def lerp(s, a, b, t): e = s.no('LinearInterpolate'); s.liga(a, e, 'A'); s.liga(b, e, 'B'); s.liga(t, e, 'Alpha'); return e
    def num(s, nome, v): return s.no('ScalarParameter', parameter_name=nome, default_value=float(v))
    def fixo(s, v): return s.no('Constant', r=float(v))
    def sat(s, a): e = s.no('Saturate'); s.liga(a, e); return e
    def tex(s, nome, t, tipo, uv=0):
        e = s.no('TextureSampleParameter2D', parameter_name=nome, texture=t, sampler_type=getattr(unreal.MaterialSamplerType, 'SAMPLERTYPE_'+tipo))
        if uv: s.liga(s.no('TextureCoordinate', coordinate_index=uv), e, 'UVs')
        return e
    def clima(s, c, nome): return s.no('CollectionParameter', collection=c, parameter_name=nome)
    def sai(s, e, prop, saida=''):
        if not s.E.connect_material_property(e, saida, getattr(unreal.MaterialProperty, 'MP_'+prop)): R.api.append('material: %s não ligou' % prop)
def clima(est):
    c = cria('MPC_Fatia1', JOGO+'/Mat', unreal.MaterialParameterCollection, unreal.MaterialParameterCollectionFactoryNew()); quer = dict(Molhado=0., GamaVertice=escolha(est, 'gama_do_vertice'), Nits=20.); l = []
    if len(c.get_editor_property('scalar_parameters')) != len(quer):
        for k, v in quer.items(): p = unreal.CollectionScalarParameter(); p.set_editor_property('parameter_name', k); p.set_editor_property('default_value', float(v)); l.append(p)
        c.set_editor_property('scalar_parameters', l)
    return c
def poe_clima(c, **k):
    l = list(c.get_editor_property('scalar_parameters'))
    for p in l:
        if str(p.get_editor_property('parameter_name')) in k: p.set_editor_property('default_value', float(k[str(p.get_editor_property('parameter_name'))]))
    c.set_editor_property('scalar_parameters', l)

RECEITA_MAT, PRONTOS_MAT = 1, {}                          # mudou a receita do material: some 1 e ele é refeito
def mestre(m, T, c):                                     # um material-mãe por receita; o que muda de um para o outro é parâmetro da instância
    tem = lambda k: k in m['T'] and m['T'][k] in T; chave = '%s%s%s%s%s%s%s%s' % (m['tipo'], '_2' if m['dois'] else '', '_tinta' if m['tinta'] else '', '_cor' if tem('Cor') else '', '_n' if tem('Normal') else '', '_orm' if tem('ORM') else '', '_rolo' if tem('Rolo') and tem('RoloMascara') else '', '_molha' if m['molha'] else '')+('_brilho' if m['brilho'] else '')+('T' if tem('Brilho') else ''); nome = 'M_F1_'+chave
    M = cria(nome, JOGO+'/Mat', unreal.Material, unreal.MaterialFactoryNew())
    if PRONTOS_MAT.get('mat/'+nome) == RECEITA_MAT: return M
    unreal.MaterialEditingLibrary.delete_all_material_expressions(M); g = Grafo(M); t = lambda k: T[m['T'][k]]; vidro, recorte = m['tipo'] == 'vidro', m['tipo'] == 'recorte'      # vazio ou pela metade: começa do zero
    I.poe(M, 'two_sided', m['dois'] or m['tipo'] == 'folha')
    if vidro: I.poe(M, 'blend_mode', unreal.BlendMode.BLEND_TRANSLUCENT); I.poe(M, 'translucency_lighting_mode', unreal.TranslucencyLightingMode.TLM_SURFACE_PER_PIXEL_LIGHTING)
    if recorte: I.poe(M, 'blend_mode', unreal.BlendMode.BLEND_MASKED); I.poe(M, 'opacity_mask_clip_value', .4)
    if m['tipo'] == 'folha' or recorte: I.poe(M, 'shading_model', unreal.MaterialShadingModel.MSM_TWO_SIDED_FOLIAGE)
    cor = g.no('VectorParameter', parameter_name='FatorCor', default_value=unreal.LinearColor(1, 1, 1, 1))
    if tem('Cor'): tc = g.tex('Cor', t('Cor'), 'COLOR'); cor = g.conta('Multiply', tc, cor, 'RGB')
    if m['tinta']:                                       # Base Color vezes Vertex Color. O expoente desfaz a curva que a malha da Unreal guarda
        pw = g.no('Power'); g.liga(g.no('VertexColor'), pw, 'Base'); g.liga(g.clima(c, 'GamaVertice'), pw, 'Exp'); cor = g.conta('Multiply', cor, pw)
    rug, met = g.num('FatorRug', 1), g.num('FatorMet', 0)
    if tem('ORM'): o = g.tex('ORM', t('ORM'), 'MASKS'); rug = g.conta('Multiply', o, rug, 'G'); met = g.conta('Multiply', o, met, 'B'); g.sai(o, 'AMBIENT_OCCLUSION', 'R')
    if tem('Normal'):
        nm = g.tex('Normal', t('Normal'), 'NORMAL'); saida = 'RGB'
        if tem('Rolo') and tem('RoloMascara'):           # casca do rolo na segunda UV, some até 4 m
            ro = g.tex('Rolo', t('Rolo'), 'NORMAL', 1); mk = g.tex('RoloMascara', t('RoloMascara'), 'MASKS', 1); perto = g.sat(g.conta('Subtract', g.fixo(1), g.conta('Divide', g.no('PixelDepth'), g.fixo(400)))); zero = g.no('Constant3Vector', constant=unreal.LinearColor(0, 0, 0, 0)); xy = g.no('ComponentMask', r=True, g=True, b=False, a=False); g.liga(ro, xy, '', 'RGB'); ap = g.no('AppendVector'); g.liga(xy, ap, 'A'); g.liga(g.fixo(0), ap, 'B')
            soma = g.conta('Add', nm, g.lerp(zero, ap, perto), 'RGB'); nz = g.no('Normalize'); g.liga(soma, nz); nm, saida = nz, ''; rug = g.sat(g.conta('Add', rug, g.conta('Multiply', g.conta('Subtract', mk, g.fixo(.5), 'G'), perto)))
        g.sai(nm, 'NORMAL', saida)
    if m['molha']:                                       # MOLHADO.md resumido: o que olha para cima molha inteiro, parede um terço; a cor escurece antes do brilho
        up = g.no('ComponentMask', r=False, g=False, b=True, a=False); g.liga(g.no('VertexNormalWS'), up); mo = g.conta('Multiply', g.clima(c, 'Molhado'), g.lerp(g.fixo(.33), g.fixo(1), g.sat(up)))
        cor = g.conta('Multiply', cor, g.lerp(g.fixo(1), g.num('CorMolhada', .6), g.sat(g.conta('Divide', mo, g.fixo(.55))))); br = g.sat(g.conta('Divide', g.conta('Subtract', mo, g.fixo(.35)), g.fixo(.65))); rug = g.lerp(rug, g.conta('Multiply', rug, g.num('RugMolhada', .45)), br)
    g.sai(cor, 'BASE_COLOR'); g.sai(rug, 'ROUGHNESS'); g.sai(met, 'METALLIC')
    if vidro: g.sai(g.num('Opaco', .15), 'OPACITY')
    if recorte: g.sai(tc, 'OPACITY_MASK', 'A')
    if m['tipo'] == 'folha' or recorte: g.sai(g.conta('Multiply', cor, g.num('Atravessa', .4)), 'SUBSURFACE_COLOR')
    if m['brilho']:
        b = g.no('VectorParameter', parameter_name='CorBrilho', default_value=unreal.LinearColor(1, 1, 1, 1))
        if tem('Brilho'): b = g.conta('Multiply', g.tex('Brilho', t('Brilho'), 'COLOR'), b, 'RGB')
        b = g.conta('Multiply', b, g.num('Forca', 1)); b = g.conta('Multiply', b, g.num('Acende', 1)); g.sai(g.conta('Multiply', b, g.clima(c, 'Nits')), 'EMISSIVE_COLOR')
    if not vidro:
        try: unreal.MaterialEditingLibrary.set_base_material_usage(M, unreal.MaterialUsage.MATUSAGE_NANITE)
        except Exception as e: R.api.append('uso com Nanite: '+str(e)[:90])
    unreal.MaterialEditingLibrary.recompile_material(M); PRONTOS_MAT['mat/'+nome] = RECEITA_MAT; return M
def instancias(mats, usados, T, c):
    r = {}; E = unreal.MaterialEditingLibrary
    for n in sorted(usados):
        m = mats[n]; pai = I.tenta('material-mãe de '+n, mestre, m, T, c)
        if not pai: falta('material %s não foi feito' % n); continue
        a = cria(n.replace('M_', 'MI_', 1), JOGO+'/Mat', unreal.MaterialInstanceConstant, unreal.MaterialInstanceConstantFactoryNew()); E.set_material_instance_parent(a, pai)
        for k, t in m['T'].items():
            if t in T: E.set_material_instance_texture_parameter_value(a, k, T[t])
            else: falta('%s ficou sem a textura %s' % (n, t))
        E.set_material_instance_vector_parameter_value(a, 'FatorCor', unreal.LinearColor(*m['cor'][:3], 1)); q = dict(FatorRug=m['rug'], FatorMet=m['met'])
        if m['tipo'] == 'vidro': q['Opaco'] = m['opaco']
        if m['molha']: q['CorMolhada'], q['RugMolhada'] = m['molha']
        if m['brilho']: q['Forca'] = m['forca']; E.set_material_instance_vector_parameter_value(a, 'CorBrilho', unreal.LinearColor(*m['brilho'][:3], 1))
        [E.set_material_instance_scalar_parameter_value(a, k, float(v)) for k, v in q.items()]; E.update_material_instance(a); r[n] = a
    return r

def acha_malhas(d, info):                                # pelo nome; se a Unreal trocou o nome, pelo tamanho
    ms = {str(a.get_name()): a for a in I.assets(d, unreal.StaticMesh)}; r = {n: ms[n] for n in info if n in ms}; livres = [a for n, a in ms.items() if n not in info]
    for n, i in info.items():
        if n in r or not i: continue
        cx = I.caixa([I.ue(p) for p in I.cantos(*i['caixa'])]); c = [a for a in livres if I.longe(caixa_da(a), cx) < .5]
        if len(c) == 1: r[n] = c[0]; livres.remove(c[0]); AVISO.append('%s entrou com o nome %s' % (n, c[0].get_name()))
    return r
def caixa_da(m): b = m.get_bounding_box(); return ((b.min.x, b.min.y, b.min.z), (b.max.x, b.max.y, b.max.z))
def traz_malhas(pasta, arq, xs, est, mats):
    fonte = arq_de(pasta, arq)[:-5]; h = hashlib.sha1()
    for e in ('.gltf', '.bin'): h.update(open(fonte+e, 'rb').read())
    h.update(repr(sorted({(nome_malha(x), repr(x['corta'] and (x['corta'][0], x['corta'][1].t, x['corta'][2]))) for x in xs})).encode()); h = h.hexdigest(); d = '%s/Malhas/%s/%s' % (JOGO, limpo(pasta), limpo(arq)); k = 'malha/%s/%s' % (pasta, arq); g = est['arquivos'].get(k)
    if g and g['h'] == h:
        info = {n: i and dict(i, caixa=tuple(tuple(c) for c in i['caixa'])) for n, i in g['info'].items()}; r = acha_malhas(d, info)
        if len(r) == sum(1 for i in info.values() if i): return r, info
    f, info = prepara(pasta, arq, xs, os.path.join(pasta_salva(), 'prep')); vivas = {n: i for n, i in info.items() if i}
    if not vivas: return {}, info
    I.importa(f, d, I.pilha(True, False)); r = acha_malhas(d, vivas); sub = unreal.get_editor_subsystem(unreal.StaticMeshEditorSubsystem); solta = {nome_malha(x): x for x in xs if x['tipo'] == 'solto'}
    for n, i in vivas.items():
        m = r.get(n)
        if not m: falta('%s/%s: a malha %s não apareceu depois de importar' % (pasta, arq, n)); continue
        cx = I.caixa([I.ue(p) for p in I.cantos(*i['caixa'])]); e = I.longe(caixa_da(m), cx)
        if e > 1: falta('%s: a malha importada tem outro tamanho (%.1f cm de diferença). Não pus' % (n, e)); r.pop(n); continue
        quer = i['tris'] >= 1000 and not any(mats[q]['tipo'] == 'vidro' for q in i['mats']); ns = m.get_editor_property('nanite_settings')
        if ns.get_editor_property('enabled') != quer: ns.set_editor_property('enabled', quer); I.tenta('nanite '+n, sub.set_nanite_settings, m, ns, True)
        if n in solta and not solta[n]['pano']: I.tenta('casca de colisão de '+n, sub.set_convex_decomposition_collisions, m, 8, 20, 50000)
        else:
            b = m.get_editor_property('body_setup')
            if b: I.poe(b, 'collision_trace_flag', unreal.CollisionTraceFlag.CTF_USE_COMPLEX_AS_SIMPLE)
    if len(r) == len(vivas): est['arquivos'][k] = dict(h=h, info=info)
    R.entrou.append('%s/%s: %d malhas' % (pasta, arq, len(r))); return r, info
def veste(m, i, MI):                                     # põe os materiais na malha, pelo nome da gaveta; se a Unreal perdeu o nome, pela ordem
    ss = [str(s.get_editor_property('material_slot_name')) for s in m.get_editor_property('static_materials')]; ordem = list(dict.fromkeys(i['mats'])); por_nome = all(s in i['mats'] for s in ss)
    if not por_nome and len(ss) not in (len(ordem), len(i['mats'])): falta('%s: %d gavetas de material para %d materiais; não vesti' % (m.get_name(), len(ss), len(ordem))); return
    if not por_nome: AVISO.append('%s: gavetas %s, vesti pela ordem' % (m.get_name(), ss[:3]))
    for k, s in enumerate(ss):
        n = s if por_nome else (ordem if len(ss) == len(ordem) else i['mats'])[k]
        if n in MI and m.get_material(k) != MI[n]: m.set_material(k, MI[n])

def comp(a): return I.malha_unica(a)[0]
def resposta(c, canal, r): c.set_collision_response_to_channel(getattr(unreal.CollisionChannel, canal), getattr(unreal.CollisionResponseType, r))
def poe_peca(M, x, m):
    a, novo = I.nasce(M, TRECHO, x['chave'], m, I.ue(x['lugar'].t), x['lugar'].q, (x['esc'],)*3, x['nome'])
    if not a: return None
    a.set_folder_path('Fatia1/'+x['pasta'].split('/')[-1]); c = comp(a)
    if x['tipo'] != 'solto': marca(a, 'F1_no:%s/%s/%s' % (x['pasta'], x['arq'], x['no']))      # é por aqui que a interação acha a peça
    if x['no'] == 'helice': marca(a, 'F1_helice')
    if x['tipo'] in ('porta', 'gira'): c.set_mobility(unreal.ComponentMobility.MOVABLE)
    if ATRAVESSA.search(x['no']) or x['tipo'] == 'gira' or (x['tipo'] == 'solto' and x['pano']): a.set_actor_enable_collision(False)
    elif x['tipo'] == 'dentro': resposta(c, 'ECC_PAWN', 'ECR_IGNORE')      # lá dentro quem segura o corpo são as caixas do casa.json; a malha segura as coisas
    elif x['tipo'] == 'solto' and FISICA[0] and novo: I.fisica(c, max(x['massa'], .01))
    return a
FISICA = [True]
def poe_caixa(M, nome, L, meio, cubo):
    a, novo = I.nasce(M, TRECHO, 'caixa/'+nome, cubo, I.ue(L.t), L.q, tuple(2*x for x in meio), 'caixa_'+nome)
    if a and novo: a.set_folder_path('Fatia1/colisao'); a.set_actor_hidden_in_game(True); a.set_is_temporarily_hidden_in_editor(True); comp(a).set_collision_profile_name('BlockAll')
    return a
def ator(M, chave, cls, cm=(0, 0, 0), pasta='luz'):
    a = M.meus.get((TRECHO, chave)); novo = a is None
    if novo:
        a = unreal.get_editor_subsystem(unreal.EditorActorSubsystem).spawn_actor_from_class(cls, unreal.Vector(*cm))
        if not a: falta('a Unreal não criou %s' % chave); return None, False
        a.set_actor_label(chave.split('/')[-1]); a.set_folder_path('Fatia1/'+pasta); I.grava_tags(a, I.tags(a)+[I.T+TRECHO, I.K+chave]); M.meus[(TRECHO, chave)] = a
    return a, novo
def marca(a, *l): t = I.tags(a); n = [x for x in l if x not in t]; n and I.grava_tags(a, t+n)
def poe_luz(M, l):
    ch = 'luz/'+l['nome']; cm = I.ue(l['pos']); a, novo = ator(M, ch, getattr(unreal, l['tipo']), cm)
    if not a or I.TRAVA in I.tags(a): return a
    d = I.ue(l.get('rumo') or (0, -1, 0)); a.set_actor_location_and_rotation(unreal.Vector(*cm), unreal.MathLibrary.make_rot_from_x(unreal.Vector(*d)), False, True); c = a.get_component_by_class(unreal.LocalLightComponent); marca(a, 'F1_liga:'+l['liga'])
    if not novo: return a                                # força e cor acertadas no olho ficam
    c.set_mobility(unreal.ComponentMobility.MOVABLE); I.poe(c, 'intensity_units', unreal.LightUnits.LUMENS); I.poe(c, 'intensity', float(l['lumens'])); I.poe(c, 'use_temperature', True); I.poe(c, 'temperature', float(l['kelvin'])); I.poe(c, 'attenuation_radius', min(3000., 250+22*math.sqrt(l['lumens'])))
    if l['tipo'] == 'RectLight': I.poe(c, 'source_width', l['tam'][0]*100.); I.poe(c, 'source_height', max(l['tam'][1]*100., 1.))
    else: I.poe(c, 'source_radius', l['raio']*100.)
    if l.get('cone'): I.poe(c, 'outer_cone_angle', float(l['cone'])); I.poe(c, 'inner_cone_angle', l['cone']*.55)
    return a

LUZ = 1
def ceu(M):
    s, n = ator(M, 'ceu/sol', unreal.DirectionalLight); f, _ = ator(M, 'ceu/cidade', unreal.DirectionalLight); ar, _ = ator(M, 'ceu/ar', unreal.SkyAtmosphere); sk, _ = ator(M, 'ceu/luz_do_ceu', unreal.SkyLight); ne, _ = ator(M, 'ceu/nevoa', unreal.ExponentialHeightFog); pp, _ = ator(M, 'ceu/exposicao', unreal.PostProcessVolume)
    cs, cf = (a.get_component_by_class(unreal.DirectionalLightComponent) for a in (s, f)); ck = sk.get_component_by_class(unreal.SkyLightComponent)
    for c in (cs, cf, ck): c.set_mobility(unreal.ComponentMobility.MOVABLE)
    I.poe(cs, 'atmosphere_sun_light', True); I.poe(cs, 'light_source_angle', .53); I.poe(cs, 'use_temperature', True); I.poe(cs, 'temperature', 5900.); I.poe(ck, 'real_time_capture', True)
    I.poe(cf, 'atmosphere_sun_light', False); I.poe(cf, 'cast_shadows', False); I.poe(cf, 'use_temperature', True); I.poe(cf, 'temperature', 4200.); f.set_actor_rotation(unreal.Rotator(roll=0, pitch=-90, yaw=0), False); I.poe(pp, 'unbound', True)
# claro sob controle (AULA-01): 95% do quadro abaixo de 210 e 99% abaixo de 240. O corte negativo do filme é o teto do branco; a exposição local segura o quintal visto de dentro
CLARO = {True: dict(auto_exposure_bias=.15, film_shoulder=.4, film_white_clip=-.3, color_saturation=(1, 1, 1, .8), local_exposure_highlight_contrast_scale=.22, local_exposure_shadow_contrast_scale=.78, local_exposure_blurred_luminance_blend=.4),
         False: dict(auto_exposure_bias=1., film_shoulder=.26, film_white_clip=-.1, color_saturation=(1, 1, 1, .6), local_exposure_highlight_contrast_scale=.6, local_exposure_shadow_contrast_scale=.8, local_exposure_blurred_luminance_blend=.6)}
def aplica_luz(n, quem, mundo=None, col=None):           # quem: {chave: ator}. Serve no editor e no meio do jogo
    global LUZ; LUZ = n; d = luz_do_dia(n); cs, cf = (quem[k].get_component_by_class(unreal.DirectionalLightComponent) for k in ('ceu/sol', 'ceu/cidade')); quem['ceu/sol'].set_actor_rotation(unreal.Rotator(roll=0, pitch=d['pitch'] if d['sol'] else -30., yaw=d['yaw']), False)
    cs.set_intensity(d['sol']); cs.set_visibility(d['sol'] > 0); cf.set_intensity(min(d['ceu']['lux'], 1.) if not d['sol'] else 0.); quem['ceu/nevoa'].get_component_by_class(unreal.ExponentialHeightFogComponent).set_fog_density(d['nevoa'])
    s = quem['ceu/exposicao'].get_editor_property('settings'); dia = d['sol'] > 0
    for k, v in dict(auto_exposure_method=unreal.AutoExposureMethod.AEM_HISTOGRAM, auto_exposure_min_brightness=6.5 if dia else 3.2, auto_exposure_max_brightness=13.5 if dia else float(d['ev'][1]), auto_exposure_speed_up=3. if dia else 1.5, auto_exposure_speed_down=.8, motion_blur_amount=.25, **CLARO[dia]).items():
        try: s.set_editor_property('override_'+k, True); s.set_editor_property(k, unreal.Vector4(*v) if isinstance(v, tuple) else v)
        except Exception as e: R.api.append('exposição, %s: %s' % (k, str(e)[:80]))
    quem['ceu/exposicao'].set_editor_property('settings', s)
    for ch, a in quem.items():
        if ch.startswith('luz/') and 'F1_liga:postes' in I.tags(a): a.get_component_by_class(unreal.LocalLightComponent).set_visibility(d['postes'])
    if mundo: unreal.MaterialLibrary.set_scalar_parameter_value(mundo, col, 'Molhado', d['molhado'])
    elif col: poe_clima(col, Molhado=d['molhado'])
    return d

def modo_de_jogo(est):                                   # o jogador é o que o projeto já tem: acha o modo de jogo e usa
    q = escolha(est, 'modo_de_jogo')
    if not q:
        l = []
        for a in unreal.AssetRegistryHelpers.get_asset_registry().get_assets_by_class(unreal.TopLevelAssetPath('/Script/Engine', 'Blueprint'), True):
            if re.search('GameMode', str(a.get_tag_value('NativeParentClass') or '')) and str(a.package_name).startswith('/Game/'): l.append(str(a.package_name))
        l.sort(key=lambda p: (not re.search('esquina|jogo|jogador|cr1me|crime', p, re.I), len(p))); q = l[0] if l else None
        if len(l) > 1: AVISO.append('achei %d modos de jogo e usei %s. Se for outro, ponha o caminho em ESCOLHAS, modo_de_jogo: %s' % (len(l), q, ', '.join(l[1:5])))
    if not q: falta('modo de jogo: não achei nenhum em /Game. O jogador vai ser o padrão do projeto'); return
    c = EAL().load_blueprint_class(q)
    if c: unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world().get_world_settings().set_editor_property('default_game_mode', c); R.entrou.append('modo de jogo: '+q)
    else: falta('modo de jogo %s não abriu' % q)

def monta():
    global R; R = I.R = I.Rel(); del AVISO[:]; t0 = time.time(); est = estado(); fases = []
    def fase(n): fases.append((n, time.time())); unreal.log('FATIA 1: %s...' % n)
    if not abre_mapa(): return None
    fase('lendo os arquivos'); v = escolha(est, 'versao'); FISICA[0] = escolha(est, 'fisica_nos_soltos'); L = lista(v); mats, tex, faltam = materiais(); [falta('textura que não está no repositório: '+x) for x in faltam]
    fase('formas'); info = {}; malhas = {}; grupos = por_arquivo(L)
    with unreal.ScopedSlowTask(len(grupos), 'Fatia 1: importando') as barra:
        barra.make_dialog(True)
        for (pasta, arq), xs in grupos:
            if barra.should_cancel(): falta('parado pela pessoa em %s/%s; rode de novo que continua daqui' % (pasta, arq)); break
            barra.enter_progress_frame(1, '%s/%s' % (pasta, arq)); r = I.tenta('importar %s/%s' % (pasta, arq), traz_malhas, pasta, arq, xs, est, mats)
            if not r: falta('%s/%s não entrou' % (pasta, arq)); continue
            malhas.update(r[0]); info.update(r[1]); grava(est)
    usados = {q for n in malhas for q in info[n]['mats']}
    fase('texturas'); T = traz_texturas(tex, {t for n in usados for t in mats[n]['T'].values()}, est, mats); grava(est)
    fase('materiais'); col = clima(est); PRONTOS_MAT.clear(); PRONTOS_MAT.update({k: v for k, v in est['arquivos'].items() if k.startswith('mat/') and EAL().does_asset_exist(JOGO+'/Mat/'+k[4:])}); MI = instancias(mats, usados, T, col); est['arquivos'].update(PRONTOS_MAT); [I.tenta('vestir '+n, veste, m, info[n], MI) for n, m in malhas.items()]
    fase('no lugar'); M = I.Mapa((0, 0, 0)); novas = set(); feito = {}
    for x in L:
        m = malhas.get(nome_malha(x)); novas.add(x['chave'])
        if not m:
            if info.get(nome_malha(x), 0) is not None: falta('peça %s ficou de fora' % x['chave'])
            continue
        a = I.tenta('pôr '+x['chave'], poe_peca, M, x, m)
        if a: feito[x['chave']] = (a, x)
    cubo = EAL().load_asset('/Engine/BasicShapes/Cube')
    for n, l, meio in caixas(): novas.add('caixa/'+n); I.tenta('caixa '+n, poe_caixa, M, n, l, meio, cubo)
    fase('luz');
    for l in luzes(): novas.add('luz/'+l['nome']); I.tenta('luz '+l['nome'], poe_luz, M, l)
    novas.update(['ceu/'+k for k in ('sol', 'cidade', 'ar', 'luz_do_ceu', 'nevoa', 'exposicao')]); I.tenta('céu', ceu, M); quem = {k: a for (t, k), a in M.meus.items() if t == TRECHO}; I.tenta('as três luzes', aplica_luz, escolha(est, 'luz'), quem, None, col)
    fase('porta, portão e jogador'); I.tenta('interação', interage, v, feito); I.tenta('modo de jogo', modo_de_jogo, est)
    for (t, k), a in list(M.meus.items()):               # saiu da lista: sai do mapa
        if t == TRECHO and k not in novas: I.tira(a); del M.meus[(t, k)]
    fase('salvando'); grava(est); EAL().save_directory(JOGO, True, True); unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).save_current_level()
    return relatorio(len(feito), len(L), time.time()-t0, [(n, (fases[i+1][1] if i+1 < len(fases) else time.time())-t) for i, (n, t) in enumerate(fases)])

# ------------------------------------------------------------------ interação: é a de Sistemas (fatia1/interacao.py). Aqui só o que depende da montagem:
# corpo que passa na porta, porta aberta que não prende ninguém, lâmpada que apaga junto com a luz, ventilador, e 1, 2 e 3 trocando a luz do dia no Play.
def usa_receita(v):                                      # a receita dele, na versão pedida da casa; o desenho na geladeira só existe depois dela
    tem = {s['id'] for s in le('palmeiral', 'casa.json')['soltos'] if any(v in u['quando'] for u in s['unidades'])}; J = json.load(open(os.path.join(X.AQUI, 'fatia1.json'), encoding='utf8')); J['versao'] = v
    for m in J['abre']: m['leva_junto'] = [l for l in m['leva_junto'] if l['id'] in tem]
    X.receita = lambda: J
def interage(v, feito):
    usa_receita(v); casa = {l['nome']: X.Espaco(X.receita()).mundo(l['pos']) for l in X.receita()['luzes']}
    for a, x in feito.values():                          # a malha que brilha sabe de qual lâmpada é
        if x['pasta'] != 'palmeiral': continue
        g = I.Gltf(arq_de('palmeiral', x['arq']))
        if any('aceso' in g.j['materials'][p['material']]['name'] for p in g.prims(x['no'])):
            lo, hi = g.caixa(x['no']); c = x['lugar'].p(tuple((p+q)/2 for p, q in zip(lo, hi))); d, n = min((math.dist(c, p), n) for n, p in casa.items() if n not in ('poste_da_rua', 'poste_no_quarto')); d < .5 and marca(a, 'F1_brilho:'+n)
    r = X.liga(X.receita()); [falta('interação: '+x) for x in r['faltou']]; R.entrou.append('interação: %d ligados' % len(r['ligou']))
    for a, x in feito.values():                          # ímã, conta e pano que andam com a porta não podem cair dela
        if x['tipo'] == 'solto' and any(t.startswith(X.MV) for t in I.tags(a)): comp(a).set_simulate_physics(False)
    jogar()
class Partida(X.Partida):
    def acha(s):
        super().acha(); G = unreal.GameplayStatics; s.fino = False; s.antes = set(); s.brilho = []; s.helice = []; s.quem = {}; s.vi = {}; s.trava = {}; s.col = unreal.load_asset(JOGO+'/Mat/MPC_Fatia1')
        for a in G.get_all_actors_of_class(s.w, unreal.Actor):
            t = I.tags(a); n = I.tag(a, 'F1_brilho:'); k = I.tag(a, I.K)
            if n: c = comp(a); s.brilho.append((n, [c.create_dynamic_material_instance(i) for i in range(c.get_num_materials()) if 'aceso' in c.get_material(i).get_name()]))
            if 'F1_helice' in t: l = a.get_actor_location(); q = a.get_actor_transform().rotation; s.helice.append((a, (q.x, q.y, q.z, q.w)))
            if k and I.T+TRECHO in t: s.quem[k] = a
        h = next((p for p in le('palmeiral', 'casa.json')['portas'] if p['objeto'] == 'helice'), None); s.eixo = I.ue(h['eixo']) if h else (0, 0, 1); s.rpm = h['gira_rpm'] if h else 0; s.g360 = 0.
        s.tecla = [X.tecla(n) for n in ('One', 'Two', 'Three')]; s.quem and aplica_luz(LUZ, s.quem, s.w, s.col); return s
    def passo(s, dt):
        p = unreal.GameplayStatics.get_player_pawn(s.w, 0); pc = unreal.GameplayStatics.get_player_controller(s.w, 0)
        if not p or not pc or not s.quem: return             # noutro mapa não mexe em nada
        if not s.fino:
            s.fino = True
            for c in p.get_components_by_class(unreal.CapsuleComponent):
                r = c.get_unscaled_capsule_radius()
                if c.get_unscaled_capsule_half_height() > 90: c.set_capsule_half_height(90.)      # a escada e a laje são para 1,80 m; o corpo do projeto tinha 1,92
                if r > LARGURA*100: c.set_capsule_radius(LARGURA*100); unreal.log('fatia1: corpo do jogador de %.0f para %.0f cm de raio, só no Play deste mapa' % (r, LARGURA*100))
        super().passo(dt)
        for a, m, *_ in s.pecas:                         # fechada, segura; saiu do batente, deixa passar. Quem não deixa a folha entrar no corpo é a regra de Sistemas
            v = m.k < .02
            if m.passa and s.trava.get(m.id+a.get_name()) != v: s.trava[m.id+a.get_name()] = v; resposta(comp(a), 'ECC_PAWN', 'ECR_BLOCK' if v else 'ECR_IGNORE')
        for n, ms in s.brilho:
            v = s.g.luz.get(n, False)
            if s.vi.get(n) != v: s.vi[n] = v; [m.set_scalar_parameter_value('Acende', 1. if s.g.luz.get(q, False) else 0.) for q, l in s.brilho if q == n for m in l]
        s.g360 = (s.g360+s.rpm*6*min(dt, .05)) % 360; q = X.quat(s.eixo, -s.g360)
        for a, q0 in s.helice: a.set_actor_rotation(unreal.Quat(*I.qmul(q0, q)).rotator(), True)
        for i, k in enumerate(s.tecla, 1):
            d = pc.is_input_key_down(k)
            if d and i not in s.antes: aplica_luz(i, s.quem, s.w, s.col)
            (s.antes.add if d else s.antes.discard)(i)
        if not hasattr(s, 'corpo'): s.corpo = CD.Corpo(s.w, p, pc)
        s.corpo.passo(dt, s)
        if not hasattr(s, 'casas'): import casas; s.casas = casas.Casas(s.w)
        s.tentou = s.casas.passo(dt, pc, any(pc.is_input_key_down(k) for k in X.TECLAS), LUZ == 1) or getattr(s, 'tentou', None)
# mesma imagem, mais barata: medido no atalho, foto a foto. Para voltar ao de antes: ligeiro(False)
LIGEIRO = {'r.Shadow.Virtual.SMRT.RayCountDirectional': (8, 16), 'r.Shadow.Virtual.SMRT.RayCountLocal': (5, 8), 'r.Lumen.TranslucencyVolume.GridPixelSize': (64, 32), 'r.LumenScene.DirectLighting.UpdateFactor': (64, 32), 'r.LumenScene.Radiosity.UpdateFactor': (128, 64), 'r.Lumen.Reflections.DownsampleFactor': (2, 1), 'r.TSR.History.ScreenPercentage': (100, 200)}
def ligeiro(liga=True):
    for k, (sim, nao) in LIGEIRO.items(): unreal.SystemLibrary.execute_console_command(None, '%s %s' % (k, sim if liga else nao))
    X.POUPA = liga
def jogar():
    ligeiro()
    global LUZ; e = estado(); usa_receita(escolha(e, 'versao')); LUZ = escolha(e, 'luz'); X.Partida = Partida; velho = getattr(unreal, '_fatia1', None)
    if velho and velho is not X: velho.para()            # o script foi recarregado: solta o relógio antigo, senão são dois
    X.ao_jogar(); unreal._fatia1 = X
def parar(): getattr(unreal, '_fatia1', X).para()
INI, FIM = '# >>> fatia 1', '# <<< fatia 1'
def sempre(liga=True):                                   # deixa o F ligado toda vez que o projeto abre: três linhas marcadas em Content/Python/init_unreal.py
    d = os.path.join(unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_content_dir()), 'Python'); f = os.path.join(d, 'init_unreal.py'); t = open(f, encoding='utf8').read() if os.path.exists(f) else ''; t = re.sub(re.escape(INI)+r'.*?'+re.escape(FIM)+r'\n?', '', t, flags=re.S)
    if liga: t += ('\n' if t and not t.endswith('\n') else '')+'%s\nimport sys; sys.path.insert(0, %r)\ntry: import montar_fatia1; montar_fatia1.jogar()\nexcept Exception as e: print("fatia 1:", e)\n%s\n' % (INI, AQUI, FIM)
    os.makedirs(d, exist_ok=True); open(f, 'w', encoding='utf8').write(t); unreal.log('FATIA 1: %s em %s' % ('ligado sempre' if liga else 'desligado', f))

# ------------------------------------------------------------------ o que falta: o que deu errado agora e o que ninguém entregou ainda
CONHECIDO = [
    ('Direção, Cidade', 'a casa dele está no lote 94, em frente ao 77 da planta: no 77 as casas 17 e 18 caem na Rua do Meio'),
    ('Obra, Cidade', 'a Rua do Meio da base sobe uns 30 cm nos fundos e o canto da horta é plano: fechei o degrau com uma parede de asfalto, falta a guia. O canto avança uns 40 cm no asfalto; o portão fechado deixa 14 cm de vão no meio; costas das casas 15 a 18 são da base'),
    ('Luz', 'o céu novo (prontos/luz/ceu) não entra por aqui: por enquanto é o céu padrão da Unreal com os seus números de sol, névoa, molhado e exposição. À noite não há nuvem nem chuva caindo'),
    ('Luz', 'poça e anel de pingo: o molhado escurece e dá brilho, mas não junta água'),
    ('Anima', 'acordar e levantar da cama, e a mão no puxador: ele começa em pé ao lado do colchão'),
    ('Som', 'porta, portão, interruptor e passos: nada toca'),
    ('Interiores 2, Sistemas', 'fogão: o forno abre, a boca não acende (falta a chama e o botão). O F é Python e só vale no editor'),
    ('Física', 'os panos entram parados: cortina, toalha, rede, avental, cobertor'),
    ('Cidade', 'do lado de lá da rua e depois da 18 é base: não pode aparecer em foto'),
    ('PC', 'personagem e roupa: usa o jogador que o projeto já tem')]
def relatorio(n, total, seg, fases):
    I.R = R; R.faltou = list(dict.fromkeys(R.faltou)); api = list(dict.fromkeys(R.api)); h = time.strftime('%d/%m %Hh%M')
    l = ['# Fatia 1: o que faltou', 'Escrito pelo `montar_fatia1.py` em %s. **%d de %d peças no lugar**, em %.0f min. (%s)' % (h, n, total, seg/60, ', '.join('%s %.0f s' % (a, b) for a, b in fases)), '', '## Deu errado nesta montagem (%d)' % len(R.faltou)]+(['- '+x for x in R.faltou] or ['- nada'])+['', '## A Unreal recusou (%d): mande para o Dev' % len(api)]+(['- '+x for x in api] or ['- nada'])
    if AVISO: l += ['', '## Entrou, mas confira']+['- '+x for x in dict.fromkeys(AVISO)]
    l += ['', '## Ainda não foi entregue ou não entra por este script']+['- **%s:** %s' % x for x in CONHECIDO]+['', '## Só o olho confirma', '- Parede pintada escura demais ou lavada: rode com `gama 1.0` ou `gama 2.2`.', '- Tudo preto ou estourado: a exposição está em EV100; confira se Extend default luminance range está ligado no projeto.', '- Relevo: pedrinha e reboco saltam, não afundam.', '- Quadros e memória nas três luzes, com a casa e a rua juntas.']
    t = '\n'.join(l)+'\n'; alvo = [os.path.join(pasta_salva(), 'FALTOU.md'), os.path.join(AQUI, 'FATIA1-FALTOU.md')]
    for f in alvo: I.tenta('gravar '+f, lambda: open(f, 'w', encoding='utf8').write(t))
    unreal.log('======== FATIA 1: %d de %d peças, %.0f min' % (n, total, seg/60)); [unreal.log_warning('  '+x) for x in R.faltou+api]; unreal.log('O que faltou está em '+alvo[1]); return dict(feitas=n, total=total, faltou=R.faltou, api=api, aviso=list(AVISO), texto=t)
def desfaz():
    if not abre_mapa(): return
    parar(); l = [a for a in I.atores() if I.T+TRECHO in I.tags(a) or any(t.startswith('F1_') for t in I.tags(a))]; [I.tira(a) for a in l]; unreal.log('FATIA 1: tirei %d atores. O que foi importado continua em %s, e o mapa não foi salvo.' % (len(l), JOGO))
def troca(k, v):
    e = estado(); e['escolhas'][k] = v; grava(e)
    if k == 'versao': return monta()
    if not abre_mapa(): return
    c = EAL().load_asset(JOGO+'/Mat/MPC_Fatia1')
    if k == 'luz': M = I.Mapa((0, 0, 0)); d = aplica_luz(v, {q: a for (t, q), a in M.meus.items() if t == TRECHO}, None, c); unreal.log('FATIA 1: %s, %s' % (d['nome'], d['hora']))
    if k == 'gama_do_vertice': poe_clima(c, GamaVertice=v)
def principal(a):
    if a and a[0] == 'confere': return confere('rapido' in a)
    if not unreal: print('Fora da Unreal só funciona: python montar_fatia1.py confere'); return 2
    if not a: return monta()
    f = {'luz': lambda: troca('luz', int(a[1])), 'versao': lambda: troca('versao', a[1]), 'gama': lambda: troca('gama_do_vertice', float(a[1])), 'jogar': jogar, 'parar': parar, 'sempre': sempre, 'nunca': lambda: sempre(False), 'desfaz': desfaz}.get(a[0])
    return f() if f else unreal.log_warning('não conheço "%s". Sem nada: monta. Ou luz, versao, gama, jogar, parar, sempre, nunca, desfaz' % a[0])
if __name__ == '__main__': x = principal(sys.argv[1:]); unreal or sys.exit(1 if x else 0)
