# Carro da rua com as nove formas amassadas (morph targets). Só numpy: lê e grava o GLB direto.   python3 faz.py 48x
# Um campo de deformação só, igual para todas as peças e sempre crescente: a ordem de dentro para fora não muda, então nada de dentro alcança a lata.
# O que é de cada peça (capô que dobra, paralama que abre) só sai PARA FORA. Pneu é pedra: a lata para 3 cm antes dele.
import sys, json, struct, os, numpy as np
AQ = os.path.dirname(os.path.abspath(__file__)); C = AQ + '/../../exporta/carros/'
def S(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
tri = lambda u: 2 / np.pi * np.arcsin(np.sin(u) * .97)
def onda(P, L, d, f): d = np.array(d, float); return tri(P @ (d / np.linalg.norm(d)) * 2 * np.pi / L + f + .35 * np.sin(P[:, 0] * 4.1 + P[:, 2] * 3.3 + f))
def vinco(P): return (onda(P, .62, (.30, .2, 1), 1.1) + .75 * onda(P, .47, (-.42, .1, 1), 2.9) + .45 * onda(P, .34, (.75, -.2, 1), .6)) / 2.2      # poucas dobras grandes
def miudo(P): return (onda(P, .19, (.9, .3, 1), 1.9) + .6 * onda(P, .15, (-.7, .6, 1), 4.)) / 1.6
quina = lambda s: (lambda x: np.exp(-(np.clip(.62 - x * s, 0, 9) / .62) ** 2.2))
CASOS = {'frente_leve': (.10, .62, lambda x: 1 + 0 * x), 'frente_forte': (.38, .14, lambda x: .95 + 0 * x), 'frente_quina_e': (.40, .16, quina(1)), 'frente_quina_d': (.40, .16, quina(-1)),
         'frente_poste': (.52, .06, lambda x: .28 + .72 * np.exp(-(np.abs(x - .02) / .32) ** 2.2)), 'tras_leve': (.09, .40, lambda x: 1 + 0 * x), 'tras_forte': (.27, .0, lambda x: .97 + 0 * x), 'lado_e': (.20, 1, None), 'lado_d': (.20, -1, None)}
def campo(K, caso, nome, p, n):
    """p e n em metros, eixos do jogo: +X esquerda, +Y cima, +Z frente. Devolve posição e quanto a tinta sofreu."""
    D, ini, perfil = CASOS[caso]; x, y = p[:, 0], p[:, 1]
    if caso.startswith('lado'):
        s = ini; a = x * s; q = p.copy(); dz = p[:, 2] - K['lado_z'] - .10; g = S(.02, .80, a)
        k = np.exp(-(np.abs(dz) / (K['lado_l'] * .92)) ** 2.7) * np.exp(-(np.abs(y - .56) / np.where(y > .56, .36, .32)) ** 2.4)      # a bacia: uma pancada só, funda no meio
        t = lambda u, w: 1 / (1 + np.exp((np.sqrt(u * u + .018 ** 2) - w * .5) / (w * .16)))      # dobra de ponta arredondada: chapa não faz navalha
        dob = t(y - .62 - .05 * dz, .17) * np.exp(-(np.abs(dz) / (K['lado_l'] * .80)) ** 4)      # o vinco comprido, na altura do para-choque de quem bateu
        r1 = t(dz - .42 * K['lado_l'] - (y - .6) * .55, .17) - t(dz + .55 * K['lado_l'] + (y - .6) * .8, .19)      # duas dobras de lado, onde a chapa sobrou
        v = D * (.26 * dob * (.4 + .6 * k) + .11 * r1 * S(.05, .4, k) + .05 * tri(dz * 7.3 + y * 5 + 1) * k * (1 - k)); q[:, 0] = x - s * g * (D * .80 * k + v + (.016 * S(0, .15, k) if nome.startswith(DENTRO) else 0));      # forro e banco cedem 16 mm a mais que a porta
        return q, np.clip(.62 * k + .75 * dob * k + .3 * np.abs(r1) * k, 0, 1)
    tr = caso.startswith('tras'); f = -p[:, 2] if tr else p[:, 2]; F0, F1 = K['tras'] if tr else K['frente']; ft, xi, R = K['pneu_t'] if tr else K['pneu_f']
    u = np.clip((f - F0) / (F1 - F0), 0, 1); L = perfil(x); e = S(ini, 1, u) * L; m = np.clip((u - ini) / (1 - ini), 0, 1); P = np.stack([x, y, f], 1); Pt = np.stack([x, y * 1.3, 0 * x], 1)
    rec = D * e * (1 + .13 * vinco(Pt + [0, 0, .7]) * S(.4, 1, m))
    faixa = S(xi - .42, xi - .01, np.abs(x)) ** .7 * (1 - S(2 * R + .02, 2 * R + .16, y)); cabe = np.maximum(0, f - (ft + .035)) * .86; h = .03; mn = .5 * (rec + cabe - np.sqrt((rec - cabe) ** 2 + h * h)) ; mn = np.clip(np.where(cabe > 0, mn, 0), 0, None); rec = rec * (1 - faixa) + mn * faixa      # o pneu segura a lata
    q = p.copy(); f2 = f - rec; arco = np.clip(np.where(m < .52, m / .52, (1 - m) / .48), 0, 1); arco = arco * (1.25 - .25 * arco); r5 = np.sqrt(np.clip(L, 0, 1)); sx = np.sign(x)
    aperta = D * (.10 if caso == 'frente_poste' else 0) * e * S(.25, .8, np.abs(x)); q[:, 0] = x - sx * aperta      # no poste os cantos fecham em volta dele
    des = S(0, .5, m) * L; v = np.zeros(len(x)); tampa = nome.startswith(('capo', 'tampa', 'emblema_t', 'placa_t') if tr else 'capo')
    if tampa:
        deit = S(.25, .8, n[:, 1]) if tr else 1.; alt = D * (.60 if not tr else .52); dy = alt * arco * r5; v = (D * .15 * (vinco(P) + .75) * des + D * .035 * (miudo(P) + 1) * S(.55, 1, m) * L) * (1 - .8 * S(.90, 1, m)); q[:, 1] = y + dy + v * deit
        if nome.startswith(('emblema', 'placa')): q[:, 1] = y + dy; f2 = f2 + .010 * S(0, .15, e)
    elif nome.startswith(('paralama', 'farol', 'lanterna')) or (tr and nome.startswith('carroceria')):
        fora = S(.40, .75, np.abs(x)); b = D * arco * L * fora; v = (D * .10 * (vinco(P * [0, 1, 1]) + .8) * des + D * .03 * (miudo(P) + 1) * S(.6, 1, m) * L) * fora * arco; q[:, 0] += sx * (.20 * b * (.6 if tr else 1) + (0 if nome.startswith(('farol', 'lant')) else 1) * v); q[:, 1] = y + .09 * b * S(.45, .8, y)
    elif nome.startswith(('parachoque', 'placa_f')): q[:, 1] = y - D * .17 * S(-.9, .9, x) * L * S(.2, .8, m)      # solto de um lado, sem degrau no meio
    if nome.startswith('placa_f'): f2 = f2 + .012 * S(0, .15, e)      # a placa fica por cima do plástico amassado
    if nome.startswith('malas'): f2 = f2 - .022 * S(0, .15, m); q[:, 0] -= sx * .022 * S(0, .10, m) * S(.35, .55, np.abs(x)); q[:, 1] -= .012 * S(0, .15, m) * S(.6, .8, y)
    if nome.startswith('teto_int'): f2 = f2 - .012 * S(0, .15, m); q[:, 0] -= sx * .032 * S(0, .15, m) * S(.35, .55, np.abs(x))
    q[:, 2] = -f2 if tr else f2; forca = np.clip(.75 * S(.55, 1, m) * L + des * .45 + 5 * np.abs(v) * des, 0, 1) * (u > 0) * min(1, D / .27); return q, forca
DENTRO = ('teto_int', 'cinto', 'banco', 'malas', 'console', 'painel', 'quadro'); FORA = ('roda', 'volante'); FINO = ('cofre', 'capo', 'paralama', 'parachoque', 'carroceria', 'porta', 'tampa', 'chassi', 'teto_int', 'placa', 'emblema')
def le(cam):
    b = open(cam, 'rb').read(); n = struct.unpack('<I', b[12:16])[0]; return json.loads(b[20:20 + n]), b[28 + n:]
CT = {5126: 'f4', 5125: 'u4', 5123: 'u2', 5121: 'u1'}; NC = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4}
def acc(j, B, i):
    a = j['accessors'][i]; v = j['bufferViews'][a['bufferView']]; o = v.get('byteOffset', 0) + a.get('byteOffset', 0); c = NC[a['type']]; t = np.dtype(CT[a['componentType']]); st = v.get('byteStride', 0) or c * t.itemsize
    r = np.lib.stride_tricks.as_strided(np.frombuffer(B, 'u1', offset=o), (a['count'], st)) if st == c * t.itemsize else np.stack([np.frombuffer(B, 'u1', count=c * t.itemsize, offset=o + k * st) for k in range(a['count'])]); return np.frombuffer(r[:, :c * t.itemsize].tobytes(), t).reshape(-1, c).copy()
