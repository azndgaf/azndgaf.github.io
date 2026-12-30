"""Prova do conjunto na malha exportada (não na função): carro virtual e gente a pé, degrau até 6,5 mm fora de escada, e varredura de chão. python3 conjunto_prova.py /tmp/conj > ../dados/conjunto-prova.txt"""
import json, sys, os, glob, math, collections, numpy as np, shapely
from shapely.geometry import LineString, Point
import conjunto_chao as K
AQ = os.path.dirname(os.path.abspath(__file__)); BS = AQ+'/../../unreal/prontos/base/'; TRI = []; OBS = []
BL = ['avenida-1', 'campo', 'estacao', 'favelinha', 'mata-1', 'mata-2']+[os.path.basename(p) for p in glob.glob(BS+'conjunto-*') if not p.endswith('comum')]+['blocos-a', 'blocos-b']
for b in BL:
    for arq in (('chao', 'patio', 'escadas', 'colisao') if b.startswith('blocos') else ('chao', 'predios', 'estacao', 'rua')):
        p = f'{BS}{b}/{arq}.gltf'
        if not os.path.exists(p): continue
        g = json.load(open(p)); d = open(p[:-4]+'bin', 'rb').read()
        def ac(i): a = g['accessors'][i]; v = g['bufferViews'][a['bufferView']]; return np.frombuffer(d, {5126: np.float32, 5125: np.uint32}[a['componentType']], a['count']*(3 if a['type'] == 'VEC3' else 1), v['byteOffset'])
        for n in g['nodes']:
            if 'mesh' not in n or n['name'] == 'poca': continue          # água não é piso
            rt = n.get('rotation', [0, 0, 0, 1]); an_ = 2*math.atan2(rt[1], rt[3]); MR = np.array([[math.cos(an_), 0, math.sin(an_)], [0, 1, 0], [-math.sin(an_), 0, math.cos(an_)]])*n.get('scale', [1])[0]; bk = b.startswith('blocos')
            piso = arq == 'chao' or bk and arq != 'colisao' or arq == 'predios' and n['name'].startswith('loja') or arq == 'estacao' and n['name'] in ('plataformas', 'escadas')
            for q in g['meshes'][n['mesh']]['primitives']:
                P = ac(q['attributes']['POSITION']).reshape(-1, 3)@MR.T+np.float32(n['translation']); t = P[ac(q['indices']).reshape(-1, 3)]
                if piso: TRI.append(t)
                if arq != 'chao' and not (bk and arq != 'colisao'): OBS.append(t[np.ptp(t[:, :, 1], axis=1) > .3])
T = np.concatenate(TRI).astype(float); a, b, c = T[:, 0], T[:, 1], T[:, 2]; ar = np.cross(b-a, c-a)[:, 1]; T = T[ar > 1e-6]; G = collections.defaultdict(list)          # só o que olha para cima
for i, t in enumerate(T):
    for x in range(math.floor(t[:, 0].min()-.01), math.floor(t[:, 0].max()+.01)+1):
        for z in range(math.floor(t[:, 2].min()-.01), math.floor(t[:, 2].max()+.01)+1): G[x, z].append(i)
G = {k: np.array(v) for k, v in G.items()}
def alt(x, y, teto=1e9):
    z = -y; i = G.get((math.floor(x), math.floor(z)))
    if i is None: return None
    t = T[i]; a, b, c = t[:, 0], t[:, 1], t[:, 2]; d = (b[:, 2]-c[:, 2])*(a[:, 0]-c[:, 0])+(c[:, 0]-b[:, 0])*(a[:, 2]-c[:, 2]); u = ((b[:, 2]-c[:, 2])*(x-c[:, 0])+(c[:, 0]-b[:, 0])*(z-c[:, 2]))/d; v = ((c[:, 2]-a[:, 2])*(x-c[:, 0])+(a[:, 0]-c[:, 0])*(z-c[:, 2]))/d; ok = (u > -1e-3) & (v > -1e-3) & (u+v < 1.001); h = (u*a[:, 1]+v*b[:, 1]+(1-u-v)*c[:, 1])[ok]; h = h[h < teto]; return float(h.max()) if len(h) else None
OB = np.concatenate(OBS).astype(float); GO = collections.defaultdict(list)          # parede, grade, poste: o que está em pé no caminho
for i, t in enumerate(OB):
    n = max(1, int(max(np.ptp(t[:, 0]), np.ptp(t[:, 2]))/.5)); u, v = np.meshgrid(np.linspace(0, 1, n+1), np.linspace(0, 1, n+1)); m = u+v <= 1.0001; p = t[0]+(t[1]-t[0])*u[m][:, None]+(t[2]-t[0])*v[m][:, None]
    for c in {(math.floor(a), math.floor(b)) for a, b in p[:, [0, 2]]}: GO[c].append(i)
