# Como cada madeira racha. A fibra corre em z: tudo e comprido em z e fino em x e y. Campo negativo = tem materia.
from monta import *
GAP = .00035
def caixa_redonda(x, y, b=.0011): qx = x - W + b; qy = np.abs(y - T / 2) - T / 2 + b; return np.hypot(np.maximum(qx, 0), np.maximum(qy, 0)) + np.minimum(np.maximum(qx, qy), 0) - b
def furos(x, y, z):
    M = E_(W - .080 - x, np.abs(y - T / 2) - .0085, np.abs(z - zL) - .0835); Te = E_(W - .0036 - x, np.abs(y - T / 2) - .0122, np.abs(z - zL) - .1185)
    return OU(M, Te, np.hypot(x - XF, z - ZC - MZ) - .0105, np.hypot(x - XF, z - ZC) - .0145, E_(np.abs(x - XF) - .0066, ZC - .0270 - z, z - ZC))
def fenda(g, xc, za, zb, e, s, inc=.35):
    """racha fina no veio: afina nas pontas, serpenteia, atravessa inclinada"""
    c = xc + ruido((g.n[2],), (.09 / g.d[2],), s) * .0026 + ruido((g.n[2],), (.022 / g.d[2],), s + 1) * .0007; return np.abs(g.x - c - (g.y - T / 2) * inc - g.r(.05, .004, .03, s + 2) * .0004) - (e * np.clip(np.minimum(g.z - za, zb - g.z) / .16, -1, 1) - .0001)
def popular():
    g = Grade((RX, -.0027, RZ[0]), (W + .0027, T + .0027, RZ[1]), (.0009, .0009, .0020)); x, y, z = g.x, g.y, g.z; S0 = caixa_redonda(x, y); S = E_(S0, -furos(x, y, z)); G = GAP
    fi = g.r(.0011, .0012, .045, 1) * .0010 + g.r(.0035, .004, .10, 2) * .0034 + g.r(.012, .012, .16, 3) * .0042
    zc = .965; u = (z - zc) / np.where(z > zc, .33, .39); p = 1 - np.abs(u) ** 1.5; w = .073 * p * (.76 + .48 * y / T); D = (W - w) - x + fi * np.clip(p * 3, .12, 1); ag = g.r(.0016, .0018, .5, 5); ag2 = g.r(.005, .006, .5, 6)
    corte = lambda e, A, s=1: (z - (e + A * (.7 * ag + .7 * ag2) * s)) * .06
    c2 = W - .026 + g.r(.02, .004, .13, 7) * .0026 + g.r(.02, .0012, .04, 17) * .0005 + (y - T / 2) * .25; ym = T * .5 + g.r(.005, .02, .14, 8) * .0020 + g.r(.0012, .02, .05, 18) * .0005; ed = c2 - x; fr = y - ym; d = D + G; pe = {}
    e1, e2, e3, e4, e5, e6 = corte(zL + .120, .016), corte(zL - .05, .045, -1), corte(zL + .075, .05), corte(zL - .145, .035), corte(zL - .235, .028, -1), corte(zL + .20, .03)
    pe['presa_frente'] = E_(S, d, -ed + G, fr + G, -e1 + .0002); pe['ripa_1'] = E_(S, d, -ed + G, fr + G, e1 + .0006, -e5 + .0003); pe['ripa_2'] = E_(S, d, -ed + G, -fr + G, -e2 + .0002, e6 + .0003)
    pe['ripa_3'] = E_(S, d, -ed + G, -fr + G, e2 + .0006, -e4 + .0003); pe['presa_borda'] = E_(S, d, ed + G, -e3 + .0003); pe['ripa_4'] = E_(S, d, ed + G, e3 + .0008, -e4 + .0003)
    e7 = corte(1.222, .012); pe['presa_frente'] = E_(pe['presa_frente'], e7 + .0004); pe['presa_borda'] = E_(pe['presa_borda'], e7 + .0004)   # a raiz da lasca continua na porta
    resto = OU(-e7, E_(-ed, fr, e5), E_(-ed, -fr, -e6), E_(-ed, -fr, e4), E_(ed, e4))
    K = OU(fenda(g, W - .050, 1.19, 1.47, .0011, 40), fenda(g, W - .038, .53, .73, .0013, 50), fenda(g, W - .084, .70, 1.13, .0008, 60), fenda(g, W - .019, .55, .84, .0009, 70))
    pe['folha'] = E_(S, OU(-D, resto), -K); return g, S, S0, pe
