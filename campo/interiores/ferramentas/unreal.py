# Passo 2: transforma o que unreal.mjs gravou em glTF, texturas e loja.json, na origem (570, 0, 20) do jogo. python3 unreal.py /tmp/q
import sys, os, json, shutil, numpy as np
from PIL import Image
E = sys.argv[1]; AQ = os.path.dirname(os.path.abspath(__file__)); TEX = AQ + '/../tex/'; OBRA = AQ + '/../../unreal/exporta/obra/'; S = AQ + '/../../unreal/exporta/loja/quitanda/'; os.makedirs(S, exist_ok=True)
J = json.load(open(E + '/loja.json')); F = J['F']; MET = J['MET']; ORI = np.array([570., 0, 20]); REC = -.36
ry = lambda a: np.array([[np.cos(a), 0, np.sin(a)], [0, 1, 0], [-np.sin(a), 0, np.cos(a)]])
FO = np.array(F['origem']) - ORI; RF = ry(F['giro']); RL = RF @ ry(np.pi); LO = FO + RF @ np.array([3., 0, REC])      # fachada -> mundo, loja -> mundo
lin = lambda c: np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4); srgb = lambda c: np.where(c <= .0031308, c * 12.92, 1.055 * np.maximum(c, 1e-9) ** (1 / 2.4) - .055); mix = lambda a, b, t: a + (b - a) * t; ss = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
def grava(a, n): Image.fromarray((np.clip(a, 0, 1) * 255 + .5).astype(np.uint8)).save(S + n, **({'quality': 90} if n.endswith('jpg') else {}))
def normal(x, y, n): z = np.sqrt(np.clip(1 - x * x - y * y, .05, 1)); grava(np.stack([x, y, z], -1) * .5 + .5, n)
def orm(r, n, ao=None): grava(np.stack([np.ones_like(r) if ao is None else ao, r, np.zeros_like(r)], -1), n)
def cam(l): a = np.asarray(Image.open(f'{TEX}cam{l:02d}.webp').convert('RGB')).astype(np.float32)[..., 0] / 255; h = a.shape[0] // 2; return a[:h, :h], a[:h, h:], a[h:, :h], a[h:, h:]
NC = ['reboco', 'madeira_reta', 'madeira_catedral', 'malha', 'espinha', 'veludo', 'couro', 'carpete', 'xadrez', 'escovado', 'plastico', 'cimento', 'granito', 'lencol', 'ferrugem', 'trama']
# ---------- texturas de piso e parede que no jogo são desenhadas por código
rng = np.random.default_rng(7)
def ruido(n, c): g = rng.random((c, c)); g = np.concatenate([g, g[:1]]); g = np.concatenate([g, g[:, :1]], 1); x = np.arange(n) / n * c; i = x.astype(int); f = x - i; f = f * f * (3 - 2 * f); a = g[i][:, i] * (1 - f) + g[i][:, i + 1] * f; b = g[i + 1][:, i] * (1 - f) + g[i + 1][:, i + 1] * f; return (a * (1 - f[:, None]) + b * f[:, None]).astype(np.float32)
fb = lambda n, c: ruido(n, c) * .55 + ruido(n, c * 2) * .28 + ruido(n, c * 4) * .17
def celulas(n, q):      # pedras soltas em volta de um ponto, sem emenda
    pt = .12 + .76 * rng.random((q, q, 2)); u = (np.arange(n) + .5) / n * q; X, Y = np.meshgrid(u, u); ix = X.astype(int); iy = Y.astype(int); m1 = np.full((n, n), 9., np.float32); m2 = m1.copy(); qual = np.zeros((n, n), int)
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1): a = (ix + dx) % q; b = (iy + dy) % q; d = (ix + dx + pt[b, a, 0] - X) ** 2 + (iy + dy + pt[b, a, 1] - Y) ** 2; p = d < m1; m2 = np.where(p, m1, np.minimum(m2, d)); qual = np.where(p, b * q + a, qual); m1 = np.where(p, d, m1)
    return np.sqrt(m2) - np.sqrt(m1), qual
def caquinho(n=2048, q=30):
    b, k = celulas(n, q); h = rng.random(q * q)[k]; h2 = rng.random(q * q)[k]; pd = np.where((h < .62)[..., None], [.30, .085, .060], np.where((h < .86)[..., None], [.46, .33, .14], [.055, .052, .055])) * (.8 + .4 * h2)[..., None]; j = 1 - ss(.07, .13, b); us = fb(n, 6); c = np.array([.30, .285, .26]) * (.62 + .5 * fb(n, 40))[..., None]; suj = 1 - .16 * ss(.5, .75, us)
    grava(srgb(mix(pd, c, j[..., None]) * suj[..., None]), 'T_caquinho_cor.jpg'); al = ss(.05, .16, b); gx = np.roll(al, -1, 1) - np.roll(al, 1, 1); gy = np.roll(al, -1, 0) - np.roll(al, 1, 0); normal(-gx * 1.3 + (h - .5) * .05 * (1 - j), gy * 1.3 + (h2 - .5) * .05 * (1 - j), 'T_caquinho_normal.jpg'); orm(np.clip(mix(.27, .92, j) + .16 * (us - .4), .05, 1), 'T_caquinho_orm.jpg', 1 - .35 * j); return q * .058
