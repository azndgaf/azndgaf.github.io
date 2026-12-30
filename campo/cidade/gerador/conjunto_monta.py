"""Base do Conjunto Palmeiral em glTF, um bloco por pasta. python3 conjunto_monta.py /tmp/conj ../../unreal/prontos/base [bloco ...]
Eixos: x leste, y para cima, z sul (z = -y da planta), metros, origem no zero da planta."""
import sys, os, json, math, collections, numpy as np, shapely
from shapely.geometry import Polygon, Point, LineString
import conjunto_chao as K; from conjunto_blocos import bloco
E, SD = sys.argv[1:3]; SO = set(sys.argv[3:]); Y = np.float32([0, 1, 0]); g3 = lambda x, y, h: np.float32([x, h, -y]); v3 = lambda p: np.float32([p[0], 0, -p[1]])
from conjunto_base import *
import bloco_monta as BM
def bl_de(x, y): return str(np.ravel(bloco([x], [y]))[0])
# =============================================================== chão
def chao():
    z = np.load(E+'/chao.npz'); P, T, do = z['P'], z['F'], z['dono']; c = P[T].mean(1); bs = bloco(c[:, 0], c[:, 1]); MK = dict(pista='asfalto', dentro='asfalto_dentro', calcada='calcada', frente='cimento', laje='cimento', quintal='cimento', cimento='calcada', brita='brita', canteiro='grama', mato='mato', grama='grama', terra='terra', viela='cimento', campo='terra', passeio='calcada'); GRP = lambda t: 'chao_'+t['tipo'] if t['nome'] != 'chao_14_sai' else 'chao_14_sai'
    H = {}; N = {}
    for i in np.unique(do):
        t = K.T_[i]; v = np.unique(T[do == i]); H[i] = dict(zip(v.tolist(), np.asarray(t['alt'](P[v, 0], P[v, 1]), float))); e = .15; hx = (np.asarray(t['alt'](P[v, 0]+e, P[v, 1]))-t['alt'](P[v, 0]-e, P[v, 1]))/(2*e); hy = (np.asarray(t['alt'](P[v, 0], P[v, 1]+e))-t['alt'](P[v, 0], P[v, 1]-e))/(2*e); nn = np.stack([-np.clip(hx, -2, 2), np.ones(len(v)), np.clip(hy, -2, 2)], 1); N[i] = dict(zip(v.tolist(), (nn/np.linalg.norm(nn, axis=1, keepdims=True)).astype(np.float32)))
    r = np.random.default_rng(3); from scipy.ndimage import gaussian_filter; g = gaussian_filter(r.normal(size=(512, 512)), 5, mode='wrap'); g = g/g.std(); man = lambda x, y: g[(np.asarray(y)*1.3).astype(int) % 512, (np.asarray(x)*1.3).astype(int) % 512]
    for i in np.unique(do):
        if K.T_[i]['tipo'] == 'nada': continue          # pátio e viela vêm prontos com o bloco
        t = K.T_[i]; k = MK[t['tipo']]
        for b in np.unique(bs[do == i].astype(str)):
            f = T[(do == i) & (bs == b)]; v, ix = np.unique(f, return_inverse=True); X = np.stack([P[v, 0], [H[i][a] for a in v.tolist()], -P[v, 1]], 1); f2 = ix.reshape(-1, 3); a, d, e = X[f2[:, 0]], X[f2[:, 1]], X[f2[:, 2]]; vira = np.cross(d-a, e-a)[:, 1] < 0; f2[vira] = f2[vira][:, ::-1]; co = (1+.07*man(P[v, 0], P[v, 1]))[:, None]*np.ones((1, 3)); novo(b, 'chao', GRP(t)).tri(k, X, [N[i][a] for a in v.tolist()], np.stack([X[:, 0], X[:, 2]], 1)/MAT[k][1], np.clip(co, 0, 1.2), f2)
    ed = {}
    for j, (f, d) in enumerate(zip(T.tolist(), do.tolist())):
        for a, b in ((0, 1), (1, 2), (2, 0)): ed.setdefault((min(f[a], f[b]), max(f[a], f[b])), []).append((d, j))
    pn = {t['id'] for t in K.T_ if t['nome'].startswith('ponte_')}; le = next(t['id'] for t in K.T_ if t['nome'] == 'leito'); nd = 0
    for (a, b), q in ed.items():
        if len(q) != 2 or q[0][0] == q[1][0]: continue
        (d1, j1), (d2, j2) = q
        if K.T_[d1]['tipo'] == 'nada' and K.T_[d2]['tipo'] == 'nada': continue
        h1 = (H[d1][a], H[d1][b]); h2 = (H[d2][a], H[d2][b]); pq = (d1 in pn) != (d2 in pn)
        if pq and le not in (d1, d2):          # encontro da ponte: parede que segura a rua, virada para o trilho
            jp = j1 if d1 in pn else j2; h = h1 if d1 in pn else h2; dirn = c[jp]-(P[a]+P[b])/2; ab = P[b]-P[a]; n = np.array([-ab[1], ab[0]]); n = n if n@dirn > 0 else -n; novo('estacao', 'chao', 'muro_do_corte').q('concreto', [g3(*P[a], K.TRILHO), g3(*P[b], K.TRILHO), g3(*P[b], h[1]-.02), g3(*P[a], h[0]-.02)], v3(n)); 
        if max(abs(h1[0]-h2[0]), abs(h1[1]-h2[1])) < .0005: continue
        alto1 = sum(h1) > sum(h2); lo = [min(x, y) for x, y in zip(h1, h2)]; hi = [max(x, y) for x, y in zip(h1, h2)]
        if pq and le in (d1, d2): lo = [h-1.1 for h in hi]
        jb = j2 if alto1 else j1; dirn = c[jb]-(P[a]+P[b])/2; ab = P[b]-P[a]; n = np.array([-ab[1], ab[0]]); n = n if n@dirn > 0 else -n; tp = {K.T_[d1]['tipo'], K.T_[d2]['tipo']}; dh = max(hi[0]-lo[0], hi[1]-lo[1]); k = 'guia' if 'calcada' in tp and dh < .3 or 'canteiro' in tp else 'concreto' if dh > .9 or le in (d1, d2) else 'cimento'
        nm = 'guias' if k == 'guia' else 'muro_do_corte' if le in (d1, d2) else 'desniveis'; novo(str(bs[jb]) if nm != 'muro_do_corte' else 'estacao', 'chao', nm).q(k, [g3(*P[a], lo[0]-.02), g3(*P[b], lo[1]-.02), g3(*P[b], hi[1]), g3(*P[a], hi[0])], v3(n), c=(1, 1, 1) if k != 'concreto' else (.9, .88, .84)); nd += 1
    # por baixo da ponte: brita, laje e vigas
    m = novo('estacao', 'chao', 'chao_brita'); mm = novo('estacao', 'chao', 'ponte_por_baixo'); pp = K.ponte
    for tr in shapely.delaunay_triangles(pp).geoms:
        if not pp.contains(tr.representative_point()): continue
        q = np.array(tr.exterior.coords)[:3]
        for mal, k, h, n in ((m, 'brita', K.TRILHO, 1), (mm, 'concreto', K.DECK-1.1, -1)): X = np.array([g3(*a, h) for a in q]); s = np.cross(X[1]-X[0], X[2]-X[0])[1]*n; mal.tri(k, X, [Y*n]*3, X[:, [0, 2]]/MAT[k][1], np.ones((3, 3)), [0, 1, 2] if s > 0 else [0, 2, 1])
    print('desníveis', nd)
