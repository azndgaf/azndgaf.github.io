# Quadros da simulação com a malha, a pele e as texturas que vão para o jogo. Uso: python3 quadros.py <cena> <pasta>
import sys; from cena import *; import coisas; from mathutils import Quaternion
qual, pasta = sys.argv[1:3]; os.makedirs(pasta, exist_ok=True); limpa(); G = {n: np.load(f'/tmp/w/saco/G_{n}.npy', allow_pickle=True).item() for n in DADOS}; fps = 24; extra = None
if qual == 'cai': S = [Saco('saco100', (-.62, 0, .10), .3), Saco('saco30', (-.05, 0, .10), 0), Saco('mercado', (.36, -.02, .10), 0), Saco('rasgado', (.80, 0, .10), 0)]; M = Mundo(S); T = 1.25; cam = ((.12, -2.35, .75), (.10, 0, .22), 45)
if qual == 'encosta': S = [Saco('saco30', (0, 0, 0), .3), Saco('saco100', (-.45, .12, 0), .5), Saco('saco30', (-.17, -.06, .52), 1.2, (.2, .1, 0)), Saco('mercado', (.24, -.10, .22), .5)]; M = Mundo(S); T = 1.9; cam = ((.05, -2.2, .85), (-.08, 0, .24), 45)
if qual == 'chute': S = [Saco('saco30', (-.55, 0, 0), .4)]; M = Mundo(S); T = 1.9; M.pe = dict(m=2.5, x=np.array([-1.25, .03, .09]), v=np.array([6., 0, .8]), t0=0, ate=.25); cam = ((0, -2.5, .85), (.0, 0, .16), 40)
if qual == 'carro': S = [Saco('saco30', (0, .03, 0), 0), Saco('saco100', (1.25, -.52, 0), 1.)]; M = Mundo(S); T = 1.75; M.roda = dict(lata=dict(frente=.81, y0=-.07, y1=1.55), x0=-1.35, v=15 / 3.6, y=.02, eixos=(0., -2.464)); cam = ((.35, -2.6, .85), (.30, .1, .22), 38)
chao('asfalto_velho' if qual == 'carro' else 'calcada_geo', molhado=.45, t=4. if qual == 'carro' else 3.2); luz(); camera(*cam); mats = {}; obs = []
for s in S: m = material(s.nome); obs.append(objeto(s.nome, G[s.nome], m)); s.mat = m
if qual == 'carro':
    bpy.ops.import_scene.gltf(filepath=RAIZ + '../../exporta/carros/tor-quintal-l1.glb'); novos = [o for o in bpy.context.selected_objects]; raiz = bpy.data.objects.new('carro', None); bpy.context.scene.collection.objects.link(raiz); raiz.rotation_euler = (0, 0, math.pi / 2)
    for o in novos:
        if o.parent is None: o.parent = raiz
    rodas = [o for o in novos if o.name.startswith('roda_')]; print([o.name for o in rodas]); rb = [(o, o.matrix_basis.copy()) for o in rodas]; CO = coisas.tudo(); feitas = {}
if qual == 'chute': bpy.ops.mesh.primitive_uv_sphere_add(radius=.055); pe = bpy.context.object; pe.scale = (1.9, .85, .75); m = bpy.data.materials.new('pe'); m.use_nodes = True; m.node_tree.nodes['Principled BSDF'].inputs[0].default_value = (.12, .05, .02, 1); pe.data.materials.append(m)
def quadro(M):
    k = round(M.t * fps)
    for s, o in zip(S, obs):
        V = pele(G[s.nome], s); V[:, 2] = np.maximum(V[:, 2], .0012); poe_v(o, V); s.mat.node_tree.nodes['amassa'].inputs['Scale'].default_value = .30 + 1.1 * s.a; s.mat.node_tree.nodes['rasgo'].inputs[1].default_value = .30 if s.estourou else 1.1
    if qual == 'chute': pe.location = M.pe['x']; pe.hide_render = M.t > .30
    if qual == 'carro':
        x = -1.35 + M.roda['v'] * M.t; sb = max([.028 * s.a for s in S[:1]]) * (abs(x) < .4 or abs(x - 2.464) < .4); raiz.location = (x - 1.232, .02 + .7285, sb)
        for o, b in rb: o.matrix_basis = b @ Matrix.Rotation(x / .288, 4, 'X')
        for i, c in enumerate(M.coisas):
            if i not in feitas: feitas[i] = bpy.data.objects.new(c['n'], CO[c['n']]); bpy.context.scene.collection.objects.link(feitas[i])
            o = feitas[i]; R = c['R']; W = np.array([v.co[:] for v in o.data.vertices]) @ R.T; o.matrix_world = Matrix.Translation((c['x'][0], c['x'][1], max(0, c['x'][2] - c['r']) - W[:, 2].min() + .001)) @ Matrix([list(r) for r in R]).to_4x4()
    tira(f'{pasta}/{k:03d}.jpg', 640, 360, 14)
import time; t = time.time(); M.roda_ate(T, 1 / fps, quadro); print(qual, 'feito', round(time.time() - t), 's')