def granilite(n=1024, q=96):
    b, k = celulas(n, q); h = rng.random(q * q)[k]; pd = np.where((h > .93)[..., None], [.10, .09, .085], np.where((h > .8)[..., None], [.36, .22, .15], np.where((h > .66)[..., None], [.30, .33, .29], [.72, .69, .62]))); a = np.array([.62, .60, .54]) * .66; us = fb(n, 6); c = mix(a * (.94 + .1 * us)[..., None], pd * .8, (np.where(h > .42, 1, 0) * ss(.10, .24, b) * .85)[..., None]); u = np.arange(n) / n; f = np.minimum(u, 1 - u) < .0009; f = f[:, None] | f[None]; c[f] = [.34, .24, .09]
    grava(srgb(c), 'T_granilite_cor.jpg'); orm(np.clip(.36 + .2 * us, 0, 1), 'T_granilite_orm.jpg'); return 1.2
def azulejo(n=2048, q=8):
    u = (np.arange(n) + .5) / n * q; X, Y = np.meshgrid(u, u); fx, fy = X % 1, Y % 1; dx = np.minimum(fx, 1 - fx) * .15; dy = np.minimum(fy, 1 - fy) * .15; b = np.minimum(dx, dy); k = Y.astype(int) * q + X.astype(int); h = rng.random(q * q)[k]; h2 = rng.random(q * q)[k]; jt = 1 - ss(.0009, .0015, b); us = fb(n, 5); rej = mix(np.array([.55, .53, .48]), np.array([.17, .15, .12]), np.clip(.4 * (.35 + us), 0, 1)[..., None])
    grava(srgb(mix((.88 + .12 * h)[..., None] * np.ones(3), rej, jt[..., None])), 'T_azulejo_cor.jpg'); bz = (b < .0035) & (b > .0011); w = .34 * (1 - (b - .0011) / .0024) * bz; ex = np.where(dx < dy, np.where(fx < .5, -1, 1), 0); ey = np.where(dx < dy, 0, np.where(fy < .5, 1, -1)); wx, wy = fb(n, 14) - .5, fb(n, 14) - .5; normal((h - .5) * .022 + wx * .05 + ex * w, (h2 - .5) * .022 + wy * .05 + ey * w, 'T_azulejo_normal.jpg'); orm(np.clip(mix(.12, .9, jt) + .08 * (us - .4), .04, 1), 'T_azulejo_orm.jpg', 1 - .3 * jt); return q * .15
def parede(n=2048):     # reboco pintado: grão da camada, onda da desempenadeira e remendo, 3 m sem emenda
    r, gx, gy, a = [np.asarray(Image.fromarray((x * 255).astype(np.uint8)).resize((n, n), 3)).astype(np.float32) / 255 for x in cam(0)]; o = fb(n, 7); m = fb(n, 3); s = 40; wx = (o - np.roll(o, -s, 1)) * .32; wy = (np.roll(o, s, 0) - o) * -.32; suj = fb(n, 9)
    grava(srgb(np.clip(.9 * (.955 + .09 * (r - .5) + .06 * (m - .5) - .07 * ss(.55, .8, suj)), 0, 1))[..., None] * np.ones(3), 'T_parede_cor.jpg'); normal((gx * 2 - 1) * .4 + wx, (gy * 2 - 1) * .4 + wy, 'T_parede_normal.jpg'); orm(np.clip(.80 + .06 * (suj - .5), 0, 1), 'T_parede_orm.jpg')
def vidro(n=1024):      # pó no pé e no canto, marca de dedo na altura da mão, pano mal passado. 1,2 x 2,4 m
    p = fb(n, 5) * .5 + fb(n, 60) * .5; y = np.linspace(1, 0, n)[:, None]; a = .045 + .05 * ss(.45, .75, p) + .16 * ss(.34, .2, y) * p; X, Y = np.meshgrid(np.linspace(0, 1.2, n), np.linspace(2.4, 0, n)); a += .035 * ss(.6, .8, fb(n, 3)) * (.5 + .5 * np.sin((X * .8 + Y * .5 + .1 * p) * 190))
    for _ in range(26): cx_, cy_ = rng.uniform(.05, 1.15), rng.normal(1.12, .16); d = ((X - cx_) / .010) ** 2 + ((Y - cy_) / .014) ** 2; a += .16 * np.exp(-d ** 2) * (.6 + .4 * np.sin((X + Y * .4) * 5200))
    grava(np.dstack([np.full((n, n), .86), np.full((n, n), .88), np.full((n, n), .85), np.clip(a, 0, .5)]), 'T_vidro_uso.png')
