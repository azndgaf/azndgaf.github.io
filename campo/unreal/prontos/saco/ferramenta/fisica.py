# O saco como a Unreal vai simular: miolo + satélites presos por mola frouxa (Physics Asset), atrito, roda do carro e pontapé. SI, Z para cima.
import numpy as np, math
from pano import TIPOS
MASSA = {'mercado': 1.2, 'saco30': 3.0, 'saco100': 7.0, 'rasgado': 2.2}
def ossos(nome):
    P = TIPOS[nome]; R, H = P['R'], P['H']; no = H + R * .30; rb = min(.29 * H, .42 * R) if nome != 'saco100' else .38 * R
    L = [('miolo', 0, 0, (.50 if nome != 'saco100' else .42) * H, .60 * R, .34)]
    if nome == 'mercado':
        for k, n in enumerate(('base_1', 'base_2', 'base_3')): a = math.radians(90 + 120 * k); L.append((n, .60 * R * math.cos(a), .60 * R * math.sin(a), rb, rb, .17))
        L += [('lado', 0, 0, .72 * H, .50 * R, .12), ('no', R * .10, -R * .07, no - .015, .020, .03)]
    else:
        for n, x, y in (('base_f', 1, 0), ('base_t', -1, 0), ('base_e', 0, 1), ('base_d', 0, -1)): L.append((n, .60 * R * x, .60 * R * y, rb, rb, .125))
        L += [('lado_e', -.22 * R, .40 * R, .64 * H, .50 * R, .07), ('lado_d', .22 * R, -.40 * R, .64 * H, .50 * R, .07), ('no', R * .10, -R * .07, no - .015, .028, .02)]
    m = np.array([l[5] for l in L]); m = m / m.sum() * MASSA[nome]
    return [l[0] for l in L], np.array([l[1:4] for l in L], float), np.array([l[4] for l in L]), m
def molas(nome):
    n, p, r, m = ossos(nome); H = TIPOS[nome]['H']; base = np.array([q.startswith('base') for q in n]); sobre = m[~base].sum() * 9.8 / base.sum(); cede = min(.10 * H, .026)
    k = np.where(base, sobre / cede, 0.); lado = np.array([q.startswith('lado') for q in n]); k = np.where(lado, m * 9.8 / (.045 * H), k); no = np.array([q == 'no' for q in n]); k = np.where(no, m * 9.8 / .006, k)
    c = 2 * .75 * np.sqrt(k * m); q = p - p[0]; alvo = q.copy(); alvo[base, 2] -= sobre / k[base]; s = ~base; s[0] = False; alvo[s, 2] += m[s] * 9.8 / k[s]; alvo[0] = 0
    return k, c, alvo
def giro(w, dt):
    a = np.linalg.norm(w) * dt
    if a < 1e-9: return np.eye(3)
    u = w / np.linalg.norm(w); K = np.array([[0, -u[2], u[1]], [u[2], 0, -u[0]], [-u[1], u[0], 0]]); return np.eye(3) + math.sin(a) * K + (1 - math.cos(a)) * K @ K
class Saco:
    def __init__(s, nome, pos, giroz=0., tomba=None, amolece=1.):
        s.nome = nome; s.n, s.p, s.r, s.m = ossos(nome); s.k, s.c, s.alvo = molas(nome); s.k = s.k * amolece; s.R = giro(np.array([0, 0, giroz]), 1) if tomba is None else giro(np.array(tomba, float), 1) @ giro(np.array([0, 0, giroz]), 1)
        s.x = np.array(pos, float) + s.p @ s.R.T; s.v = np.zeros_like(s.x); s.w = np.zeros(3); s.I = (s.m * ((s.p - s.p[0]) ** 2).sum(1)).sum() * .15 + (.4 * s.m * s.r ** 2).sum(); s.a = 0.; s.estourou = None; s.dorme = 0.; s.dormiu = None; s.toque = np.zeros(len(s.n), bool)
    def reff(s): return s.r * (1 - .70 * s.a)
    def alvos(s): e = np.array([1 + .45 * s.a, 1 + .45 * s.a, 1 - .72 * s.a]); return s.x[0] + (s.alvo * e) @ s.R.T
