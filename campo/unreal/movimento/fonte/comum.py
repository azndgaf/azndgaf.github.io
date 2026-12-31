"""Movimento: ossos, braço de duas peças, mão e desenho. Espaço do olho parado: mm, x frente, y esquerda, z cima.
Mesmos eixos do poses.json. Precisa de numpy, scipy e Pillow."""
import json, os, numpy as np
from scipy.special import betainc
AQUI = os.path.dirname(os.path.abspath(__file__)); SAI = os.path.dirname(AQUI)
P = json.load(open(os.path.join(AQUI, '../../primeira-pessoa/poses.json')))
N = P['ossos']; REP = np.array(P['repouso_mm']); PONTA = np.array(P['ponta_mm']); I = {n: i for i, n in enumerate(N)}
L1, L2 = 296., 281.                      # braço e antebraço do ELE (campo/gente/corpo_Ele.json)
nor = lambda a: np.asarray(a, float) / max(np.linalg.norm(a), 1e-9)
gr, rad = np.degrees, np.radians
def sobe(t, t0, t1, a=3., b=1.6):        # vai de 0 a 1; a e b dizem onde a velocidade tem o pico: a/(a+b)
    return betainc(a + 1, b + 1, np.clip((np.asarray(t, float) - t0) / (t1 - t0), 0, 1))
def macio(t, t0, t1): u = np.clip((np.asarray(t, float) - t0) / (t1 - t0), 0, 1); return u**3 * (10 - 15*u + 6*u*u)
def quintica(p0, v0, a0, p1, T, t):      # sai de (p0,v0,a0), chega parado em p1
    p0, v0, a0, p1 = [np.asarray(x, float) for x in (p0, v0, a0, p1)]; d = p1 - p0
    c3 = (20*d - 12*v0*T - 3*a0*T*T) / (2*T**3); c4 = (-30*d + 16*v0*T + 3*a0*T*T) / (2*T**4); c5 = (12*d - 6*v0*T - a0*T*T) / (2*T**5)
    t = np.clip(np.asarray(t, float), 0, T); t = t[:, None] if p0.ndim else t
    return p0 + v0*t + a0/2*t**2 + c3*t**3 + c4*t**4 + c5*t**5
def cotovelo(S, W, fora, lado, polo=(0, 0, -1.)):          # fora: graus, 0 cotovelo para baixo, 90 para o lado de fora. lado: +1 esquerda, -1 direita
    v = W - S; d = np.linalg.norm(v); a = v / d; D = min(d, L1 + L2 - 1.5); x = (D*D + L1*L1 - L2*L2) / (2*D); h = np.sqrt(max(L1*L1 - x*x, 0))
    q = np.asarray(polo, float); b = nor(q - a*(a@q)); o = np.cross(a, b); o = o if o[1]*lado > 0 else -o
    return S + a*x + (b*np.cos(rad(fora)) + o*np.sin(rad(fora)))*h
flexao = lambda S, C, W: gr(np.arccos(np.clip(nor(C - S) @ nor(W - C), -1, 1)))
def eixos(f, rola, lado):                # rola: 0 polegar para cima, 90 palma para baixo. Devolve dedos, polegar, dorso
    f = nor(f); up = nor(np.array([0, 0, 1.]) - f*f[2]); dentro = np.cross(f, up) * lado          # esquerda: para a direita
    r = up*np.cos(rad(rola)) + dentro*np.sin(rad(rola)); d = np.cross(r, f) * lado; return f, r, d