def reparte(P, N, U, I, quer):
    """parte arestas ao meio, decidindo só pela posição: malhas vizinhas partem igual e não abre fresta"""
    for alvo in (.17, .09, .055, .042):
        E = np.sort(np.concatenate([I[:, [0, 1]], I[:, [1, 2]], I[:, [2, 0]]]), 1); a, b = P[E[:, 0]], P[E[:, 1]]; corta = (np.linalg.norm(a - b, axis=1) > alvo) & quer((a + b) / 2, alvo)
        if not corta.any(): continue
        un, inv = np.unique(E[corta], axis=0, return_inverse=True); base = len(P); mid = np.full(len(E), -1); mid[corta] = base + inv.ravel(); M = mid.reshape(3, -1).T; md = lambda A: (A[un[:, 0]] + A[un[:, 1]]) / 2
        P, U, nn = np.concatenate([P, md(P)]), np.concatenate([U, md(U)]), md(N); N = np.concatenate([N, nn / np.maximum(np.linalg.norm(nn, axis=1), 1e-9)[:, None]]); T = []
        for r in range(3):      # gira para o caso canônico
            pass
        c = (M >= 0); k = c.sum(1); T.append(I[k == 0]); t, m = I[k == 3], M[k == 3]; T += [np.stack(z, 1) for z in ((t[:, 0], m[:, 0], m[:, 2]), (t[:, 1], m[:, 1], m[:, 0]), (t[:, 2], m[:, 2], m[:, 1]), (m[:, 0], m[:, 1], m[:, 2]))]
        for r in range(3):
            g = (k == 1) & c[:, r]; t = np.roll(I[g], -r, 1); m = M[g, r]; T += [np.stack((t[:, 0], m, t[:, 2]), 1), np.stack((m, t[:, 1], t[:, 2]), 1)]
            g = (k == 2) & ~c[:, r]; t = np.roll(I[g], -r, 1); mm = np.roll(M[g], -r, 1); T += [np.stack((t[:, 2], mm[:, 2], mm[:, 1]), 1), np.stack((t[:, 0], t[:, 1], mm[:, 1]), 1), np.stack((t[:, 0], mm[:, 1], mm[:, 2]), 1)]
        I = np.concatenate(T)
    return P, N, U, I
