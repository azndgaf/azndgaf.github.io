# Movimento da CMU (BVH) para glb com esqueleto e um bonequinho de caixas, sem Blender. python bvh_para_gltf.py entrada.bvh saida.glb [inicio_s fim_s]
# Quadro 1 é a pose em T: vira a pose de base e sai do movimento. 120 por segundo viram 30, numero par de intervalos. 1 unidade da CMU = 5,644 cm.
import json, math, struct, sys
ESC = .0254/.45
def qm(a, b): x, y, z, w = a; X, Y, Z, W = b; return (w*X+x*W+y*Z-z*Y, w*Y-x*Z+y*W+z*X, w*Z+x*Y-y*X+z*W, w*W-x*X-y*Y-z*Z)
def qv(q, v): x, y, z, w = q; a = (y*v[2]-z*v[1], z*v[0]-x*v[2], x*v[1]-y*v[0]); a = tuple(2*k for k in a); return (v[0]+w*a[0]+y*a[2]-z*a[1], v[1]+w*a[1]+z*a[0]-x*a[2], v[2]+w*a[2]+x*a[1]-y*a[0])
def eixo(c, g): r = math.radians(g)/2; s = math.sin(r); return {'X': (s, 0, 0, math.cos(r)), 'Y': (0, s, 0, math.cos(r)), 'Z': (0, 0, s, math.cos(r))}[c]
def le(f):
    T = open(f).read().split(); i = 0; J = []; pilha = []
    while T[i] != 'MOTION':
        t = T[i]
        if t in ('ROOT', 'JOINT'): J.append(dict(nome=T[i+1], pai=pilha[-1] if pilha else -1, canais=[])); atual = len(J)-1; i += 2
        elif t == 'End': atual = None; i += 2
        elif t == '{': pilha.append(atual if atual is not None else pilha[-1]); i += 1
        elif t == '}': pilha.pop(); i += 1
        elif t == 'OFFSET':
            if atual is not None: J[atual]['off'] = tuple(float(v)*ESC for v in T[i+1:i+4])
            i += 4
        elif t == 'CHANNELS': n = int(T[i+1]); J[atual]['canais'] = T[i+2:i+2+n]; i += 2+n
        else: i += 1
    n = int(T[i+2]); dt = float(T[i+5]); V = list(map(float, T[i+6:])); k = sum(len(j['canais']) for j in J); return J, dt, [V[a*k:(a+1)*k] for a in range(n)]
def pose(J, q):
    r = []; p = 0
    for j in J:
        t = list(j['off']); g = (0, 0, 0, 1)
        for c in j['canais']:
            if c.endswith('position'): t['XYZ'.index(c[0])] = q[p]*ESC+(0 if j['pai'] < 0 else j['off']['XYZ'.index(c[0])])
            else: g = qm(g, eixo(c[0], q[p]))
            p += 1
        r.append((tuple(t), g))
    return r
def mundo(J, P):
    r = []
    for j, (t, g) in zip(J, P):
        if j['pai'] < 0: r.append((t, g))
        else: a, b = r[j['pai']]; v = qv(b, t); r.append((tuple(x+y for x, y in zip(a, v)), qm(b, g)))
    return r
