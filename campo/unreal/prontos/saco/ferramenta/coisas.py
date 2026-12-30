# As seis coisas que caem do saco. Modeladas aqui, sem marca. Origem no centro de massa.
import bpy, numpy as np, math
def malha(n, V, F, mats, cor=None, liso=True, qual=None):
    V = np.array(V, float); V = V - (V.min(0) + V.max(0)) / 2; me = bpy.data.meshes.new(n); me.from_pydata(V.tolist(), [], F); me.validate()
    for m in mats: me.materials.append(m)
    if qual is not None: me.polygons.foreach_set('material_index', qual[:len(me.polygons)])
    if cor is not None: c = me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); c.data.foreach_set('color', np.c_[cor, np.ones(len(V))].astype('f').ravel())
    me.polygons.foreach_set('use_smooth', [liso] * len(me.polygons)); return me
def mat(n, cor=(1, 1, 1), ru=.5, metal=0, trans=0, vc=False):
    m = bpy.data.materials.new(n); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*cor, 1); b.inputs['Roughness'].default_value = ru; b.inputs['Metallic'].default_value = metal; b.inputs['Transmission Weight'].default_value = trans; m.use_backface_culling = False
    if vc: a = m.node_tree.nodes.new('ShaderNodeVertexColor'); a.layer_name = 'Col'; m.node_tree.links.new(a.outputs['Color'], b.inputs['Base Color'])
    return m
def torno(P, n, f=None):
    P = np.array(P); a = np.arange(n) / n * 2 * math.pi; V = np.stack([np.outer(P[:, 0], np.cos(a)), np.outer(P[:, 0], np.sin(a)), np.repeat(P[:, 1:2], n, 1)], -1)
    if f: V = f(V)
    k = len(P); F = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(k - 1) for i in range(n)]; return V.reshape(-1, 3), F
