"""Foto de produto da V9 com a malha e as texturas do jogo. uso: foto.py saida.png skin:estado[+fita] vista largura amostras"""
import sys, os, math; R = os.path.abspath(os.path.dirname(__file__) + '/../..'); sys.path[:0] = [R + '/barros']
TMP = os.environ.get('G9_TMP', '/tmp/g9')
import bpy, numpy as np
from mathutils import Vector, Matrix
def mat(tex, base=None):
    base = base or TMP; m = bpy.data.materials.new(tex); nt = m.node_tree; b = nt.nodes['Principled BSDF']; L = nt.links
    def im(s, cs): n = nt.nodes.new('ShaderNodeTexImage'); n.image = bpy.data.images.load(f'{base}/T_v9_{tex}_{s}.jpg', check_existing=True); n.image.colorspace_settings.name = cs; n.interpolation = 'Cubic'; return n
    c, no, o = im('cor', 'sRGB'), im('normal', 'Non-Color'), im('orm', 'Non-Color'); s = nt.nodes.new('ShaderNodeSeparateColor'); L.new(o.outputs[0], s.inputs[0]); L.new(s.outputs[1], b.inputs['Roughness']); L.new(s.outputs[2], b.inputs['Metallic'])
    mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; mx.inputs[0].default_value = .5; L.new(c.outputs[0], mx.inputs[6]); g = nt.nodes.new('ShaderNodeCombineColor'); [L.new(s.outputs[0], g.inputs[i]) for i in range(3)]; L.new(g.outputs[0], mx.inputs[7]); L.new(mx.outputs[2], b.inputs['Base Color'])
    n = nt.nodes.new('ShaderNodeNormalMap'); L.new(no.outputs[0], n.inputs['Color']); L.new(n.outputs[0], b.inputs['Normal']); return m
def area(loc, alvo, e, sx, sy, cor=(1, 1, 1)):
    l = bpy.data.lights.new('a', 'AREA'); l.shape = 'RECTANGLE'; l.size = sx; l.size_y = sy; l.energy = e; l.color = cor; o = bpy.data.objects.new('a', l); bpy.context.collection.objects.link(o); o.location = loc; o.rotation_euler = (Vector(alvo) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); return o
def fundo(cam=(.42, .43, .44), luz=.35):
    w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; nt = w.node_tree; a = nt.nodes['Background']; a.inputs[0].default_value = (.9, .95, 1, 1); a.inputs[1].default_value = luz
    tc = nt.nodes.new('ShaderNodeTexCoord'); sx = nt.nodes.new('ShaderNodeSeparateXYZ'); cr = nt.nodes.new('ShaderNodeValToRGB'); mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value = -1; nt.links.new(tc.outputs['Generated'], sx.inputs[0]); nt.links.new(sx.outputs[2], mr.inputs[0]); nt.links.new(mr.outputs[0], cr.inputs[0]); nt.links.new(cr.outputs[0], a.inputs[0])   # ciclorama: chão escuro, horizonte claro, teto médio
    e = cr.color_ramp.elements; e[0].color = (.16, .17, .18, 1); e[1].color = (1.1, 1.15, 1.2, 1)
    for p, c in ((.40, .22), (.49, .30), (.53, 1.5), (.62, 1.0), (.78, .55)): q = e.new(p); q.color = (c * .95, c * .98, c, 1)
    lp = nt.nodes.new('ShaderNodeLightPath'); mx = nt.nodes.new('ShaderNodeMixShader'); b = nt.nodes.new('ShaderNodeBackground'); b.inputs[0].default_value = (*cam, 1); nt.links.new(lp.outputs['Is Camera Ray'], mx.inputs[0]); nt.links.new(a.outputs[0], mx.inputs[1]); nt.links.new(b.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], nt.nodes['World Output'].inputs[0])
def abre(cod): # carrega a malha do jogo com a skin; devolve os objetos por nome
    fita = cod.endswith('+fita'); a, e = cod.replace('+fita', '').split(':'); bpy.ops.wm.open_mainfile(filepath=TMP + '/malha.blend'); A, B = mat(f'{a}_{e}'), mat('fita'); o = {x.name: x for x in bpy.data.objects if x.type == 'MESH'}
    for n, x in o.items(): x.data.materials.clear(); x.data.materials.append(B if n == 'fita' else A)
    o['fita'].hide_render = not fita; o['estojo'].hide_render = True; o['latao'].location = o['ponta'].location = (-.031, 0, -.0034); return o
def luzes(C, d):
    d = Vector(d).normalized(); s = d.cross(Vector((0, 0, 1))).normalized(); u = s.cross(d); C = Vector(C)
    area(C+.6*(d*.35+u*1.0-s*.25), C, 15, .5, .18); area(C+.6*(d*.9+s*1.0+u*.15), C, 4.5, .35, .5); area(C+.6*(-d*.6-s*.9+u*.6), C, 11, .15, .5); area(C+.7*(d*.8-s*.6-u*.5), C, 1.6, .5, .4)
def render(saida, W, A, N):
    s = bpy.context.scene; s.render.engine = 'CYCLES'; s.cycles.samples = N; s.cycles.use_denoising = True; s.render.resolution_x = W; s.render.resolution_y = A; s.view_settings.view_transform = 'AgX'; s.view_settings.look = 'AgX - Medium High Contrast'; s.render.image_settings.file_format = 'PNG'; s.render.filepath = saida; bpy.ops.render.render(write_still=True)
VIS = dict(esq=((.006, 0, -.044), (0, 1, 0), .215), dir=((.006, 0, -.044), (0, -1, 0), .215), tq=((.006, 0, -.044), (.62, .74, .30), .215), tqd=((.006, 0, -.044), (.55, -.76, .34), .215),
  perto=((.050, .012, .000), (.18, .96, .30), .115), cabo=((-.045, .012, -.062), (-.25, .95, .12), .115), tras=((-.045, 0, -.004), (-.62, .66, .42), .125), base=((-.055, 0, -.095), (-.1, .55, -.83), .10), janela=((-.005, -.012, .004), (.10, -.86, .5), .10))
if __name__ == '__main__':
    saida, cod, vista, W, N = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5]); o = abre(cod); C, d, larg = VIS[vista]; fundo(); luzes(C, d); d = Vector(d).normalized(); C = Vector(C)
    c = bpy.data.cameras.new('c'); k = bpy.data.objects.new('c', c); bpy.context.collection.objects.link(k); D = .75 if larg > .15 else .34; k.location = C + d * D; k.rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler(); c.sensor_fit = 'HORIZONTAL'; c.lens = 36 * D / larg; c.clip_start = .005; bpy.context.scene.camera = k
    if D < .5: c.dof.use_dof = True; c.dof.focus_distance = D - .006; c.dof.aperture_fstop = 22
    if vista == 'janela': [setattr(o[n], 'location', (-.036, 0, 0)) for n in ('ferrolho', 'mira_tras', 'mira_frente')]
    render(saida, W, int(W * .70), N)
