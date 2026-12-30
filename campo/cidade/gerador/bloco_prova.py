"""Prova do bloco na malha exportada: sobe as três escadas até o alto, troca de lâmina em cada patamar, anda no pátio, na garagem e na viela. Mede degrau, altura de cabeça, parede no caminho e queda sem guarda-corpo.
python3 bloco_prova.py ../../unreal/prontos/base/bloco-b7"""
import json, sys, math, collections, numpy as np
S = sys.argv[1]; TR = {}
for arq in ('chao', 'escadas', 'ferro', 'predio', 'patio', 'garagem', 'janelas', 'portas', 'vida', 'colisao'):
    g = json.load(open(f'{S}/{arq}.gltf')); d = open(f'{S}/{arq}.bin', 'rb').read(); L = []
    def ac(i): a = g['accessors'][i]; v = g['bufferViews'][a['bufferView']]; return np.frombuffer(d, {5126: np.float32, 5125: np.uint32}[a['componentType']], a['count']*(3 if a['type'] == 'VEC3' else 1), v['byteOffset'])
    for n in g['nodes']:
        rt = n.get('rotation', [0, 0, 0, 1]); an = 2*math.atan2(rt[1], rt[3]); MR = np.array([[math.cos(an), 0, math.sin(an)], [0, 1, 0], [-math.sin(an), 0, math.cos(an)]])*n.get('scale', [1])[0]
        for q in g['meshes'][n['mesh']]['primitives']: P = ac(q['attributes']['POSITION']).reshape(-1, 3)@MR.T+np.float32(n['translation']); L.append(P[ac(q['indices']).reshape(-1, 3)])
    TR[arq] = np.concatenate(L).astype(float)
def raio(T, o, d):
    e1 = T[:, 1]-T[:, 0]; e2 = T[:, 2]-T[:, 0]; h = np.cross(d, e2); a = (e1*h).sum(1); k = abs(a) > 1e-10; f = np.where(k, 1/np.where(k, a, 1), 0); s = o-T[:, 0]; u = f*(s*h).sum(1); q = np.cross(s, e1); v = f*(q@d); t = f*(e2*q).sum(1); return t[k & (u >= -1e-6) & (v >= -1e-6) & (u+v <= 1+1e-6) & (t > 0)]
VIS = np.concatenate([TR[k] for k in ('chao', 'patio', 'escadas', 'garagem')]); OBS = np.concatenate([TR[k] for k in ('escadas', 'ferro', 'predio', 'patio', 'garagem', 'janelas', 'portas', 'vida')]); COL = TR['colisao']; tudo = []
def perto(T, p, r): return T[(T.min(1)[:, 0] <= p[0]+r) & (T.max(1)[:, 0] >= p[0]-r) & (T.min(1)[:, 2] <= p[2]+r) & (T.max(1)[:, 2] >= p[2]-r)]
def rota(nome, pts, sobe=False):
    p = np.array(pts, float); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(p[:, [0, 2]], axis=0), axis=1))]; q = np.arange(0, s[-1], .02); X, Z = np.interp(q, s, p[:, 0]), np.interp(q, s, p[:, 2]); y = p[0, 1]; hs = []; cab = 9.; bur = 0; bt = []; dc = 0; T0 = []
    for i, (x, z) in enumerate(zip(X, Z)):
        if i % 25 == 0: V, C, Oo = (perto(T, (x, 0, z), .7) for T in (VIS, COL, OBS))
        t = raio(V, np.array([x, y+.5, z]), np.array([0, -1., 0])); 
        if not len(t) or t.min() > .95: bur += 1; hs.append(y); continue
        y = y+.5-t.min(); hs.append(y); c = raio(C, np.array([x, y+.5, z]), np.array([0, -1., 0])); dc = max(dc, abs(c.min()-.5) if len(c) and y > .19 else 0)
        if i % 5 == 0: t = raio(Oo, np.array([x, y+.3, z]), np.array([0, 1., 0])); cab = min(cab, t.min()+.3) if len(t) else cab
        if i+15 < len(X) and i % 15 == 0:          # corpo de 46 cm de ombro, a 60 cm, 1,1 e 1,6 m do piso
            v = np.array([X[i+15]-x, 0, Z[i+15]-z]); la = np.cross(v, (0, 1, 0)); la /= max(1e-9, np.linalg.norm(la)); 
            for l in (-.23, 0, .23):
                for hh in (.75, 1.1, 1.6): o = np.array([x, y+hh, z])+la*l; t = raio(Oo, o, v); (len(t) and t.min() <= 1) and bt.append((round(x, 2), round(z, 2), hh))
    d = np.abs(np.diff(hs)); m = d.max(); g = d[d > .02]; ok = not bur and not bt and cab >= 2.0 and dc < .01 and (m < .0066 if not sobe else (len(g) and g.max()-g.min() < .003 and g.max() < .19)); tudo.append(ok); print(f"{nome:38s}{s[-1]:5.0f} m  de {hs[0]:5.2f} a {hs[-1]:5.2f}  {len(g):3d} degraus {('de %.1f a %.1f cm' % (g.min()*100, g.max()*100)) if len(g) else '':20s} cabeça {min(cab, 9):.2f} m  colisão {dc*1000:.0f} mm  buraco {bur}  {'BATE '+str(bt[:2]) if bt else ''} {'OK' if ok else 'REPROVADO'}")
for i, x in enumerate((-8, 0, 8)):
    A, B = x-.8, x+.8; p = [(A, 0, 1.9), (A, 0, 1.2)]
    for k in range(4):
        y = 2.8*k; p += [(A, y, 1.1), (A, y+1.4, -1.1), (A, y+1.4, -1.75)]
        if k < 3: p += [(B, y+1.4, -1.75), (B, y+1.4, -1.1), (B, y+2.8, 1.1), (B, y+2.8, 1.75), (A, y+2.8, 1.75)]
    rota(f'escada {i+1}, do pátio ao último andar', p, True); rota(f'escada {i+1}, descendo', [(a, b, c) for a, b, c in [(q[0], q[1], q[2]) for q in p][::-1]], True)
rota('pátio, encostado na lâmina de baixo', [(-13.5, 0, 0.6), (-12.6, 0, 1.55), (13.5, 0, 1.55)]); rota('viela, da frente até a rua de cima', [(15.6, 0, 9), (15.6, 0, 0), (15.6, 1.4, -11)], True); rota('garagem, por trás dos carros', [(-12, 0, 11.2), (10, 0, 11.2)]); rota('garagem, entra na vaga 5', [(-1.3, 0, 20), (-1.3, 0, 13.3)])
# queda: no meio de cada borda aberta tem de haver guarda-corpo entre 0,9 e 1,2 m
fal = 0
for x in (-8, 0, 8):
    for k in range(4):
        for y, z in ([(2.8*k, 1.75)] if k else [])+[(2.8*k+1.4, -1.75)]:
            for s in (-1, 1): C = perto(COL, (x, 0, z), 2.2); a = [len(raio(C, np.array([x+s*1.2, y+hh, z]), np.array([s*.6, 0, 0]))) > 0 for hh in (.5, 1.0)]; fal += not all(a)
print('bordas de patamar sem guarda-corpo:', fal); tudo.append(not fal); print('TUDO OK' if all(tudo) else f'{tudo.count(False)} REPROVADOS')