def apartamento():
    g = Grade((RX, -.0027, RZ[0]), (W + .0027, T + .0027, RZ[1]), (.0010, .0008, .0021)); x, y, z = g.x, g.y, g.z; S0 = caixa_redonda(x, y); S = E_(S0, -furos(x, y, z)); G = GAP; ch = .0040; xb = W - .030; xs = W - .072
    ag = g.r(.0016, .0018, .5, 5); ag2 = g.r(.005, .006, .5, 6); corte = lambda e, A, s=1: (z - (e + A * (.7 * ag + .7 * ag2) * s)) * .06
    fr, tr = y - ch, T - ch - y; miolo = E_(-fr, -tr)                      # <0 dentro do miolo; fr<0 chapa da frente; tr<0 chapa de tras
    cola = lambda xc, s: xc + g.r(.02, .006, .06, s) * .00035                # junta colada: reta
    jb, js = cola(xb, 7), cola(xs, 8); mei = T * .5 + g.r(.004, .02, .16, 9) * .0024
    # miolo: a regua da borda e o primeiro sarrafo partem na junta, cada um numa altura
    b0, b1, bm = corte(.665, .022), corte(1.335, .020, -1), corte(zL + .055, .040); s0, s1, sm_ = corte(.800, .034), corte(1.215, .034, -1), corte(zL - .02, .045); q0 = corte(.90, .05)
    pe = {}; B = E_(S, miolo + G, jb - x + G); Sr = E_(S, miolo + G, x - jb + G, js - x + G)
    pe['presa_borda'] = E_(B, -bm + .0004); pe['ripa_1'] = E_(B, bm + .0008, -b0 + .0003); pe['ripa_2'] = E_(Sr, -sm_ + .0004, s1 + .0003); pe['ripa_3'] = E_(Sr, sm_ + .0008, -s0 + .0003, y - mei + G); pe['ripa_4'] = E_(Sr, sm_ + .0008, -q0 + .0003, mei - y + G)
    # chapas: arrancam mais largo que o miolo, em lingua comprida
    fz = g.r(.0013, .03, .055, 21) * .0034 + g.r(.005, .03, .10, 22) * .0075
    def lente(zc, hc, hb, w): u = (z - zc) / np.where(z > zc, hc, hb); p = 1 - np.abs(u) ** 1.7; return (W - w * p) - x + fz * np.clip(p * 3, .15, 1), p
    Df, _ = lente(.965, .37, .36, .098); Dt, _ = lente(.985, .40, .37, .122); f1, f2 = corte(zL + .140, .014), corte(zL - .11, .035); t1 = corte(zL + .150, .018)
    pe['presa_frente'] = E_(S, fr + G, Df + G, -f1 + .0003); pe['chapa_1'] = E_(S, fr + G, Df + G, f1 + .0006, -f2 + .0003); pe['chapa_2'] = E_(S, fr + G, Df + G, f2 + .0006)
    pe['presa_tras'] = E_(S, tr + G, Dt + G, -t1 + .0003); pe['chapa_3'] = E_(S, tr + G, Dt + G, t1 + .0006)
    r1, r2 = corte(1.285, .008), corte(1.330, .008); pe['presa_frente'] = E_(pe['presa_frente'], r1 + .0004); pe['presa_tras'] = E_(pe['presa_tras'], r2 + .0004)
    fora_miolo = OU(x - js, E_(x - jb, js - x, OU(-s1, E_(s0, y - mei), E_(q0, mei - y))), E_(jb - x, b0))
    K = OU(fenda(g, W - .055, 1.24, 1.47, .0009, 40, .1), fenda(g, W - .047, .52, .78, .0010, 50, .1), fenda(g, W - .100, .74, 1.12, .0008, 60, .1), E_(np.abs(x - jb) - .0004, OU(1.33 - z, z - .68), z - 1.45, .55 - z))
    pe['folha'] = E_(S, OU(E_(miolo, fora_miolo), E_(fr, OU(-Df, -r1)), E_(tr, OU(-Dt, -r2))), -K); return g, S, S0, pe