def ficha(j, B, id):
    cx = {}; f = json.load(open(C + id + '.json')); R = f['rodas']
    for nd in j['nodes']:
        if 'mesh' not in nd: continue
        P = np.concatenate([acc(j, B, p['attributes']['POSITION']) for p in j['meshes'][nd['mesh']]['primitives']]) * nd.get('scale', [1, 1, 1]) + nd.get('translation', [0, 0, 0]); cx[nd['name']] = (P.min(0), P.max(0))
    a, b = R['roda_f_e'], R['roda_t_e']; pf, pt = cx['roda_f_e'], cx['roda_t_e']; w = f['entre_eixos']; porta = [cx[n] for n in cx if n.startswith('porta_') and n.endswith('_e')]
    return {'frente': (cx['capo_e'][0][2] - .005, cx['parachoque_f_e'][1][2]), 'tras': (-cx['tampa_e'][1][2] - .02, -cx['parachoque_t_e'][0][2]), 'pneu_f': (pf[1][2], pf[0][0], a['raio']), 'pneu_t': (-pt[0][2], pt[0][0], b['raio']), 'lado_z': (min(q[0][2] for q in porta) + max(q[1][2] for q in porta)) / 2, 'lado_l': min(.80, (pf[0][2] - pt[1][2]) * .37)}