vidro(); CAQ, GRN, AZL = caquinho(), granilite(), azulejo(); parede()
c = np.dstack([np.asarray(Image.open(TEX + 'desenhos_cor.webp').convert('RGB')), np.asarray(Image.open(TEX + 'desenhos_alfa.webp').convert('L'))]); Image.fromarray(c).save(S + 'T_desenhos.png', optimize=True)
# ---------- de (tipo, camada, brilho, tinta) para material glTF
MAT, CHAVE, TX = [], {}, {}; feitas = set()
def camada(l, base, f0, f1, nn, suf=''):      # cor = grão entre f0 e f1 (1 = tinta pura); normal e aspereza da camada
    n = f'T_q_{NC[l]}{suf}'
    if n not in feitas: feitas.add(n); r, gx, gy, a = cam(l); g = np.clip(mix(np.asarray(f0), np.asarray(f1), base(r)[..., None]), 0, None) * np.ones(3); grava(srgb(g / 1.25), n + '_cor.jpg'); normal((gx * 2 - 1) * nn, (gy * 2 - 1) * nn, n + '_normal.jpg'); orm(np.clip(.8 + (a - .5) * .28, 0, 1), n + '_orm.jpg')
    return n
def tex(n): return {'index': TX.setdefault(n, len(TX))}
def material(nome, cor=None, no=None, om=None, rug=.6, met=0., **x):
    nome = nome.replace('M_', 'M_q_', 1)
    if nome in CHAVE: return CHAVE[nome]
    p = {'metallicFactor': met, 'roughnessFactor': round(float(min(1, rug)), 3)}; m = {'name': nome, 'pbrMetallicRoughness': p, 'doubleSided': True}
    if 'fator' in x: p['baseColorFactor'] = x.pop('fator')
    if cor: p['baseColorTexture'] = tex(cor)
    if no: m['normalTexture'] = tex(no)
    if om: p['metallicRoughnessTexture'] = tex(om); m['occlusionTexture'] = tex(om)
    m.update(x); MAT.append(m); CHAVE[nome] = len(MAT) - 1; return CHAVE[nome]
LUZ = {i: l for i, l in enumerate(J['luzes'])}; LIN = lambda K: lin(K.astype(np.float32) / 255)
def tri(t, l, p1, p2, P, N, U, K, Q):         # um tipo por vez: devolve material, uv (metros -> voltas) e cor de vértice linear
    tin = np.power(K[:, :3] / 255., 2.2); id_ = Q[:, 0].astype(float); sor = np.stack([np.modf(id_ * .6180)[0], np.modf(id_ * .7549)[0]], 1) * 7; oc = mix(1, Q[:, 1:2] / 255., .5); u = U + sor; b = (0 if p1 < .3 else 1 if p1 < .65 else 2); pm = [.15, .5, .82][b]; suf = ['_fosco', '', '_brilho'][b]
    if t in (0, 1): po = .16 * np.clip((N[:, 1:2] - .7) / .3, 0, 1); tin = mix(tin, np.array([.34, .31, .27]), po)
    if t in (0, 15): l = l if t == 0 or l else 10; n = camada(l, lambda r: r, .9, 1.07, .30 if l != 10 else .14, ''); r = mix(.72, .20, pm) if t == 0 else mix(.62, .16, pm); return material(f'M_{"pintura" if t == 0 else "plastico"}_{NC[l]}{suf}', n + '_cor.jpg', n + '_normal.jpg', n + '_orm.jpg', r / .8), u / MET[l], tin * oc * 1.25
    if t == 1: med = tin.mean(0); k = lambda r: ss(-.75, .75, (r - .5) * 2); n = camada(l, k, .12 + .9 * np.array(MEDIA[l]), 1.22, .5); return material(f'M_{NC[l]}{suf}', n + '_cor.jpg', n + '_normal.jpg', n + '_orm.jpg', mix(.62, .26, pm) / .8), u / MET[l], tin * oc * (.9 + .24 * np.modf(id_ * .381)[0][:, None]) * 1.25
    if t == 3: return material('M_azulejo', 'T_azulejo_cor.jpg', 'T_azulejo_normal.jpg', 'T_azulejo_orm.jpg', 1), U / AZL, tin * oc
    if t == 4: return material('M_granilite', 'T_granilite_cor.jpg', None, 'T_granilite_orm.jpg', 1), U / GRN, np.minimum(1, tin * 2.2) * oc
    if t == 9: return material('M_caquinho', 'T_caquinho_cor.jpg', 'T_caquinho_normal.jpg', 'T_caquinho_orm.jpg', 1), U / CAQ, np.ones_like(tin) * oc
    if t == 12: return material('M_parede', 'T_parede_cor.jpg', 'T_parede_normal.jpg', 'T_parede_orm.jpg', 1), U / 3, tin * oc / .9
    if t == 6: n = camada(9, lambda r: r, .9, 1.04, .12); r = max(.12, p1); r = .2 if r < .3 else .42; return material('M_metal_polido' if r < .3 else 'M_metal_escovado', n + '_cor.jpg', n + '_normal.jpg', n + '_orm.jpg', r / .8, 1.), u / MET[9], tin * oc * 1.25
    if t == 7: return material('M_rotulo' + suf, 'T_desenhos.png', rug=mix(.88, .09, pm), alphaMode='MASK', alphaCutoff=.5), U, np.ones_like(tin) * oc
    if t == 11: return material('M_folha', 'T_desenhos.png', rug=.5, alphaMode='MASK', alphaCutoff=.45), U, np.ones_like(tin) * oc * (.8 + .2 * p1)
    if t == 14: n = camada(12, lambda r: r, .55, 1.5, .08); return material('M_pedra', n + '_cor.jpg', n + '_normal.jpg', n + '_orm.jpg', .3), u / (MET[12] * .7), tin * oc * 1.25
    if t == 16: return material('M_louca', rug=.12), u, tin * oc
    if t == 21: al = N[:, 1:2] * .5 + .5; cl = mix(tin, np.array([.86, .68, .40]), .55); return material('M_casca', rug=.55), u, mix(cl, tin, ss(.1, .75, al * .75)) * oc
    if t == 10: return material('M_tela', rug=.1, fator=[.006, .006, .006, 1]), U, np.ones_like(tin)
    if t == 18: return material('M_vidro_geladeira', rug=.06, fator=[.75, .85, .84, .16], alphaMode='BLEND') if p1 < .8 else material('M_vidro_fundos', rug=.24, fator=[.55, .6, .58, .9], alphaMode='BLEND'), U, np.ones_like(tin)
    if t == 8: q = LUZ.get(l); cor = np.array(q['cor'] if q else [1, 1, 1]); return material('M_luz_' + (q['nome'].replace(' ', '_').replace('í', 'i') if q else 'botao'), rug=.25, emissiveFactor=[float(v) for v in cor], fator=[.8, .8, .8, 1]), U, np.ones_like(tin)
    raise SystemExit(f'tipo sem material {t}:{l}')
