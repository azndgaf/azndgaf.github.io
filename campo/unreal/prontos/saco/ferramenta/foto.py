import sys, json; from cena import *; import coisas
# foto de perto, com a malha do jogo
qual = sys.argv[1]; am = int(sys.argv[2]); limpa(); G = {n: np.load(f'/tmp/w/saco/G_{n}.npy', allow_pickle=True).item() for n in DADOS}
S = [Saco('saco100', (-.36, .24, 0), .3), Saco('saco30', (.06, .04, .02), .9), Saco('rasgado', (.44, .10, .02), .12), Saco('mercado', (-.17, -.16, .06), .10)]; M = Mundo(S); M.roda_ate(3); chao('calcada_geo', t=3.2, molhado=.55); luz(.5, 1.9)
for s in S: V = pele(G[s.nome], s); V[:, 2] = np.maximum(V[:, 2], .0012); objeto(s.nome, G[s.nome], material(s.nome), V)
O = coisas.tudo(); LISTA = []
# as coisas: umas dentro do rasgo, outras no chão
b = S[2].x[0]
DENTRO = (('caixinha', (.015, -.085, .125), (1.25, .4, .3)), ('garrafinha', (.045, -.085, .065), (1.4, 0, .9)), ('papel', (-.02, -.085, .045), (0, 1, 0)), ('copo', (-.035, -.07, .10), (.9, .3, 1.)), ('papel', (.03, -.03, .16), (2, 1, 0)), ('latinha', (0, -.05, .05), (1.2, .2, 1.4)))
for n, p, r in DENTRO + (('casca', (-.06, -.27, None), (0, 0, .6)), ('latinha', (.09, -.31, None), (1.5708, 0, .5)), ('copo', (-.19, -.36, None), (1.45, 0, 2.2)), ('papel', (.17, -.24, None), (1, 2, 0))):
    R = Matrix.Rotation(r[2], 3, 'Z') @ Matrix.Rotation(r[1], 3, 'Y') @ Matrix.Rotation(r[0], 3, 'X'); o = bpy.data.objects.new(n, O[n]); bpy.context.scene.collection.objects.link(o); z = p[2] if p[2] is not None else -min((R @ v.co).z for v in O[n].vertices) + .001; o.matrix_world = Matrix.Translation((b[0] + p[0], b[1] + p[1], z)) @ R.to_4x4()
    q = R.to_quaternion(); LISTA.append(dict(coisa=n, dentro=p[2] is not None, pos_cm=[round(p[0] * 100, 1), round(-p[1] * 100, 1), round(z * 100, 1)], quat_xyzw=[round(-q.x, 4), round(q.y, 4), round(-q.z, 4), round(q.w, 4)]))
json.dump(LISTA, open('/tmp/w/saco/rasgado-coisas.json', 'w'))
if qual == 'grupo': camera((.12, -1.75, .62), (.04, .02, .21), 48, 5.6); tira(RAIZ + 'foto-grupo.jpg', 1600, 900, am)
if qual == 'perto': camera((.10, -.72, .48), (.02, .0, .24), 50, 5.6); tira(RAIZ + 'foto-de-perto.jpg', 1600, 900, am)
if qual == 'rasgo': camera((.50, -.78, .40), (.44, -.06, .10), 48, 5.6); tira(RAIZ + 'foto-rasgado.jpg', 1600, 900, am)