class Mundo:
    def __init__(M, sacos, inclina=0., mu=.70, dt=1 / 960): M.S = sacos; M.N = np.array([math.sin(math.atan(inclina)), 0, math.cos(math.atan(inclina))]); M.mu = mu; M.dt = dt; M.t = 0.; M.roda = None; M.pe = None; M.coisas = []
    def contato(M, s, i, n, pen, vo=0., mu=None, outro=None, j=None, pe=None):
        re = s.reff()[i]; b = -n * re; vc = s.v[i] + np.cross(s.w, b) - vo; vn = vc @ n; g = 1 / s.m[i]
        if outro is not None: g += 1 / outro.m[j]; vc = vc - outro.v[j] - np.cross(outro.w, n * outro.reff()[j]); vn = vc @ n
        if pe is not None: g += 1 / pe['m']
        J = max(0., -vn + min(1.2, .15 * max(0, pen - .0008) / M.dt)) / g; vt = vc - vn * n; l = np.linalg.norm(vt); F = J * n
        if l > 1e-9: gt = g + re * re / s.I; F = F - vt / l * min((M.mu if mu is None else mu) * J, l / gt)
        s.v[i] += F / s.m[i]; s.w += np.cross(b, F) / s.I
        if pe is not None: pe['v'] = pe['v'] - F / pe['m']
        if outro is not None: outro.v[j] -= F / outro.m[j]; outro.w -= np.cross(n * outro.reff()[j], F) / outro.I
        return J
    def passo(M):
        dt = M.dt; M.t += dt
        for s in M.S:
            if s.dormiu is not None and M.pe is None and M.roda is None: continue
            T = s.alvos(); f = s.k[:, None] * (T - s.x) - s.c[:, None] * (s.v - s.v[0] - np.cross(s.w, s.x - s.x[0])); f[0] = 0; tq = -np.cross(s.x - s.x[0], f).sum(0); f[0] = -f.sum(0)
            s.v += (f / s.m[:, None] + np.array([0, 0, -9.8])) * dt; s.v *= 1 - .15 * dt; s.w += tq / s.I * dt; s.w *= 1 - (3.0 if s.toque.any() else .3) * dt
        for it in range(4):
            for s in M.S:
                re = s.reff(); d = s.x @ M.N - re; s.toque = d < .002
                for i in np.flatnonzero(d < .0005): M.contato(s, i, M.N, -d[i])
                if M.pe is not None and M.t < M.pe['ate']:
                    c = M.pe['x']
                    for i in range(len(re)):
                        q = s.x[i] - c; l = np.linalg.norm(q)
                        if l < re[i] + .055: M.contato(s, i, q / l, re[i] + .055 - l, M.pe['v'], .5, pe=M.pe)
            for a in range(len(M.S)):
                for b in range(a + 1, len(M.S)):
                    A, B = M.S[a], M.S[b]; q = A.x[:, None] - B.x[None]; l = np.linalg.norm(q, axis=-1); so = A.reff()[:, None] + B.reff()[None] - l
                    if (so > .001).any() and (A.dormiu is None) != (B.dormiu is None): A.dormiu = B.dormiu = None; A.dorme = B.dorme = 0.   # vizinho mexeu, acorda
                    for i, j in zip(*np.nonzero(so > 0)): M.contato(A, i, q[i, j] / l[i, j], so[i, j], 0., .35, B, j)
        if M.pe is not None: M.pe['x'] = M.pe['x'] + M.pe['v'] * dt
        if M.roda is not None:                                             # roda: teto que desce sobre o saco
            Rr, xc, zc, vx = .288, M.roda['x0'] + M.roda['v'] * M.t, .288 + M.roda.get('sobe', .03), M.roda['v']
            for s in M.S:
                quer = 0.; la = M.roda.get('lata')
                if la:                                                     # para-choque e assoalho: empurram, dobram o saco para baixo e ele passa por baixo
                    for i in range(len(s.n)):
                        f = xc + la['frente'] - s.x[i, 0]
                        if 0 < f + s.r[i] * .5 and s.x[i, 0] > xc - 3. and la['y0'] < s.x[i, 1] < la['y1']:
                            teto = .19 + .30 * max(0, 1 - max(0, f) / .12); falta = s.x[i, 2] + s.reff()[i] - teto
                            if falta > 0: s.v[i, 2] = min(s.v[i, 2], -min(3, falta / .04)); s.v[i, 0] += (vx * .75 - s.v[i, 0]) * 9 * dt; quer = max(quer, min(.50, falta / (s.r[i] * 1.2)))
                rasga = 0.
                for i, eixo in [(i, e) for i in range(len(s.n)) for e in M.roda.get('eixos', (0.,))]:
                    dx = s.x[i, 0] - xc - eixo; dy = s.x[i, 1] - M.roda['y']
                    if abs(dx) < Rr and abs(dy) < .0875 + s.r[i] * .6:
                        teto = zc - math.sqrt(Rr * Rr - dx * dx); topo = s.x[i, 2] + s.reff()[i]
                        if topo > teto:
                            falta = topo - teto; s.v[i, 2] = min(s.v[i, 2], -min(6, falta / .02)); lado = np.sign(dy if abs(dy) > .01 else .5 - (i % 2)); s.v[i, 1] += lado * 25 * dt; s.v[i, 0] += (vx * .5 - s.v[i, 0]) * 12 * dt; quer = max(quer, min(1, falta / (s.r[i] * .9))); rasga = max(rasga, falta)
                s.a = min(1., max(s.a, s.a + (quer - s.a) * min(1, dt / .02)))
                if quer == 0 and s.estourou is None: s.a = max(0., s.a - dt / .4)
                if quer == 0 and s.estourou: s.a = max(.62, s.a - dt / .35)
                if s.a > .55 and rasga > 0 and s.estourou is None: s.estourou = M.t; M.solta(s, vx)
        for c in M.coisas:
            c['v'][2] -= 9.8 * dt; c['x'] += c['v'] * dt; c['R'] = giro(c['w'], dt) @ c['R']
            if c['x'][2] < c['r']: c['x'][2] = c['r']; c['v'][2] = max(0, -c['v'][2] * .25) if c['v'][2] < -.3 else 0; c['v'][:2] *= 1 - c['freia'] * dt; c['w'] *= 1 - c['freia'] * dt
            if c['x'][2] < c['r'] * 1.6:                                   # deita na face que cabe: casca e caixinha chatas, o resto rolando de lado
                e = c['R'][:, {'casca': 2, 'caixinha': 1}.get(c['n'], 2)]; up = np.array([0, 0, 1.]); alvo = up * np.sign(e[2] + 1e-9) if c['n'] in ('casca', 'caixinha') else (e - up * e[2]) / (np.linalg.norm(e - up * e[2]) + 1e-9)
                if c['n'] == 'casca': alvo = up
                if c['n'] != 'papel': c['R'] = giro(np.cross(e, alvo) * 14 + (np.array([.5, 0, 0]) if e @ alvo < -.95 else 0), dt) @ c['R']
            for o in M.coisas:
                if o is not c: q = c['x'] - o['x']; l = np.linalg.norm(q[:2]) + 1e-6; c['v'][:2] += q[:2] / l * max(0, .16 - l) * 60 * dt
        for s in M.S:
            if s.dormiu is not None and M.pe is None and M.roda is None: continue
            s.x += s.v * dt; s.R = giro(s.w, dt) @ s.R; E = np.sqrt((s.m * (s.v ** 2).sum(1)).sum() / s.m.sum())
            s.dorme = s.dorme + dt if E < .02 and s.toque.sum() >= 2 and (s.x @ M.N - s.reff()).min() < .005 else 0.
            if s.dorme > .5: s.dormiu = M.t
            else: s.dormiu = None
    def solta(M, s, vx):
        rng = np.random.default_rng(4)
        for q, (n, r, fr) in enumerate((('casca', .012, 9), ('latinha', .033, 1.6), ('papel', .028, 5), ('garrafinha', .032, 1.8), ('caixinha', .024, 6), ('copo', .030, 4))):
            a = (1 if q % 2 else -1) * rng.uniform(.9, 1.5); M.coisas.append(dict(n=n, r=r, freia=fr, x=s.x[0] + np.array([rng.uniform(-.05, .05), math.copysign(.10, a), .03]), v=np.array([vx * rng.uniform(.05, .35), a * rng.uniform(.7, 1.5), rng.uniform(.6, 1.8)]), w=rng.normal(0, 9, 3), R=giro(rng.normal(0, 2, 3), 1)))
    def roda_ate(M, T, cada=None, cb=None):
        k = 0
        while M.t < T - 1e-9:
            if cb and M.t >= k * cada: cb(M); k += 1
            M.passo()