def tudo():
    r = np.random.default_rng(8); O = {}
    am = lambda V, k, d: V * np.array([1, 1 - k, 1]) + np.stack([0 * V[..., 0], d * np.exp(-((V[..., 2] - V[..., 2].mean()) / .022) ** 2), 0 * V[..., 0]], -1)
    V, F = torno([(.0, .004), (.022, .003), (.0245, 0), (.0325, .009), (.033, .014), (.033, .044), (.033, .0445), (.033, .056), (.033, .068), (.033, .0685), (.033, .074), (.033, .0745), (.033, .078), (.033, .0785), (.033, .108), (.027, .117), (.0262, .120), (.0252, .1185), (.0245, .1165), (0, .1165)], 40, lambda V: am(V, .16, .014) + np.stack([.0016 * np.sin(5 * np.arctan2(V[..., 1], V[..., 0]) + 90 * V[..., 2])] * 2 + [0 * V[..., 0]], -1) * ((V[..., 2] > .02) & (V[..., 2] < .1))[..., None])
    z = V[:, 2]; lata = (z > .012) & (z < .110); on = ((z > .0443) & (z < .0683)) | ((z > .0743) & (z < .0783)); O['latinha'] = malha('latinha', V, F, [mat('lata', ru=.28, metal=.85, vc=True)], np.where(lata[:, None], np.where(on[:, None], (.80, .74, .60), (.015, .20, .06)), (.75, .76, .77)))
    V, F = torno([(0, .008), (.015, .004), (.026, 0), (.0315, .006), (.0315, .035), (.029, .040), (.0315, .045), (.0315, .070), (.029, .075), (.0315, .080), (.0315, .115), (.028, .135), (.014, .158), (.0125, .162), (.0125, .176), (.0145, .177), (.0145, .188), (0, .189)], 36, lambda V: am(V, .30, .010)); q = np.array([1 if f[0] // 36 >= 15 else 0 for f in F]); O['garrafinha'] = malha('garrafinha', V, F, [mat('pet', (.80, .93, .88), .08, 0, .85), mat('tampa', (.75, .08, .05), .4)], qual=q)
    V, F = torno([(0, .003), (.020, .002), (.0215, 0), (.0235, .02), (.0245, .022), (.026, .040), (.027, .042), (.030, .074), (.0325, .075), (.0325, .077), (.030, .0765), (.0212, .004), (0, .005)], 40, lambda V: am(V, .35, .012)); O['copo'] = malha('copo', V, F, [mat('plastico_branco', (.82, .82, .80), .35)])
    # papel amassado
    import bmesh; bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=5, radius=1); X = np.array([v.co[:] for v in bm.verts]); F = [tuple(v.index for v in f.verts) for f in bm.faces]; bm.free(); h = np.ones(len(X)) * .84
    for q, a in ((10, -.20), (30, -.11), (90, -.05)): 
        p = r.normal(size=(q, 3)); p /= np.linalg.norm(p, axis=1)[:, None]; d = np.sort(np.linalg.norm(X[:, None] - p[None], axis=-1), 1); h -= a * np.exp(-(d[:, 1] - d[:, 0]) * q ** .5 * 1.5)
    O['papel'] = malha('papel', X * h[:, None] * np.array([.036, .031, .028]) * 1.15, F, [mat('papel', (.80, .78, .72), .85)], liso=False)
    # caixinha
    n = 14; g = np.linspace(-1, 1, n); V = []; F = []
    for ax in range(3):
        for sg in (-1, 1):
            b = len(V)
            for u in g:
                for v in g: p = [0, 0, 0]; p[ax] = sg; p[(ax + 1) % 3] = u; p[(ax + 2) % 3] = v; V.append(p)
            for i in range(n - 1):
                for j in range(n - 1): f = (b + i * n + j, b + (i + 1) * n + j, b + (i + 1) * n + j + 1, b + i * n + j + 1); F.append(f if sg > 0 else f[::-1])
    V = np.array(V) * np.array([.0475, .032, .082]); t = V[:, 2] / .082; V[:, 1] *= 1 - .55 * np.exp(-((t - .1) / .35) ** 2); V[:, 0] += .010 * np.sin(t * 3); V[:, 1] += .006 * np.sin(t * 5 + V[:, 0] * 40); fx = np.where((t < -.35) | (t > .82), 1, 0); cor = np.where(fx[:, None], (.03, .12, .42), (.80, .80, .78)); cor = np.where(((abs(t - .25) < .16) & (abs(V[:, 0]) < .03))[:, None], (.55, .04, .05), cor); O['caixinha'] = malha('caixinha', V, F, [mat('cartao', ru=.42, vc=True)], cor)
    # casca de banana: quatro tiras presas no cabo
    V = []; F = []; cor = []; nu, nv = 9, 26
    for k in range(4):
        a = k * 1.57 + r.normal(0, .2); L = r.uniform(.095, .125); le = r.uniform(.012, .022)
        for lado in (0, 1):
            b = len(V)
            for j in range(nv):
                q = j / (nv - 1); d = L * q; z = .030 * math.exp(-q * 6) + .004 + .010 * math.sin(q * 3.1) * (k % 2) + .012 * q ** 4; w = .017 * math.sin(math.pi * (.12 + .86 * q)) ** .7
                for i in range(nu): u = i / (nu - 1) * 2 - 1; s = w * u; c = a + le * 12 * q * q * .35; zz = z + (.0065 * u * u - .001) * (1 if k != 2 else -1) - lado * .0016 + .001 * math.sin(9 * q + 5 * u); V.append((math.cos(c) * d - math.sin(c) * s, math.sin(c) * d + math.cos(c) * s, max(zz, .0005 + (1 - lado) * .0016))); man = r.random() < .05 + .22 * q ** 3; cor.append(((.60, .50, .24) if lado == 0 else (.10, .055, .015) if man else (.66, .42, .03)))
            for j in range(nv - 1):
                for i in range(nu - 1): f = (b + j * nu + i, b + (j + 1) * nu + i, b + (j + 1) * nu + i + 1, b + j * nu + i + 1); F.append(f if lado else f[::-1])
    b = len(V); Vt, Ft = torno([(.011, 0), (.007, .012), (.005, .03), (.0055, .034), (0, .035)], 12); V += [tuple(x) for x in Vt + np.array([0, 0, .026])]; F += [tuple(b + x for x in f) for f in Ft]; cor += [(.22, .17, .04)] * len(Vt); O['casca'] = malha('casca', V, F, [mat('casca', ru=.55, vc=True)], np.array(cor))
    return O
