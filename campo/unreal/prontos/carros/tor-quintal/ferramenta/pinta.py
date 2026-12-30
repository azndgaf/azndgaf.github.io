# Atlas: abre a malha, desenha posicao e normal por pixel, calcula sombra, quina e tinta, e grava cor, normal e orm.
import numpy as np, sys, os, time, xatlas, pickle
from scipy import ndimage as nd; from PIL import Image
import pecas; from pecas import P; from sdf import *; from ruido import *; import tintas
from embreex import rtcore_scene as rs; from embreex.mesh_construction import TriangleMesh
SAI = '/tmp/tq/sai'; os.makedirs(SAI, exist_ok=True)
def srgb(c): c = np.clip(c, 0, 1); return np.where(c < .0031308, c * 12.92, 1.055 * c ** (1 / 2.4) - .055)
def mundo():
    W = {}
    for q in P: B = W[q['pai']] if q['pai'] else np.eye(4); W[q['nome']] = B @ (q['inst'][0] if q['inst'] else q['M']); q['W'] = W[q['nome']]; q['B'] = B
def abre(L, R, pad=4):
    a = xatlas.Atlas()
    for q in L: e = q.get('escala', 1.); a.add_mesh((q['V'] * e).astype('f4'), q['F'].astype('u4'), q['N'].astype('f4'))
    c = xatlas.ChartOptions(); c.normal_deviation_weight = 1.2; c.max_cost = 6.; c.normal_seam_weight = 1.; k = xatlas.PackOptions(); k.resolution = R; k.padding = pad; k.bilinear = True; k.rotate_charts = True; k.create_image = False; lo, hi = 200., 40000.
    a.generate(c, k)
    # acha a maior densidade que cabe numa folha so
    for _ in range(9):
        m = (lo * hi) ** .5; k.texels_per_unit = m; k.resolution = 0; b = a; b.generate(c, k)
        if max(b.width, b.height) <= R: lo = m
        else: hi = m
        if hi / lo < 1.02: break
    k.texels_per_unit = lo; a.generate(c, k); w = max(a.width, a.height); print(f'atlas {a.width}x{a.height} de {R}, {lo:.0f} px/m, {a.chart_count} ilhas', flush=True)
    for i, q in enumerate(L):
        vm, f, uv = a[i]; uv = uv * np.array([a.width, a.height]) / R; q['Vu'], q['Nu'], q['Fu'], q['UV'] = q['V'][vm], q['N'][vm], f.astype('i4'), uv.astype('f4'); 
        if 'faixa' in q: q['fxu'] = q['faixa'][vm]
        t = q['Fu']; a_, b_, c_ = q['UV'][t[:, 0]], q['UV'][t[:, 1]], q['UV'][t[:, 2]]; s = ((b_ - a_)[:, 0] * (c_ - a_)[:, 1] - (b_ - a_)[:, 1] * (c_ - a_)[:, 0]); A3 = q['Vu'][t]; g = (np.cross(A3[:, 1] - A3[:, 0], A3[:, 2] - A3[:, 0]) * q['Nu'][t].sum(1)).sum(1); q['espelha'] = float(np.sign((np.sign(s) * np.sign(g)).sum()) or 1)
    return lo
def cena(tira=()):
    V = []; F = []; k = 0
    for q in P:
        if q['atlas'] in ('vidro', 'vidros', 'radio_tela', 'radio_vidro') or q['nome'] in tira: continue
        for M in ([q['B'] @ M for M in q['inst']] if q['inst'] else [q['W']]): V.append(q['V'] @ M[:3, :3].T + M[:3, 3]); F.append(q['F'] + k); k += len(q['V'])
    s = rs.EmbreeScene(); V = np.concatenate(V).astype('f4'); TriangleMesh(s, V, np.concatenate(F).astype('i4')); return s
def sombra(s, p, n, nr=20, alc=.22, sem=0):
    r = np.random.default_rng(sem); o = np.zeros(len(p), 'f4'); 
    for i in range(0, len(p), 400000):
        q, m = p[i:i + 400000], n[i:i + 400000]; ac = np.zeros(len(q), 'f4')
        for _ in range(nr): d = r.standard_normal(q.shape).astype('f4'); d /= np.linalg.norm(d, axis=1, keepdims=True); d = m + d * .999; d /= np.linalg.norm(d, axis=1, keepdims=True); h = s.run((q + m * .0009).astype('f4'), d.astype('f4'), dists=np.full(len(q), alc, 'f4'), query='DISTANCE'); ac += np.where(h < alc, (np.minimum(h, alc) / alc) ** .7, 1.)
        o[i:i + 400000] = ac / nr
    return o
