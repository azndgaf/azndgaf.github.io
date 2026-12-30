# Roda, pneu com letra, freio de verdade atras (disco e pinca na frente, tambor atras). Eixo da roda = z local, para fora.
from pecas import *; from painel import X, oct2
import arte
R0, LG, RA = .288, .175, .1651   # raio, largura e raio do aro (13 pol), do json do carro
CJ = [(s * .7285, -1.232, .288) if f else (s * .7265, 1.232, .288) for f in (1, 0) for s in (1, -1)]
def eixo(c): return quadro(c, (np.sign(c[0]), 0, 0))
RODA = [eixo(c) for c in CJ]
def perfil_pneu():
    h = LG / 2; P_ = [(RA - .004, -h * .72), (RA + .004, -h * .80), (RA + .016, -h * .86), (RA + .045, -h * 1.0), (RA + .070, -h * 1.02), (RA + .095, -h * .95), (R0 - .010, -h * .83), (R0 - .003, -h * .74)]; return P_
def banda(p):   # um gomo do piso que se repete: 1/56 de volta
    return p
def pneu():
    """malha direta: perfil girado, com sulcos em volta e bloco cortado no ombro"""
    h = LG / 2; L = []; 
    def t(r, z): L.append((r, z))
    lado = [(RA - .006, .060), (RA + .001, .068), (RA + .0055, .0725), (RA + .009, .0735), (RA + .0145, .0775), (RA + .019, .0768), (RA + .040, .0855), (RA + .062, .0878), (RA + .083, .0868), (RA + .098, .0815), (RA + .108, .0770)]
    top = [(R0 - .0105, .0745), (R0 - .0030, .0640), (R0 - .0010, .0445), (R0 - .0080, .0438), (R0 - .0080, .0372), (R0 - .0006, .0365), (R0 - .0001, .0165), (R0 - .0080, .0158), (R0 - .0080, .0092), (R0 - 0, .0085)]
    meia = lado + top; perf = meia + [(r, -z) for r, z in meia[::-1]]; return torno(perf[::-1], 46)
def cortes(n=60):   # blocos do ombro: sulcos transversais como laminas escuras por cima? nao: entram no relevo da pintura
    return n
def calota(p):
    x, y, z = X(p); r = L_(x, y); a = np.arctan2(y, x); cr = .010 * (1 - (r / .172) ** 2) + .003 * sg(.05, .03, r); d = rmax(r - .1690, np.abs(z - cr) - .0022, .0010); d = smin(d, rmax(np.abs(r - .1640) - .0050, np.abs(z - .0010) - .0045, .002), .004)
    # sete pares de riscos inclinados, a marca virada em janela
    n = 7; da = 2 * np.pi / n; b = (a + da / 2) % da - da / 2; u, v = r * np.sin(b), r * np.cos(b)
    for s in (-1, 1): k = u - s * .0195 - .30 * (v - .115); d = np.maximum(d, -np.maximum(rmax(np.abs(k) - .0098, np.abs(v - .115) - .027, .005), -1)); d = d - .0014 * np.exp(-((rmax(np.abs(k) - .0098, np.abs(v - .115) - .027, .005) - .004) / .0025) ** 2) * (z > cr)
    d = np.minimum(d, rmax(oct2(x, y, .030, .030, .0176, .004), np.abs(z - .0110) - .0065 + 4 * r * r, .002)); d = np.minimum(d, EMB_(p - A(0, 0, .0175), .021)); return d
from painel import EMB as EMB_
def aro(p):
    r = L_(p[..., 0], p[..., 1]); z = p[..., 2]; prof = OU(E_(np.abs(r - RA - .0015) - .0022, np.abs(np.abs(z) - .0680) - .0055), E_(np.abs(r - (.150 + .010 * sg(.03, .066, np.abs(z)))) - .0016, np.abs(z) - .066)); a = np.arctan2(p[..., 1], p[..., 0]); disco_ = E_(np.abs(z - .034 - .012 * sg(.075, .10, r) + .016 * sg(.12, .15, r)) - .0019, r - .1515, .030 - r); n = 8; b = (a + np.pi / n) % (2 * np.pi / n) - np.pi / n; disco_ = np.maximum(disco_, .0125 - L_(r * np.sin(b), r * np.cos(b) - .118)); return np.minimum(prof, disco_)
