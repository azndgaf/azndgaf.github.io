"""Teste de atravessar: quanto falta para o estojo, a bala e o pente encostarem no aço. Nota de passar: zero. uso: prova.py passos.jsonl"""
import sys, os, json, collections, numpy as np; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/..'); from dist import dist
def cil(r, L, n=20): t = np.linspace(0, 2 * np.pi, n, endpoint=False); return np.concatenate([np.c_[np.full(n, x), q * np.cos(t), q * np.sin(t)] for x, q in [(x, r) for x in np.linspace(-L, L, 9)] + [(-L, r * .5), (L, r * .5)]])
t = np.linspace(0, 2 * np.pi, 16, endpoint=False); ogiva = np.concatenate([np.c_[np.full(16, x), q * np.cos(t), q * np.sin(t)] for x in (10, 12, 14, 16, 18, 19.4) for q in [np.sqrt(max(0, 4.5 ** 2 - (max(x - 9, 0) * .42) ** 2))]])
import v9 as f; m = f.malha('carregador', False)[0]; pente = m[::max(1, len(m) // 2500)]; PT = dict(estojo=cil(4.9, 9.5), bala=np.concatenate([cil(4.9, 9.5), ogiva]), pente=pente, pente_solto=pente)
def leva(M, P): M = np.array(M).reshape(4, 3); return P @ M[:3] + M[3]
def volta(M, P): M = np.array(M).reshape(4, 3); return (P - M[3]) @ np.linalg.inv(M[:3])
pior = collections.defaultdict(lambda: (9, '', 0)); onde = {}; det = {}; ruim = collections.Counter(); chao = 0; n = 0; ant = None
for l in open(sys.argv[1]):
    c, s, mv, cn, obj, ch = json.loads(l); n += 1; chao += len(ch); k = (s, json.dumps(obj));
    if k == ant: continue
    ant = k
    for nome, M in obj:
        if nome == 'pente' and abs(M[-1]) < .05: continue
        Q = leva(M, PT[nome]); W = {} ; sl = volta(mv, Q); W['ferrolho'] = dist('ferrolho', sl).min(); W['miras'] = min(dist('mira_tras', sl).min(), dist('mira_frente', sl).min()); W['corpo'] = dist('corpo', Q).min()
        if nome != 'pente': W['cano'] = dist('cano', volta(cn, Q)).min()
        if nome == 'pente': W['corpo'] = dist('corpo', Q[Q[:, 2] < -46]).min() if (Q[:, 2] < -46).any() else 9
        if nome == 'bala': m = Q[:, 0] < -4; W['cano'] = dist('cano', volta(cn, Q))[m].min() if m.any() else 9 # ponta já dentro do cano fechado não se vê
        for p, d in W.items():
            if d < pior[nome, p][0]: pior[nome, p] = (round(float(d), 2), c, s); onde[nome, p] = (Q[np.argmin(dist(p, {'ferrolho': sl, 'cano': volta(cn, Q), 'corpo': Q}[p]))].round(1).tolist() if p != 'miras' else '')
            if d < (.2 if nome == 'estojo' else 0): ch2 = (nome, p, c.split(' aperto')[0].rstrip('0123456789 ').split(' ')[-1]); ruim[ch2] += 1; det[ch2] = min(det.get(ch2, (9,)), (round(float(d), 2), s, c, Q[np.argmin(dist(p, sl))].round(1).tolist() if p == 'ferrolho' else ''))
print(n, 'passos de 2 ms'); [print('%-12s %-9s menor folga %6.2f mm   %s  s=%s  ponto %s' % (*k, *v, onde.get(k, ''))) for k, v in sorted(pior.items())]; print('ATRAVESSOU:', sum(ruim.values()), dict(ruim)); [print('  ', k, v) for k, v in det.items()]; print('estojo sobre estojo no chão:', chao)