def faz(id):
    j, B = le(C + id + '-l0.glb'); K = ficha(j, B, id); print(id, {k: np.round(v, 2).tolist() for k, v in K.items()}); buf = bytearray(); V, A = [], []
    def poe(a, tipo, alvo=None, mm=False):
        while len(buf) % 4: buf.append(0)
        V.append({'buffer': 0, 'byteOffset': len(buf), 'byteLength': a.nbytes, **({'target': alvo} if alvo else {})}); buf.extend(a.tobytes()); A.append({'bufferView': len(V) - 1, 'componentType': {'f': 5126, 'u': 5125}[a.dtype.kind], 'count': len(a), 'type': tipo, **({'min': a.min(0).tolist(), 'max': a.max(0).tolist()} if mm else {})}); return len(A) - 1
    info, tot, antes = {}, 0, 0; F0, F1 = K['frente']; T0, T1 = K['tras']
    for nd in j['nodes']:
        if 'mesh' not in nd: continue
        nome, me = nd['name'], j['meshes'][nd['mesh']]; esc, tr = np.array(nd.get('scale', [1, 1, 1])), np.array(nd.get('translation', [0, 0, 0])); assert 'rotation' not in nd and 'children' not in nd; fino = nome.startswith(FINO); Q = []
        def quer(c, alvo): z = c[:, 2]; g = (z > F0 - .02) | (-z > T0 - .02) | (nome.startswith(('porta', 'chassi', 'carroceria', 'teto_int')) & (np.abs(z - K['lado_z']) < K['lado_l'] * 1.25) & (c[:, 1] < 1.02) & (np.abs(c[:, 0]) > .5)); return g if (fino and not (nome.startswith(('chassi', 'cofre', 'teto_int')) and alvo < .06) and (alvo > .05 or nome.startswith('porta'))) or alvo > .1 else g & False
        for p in me['primitives']:
            at = p['attributes']; P = acc(j, B, at['POSITION']).astype(float) * esc + tr; N = acc(j, B, at['NORMAL']).astype(float) / esc; N /= np.maximum(np.linalg.norm(N, axis=1), 1e-9)[:, None]; U = acc(j, B, at['TEXCOORD_0']).astype(float); I = acc(j, B, p['indices']).reshape(-1, 3).astype(np.int64); antes += len(I)
            if not nome.startswith(FORA): P, N, U, I = reparte(P, N, U, I, quer)
            if nome.startswith('tampa') and j['materials'][p['material']]['name'] == 'pintura_fosca': P[:, 2] += .012; P[:, 1] -= .008      # a chapa de dentro da tampa furava a pintura com o carro inteiro
            if nome.startswith('cofre'):      # no 48x a parede do cofre já entrava no pneu com o carro inteiro: recolhe
                for ft, xi, R in (K['pneu_f'],): m = (np.abs(P[:, 0]) > xi - .015) & (np.hypot(P[:, 1] - R, P[:, 2] - (ft - R)) < R + .10); P[m, 0] = np.sign(P[m, 0]) * (xi - .015)
            tot += len(I); Q.append((p, P, N, U, I))
        usa = {}
        if not nome.startswith(FORA):
            for c in CASOS:
                R = [campo(K, c, nome, P, N) for _, P, N, _, _ in Q]; d = max(np.linalg.norm(r[0] - q[1], axis=1).max() for r, q in zip(R, Q))
                if d > .002: usa[c] = R; info.setdefault(c, {})[nome] = round(float(d), 3)
        for i, (p, P, N, U, I) in enumerate(Q):
            at = {'POSITION': poe(((P - tr) / esc).astype('f4'), 'VEC3', 34962, True), 'NORMAL': poe(N.astype('f4'), 'VEC3', 34962), 'TEXCOORD_0': poe(U.astype('f4'), 'VEC2', 34962)}
            if usa:
                uv = np.zeros((len(P), 2)); alv = []
                for c, R in usa.items():
                    q, fo = R[i]; k = int(c.startswith('lado')); uv[:, k] = np.maximum(uv[:, k], fo); J = np.zeros((len(P), 3, 3)); e = .003
                    for a in range(3): d = np.zeros(3); d[a] = e; J[:, :, a] = (campo(K, c, nome, P + d, N)[0] - campo(K, c, nome, P - d, N)[0]) / (2 * e)      # normal exata, tirada do próprio campo: sem emenda entre as metades
                    J += np.eye(3) * 1e-6; nn = np.stack([np.cross(J[:, :, 1], J[:, :, 2]), np.cross(J[:, :, 2], J[:, :, 0]), np.cross(J[:, :, 0], J[:, :, 1])], 2); n2 = np.einsum('nij,nj->ni', nn, N); n2 /= np.maximum(np.linalg.norm(n2, axis=1), 1e-9)[:, None]
                    alv.append({'POSITION': poe(((q - P) / esc).astype('f4'), 'VEC3', 34962, True), 'NORMAL': poe((n2 - N).astype('f4'), 'VEC3', 34962)})
                uv[:, 1] = uv[:, 1]; at['TEXCOORD_1'] = poe(uv.astype('f4'), 'VEC2', 34962); p['targets'] = alv      # U = ponta (frente ou trás), V = lado
            p['attributes'] = at; p['indices'] = poe(I.astype('u4').ravel(), 'SCALAR', 34963)
        if usa: me['weights'] = [0] * len(usa); me['extras'] = {**me.get('extras', {}), 'targetNames': list(usa)}
    for im in j.get('images', []):
        if 'bufferView' in im: v = j['bufferViews'][im['bufferView']]; d = np.frombuffer(B[v.get('byteOffset', 0):v.get('byteOffset', 0) + v['byteLength']], 'u1'); V.append({'buffer': 0, 'byteOffset': len(buf), 'byteLength': len(d)}); buf.extend(d.tobytes()); im['bufferView'] = len(V) - 1
    while len(buf) % 4: buf.append(0)
    j['bufferViews'], j['accessors'], j['buffers'] = V, A, [{'byteLength': len(buf)}]; t = json.dumps(j, separators=(',', ':')).encode(); t += b' ' * (-len(t) % 4); s = AQ + f'/{id}-batido.glb'
    open(s, 'wb').write(struct.pack('<III', 0x46546C67, 2, 28 + len(t) + len(buf)) + struct.pack('<II', len(t), 0x4E4F534A) + t + struct.pack('<II', len(buf), 0x4E4942) + bytes(buf)); json.dump(info, open(s.replace('.glb', '.json'), 'w'), indent=1); print('  triângulos', antes, '->', tot, '|', round(os.path.getsize(s) / 1e6, 1), 'MB |', {c: (len(v), max(v.values())) for c, v in info.items()})
if __name__ == '__main__': [faz(i) for i in (sys.argv[1:] or ['48x', 'chaveco', 'cidadao', 'grisalho'])]
