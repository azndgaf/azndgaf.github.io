# A lataria: as mesmas malhas e nomes do carro antigo (as batidas encaixam nelas), agora com pele. Farol, emblema e vidros novos por cima.
from pecas import *; from painel import X, EMB, oct2; import fast_simplification as fs
from miolo import dec; import arte
LV = np.load('/tmp/tq/lata.npz'); NOVO = {'preto_liso': 'preto_brilho', 'cromado': 'cromo', 'preto': 'preto_fosco'}
SAEM = {'porta': ('painel', 'tecido2', 'forro', 'preto', 'preto_liso', 'cromado'), 'farol': ('refletor', 'bulbo', 'cromado', 'ambar', 'farol_fundo'), 'malas': (), 'cofre': ('plastico', 'reservatorio')}
def pega(n, mats):
    V, F, M, m, N, U = [LV[n + '|' + k] for k in 'VFMmNU']; f = F[np.isin(m[M], mats)]; u, i = np.unique(f, return_inverse=True); return V[u], i.reshape(-1, 3).astype('i4'), N[u], U[u]
def mais_leve(V, F, N, alvo):
    u, i = np.unique(np.round(V, 5), axis=0, return_inverse=True); f = i.reshape(-1)[F]; f = f[(f[:, 0] != f[:, 1]) & (f[:, 1] != f[:, 2]) & (f[:, 0] != f[:, 2])]; v, f = fs.simplify(u.astype('f4'), f.astype('i4'), target_count=alvo, agg=5); from resto import lisa; return lisa(v, f, 45)
NOS = ['capo', 'carroceria', 'paralama', 'parachoque_f', 'parachoque_t', 'porta_f', 'porta_t', 'tampa', 'teto', 'retrovisor', 'grade', 'lanterna', 'farol', 'churrasqueira']; SO = ['limpador', 'placa_f', 'placa_t', 'escapamento', 'emblema_t', 'cofre', 'parabrisa', 'vidro_l0', 'vidro_l1', 'vidro_l2', 'vidro_l3', 'vidro_t']
def faz():
    for n in sorted({k.split('|')[0] for k in LV.files}):
        base = n[:-2] if n[-2:] in ('_e', '_d') else n
        if base not in NOS + SO: continue
        tira = [v for k, v in SAEM.items() if base.startswith(k)]; tira = tira[0] if tira else ()
        for mt in sorted(set(LV[n + '|m'])):
            if mt in tira: continue
            V, F, N, U = pega(n, [mt])
            if not len(F): continue
            if base == 'emblema_t':
                if mt == 'preto_liso': continue
                V, F, N = mais_leve(V, F, N, 1500); U = None
            if mt == 'borracha' and base == 'carroceria': V, F, N = mais_leve(V, F, N, 1500)
            vd = mt in ('vidro', 'lente', 'lanterna', 'lente_re') or (mt == 'ambar' and base != 'farol'); s = 'd' if n.endswith('_d') else 'e'; at = 'vidros' if vd else 'lata_' + s
            if base in ('limpador', 'placa_f', 'placa_t', 'escapamento', 'emblema_t', 'cofre'): at = 'lata_d'
            q = reg(f'{n}__{mt}', (V, F, N), {'vidro': 'vidro_tex', 'pintura': 'lata', 'pintura_fosca': 'lata', 'serigrafia': 'preto_brilho', 'plastico': 'plastico_fora', 'refletor': 'refletor', 'bulbo': 'vidro_bulbo', 'espelho': 'espelho', 'escape': 'escape', 'placa': 'placa', 'borracha': 'borracha_porta'}.get(mt, NOVO.get(mt, mt)), at, no=n, dupla=vd, papel_=base, escala=dict(placa_f=1.6, placa_t=1.6, emblema_t=1.5, escapamento=.5, cofre=.5, retrovisor_e=1., retrovisor_d=1.).get(n, .45 if mt in ('borracha', 'serigrafia', 'preto') else .8 if mt == 'plastico' else 1.))
            if mt == 'placa' and U is not None: q['faixa'] = np.c_[U[:, 0], U[:, 1]]
    # emblema da frente e de tras, o octogono com os dois riscos
    for n, c, z, g in (('emblema_f', (0, -2.0095, .646), (0, -1, .10), .040), ('emblema_tampa', (0, 1.7485, .902), (0, 1, .10), .027)):
        M = quadro(c, z); peca(n, lambda p, g=g: OU(EMB(p, g, .0030), rmax(oct2(p[..., 0], p[..., 1], g * .97, g * .97, g * .568, .001), np.abs(p[..., 2] + .0022) - .0016, .0008)), (-g - .003, -g - .003, -.006), (g + .003, g + .003, .007), .0007, 3000, 'emblema', 'lata_d', M=M, no='emblema_f' if n == 'emblema_f' else 'emblema_t', escala=2.)
    for s in (1, -1): reg(f'porta_f_{chr(101 if s > 0 else 100)}_chave', poe(torno([(0, .0006), (.0088, .0008), (.0100, .0022), (.0122, .0022), (.0132, .0), (.0132, -.006)], 28), quadro((0, 0, 0), (s, 0, .02))[:3, :3], (s * .8245, .135, .800)), 'cilindro', 'lata_e' if s > 0 else 'lata_d', no=f'porta_f_{chr(101 if s > 0 else 100)}', escala=2.5)
    # farois: caneco fundo, faceta, lampada de vidro e aro
    FA = [(.396, -1.902, .650, .032, .030, 'seta'), (.521, -1.866, .655, .060, .070, 'alto'), (.712, -1.741, .670, .048, .055, 'baixo')]; EX = np.diag([-1., 1, 1, 1])
    for x, y, z, R, H, t in FA:
        M = quadro((x, y, z), (.05 if t != 'baixo' else .16, -1, .0)); f = lambda p, R=R, H=H, t=t: caneco(p, R, H, t); peca('farol_caneco_' + t, f, (-R - .016, -R - .016, -H - .014), (R + .016, R + .016, .012), .0011, 6000 if t == 'alto' else 4200 if t == 'baixo' else 2400, 'refletor', 'lata_e', inst=[M, EX @ M], no='farol', espd=1, escala=1.3)
        reg('farol_aro_' + t, torno([(R + .001, .002), (R + .003, .0050), (R + .008, .0055), (R + .0105, .0030), (R + .0105, -.004)], 44), 'cromo', 'lata_e', inst=[M, EX @ M], no='farol'); r = .0085 if t != 'seta' else .0095
        reg('farol_lampada_' + t, torno([(r, -H + .004), (r, -H * .42), (r * .8, -H * .30), (r * .35, -H * .235), (1e-7, -H * .22)], 20), 'vidro_bulbo' if t != 'seta' else 'ambar_solido', 'lata_e', inst=[M, EX @ M], no='farol')
    reg('farol_mascara', mascara(FA), 'mascara', 'lata_e', inst=[I4, EX], no='farol')