hg = lambda x, y: float(K.G(x, y))
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'conjunto_pecas.py')).read())
if __name__ == '__main__':
    chao(); pecas(); tot = 0; GB = blocos()
    OBJ.pop('b', None)
    for b, (aq, lu, pc) in GB.items(): OBJ[b] = aq; LUZ[b] = lu; PEC[b] = pc
    for b in sorted(OBJ):
        if SO and b not in SO: continue
        S = f'{SD}/{b}'; os.makedirs(S, exist_ok=True); A = {a: fim(S, a, sorted(q.items(), key=lambda x: x[0])) for a, q in sorted(OBJ[b].items())}; t = sum(a['triangulos'] for a in A.values()); tot += t; print(b, t, {k: v['triangulos'] for k, v in A.items()}, round(sum(a['mb'] for a in A.values()), 1), 'MB')
        json.dump(dict(bloco=b, origem='zero da planta campo/palmeiral/planta/conjunto.json; x leste, y cima, z sul', arquivos=A, pecas=PEC[b], luzes=LUZ[b], arvores=ARV[b]), open(S+'/bloco.json', 'w'), ensure_ascii=False)
    c14 = next(p for b in PEC for p in PEC[b] if p.get('casa_dele')); json.dump(dict(pos=[c14['pos'][0], -c14['pos'][2], c14['pos'][1]], giro=math.radians(c14['giro'])), open(E+'/c14.json', 'w')); print('total', tot, c14)
