# Nada atravessa nada: caixa contra caixa e contra a tábua (caixas orientadas, eixo separador). python3 confere.py
import json, os, sys, numpy as np; from scipy.spatial import cKDTree
J = json.load(open(os.path.dirname(os.path.abspath(__file__)) + '/../../../unreal/prontos/' + os.environ.get('LOJA', 'farmacia') + '/loja.json'))
def R(q): x, y, z, w = q; return np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)], [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)], [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]])
B = [(s['malha'], np.array(u['pos']) + R(u['quat']) @ np.array(s.get('centro_da_caixa_m', [0, 0, 0])), R(u['quat']) if not (s['malha'].startswith('F_') and abs(s['medida_m'][0] - s['medida_m'][2]) < .004) else np.eye(3), np.array(s['medida_m']) / 2 * u['esc']) for s in J['soltos'] for u in s['unidades']]; P = np.array([b[1] for b in B]); rm = max(np.linalg.norm(b[3]) for b in B); pares = cKDTree(P).query_pairs(2 * rm); L = []
def entra(a, b):
    d = b[1] - a[1]; m = 9
    if np.linalg.norm(d) > np.linalg.norm(a[3]) + np.linalg.norm(b[3]): return 0
    for ax in [*a[2].T, *b[2].T, *[np.cross(u, v) for u in a[2].T for v in b[2].T]]:
        n = np.linalg.norm(ax)
        if n < 1e-6: continue
        ax = ax / n; m = min(m, np.abs(ax @ a[2]) @ a[3] + np.abs(ax @ b[2]) @ b[3] - abs(d @ ax))
        if m <= 0: return 0
    return m
for i, j in pares:
    m = entra(B[i], B[j])
    if m > .0015: L.append((float(round(m * 1000, 1)), B[i][0], B[j][0]))
L.sort(reverse=True); cc = [q for q in L if q[1].startswith('C_') and q[2].startswith('C_')]; print('unidades', len(B), 'pares', len(pares)); print('caixa com caixa acima de 1,5 mm:', len(cc), cc[:6]); print('peças de forma livre (caixa em volta, dá falso alarme):', [q for q in L if q not in cc][:14])
for c in J['colisao']:      # contra os móveis
    y = np.radians(c['giro_graus']); Rc = np.array([[np.cos(y), 0, np.sin(y)], [0, 1, 0], [-np.sin(y), 0, np.cos(y)]]); q = [(round(entra(b, ('', np.array(c['centro']), Rc, np.array(c['meio']))) * 1000, 1), b[0]) for b in B]; q = [k for k in q if k[0] > 2]
    q and print('contra', c['nome'], len(q), [(float(a), b) for a, b in sorted(q, reverse=True)[:3]])