class Arq:
    def __init__(s, nome): s.nome = nome; s.o = 0; s.b = []; s.v = []; s.a = []; s.nos = []; s.ma = []; s.tri = 0
    def poe(s, a, t, ct, alvo, mm=False, norm=False):
        b = a.tobytes(); b += b'\0' * (-len(b) % 4); s.v.append({'buffer': 0, 'byteOffset': s.o, 'byteLength': len(b), 'target': alvo}); s.o += len(b); s.b.append(b); q = {'bufferView': len(s.v) - 1, 'componentType': ct, 'count': a.size if t == 'SCALAR' else len(a), 'type': t}
        if mm: q['min'] = a.min(0).tolist(); q['max'] = a.max(0).tolist()
        if norm: q['normalized'] = True
        s.a.append(q); return len(s.a) - 1
    def no(s, nome, prims, onde):              # prims: [(material, P, N, UV, cor, I)], já nos eixos do mundo, com o pivô no zero
        pr = [{'attributes': {'POSITION': s.poe(P.astype(np.float32), 'VEC3', 5126, 34962, True), 'NORMAL': s.poe(N.astype(np.float32), 'VEC3', 5126, 34962), 'TEXCOORD_0': s.poe(U.astype(np.float32), 'VEC2', 5126, 34962), 'COLOR_0': s.poe((np.concatenate([np.clip(C, 0, 1), np.ones((len(C), 1))], 1) * 65535).astype(np.uint16), 'VEC4', 5123, 34962, norm=True)}, 'indices': s.poe(I.astype(np.uint32).ravel(), 'SCALAR', 5125, 34963), 'material': m} for m, P, N, U, C, I in prims]
        s.ma.append({'name': nome, 'primitives': pr}); s.nos.append({'name': nome, 'mesh': len(s.ma) - 1, 'translation': [round(float(v), 5) for v in onde]}); n = sum(len(p[5]) for p in prims); s.tri += n; return n
    def fim(s, mats=None, txs=None):
        mats = json.loads(json.dumps(mats or MAT)); txs = list(txs or sorted(TX, key=TX.get)); us = sorted({p['material'] for m in s.ma for p in m['primitives']}); de = {k: i for i, k in enumerate(us)}
        for m in s.ma:
            for p in m['primitives']: p['material'] = de[p['material']]
        mats = [mats[k] for k in us]; it = []
        def anda(o):
            if isinstance(o, dict):
                if 'index' in o and len(o) == 1: n = txs[o['index']]; n in it or it.append(n); o['index'] = it.index(n)
                else: [anda(v) for v in o.values()]
        for m in mats: anda(m)
        j = {'asset': {'version': '2.0', 'generator': 'campo/interiores/ferramentas/unreal.py'}, 'scene': 0, 'scenes': [{'nodes': list(range(len(s.nos)))}], 'nodes': s.nos, 'meshes': s.ma, 'materials': mats, 'accessors': s.a, 'bufferViews': s.v, 'buffers': [{'uri': s.nome + '.bin', 'byteLength': s.o}]}
        if it: j.update(textures=[{'source': i, 'sampler': 0} for i in range(len(it))], samplers=[{'wrapS': 10497, 'wrapT': 10497}], images=[{'uri': n} for n in it])
        json.dump(j, open(S + s.nome + '.gltf', 'w'), separators=(',', ':')); open(S + s.nome + '.bin', 'wb').write(b''.join(s.b)); print(s.nome, len(s.nos), 'objetos', s.tri, 'triângulos', round(s.o / 1e6, 1), 'MB', len(mats), 'materiais'); return it