# ---- a mão, em (dedos, polegar, dorso), igual para as duas
_u = nor(REP[I['medio_a']] - REP[I['mao']]); _r = REP[I['indicador_a']] - REP[I['minimo_a']]; _r = nor(_r - _u*(_r@_u)); _d = np.cross(_u, _r)
_curva = PONTA[I['medio_c']] - REP[I['medio_a']]; _d = _d if _curva@_d < 0 else -_d; MOLD = np.stack([_u, _r, _d])
loc = lambda p: (np.asarray(p) - REP[I['mao']]) @ MOLD.T
DEDOS = ['indicador', 'medio', 'anelar', 'minimo']; RAIO = dict(indicador=(10.5, 9, 7.5), medio=(11, 9.3, 7.7), anelar=(10.3, 8.8, 7.3), minimo=(9, 7.8, 6.5))
def dedo(k, base, meio, ponta, abre=0.):
    j = [loc(REP[I[k + '_' + s]]) for s in 'abc'] + [loc(PONTA[I[k + '_c']])]; L = [np.linalg.norm(j[i+1] - j[i]) for i in range(3)]
    conv = rad(P['convergencia'][k]); out = [j[0]]; ac = 0; lad = np.array([np.sin(-conv), 0]) ; 
    for l, a in zip(L, (base, meio, ponta)):
        ac += a; s, c = np.sin(rad(ac)), np.cos(rad(ac)); out.append(out[-1] + l*np.array([c, s*np.sin(conv)*1. + c*np.sin(rad(abre)), -s*np.cos(conv)]))
    return out
def capsulas_mao(angulos, polegar):      # lista de (a, b, ra, rb) no molde da mão
    c = [((-6, 0, 0), (28, 4, 0), 24, 26)]
    for k in DEDOS:
        q = dedo(k, *angulos[k]); r = RAIO[k]; c.append(((22, q[0][1]*.55, 0), q[0] - np.array([4, 0, 3]), 19, 13))
        c += [(q[0], q[1], r[0] + 1, r[0]), (q[1], q[2], r[0], r[1]), (q[2], q[3], r[1], r[2])]
    q = polegar; c += [((14, 14, -8), q[0], 18, 16), (q[0], q[1], 14.5, 12), (q[1], q[2], 11.5, 9.5), ((40, 12, -14), (60, 14, -22), 17, 16), ((60, 12, -20), (86, 14, -30), 16, 14)]
    return [(np.array(a, float), np.array(b, float), ra, rb) for a, b, ra, rb in c]
def mao_da_pose(nome):                   # a mão de uma pose pronta, no molde da mão, mais a moldura dela no espaço da arma
    m = np.array(P['poses'][nome]['matrizes']); g = lambda p, i: m[i, :, :3]@p + m[i, :, 3]; J = {n: g(REP[I[n]], I[n]) for n in N[3:]}
    J.update({k + '_p': g(PONTA[I[k + '_c']], I[k + '_c']) for k in DEDOS + ['polegar']}); F = MOLD @ m[I['mao'], :, :3].T
    return {k: (v - J['mao']) @ F.T for k, v in J.items()}, J['mao'], F
def capsulas_juntas(J):
    c = [((-6, 0, 0), (28, 4, 0), 24, 26), ((16, 16, -8), J['polegar_b'], 17, 14), (J['polegar_b'], J['polegar_c'], 13, 11.5), (J['polegar_c'], J['polegar_p'], 11, 9)]
    for k in DEDOS:
        r = RAIO[k]; a, b, d, e = [J[k + s] for s in ('_a', '_b', '_c', '_p')]; c += [((22, a[1]*.55, 0), a, 19, 13), (a, b, r[0] + 1, r[0]), (b, d, r[0], r[1]), (d, e, r[1], r[2])]
    return [(np.array(a, float), np.array(b, float), ra, rb) for a, b, ra, rb in c]
def poe_mao(caps, W, f, r, d): R = np.stack([f, r, d], 1); return [(W + R@a, W + R@b, ra, rb) for a, b, ra, rb in caps]
PELE, PANO, CINZA, ACO = (.62, .41, .31), (.16, .18, .22), (.62, .62, .60), (.10, .10, .11)
def braco(S, C, W): 
    m = S + (C - S)*.45; return [(m, C, 46, 40, PELE), (C, C + (W - C)*.35, 41, 42, PELE), (C + (W - C)*.35, W, 42, 28, PELE), (S, m, 62, 56, PANO)]
