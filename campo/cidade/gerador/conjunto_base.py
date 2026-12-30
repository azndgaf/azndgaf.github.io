"""Caixa de ferramentas do conjunto: materiais, malha, moldura com parede, vão e janela, e a gravação em glTF."""
import sys, os, json, math, collections, numpy as np
Y = np.float32([0, 1, 0]); g3 = lambda x, y, h: np.float32([x, h, -y]); v3 = lambda p: np.float32([p[0], 0, -p[1]])
OB, FR, MT, CM = '../../../exporta/obra/T_', '../../palmeiral-frente/T_pf_', '../../../exporta/materiais/T_', '../conjunto-comum/T_conj_'
# nome: textura, metros que ela cobre, cor, rugosidade, resto
MAT = dict(asfalto=(MT+'asfalto_velho', 4, (.9, .9, .92), 1), asfalto_dentro=(MT+'asfalto_velho', 4, (1.5, 1.45, 1.38), 1), calcada=(MT+'cimento_gasto', 3.6, (1, .98, .94), 1), cimento=(FR+'cimento', 2.4, (1, 1, 1), 1), concreto=(MT+'concreto', 2.4, (1, 1, 1), 1), guia=(MT+'granito', 1.8, (.9, .9, .88), 1), reboco=(OB+'reboco', 3, (1, 1, 1), 1), chapisco=(MT+'reboco', 3, (.62, .6, .56), 1), bloco=(CM+'bloco', 2.4, (1, 1, 1), 1), telha=(CM+'telha', 2.2, (1, 1, 1), 1), zinco=(FR+'zinco', 2, (1, 1, 1), 1), grama=(CM+'grama', 3, (1, 1, 1), 1), mato=(CM+'mata', 3, (1, 1, 1), 1), terra=(CM+'terra', 3, (1, 1, 1), 1), brita=(CM+'brita', 1.6, (1, 1, 1), 1), azulejo=(OB+'pastilha', .8, (1, 1, 1), 1), enrolar=(OB+'porta_enrolar', 2, (1, 1, 1), 1), ferro=(OB+'metal', .9, (1, 1, 1), 1), casca=(OB+'casca', 1.2, (1, 1, 1), 1), placa=(CM+'placas', 1, (1, 1, 1), .5, 'so_cor'), folha=('../../../exporta/obra/T_atlas2.png', 1, (1, 1, 1), .8, 'folha'), vidro=(None, 1, (.022, .026, .030, .46), .06), pintura_branca=(None, 1, (.62, .62, .6), .65), pintura_amarela=(None, 1, (.62, .40, .05), .65), sala_parede=(OB+'reboco', 3, (1, 1, 1), 1), sala_piso=(OB+'cimento', 2.6, (1, 1, 1), 1), luz_fria=(None, 1, (1, 1, 1), .8, (.80, .92, 1.)), luz_quente=(None, 1, (1, 1, 1), .8, (1., .74, .42)), cortina=(None, 1, (1, 1, 1), .95, 'dois'), colisao=(None, 1, (.5, .5, .5), 1))
sorte = lambda *a: math.modf(abs(math.sin(sum(v*(i*71.7+12.9) for i, v in enumerate(a))))*43758.5)[0]
class Malha:
    def __init__(s): s.d = collections.defaultdict(lambda: [[], [], [], [], [], 0])
    def tri(s, k, P, N, UV, C, I): d = s.d[k]; d[0].append(np.float32(P)); d[1].append(np.float32(N)); d[2].append(np.float32(UV)); d[3].append(np.float32(C)); d[4].append(np.asarray(I).ravel()+d[5]); d[5] += len(P)
    def q(s, k, pts, n, uv=None, c=(1, 1, 1), giro=False):
        p = np.asarray(pts, np.float32); n = np.asarray(n, np.float32); n = n/max(1e-9, np.linalg.norm(n)); ix = [0, 1, 2, 0, 2, 3]
        if np.dot(np.cross(p[1]-p[0], p[2]-p[0])+np.cross(p[2]-p[0], p[3]-p[0]), n) < 0: ix = [0, 2, 1, 0, 3, 2]
        if uv is None: a = np.cross(Y, n) if abs(n[1]) < .9 else np.float32([1, 0, 0]); a = a/np.linalg.norm(a); b = np.cross(n, a); uv = np.stack([p@a, -(p@b)], 1)/MAT[k][1]
        s.tri(k, p, np.tile(n, (4, 1)), uv, np.tile(np.float32(c), (4, 1)), ix)