def bate(a, b):
    c = {(math.floor(p[0])+i, math.floor(p[2])+j) for p in (a, b) for i in (-1, 0, 1) for j in (-1, 0, 1)}; i = sorted({k for q in c for k in GO.get(q, ())})
    if not i: return False
    t = OB[i]; d = b-a; e1 = t[:, 1]-t[:, 0]; e2 = t[:, 2]-t[:, 0]; h = np.cross(d, e2); de = (e1*h).sum(1); k = abs(de) > 1e-9; f = np.where(k, 1/np.where(k, de, 1), 0); s = a-t[:, 0]; u = f*(s*h).sum(1); q = np.cross(s, e1); v = f*(q@d); w = f*(e2*q).sum(1); return bool((k & (u >= 0) & (v >= 0) & (u+v <= 1) & (w >= 0) & (w <= 1)).any())
tudo = []
def corre(nome, pts, lats=(-.75, .75), escada=False, passo=.02):
    p = np.array(pts, float); s = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]; q = np.arange(0, s[-1], passo); X, Y = np.interp(q, s, p[:, 0]), np.interp(q, s, p[:, 1]); tx, ty = np.gradient(X), np.gradient(Y); l = np.maximum(np.hypot(tx, ty), 1e-9); tx, ty = tx/l, ty/l; bur = 0; pior = (0, 0, 0); ram = 0; h0 = h1 = None; bt = []
    for la in lats:
        h = []; ult = None
        for x, y, a_, b_ in zip(X, Y, tx, ty): v = alt(x-b_*la, y+a_*la, 1e9 if ult is None else ult+.5); h.append(np.nan if v is None else v); ult = v if v is not None else ult
        for k in range(0, len(h)-25, 25):
            for z in (.6, 1.5): a, b = (np.array([X[m]-ty[m]*la, h[m]+z, -(Y[m]+tx[m]*la)]) for m in (k, k+25)); bate(a, b) and bt.append((round(float(X[k]), 1), round(float(Y[k]), 1)))
        h = np.array(h); bur += int(np.isnan(h).sum()); d = np.diff(h); d2 = abs(d[1:-1]-(d[:-2]+d[2:])/2); j = int(np.nanargmax(d2)) if len(d2) else 0; pior = max(pior, (float(d2[j]), round(float(X[j]), 1), round(float(Y[j]), 1))); k = int(1/passo); ram = max(ram, float(np.nanmax(abs(h[k:]-h[:-k])))) if len(h) > k else ram; h0, h1 = h[0], h[-1]
    ok = not bur and not bt and (escada and pior[0] < .19 or pior[0] < .0066); tudo.append(ok); print(f'{nome:46s}{s[-1]:6.0f} m  sobe {h1-h0:+6.2f}  rampa {ram*100:4.1f}%  buracos {bur}  degrau {pior[0]*1000:5.1f} mm em {pior[1:]}  {"BATE em "+str(bt[0])+" " if bt else ""}{"OK" if ok else "REPROVADO"}{" (escada)" if escada else ""}')
def par(l, d): return list((l if d == 0 else l.offset_curve(d)).coords)
def suave(pts, r=4):          # curva do carro, sem quina
    l = LineString(pts); s = np.arange(0, l.length, .25); P = np.array([l.interpolate(q).coords[0] for q in s]+[pts[-1]]); k = max(1, int(r/.25)); P2 = np.pad(P, ((k, k), (0, 0)), 'edge'); w = np.ones(2*k+1)/(2*k+1); return np.stack([np.convolve(P2[:, j], w, 'valid') for j in (0, 1)], 1)
