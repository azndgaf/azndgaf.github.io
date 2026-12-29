# O que muda de um carro para o outro. Tudo medido no proprio GLB (metros; frente = -y, cima = +z).
import bpy, sys, os, json, numpy as np
AQ = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.environ.get('CARROS') or os.path.abspath(AQ + '/../../../exporta/carros'); TMP = os.environ.get('FEIXE', '/tmp/feixe')
ID = os.environ.get('CARRO', '48x'); W = f'{TMP}/{ID}'; os.makedirs(W, exist_ok=True)
#        massa kg, motor+cambio kg, forca da estrutura, portas, coluna B ate o teto?, de quem e cada vidro lateral
FICHA = {'48x':      dict(massa=1430, motor=235, forca=1.5, bico=1.45, portas=2, coluna=False, vidros=('porta_f', 'carroceria')),
         'chaveco':  dict(massa=880,  motor=125, forca=.88, bico=1., portas=2, coluna=True,  vidros=('porta_f', 'carroceria')),
         'cidadao':  dict(massa=1290, motor=185, forca=1.32, bico=1.1, portas=4, coluna=True,  vidros=('porta_f', 'porta_t', 'carroceria')),
         'grisalho': dict(massa=1420, motor=215, forca=1.42, bico=1.12, portas=4, coluna=True,  vidros=('porta_f', 'porta_t', 'carroceria'))}[ID]
def pontos(o):
    a = np.empty(len(o.data.vertices) * 3); o.data.vertices.foreach_get('co', a); R = np.array(o.matrix_world); return a.reshape(-1, 3) @ R[:3, :3].T + R[:3, 3]
def grava(o, X):
    R = np.linalg.inv(np.array(o.matrix_world)); o.data.vertices.foreach_set('co', (X @ R[:3, :3].T + R[:3, 3]).ravel())
def malhas(): return [o for o in bpy.data.objects if o.type == 'MESH']
RODAS = {k: (np.array([v['centro'][0], -v['centro'][2], v['centro'][1]]), v['raio'], v['largura']) for k, v in json.load(open(f'{RAIZ}/{ID}.json'))['rodas'].items()}
def abre():
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=f'{RAIZ}/{ID}-l0.glb')
    # dois acertos no carro inteiro: chapa de dentro da tampa que furava a pintura; parede do cofre que entrava no pneu
    for o in malhas():
        me = o.data
        if o.name.startswith('tampa'):
            ix = {i for i, m in enumerate(me.materials) if m and m.name == 'pintura_fosca'}; I = sorted({v for p in me.polygons if p.material_index in ix for v in p.vertices})
            if I: X = pontos(o); X[I] += [0, -.012, -.008]; grava(o, X)
        if o.name == 'cofre':
            X = pontos(o); c, r, l = RODAS['roda_f_e']; xi = abs(c[0]) - l / 2 - .015; k = (np.hypot(X[:, 1] - c[1], X[:, 2] - c[2]) < r + .06) & (np.abs(X[:, 0]) > xi); X[k, 0] = np.sign(X[k, 0]) * xi; grava(o, X)
        me.update()
def caixa(n):
    X = np.concatenate([pontos(o) for o in malhas() if o.name in (n, n + '_e', n + '_d')]); return X.min(0), X.max(0)
class S: pass
def mede():
    s = S(); C = {n: caixa(n) for n in ('capo', 'tampa', 'porta_f', 'parachoque_f', 'parachoque_t', 'carroceria', 'parabrisa', 'motor', 'roda_f', 'roda_t') + (('porta_t',) if FICHA['portas'] == 4 else ())}
    s.yf = C['parachoque_f'][0][1]; s.yb = C['parachoque_t'][1][1]; s.meia = C['carroceria'][1][0]; s.topo = C['carroceria'][1][2]
    s.ef = RODAS['roda_f_e'][0][1]; s.et = RODAS['roda_t_e'][0][1]; s.rt0 = C['roda_t'][0][1]; s.xi = RODAS['roda_f_e'][0][0] - RODAS['roda_f_e'][2] / 2
    s.p0, s.p1 = C['porta_f'][0][1], C['porta_f'][1][1]; s.q0, s.q1 = (C['porta_t'][0][1], C['porta_t'][1][1]) if FICHA['portas'] == 4 else (None, None)
    X = np.concatenate([pontos(o) for o in malhas() if o.name.startswith('parabrisa')]); a, b = X[X[:, 2] < X[:, 2].min() + .06], X[X[:, 2] > X[:, 2].max() - .06]; s.a0, s.a1 = a[a[:, 0].argmax()], b[b[:, 0].argmax()]
    s.fogo = s.p0 + .10; s.capo0, s.capo1 = C['capo'][0][1], C['capo'][1][1]; s.cz0, s.cz1 = C['capo'][0][2], C['capo'][1][2]; s.t0, s.t1, s.tz0 = C['tampa'][0][1], C['tampa'][1][1], C['tampa'][0][2]; s.vento = C['parabrisa'][1][1]; s.motor = (C['motor'][0] + C['motor'][1]) / 2; s.fim = s.q1 if FICHA['portas'] == 4 else s.p1
    return s
def casos(s):
    # as mesmas 25 situacoes do Tor, com o obstaculo na distancia certa deste carro
    P, T, L, m = round(s.yf - .05, 3), round(s.yb + .06, 3), round(s.meia + .07, 3), round((s.p0 + s.fim) / 2 - (.15 if FICHA['portas'] == 4 else 0), 3); a, b = round(s.ef - .07, 3), round(s.et + .02, 3); D = {}
    for n, v in (('15', 4.2), ('30', 8.3), ('56', 15.6)): D['frente_' + n] = f'0 {-v} parede {P} 0 0 .14'
    for l, k in (('e', 1), ('d', -1)):
        D[f'quina_{l}_25'] = f'0 -6.9 parede {P} {.15*k} {k} .15'; D[f'quina_{l}_45'] = f'0 -12.5 parede {P} {.15*k} {k} .15'; D[f'poste_{l}_45'] = f'0 -12.5 poste {round(min(.5, s.xi - .12) * k, 2)} {s.yf-.21:.3f} .14 .15'; D[f'tras_{l}_40'] = f'0 0 tras {T} 11.1 {.6*k} .15'
        for n, v, y in (('porta', 8.3, m), ('porta', 13.9, m), ('paralama', 11.1, a), ('roda_tras', 11.1, b)): D[f"{n}_{l}_{ {8.3:30, 13.9:50, 11.1:40}[v]}"] = f'0 0 lado {L*k} {-v*k} {y} .15'
    for n, v in (('25', 6.9), ('45', 12.5), ('65', 18)): D['poste_' + n] = f'0 {-v} poste 0 {s.yf-.23:.3f} .14 .14'
    D['poste_65_teto'] = D['poste_65']   # e depois o poste cai no teto: a queda gravada no Tor, na altura e na distancia deste carro
    q = open(AQ + '/cai-tor.txt').read().split('\n'); A = np.array([l.split() for l in q[1:] if l.strip()], float); A[:, 1::3] += s.yf + 2.05; A[:, 2::3] += s.topo - 1.40; open(W + '/cai.txt', 'w').write(f'{len(A)}\n' + '\n'.join(' '.join(f'{v:.4f}' for v in l) for l in A) + '\n')
    D['tras_25'] = f'0 0 tras {T} 6.9 0 .15'; D['tras_50'] = f'0 0 tras {T} 13.9 0 .15'; D['capotou'] = f'0 0 teto {s.topo+.20:.3f} 5.5 0.10 .16'
    return D