def mascara(FA):
    """fundo escuro: a propria lente, 3 cm para dentro, com furo redondo encostado no aro de cada caneco"""
    V, F, N, _ = pega('farol_e', ['lente']); V, F, N = mais_leve(V, F, N, 130); u, i = np.unique(np.round(V, 5), axis=0, return_inverse=True); i = i.reshape(-1); F = i[F]; n = np.zeros_like(u); [np.add.at(n, i, N)]; n /= np.linalg.norm(n, axis=1, keepdims=True); V = (u - n * .030).astype('f8')
    for _ in range(2):
        e = {}; L = list(V); G = []
        def m(a, b):
            k = (min(a, b), max(a, b))
            if k not in e: e[k] = len(L); L.append((V[a] + V[b]) / 2)
            return e[k]
        for a, b, c in F: ab, bc_, ca = m(a, b), m(b, c), m(c, a); G += [(a, ab, ca), (ab, b, bc_), (ca, bc_, c), (ab, bc_, ca)]
        V, F = np.array(L), np.array(G)
    preso = np.zeros(len(V), bool)
    for x, y, z, R, H, t in FA:
        d = V[:, [0, 2]] - (x, z); r = np.linalg.norm(d, axis=1); den = r < R + .0065; F = F[~den[F].all(1)]; V[den] = np.c_[x + d[den, 0] / (r[den] + 1e-9) * (R + .0065), y - .0005 + (.16 if t == 'baixo' else .05) * d[den, 0] / (r[den] + 1e-9) * R, z + d[den, 1] / (r[den] + 1e-9) * (R + .0065)]; preso |= den
    from collections import Counter; E = np.sort(np.concatenate([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]]), 1); eu, ct = np.unique(E, axis=0, return_counts=True); preso[eu[ct == 1].ravel()] = True
    for _ in range(60): s = np.zeros_like(V); k_ = np.zeros(len(V)); np.add.at(s, eu[:, 0], V[eu[:, 1]]); np.add.at(s, eu[:, 1], V[eu[:, 0]]); np.add.at(k_, eu.ravel(), 1); m_ = ~preso & (k_ > 0); V[m_, 1] = s[m_, 1] / k_[m_]
    a, b, c = V[F[:, 0]], V[F[:, 1]], V[F[:, 2]]; F = F[np.linalg.norm(np.cross(b - a, c - a), axis=1) > 1e-8]; from resto import lisa; k = np.unique(F); mp = np.zeros(len(V), int); mp[k] = np.arange(len(k)); return lisa(V[k], mp[F], 60)
def caneco(p, R, H, t):
    x, y, z = X(p); r = L_(x, y); a = np.arctan2(y, x); d = z + H * (1 - (r / R) ** 2); par = d / np.sqrt(1 + (2 * H * r / R ** 2) ** 2); fac = .0009 * np.abs(np.sin(a * (9 if t == 'alto' else 7 if t == 'baixo' else 12))) * sg(.1, .3, r / R) - .0007 * np.abs(np.sin(r / R * 14)) * (t == 'seta'); s = np.abs(par + fac) - .0016; s = E_(s, r - R - .002, z - .002); return np.maximum(s, .0065 - r)
if __name__ == '__main__': faz(); print(sum(len(q['F']) * len(q['inst'] or [1]) for q in P)); from collections import Counter; c = Counter(); [c.update({q['mat']: len(q['F']) * len(q['inst'] or [1])}) for q in P]; print(c)