R = {n: v[0] for n, v in K.RUAS.items()}; con = LineString([(-228, 86.2), *R['Rua do Conjunto'].coords[1:]]); W = lambda u, v: tuple(K.U*u+K.V*v); pe = (-.12, .12); r4 = LineString([W(60, 156.35), W(260, 156.35)]); X4 = R['Rua do Meio'].project(r4.intersection(R['Rua do Meio'])); Y4 = max(R['Volta de Cima'].project(q) for q in shapely.get_parts(r4.intersection(R['Volta de Cima'])))
if __name__ == '__main__':
    print('Carro (rodas a 0,75 m do centro)')
    for d in (-3.2, -1.8, 1.8, 3.2): corre(f'Rua do Conjunto, faixa {d:+}', suave(par(con, d)[:-1]+[(70, 90.6-d*0+d)]))
    for d in (-1.5, 1.5): corre(f'Rua da Escola {d:+}', suave(par(R['Rua da Escola'], d))); corre(f'Rua do Meio {d:+}', suave(par(R['Rua do Meio'], d))); corre(f'Rua dos Blocos {d:+}', suave(par(R['Rua dos Blocos'], d)[0:-1])); corre(f'Volta de Cima {d:+}', suave(par(R['Volta de Cima'], d)))
    corre('da Teotônio até a porta da casa dele', suave(par(con, -1.8)[:-1]+[(76, 88.6), (128, 81.2), *[(q[0]+.6, q[1]) for q in par(shapely.ops.substring(R['Rua do Meio'], 8, X4), 0)], W(156, 156.4)], 2.5)); corre('sai pela portaria das casas até o campo', suave([W(160, 156.4), *par(shapely.ops.substring(R['Volta de Cima'], Y4, R['Volta de Cima'].length-20), 0), (206, 103.9), (244, 103.1)], 2.5)); corre('Teotônio, entra na Rua do Conjunto', suave([(-260, 38), (-238.5, 86), (-215, 87.4), (-190, 89.2)], 4)); corre('Teotônio, sentido norte', suave(par(shapely.ops.substring(K.AV, 14, K.AV.project(Point(-157, 344))), -5)))
    for k in range(7):
        l = K.dentro[k].buffer(-1.2); b = shapely.LineString([W(40, K.Q0+K.PER*k), W(260, K.Q0+K.PER*k)]).intersection(shapely.unary_union([K.dentro[k], K.pista])); b = shapely.ops.linemerge(b) if hasattr(b, 'geoms') else b; b = max(b.geoms, key=lambda q: q.length) if hasattr(b, 'geoms') else b; b = shapely.ops.substring(b, 3.4, b.length-3.4); corre(f'rua de dentro {k+1}, de ponta a ponta', par(b, 0))
    for b in K.BLO:
        if 'rua' in b: d0 = b['rua']; corre(f"estacionamento da fileira {b['grupo']} {b['num']}, de ponta a ponta", par(shapely.ops.substring(d0, 4.5, d0.length-4.5), 0))
    corre('garagem do B 1, da Rua do Conjunto até a vaga', [(1.5, 93), tuple(K.BLO[0]['c']+K.BLO[0]['t']*-1.3+K.BLO[0]['w']*17), tuple(K.BLO[0]['c']+K.BLO[0]['t']*-1.3+K.BLO[0]['w']*13.6)]); corre('estradinha, da rua de cima até a churrasqueira', suave([(11.2, 210.4), *K.EST.coords[1:], (-18.6, 124)], 2))
    print('A pé')
    for d, a, b in ((6.6, 2, 45), (-6.6, 2, 45), (6.6, 95, 215), (-6.6, 95, 215)): l = shapely.ops.substring(con, a, b); corre(f'calçada da Rua do Conjunto {d:+}, de {a} a {b} m', par(l, d), pe)
    for d in (6.6, -6.6): corre(f'por cima da ponte {d:+}', par(shapely.ops.substring(con, 40, 98), d), pe)
    for l in K.LOJ:
        if l['entra']: corre('entra: '+l['nome'], [tuple(l['o']+l['n']*w) for w in np.arange(5.6, 18, .5)], pe)
    corre('portão da casa dele até a rua', [W(K.u14, K.L14['frente']+2.3), W(K.u14, K.L14['frente']+6)], pe)
    corre('viela, do campo até a ponta', par(K.VIE, 0)[1:-1], pe); corre('viela, encostado', par(shapely.ops.substring(K.VIE, 2, K.VIE.length-3), .7), pe)
    corre('estradinha a pé, no lombo do meio', list(K.EST.coords)[4:]+[(-16, 121)], pe); corre('churrasqueira, até a brasa', [(-18, 129), (-18.9, 121), (-19.4, 117.2)], pe)
    for b in K.BLO:
        q = lambda u, w: tuple(b['c']+b['t']*u+b['w']*w); corre(f"{b['nome']}: passeio, pátio de ponta a ponta", [q(b['e']+(.6 if b['e'] < -13 else 1), 11.2), q(b['d']-.8, 11.2), q(b['d']-.8, 1.6), q(-12.6, 1.6)], pe)
        if b['viela']: corre(f"{b['nome']}: viela até a rua de cima", [q(15.6, 9), q(15.6, -11.2)], pe, True)
        esc = [q(.8-1.6, 1.9), q(-.8, -1.75)]; corre(f"{b['nome']}: primeiro lance da escada do meio", esc, pe, True)
    for i, a in enumerate(K.ATA): corre(f'atalho {i+1}', par(shapely.ops.substring(a, 0, a.length-1), 0), pe)
    corre('atravessa o campo', [(248, 100), (302, 132)], pe)
    for i, e in enumerate(json.load(open(sys.argv[1]+'/escadas.json'))): corre(f'estação: desce a escada {i+1} até a plataforma', e, pe, True)
    A = shapely.unary_union([t['pol'] for t in K.T_ if t['tipo'] in ('pista', 'calcada', 'dentro', 'frente', 'viela', 'terra', 'campo', 'cimento', 'quintal', 'passeio')]).intersection(shapely.box(K.X0+.5, K.Y0+.5, K.X1-.5, K.Y1-.5)); x0, y0, x1, y1 = A.bounds; gx, gy = np.meshgrid(np.arange(x0, x1, .73), np.arange(y0, y1, .73)); m = shapely.contains_xy(A.buffer(-.02), gx, gy); vaz = [(round(float(x), 1), round(float(y), 1)) for x, y in zip(gx[m], gy[m]) if alt(x, y) is None]; print(f'\nVarredura: {int(m.sum())} pontos de chão andável, {len(vaz)} vazios {vaz[:6]}'); tudo.append(not vaz); print('TUDO OK' if all(tudo) else f'{tudo.count(False)} REPROVADOS')