def le(n): r = lambda k, t, w: np.fromfile(f'{E}/{n}.{k}', t).reshape(-1, w); N = r('N', np.int8, 4)[:, :3].astype(np.float32); return r('P', np.float32, 3).astype(float), N / np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-6), r('U', np.float32, 2).astype(float), r('K', np.uint8, 4), r('M', np.uint8, 4), r('Q', np.uint8, 4), r('I', np.uint32, 3)
D = {n: le(n) for n in J['lista']}
MEDIA = {}
for l in (1, 2): q = [np.power(d[3][(d[4][:, 0] == 1) & (d[4][:, 1] == l)][:, :3] / 255., 2.2) for d in D.values()]; q = np.concatenate(q); MEDIA[l] = q.mean(0) if len(q) else np.ones(3) * .3
def prims(d, I, R=np.eye(3), t=np.zeros(3)):   # P' = R P + t, separado por material
    P, N, U, K, M, Q, _ = d; ch = M[I[:, 0]].astype(int); pr = {}; por = {}
    for k in np.unique(ch, axis=0):
        f = I[(ch == k).all(1)]; v, ix = np.unique(f, return_inverse=True); m, u, c = tri(k[0], k[1], k[2] / 255, k[3] / 255, P[v], N[v], U[v], K[v], Q[v]); u = np.stack([u[:, 0], 1 - u[:, 1]], 1); por.setdefault(m, []).append((P[v] @ R.T + t, N[v] @ R.T, u, c, ix.reshape(-1, 3)))
    for m, l in por.items(): o = np.cumsum([0] + [len(x[0]) for x in l[:-1]]); pr[m] = (m, *[np.concatenate([x[i] for x in l]) for i in range(4)], np.concatenate([x[4] + a for x, a in zip(l, o)]))
    return list(pr.values())
def quat(R):
    w = np.sqrt(max(0, 1 + R[0, 0] + R[1, 1] + R[2, 2])) / 2
    if w > 1e-3: return [(R[2, 1] - R[1, 2]) / 4 / w, (R[0, 2] - R[2, 0]) / 4 / w, (R[1, 0] - R[0, 1]) / 4 / w, w]
    i = int(np.argmax(np.diag(R))); j, k = (i + 1) % 3, (i + 2) % 3; s = np.sqrt(1 + R[i, i] - R[j, j] - R[k, k]) * 2; q = [0, 0, 0, (R[k, j] - R[j, k]) / s]; q[i] = s / 4; q[j] = (R[j, i] + R[i, j]) / s; q[k] = (R[k, i] + R[i, k]) / s; return q
r4 = lambda v: [round(float(x), 4) for x in v]; mundo = lambda p: LO + RL @ np.array(p, float)
# ---------- mercadoria: uma malha por modelo, no quadro do produto, e a lista de lugares
A = Arq('mercadoria'); MOD, INST, fora = [], [], {}; prod = {p['grupo']: p for p in J['produtos']}
for g in J['pegas']:
    pd = J['pedacos'].get(str(g['gr'] * 256 + g['un'])) if g['gr'] else None
    if not pd: continue
    n = 'sala_' + pd['n']; d = D[n]; I = np.concatenate([d[6].reshape(-1)[a:b] for a, b in zip(pd['L'][::2], pd['L'][1::2])]).reshape(-1, 3); fora.setdefault(n, []).append(pd['L']); R = np.array(g['m'][:9]).reshape(3, 3); t = np.array(g['m'][9:]); L = (d[0][I] - t) @ R; K = d[3][I]
    for m in MOD:
        if m['id'] == g['id'] and m['L'].shape == L.shape and np.abs(m['L'] - L).max() < .004: break
    else:
        k = sum(m['id'] == g['id'] for m in MOD); nome = g['id'].replace('produto-', 'P_') + (f'_{k + 1}' if k else ''); m = {'id': g['id'], 'L': L, 'nome': nome}; MOD.append(m); m['tri'] = A.no(nome, prims(d, I, R.T, -R.T @ t), [0, 0, 0])
    INST.append((m['nome'], g, RL @ R, mundo(t)))
# de uso: tira 6% do que está em cima e na frente (alguém já levou) e entorta o resto até encostar de leve no vizinho
CX = {m['nome']: (m['L'].reshape(-1, 3).min(0), m['L'].reshape(-1, 3).max(0)) for m in MOD}; T = np.array([o[3] for o in INST]); GR = np.array([o[1]['gr'] for o in INST]); sai = set(); novo = []
for i, (n, g, R, t) in enumerate(INST):
    if g['gr'] < 6: continue
    d = T - t; mesmo = (GR == g['gr']) & (np.arange(len(T)) != i); cima = mesmo & (np.hypot(d[:, 0], d[:, 2]) < .05) & (d[:, 1] > .01)
    if not cima.any() and rng.random() < .11: sai.add(i)
for i, (n, g, R, t) in enumerate(INST):
    if i in sai: continue
    if g['gr'] >= 6:
        a, b = CX[n]; w, p = b[0] - a[0], b[2] - a[2]; d = T - t; v = (GR == g['gr']) & (np.abs(d[:, 1]) < .01) & (np.arange(len(T)) != i); lado = np.abs(d[v] @ R[:, 0]); fr = np.abs(d[v] @ R[:, 2]); q = lado[(fr < .02)]; folga = max(0, (q.min() if len(q) else w + .02) - w); redondo = abs(w - p) < .004; ang = rng.uniform(-1, 1) * (.6 if redondo else min(.075, .7 * folga / max(p, .03) + .008)); R = ry(ang) @ R; t = t + R[:, 0] * rng.uniform(-.25, .25) * min(folga, .012) + R[:, 2] * rng.uniform(-.004, .003)
    novo.append((n, g, R, t))
