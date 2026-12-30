# Fotografa SÓ o que foi entregue. python3 prova_dentro.py PASTA SAIDA% LARGURA AMOSTRAS CAM,CAM   (HORA=dia|noite)
import os, sys, json; from g import BL; P = os.path.abspath(sys.argv[1]) + '/'; os.environ['LOJA_EM'] = P; sys.argv = [sys.argv[0]] + sys.argv[2:]; import camera_f, camera as C
J0 = json.load(open(P + 'loja.json')); CV = J0.get('cor_de_vertice', ['M_fa_ladrilho', 'M_fa_azulejo', 'M_fa_rejunte'])
C.CAM.update({
 'd_entrada': ((-.95, .75, 1.60), (.35, 7.6, 1.05), 20, 1.6, 8), 'd_porta': ((1.95, -.6, 1.62), (-.4, 5.2, .95), 19, 1.6, 8), 'd_caixa': ((.70, 7.55, 1.64), (-.9, 1.6, 1.0), 19, 1.6, 8),
 'd_2m': ((-2.55, 1.15, 1.45), (-1.75, 3.6, .72), 24, 1.6, 8), 'd_40': ((-2.18, 2.62, 1.06), (-1.74, 2.98, .92), 28, 1.6, 11), 'd_estante': ((-4.55, 2.6, 1.45), (-5.8, 4.6, 1.0), 24, 1.6, 8),
 'd_par20': ((-.40, 8.52, 1.93), (-.28, 8.80, 1.90), 30, 1.6, 11), 'd_par2m': ((-1.1, 6.9, 1.65), (-.95, 8.8, 1.95), 24, 1.6, 8), 'd_mad20': ((1.05, 6.22, .34), (1.20, 6.51, .23), 34, 1.6, 11), 'd_mad2m': ((1.6, 4.9, 1.2), (1.2, 6.5, .45), 28, 1.6, 8), 'd_banco': ((2.75, 2.15, .78), (3.3, 2.45, .42), 30, 1.6, 11),
 'd_ilha': ((2.35, 1.05, 1.5), (.95, 2.75, .55), 24, 1.6, 8), 'd_cad': ((-.35, 6.25, 1.5), (-1.4, 4.7, .55), 24, 1.6, 8), 'd_filtro': ((2.2, 3.0, 1.35), (3.3, 3.5, .75), 26, 1.6, 8), 'd_teto': ((2.6, 1.2, 1.5), (-1.0, 5.2, 2.7), 22, 1.6, 8), 'd_cestao': ((1.5, .35, 1.45), (2.35, 1.25, .6), 26, 1.6, 8), 'd_mole': ((-1.1, 5.7, 1.5), (.7, 6.0, .4), 24, 1.6, 8)})
t = open(BL + '/farmacia/prova.py').read(); a = t.index("    rf = {k: q"); b = t.index("    if 'aceso' in m.name")
t = t[:a] + "    fino(m, b)\n" + t[b:]; t = t.replace("m.name.split('_')[-1] in ('ladrilho', 'azulejo', 'rejunte')", 'm.name in CV').replace('os.path.dirname(os.path.abspath(__file__))', repr(BL + '/farmacia'))
def fino(m, b):      # relevo fino e fibra, somados perto da câmera, como no Detail Normal da Unreal
    import bpy; T = m.node_tree; N, L = T.nodes.new, T.links.new
    for r in J0['relevo_fino']:
        if m.name not in r['materiais']: continue
        nm = next(n for n in T.nodes if n.type == 'NORMAL_MAP'); o = nm.inputs['Color'].links[0].from_socket; ti = N('ShaderNodeTexImage'); ti.image = bpy.data.images.load(P + r['textura'], check_existing=True); ti.image.colorspace_settings.name = 'Non-Color'; mp = N('ShaderNodeMapping'); tc = N('ShaderNodeTexCoord')
        if r.get('uv_em_m'): mp.inputs[3].default_value = [q / r['repete_a_cada_m'] for q in r['uv_em_m']] + [1]; L(tc.outputs['UV'], mp.inputs[0])
        else: mp.inputs[3].default_value = [1 / r['repete_a_cada_m']] * 3; L(tc.outputs['Object'], mp.inputs[0]); ti.projection = 'BOX'; ti.projection_blend = .2
        L(mp.outputs[0], ti.inputs[0]); s = N('ShaderNodeVectorMath'); s.operation = 'SUBTRACT'; s.inputs[1].default_value = (.5, .5, 1.); L(ti.outputs[0], s.inputs[0]); k = N('ShaderNodeVectorMath'); k.operation = 'MULTIPLY'; f = r['forca'] * r.get('escala_da_inclinacao', 1); k.inputs[1].default_value = (f, f, 0); L(s.outputs[0], k.inputs[0]); ad = N('ShaderNodeVectorMath'); L(o, ad.inputs[0]); L(k.outputs[0], ad.inputs[1]); L(ad.outputs[0], nm.inputs['Color'])
        if r.get('textura_cor'):
            tf = N('ShaderNodeTexImage'); tf.image = bpy.data.images.load(P + r['textura_cor'], check_existing=True); tf.image.colorspace_settings.name = 'Non-Color'; L(mp.outputs[0], tf.inputs[0]); mr = N('ShaderNodeMapRange'); mr.inputs[3].default_value, mr.inputs[4].default_value = r['cor_de'], r['cor_a']; L(tf.outputs[0], mr.inputs[0]); s_ = b.inputs['Base Color']; x = N('ShaderNodeVectorMath'); x.operation = 'SCALE'; L(s_.links[0].from_socket, x.inputs[0]); L(mr.outputs[0], x.inputs['Scale']); L(x.outputs[0], s_)
exec(compile(t, 'prova', 'exec'))
