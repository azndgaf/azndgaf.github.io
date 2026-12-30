# Importa um trecho de rua inteiro na Unreal 5.9, põe no lugar, assenta, e desfaz. Uso e limites: importa_trecho.md
#   No editor (Output Log, em Cmd):   py "D:/.../campo/unreal/ferramentas/importa_trecho.py" rua rua-hotel
#   Desfazer:                         py "D:/.../importa_trecho.py" desfaz rua-hotel
#   Trocar a montagem feita à mão pela do arquivo:   py "D:/.../importa_trecho.py" novo rua
#   Só conferir, em qualquer PC, sem Unreal:   python importa_trecho.py confere rua
import sys, os, json, math, re, struct, hashlib, array, time
try: import unreal
except ImportError: unreal = None
try: AQUI = os.path.dirname(os.path.abspath(__file__))
except NameError: AQUI = os.path.dirname(os.path.abspath(sys.argv[0]))
RAIZ = os.path.dirname(AQUI); PRONTOS = os.path.join(RAIZ, 'prontos'); EXPORTA = os.path.join(RAIZ, 'exporta')
JOGO = '/Game/Trechos'                                   # tudo que este programa importa fica aqui
LIMITE_MM, CELULA, FOLGA, DESCE_MAX, SOBE_MAX = 5.0, .005, .03, .03, .01      # metros, menos a primeira
NAO_APOIA = re.compile(r'folha|mato|papel|papeis|papéis|fio|letreiro|vidro|toldo|neon|aceso', re.I)      # nada se assenta em cima disto
SEM_COLISAO = re.compile(r'folha|mato|papeis|papéis|letreiro_face|neon|aceso|faixas|recortes', re.I)
T, K, S = 'CH_trecho:', 'CH_chave:', 'CH_some:'          # etiquetas nos atores: é por elas que rodar de novo não duplica e que o desfaz funciona
ADOTADO, TRAVA, ANTES = 'CH_adotado', 'CH_trava', 'CH_antes:'

# ------------------------------------------------------------------ conta e glTF, sem Unreal
def ue(p): return (p[0]*100, p[2]*100, p[1]*100)         # metros, Y para cima -> cm, Z para cima
def ue_quat(q): return (-q[0], -q[2], -q[1], q[3])
def mat(q, s=(1, 1, 1)):
    x, y, z, w = q; n = math.sqrt(x*x+y*y+z*z+w*w) or 1; x, y, z, w = x/n, y/n, z/n, w/n
    return ((1-2*(y*y+z*z))*s[0], 2*(x*y-z*w)*s[1], 2*(x*z+y*w)*s[2], 2*(x*y+z*w)*s[0], (1-2*(x*x+z*z))*s[1], 2*(y*z-x*w)*s[2], 2*(x*z-y*w)*s[0], 2*(y*z+x*w)*s[1], (1-2*(x*x+y*y))*s[2])
def qmul(a, b): ax, ay, az, aw = a; bx, by, bz, bw = b; return (aw*bx+ax*bw+ay*bz-az*by, aw*by-ax*bz+ay*bw+az*bx, aw*bz+ax*by-ay*bx+az*bw, aw*bw-ax*bx-ay*by-az*bz)
def aplica(m, t, p): x, y, z = p; return (m[0]*x+m[1]*y+m[2]*z+t[0], m[3]*x+m[4]*y+m[5]*z+t[1], m[6]*x+m[7]*y+m[8]*z+t[2])
def cantos(lo, hi): return [(x, y, z) for x in (lo[0], hi[0]) for y in (lo[1], hi[1]) for z in (lo[2], hi[2])]
def caixa(ps): return tuple(min(p[i] for p in ps) for i in range(3)), tuple(max(p[i] for p in ps) for i in range(3))