# ---- desenho: raio que anda até encostar
def desenha(prims, cam, giro, larg=400, alt=225, fov=58., alvo=None, fundo=(.80, .82, .83)):
    from scipy.spatial.transform import Rotation as Ro
    R = Ro.from_euler('ZYX', [giro[0], -giro[1], giro[2]], degrees=True).as_matrix(); k = np.tan(rad(fov/2))
    u = (np.arange(larg) + .5 - larg/2)/(alt/2)*k; v = -(np.arange(alt) + .5 - alt/2)/(alt/2)*k; U, V = np.meshgrid(u, v)
    D = np.stack([np.ones_like(U), -U, V], -1).reshape(-1, 3); D /= np.linalg.norm(D, axis=1, keepdims=True); D = D@R.T; O = np.asarray(cam, float)
    A = np.array([p[0] for p in prims]); B = np.array([p[1] for p in prims]); ra = np.array([p[2] for p in prims], float); rb = np.array([p[3] for p in prims], float); C = np.array([p[4] for p in prims]); A, B, ra, rb, D, O = [z.astype('f4') for z in (A, B, ra, rb, D, O)]; BA = B - A; q = np.maximum((BA**2).sum(1), 1e-6)
    def f(X, cor=False):
        pa = X[:, None] - A[None]; h = np.clip((pa*BA).sum(-1)/q, 0, 1); d = np.linalg.norm(pa - h[..., None]*BA, axis=-1) - (ra + (rb - ra)*h)
        if cor: return C[d.argmin(1)]
        m = d.min(1); return m - 3.5*np.log(np.exp(-(d - m[:, None])/3.5).sum(1))
    t = np.full(len(D), 45.); vivo = np.ones(len(D), bool); bate = np.zeros(len(D), bool)
    for _ in range(48):
        i = np.where(vivo)[0]
        if not len(i): break
        d = f(O + D[i]*t[i, None]); t[i] += np.maximum(d*.9, .3); bate[i[d < .8]] = 1; vivo[i[(d < .8) | (t[i] > 2600)]] = 0
    img = np.ones((len(D), 3))*np.array(fundo)*(1 - .18*np.clip(-D[:, 2:3]*1.5, -.6, 1)); i = np.where(bate)[0]
    if len(i):
        X = O + D[i]*t[i, None]; e = 1.2; n = np.stack([f(X + e*a) - f(X - e*a) for a in np.eye(3)], 1); n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-9
        L = nor([-.35, .55, .9]); dif = np.clip(n@L, 0, 1); amb = .42 + .22*n[:, 2]; brilho = np.clip((n*nor(L - D[i].mean(0))).sum(1), 0, 1)**24*.12
        img[i] = f(X, True)*(amb + .85*dif)[:, None] + brilho[:, None]
    return (np.clip(img, 0, 1)**(1/1.25)*255).astype(np.uint8).reshape(alt, larg, 3)
def num(a, c=1): return np.round(np.asarray(a, float), c).tolist()

def _um(a): return desenha(*a)
def folha(tarefas, nomes, por_linha, arquivo):
    from multiprocessing import Pool
    from PIL import Image, ImageDraw, ImageFont
    fo = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 15)
    with Pool() as p: ims = p.map(_um, tarefas, 1)
    out = []
    for im, n in zip(ims, nomes): im = Image.fromarray(im); ImageDraw.Draw(im).text((6, 4), n, fill=(20, 20, 20), font=fo); out.append(np.array(im))
    os.makedirs(os.path.join(SAI, 'fotos'), exist_ok=True); Image.fromarray(np.vstack([np.hstack(out[i:i + por_linha]) for i in range(0, len(out), por_linha)])).save(os.path.join(SAI, 'fotos', arquivo), quality=86)