VENDIDO = len(sai); INST = novo; A.fim(); expandido = sum(next(m['tri'] for m in MOD if m['nome'] == n) for n, *_ in INST)
# ---------- cômodo parado: tudo que não é mercadoria
B = Arq('comodo')
for n in J['lista']:
    if n.startswith('parte'): continue
    d = D[n]; I = d[6]; fica = np.ones(I.size, bool)
    for L in fora.get(n, []):
        for a, b in zip(L[::2], L[1::2]): fica[a:b] = False
    B.no({'sala_salao': 'salao', 'sala_fundos': 'estoque', 'sala_comum': 'batente_fundos', 'sala_fora': 'janela_fundos', 'vidro': 'vidro_fundos'}[n], prims(d, I[fica.reshape(-1, 3)[:, 0]], RL), LO)
B.fim()
# ---------- portas e sacola: pivô no zero do objeto
C = Arq('moveis_que_mexem'); PORTAS = []; ue = lambda p: [round(float(v) * 100, 2) for v in (p[0], p[2], p[1])]
for i, p in enumerate(J['partes']):
    Rb = np.array(p['base'][:9]).reshape(3, 3); pv = mundo(Rb @ np.array(p['piv']) + np.array(p['base'][9:])); d = D[f'parte_{i}']; nome = {0: 'porta_fundos', 1: 'sacola'}.get(i, f'porta_geladeira_{i - 1}'); C.no(nome, prims(d, d[6], RL @ Rb), pv)
    PORTAS.append({'objeto': nome, 'arquivo': 'moveis_que_mexem.gltf', 'tipo': p['tipo'], 'pivo': r4(pv), 'eixo': [0, 1, 0], 'abre_graus': round(float(np.degrees(p['ang'])), 1), 'corre_m': p['corre'], 'unreal': {'pivo_cm': ue(pv), 'yaw_aberta': round(-float(np.degrees(p['ang'])), 1)}, **({'aberta_no_inicio': p['aberto']} if p['aberto'] else {})})
C.fim(); limpo = (list(MAT), sorted(TX, key=TX.get))
# ---------- fachada: o prédio lote_004 da Obra sem a foto da sala, com porta e vidros de verdade
G = json.load(open(OBRA + '40_predios.gltf')); BI = open(OBRA + '40_predios.bin', 'rb').read(); CT = {5126: np.float32, 5125: np.uint32, 5123: np.uint16}; NQ = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4}
def ac(i): q = G['accessors'][i]; v = G['bufferViews'][q['bufferView']]; return np.frombuffer(BI, CT[q['componentType']], q['count'] * NQ[q['type']], v.get('byteOffset', 0) + q.get('byteOffset', 0)).reshape(-1, NQ[q['type']])
no = next(n for n in G['nodes'] if n['name'] == 'lote_004'); T0 = np.array(no['translation']); mats = G['materials']; txs = [G['images'][t['source']]['uri'] for t in G['textures']]; H = Arq('fachada'); fixo, porta = [], []; HP = np.array([-.55, 0, -.19]); PV = FO + RF @ HP; tirou = 0
for p in G['meshes'][no['mesh']]['primitives']:
    a = p['attributes']; P = ac(a['POSITION']).astype(float); N, U, K, I = ac(a['NORMAL']), ac(a['TEXCOORD_0']), ac(a['COLOR_0'])[:, :3] / 65535., ac(p['indices']).reshape(-1, 3); L = (P + T0 - FO) @ RF; t = L[I]; lo, hi = t.min(1), t.max(1); nm = mats[p['material']]['name']
    vao = (lo[:, 0] > -2.95) & (hi[:, 0] < 2.95) & (hi[:, 1] < 2.8) & (lo[:, 1] > -.05) & (lo[:, 2] > -.3); eh = vao & (lo[:, 0] > -.53) & (hi[:, 0] < .53) & (hi[:, 1] < 2.14) & (lo[:, 1] > .02) if 'metal' in nm else vao & False; some = vao if 'sala' in nm else vao & False; tirou += int(some.sum())
    for q, o, z in ((~eh & ~some, fixo, None), (eh, porta, PV)):
        if q.any(): v, ix = np.unique(I[q], return_inverse=True); o.append((p['material'], P[v] if z is None else P[v] + T0 - z, N[v], U[v], K[v], ix.reshape(-1, 3)))
