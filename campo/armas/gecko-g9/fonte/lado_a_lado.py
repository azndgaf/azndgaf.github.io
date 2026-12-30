"""Prova de aprovação: a V9 na câmera e na luz da foto real (de lado, 10 cm de quadro). A foto real fica fora do GitHub.
uso: lado_a_lado.py saida.png skin:estado largura amostras [real.png] [vista]"""
import sys; from foto import *; from PIL import Image
sai, cod, W, N = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); real = sys.argv[5] if len(sys.argv) > 5 else ''; vista = sys.argv[6] if len(sys.argv) > 6 else 'lado'
V = dict(lado=((.0037, 0, -.0168), (0, 1, .0), .1012, .70), cima=((.0037, 0, -.004), (.10, .86, .50), .1012, .70), frente=((.058, 0, -.004), (.35, .90, .22), .085, .70), cabo=((-.045, 0, -.058), (0, 1, .05), .1012, .70))
C, d, larg, prop = V[vista]; o = abre(cod); C = Vector(C); d = Vector(d).normalized(); s = d.cross(Vector((0, 0, 1))).normalized(); u = s.cross(d)
w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; nt = w.node_tree; a = nt.nodes['Background']; a.inputs[0].default_value = (.95, .97, 1, 1); a.inputs[1].default_value = .14; lp = nt.nodes.new('ShaderNodeLightPath'); mx = nt.nodes.new('ShaderNodeMixShader'); b = nt.nodes.new('ShaderNodeBackground'); b.inputs[1].default_value = 30; nt.links.new(lp.outputs['Is Camera Ray'], mx.inputs[0]); nt.links.new(a.outputs[0], mx.inputs[1]); nt.links.new(b.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], nt.nodes['World Output'].inputs[0])
area(C + d * .62 + u * .30 - s * .10, C, 4.1, .55, .42); area(C + d * .30 + u * .60 + s * .30, C, 1.5, .60, .25, (1, .97, .93)); area(C + d * .35 - s * .62 - u * .02, C, .7, .20, .5)
c = bpy.data.cameras.new('c'); k = bpy.data.objects.new('c', c); bpy.context.collection.objects.link(k); D = .55; k.location = C + d * D; k.rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler(); c.sensor_fit = 'HORIZONTAL'; c.lens = 36 * D / larg; c.clip_start = .005; bpy.context.scene.camera = k
if vista == 'janela': [setattr(o[n], 'location', (-.036, 0, 0)) for n in ('ferrolho', 'mira_tras', 'mira_frente')]
render(sai, W, int(W * prop), N)
if real:
    L = 600; A = int(L * prop); a = Image.open(sai).convert('RGB').resize((L, A), Image.LANCZOS); b = Image.open(real).convert('RGB').resize((L, A), Image.LANCZOS); J = Image.new('RGB', (L * 2 + 10, A), 'white'); J.paste(a, (0, 0)); J.paste(b, (L + 10, 0)); J.save(sai.replace('.png', '_par.jpg'), quality=93)