def faz(nome, R=4096, q_=90, nr=20):
    t0 = time.time(); L = [q for q in P if q['atlas'] == nome]; ppm = abre(L, R); pos, nor, tan, bit = [np.zeros((R, R, 3), 'f4') for _ in range(4)]; idt = np.full((R, R), -1, 'i4'); esp = np.ones(len(L), 'f4')
    for i, q in enumerate(L): risca(q['UV'], q['Fu'], q['Vu'].astype('f4'), q['Nu'].astype('f4'), R, pos, nor, tan, bit, idt, i); esp[i] = q.get('escala', 1.)
    m = idt >= 0; print(f'  ocupa {m.mean():.2f}  {time.time() - t0:.0f}s', flush=True); nor[m] /= np.linalg.norm(nor[m], axis=1, keepdims=True) + 1e-9; s = cena()
    cor = np.full((R, R, 3), .05, 'f4'); alt = np.zeros((R, R), 'f4'); rug = np.full((R, R), .6, 'f4'); met = np.zeros((R, R), 'f4'); ocl = np.ones((R, R), 'f4'); Nv = nor.copy(); luz = np.zeros((R, R, 3), 'f4'); yy, xx = np.mgrid[:R, :R].astype('i4'); fat = nd.find_objects(idt + 1); tem = False
    for i, q in enumerate(L):
        if fat[i] is None: continue
        sl = fat[i]; mk = idt[sl] == i; p = pos[sl][mk]; n = nor[sl][mk]; f = q.get('sdf'); e = q.get('quina', .0028 if nome.startswith(('painel', 'banco')) else .0011)
        if f is not None and len(p):
            g = np.concatenate([grad(f, p[k:k + 600000], .00035) for k in range(0, len(p), 600000)]); l = np.linalg.norm(g, axis=1, keepdims=True); g = g / (l + 1e-9); bom = ((g * n).sum(1) > .45) & (l[:, 0] > .2); nt = np.where(bom[:, None], g, n); d0 = f(p); conv = np.clip((f(p - nt * e) - d0 + e * np.clip(l[:, 0], .3, 1.4)) / e, 0, 1); conc = np.clip((e * np.clip(l[:, 0], .3, 1.4) - f(p + nt * e) + d0) / e, 0, 1)
        else: nt = n; conv = conc = np.zeros(len(p), 'f4')
        W = q['W'].astype('f4'); pw = p @ W[:3, :3].T + W[:3, 3]; nw = nt @ W[:3, :3].T; sub = (yy[sl][mk] + xx[sl][mk]) % 2 == 0 if nome != 'miudo' else np.ones(len(p), bool); ao = np.ones(len(p), 'f4'); ao[sub] = sombra(s, pw[sub], (n @ W[:3, :3].T)[sub], nr)
        a2 = np.zeros(mk.shape, 'f4'); w2 = np.zeros(mk.shape, 'f4'); a2[mk] = ao * sub; w2[mk] = sub; ao = (nd.gaussian_filter(a2, 1.3) / (nd.gaussian_filter(w2, 1.3) + 1e-6))[mk]
        fx = None
        if 'fxu' in q: P2 = np.c_[q['fxu'], np.zeros(len(q['fxu']))].astype('f4'); b2 = [np.zeros((R, R, 3), 'f4') for _ in range(4)]; i2 = np.full((R, R), -1, 'i4'); risca(q['UV'], q['Fu'], P2, P2, R, *b2, i2, 0); fx = b2[0][sl][mk][:, :2]
        if nome == 'vidros': import tintas_fora as tf; c, h_, r = tf.vidro(q, dict(p=p, w=pw, nw=nw, ao=ao)); X_ = cor[sl]; X_[mk] = c; X_ = rug[sl]; X_[mk] = r; X_ = met[sl]; X_[mk] = h_; continue
        c, h, r, me = tintas.pele(q, dict(p=p, n=nt, w=pw, nw=nw, ao=ao, conv=conv, conc=conc, faixa=fx)); c = c.astype('f4'); lz = np.zeros((len(p), 3), 'f4')
        for d in q.get('decal', []): c, h, r, me, lz = tintas.carimba(d, p, nt, c, h, r, me, lz)
        X_ = cor[sl]; X_[mk] = c; X_ = alt[sl]; X_[mk] = h; X_ = rug[sl]; X_[mk] = r; X_ = met[sl]; X_[mk] = me; X_ = ocl[sl]; X_[mk] = ao; X_ = Nv[sl]; X_[mk] = nt; X_ = luz[sl]; X_[mk] = lz; tem |= bool(lz.max() > 0)
    print(f'  pintou {time.time() - t0:.0f}s', flush=True)
    if nome == 'vidros':
        i1, i2 = nd.distance_transform_edt(~m, return_distances=False, return_indices=True); U = lambda a: a[i1, i2]; Image.fromarray((np.clip(np.concatenate([srgb(U(cor)), U(met)[..., None]], -1), 0, 1)[::-1] * 255 + .5).astype('u1')).save(f'{SAI}/vidros_cor.png'); Image.fromarray((np.stack([U(ocl), U(rug), 0 * rug], -1)[::-1] * 255).astype('u1')).save(f'{SAI}/vidros_orm.jpg', quality=88); pickle.dump([{k: q[k] for k in ('nome', 'Vu', 'Nu', 'Fu', 'UV')} for q in L], open(f'{SAI}/{nome}.pkl', 'wb')); print(f'{nome}: {time.time() - t0:.0f}s, {ppm:.0f} px/m', flush=True); return
    # normal no espaco da tangente: forma exata mais o relevo fino
    T = tan / (np.linalg.norm(tan, axis=-1, keepdims=True) + 1e-12); T = T - nor * (T * nor).sum(-1, keepdims=True); T /= np.linalg.norm(T, axis=-1, keepdims=True) + 1e-12; B = np.cross(nor, T); B *= np.sign((B * bit).sum(-1, keepdims=True) + 1e-20)
    mm = np.linalg.norm(tan, axis=-1) * 1000 + 1e-6; mv = np.linalg.norm(bit, axis=-1) * 1000 + 1e-6; dx = np.zeros_like(alt); dy = np.zeros_like(alt)
    ok = (idt[:, 2:] == idt[:, 1:-1]) & (idt[:, :-2] == idt[:, 1:-1]); dx[:, 1:-1] = np.where(ok, (alt[:, 2:] - alt[:, :-2]) * .5, 0) / mm[:, 1:-1]; ok = (idt[2:] == idt[1:-1]) & (idt[:-2] == idt[1:-1]); dy[1:-1] = np.where(ok, (alt[2:] - alt[:-2]) * .5, 0) / mv[1:-1]
    N = np.stack([(Nv * T).sum(-1) - np.clip(dx, -2, 2), (Nv * B).sum(-1) - np.clip(dy, -2, 2), np.maximum((Nv * nor).sum(-1), .15)], -1); N /= np.linalg.norm(N, axis=-1, keepdims=True); N[~m] = (0, 0, 1)
    i1, i2 = nd.distance_transform_edt(~m, return_distances=False, return_indices=True); U = lambda a: a[i1, i2]
    G = lambda a, n, q: Image.fromarray((np.clip(a, 0, 1)[::-1] * 255 + .5).astype('u1')).save(f'{SAI}/{nome}_{n}.jpg', quality=q, subsampling=0)
    G(srgb(U(cor)), 'cor', q_); G(U(N) * .5 + .5, 'normal', q_); G(np.stack([U(ocl) ** 1.1, U(rug), U(met)], -1), 'orm', q_ - 6)
    if tem: G(srgb(U(luz)), 'brilho', 88)
    pickle.dump([{k: q[k] for k in ('nome', 'Vu', 'Nu', 'Fu', 'UV')} for q in L], open(f'{SAI}/{nome}.pkl', 'wb')); print(f'{nome}: {time.time() - t0:.0f}s, {ppm:.0f} px/m', flush=True)
if __name__ == '__main__':
    __import__(sys.argv[1]).faz(); mundo()
    for a in sys.argv[2].split(','): n, r = a.split(':'); faz(n, int(r))