mats = mats + [{'name': 'M_q_vidro_vitrine', 'pbrMetallicRoughness': {'baseColorTexture': {'index': len(txs) + 1}, 'metallicFactor': 0., 'roughnessFactor': .04}, 'alphaMode': 'BLEND', 'doubleSided': True}, {'name': 'M_q_placa_quitanda', 'pbrMetallicRoughness': {'baseColorTexture': {'index': len(txs)}, 'metallicFactor': 0., 'roughnessFactor': .5}, 'doubleSided': True}, {'name': 'M_q_porta_de_aco', 'pbrMetallicRoughness': {'baseColorFactor': [.36, .38, .36, 1], 'metallicFactor': .55, 'roughnessFactor': .5}, 'doubleSided': True}]; txs = txs + ['T_desenhos.png', 'T_vidro_uso.png']; vd = len(mats) - 3
def quadro(x0, x1, y0, y1, z, m, o, uv=(0, 0, 1, 1)): P = np.array([[x0, y0, z], [x1, y0, z], [x1, y1, z], [x0, y1, z]], float); return (m, (P - o) @ RF.T, np.tile(RF @ [0, 0, 1.], (4, 1)), np.array([[uv[0], uv[3]], [uv[2], uv[3]], [uv[2], uv[1]], [uv[0], uv[1]]]), np.ones((4, 3)), np.array([[0, 1, 2], [0, 2, 3]]))
def caixa(x0, x1, y0, y1, z, e, m, o, borda=True):
    c = np.array([[x, y, k] for k in (z + e / 2, z - e / 2) for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))], float) - o; uvs = np.array([[x / 1.2, 1 - y / 2.4] for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))] * 2); P, N, U, I = [], [], [], []
    for f, n in (((0, 1, 2, 3), (0, 0, 1)), ((5, 4, 7, 6), (0, 0, -1)), ((4, 5, 1, 0), (0, -1, 0)), ((3, 2, 6, 7), (0, 1, 0)), ((4, 0, 3, 7), (-1, 0, 0)), ((1, 5, 6, 2), (1, 0, 0))): k = len(P); P += [c[j] for j in f]; N += [n] * 4; U += [uvs[j] for j in f]; I += [[k, k + 1, k + 2], [k, k + 2, k + 3]]
    return (m, np.array(P) @ RF.T, np.array(N, float) @ RF.T, np.array(U), np.ones((len(P), 3)), np.array(I))
H.no('lote_004_aberto', fixo, T0); H.no('porta_rua', porta, PV); VIDROS = []
for nome, x0, x1, y0, y1, z in (('vidro_1', -2.879, -1.747, .505, 2.71, -.156), ('vidro_2', -1.704, -.572, .505, 2.71, -.156), ('vidro_3', .571, 1.703, .505, 2.71, -.156), ('vidro_4', 1.746, 2.878, .505, 2.71, -.156), ('vidro_bandeira', -.53, .53, 2.185, 2.71, -.19), ('vidro_porta', -.505, .505, .06, 2.115, -.19)):
    o = HP if nome == 'vidro_porta' else np.array([(x0 + x1) / 2, (y0 + y1) / 2, z]); on = FO + RF @ o; H.no(nome, [caixa(x0, x1, y0, y1, z, .008, vd, o)], on); VIDROS.append({'objeto': nome, 'arquivo': 'fachada.gltf', 'pivo': r4(on), 'largura': round(x1 - x0, 3), 'altura': round(y1 - y0, 3), 'espessura': .008, 'preso_em': 'porta_rua (mesmo pivô: gira junto)' if nome == 'vidro_porta' else 'caixilho, que fica', 'da_para_entrar': nome != 'vidro_bandeira', 'mureta_a_pular_m': .51 if nome[-1].isdigit() else 0, 'unreal': {'pivo_cm': ue(on)}})