def batente():
    xf = W + .003; g = Grade((xf - .0027, -.002, JZ[0]), (W + .0362, BY + .0027, JZ[1]), (.0008, .0008, .0020)); x, y, z = g.x, g.y, g.z; b = .0010; qx, qy = xf - x + b, y - BY + b; S0 = np.hypot(np.maximum(qx, 0), np.maximum(qy, 0)) + np.minimum(np.maximum(qx, qy), 0) - b
    S = E_(S0, -E_(x - W - .021, np.abs(y - T / 2) - .0105, np.abs(z - zL) - .070), -E_(x - xf - .0031, np.abs(y - T / 2) - .0134, np.abs(z - zL) - .0870))
    fi = g.r(.0011, .0012, .045, 1) * .0009 + g.r(.0035, .004, .09, 2) * .0028; u = (z - zL + .01) / np.where(z > zL - .01, .27, .31); p = 1 - np.abs(u) ** 1.6; k = np.clip(p * 3, .12, 1)
    D = E_(x - xf - .027 * p + fi * k, T / 2 - .006 + (1 - p) * .024 - y + g.r(.0012, .0011, .05, 4) * .0008 * k + g.r(.004, .0035, .10, 5) * .0024 * k); ag = g.r(.0016, .0016, .5, 6); ag2 = g.r(.005, .005, .5, 7); corte = lambda e, A: (z - (e + A * (.7 * ag + .7 * ag2))) * .06
    e1, e2 = corte(zL + .045, .032), corte(zL - .10, .03); pe = {'presa_batente': E_(S, D + GAP, -e1 + .0003), 'lasca_batente_1': E_(S, D + GAP, e1 + .0007, -e2 + .0003), 'lasca_batente_2': E_(S, D + GAP, e2 + .0007)}
    c = T / 2 + .004 + ruido((g.n[2],), (.05 / g.d[2],), 11) * .0014; K = OU(*[np.abs(y - c + (x - xf) * .5) - (.0010 * np.clip(np.minimum(z - a, b_ - z) / .12, -1, 1) - .0001) for a, b_ in ((1.16, 1.38), (.68, .80))]); pe['batente'] = E_(S, -D, -K); return g, S, S0, pe
def mapa_racha(g, pe, lado, tam):
    """lado: 'frente' (com a testa desdobrada depois de W) ou 'tras'. Volta em mm, na janela do fecho"""
    A = np.stack([np.broadcast_to(f, g.n) for f in pe.values()]); L = np.where(A.min(0) < 0, A.argmin(0) + 1, 0); ix = lambda v, e: int(round((v - g.a[e]) / g.d[e])); d = .001; X = np.arange(JAN[0], JAN[1], d); Z = np.arange(JAN[2], JAN[3], d); C = np.zeros((len(Z), len(X)), bool)
    zi = (Z - g.a[2]) / g.d[2]; za = (zi >= 0) & (zi <= g.n[2] - 1); zk = np.clip(zi.round().astype(int), 0, g.n[2] - 1); M = np.zeros((len(Z), len(X)), 'i4') + list(pe).index('folha') + 1
    k = (X >= RX) & (X <= W - .001); j = ix(.0012 if lado == 'frente' else T - .0012, 1); M[np.ix_(za, k)] = L[np.clip(((X[k] - g.a[0]) / g.d[0]).round().astype(int), 0, g.n[0] - 1), j][:, zk[za]].T
    if lado == 'frente': k = (X > W + .0008) & (X < W + T - .0008); M[np.ix_(za, k)] = L[ix(W - .0012, 0)][np.clip(((X[k] - W - g.a[1]) / g.d[1]).round().astype(int), 0, g.n[1] - 1)][:, zk[za]].T; M[:, np.abs(X - W) < .0011] = M[:, [np.argmin(np.abs(X - W + .0015))]]
    furo = (np.abs(X[None] - XF) < .017) & (np.abs(Z[:, None] - zL) < .083); testa = (X[None] > W - .002) & (np.abs(X[None] - W - T / 2) < .0135) & (np.abs(Z[:, None] - zL) < .121)
    B = np.zeros_like(C); B[:-1] |= M[:-1] != M[1:]; B[:, :-1] |= M[:, :-1] != M[:, 1:]; B &= ~(nd.binary_dilation(furo | testa, iterations=2)); r = nd.distance_transform_edt(~B) * d * 1000 if B.any() else np.full(B.shape, 999.)
    v, u = np.meshgrid(np.linspace(0, r.shape[0] - 1, tam[0]), np.linspace(0, r.shape[1] - 1, tam[1]), indexing='ij'); return nd.map_coordinates(r.astype('f4'), [v, u], order=1).astype('f4')
def mapa_batente(g, pe, tam):
    A = np.stack([np.broadcast_to(f, g.n) for f in pe.values()]); L = np.where(A.min(0) < 0, A.argmin(0) + 1, 0); d = .0008; S_ = np.arange(0, UB[0], d); Z = np.arange(UB[1], UB[2], d); M = np.full((len(Z), len(S_)), list(pe).index('batente') + 1); zi = ((Z - g.a[2]) / g.d[2]).round().astype(int); za = (zi >= 0) & (zi < g.n[2])
    y = S_ - .004; k = (y > -.0018) & (y < BY - .001); M[np.ix_(za, k)] = L[int(round((W + .0042 - g.a[0]) / g.d[0]))][((y[k] - g.a[1]) / g.d[1]).round().astype(int)][:, zi[za]].T; x = S_ - .050 + W; k = (S_ > .050) & (x > W + .0042) & (x < W + .036); M[np.ix_(za, k)] = L[((x[k] - g.a[0]) / g.d[0]).round().astype(int), int(round((BY - .0012 - g.a[1]) / g.d[1]))][:, zi[za]].T
    for a in (S_ > BY + .003) & (S_ < .054),: M[:, a] = M[:, [np.argmin(np.abs(S_ - BY - .0025))]]
    B = np.zeros(M.shape, bool); B[:-1] |= M[:-1] != M[1:]; B[:, :-1] |= M[:, :-1] != M[:, 1:]; B &= ~((np.abs(S_[None] - .004 - T / 2) < .015) & (np.abs(Z[:, None] - zL) < .09)); r = nd.distance_transform_edt(~B) * d * 1000; v, u = np.meshgrid(np.linspace(0, r.shape[0] - 1, tam[0]), np.linspace(0, r.shape[1] - 1, tam[1]), indexing='ij'); return nd.map_coordinates(r.astype('f4'), [v, u], order=1).astype('f4')
