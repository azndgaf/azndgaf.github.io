# Pano de verdade (campo/unreal/TECIDO.md): uma face só, quadrados de 2 a 3 cm, pose tirada de simulação, pontos presos em vermelho na cor de vértice, bainha em malha à parte.
from oficina import *
TEC = {}; GSM = {'cortina de box': 120, 'cortininha de pia': 110, 'cortina de janela': 60, 'toalha': 450, 'camiseta': 165, 'lencol': 150, 'jaqueta': 420, 'manta': 380, 'flamula': 160, 'toldo e lona': 500}
RIJ = {'cortina de box': (14, 2.2), 'cortininha de pia': (9, .25), 'cortina de janela': (7, .06), 'toalha': (10, 1.4), 'camiseta': (8, .25), 'lencol': (9, .30), 'jaqueta': (12, 1.6), 'manta': (9, .9), 'flamula': (9, .4), 'toldo e lona': (13, 2.6)}
def pano(nome, q, mt, pinos, tipo, corre=False, mao=False, bate=(), apoio=(), passa=.03, barra=None, varao=None, argolas=None, nota=''):      # devolve a malha pronta, com 'Preso'
    V = np.asarray(q[0]); me = peca('T_' + nome, [(V, q[1], q[2], mt)], ang=180); pr = np.zeros(len(V))
    if pinos is not None and len(pinos): P = V[list(pinos)]; d = np.min(np.linalg.norm(V[:, None] - P[None], axis=2), axis=1); pr = 1 - np.clip((d - .002) / passa, 0, 1)
    assert len(me.vertices) == len(V), nome; me.attributes.new('Preso', 'FLOAT', 'POINT').data.foreach_set('value', pr.astype(np.float32)); a, b = np.median([len(f) for f in q[1]]), len(V)
    if b > 2500: print('PANO PESADO', nome, b)
    TEC[nome] = dict(tipo=tipo, gsm=GSM[tipo], vertices=b, presos=int((pr > .99).sum()), corre=corre, mao=mao, bate=list(bate), apoio=list(apoio), barra=barra, varao=varao, argolas=argolas, nota=nota); return me
def solta(q, tipo, solidos=(), pinos=None, quadros=60, auto=False, dist=.004, enc=0.): r, d = RIJ[tipo]; s = simula(q, solidos, pinos, quadros, .12 + GSM[tipo] / 900, r, d, dist, enc, True, auto); assert not np.isnan(s[0]).any() and np.ptp(s[0], 0).max() < 4, 'o pano explodiu'; return s
def bainha(nome, V, nx, linha, mt, ny, alt=1, e=.0014):      # barra costurada: tira dupla que acompanha as últimas fileiras; pespontada
    G = np.asarray(V).reshape(ny + 1, nx + 1, 3); A = G[linha]; B = G[linha + alt if linha == 0 else linha - alt]; B = A + (B - A) * min(1, .022 / max(np.linalg.norm(B - A, axis=1).mean(), 1e-6)); t = np.gradient(A, axis=0); n = np.cross(t, B - A); n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-9; dn = (A - B) / (np.linalg.norm(A - B, axis=1, keepdims=True) + 1e-9) * .0012; R = [B - n * e, A + dn - n * e, A + dn + n * e, B + n * e]; m = nx + 1; F = [(j * m + i, j * m + i + 1, (j + 1) * m + i + 1, (j + 1) * m + i) for j in range(3) for i in range(nx)]; L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(A, axis=0), axis=1))]; me = peca('T_' + nome, [(np.concatenate(R), F, np.stack([np.tile(L, 4), np.repeat([.022, 0, 0, .022], m)], -1), mt)]); return me
def franzida(larg, alt, fim, passo, tipo, sem, argolas=0, solidos=(), quadros=70, prof=.05, fase=0.):      # pano mais largo que o vão, enfiado no cano ou preso em argolas, deixado cair
    nx, ny = int(round(larg / passo)), int(round(alt / passo)); r = rnd(sem); n = argolas - 1 if argolas else max(2, int(round(larg / .17))); s = np.linspace(0, 1, 2001)
    f = lambda A: (s * fim, A * np.sin(s * n * TAU / (1 if argolas else 1) + fase)); comp = lambda A: np.hypot(np.diff(f(A)[0]), np.diff(f(A)[1])).sum(); a, b = 0., .5
    for _ in range(40): m = (a + b) / 2; a, b = (m, b) if comp(m) < larg else (a, m)
    X, Y = f(a); L = np.r_[0, np.cumsum(np.hypot(np.diff(X), np.diff(Y)))]; u = np.linspace(0, L[-1], nx + 1); px, py = np.interp(u, L, X), np.interp(u, L, Y); t = np.linspace(0, 1, ny + 1); mu = 1 + .10 * ondas(np.stack(np.meshgrid(u, t * alt), -1).reshape(-1, 2) @ np.eye(2, 3), 9, sem).reshape(ny + 1, nx + 1); V = np.stack([np.tile(px, (ny + 1, 1)) - fim / 2 + .004 * r.normal(size=(ny + 1, 1)), np.tile(py, (ny + 1, 1)) * mu, np.repeat(t[:, None] * alt, nx + 1, 1)], -1).reshape(-1, 3)
    F = [(j * (nx + 1) + i, j * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i) for j in range(ny) for i in range(nx)]; U = np.stack([np.tile(u, ny + 1), np.repeat(t * alt, nx + 1)], -1); topo = ny * (nx + 1)
    if argolas: pin = sorted({topo + int(round(i / (argolas - 1) * nx)) for i in range(argolas)}); V[pin, 1] = 0
    else: V[topo:, 1] *= .55; pin = list(range(topo, topo + nx + 1))
    q = solta((V, F, U), tipo, solidos, pin, quadros, auto=True, dist=.0035); return q, pin, nx, ny