# porta de aço de enrolar, pivô em cima: abaixada quando fecha
AH, AX = 2.80, 2.955; ny = 31 * 8; ys = np.linspace(0, -AH, ny + 1); fa = ys / .09 * 2 * np.pi; zz = np.cos(fa) * .012; dz = -np.sin(fa) * .012 * 2 * np.pi / .09; ln = np.hypot(1, dz); P = np.stack([np.tile([-AX, AX], ny + 1), np.repeat(ys, 2), np.repeat(zz, 2)], 1); Nn = np.stack([np.zeros(2 * ny + 2), np.repeat(-dz / ln, 2), np.repeat(1 / ln, 2)], 1); k = np.arange(ny)[:, None] * 2; I = np.concatenate([k + [0, 2, 3], k + [0, 3, 1]]); AO_ = FO + RF @ np.array([0, AH, .078])
H.no('porta_de_aco', [(len(mats) - 1, P @ RF.T, Nn @ RF.T, np.stack([P[:, 0] / 1.2, -P[:, 1] / 1.2], 1), np.ones((len(P), 3)), I)], AO_)
Z = np.zeros(3); a = J['D']['le_quitanda']; pl = quadro(-1.75, 1.75, -.365, .365, .105, vd + 1, Z, (a[0], 1 - a[3], a[2], 1 - a[1])); H.no('placa_quitanda', [pl], FO + RF @ np.array([0, 3.23, 0]))
for n in H.fim(mats, txs): os.path.exists(S + n) or shutil.copy(OBRA + n, S + n)
PORTAS.insert(0, {'objeto': 'porta_rua', 'arquivo': 'fachada.gltf', 'tipo': 'porta', 'pivo': r4(PV), 'eixo': [0, 1, 0], 'abre_graus': 88, 'corre_m': 0, 'nota': 'abre para dentro', 'unreal': {'pivo_cm': ue(PV), 'yaw_aberta': -88}})
# ---------- loja.json
rumo = float(np.degrees(F['giro'] + np.pi)) % 360; cx = lambda n, x0, x1, y0, y1, z0, z1: {'nome': n, 'centro': r4(mundo([(x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2])), 'meio': r4([(x1 - x0) / 2, (y1 - y0) / 2, (z1 - z0) / 2]), 'giro_graus': round(rumo, 2), 'unreal': {'centro_cm': ue(mundo([(x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2])), 'meio_cm': [round((x1 - x0) * 50, 1), round((z1 - z0) * 50, 1), round((y1 - y0) * 50, 1)], 'yaw': round(-rumo, 2)}}
paredes = [cx('piso', 0, 6, -.2, 0, -.4, 10.7), cx('teto', 0, 6, 3, 3.2, 0, 10.7), cx('parede esquerda', -.1, .15, 0, 3, 0, 10.7), cx('parede direita', 5.85, 6.1, 0, 3, 0, 10.7), cx('fundo', 0, 6, 0, 3, 10.65, 10.85), cx('divisoria A', 0, .75, 0, 3, 8.70, 8.85), cx('divisoria B', 1.65, 6, 0, 3, 8.70, 8.85), cx('divisoria, em cima da porta', .75, 1.65, 2.1, 3, 8.70, 8.85)]
at, ca = J['loja']['atendente'], J['loja']['caixa']; TOTAL = B.tri + C.tri + expandido
def inst(o): n, g, R, t = o; q = quat(R); return {'malha': n, 'pos': r4(t), 'quat': r4(q), 'unreal': {'pos_cm': ue(t), 'quat': r4([-q[0], -q[2], -q[1], q[3]])}}
json.dump({'loja': 'Quitanda do Nélson', 'id': 'o2:2', 'origem_no_jogo': [570, 0, 20], 'medida': 'metros, Y para cima, na origem dos glTF. Em "unreal": centímetros, Z para cima, já convertido (X, Z, Y) e com o giro trocado de sinal', 'triangulos': {'tudo_com_mercadoria': TOTAL, 'sem_mercadoria': B.tri + C.tri, 'mercadoria_no_arquivo': A.tri}, 'esconder': [{'arquivo': 'obra/40_predios.gltf', 'objeto': 'lote_004', 'no_lugar': 'fachada.gltf: lote_004_aberto', 'por_que': f'a foto da sala ({tirou} triângulos de M_sala_03_acesa) e a porta colada saíram'}], 'portas': PORTAS, 'gavetas': [], 'vidros': VIDROS, 'horario': {'abre': 7, 'fecha': 22, 'fechada': {'objeto': 'porta_de_aco', 'arquivo': 'fachada.gltf', 'pivo': r4(AO_), 'desce_m': AH, 'como': 'pivô em cima. Aberta: escondida, ou escala vertical perto de 0. Fechando: escala vertical de 0 a 1 em 2,5 s'}},
    'luzes': [{'nome': l['nome'], 'pos': r4(mundo(l['p'])), 'cor_linear': l['cor'], 'forca_no_jogo': l['forca'], 'alcance_m': 8 if 'calha' in l['nome'] else 5 if l['nome'] == 'fundos' else 2.6, 'material_que_acende': 'M_q_luz_' + l['nome'].replace(' ', '_').replace('í', 'i'), 'unreal': {'pos_cm': ue(mundo(l['p'])), 'tipo': 'RectLight para baixo, 120 x 12 cm' if l['forca'] > 5 else 'RectLight para baixo, 100 x 8 cm', 'lumens_sugeridos': round(l['forca'] * 200)}} for l in J['luzes']],
    'colisao': paredes + [cx(c['nome'], c['x0'], c['x1'], c['y0'], c['y1'], c['z0'], c['z1']) for c in J['col']],
    'atendente': {'nome': 'Nélson', 'pos': r4(mundo([at['x'], 0, at['z']])), 'olha_para': r4(RL @ [1, 0, 0]), 'unreal': {'pos_cm': ue(mundo([at['x'], 0, at['z']])), 'olha_para': r4([(RL @ [1, 0, 0])[i] for i in (0, 2, 1)])}}, 'caixa': {'cliente_para_em': r4(mundo([ca['x'], 0, ca['z']])), 'maquina': r4(mundo([1.49, 1.08, 1.26])), 'unreal': {'cliente_cm': ue(mundo([ca['x'], 0, ca['z']])), 'maquina_cm': ue(mundo([1.49, 1.08, 1.26]))}},
    'produtos': [{'id': p['id'], 'nome': p['nome'], 'preco': p['preco'], 'tem': sum(o[1]['gr'] == p['grupo'] for o in INST), 'unidades': [inst(o) for o in sorted((o for o in INST if o[1]['gr'] == p['grupo']), key=lambda o: o[1]['un'])]} for p in J['produtos']]}, open(S + 'loja.json', 'w'), ensure_ascii=False, separators=(',', ':'))
print('cômodo inteiro', TOTAL, 'triângulos;', len(MOD), 'malhas de mercadoria,', len(INST), 'unidades,', VENDIDO, 'buracos; tirou', tirou, 'da foto da sala')