class F:          # moldura local: u para a direita de quem sai, y para cima, w para a frente
    def __init__(s, m, o, n): s.m = m; s.o = np.float32(o); s.n = np.float32(n)/np.linalg.norm(n); s.t = np.cross(Y, s.n)
    def p(s, u, y, w): return s.o+s.t*u+Y*y+s.n*w
    def sub(s, u, y, w, n='n'): return F(s.m, s.p(u, y, w), dict(n=s.n, t=s.t, a=-s.n, e=-s.t)[n])
    def q(s, k, pts, n, uv=None, c=(1, 1, 1)): s.m.q(k, [s.p(*a) for a in pts], s.t*n[0]+Y*n[1]+s.n*n[2], uv, c)
    def caixa(s, k, u0, u1, y0, y1, w0, w1, c=(1, 1, 1), f='fbtsed'):
        for a in f: pts, n = {'f': ([(u0, y0, w1), (u1, y0, w1), (u1, y1, w1), (u0, y1, w1)], (0, 0, 1)), 'b': ([(u1, y0, w0), (u0, y0, w0), (u0, y1, w0), (u1, y1, w0)], (0, 0, -1)), 't': ([(u0, y1, w1), (u1, y1, w1), (u1, y1, w0), (u0, y1, w0)], (0, 1, 0)), 's': ([(u0, y0, w0), (u1, y0, w0), (u1, y0, w1), (u0, y0, w1)], (0, -1, 0)), 'e': ([(u0, y0, w0), (u0, y0, w1), (u0, y1, w1), (u0, y1, w0)], (-1, 0, 0)), 'd': ([(u1, y0, w1), (u1, y0, w0), (u1, y1, w0), (u1, y1, w1)], (1, 0, 0))}[a]; s.q(k, pts, n, c=c)
    def parede(s, k, u0, u1, y0, y1, w, vaos=(), c=(1, 1, 1), fundo=.15, pe=None):
        """parede com vãos (u0,u1,y0,y1) e a espessura de cada vão; pe=(altura, material, cor) faz a barra de baixo"""
        us = sorted({u0, u1, *[a for v in vaos for a in v[:2]]}); ys = sorted({y0, y1, *[a for v in vaos for a in v[2:4]], *([y0+pe[0]] if pe else [])})
        for a, b in zip(us, us[1:]):
            for d, e in zip(ys, ys[1:]):
                if any(v[0] <= a and b <= v[1] and v[2] <= d and e <= v[3] for v in vaos): continue
                kk, cc = (pe[1], pe[2]) if pe and e <= y0+pe[0]+1e-6 else (k, c); s.q(kk, [(a, d, w), (b, d, w), (b, e, w), (a, e, w)], (0, 0, 1), c=cc)
        for v in vaos:
            a, b, d, e = v[:4]; i = w-fundo; s.q(k, [(a, d, w), (a, d, i), (a, e, i), (a, e, w)], (1, 0, 0), c=c); s.q(k, [(b, d, w), (b, d, i), (b, e, i), (b, e, w)], (-1, 0, 0), c=c); s.q(k, [(a, e, w), (b, e, w), (b, e, i), (a, e, i)], (0, -1, 0), c=c); d > y0+.01 and s.q('concreto', [(a, d, w), (b, d, w), (b, d, i), (a, d, i)], (0, 1, 0), c=c)
    def janela(s, a, b, d, e, w, cor=(.55, .55, .55), folhas=2, h=0., fund=2.6, grade=None, luz=None, chao=None, teto=None):
        i = w-.09; t = .035
        for u in np.linspace(a+t/2, b-t/2, folhas+1): s.caixa('ferro', u-t/2, u+t/2, d, e, i-.03, i+.02, cor, 'fbed')
        for y in (d+t/2, e-t/2): s.caixa('ferro', a, b, y-t/2, y+t/2, i-.03, i+.02, cor, 'fbts')
        s.q('vidro', [(a, d, i), (b, d, i), (b, e, i), (a, e, i)], (0, 0, 1)); s.sala(a, b, d if chao is None else chao, e if teto is None else teto, w-.16, h, fund, luz)
        if grade is not None:
            for u in np.arange(a+.06, b, .115): s.caixa('ferro', u-.006, u+.006, d-.02, e+.02, w+.02, w+.034, grade, 'fed')
            for y in (d+.1, (d+e)/2, e-.1): s.caixa('ferro', a-.03, b+.03, y-.012, y+.012, w+.016, w+.026, grade, 'fts')
    def sala(s, a, b, d, e, w, h, D=2.6, luz=None):
        """um cômodo de verdade atrás do vidro: piso, teto, três paredes, cortina, luz"""
        a -= .5; b += .5; c = np.array([(.42, .38, .31), (.33, .36, .33), (.46, .44, .40), (.40, .33, .28)][int(h*97) % 4]); f = 'sala_parede'; d0 = d-.02; s.q(f, [(a, d0, w-D), (b, d0, w-D), (b, e+.1, w-D), (a, e+.1, w-D)], (0, 0, 1), c=c)
        s.q(f, [(a, d0, w), (a, d0, w-D), (a, e+.1, w-D), (a, e+.1, w)], (1, 0, 0), c=c*.9); s.q(f, [(b, d0, w), (b, d0, w-D), (b, e+.1, w-D), (b, e+.1, w)], (-1, 0, 0), c=c*.9); s.q(f, [(a, e+.1, w), (b, e+.1, w), (b, e+.1, w-D), (a, e+.1, w-D)], (0, -1, 0), c=c*1.15); s.q('sala_piso', [(a, d0, w), (b, d0, w), (b, d0, w-D), (a, d0, w-D)], (0, 1, 0), c=c*.7)
        if luz or (luz is None and h*7.3 % 1 < .4): m = (a+b)/2; s.caixa('luz_fria' if h*13 % 1 < .55 else 'luz_quente', m-.22, m+.22, e+.04, e+.08, w-D*.55-.06, w-D*.55+.06, f='sfbed')
        if luz is None and h*3.1 % 1 < .8:          # cortina com prega
            A, B = a+.45, b-.45; cc = np.array([(.36, .33, .27), (.30, .16, .12), (.18, .24, .28), (.42, .40, .36), (.20, .26, .18)][int(h*53) % 5]); tot = (B-A)*(.35+.5*(h*17 % 1)); r = max(4, int(tot/.09)); u = np.linspace(A, A+tot, r+1); z = w-.06-.02*np.cos(np.arange(r+1)*math.pi)
            for j in range(r): s.q('cortina', [(u[j], d+.02, z[j]), (u[j+1], d+.02, z[j+1]), (u[j+1], e+.04, z[j+1]), (u[j], e+.04, z[j])], (-(z[j+1]-z[j])/(u[j+1]-u[j]), 0, 1), c=cc*(.82+.18*(j % 2)))