class Gltf:
    cache = {}
    def __new__(cls, f):
        f = os.path.normpath(f)
        if f not in cls.cache: o = super().__new__(cls); o._le(f); cls.cache[f] = o
        return cls.cache[f]
    def _le(self, f):
        self.f = f; b = open(f, 'rb').read(); self.bins = None
        if b[:4] == b'glTF':
            n = struct.unpack('<I', b[12:16])[0]; self.j = json.loads(b[20:20+n]); self.bins = [b[28+n:]]
        else: self.j = json.loads(b.decode('utf8'))
        self.nos = {}                                    # nome -> {malha, t, q, s} já no mundo do arquivo
        def desce(i, t, q, s):
            n = self.j['nodes'][i]; m = mat(q, s); t2 = aplica(m, t, n.get('translation') or (0, 0, 0)); q2 = qmul(q, tuple(n.get('rotation') or (0, 0, 0, 1))); s2 = tuple(a*b for a, b in zip(s, n.get('scale') or (1, 1, 1)))
            if 'mesh' in n: self.nos[n.get('name') or 'no_%d' % i] = dict(malha=n['mesh'], t=t2, q=q2, s=s2)
            for c in n.get('children') or []: desce(c, t2, q2, s2)
        filhos = {c for n in self.j['nodes'] for c in n.get('children') or []}
        for i in range(len(self.j['nodes'])):
            if i not in filhos: desce(i, (0, 0, 0), (0, 0, 0, 1), (1, 1, 1))
    def prims(self, no): return self.j['meshes'][self.nos[no]['malha']]['primitives']
    def nome_malha(self, no): return self.j['meshes'][self.nos[no]['malha']].get('name') or no
    def caixa(self, no):                                 # caixa da malha, sem o lugar do nó
        a = [self.j['accessors'][p['attributes']['POSITION']] for p in self.prims(no)]; return tuple(min(x['min'][i] for x in a) for i in range(3)), tuple(max(x['max'][i] for x in a) for i in range(3))
    def tris(self, no): return sum((self.j['accessors'][p['indices']]['count'] if 'indices' in p else self.j['accessors'][p['attributes']['POSITION']]['count'])//3 for p in self.prims(no))
    def materiais(self, no): return [self.j['materials'][p['material']] for p in self.prims(no) if 'material' in p]
    def sem_nanite(self, no): return self.tris(no) < 1000 or any(m.get('alphaMode', 'OPAQUE') != 'OPAQUE' or 'KHR_materials_transmission' in (m.get('extensions') or {}) for m in self.materiais(no))
    def arquivos(self): return [os.path.normpath(os.path.join(os.path.dirname(self.f), x['uri'])) for k in ('buffers', 'images') for x in self.j.get(k, []) if x.get('uri') and not x['uri'].startswith('data:')]
    def assina(self):
        h = hashlib.sha1()
        for f in [self.f] + sorted(set(self.arquivos())):
            if os.path.exists(f):
                with open(f, 'rb') as a: h.update(a.read())
            else: h.update(b'?')
        return h.hexdigest()
    def _ler(self, i):
        a = self.j['accessors'][i]; v = self.j['bufferViews'][a['bufferView']]
        if self.bins is None: self.bins = [open(os.path.join(os.path.dirname(self.f), b['uri']), 'rb').read() for b in self.j['buffers']]
        n = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4}[a['type']]; c = {5126: 'f', 5125: 'I', 5123: 'H', 5121: 'B'}[a['componentType']]; tam = struct.calcsize(c)*n; o = v.get('byteOffset', 0)+a.get('byteOffset', 0); b = self.bins[v['buffer']]; passo = v.get('byteStride') or tam; r = array.array(c)
        r.frombytes(b[o:o+tam*a['count']] if passo == tam else b''.join(b[o+k*passo:o+k*passo+tam] for k in range(a['count']))); return r
    def triangulos(self, no):                            # lista de (x[], y[], z[], indices) no espaço da malha
        for p in self.prims(no): v = self._ler(p['attributes']['POSITION']); yield v[0::3], v[1::3], v[2::3], (self._ler(p['indices']) if 'indices' in p else range(len(v)//3))
    def solta(self): self.bins = None

def move(x, y, z, m, t): a, b, c, d, e, f, g, h, i = m; return [a*p+b*q+c*r+t[0] for p, q, r in zip(x, y, z)], [d*p+e*q+f*r+t[1] for p, q, r in zip(x, y, z)], [g*p+h*q+i*r+t[2] for p, q, r in zip(x, y, z)]

# mapa de alturas numa grade de 5 mm: d[celula] = menor (sinal 1) ou maior (sinal -1) altura
def risca(d, tri, sinal, teto=None):
    ax, ay, az, bx, by, bz, cx, cy, cz = tri; C = CELULA
    def poe(k, y):
        if teto is not None:
            t = teto.get(k)
            if t is None or y > t+FOLGA: return          # acima do fundo da coisa: é encosto ou braço de cadeira, não apoio
        v = d.get(k)
        if v is None or (y < v if sinal > 0 else y > v): d[k] = y
    for x, y, z in ((ax, ay, az), (bx, by, bz), (cx, cy, cz)): poe((math.floor(x/C), math.floor(z/C)), y)
    i0, i1 = math.floor(min(ax, bx, cx)/C), math.floor(max(ax, bx, cx)/C); k0, k1 = math.floor(min(az, bz, cz)/C), math.floor(max(az, bz, cz)/C)
    if i0 == i1 and k0 == k1: return
    det = (bz-cz)*(ax-cx)+(cx-bx)*(az-cz)
    if abs(det) < 1e-14: return
    if teto is not None and (i1-i0)*(k1-k0) > 4*len(teto): cel = teto.keys()      # triângulo enorme: olha só onde a coisa está
    else: cel = ((i, k) for i in range(i0, i1+1) for k in range(k0, k1+1))
    for i, k in cel:
        x, z = (i+.5)*C, (k+.5)*C; u = ((bz-cz)*(x-cx)+(cx-bx)*(z-cz))/det; v = ((cz-az)*(x-cx)+(ax-cx)*(z-cz))/det
        if u >= 0 and v >= 0 and u+v <= 1: poe((i, k), u*ay+v*by+(1-u-v)*cy)

def ref(nome, pasta):                                    # onde está o arquivo velho citado em troca.some
    for b in (os.path.join(EXPORTA, 'obra'), EXPORTA, pasta, PRONTOS, RAIZ):
        if os.path.exists(os.path.join(b, nome)): return os.path.normpath(os.path.join(b, nome))

# lê rua.json ou encaixe.json e devolve sempre a mesma forma
def le_trecho(id):
    pasta = os.path.join(PRONTOS, *id.split('/')); W = dict(id=id, pasta=pasta, fixos=[], vizinhos=[], some=[], soltos=[], luzes=[], mascaras=[], a_mao=[], faltou=[]); nomes = os.listdir(pasta); fj = next((n for n in ('rua.json', 'encaixe.json') if n in nomes), None)
    if not fj: raise ValueError('%s: sem rua.json nem encaixe.json' % id)
    J = json.load(open(os.path.join(pasta, fj), encoding='utf8')); W['origem_no_jogo'] = J.get('origem_no_jogo'); W['mascaras'] = [os.path.join(pasta, n) for n in sorted(nomes) if n.startswith('M_') and n.endswith('.png')]
    def unidade(s, u, k, arq): return dict(chave='%s/%s/%d' % (os.path.basename(arq), s['malha'], k), arquivo=arq, malha=s['malha'], massa=s.get('massa_kg'), material=s.get('material'), nota=s.get('nota'), pos=tuple(u['pos']), quat=tuple(u['quat']), esc=u.get('esc', 1.), cm=tuple(u['unreal']['pos_cm']) if 'unreal' in u else ue(u['pos']))
    if fj == 'rua.json':
        soltas = {s['arquivo'] for s in J.get('soltos', [])}
        for e in J['troca'].get('entra', []):
            if e+'.gltf' not in soltas: W['fixos'].append(os.path.join(pasta, e+'.gltf'))
        W['vizinhos'] = list(J['troca'].get('vizinho', [])); W['some'] = [(a, n) for a, l in J['troca'].get('some', {}).items() for n in l]
        for s in J.get('soltos', [])+J.get('de_fora', []):
            for k, u in enumerate(s['unidades']): W['soltos'].append(unidade(s, u, k, os.path.normpath(os.path.join(pasta, s['arquivo']))))
        W['luzes'] = J.get('luzes', [])
        if 'pingos' in J: W['a_mao'].append('pingos (%s): Niagara na linha %s cm, um a cada %s m' % (J['pingos']['onde'], J['pingos']['unreal_cm'], J['pingos']['cada_m']))
        if 'agua_corre' in J: W['a_mao'].append('água correndo na sarjeta: '+J['agua_corre']['nota'])
        if 'porta' in J: W['a_mao'].append('fechar a loja: '+json.dumps(J['porta'], ensure_ascii=False))
    else:                                                # casa com encaixe.json: tudo já vem no lugar, no espaço da pasta
        fora = {'vizinhanca.gltf', 'luz.gltf', 'soltos.gltf'}; W['fixos'] = [os.path.join(pasta, n) for n in sorted(nomes) if n.endswith('.gltf') and n not in fora]
        if 'soltos.gltf' in nomes:
            f = os.path.join(pasta, 'soltos.gltf'); g = Gltf(f)
            for n, o in g.nos.items(): W['soltos'].append(dict(chave='soltos.gltf/%s/0' % n, arquivo=f, malha=n, massa=None, material=None, nota=None, pos=o['t'], quat=o['q'], esc=1., cm=ue(o['t'])))
            W['faltou'].append('soltos.gltf: sem massa nem pivô no arquivo; entram parados, sem física')
        if 'luz.gltf' in nomes: W['fixos'].append(os.path.join(pasta, 'luz.gltf'))
        if 'luz' in J: l = J['luz']; W['luzes'] = [dict(nome=l['nome'], lumens=l['lumens'], kelvin=l['kelvin'], aponta=None, nota='', unreal=dict(pos_cm=ue(l['pos']), tipo='PointLight', tamanho_cm=[l['raio_m']*200]))]
        W['a_mao'].append('a sala de %s entra com a origem %s cm (este programa não a importa)' % (J.get('pasta'), J.get('unreal_cm'))); W['a_mao'].append(J.get('porta_por_fora', ''))
        if any('provisorio' in f for f in W['fixos']): W['a_mao'].append('provisorio.gltf entrou: apague quando os cômodos novos chegarem')
    for a in J.get('troca', {}).get('some', {}):
        if not ref(a, pasta): W['faltou'].append('arquivo velho %s não achado: não sei onde esconder' % a)
    for f in W['fixos']+[u['arquivo'] for u in W['soltos']]:
        if not os.path.exists(f): W['faltou'].append('arquivo %s não existe' % os.path.relpath(f, RAIZ))
        else: W['faltou'] += ['%s pede %s, que não existe' % (os.path.basename(f), os.path.basename(x)) for x in Gltf(f).arquivos() if not os.path.exists(x)]
    W['faltou'] = list(dict.fromkeys(W['faltou'])); W['fixos'] = [f for f in W['fixos'] if os.path.exists(f)]
    bons = []
    for u in W['soltos']:
        if not os.path.exists(u['arquivo']): continue
        g = Gltf(u['arquivo'])
        if u['malha'] != '*' and u['malha'] not in g.nos: W['faltou'].append('%s não tem a malha %s' % (os.path.basename(u['arquivo']), u['malha'])); continue
        e = max(abs(a-b) for a, b in zip(u['cm'], ue(u['pos'])))
        if e > .02: W['faltou'].append('%s: pos e unreal.pos_cm discordam em %.1f mm; usei pos_cm' % (u['chave'], e*10))
        bons.append(u)
    W['soltos'] = bons; return W

def vizinho_arquivo(nome, pasta):                        # os vizinho_* moram numa pasta só, mesmo quando outro trecho os cita
    f = os.path.join(pasta, nome+'.gltf')
    if os.path.exists(f): return f
    for d in sorted(os.listdir(PRONTOS)):
        f = os.path.join(PRONTOS, d, nome+'.gltf')
        if os.path.exists(f): return f

def nos_do(u): g = Gltf(u['arquivo']); return [n for n in g.nos if u['malha'] in ('*', n)]
def lugar_no(u, no):                                     # nó de uma peça solta, no mundo do trecho. Malha única: o pivô dela já é o do json
    o = Gltf(u['arquivo']).nos[no]; s = u['esc']
    if u['malha'] != '*' : return u['pos'], u['quat'], (s, s, s)
    return aplica(mat(u['quat'], (s, s, s)), u['pos'], o['t']), qmul(u['quat'], o['q']), tuple(s*e for e in o['s'])

# assenta: para cada solto, quanto descer (ou subir) para encostar. Conta feita na malha do arquivo, não na colisão da Unreal
def assenta(W, extras=()):
    us = W['soltos']; mundo = {}
    for u in us:
        l = []
        for n in nos_do(u):
            p, q, s = lugar_no(u, n); m = mat(q, s)
            for x, y, z, i in Gltf(u['arquivo']).triangulos(n): l.append(move(x, y, z, m, p)+(i,))
        low = {}
        for x, y, z, i in l:
            for a in range(0, len(i), 3): p, q, r = i[a], i[a+1], i[a+2]; risca(low, (x[p], y[p], z[p], x[q], y[q], z[q], x[r], y[r], z[r]), 1)
        mundo[u['chave']] = [l, low]
    G = .25; zona = {}
    for u in us:
        for i, k in mundo[u['chave']][1]: zona.setdefault((math.floor(i*CELULA/G), math.floor(k*CELULA/G)), set()).add(u['chave'])
    alto = {u['chave']: {} for u in us}; y0 = {u['chave']: min(mundo[u['chave']][1].values()) for u in us}
    def chao(f):
        g = Gltf(f)
        for n, o in g.nos.items():
            if NAO_APOIA.search(n): continue
            m = mat(o['q'], o['s'])
            for x, y, z, i in g.triangulos(n):
                x, y, z = move(x, y, z, m, o['t'])
                for a in range(0, len(i), 3):
                    p, q, r = i[a], i[a+1], i[a+2]; xa, xb, xc, za, zb, zc = x[p], x[q], x[r], z[p], z[q], z[r]; i0, i1, k0, k1 = min(xa, xb, xc)//G, max(xa, xb, xc)//G, min(za, zb, zc)//G, max(za, zb, zc)//G
                    if i0 == i1 and k0 == k1:
                        quem = zona.get((i0, k0))
                        if not quem: continue
                    else:
                        quem = set()
                        if (i1-i0)*(k1-k0) > len(zona): [quem.update(v) for (a1, b1), v in zona.items() if i0 <= a1 <= i1 and k0 <= b1 <= k1]
                        else: [quem.update(zona.get((a1, b1), ())) for a1 in range(int(i0), int(i1)+1) for b1 in range(int(k0), int(k1)+1)]
                    for c in quem:
                        if min(y[p], y[q], y[r]) < y0[c]+1.5: risca(alto[c], (xa, y[p], za, xb, y[q], zb, xc, y[r], zc), -1, mundo[c][1])
        g.solta()
    for f in list(W['fixos'])+list(extras): chao(f)
    res = {}; feitos = []
    for u in sorted(us, key=lambda u: y0[u['chave']]):   # de baixo para cima: quem desce leva junto a conta de quem está em cima
        c = u['chave']; l, low = mundo[c]; sobre = {}; meu = [b for b in (caixa([(i*CELULA, 0, k*CELULA) for i, k in low]),)][0]
        for o, dy in feitos:
            lo, hi = mundo[o][2]
            if lo[0] > meu[1][0]+CELULA or hi[0] < meu[0][0] or lo[2] > meu[1][2]+CELULA or hi[2] < meu[0][2] : continue
            for x, y, z, i in mundo[o][0]:
                for a in range(0, len(i), 3):
                    p, q, r = i[a], i[a+1], i[a+2]
                    if max(x[p], x[q], x[r]) < meu[0][0] or min(x[p], x[q], x[r]) > meu[1][0]+CELULA or max(z[p], z[q], z[r]) < meu[0][2] or min(z[p], z[q], z[r]) > meu[1][2]+CELULA: continue
                    risca(sobre, (x[p], y[p]+dy, z[p], x[q], y[q]+dy, z[q], x[r], y[r]+dy, z[r]), -1, low)
        def vao(h): return min(((low[k]-h[k], k) for k in h), default=(None, None))
        a, ka = vao(alto[c]); b, kb = vao(sobre); dy = 0.; est = 'ok'
        if a is not None and a < 0:                      # um grão do chão pode furar a peça; quem manda é o contato, não o grão
            e = sorted(low[k]-h for k, h in alto[c].items() if low[k]-h < .005); a = e[int(.05*len(e))]
        lado = b is not None and b < -.0005              # outro solto encostado de lado: conta como apoio, e a altura fica como veio
        v, k = min(((e, q) for e, q in ((a, ka), (None if b is None else max(b, 0.), kb)) if e is not None), default=(None, None))
        if v is None: est = 'sem_apoio'
        elif v > DESCE_MAX: est = 'boiando'
        elif v > .0005: dy = -v
        elif a is not None and a < -.0005:
            if a < -SOBE_MAX: est = 'enterrado'
            else: dy = -a                                # só o chão empurra para cima; coisa mole encostada em outra fica como veio
        res[c] = dict(antes=None if v is None else v*1000, move=dy*1000, depois=None if v is None else (v+dy)*1000, estado=est, em='chão' if v is not None and v == a else 'outro solto', encosta=lado, toca=None if k is None else ((k[0]+.5)*CELULA, low[k]+dy, (k[1]+.5)*CELULA))
        mundo[c].append(caixa([p for x, y, z, _ in l for p in ((min(x), min(y), min(z)), (max(x), max(y), max(z)))])); feitos.append((c, dy))
    return res

def confere(ids):                                        # roda em qualquer PC: arquivos, contas e chão. Serve para quem entrega, antes de publicar
    ruim = 0
    for id in ids:
        W = le_trecho(id); t = time.time(); r = assenta(W, irmaos_chao(W)); print('\n== %s: %d arquivos fixos, %d soltos, %d luzes (%.0f s)' % (id, len(W['fixos']), len(W['soltos']), len(W['luzes']), time.time()-t))
        for l in W['faltou']: print('  FALTA  '+l); ruim += 1
        ruim += imprime_chao(r)
    return ruim
def irmaos_chao(W):                                      # o chão dos trechos vizinhos também segura quem está na beirada
    l = []
    for d in sorted(os.listdir(PRONTOS)):
        f = os.path.join(PRONTOS, d, 'rua.json')
        if d != W['id'] and os.path.exists(f) and W['origem_no_jogo'] and json.load(open(f, encoding='utf8')).get('origem_no_jogo') == W['origem_no_jogo'] and os.path.exists(os.path.join(PRONTOS, d, 'chao.gltf')): l.append(os.path.join(PRONTOS, d, 'chao.gltf'))
    return l
def imprime_chao(r):
    n = 0
    for c, x in r.items():
        if x['estado'] == 'sem_apoio': print('  CHÃO   %s: nada embaixo nos arquivos' % c); n += 1
        elif abs(x['depois']) > LIMITE_MM: print('  CHÃO   %s: %s, %.1f mm; não mexi' % (c, x['estado'], x['depois'])); n += 1
        elif x['move']: print('  assentei %s: %+.1f mm (em %s)' % (c, x['move'], x['em']))
    return n

# ------------------------------------------------------------------ daqui para baixo, só no editor
class Rel:
    def __init__(s): s.entrou, s.faltou, s.api, s.mao, s.chao = [], [], [], [], []
R = Rel()
def poe(o, prop, v):                                     # nome de propriedade que mudou na 5.9 vira linha no relatório, não derruba o resto
    try: o.set_editor_property(prop, v); return True
    except Exception as e: R.api.append('%s.%s: %s' % (type(o).__name__, prop, str(e).split('\n')[0][:120])); return False
def tenta(oque, f, *a):
    try: return f(*a)
    except Exception as e: R.api.append('%s: %s' % (oque, str(e).split('\n')[0][:160]))
def EAL(): return unreal.EditorAssetLibrary
def atores(): return [a for a in unreal.get_editor_subsystem(unreal.EditorActorSubsystem).get_all_level_actors() if a]
def tags(a): return [str(t) for t in a.get_editor_property('tags')]
def grava_tags(a, l): a.set_editor_property('tags', [unreal.Name(t) for t in l])
def tag(a, pre): return next((t[len(pre):] for t in tags(a) if t.startswith(pre)), None)
def malha_unica(a):                                      # (componente, malha) se o ator tem uma malha só
    c = [c for c in a.get_components_by_class(unreal.StaticMeshComponent) if not isinstance(c, unreal.InstancedStaticMeshComponent) and c.get_editor_property('static_mesh')]
    return (c[0], c[0].get_editor_property('static_mesh')) if len(c) == 1 else (None, None)
def limites(a): o, e = a.get_actor_bounds(False); return (o.x-e.x, o.y-e.y, o.z-e.z), (o.x+e.x, o.y+e.y, o.z+e.z)
def longe(a, b): return max(abs(x-y) for p, q in zip(a, b) for x, y in zip(p, q))
def caixa_ue(g, no, t, q, s): lo, hi = g.caixa(no); m = mat(q, s); return caixa([ue(aplica(m, t, p)) for p in cantos(lo, hi)])
def soma(c, d): return tuple(tuple(x+y for x, y in zip(p, d)) for p in c)
def fonte(m): 
    try: return str(m.get_editor_property('asset_import_data').get_first_filename())
    except Exception: return ''
def limpa(n): return re.sub(r'[^0-9A-Za-z_]', '_', n)

def f_estado(): return os.path.join(unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_saved_dir()), 'Trechos', 'estado.json')
def le_estado(): return json.load(open(f_estado(), encoding='utf8')) if os.path.exists(f_estado()) else {}
def grava_estado(e): os.makedirs(os.path.dirname(f_estado()), exist_ok=True); json.dump(e, open(f_estado(), 'w', encoding='utf8'), indent=1)
def ajustes(id):                                         # o que o PC decidiu e não pode se perder quando o trecho for importado de novo
    f = os.path.join(AQUI, 'ajustes.json'); J = json.load(open(f, encoding='utf8')) if os.path.exists(f) else {}; r = {}
    for k in ('*', id):
        for a, b in (J.get(k) or {}).items(): r.setdefault(a, {}).update(b) if isinstance(b, dict) else r.__setitem__(a, b)
    return r

def pilha(nanite, com_mat):                              # cópia das regras de importação de glTF da própria Unreal, com as nossas opções
    pasta = JOGO+'/_regras'; l = []
    for orig in ('DefaultGLTFAssetsPipeline', 'DefaultGLTFPipeline'):
        alvo = '%s/%s_%d%d' % (pasta, orig, nanite, com_mat)
        p = EAL().load_asset(alvo) if EAL().does_asset_exist(alvo) else tenta('copiar '+orig, EAL().duplicate_asset, '/Interchange/Pipelines/'+orig, alvo)
        if p: l.append(p)
        else: R.api.append('regra de importação %s não achada; usei a padrão. Confira Nanite e malhas separadas' % orig)
    if not l: return None
    p = l[0]; m = p.get_editor_property('mesh_pipeline'); c = p.get_editor_property('common_meshes_properties')
    poe(m, 'combine_static_meshes_behavior', unreal.InterchangeCombineStaticMeshesBehavior.DO_NOT_COMBINE); poe(m, 'build_nanite', nanite); poe(m, 'collision', False); poe(m, 'generate_lightmap_u_vs', False)
    poe(c, 'bake_meshes', False); poe(c, 'recompute_normals', False); poe(c, 'vertex_color_import_option', unreal.InterchangeVertexColorImportOption.IVCIO_REPLACE)
    if not com_mat: poe(p.get_editor_property('material_pipeline'), 'import_materials', False); poe(p.get_editor_property('material_pipeline').get_editor_property('texture_pipeline'), 'import_textures', False)
    o = unreal.InterchangePipelineStackOverride()
    for q in l: o.add_pipeline(q)
    return o
def importa(f, destino, opcoes=None):
    t = unreal.AssetImportTask(); poe(t, 'filename', f.replace('\\', '/')); poe(t, 'destination_path', destino); poe(t, 'automated', True); poe(t, 'replace_existing', True); poe(t, 'save', False); poe(t, 'async_', False)
    if opcoes: poe(t, 'options', opcoes)
    unreal.AssetToolsHelpers.get_asset_tools().import_asset_tasks([t])
def assets(d, cls): return [a for a in (EAL().load_asset(p) for p in EAL().list_assets(d, True, False)) if isinstance(a, cls)] if EAL().does_directory_exist(d) else []

def acerta_textura(t, aj):
    n = t.get_name(); l = n.lower(); dado = l.endswith('_orm') or l.startswith('m_')
    if l.endswith('_normal') or '_normal_' in l: q = dict(srgb=False, compression_settings=unreal.TextureCompressionSettings.TC_NORMALMAP, flip_green_channel=True, lod_group=unreal.TextureGroup.TEXTUREGROUP_WORLD_NORMAL_MAP)
    elif dado: q = dict(srgb=False, compression_settings=unreal.TextureCompressionSettings.TC_MASKS)
    else: q = dict(srgb=True)
    grande = 'asfalto' in l and (l.endswith('_cor') or l.endswith('_normal')); teto = (aj.get('textura_max') or {}).get(n, 0 if grande else 2048); mudou = False
    if teto: q['max_texture_size'] = min(x for x in (teto, t.get_editor_property('max_texture_size')) if x)      # se o PC já cortou mais, fica o corte dele
    for k, v in q.items():
        if t.get_editor_property(k) != v: mudou |= poe(t, k, v)
    return mudou
def acerta_malha(m, g, no, solto, material):
    sub = unreal.get_editor_subsystem(unreal.StaticMeshEditorSubsystem); quer = not g.sem_nanite(no); ns = m.get_editor_property('nanite_settings')
    if ns.get_editor_property('enabled') != quer: ns.set_editor_property('enabled', quer); tenta('nanite '+no, sub.set_nanite_settings, m, ns, True)
    if solto: tenta('colisão de '+no, sub.set_convex_decomposition_collisions, m, 1 if material == 'fruta' else 12, 24, 100000)
    else: b = m.get_editor_property('body_setup'); b and poe(b, 'collision_trace_flag', unreal.CollisionTraceFlag.CTF_USE_COMPLEX_AS_SIMPLE)
def forca_emissiva(g, d, aj):                            # extras.forca não passa pelo importador
    for m in g.j.get('materials', []):
        f = (m.get('extras') or {}).get('forca')
        if not f or m['name'] in (aj.get('materiais') or {}): continue
        mi = next((a for a in assets(d, unreal.MaterialInstanceConstant) if limpa(m['name']) in a.get_name()), None); ps = [str(p) for p in unreal.MaterialEditingLibrary.get_scalar_parameter_names(mi)] if mi else []; p = next((p for p in ps if 'emissi' in p.lower() and re.search('strength|force|intens', p.lower())), None)
        if p: unreal.MaterialEditingLibrary.set_material_instance_scalar_parameter_value(mi, p, float(f))
        else: R.mao.append('%s: ponha força %s no emissivo à mão' % (m['name'], f))

def traz(f, destino, est, aj, soltos=None, com_mat=True):      # importa se mudou; devolve {nó: malha}
    g = Gltf(f); s = g.assina()+str(int(com_mat)); chave = destino+'|'+os.path.basename(f); acha = {}; ja = est.setdefault('arquivos', {})
    def procura():
        ms = {a.get_name(): a for a in assets(destino, unreal.StaticMesh)}; r = {}
        for n in g.nos:
            for q in (n, g.nome_malha(n)):
                m = next((ms[a] for a in ms if a == limpa(q) or a in ('SM_'+limpa(q), limpa(os.path.basename(f).split('.')[0]+'_'+q))), None)
                if m: r[n] = m; break
        return r
    if ja.get(chave) == s: acha = procura()
    if len(acha) < len(g.nos):
        antes = {t.get_name(): t.get_editor_property('max_texture_size') for t in assets(destino, unreal.Texture2D)}
        importa(f, destino, pilha(any(not g.sem_nanite(n) for n in g.nos), com_mat)); acha = procura()
        for t in assets(destino, unreal.Texture2D):
            if antes.get(t.get_name()): poe(t, 'max_texture_size', antes[t.get_name()])
            acerta_textura(t, aj)
        for n, m in acha.items(): acerta_malha(m, g, n, soltos is not None, (soltos or {}).get(n))
        forca_emissiva(g, destino, aj); EAL().save_directory(destino, True, True); ja[chave] = s; R.entrou.append('importado %s: %d malhas' % (os.path.basename(f), len(acha)))
    for n in g.nos:
        if n not in acha: R.faltou.append('%s: a malha %s não apareceu depois de importar' % (os.path.basename(f), n)); ja.pop(chave, None)
    return acha
def onde_pivo(g, no, m):                                 # mede a malha importada: 'no' = pivô do nó; 'zero' = o lugar veio assado nos vértices
    b = m.get_bounding_box(); b = ((b.min.x, b.min.y, b.min.z), (b.max.x, b.max.y, b.max.z)); o = g.nos[no]; a = longe(b, caixa_ue(g, no, (0, 0, 0), (0, 0, 0, 1), (1, 1, 1))); z = longe(b, caixa_ue(g, no, o['t'], o['q'], o['s']))
    if min(a, z) > 1: return None                        # mais de 1 cm fora nas duas contas: escala ou eixo errado
    return 'no' if a <= z else 'zero'

def rot(q): return unreal.Quat(*ue_quat(q)).rotator()
def poe_lugar(a, cm, q, s): a.set_actor_location_and_rotation(unreal.Vector(*cm), rot(q), False, True); a.set_actor_scale3d(unreal.Vector(s[0], s[2], s[1]))
class Mapa:
    def __init__(s, desloca):
        s.d = desloca; s.todos = []; s.meus = {}
        for a in atores():
            t = tag(a, T)
            if t: s.meus[(t, tag(a, K))] = a
            else:
                c, m = malha_unica(a)
                if m: s.todos.append((a, m, limites(a)))
    adotar = True
    def parecido(s, nome, cx, tol, cabe=lambda a, m: True): return [a for a, m, l in s.todos if longe(l, cx) < tol and (limpa(nome) in m.get_name() or nome in a.get_actor_label()) and cabe(a, m)]
def escondido(a): return bool(a.get_editor_property('hidden'))
def esconde(a, quem):
    l = tags(a)
    if not any(t.startswith(ANTES) for t in l): l.append(ANTES+'%d%d' % (escondido(a), bool(a.get_actor_enable_collision())))
    if S+quem not in l: l.append(S+quem)
    grava_tags(a, l); a.set_actor_hidden_in_game(True); a.set_is_temporarily_hidden_in_editor(True); a.set_actor_enable_collision(False)
def mostra(a):
    b = tag(a, ANTES) or '01'; h = b[0] == '1'; a.set_actor_hidden_in_game(h); a.set_is_temporarily_hidden_in_editor(h); a.set_actor_enable_collision(b[1] == '1'); grava_tags(a, [t for t in tags(a) if not t.startswith((S, ANTES))])
def nasce(M, W, chave, obj, cm, q, s, rotulo):
    k = (W, chave); a = M.meus.get(k); novo = a is None
    if novo:
        a = unreal.get_editor_subsystem(unreal.EditorActorSubsystem).spawn_actor_from_object(obj, unreal.Vector(*cm))
        if not a: R.faltou.append('%s: a Unreal não criou o ator' % chave); return None, False
        a.set_actor_label(rotulo); a.set_folder_path('Trechos/'+W); grava_tags(a, tags(a)+[T+W, K+chave]); M.meus[k] = a
    if ADOTADO not in tags(a) and TRAVA not in tags(a):
        c, m = malha_unica(a)
        if c and isinstance(obj, unreal.StaticMesh) and m != obj: c.set_static_mesh(obj)
        poe_lugar(a, cm, q, s)
    return a, novo
def adota(M, W, chave, nome, cx, velho_ok=lambda a, m: True, dono=None):      # já montado à mão no mesmo lugar: põe etiqueta e não mexe
    if (W, chave) in M.meus: return M.meus[(W, chave)]
    c = [a for a in M.parecido(nome, cx, 5, velho_ok) if not escondido(a)]
    if not c: return None
    if not M.adotar: [esconde(a, dono or W) for a in c]; R.entrou.append('a montagem à mão de %s ficou escondida; o desfaz traz de volta' % chave); return None
    a = c[0]; grava_tags(a, tags(a)+[T+W, K+chave, ADOTADO]); M.meus[(W, chave)] = a; M.todos = [x for x in M.todos if x[0] != a]; R.entrou.append('já estava montado, adotei sem mexer: '+chave); return a
def materiais(a, aj, velho=None):
    c, m = malha_unica(a)
    if not c: return
    tr = aj.get('materiais') or {}; cv, mv = malha_unica(velho) if velho else (None, None); herda = {str(n): cv.get_material(i) for i, n in enumerate(cv.get_material_slot_names())} if cv else {}
    for i, n in enumerate(c.get_material_slot_names()):
        n = str(n); x = EAL().load_asset(tr[n]) if n in tr else herda.get(n)
        if x: c.set_material(i, x)
        elif velho: R.faltou.append('%s: o material %s não existe na peça velha' % (a.get_actor_label(), n))
        elif n in tr: R.faltou.append('ajustes.json: %s não achado' % tr[n])

def acerta_velhos(M, est, instalados):
    # estado desejado = soma dos trechos montados. Um vizinho_* entra quando a peça que ele substitui está na lista de "some" de alguém
    some = {}; viz = {}
    for id in instalados:
        W = le_trecho(id)
        for arq, no in W['some']: some.setdefault((arq, no), []).append(id)
        for v in W['vizinhos']: viz[v] = vizinho_arquivo(v, W['pasta'])
    velhos = {}; vf = {v: f for v, f in viz.items() if f}; de_vizinho = lambda a, m: 'vizinho_' in (fonte(m)+m.get_path_name()); R.faltou += ['%s.gltf não existe em prontos/' % v for v, f in viz.items() if not f]
    for (arq, no), quem in some.items():
        f = ref(arq, '')
        if not f or no not in Gltf(f).nos: R.faltou.append('esconder %s de %s: não achei no arquivo velho' % (no, arq)); continue
        g = Gltf(f); o = g.nos[no]; cx = soma(caixa_ue(g, no, o['t'], o['q'], o['s']), M.d); c = [a for a in M.parecido(no, cx, 10) if not de_vizinho(a, malha_unica(a)[1])]
        tem_viz = any(no in Gltf(x).nos for x in vf.values()); vis = [a for a in c if not escondido(a) or tag(a, S)]; inv = [a for a in c if a not in vis]
        if tem_viz and inv and vis and not any(tag(a, S) for a in vis): c = inv      # montagem à mão: a velha está escondida e a visível é o vizinho novo
        if len(c) > 1 and not all(escondido(a) for a in c): R.faltou.append('%s aparece %d vezes no mesmo lugar: esconda à mão' % (no, len(c))); continue
        if not c: R.faltou.append('esconder %s: não está no mapa (a até 10 cm do lugar), ou está dentro de um Blueprint' % no); continue
        for a in c: velhos[no] = a; [esconde(a, q) for q in quem]
        R.entrou.append('escondido '+no)
    for a in atores():                                   # quem saiu da lista volta a aparecer
        q = [t[len(S):] for t in tags(a) if t.startswith(S)]
        if q and not any(x in instalados for x in q): mostra(a); R.entrou.append('voltou a aparecer: '+a.get_actor_label())
        elif q: grava_tags(a, [t for t in tags(a) if not t.startswith(S) or t[len(S):] in instalados])
    quer = set()
    for v, f in vf.items():
        g = Gltf(f)
        for no, o in g.nos.items():
            if not any(no == n for _, n in some): continue
            ch = 'vizinho/%s/%s' % (v, no); quer.add(ch); cx = soma(caixa_ue(g, no, o['t'], o['q'], o['s']), M.d)
            if adota(M, '_vizinho', ch, no, cx, lambda a, m: a is not velhos.get(no) and not tag(a, S), next(q for (_, n), q in some.items() if n == no)[0]): continue
            if no not in velhos: R.faltou.append('%s não entrou: sem achar a peça velha, ficaria dobrado' % v); quer.discard(ch); continue
            m = traz(f, JOGO+'/_vizinho/'+v, est, {}, com_mat=False).get(no)
            if m: a = coloca_fixo(M, '_vizinho', ch, g, no, m); a and materiais(a, {}, velhos[no])
    for (t, ch), a in list(M.meus.items()):
        if t == '_vizinho' and ch not in quer: tira(a); del M.meus[(t, ch)]
def tira(a):
    if ADOTADO in tags(a): grava_tags(a, [t for t in tags(a) if not t.startswith((T, K)) and t != ADOTADO])
    else: unreal.get_editor_subsystem(unreal.EditorActorSubsystem).destroy_actor(a)
def coloca_fixo(M, W, ch, g, no, m):
    p = onde_pivo(g, no, m)
    if not p: b = m.get_bounding_box(); R.faltou.append('%s: a malha importada não tem o tamanho do arquivo (escala ou eixo). Não pus' % ch); return None
    o = g.nos[no]; t, q, s = (o['t'], o['q'], o['s']) if p == 'no' else ((0, 0, 0), (0, 0, 0, 1), (1, 1, 1)); a, _ = nasce(M, W, ch, m, soma((ue(t),), M.d)[0], q, s, '%s_%s' % (W.strip('_'), no))
    if a and SEM_COLISAO.search(no): a.set_actor_enable_collision(False)
    return a

def cor_da_nota(n): m = re.search(r'\(\s*([\d,.]+)\s*;\s*([\d,.]+)\s*;\s*([\d,.]+)\s*\)', n or ''); return [float(x.replace(',', '.')) for x in m.groups()] if m else None
def rumo(l):
    a = l.get('aponta')
    if not a: return (0, 0, -1)
    if 'virado' in (l.get('nota') or ''):                # neon do hotel: o "aponta" dos dois lados é igual no json, quem vale é a nota
        x = (a[2], 0, -a[0]); s = -1 if l['nome'].endswith('esquerda') else 1; a = tuple(s*e for e in x)
    return ue(a)
def luz(M, W, l, aj):
    u = l['unreal']; tipo = u.get('tipo', 'PointLight'); ch = 'luz/'+l['nome']; cls = {'RectLight': unreal.RectLight, 'SpotLight': unreal.SpotLight}.get(tipo, unreal.PointLight); a = M.meus.get((W, ch)); cm = soma((tuple(u['pos_cm']),), M.d)[0]; quer = (aj.get('luz') or {}).get(l['nome']); novo = a is None
    if novo:
        a = unreal.get_editor_subsystem(unreal.EditorActorSubsystem).spawn_actor_from_class(cls, unreal.Vector(*cm)); a.set_actor_label('%s_luz_%s' % (W, l['nome'])); a.set_folder_path('Trechos/'+W); grava_tags(a, tags(a)+[T+W, K+ch]); M.meus[(W, ch)] = a
    if TRAVA in tags(a): return
    d = rumo(l); a.set_actor_location_and_rotation(unreal.Vector(*cm), unreal.MathLibrary.make_rot_from_x(unreal.Vector(*d)), False, True); c = a.get_component_by_class(unreal.LocalLightComponent)
    if novo:                                             # rodar de novo não desfaz o acerto de cor e força feito no olho
        c.set_mobility(unreal.ComponentMobility.MOVABLE); poe(c, 'intensity_units', unreal.LightUnits.LUMENS); cor = cor_da_nota(l.get('nota')); t = u.get('tamanho_cm') or []
        if cor: c.set_light_color(unreal.LinearColor(*cor, 1), True); poe(c, 'use_temperature', False)
        elif l.get('kelvin'): poe(c, 'use_temperature', True); poe(c, 'temperature', float(l['kelvin']))
        elif 'vermelho' in (l.get('nota') or ''): c.set_light_color(unreal.LinearColor(1, .09, .05, 1), True)
        if tipo == 'RectLight' and len(t) == 2: poe(c, 'source_width', float(t[0])); poe(c, 'source_height', float(t[1]))
        elif t: poe(c, 'source_radius', t[0]/2.)
        poe(c, 'attenuation_radius', 800.); poe(c, 'intensity', float(quer or l['lumens'])); R.entrou.append('luz %s: %s lm%s' % (l['nome'], quer or l['lumens'], ' (ajustes.json; o arquivo pede %s)' % l['lumens'] if quer else ''))
    elif quer: poe(c, 'intensity', float(quer))

def solto(M, W, u, dz, est, aj, malhas):
    g = Gltf(u['arquivo']); base = os.path.basename(u['arquivo']); nos = nos_do(u); troca = (aj.get('substitutos') or {}).get(base); cm = (u['cm'][0]+M.d[0], u['cm'][1]+M.d[1], u['cm'][2]+M.d[2]+dz/10)
    if u['malha'] == '*':                                # coisa de várias peças: Blueprint do projeto, se houver; senão um ator por peça, parado
        if troca:
            o = EAL().load_asset(troca)
            if o: a, _ = nasce(M, W['id'], u['chave'], o, cm, u['quat'], (u['esc'],)*3, '%s_%s' % (W['id'], base.split('.')[0])); return a
            R.faltou.append('ajustes.json: %s não achado' % troca)
        perto = [a for a in atores() if not tag(a, T) and base.split('.')[0].lower() in a.get_actor_label().lower() and not escondido(a) and math.dist((a.get_actor_location().x, a.get_actor_location().y, a.get_actor_location().z), cm) < 100]
        if perto: a = perto[0]; grava_tags(a, tags(a)+[T+W['id'], K+u['chave'], ADOTADO]); R.entrou.append('já estava montado, adotei sem mexer: '+u['chave']); M.meus[(W['id'], u['chave'])] = a; return a
        if (W['id'], u['chave']) in M.meus: return M.meus[(W['id'], u['chave'])]
    pr = None
    for n in nos:
        ch = u['chave'] if u['malha'] != '*' else u['chave']+'/'+n; p, q, s = lugar_no(u, n); c2 = cm if u['malha'] != '*' else (ue(p)[0]+M.d[0], ue(p)[1]+M.d[1], ue(p)[2]+M.d[2]+dz/10); m = malhas.get((u['arquivo'], n))
        a = adota(M, W['id'], ch, n, soma(caixa_ue(g, n, p, q, s), M.d))
        if a: pr = pr or a; continue
        if not m: continue
        pv = onde_pivo(g, n, m)
        if not pv: R.faltou.append('%s: tamanho importado não bate com o arquivo' % ch); continue
        if pv == 'zero' and g.nos[n]['t'] != (0, 0, 0): R.faltou.append('%s: o pivô veio assado; reimporte com bake_meshes desligado' % ch); continue
        if u['massa'] is None and u['malha'] != '*': q, s, c2 = g.nos[n]['q'], g.nos[n]['s'], c2
        a, novo = nasce(M, W['id'], ch, m, c2, q, s, '%s_%s' % (W['id'], n)); pr = pr or a
        if not a: continue
        c, _ = malha_unica(a); materiais(a, aj)
        if u['material'] and 'CH_material:'+u['material'] not in tags(a): grava_tags(a, tags(a)+['CH_material:'+u['material']])
        if u['massa'] and u['malha'] != '*': fisica(c, u['massa'])
    if u['malha'] == '*' and nos: R.mao.append('%s entrou em %d peças, parada e sem física. O certo é pôr o Blueprint dela em ajustes.json, em "substitutos"%s' % (base, len(nos), '. Nota do arquivo: '+u['nota'] if u['nota'] else ''))
    return pr
def fisica(c, kg):
    c.set_mobility(unreal.ComponentMobility.MOVABLE); c.set_collision_profile_name('PhysicsActor'); c.set_simulate_physics(True); c.set_mass_override_in_kg('', float(kg), True); b = c.get_editor_property('body_instance')
    try: b.set_editor_property('start_awake', False); c.set_editor_property('body_instance', b)      # dorme até alguém bater
    except Exception as e: R.api.append('start_awake: '+str(e)[:100])

def traço(W, M, r, feitos):                              # segunda opinião: a colisão da Unreal no ponto em que a malha encosta
    mundo = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world(); fora = []
    for u in W['soltos']:
        x = r[u['chave']]; a = feitos.get(u['chave'])
        if not a or not x['toca'] or ADOTADO in tags(a): continue
        p = ue(x['toca']); p = (p[0]+M.d[0], p[1]+M.d[1], p[2]+M.d[2]); h = unreal.SystemLibrary.line_trace_single(mundo, unreal.Vector(p[0], p[1], p[2]+3), unreal.Vector(p[0], p[1], p[2]-30), unreal.TraceTypeQuery.TRACE_TYPE_QUERY1, True, [a], unreal.DrawDebugTrace.NONE, True)
        d = None if not h else (p[2]-h.to_tuple()[5].z)*10
        if d is None or abs(d) > LIMITE_MM: fora.append((u['chave'], d))
    return fora

def monta(ids, desloca=(0, 0, 0), adotar=True, assentar=True):
    global R; R = Rel(); ids = [ids] if isinstance(ids, str) else list(ids); est = le_estado(); t0 = time.time()
    with unreal.ScopedEditorTransaction('Trechos: '+', '.join(ids)):
        M = Mapa(tuple(desloca))
        M.adotar = adotar
        for id in ids:
            W = le_trecho(id); aj = ajustes(id); R.faltou += W['faltou']; R.mao += [x for x in W['a_mao'] if x]; d = JOGO+'/'+limpa(id); novas = set()
            for f in W['fixos']:
                g = Gltf(f); b = os.path.basename(f).split('.')[0]; faz = []
                for no, o in g.nos.items():
                    ch = '%s/%s' % (b, no); novas.add(ch)
                    if not adota(M, id, ch, no, soma(caixa_ue(g, no, o['t'], o['q'], o['s']), M.d)) or ADOTADO not in tags(M.meus[(id, ch)]): faz.append((ch, no))
                if not faz: continue
                ms = traz(f, d, est, aj)
                for ch, no in faz:
                    a = coloca_fixo(M, id, ch, g, no, ms[no]) if no in ms else None
                    if a: materiais(a, aj)
            for m in W['mascaras']:
                n = os.path.basename(m)[:-4]; h = hashlib.sha1(open(m, 'rb').read()).hexdigest(); k = d+'|'+n
                if est.setdefault('arquivos', {}).get(k) != h or not EAL().does_asset_exist(d+'/'+n): importa(m, d); est['arquivos'][k] = h
                t = EAL().load_asset(d+'/'+n); t and acerta_textura(t, aj)
                if not t: R.faltou.append('máscara %s não apareceu' % n)
            r = assenta(W, irmaos_chao(W)) if assentar and W['soltos'] else {u['chave']: dict(move=0, toca=None, antes=None, depois=None, estado='ok', encosta=False, em='') for u in W['soltos']}; R.chao.append((id, r)); malhas = {}; feitos = {}
            por = {}
            for u in W['soltos']:
                if u['malha'] == '*' and (os.path.basename(u['arquivo']) in (aj.get('substitutos') or {})): continue
                [por.setdefault(u['arquivo'], {}).__setitem__(n, u['material']) for n in nos_do(u)]
            for f, ns in por.items():
                fora = os.path.dirname(f) != os.path.normpath(W['pasta']); achou = acha_no_projeto(f, ns, fora) if fora or adotar else {}
                if len(achou) < len(ns): achou = traz(f, JOGO+'/_comum/'+limpa(os.path.basename(f).split('.')[0]) if fora else d, est, aj, soltos=ns)
                for n, m in achou.items(): malhas[(f, n)] = m
            for u in W['soltos']:
                a = solto(M, W, u, r[u['chave']]['move'], est, aj, malhas); feitos[u['chave']] = a; nos = nos_do(u); novas.update([u['chave']]+[u['chave']+'/'+n for n in nos])
                if not a: R.faltou.append('solto %s não entrou' % u['chave'])
            for l in W['luzes']: novas.add('luz/'+l['nome']); luz(M, id, l, aj)
            for (t, ch), a in list(M.meus.items()):  # saiu do json: sai do mapa
                if t == id and ch not in novas: tira(a); del M.meus[(t, ch)]; R.entrou.append('saiu, porque não está mais no arquivo: '+ch)
            R.chao[-1] += (tenta('traçado de conferência', traço, W, M, r, feitos) or [],)
        inst = sorted({t for t, _ in M.meus if not t.startswith('_')}); acerta_velhos(M, est, inst)
        falta = [d for d in sorted(os.listdir(PRONTOS)) if d not in inst and os.path.exists(os.path.join(PRONTOS, d, 'rua.json'))]
        if any(le_trecho(i)['vizinhos'] for i in inst) and falta: R.mao.append('trechos publicados e não montados: %s. O buraco dos vizinho_* já conta com eles' % ', '.join(falta))
    grava_estado(est); return relatorio(ids, time.time()-t0)
def acha_no_projeto(f, ns, nosso=True):                              # Quitanda e soltos já importados: usa os que existem, não gasta memória de novo
    g = Gltf(f); r = {}; reg = unreal.AssetRegistryHelpers.get_asset_registry(); l = [a for a in reg.get_assets_by_class(unreal.TopLevelAssetPath('/Script/Engine', 'StaticMesh'), True)]
    for n in ns:
        for a in l:
            if str(a.asset_name) in (limpa(n), 'SM_'+limpa(n), limpa(g.nome_malha(n))):
                m = a.get_asset()
                if m and not nosso and m.get_path_name().startswith(JOGO+'/'): continue      # malha deste trecho passa pela conferência de versão
                if m and onde_pivo(g, n, m) == 'no': r[n] = m; break
    return r
def desfaz(ids, desloca=(0, 0, 0)):
    global R; R = Rel(); ids = [ids] if isinstance(ids, str) else list(ids); est = le_estado()
    with unreal.ScopedEditorTransaction('Desfaz: '+', '.join(ids)):
        M = Mapa(tuple(desloca))
        if 'tudo' in ids: ids = sorted({t for t, _ in M.meus if not t.startswith('_')})
        for (t, ch), a in list(M.meus.items()):
            if t in ids: tira(a); del M.meus[(t, ch)]; R.entrou.append('tirado %s/%s' % (t, ch))
        acerta_velhos(M, est, sorted({t for t, _ in M.meus if not t.startswith('_')}))
    grava_estado(est); return relatorio(ids, 0)
def relatorio(ids, seg):
    p = lambda s: unreal.log(s); n = 0; p('======== TRECHOS: %s (%.0f s)' % (', '.join(ids), seg)); p('ENTROU (%d)' % len(R.entrou)); [p('  '+x) for x in R.entrou]; R.faltou = list(dict.fromkeys(R.faltou)); p('FALTOU (%d)' % len(R.faltou)); [unreal.log_warning('  '+x) for x in R.faltou]
    for x in R.chao:
        id, r = x[0], x[1]; mov = [c for c in r if r[c]['move']]; mal = [(c, v) for c, v in r.items() if v['estado'] != 'ok' or (v['depois'] is not None and abs(v['depois']) > LIMITE_MM)]; p('CHÃO de %s: %d soltos, %d assentados (maior ajuste %.1f mm), %d a mais de %d mm' % (id, len(r), len(mov), max([abs(r[c]['move']) for c in mov] or [0]), len(mal), LIMITE_MM)); n += len(mal)
        for c, v in mal: unreal.log_warning('  %s: %s%s' % (c, v['estado'], '' if v['depois'] is None else ', %.1f mm' % v['depois']))
        if len(x) > 2:
            for c, d in x[2]: unreal.log_warning('  colisão da Unreal em %s: %s' % (c, 'nada embaixo' if d is None else 'a %.1f mm da malha' % d))
    p('À MÃO (%d)' % len(R.mao)); [p('  '+x) for x in dict.fromkeys(R.mao)]
    if R.api: p('A API RECUSOU (%d): mande estas linhas para Sistemas' % len(R.api)); [unreal.log_warning('  '+x) for x in dict.fromkeys(R.api)]
    p('O mapa NÃO foi salvo: olhe, e salve ou desfaça.'); return dict(entrou=R.entrou, faltou=R.faltou, mao=R.mao, api=R.api, chao=R.chao, fora=n)
def principal(a):
    if a and a[0] == 'confere': return confere(a[1:])
    if not unreal: print('Fora da Unreal só funciona: python importa_trecho.py confere <trecho>'); return 2
    if a and a[0] == 'desfaz': return desfaz(a[1:])
    if a and a[0] == 'novo': return monta(a[1:], adotar=False)
    return monta(a) if a else unreal.log_warning('diga o trecho: rua, rua-hotel...')
if __name__ == '__main__': x = principal(sys.argv[1:]); unreal or sys.exit(1 if x else 0)