def parafusos(): 
    L = []
    for k in range(4): a = k * np.pi / 2 + .4; L.append(poe(malha(lambda p: OU(rmax(hexa(p[..., 0], p[..., 1], .0085), np.abs(p[..., 2] - .006) - .008, .0015), rmax(L_(p[..., 0], p[..., 1]) - .0115, np.abs(p[..., 2]) - .0015, .0005)), (-.013, -.013, -.003), (.013, .013, .016), .0011, 110), np.eye(3), (.050 * np.cos(a), .050 * np.sin(a), .038)))
    return soma(L)
def hexa(u, v, a): u, v = np.abs(u), np.abs(v); return np.maximum(u * .8660 + v * .5, v) - a
def disco(p):
    r = L_(p[..., 0], p[..., 1]); z = p[..., 2]; d = rmax(np.abs(r - .092) - .0275, np.abs(z + .010) - .0060, .0008); c = rmax(r - .066, np.abs(z - .010) - .0200, .004); return np.maximum(np.minimum(d, c), .028 - r)
def pinca(p):   # pinca unica, com o pistao e a mangueira
    x, y, z = X(p); a = np.arctan2(y, x) - np.radians(152); r = L_(x, y); u, v = r * np.sin(a), r * np.cos(a); d = rmax(rmax(np.abs(u) - .048, np.abs(v - .102) - .026 + 3 * u * u, .008), np.abs(z + .012) - .030, .008); d = np.maximum(d, -E_(np.abs(z + .010) - .0095, v - .121)); d = smax(d, -rmax(np.abs(u) - .013, np.abs(v - .100) - .016, .006), .004); return np.minimum(d, OU(*[cap(np.stack([u, v, z], -1), (s * .060, .121, -.040), (s * .060, .121, -.002), .0065) for s in (-1, 1)], rmax(rmax(np.abs(u) - .066, np.abs(v - .121) - .008, .004), np.abs(z + .040) - .004, .002)))
def tambor(p):
    r = L_(p[..., 0], p[..., 1]); z = p[..., 2]; d = rmax(r - .1000 - .0030 * sg(-.030, -.034, z), np.abs(z + .012) - .030, .004); d = np.minimum(d, rmax(r - .040, np.abs(z - .025) - .012, .003)); return d + .0008 * np.exp(-((np.abs(r - .07)) / .002) ** 2)
def valvula(): return soma([tubo([(.152, 0, .052), (.146, 0, .066), (.143, 0, .078)], .0032, 8), tubo([(.1435, 0, .076), (.1425, 0, .083)], .0040, 10)])
def faz():
    at = 'roda'; reg('pneu', pneu(), 'pneu', at, inst=RODA, papel_='roda'); peca('roda_aro', aro, (-.172, -.172, -.076), (.172, .172, .076), .0026, 5600, 'aco_roda', at, inst=RODA, tira=lambda c: (L_(c[:, 0], c[:, 1]) > .1605) & (np.abs(c[:, 2]) < .058))
    peca('calota', calota, (-.174, -.174, -.010), (.174, .174, .026), .0013, 9000, 'calota', at, inst=[M @ T_(0, 0, .0660) for M in RODA], tira=lambda c: c[:, 2] < -.0045); reg('calota_borda', torno([(.1610, .0660), (.1640, .0712), (.1690, .0722), (.1728, .0700), (.1738, .0660), (.1725, .0630)], 60), 'calota', at, inst=RODA); reg('roda_parafusos', parafusos(), 'aco', at, inst=RODA); reg('valvula', valvula(), 'borracha', at, inst=RODA)
    F, D = RODA[:2], RODA[2:]; K = [F[0], F[1]]
    peca('disco_freio', disco, (-.125, -.125, -.020), (.125, .125, .034), .0016, 2600, 'disco', at, inst=K); peca('pinca_freio', pinca, (-.16, -.02, -.05), (.02, .15, .025), .0018, 3400, 'pinca', at, inst=[K[0], K[1] @ np.diag([-1., 1, 1, 1])]); peca('tambor_freio', tambor, (-.108, -.108, -.045), (.108, .108, .04), .0022, 1600, 'tambor', at, inst=D)
if __name__ == '__main__': faz(); print(sum(len(q['F']) * len(q['inst'] or [1]) for q in P), [(q['nome'], len(q['F'])) for q in P])