OBJ = collections.defaultdict(lambda: collections.defaultdict(dict)); CX = collections.defaultdict(list); LUZ = collections.defaultdict(list); PEC = collections.defaultdict(list)
def novo(bl, arq, nome): return OBJ[bl][arq].setdefault(nome, Malha())
def caixa_col(bl, nome, f, u0, u1, y0, y1, w0, w1): m = novo(bl, 'colisao', 'UCX_'+nome); F(m, f.o, f.n).caixa('colisao', u0, u1, y0, y1, w0, w1)
# =============================================================== grava
def fim(S, nome, objs):
    bufs, views, acc, mats, mi, nodes, meshes, imgs, tx, o = [], [], [], [], {}, [], [], [], [], [0]; mid = {}
    def tex(u):
        if u not in imgs: imgs.append(u); tx.append({'source': len(imgs)-1, 'sampler': 0})
        return {'index': imgs.index(u)}
    def mat(k):
        f, esc, c, r, *x = MAT[k]; x = x[0] if x else None; m = {'name': 'M_conj_'+k, 'pbrMetallicRoughness': {'baseColorFactor': [min(1, a) for a in c[:3]]+[c[3] if len(c) > 3 else 1], 'metallicFactor': .6 if k == 'ferro_nu' else 0., 'roughnessFactor': r}}; p = m['pbrMetallicRoughness']
        if f and x == 'folha': p['baseColorTexture'] = tex(f); m.update(alphaMode='MASK', alphaCutoff=.4, doubleSided=True)
        elif f and x == 'lasca': p['baseColorTexture'] = tex(f+'.png'); m['normalTexture'] = tex(f+'_normal.jpg'); m.update(alphaMode='MASK', alphaCutoff=.5)
        elif f:
            p['baseColorTexture'] = tex(f+'_cor.jpg')
            if x != 'so_cor' and k != 'ferro': p['metallicRoughnessTexture'] = tex(f+'_orm.jpg'); m['normalTexture'] = tex(f+'_normal.jpg')
        if len(c) > 3: m['alphaMode'] = 'BLEND'
        if x == 'dois': m['doubleSided'] = True
        if isinstance(x, tuple): m['emissiveFactor'] = list(x)
        return m
    def poe(a, t, ct, alvo, mm=False, norm=False):
        b = a.tobytes(); b += b'\0'*(-len(b) % 4); views.append({'buffer': 0, 'byteOffset': o[0], 'byteLength': len(b), 'target': alvo}); o[0] += len(b); bufs.append(b); q = {'bufferView': len(views)-1, 'componentType': ct, 'count': a.size if t == 'SCALAR' else len(a), 'type': t}
        if mm: q['min'] = a.min(0).tolist(); q['max'] = a.max(0).tolist()
        if norm: q['normalized'] = True
        acc.append(q); return len(acc)-1
    nt = 0
    for n, m in objs:
        if isinstance(m, tuple):          # cópia de uma malha já gravada: (chave, Malha, posição, giro, escala)
            ch, mal, pos, gi, es = m
            if ch not in mid: mid[ch] = None
            nodes.append({'name': n, 'mesh': ch, 'translation': [float(a) for a in pos], 'rotation': [0, math.sin(gi/2), 0, math.cos(gi/2)], 'scale': [float(es)]*3}); mid[ch] = mal; nt += sum(sum(len(i) for i in d[4])//3 for d in mal.d.values()); continue
        if not m.d: continue
        T = np.concatenate([np.concatenate(d[0]) for d in m.d.values()]); c = np.float32([(T[:, 0].min()+T[:, 0].max())/2, T[:, 1].min(), (T[:, 2].min()+T[:, 2].max())/2]); nodes.append({'name': n, 'mesh': len(meshes), 'translation': [float(a) for a in c]}); meshes.append((n, m, c)); nt += sum(sum(len(i) for i in d[4])//3 for d in m.d.values())
    for ch, mal in mid.items():
        for q in nodes:
            if q['mesh'] == ch and isinstance(ch, str): q['mesh'] = len(meshes)
        meshes.append((ch, mal, np.zeros(3, np.float32)))
    out = []
    for n, m, c in meshes:
        pr = []
        for k, d in m.d.items():
            if k not in mi: mi[k] = len(mats); mats.append(mat(k))
            Pp, Nn, U, C, I = (np.concatenate(a) for a in d[:5]); esc = max(1, max(MAT[k][2][:3])); C = np.clip(C*(np.array(MAT[k][2][:3]) if esc > 1 else 1), 0, None); C = C/max(1, C.max()) if C.max() > 1.001 and k not in ('asfalto_dentro',) else np.clip(C, 0, 1); C4 = np.concatenate([C, np.ones((len(C), 1))], 1)
            pr.append({'attributes': {'POSITION': poe((Pp-c).astype(np.float32), 'VEC3', 5126, 34962, True), 'NORMAL': poe(Nn.astype(np.float32), 'VEC3', 5126, 34962), 'TEXCOORD_0': poe(U.astype(np.float32), 'VEC2', 5126, 34962), 'COLOR_0': poe((C4*65535).astype(np.uint16), 'VEC4', 5123, 34962, norm=True)}, 'indices': poe(I.astype(np.uint32), 'SCALAR', 5125, 34963), 'material': mi[k]})
        out.append({'name': n, 'primitives': pr})
    j = {'asset': {'version': '2.0', 'generator': 'campo/cidade/gerador/conjunto_monta.py'}, 'scene': 0, 'scenes': [{'nodes': list(range(len(nodes)))}], 'nodes': nodes, 'meshes': out, 'materials': mats, 'accessors': acc, 'bufferViews': views, 'buffers': [{'uri': nome+'.bin', 'byteLength': o[0]}]}
    if imgs: j.update(textures=tx, samplers=[{'wrapS': 10497, 'wrapT': 10497}], images=[{'uri': u} for u in imgs])
    json.dump(j, open(f'{S}/{nome}.gltf', 'w'), separators=(',', ':')); open(f'{S}/{nome}.bin', 'wb').write(b''.join(bufs)); return dict(objetos=len(nodes), triangulos=nt, mb=round(o[0]/1e6, 1), materiais=len(mats))