def converte(f, sai, ini=0., fim=1e9):
    J, dt, Q = le(f); base = pose(J, Q[0]); passo = max(1, round(1/30/dt)); K = [Q[i] for i in range(1, len(Q), passo) if ini <= (i-1)*dt <= fim]
    if len(K) % 2 == 0: K = K[:-1]                       # intervalos em numero par: impar ja derrubou a Unreal
    A = [pose(J, q) for q in K]; W = mundo(J, base); B = bytearray(); ac = []; bv = []
    def poe(vals, tipo, ct='f', alvo=None, lim=False):
        n = {'SCALAR': 1, 'VEC3': 3, 'VEC4': 4, 'MAT4': 16}[tipo]; flat = [x for v in vals for x in (v if n > 1 else (v,))]
        while len(B) % 4: B.append(0)
        b = struct.pack('<%d%s' % (len(flat), ct), *flat); v = {'buffer': 0, 'byteOffset': len(B), 'byteLength': len(b)}; B.extend(b); alvo and v.update(target=alvo); bv.append(v); a = {'bufferView': len(bv)-1, 'componentType': {'f': 5126, 'H': 5123, 'I': 5125}[ct], 'count': len(vals), 'type': tipo}
        if lim: c = list(zip(*vals)) if n > 1 else [vals]; a['min'], a['max'] = [min(x) for x in c], [max(x) for x in c]
        ac.append(a); return len(ac)-1
    P, N, I, JJ, WW = [], [], [], [], []
    for k in range(len(J)):                              # uma caixinha de 6 cm em cada junta: so para a Unreal aceitar o esqueleto
        c = W[k][0]
        for e in range(3):
            for s in (-1, 1):
                b = len(P); n = [0, 0, 0]; n[e] = s; u, v = (e+1) % 3, (e+2) % 3
                for a, d in ((-1, -1), (1, -1), (1, 1), (-1, 1)): q = list(c); q[e] += s*.03; q[u] += a*.03; q[v] += d*.03; P.append(q); N.append(n); JJ.append((k, 0, 0, 0)); WW.append((1., 0., 0., 0.))
                I += [b, b+1, b+2, b, b+2, b+3] if s > 0 else [b, b+2, b+1, b, b+3, b+2]
    M = []
    for t, g in W:
        c = (-g[0], -g[1], -g[2], g[3]); v = qv(c, tuple(-x for x in t)); m = []
        for col in ((1, 0, 0), (0, 1, 0), (0, 0, 1)): m += list(qv(c, col))+[0.]
        M.append(m+list(v)+[1.])
    pr = {'attributes': {'POSITION': poe(P, 'VEC3', 'f', 34962, True), 'NORMAL': poe(N, 'VEC3', 'f', 34962), 'JOINTS_0': poe(JJ, 'VEC4', 'H', 34962), 'WEIGHTS_0': poe(WW, 'VEC4', 'f', 34962)}, 'indices': poe(I, 'SCALAR', 'I', 34963), 'material': 0}
    nos = [{'name': j['nome'], 'translation': b[0], 'rotation': b[1]} for j, b in zip(J, base)]
    for k, j in enumerate(J):
        if j['pai'] >= 0: nos[j['pai']].setdefault('children', []).append(k)
    ts = poe([i/30 for i in range(len(A))], 'SCALAR', 'f', None, True); am, ch = [], []
    for k in range(len(J)):
        q = [a[k][1] for a in A]
        for i in range(1, len(q)):
            if sum(x*y for x, y in zip(q[i-1], q[i])) < 0: q[i] = tuple(-x for x in q[i])
        am.append({'input': ts, 'output': poe(q, 'VEC4'), 'interpolation': 'LINEAR'}); ch.append({'sampler': len(am)-1, 'target': {'node': k, 'path': 'rotation'}})
    am.append({'input': ts, 'output': poe([a[0][0] for a in A], 'VEC3'), 'interpolation': 'LINEAR'}); ch.append({'sampler': len(am)-1, 'target': {'node': 0, 'path': 'translation'}})
    nome = 'CMU_'+f.replace('\\', '/').split('/')[-1][:-4]; ib = poe(M, 'MAT4'); nos.append({'name': nome, 'mesh': 0, 'skin': 0})
    G = {'asset': {'version': '2.0', 'generator': 'bvh_para_gltf.py'}, 'scene': 0, 'scenes': [{'nodes': [0, len(J)]}], 'nodes': nos, 'meshes': [{'name': nome, 'primitives': [pr]}], 'materials': [{'name': 'M_cmu'}], 'skins': [{'joints': list(range(len(J))), 'skeleton': 0, 'inverseBindMatrices': ib}], 'animations': [{'name': nome, 'samplers': am, 'channels': ch}], 'accessors': ac, 'bufferViews': bv, 'buffers': [{'byteLength': len(B)}]}
    j = json.dumps(G).encode(); j += b' '*(-len(j) % 4); B += b'\0'*(-len(B) % 4); open(sai, 'wb').write(struct.pack('<III', 0x46546C67, 2, 28+len(j)+len(B))+struct.pack('<II', len(j), 0x4E4F534A)+j+struct.pack('<II', len(B), 0x4E4942)+bytes(B))
    h = [a[0][0][1] for a in A]; y = [mundo(J, a) for a in A[::5]]; alto = max(p[0][1] for p in W)-min(p[0][1] for p in W); x0, x1 = A[0][0][0], A[-1][0][0]
    return dict(clipe=nome, quadros=len(A), segundos=round((len(A)-1)/30, 2), altura_m=round(alto, 2), bacia=[round(min(h), 2), round(max(h), 2)], andou_m=round(math.dist((x0[0], x0[2]), (x1[0], x1[2])), 2), pe_mais_baixo=round(min(p[0][1] for m in y for p in m), 2))
if __name__ == '__main__': print(converte(sys.argv[1], sys.argv[2], *map(float, sys.argv[3:5])))