def parede_(y, n=1): return (np.array([(-3, y, -3), (3, y, -3), (3, y, 3), (-3, y, 3)]), [(0, 1, 2, 3)])
def sobre(larg, comp, passo, tipo, r=.0095, meio=.48, atras=.020, frente=.020, sem=1, tras=None):      # pendurado em cima de um cano: toalha, pano de prato
    nx, ny = int(round(larg / passo)), int(round(comp / passo)); b = varre(np.array([(-.5, 0, 0), (0, 0, 0), (.5, 0, 0)]), circ(r + .0025, 14)); q = grade(nx, ny, lambda s, t: ((s - .5) * larg + .004 * np.sin(t * 9 + sem), np.where(np.abs(t - meio) < .03, 0, np.where(t < meio, atras, -frente)) + .006 * np.sin(s * 11 + sem) * np.abs(t - meio), r + .009 - np.maximum(np.abs(t - meio) - .03, 0) * comp)); pin = [i for i in range(len(q[0])) if abs(q[2][i][1] - meio) < .6 / ny]; s_ = solta(q, tipo, [b[:2]] + ([parede_(tras)] if tras else []), pin, 60); V = afasta(s_[0], [(-.5, 0, 0), (.5, 0, 0)], r + .0022); return (V, q[1], np.asarray(q[2]) * [larg, comp]), pin, nx, ny
def cabide_(): return curvo([(-.20, 0, -.055), (-.14, 0, -.022), (0, 0, .004), (.14, 0, -.022), (.20, 0, -.055)], 6)
def vestida(png, larg, tipo='camiseta', sem=0, ez=1., mang=.62, passo=.023, tras=None, r=.0115, meia=.214):      # roupa no cabide: as dobras entram antes, a simulação decide
    cp = cabide_(); cb = varre(cp, circ(.0085, 10)); v, f, u = molda(P_ + png, larg, passo, .085, (.30 * larg, .90)); v = np.array(v); v[:, 2] *= ez; v[:, 2] += .070; xa = np.abs(v[:, 0]); v[:, 2] -= np.maximum(xa - .20, 0) * .85; v[:, 0] = np.sign(v[:, 0]) * (np.minimum(xa, .20) + np.maximum(xa - .20, 0) * mang); tq = np.clip((-.03 - v[:, 2]) / .5, 0, 1.2); on = (.017 * np.sin(v[:, 0] / (.55 + .5 * tq) * 44 + sem) + .007 * np.sin(v[:, 0] * 81 + sem)) * tq ** .6; v[:, 1] += on - (.010 * tq if tras else 0); v[:, 0] *= 1 - .07 * tq
    pin = [i for i in range(len(v)) if v[i, 2] > -.008 - abs(v[i, 0]) * .38 and .050 < abs(v[i, 0]) < .195 and abs(v[i, 1]) < .013]; s_ = solta((v, f, u), tipo, [cb[:2]] + ([parede_(tras)] if tras else []), pin, 70, dist=.003, enc=-.02); V = s_[0]; V[:, 0] = np.clip(V[:, 0], -meia, meia) + .10 * (V[:, 0] - np.clip(V[:, 0], -meia, meia)); mg = np.abs(V[:, 0]) > .15; V[mg, 1] = np.clip(V[mg, 1], -.040, .040); V = afasta(V, cp, r); return (V, f, u), pin
def desencosta(V, F, me, d=.0045, M_=None, voltas=30):      # tira o pano de dentro de uma peça pronta, pela face mais perto, sem mexer no resto
    from mathutils.bvhtree import BVHTree
    bv = BVHTree.FromPolygons([(M_ @ v.co) if M_ else v.co.copy() for v in me.vertices], [tuple(p.vertices) for p in me.polygons]); V = np.array(V, float); Fa = np.array(F)
    lado = np.array([(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1), (.5, .5, 0, 0), (0, .5, .5, 0), (0, 0, .5, .5), (.5, 0, 0, .5), (.25, .25, .25, .25)])
    for _ in range(voltas):
        Q = np.einsum('ab,fbk->fak', lado, V[Fa]); em = np.zeros_like(V); ct = np.zeros(len(V))
        for f in range(len(Fa)):
            for a in range(9):
                h = bv.find_nearest(Vector(Q[f, a]), .03)
                if h[0] is None: continue
                k_ = (Vector(Q[f, a]) - h[0]); s = k_.dot(h[1]); 
                if s < d: k = Fa[f][lado[a] > 0]; em[k] += np.array(h[1]) * (d + .001 - s); ct[k] += 1
        if not ct.any(): break
        V += em / np.maximum(ct, 1)[:, None]
    return V
def ombro(V):      # a ponta do cabide fica dentro da cava, sem furar a beira
    V = np.array(V, float); xa = np.abs(V[:, 0]); f = np.clip(np.minimum(V[:, 2] + .125, .012 - V[:, 2]) / .025, 0, 1) * (xa > .150); xa += .026 * f; m = (f > .9) & (np.abs(V[:, 1]) < .012); xa[m] = np.maximum(xa[m], .216); V[:, 0] = np.sign(V[:, 0]) * xa; return V
