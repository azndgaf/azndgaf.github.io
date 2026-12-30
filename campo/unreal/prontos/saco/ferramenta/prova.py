import numpy as np, math
from fisica import *
L = []; ruim = 0; INC = .078
def linha(n, a, v, ok=None):
    global ruim; ok = None if ok is None else bool(ok); ruim += ok is False; L.append(f"| {n} | {a} | {v} | {'medida' if ok is None else 'sim' if ok else '**não**'} |")
f = lambda x, c=1: f'{x:.{c}f}'.replace('.', ',')
for nome in MASSA:
    s = Saco(nome, (0, 0, .10)); M = Mundo([s], INC); h0 = TIPOS[nome]['H']; mi = [9]; M.roda_ate(4, 1 / 60, lambda M: mi.__setitem__(0, min(mi[0], (s.x[0] - s.reff()[0]) @ M.N if 0 else s.x[0] @ M.N)))
    d = s.x @ M.N - s.reff(); base = [i for i, n in enumerate(s.n) if n.startswith('base')]; linha(f'{nome}: solto de 10 cm na ladeira, dorme em', '< 3 s', f(s.dormiu or 9, 2) + ' s', s.dormiu is not None and s.dormiu < 3)
    linha(f'{nome}: folga embaixo ao dormir', '< 5 mm', f(max(0, d[base].max()) * 1000) + ' mm, afunda ' + f(max(0, -d[base].min()) * 1000), d[base].max() < .005 and d.min() > -.003); linha(f'{nome}: miolo desce ao bater, e fica', 'achata', f((s.p[0, 2] + 0 - mi[0]) * 1000, 0) + ' mm, depois ' + f((s.p[0, 2] - s.x[0] @ M.N) * 1000, 0) + ' mm', None); linha(f'{nome}: escorrega na ladeira até dormir', '-', f(np.hypot(*(s.x[0, :2])) * 100) + ' cm')
de = lambda s: np.abs(np.linalg.norm(s.x - s.x[0], axis=1) - np.linalg.norm(s.p - s.p[0], axis=1)).max(); s = Saco('saco30', (0, 0, 0)); b = Saco('saco30', (.28, .03, .12), 1.); c = Saco('saco30', (.13, .02, .46), .5); M = Mundo([s, b, c], 0); pk = [0]; M.roda_ate(5, 1 / 60, lambda M: pk.__setitem__(0, max(pk[0], de(s), de(b), de(c)))); q = np.linalg.norm(s.x[:, None] - b.x[None], axis=-1); de = lambda s: np.abs(np.linalg.norm(s.x - s.x[0], axis=1) - np.linalg.norm(s.p - s.p[0], axis=1)).max()
linha('três de 30 L, dois encostam e o terceiro cai em cima', 'encosta e deforma', f'entram {f(max(0, (s.r[:, None] + s.r[None] - q).max()) * 1000)} mm, cedem {f(pk[0] * 1000, 0)} mm no choque e {f(max(de(s), de(b), de(c)) * 1000, 0)} no fim', pk[0] > .015 and (s.r[:, None] + s.r[None] - q).max() < .008); linha('os três dormem', '< 5 s', f(max(s.dormiu or 9, b.dormiu or 9, c.dormiu or 9)) + ' s', s.dormiu is not None and b.dormiu is not None and c.dormiu is not None)
for nome, v in (('mercado', 6.), ('saco30', 6.), ('saco100', 6.)):
    s = Saco(nome, (0, 0, 0)); M = Mundo([s], 0); M.roda_ate(.8); R = TIPOS[nome]['R']; M.pe = dict(m=2.5, x=np.array([-R - .30, .03, .09]), v=np.array([v, 0, .8]), t0=M.t, ate=M.t + .30 / v + .05); x0 = s.x[0].copy(); t0 = M.t; to = [0, 0]; 
    def cb(M):
        if np.linalg.norm(s.v[0]) > .08: to[0] = M.t - t0
        to[1] = max(to[1], math.degrees(math.acos(min(1, max(-1, s.R[2, 2])))))
    M.roda_ate(t0 + 4, 1 / 60, cb); d = s.x[0] - x0; linha(f'{nome}: chute de {f(v * 3.6, 0)} km/h de pé', 'rola torto e para logo', f'anda {f(np.hypot(d[0], d[1]), 2)} m, desvia {f(abs(d[1]) * 100, 0)} cm, tomba até {to[1]:.0f}°, para em {f(to[0])} s', to[0] < 2 and np.hypot(d[0], d[1]) < 3)
s = Saco('saco30', (0, 0, 0)); M = Mundo([s], 0); M.roda = dict(lata=dict(frente=.81, y0=-.07, y1=1.55), eixos=(0., -2.464), x0=-1.2, v=15 / 3.6, y=.02); hs = []; M.roda_ate(3, 1 / 120, lambda M: hs.append((s.a, s.x[0, 2]))); linha('carro a 15 km/h por cima', 'espreme, rasga, solta 6 coisas', f'amassa até {max(h[0] for h in hs) * 100:.0f}%, rasga em {f(s.estourou or 0, 2)} s, fica com {100 * (1 - .72 * s.a):.0f}% da altura, {len(M.coisas)} coisas, a mais longe a {f(max(np.hypot(*(c["x"][:2] - s.x[0, :2])) for c in M.coisas) if M.coisas else 0)} m', s.estourou is not None and len(M.coisas) == 6)
print('| O que | Alvo | Simulado | Bateu |\n|---|---|---|---|\n' + '\n'.join(L) + f'\n\nfora do alvo: {ruim}')