def farpas(o, n, sem, comp=(.012, .060), larg=(.0006, .0020), em_pe=0, evita=None):
    """fiapos que ficam em pe na quebra, no rumo da fibra. Devolve malha nova, para juntar na peca"""
    V = verts(o); F = tris(o); N = normais(V, F); C = V[F].mean(1); a = np.linalg.norm(np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]), axis=1) / 2; mi = np.empty(len(o.data.polygons), 'i4'); o.data.polygons.foreach_get('material_index', mi); nome = [m.name for m in o.data.materials]; cru = np.array([nome[i] in CRUS for i in mi]); k = np.where(cru & (np.abs(N[:, 2]) > .10) & (a > 1e-8) & (np.abs(C[:, 2] - zL) > .125))[0]
    if len(k) < 5: return None
    r = np.random.default_rng(sem); esc = r.choice(k, min(n, len(k)), replace=False, p=(np.abs(N[k, 2]) ** .5) / (np.abs(N[k, 2]) ** .5).sum()); VV = []; FF = []; MI = []
    if em_pe:   # e as que levantam da beira da racha, para o lado de quem chutou
        k2 = np.where(cru & (C[:, 1] > .0004) & (C[:, 1] < .006) & (np.abs(C[:, 2] - zL) < .30) & (np.abs(C[:, 2] - zL) > .02) & (a > 1e-8) & (N[:, 1] < .3))[0]
        if len(k2) > em_pe: pp = r.choice(k2, em_pe, replace=False, p=a[k2] / a[k2].sum()); esc = np.concatenate([esc, pp])
    for ik, f in enumerate(esc):
        pe_ = em_pe and ik >= len(esc) - em_pe
        s = np.sign(N[f, 2]) if not pe_ else r.choice([-1, 1]); L = r.uniform(*comp) * r.uniform(.5, 1); w = r.uniform(*larg); t = r.uniform(0, 6.3); la = N[f] * [1, 1, 0]; la = la / (np.linalg.norm(la) + 1e-6); curva = la * r.uniform(.05, .28) * L + r.normal(0, .03, 3) * L; b = C[f] - N[f] * .0006 - np.array([0, 0, s * .002]);
        if pe_: L = r.uniform(.030, .085); w = r.uniform(.0010, .0030); curva = np.array([r.normal(0, .06), -r.uniform(.10, .30), 0]) * L
        i0 = len(VV); m = 3
        for q in range(m):
            u = q / m; c = b + np.array([0, 0, s * L * u]) + curva * u * u; ww = w * (1 - u * .75)
            for j in range(3): an = t + j * 2.094; VV.append(c + ww * np.array([math.cos(an), .55 * math.sin(an), 0]))
        VV.append(b + np.array([0, 0, s * L]) + curva)
        for q in range(m):
            for j in range(3):
                a0, a1 = i0 + q * 3 + j, i0 + q * 3 + (j + 1) % 3
                T_ = [(a0, a1, i0 + m * 3)] if q == m - 1 else [(a0, a1, a1 + 3), (a0, a1 + 3, a0 + 3)]
                for t_ in T_: FF.append(t_ if s > 0 else t_[::-1]); MI.append(mi[f])
    VV = np.array(VV); FF = np.array(FF); MI = np.array(MI)
    if evita is not None:   # fiapo que encostaria em outra peca nao nasce
        import trimesh; ok = [not evita.in_collision_single(trimesh.Trimesh(VV[i * 10:i * 10 + 10], FF[i * 15:i * 15 + 15] - i * 10, process=False)) for i in range(len(VV) // 10)]; k = np.repeat(ok, 15); FF, MI = FF[k], MI[k]; us = np.unique(FF); mp = np.zeros(len(VV), int); mp[us] = np.arange(len(us)); VV = VV[us]; FF = mp[FF]
    Nn = normais(VV, FF); o2 = obj('farpas', VV, FF, list(o.data.materials), MI, uv_cru(VV[FF], Nn).reshape(-1, 2)); quinas(o2, 80); return o2
