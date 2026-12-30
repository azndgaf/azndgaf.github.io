# A prova da rua: monta a noite de chuva só com o que vai para a Unreal. python3 prova_rua.py CENA.blend [sorteio] [pula] [perto] [barro]
import sys, os, json, math, random; AQ = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [AQ, AQ + '/..']; import bpy, numpy as np; from mathutils import Vector, Quaternion, Matrix; import camera as CC; from camera import luzes, ajusta, CAM
U = os.path.normpath(AQ + '/../../../unreal') + '/'; Q = U + 'prontos/quitanda/'; ATE = int(os.environ.get('ATE', 1)); RS = [U + 'prontos/' + k + '/' for k in ('rua', 'rua-hotel', 'rua-cantina', 'rua-padaria', 'rua-trinca', 'rua-trapo')[:ATE]]; R_ = RS[0]; bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; J = json.load(open(Q + 'loja.json')); JS = [json.load(open(q + 'rua.json')) for q in RS]; JR = JS[0]; V = lambda p: Vector((p[0], -p[2], p[1])); barro = 'barro' in sys.argv; sem_loja = 'semloja' in sys.argv
def imp(f): a = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=os.path.normpath(f)); return [o for o in bpy.data.objects if o not in a]
SA, CAMS = sys.argv[1], [a for a in sys.argv[2:] if a == 'sorteio']
for f in ('40_chao', '40_pintura', '40_rua', '40_predios', '40_fundos'): imp(U + f'exporta/obra/{f}.gltf')
bpy.data.objects.remove(bpy.data.objects['lote_004']); imp(U + 'exporta/loja/quitanda/fachada.gltf')
for J_ in JS:
    for l in J_['troca']['some'].values(): [bpy.data.objects.remove(bpy.data.objects[n]) for n in l if n in bpy.data.objects]
for f in sorted(os.listdir(R_)):
    if f.startswith('vizinho') and f.endswith('.gltf'): imp(R_ + f)
velhos = {m.name for m in bpy.data.materials}
for m in bpy.data.materials:      # o que já existia: cor de vértice vezes textura, letreiro aceso, chão molhado pela receita
    T = m.node_tree; b = T and next((n for n in T.nodes if n.type == 'BSDF_PRINCIPLED'), None)
    if not b or m.name.startswith('M_q_'): continue
    s = b.inputs['Base Color']; c = T.nodes.new('ShaderNodeVertexColor'); x = T.nodes.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; x.inputs[0].default_value = 1; x.inputs[6].default_value = s.default_value; s.is_linked and T.links.new(s.links[0].from_socket, x.inputs[6]); T.links.new(c.outputs['Color'], x.inputs[7]); T.links.new(x.outputs[2], s)
    if m.name.startswith(('M_pista', 'M_calcada', 'M_granito', 'M_concreto')): T.links.remove(b.inputs['Roughness'].links[0]) if b.inputs['Roughness'].is_linked else 0; b.inputs['Roughness'].default_value = .13 if 'pista' in m.name else .28; [setattr(n.inputs[0], 'default_value', 2.6) for n in T.nodes if n.type == 'NORMAL_MAP' and 'pista' in m.name]; y = T.nodes.new('ShaderNodeMix'); y.data_type = 'RGBA'; y.blend_type = 'MULTIPLY'; y.inputs[0].default_value = 1; y.name = 'MOLHA_Y'; y.inputs[7].default_value = (.5, .5, .5, 1); T.links.new(x.outputs[2], y.inputs[6]); T.links.new(y.outputs[2], s)
    if m.name.startswith(('M_letreiro', 'M_luminoso')) or m.name.endswith('_acesa') or m.name.startswith('M_luz'): T.links.new(x.outputs[2], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = {'M_let': 1.4, 'M_lum': 1.4, 'M_luz': 3.}.get(m.name[:5], .3)
# o resto da rua, fora dos 8 m, com a receita do molhado (exporta/materiais/RECEITA.md, conta de prova-chao.py)
modo = 'grao'
def chao(tex,esc,cx,rx,nf,poca):
    m = bpy.data.materials.new('R_' + tex); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; N=nt.nodes.new; L=nt.links.new
    g=N('ShaderNodeNewGeometry'); 
    def t(f,e,cs='Non-Color',rot=0):
        mp=N('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1/e,)*3; mp.inputs['Rotation'].default_value=(0,0,rot); L(g.outputs['Position'],mp.inputs[0]); i=N('ShaderNodeTexImage'); i.image=bpy.data.images.load(U + 'exporta/materiais/' + f,check_existing=True); i.image.colorspace_settings.name=cs; L(mp.outputs[0],i.inputs[0]); return i.outputs[0]
    def mm(op,a,c,d=None):
        n=N('ShaderNodeMath'); n.operation=op
        for k,v in enumerate((a,c)+((d,) if d is not None else ())):
            if isinstance(v,(int,float)): n.inputs[k].default_value=v
            else: L(v,n.inputs[k])
        return n.outputs[0]
    def mr(v,a,c,d=0,e=1):
        n=N('ShaderNodeMapRange'); n.interpolation_type='SMOOTHSTEP'; L(v,n.inputs[0]); n.inputs[1].default_value=a; n.inputs[2].default_value=c; n.inputs[3].default_value=d; n.inputs[4].default_value=e; return n.outputs[0]
    cor=t(f'T_{tex}_cor.jpg',esc,'sRGB'); orm=N('ShaderNodeSeparateColor'); L(t(f'T_{tex}_orm.jpg',esc),orm.inputs[0]); h=t(f'T_{tex}_altura.jpg',esc)
    p=mm('ADD',mm('MULTIPLY',mm('ADD',t('M_poca.jpg',12),mm('SUBTRACT',t('M_poca.jpg',17.3,rot=.65),1)),.72),.5); fundo=mm('ADD',p,mm('MULTIPLY',mm('SUBTRACT',.5,h),.12)); a=mr(fundo,1-poca-(.10 if modo.startswith('grao') else 0),1-poca+(.22 if modo.startswith('grao') else .07)) if poca>0 else None
    v=N('ShaderNodeVectorMath'); v.operation='SCALE'; L(cor,v.inputs[0]); v.inputs[3].default_value=cx
    L(v.outputs[0],b.inputs['Base Color']); r=mm('MULTIPLY',orm.outputs[1],rx)
    n=N('ShaderNodeNormalMap'); n.inputs[0].default_value=nf; L(t(f'T_{tex}_normal.jpg',esc),n.inputs[1])
    if tex=='asfalto_velho':
        n2=N('ShaderNodeNormalMap'); n2.inputs[0].default_value=nf; L(t('T_brita_detalhe_normal.jpg',.6),n2.inputs[1]); ad=N('ShaderNodeVectorMath'); ad.operation='ADD'; L(n.outputs[0],ad.inputs[0]); L(n2.outputs[0],ad.inputs[1]); no=N('ShaderNodeVectorMath'); no.operation='NORMALIZE'; L(ad.outputs[0],no.inputs[0]); nn=no.outputs[0]
    else: nn=n.outputs[0]
    if a is not None:
        x=N('ShaderNodeMix'); L(a,x.inputs[0]); L(r,x.inputs[2]); x.inputs[3].default_value=.04; r=x.outputs[0]
        y=N('ShaderNodeMix'); y.data_type='VECTOR'; L(mm('MULTIPLY',a,.96),y.inputs[0]); L(nn,y.inputs[4]); 
        if modo.startswith('grao'):
            vo=N('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value=9; L(g.outputs['Position'],vo.inputs['Vector']); w=mm('SINE',mm('MULTIPLY',vo.outputs['Distance'],150),0); at=mr(vo.outputs['Distance'],.0,.055,1,0); bu=N('ShaderNodeBump'); bu.inputs['Strength'].default_value=.5; bu.inputs['Distance'].default_value=.0016; L(mm('MULTIPLY',w,at),bu.inputs['Height']); L(bu.outputs[0],y.inputs[5])
        else: L(g.outputs['Normal'],y.inputs[5]); nn=y.outputs[1]
    L(r,b.inputs['Roughness']); L(nn,b.inputs['Normal']); return m

RP, RC = chao('asfalto_velho', 3, .5, .15, 2.6, .12), chao('cimento_gasto', 3, .5, .17, 2.6, .07)
MS = []
for q, J_ in zip(RS, JS):
    MS.append({})
    for f in J_['troca']['entra']: MS[-1].update({o.name.split('.0')[0]: o for o in imp(q + f + '.gltf')})
for me in bpy.data.meshes:
    for i, m in enumerate(me.materials):
        if m and m.name.startswith('M_pista'): me.materials[i] = RP
        elif m and m.name.startswith('M_calcada'): me.materials[i] = RC
M = {}
def poe(o0, u): o = bpy.data.objects.new(o0.name + '_i', o0.data); S.collection.objects.link(o); q = u['quat']; A = Matrix.Translation(V(u['pos'])) @ Quaternion((q[3], q[0], -q[2], q[1])).to_matrix().to_4x4() @ Matrix.Scale(u['esc'], 4); o.matrix_world = A @ (Matrix() if o0.get('raiz') else o0.matrix_world); return o
if not sem_loja:
    for f in ('casca_reboco', 'casca_chao', 'casca_azulejo', 'casca_estoque', 'moveis', 'mexem'): imp(Q + f + '.gltf')
PULA = 'pula' in sys.argv      # do meio da rua a estante fica atrás da porta de aço: não carrega
if PULA: J['soltos'] = [s for s in J['soltos'] if 'mercearia' not in s['arquivo']]
for f in sorted({s['arquivo'] for s in J['soltos']}): n = imp(Q + f); M.update({o.name: o for o in n})
PERTO = 'perto' in sys.argv      # só a mercadoria da vitrine, quando a câmera está na calçada
VT = (lambda p: ((np.array(p) - VO) @ VR)[2] - 8.7) if 0 else None
if not sem_loja: [poe(M[s['malha']], u) for s in J['soltos'] for u in s['unidades'] if not PERTO or u['pos'][0] < 7.9]
esconde = list(M.values())
for J_, MQ in zip(JS, MS):
    for s in J_['soltos']: esconde.append(MQ[s['malha']]); [poe(MQ[s['malha']], u) for u in s['unidades']]
CA_ = {}
for s in [s for J_ in JS for s in J_['de_fora']]:
    a = os.path.normpath(R_ + s['arquivo'])
    if 'quitanda' in a: l = [M[s['malha']]]
    else:
        if a not in CA_: CA_[a] = [o for o in imp(a) if o.type == 'MESH']; esconde += CA_[a]; bpy.context.view_layer.update()
        l = CA_[a]
    [poe(o, u) for u in s['unidades'] for o in l]
[setattr(o, 'hide_render', True) for o in esconde]
# a conta do molhado, igual à do LEIA.md: a textura é seca; um número (MOLHADO, 0 a 1) molha tudo
CONTA = {'asfalto': (.50, .16, 0., 1.), 'calcada': (.58, .36, 0., 1.), 'parede': (.66, .74, .26, 1.), 'azulejo': (.90, .60, .10, 1.), 'porta': (.80, .76, .14, 1.)}      # cor x, aspereza x, aspereza do filete, tinta fria
def molha(m, tk, PT):
    T = m.node_tree; b = next(n for n in T.nodes if n.type == 'BSDF_PRINCIPLED'); k = m.name.split('.')[0].split('_')[-1]; N, L = T.nodes.new, T.links.new; v = N('ShaderNodeValue'); v.name = 'MOLHADO'; v.outputs[0].default_value = 1.; W = v.outputs[0]
    if k in ('letreiro', 'placa', 'vidro', 'chama', 'globo', 'vela', 'dentro', 'vitrine', 'mercadoria'): return
    def mt(op, a, b_, c=None):
        n = N('ShaderNodeMath'); n.operation = op
        for i, q in enumerate((a, b_) + ((c,) if c is not None else ())): L(q, n.inputs[i]) if hasattr(q, 'node') else setattr(n.inputs[i], 'default_value', q)
        return n.outputs[0]
    lerp = lambda a, b_, f: mt('ADD', mt('MULTIPLY', a, mt('SUBTRACT', 1., f)), mt('MULTIPLY', b_, f)); kc, kr, rf, _ = CONTA.get(k, (.92, .75, 0., 1.) if k == 'esmalte' else (.80, .62, 0., 1.)); G = A = None
    arq = PT + {'asfalto': f'M_{tk}_agua_asfalto.png', 'calcada': f'M_{tk}_agua_calcada.png'}.get(k, f'M_{tk}_molhado_{k}.png')
    if k in CONTA and os.path.exists(arq):
        i = N('ShaderNodeTexImage'); i.image = bpy.data.images.load(arq, check_existing=True); i.image.colorspace_settings.name = 'Non-Color'; uv = N('ShaderNodeUVMap'); L(uv.outputs[0], i.inputs[0]); s = N('ShaderNodeSeparateColor'); L(i.outputs[0], s.inputs[0]); R_c, G_c, B_c = s.outputs; exp = {'asfalto': 1., 'calcada': B_c}.get(k, R_c); G = G_c; A = mt('MULTIPLY', W, R_c) if k in ('asfalto', 'calcada') else None
    else:      # peça: molha o que olha para cima e um pouco do resto
        g_ = N('ShaderNodeNewGeometry'); s = N('ShaderNodeSeparateXYZ'); L(g_.outputs['Normal'], s.inputs[0]); exp = 0. if k in ('carta', 'vitrine') else mt('MAXIMUM', mt('MULTIPLY_ADD', s.outputs[2], .6, .4), .15)      # pão, papel e lousa ficam debaixo da marquise
    if k in ('pedra', 'ferro', 'solto', 'carta', 'vitrine', 'calcada') and os.path.exists(PT + 'M_padaria_risco.png'):      # risco de uso, a cada 25 cm, some entre 0,8 e 2,5 m
        cx = N('ShaderNodeTexCoord'); mp_ = N('ShaderNodeVectorMath'); mp_.operation = 'SCALE'; mp_.inputs[3].default_value = 4.; ge = N('ShaderNodeNewGeometry'); L(ge.outputs['Position'], mp_.inputs[0]); ims = []
        for f_ in (PT + 'M_padaria_risco.png', '/tmp/r/t4/risco_altura.png'): q_ = N('ShaderNodeTexImage'); q_.image = bpy.data.images.load(f_, check_existing=True); q_.image.colorspace_settings.name = 'Non-Color'; q_.projection = 'BOX'; q_.projection_blend = .2; L(mp_.outputs[0], q_.inputs[0]); ims.append(q_)
        cd_ = N('ShaderNodeCameraData'); fa = N('ShaderNodeMapRange'); L(cd_.outputs['View Distance'], fa.inputs[0]); [setattr(fa.inputs[i], 'default_value', v_) for i, v_ in ((1, .8), (2, 2.5), (3, 1.), (4, 0.))]; bu = N('ShaderNodeBump'); bu.inputs['Distance'].default_value = .0006 if k != 'calcada' else .0010; L(fa.outputs[0], bu.inputs['Strength']); L(ims[1].outputs[0], bu.inputs['Height']); nn = b.inputs['Normal']; nn.is_linked and L(nn.links[0].from_socket, bu.inputs['Normal']); k != 'calcada' and L(bu.outputs[0], nn); sg = N('ShaderNodeSeparateColor'); L(ims[0].outputs[0], sg.inputs[0]); oo = b.inputs['Roughness']; so = mt('ADD', oo.links[0].from_socket if oo.is_linked else oo.default_value, mt('MULTIPLY', mt('MULTIPLY', sg.outputs[1], fa.outputs[0]), .32)); L(so, oo)
    w = mt('MULTIPLY', W, exp); c = b.inputs['Base Color']; o_ = b.inputs['Roughness']; fria = (.965, 1., 1.044) if k in ('asfalto', 'calcada', 'parede') else (1, 1, 1)
    if c.is_linked: x = N('ShaderNodeMix'); x.data_type = 'RGBA'; L(w, x.inputs[0]); x.inputs[6].default_value = (1, 1, 1, 1); x.inputs[7].default_value = (*[kc * q for q in fria], 1); y = N('ShaderNodeMix'); y.data_type = 'RGBA'; y.blend_type = 'MULTIPLY'; y.inputs[0].default_value = 1; L(c.links[0].from_socket, y.inputs[6]); L(x.outputs[2], y.inputs[7]); L(y.outputs[2], c)
    r0 = o_.links[0].from_socket if o_.is_linked else o_.default_value; r1 = lerp(r0, mt('MULTIPLY', r0, kr), w)
    if rf and G is not None: r1 = lerp(r1, rf, mt('MULTIPLY', mt('MULTIPLY', W, G), .8))
    if A is not None: r1 = lerp(r1, .035, A)
    L(r1, o_)
    if A is not None:      # onde há água a normal deita; na sarjeta entra a da água correndo
        nm = next(n for n in T.nodes if n.type == 'NORMAL_MAP'); g_ = N('ShaderNodeNewGeometry'); alvo = g_.outputs['Normal']
        if k == 'asfalto': mp = N('ShaderNodeVectorMath'); mp.operation = 'MULTIPLY'; L(uv.outputs[0], mp.inputs[0]); mp.inputs[1].default_value = (8., 5.12 / .35, 1); ti = N('ShaderNodeTexImage'); ti.image = bpy.data.images.load(R_ + 'T_rua_agua_corre_normal.jpg', check_existing=True); ti.image.colorspace_settings.name = 'Non-Color'; L(mp.outputs[0], ti.inputs[0]); kn = N('ShaderNodeNormalMap'); L(ti.outputs[0], kn.inputs[1]); L(G, kn.inputs[0]); alvo = kn.outputs[0]
        z = N('ShaderNodeMix'); z.data_type = 'VECTOR'; z.name = 'N_AGUA'; L(A, z.inputs[0]); L(nm.outputs[0], z.inputs[4]); L(alvo, z.inputs[5]); fim_ = N('ShaderNodeVectorMath'); fim_.operation = 'NORMALIZE'; z.name = 'N_MIX'; L(z.outputs[1], fim_.inputs[0]); fim_.name = 'N_AGUA'; m['NORMAL_AGUA'] = 1
for m in bpy.data.materials:
    T = m.node_tree; b = T and next((n for n in T.nodes if n.type == 'BSDF_PRINCIPLED'), None)
    if not b: continue
    cv = m.name.startswith(('M_qt_azulejo',)) or m.name.split('.')[0].endswith(('_pelo', '_esmalte')) or (False,)[0] or m.name.startswith(('_nada_',)) or (m.name not in velhos and not m.name.startswith('M_'))
    if cv and not any(n.type in ('VERTEX_COLOR', 'ATTRIBUTE') for n in T.nodes): s = b.inputs['Base Color']; c = T.nodes.new('ShaderNodeVertexColor'); x = T.nodes.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; x.inputs[0].default_value = 1; x.inputs[6].default_value = s.default_value; s.is_linked and T.links.new(s.links[0].from_socket, x.inputs[6]); T.links.new(c.outputs['Color'], x.inputs[7]); T.links.new(x.outputs[2], s)
    if 'vidro_vitrine' in m.name:
        im = next(n for n in T.nodes if n.type == 'TEX_IMAGE').image; T.nodes.clear(); N = T.nodes.new; o = N('ShaderNodeOutputMaterial'); g = N('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value = .02; t = N('ShaderNodeBsdfTransparent'); t.inputs[0].default_value = (.95, .98, .97, 1); f = N('ShaderNodeFresnel'); f.inputs[0].default_value = 1.25; k = N('ShaderNodeMixShader'); L = T.links.new; L(f.outputs[0], k.inputs[0]); L(t.outputs[0], k.inputs[1]); L(g.outputs[0], k.inputs[2]); d = N('ShaderNodeBsdfDiffuse'); d.inputs[0].default_value = (.6, .6, .58, 1); e = N('ShaderNodeMixShader'); i = N('ShaderNodeTexImage'); i.image = im; mm = N('ShaderNodeMath'); mm.operation = 'MULTIPLY'; mm.inputs[1].default_value = .35; L(i.outputs[1], mm.inputs[0]); L(mm.outputs[0], e.inputs[0]); L(k.outputs[0], e.inputs[1]); L(d.outputs[0], e.inputs[2]); L(e.outputs[0], o.inputs[0])
    if 'M_qt_aceso' in m.name or 'M_q' in m.name and 'aceso' in m.name: b.inputs['Emission Strength'].default_value = 26 if m.name.split('aceso_')[1][:4] in ('banc', 'ilha', 'vitr', 'esto') else 12
    if m.get('forca'): b.inputs['Emission Strength'].default_value = m['forca']
    if m.name.endswith('_vidro') and 'emissive' in m.name: pass
    if m.name.split('.')[0].endswith(('_letreiro', '_placa', '_vidro')) and b.inputs['Emission Color'].is_linked: b.inputs['Emission Strength'].default_value = float(os.environ.get('LET', 1.5))
    if m.name.split('.')[0].endswith('_toldo'):      # lona: a luz de dentro passa
        s = b.inputs['Base Color'].links[0].from_socket; tr = T.nodes.new('ShaderNodeBsdfTranslucent'); mx = T.nodes.new('ShaderNodeMixShader'); mx.inputs[0].default_value = .30; T.links.new(s, tr.inputs[0]); o = next(n for n in T.nodes if n.type == 'OUTPUT_MATERIAL'); T.links.new(b.outputs[0], mx.inputs[1]); T.links.new(tr.outputs[0], mx.inputs[2]); T.links.new(mx.outputs[0], o.inputs[0])
    TKS = ('rua', 'hotel', 'cantina', 'padaria', 'trinca', 'trapo'); tk = [k for k in TKS if m.name.startswith('M_' + k + '_')]; molha(m, tk[0], RS[TKS.index(tk[0])]) if tk else None
    if tk and m.name.split('.')[0].endswith(('_asfalto', '_calcada')):
        PT = RS[TKS.index(tk[0])]; tk = tk[0]      # anel de pingo onde há água, com o atlas da pasta chuva
        N, L = T.nodes.new, T.links.new; uv = N('ShaderNodeUVMap'); sp = N('ShaderNodeSeparateXYZ'); L(uv.outputs[0], sp.inputs[0]); nm = next(n for n in T.nodes if n.type == 'NORMAL_MAP'); dim = (8., 5.12) if 'asf' in m.name else (8., 1.46); ns = []
        for esc_, qx, qy, gx in ((1., 1, 2, 0.), (1.4, 3, 1, .37)):
            c = N('ShaderNodeCombineXYZ')
            for i, q0 in ((0, qx), (1, qy)): a = N('ShaderNodeMath'); a.operation = 'MULTIPLY_ADD'; L(sp.outputs[i], a.inputs[0]); a.inputs[1].default_value = dim[i] / esc_; a.inputs[2].default_value = gx * (i + 1); f = N('ShaderNodeMath'); f.operation = 'FRACT'; L(a.outputs[0], f.inputs[0]); z = N('ShaderNodeMath'); z.operation = 'MULTIPLY_ADD'; L(f.outputs[0], z.inputs[0]); z.inputs[1].default_value = .25; z.inputs[2].default_value = q0 * .25; L(z.outputs[0], c.inputs[i])
            i = N('ShaderNodeTexImage'); i.image = bpy.data.images.load(U + 'prontos/chuva/T_pingo_normal_4x4.png', check_existing=True); i.image.colorspace_settings.name = 'Non-Color'; L(c.outputs[0], i.inputs[0]); k = N('ShaderNodeNormalMap'); k.inputs[0].default_value = 1.; L(i.outputs[0], k.inputs[1]); ns.append(k.outputs[0])
        w = N('ShaderNodeTexImage'); w.image = bpy.data.images.load(PT + f'M_{tk}_agua_' + ('asfalto.png' if 'asf' in m.name else 'calcada.png')); w.image.colorspace_settings.name = 'Non-Color'; L(uv.outputs[0], w.inputs[0]); sc = N('ShaderNodeSeparateColor'); L(w.outputs[0], sc.inputs[0]); ad = N('ShaderNodeVectorMath'); ad.operation = 'ADD'; L(ns[0], ad.inputs[0]); L(ns[1], ad.inputs[1]); sb = N('ShaderNodeVectorMath'); sb.operation = 'SCALE'; L(ad.outputs[0], sb.inputs[0]); fc = N('ShaderNodeMath'); fc.operation = 'MULTIPLY_ADD'; L(sc.outputs[0], fc.inputs[0]); fc.inputs[1].default_value = .55; fc.inputs[2].default_value = .06; fw = N('ShaderNodeMath'); fw.operation = 'MULTIPLY'; L(fc.outputs[0], fw.inputs[0]); L(next(q for q in T.nodes if q.name == 'MOLHADO').outputs[0], fw.inputs[1]); L(fw.outputs[0], sb.inputs[3]); a2 = N('ShaderNodeVectorMath'); a2.operation = 'ADD'; L(T.nodes['N_AGUA'].outputs[0], a2.inputs[0]); L(sb.outputs[0], a2.inputs[1]); ult = a2.outputs[0]
        if 'asf' in m.name:      # de perto (some entre 1,2 e 3,5 m): a pedrinha da T_brita_detalhe, a cada 0,60 m, fora da água
            mp = N('ShaderNodeVectorMath'); mp.operation = 'MULTIPLY'; L(uv.outputs[0], mp.inputs[0]); mp.inputs[1].default_value = (8 / .6, 5.12 / .6, 1); bi = N('ShaderNodeTexImage'); bi.image = bpy.data.images.load(U + 'exporta/materiais/T_brita_detalhe_normal.jpg'); bi.image.name = 'T_rua_brita'; bi.image.colorspace_settings.name = 'Non-Color'; L(mp.outputs[0], bi.inputs[0]); bn = N('ShaderNodeNormalMap'); bn.inputs[0].default_value = 1.6; L(bi.outputs[0], bn.inputs[1]); cd = N('ShaderNodeCameraData'); mr = N('ShaderNodeMapRange'); L(cd.outputs['View Distance'], mr.inputs[0]); [setattr(mr.inputs[k], 'default_value', v) for k, v in ((1, 1.2), (2, 3.5), (3, 1.5), (4, 0.))]; se = N('ShaderNodeMath'); se.operation = 'SUBTRACT'; se.inputs[0].default_value = 1; L(sc.outputs[0], se.inputs[1]); mu = N('ShaderNodeMath'); mu.operation = 'MULTIPLY'; L(mr.outputs[0], mu.inputs[0]); L(se.outputs[0], mu.inputs[1]); s3 = N('ShaderNodeVectorMath'); s3.operation = 'SCALE'; L(bn.outputs[0], s3.inputs[0]); L(mu.outputs[0], s3.inputs[3]); a3 = N('ShaderNodeVectorMath'); a3.operation = 'ADD'; L(ult, a3.inputs[0]); L(s3.outputs[0], a3.inputs[1]); ult = a3.outputs[0]
        no = N('ShaderNodeVectorMath'); no.operation = 'NORMALIZE'; L(ult, no.inputs[0]); L(no.outputs[0], b.inputs['Normal'])
[setattr(o, 'visible_shadow', False) for o in bpy.data.objects if o.name.startswith(('aceso', 'vidro_porta_gel'))]
for p in J['portas']:
    if p['objeto'] in bpy.data.objects and (p.get('aberta_no_inicio_graus') or p['objeto'] in ('porta_rua', 'vidro_porta')): o = bpy.data.objects[p['objeto']]; o.rotation_mode = 'XYZ'; o.rotation_euler.z += math.radians(p.get('aberta_no_inicio_graus') or p['abre_graus'])
if 'vidro_porta' in bpy.data.objects: a, d = bpy.data.objects['vidro_porta'], bpy.data.objects['porta_rua']; pv = V(next(p for p in J['portas'] if p['objeto'] == 'porta_rua')['pivo']); m = Matrix.Translation(pv) @ Matrix.Rotation(math.radians(88), 4, 'Z') @ Matrix.Translation(-pv); a.matrix_world = m @ a.matrix_world if not any(p['objeto'] == 'vidro_porta' for p in J['portas']) else a.matrix_world
QS = int(os.environ.get('QS', 2048)); [o.name for o in S.objects]
for i in bpy.data.images:      # só para caber na memória desta máquina: loja e coisas de fora em tamanho menor
    meu = any(k in i.name for k in ('T_rua', 'T_hotel', 'T_cantina', 'T_padaria', 'T_trinca', 'T_trapo')); lim = QS if 'T_qt_' in i.name else 4096 if meu else 1024
    if max(i.size) > lim and 'pingo' not in i.name: f_ = lim / max(i.size); (i.scale(int(i.size[0] * f_), int(i.size[1] * f_)), i.pack()) if not meu else None
[bpy.data.objects.remove(o) for o in list(S.objects) if o.type == 'MESH' and o.hide_render]; bpy.data.orphans_purge(do_recursive=True); S.render.use_simplify = True; S.cycles.texture_limit_render = os.environ.get('LIM', 'OFF'); import resource; print('MEM', resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6, sorted([(round(i.size[0] * i.size[1] * 4 / 1e6), i.name) for i in bpy.data.images], reverse=True)[:12], open('/proc/self/statm').read().split()[1], flush=True)
# ------------------------------------------------ luz
F = next(l for l in json.load(open(U + 'exporta/obra/dados/quadra1-lojas.json'))['lojas'] if l['id'] == 'o2:2'); ry = lambda a: np.array([[np.cos(a), 0, np.sin(a)], [0, 1, 0], [-np.sin(a), 0, np.cos(a)]]); RL = ry(F['giro']) @ ry(np.pi); LO = np.array(F['origem']) - [570., 0, 20] + ry(F['giro']) @ np.array([3., 0, -.36]); pos = lambda p: V(LO + RL @ np.array([5.85 - p[0], p[2], p[1] + 8.70]))
COR = {2700: (1, .70, .42), 2400: (1, .64, .34), 4100: (.82, 1., .89), 6500: (.66, .84, 1.)}; LL = []
for l in J['luzes']: p = np.array(l['pos']); q = RL.T @ (p - LO); LL.append(dict(nome=l['nome'], tipo=l['unreal']['tipo'], p=(5.85 - q[0], q[2] - 8.70, q[1]), lm=l['lumens'], cor=COR[l['kelvin']], raio=.024, tam=[x / 100 for x in l['unreal'].get('tamanho_cm', [])]))
luzes(S, LL, .052 * float(os.environ.get('LOJA', 1.)), pos)
def rede(o, p, a): o.location = pos(p); o.rotation_euler = (pos(a) - pos(p)).to_track_quat('-Z', 'Y').to_euler(); S.collection.objects.link(o)
def area(nome, p, a, w, h, e, c): d = bpy.data.lights.new(nome, 'AREA'); d.shape = 'RECTANGLE'; d.size, d.size_y = w, h; d.energy = e; d.color = c; rede(bpy.data.objects.new(nome, d), p, a)
def spot(nome, p, a, e, c, ang, r, bl=.6): d = bpy.data.lights.new(nome, 'SPOT'); d.energy = e; d.color = c; d.spot_size = math.radians(ang); d.spot_blend = bl; d.shadow_soft_size = r; rede(bpy.data.objects.new(nome, d), p, a)
KP = float(os.environ.get('POSTE', 1.)); area('letreiro', (2.85, -9.40, 3.25), (2.85, -13.5, .4), 3.4, .66, 76, (1, .92, .72)); LZ = json.load(open(U + 'exporta/obra/luzes.json')); inv = lambda p: (lambda q: (5.85 - q[0], q[2] - 8.70, q[1]))(RL.T @ (np.array(p[:3]) - LO))
for i, p in enumerate(LZ['postes']): q = inv(p); s = -1 if q[1] > -12 else 1; spot('poste', q, (q[0], q[1] + s * 2.2, q[2] - 8), 1700 * KP, (.94, 1, 1.01) if i % 6 else (1, .74, .50), 150, .12)
rd = random.Random(4)
def mat_e(n_, c, e): m = bpy.data.materials.new(n_); m.use_nodes = True; b = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); b.inputs['Emission Color'].default_value = (*c, 1); b.inputs['Emission Strength'].default_value = e; return m
for p in LZ['postes']: bpy.ops.mesh.primitive_uv_sphere_add(segments=12, ring_count=6, radius=.10, location=V(p[:3]) + Vector((0, 0, .1))); bpy.context.object.data.materials.append(bpy.data.materials.get('led_') or mat_e('led_', (1, .9, .75), 80)); bpy.context.object.visible_shadow = False
for p in LZ['vitrines']:
    q = inv(p)
    if -30 < q[0] < 75 and not (-1.5 < q[0] < 7 and q[1] > -12) and rd.random() < .7: area('vitrine', q, (q[0], -15.5, q[2] - 1.), min(p[3] if len(p) > 3 else 2, 4), .8, 34 * KP, rd.choice([(1, .92, .80), (.82, .95, 1), (.86, 1, .96), (1, .30, .24), (.9, .97, 1), (.45, .66, 1)]))
for y, cx_, s_ in ((-13.1, -30., 1), (-13.3, -52., 1), (-18.0, 48., -1)):      # carro vindo, longe
    gz = float(np.interp(cx_, [-60, 0, 75], [3.4, -.09, -4.4]))
    for k in (-.62, .62): spot('farol', (cx_, y + k, gz + .66), (cx_ + 26 * s_, y + k * .9, gz + (.1 if s_ > 0 else 1.) - .9 * s_ * .9), 260, (.96, 1, 1), 40, .06); bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=8, radius=.075, location=pos((cx_ - .1 * s_, y + k, gz + .66))); bo = bpy.context.object; fm = bpy.data.materials.get('farol_') or mat_e('farol_', (1, .95, .86), 60); bo.data.materials.append(fm); bo.visible_shadow = False
if ATE < 2: area('hotel', (-1.44, -9.90, 3.9), (-1.0, -12.5, 1.), .3, 1.6, 5, (1, .22, .16))
else:
    area('hotel_letreiro', (-3.56, -9.40, 3.83), (-3.56, -13.5, .6), 3.8, .64, 52, (1, .80, .76)); area('hotel_vidro', (-3.33, -8.47, 1.75), (-3.33, -12, .9), 4., 2.4, 26, (.95, 1, .97)); d = bpy.data.lights.new('globo', 'POINT'); d.energy = 9; d.color = (.95, 1, .96); d.shadow_soft_size = .1; rede(bpy.data.objects.new('globo', d), (-3.33, -8.76, 2.95), (-3.33, -8.76, 0))
    for s in (-1, 1): area('neon', (-1.36 + s * .20, -9.48, 4.3), (-1.36 + s * 4, -10.8, 1.2), .4, 1.8, 11, (1, .09, .05))
if ATE > 2:
    spot('luminaria', (-10.2, -9.60, 4.46), (-9.75, -9.18, 3.80), 34, (1, .70, .38), 125, .04, .8)
    for l in [q for q in JS[2]['luzes'] if q['nome'][:4] == 'vela']: d = bpy.data.lights.new(l['nome'], 'POINT'); d.energy = .9; d.color = (1, .55, .20); d.shadow_soft_size = .008; o = bpy.data.objects.new(l['nome'], d); S.collection.objects.link(o); o.location = V(l['pos'])
    area('ponto', (-14.72, -9.36, 3.22), (-14.72, -9.4, .8), 2.7, .12, 30, (.90, 1, .97))
if ATE > 3:      # a padaria: luzes do rua.json
    for l in JS[3]['luzes']:
        n = l['nome']; lm = l['lumens']; k3 = l['kelvin'] > 2900; c = (1, .84, .60) if k3 else (1, .70, .42)
        if n == 'letreiro': area('padaria_letreiro', (-21.98, -9.42, 4.93), (-21.98, -13.5, 2.2), 3.4, .85, 62, c); continue
        if n == 'vitrine': area('padaria_vitrine', (-22.9, -8.60, 2.62), (-22.9, -8.66, 2.0), 1.7, .05, 3.5, c); continue
        d = bpy.data.lights.new(n, 'POINT'); d.energy = lm * .052; d.color = c; d.shadow_soft_size = l['unreal']['tamanho_cm'][0] / 200; o = bpy.data.objects.new('padaria_' + n, d); S.collection.objects.link(o); o.location = V(l['pos'])
# ------------------------------------------------ chuva: risco curto, respingo no chão, pingo do toldo
g = np.random.default_rng(12); bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get()
def mat_(nome, c, a, e=0.): m = bpy.data.materials.new(nome); m.use_nodes = True; b = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); b.inputs['Base Color'].default_value = (*c, 1); b.inputs['Alpha'].default_value = a; b.inputs['Roughness'].default_value = .05; b.inputs['Transmission Weight'].default_value = .0; return m
Vs, Fs = [], []
def fita(p, d, w):
    k = len(Vs); s = Vector((1, .3, 0)).normalized() * w; Vs.extend([p - s, p + s, p + s * .4 + d, p - s * .4 + d]); Fs.append((k, k + 1, k + 2, k + 3)); s = Vector((-.3, 1, 0)).normalized() * w; k += 4; Vs.extend([p - s, p + s, p + s * .4 + d, p - s * .4 + d]); Fs.append((k, k + 1, k + 2, k + 3))
for _ in range(5200):
    x, y, z = g.uniform(6.9 - 8 * ATE - 4, 22.9 - 8 * ATE), g.uniform(-17.5, -9.9), g.uniform(-.3, 6)
    if -.4 < x < 3.6 and y > -10.25 and z < 3: continue
    fita(pos((x, y, z)), Vector((.006, .004, g.uniform(.05, .13))), .00045)
me = bpy.data.meshes.new('chuva'); me.from_pydata(Vs, [], Fs); me.materials.append(mat_('chuva', (.9, .92, 1), .22)); o = bpy.data.objects.new('chuva', me); S.collection.objects.link(o); o.visible_shadow = False
def coroa():      # respingo: coroinha fina e gotinhas
    V_, F_ = [], []; n = 14
    for i in range(n): a = i / n * 6.283; [V_.append((r * math.cos(a), r * math.sin(a), z * (.75 + .5 * ((i * 7) % 5) / 5))) for r, z in ((.0052, 0), (.0068, .0060), (.0092, .0105))]
    for i in range(n): j = (i + 1) % n; F_ += [(i * 3, j * 3, j * 3 + 1, i * 3 + 1)] + ([(i * 3 + 1, j * 3 + 1, i * 3 + 2)] if i % 2 else [])
    for i in range(9):
        a, r, z, t = g.uniform(0, 6.28), g.uniform(.008, .024), g.uniform(.006, .026), g.uniform(.0006, .0014); c = (r * math.cos(a), r * math.sin(a), z); k = len(V_); V_ += [(c[0] + t, c[1], c[2]), (c[0] - t, c[1], c[2]), (c[0], c[1] + t, c[2]), (c[0], c[1] - t, c[2]), (c[0], c[1], c[2] + t), (c[0], c[1], c[2] - t)]; F_ += [(k + a_, k + b_, k + c_) for a_ in (0, 1) for b_ in (2, 3) for c_ in (4, 5)]
    m = bpy.data.meshes.new('coroa'); m.from_pydata(V_, [], F_); m.polygons.foreach_set('use_smooth', [True] * len(m.polygons)); m.materials.append(AGU); return m
AGU = mat_('respingo', (.7, .74, .78), .30); CO = [coroa() for _ in range(6)]
def alvo(x, y): h = S.ray_cast(dg, pos((x, y, 1.5 + max(0, -x * .062) if y < -10.2 else 1.8 + max(0, -x * .062))), Vector((0, 0, -1)), distance=4); return h[1] if h[0] else None
def bate(x, y, e): p = alvo(x, y); o = bpy.data.objects.new('respingo', CO[int(g.integers(6))]); p and S.collection.objects.link(o); p and setattr(o, 'location', p + Vector((0, 0, .0003))); o.scale = [e] * 3; o.rotation_euler = (0, 0, g.uniform(0, 6)); o.visible_shadow = False
for _ in range(1300): x, y = g.uniform(5.4 - 8 * ATE, 17.4 - 8 * ATE), g.uniform(-16.5, -9.35); (x < -.2 or x > 3.5 or y < -10.12) and (y < -9.75 or not -13.4 < x < -1.) and bate(x, y, g.uniform(.35, .8))
for i in range(16):
    x = -.17 + .24 * (i + .5); k = int(g.integers(1, 4)); [fita(pos((x, -10.054, z)), Vector((0, 0, g.uniform(.012, .05))), .0014) if 0 else None for z in g.uniform(.1, 2.3, k)]; bate(x + g.normal() * .02, -10.054 + g.normal() * .015, g.uniform(1.3, 2.2)); bate(x + g.normal() * .03, -10.054 + g.normal() * .03, 1.)
    for z in list(g.uniform(.1, 2.28, k)) + [2.335]:      # gota
        m = CO[0]; L = .0045; 
        if 'gota' not in bpy.data.meshes: bpy.ops.mesh.primitive_uv_sphere_add(segments=10, ring_count=8, radius=1); bo = bpy.context.object; bo.data.name = 'gota'; bo.data.use_fake_user = True; bo.location = (0, 0, -90); bo.data.materials.append(AGU); bo.data.polygons.foreach_set('use_smooth', [True] * len(bo.data.polygons))
        o = bpy.data.objects.new('gota_', bpy.data.meshes['gota']); S.collection.objects.link(o); o.location = pos((x, -10.054, z)); o.scale = (.0022, .0022, .0038 if z > 2.3 else .011)
if barro:
    B = bpy.data.materials.new('barro'); B.use_nodes = True; b = next(n for n in B.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); b.inputs['Base Color'].default_value = (.42, .41, .39, 1); b.inputs['Roughness'].default_value = .7
    for me in bpy.data.meshes: [me.materials.__setitem__(i, B) for i in range(len(me.materials)) if me.materials[i] and not any(k in me.materials[i].name for k in ('aceso', 'vidro', 'letreiro', 'chuva', 'respingo'))]
CAM.update({'padaria': ((-19.0, -17.2, 2.72), (-21.75, -9, 3.0), 35, 1.5, 8), 'padaria_calcada': ((-15.8, -10.3, 2.62), (-25.0, -9.55, 2.42), 35, 16 / 9, 8), 'padaria_balcao': ((-22.35, -10.95, 2.62), (-23.15, -9.0, 2.02), 35, 1.5, 8), 'padaria_porta': ((-19.75, -11.3, 2.75), (-21.7, -8.6, 2.05), 35, 1.5, 8), 'subida': ((-11.4, -13.4, 2.35), (-23.5, -9.6, 2.9), 35, 16 / 9, 8), 'cantina': ((-9.6, -17.0, 2.38), (-9.75, -9, 2.15), 35, 1.5, 8), 'cantina_porta': ((-8.35, -10.75, 1.75), (-9.55, -8.85, 1.12), 35, 1.5, 8), 'cantina_calcada': ((-6.6, -10.75, 2.02), (-15.5, -9.75, 1.9), 35, 16 / 9, 8), 'hotel': ((-3.4, -17.1, 1.36 + .42), (-4.35, -9, 1.62), 35, 1.5, 8), 'hotel_calcada': ((1.6, -10.85, 1.62), (-7.5, -9.95, 1.35), 35, 16 / 9, 8), 'hotel_porta': ((-4.3, -11.4, 1.75), (-3.0, -8.6, 1.0), 35, 1.5, 8), 'rua_toda': ((8.6, -14.6, 1.05), (-6.5, -9.6, 1.7), 35, 16 / 9, 8), 'meio': ((2.95, -17.1, 1.36), (2.88, -9, .98), 35, 1.5, 8), 'calcada': ((9.0, -10.55, 1.10), (1.2, -10.75, .62), 35, 16 / 9, 8), 'esquina': ((7.6, -13.9, 1.12), (2.6, -9.6, .95), 35, 16 / 9, 8), 'chao': ((2.2, -14.4, .32), (3.2, -9.6, .35), 35, 16 / 9, 8), 'gato': ((1.05, -10.75, 1.0), (1.5, -9.5, .42), 50, 1.5, 8), 'boca': ((4.45, -11.5, .45), (5.25, -10.15, -.38), 35, 1.5, 8), 'tampa': ((2.3, -13.6, .75), (3.3, -12.33, -.3), 35, 1.5, 8), 'cano': ((-.2, -11.2, 1.45), (-.62, -9.1, .95), 35, 1.5, 8), 'porta': ((3.5, -11.3, 1.2), (5.3, -9.2, .7), 35, 1.5, 8)})
if 'sorteio' in CAMS:      # cinco lugares tirados na sorte pelo programa, a 60 cm da coisa sorteada
    r = random.SystemRandom(); CAMS.remove('sorteio'); n = 0; iv = lambda v: inv((v.x, v.z, -v.y))
    while n < 5:
        x, z = r.uniform(6.9 - 8 * ATE + .2, 14.7 - 8 * ATE), 0
        if r.random() < .5: o_, d_ = pos((x, -11, r.uniform(-.2, 2.6))), pos((0, 0, 0)) * 0 + (pos((0, 1, 0)) - pos((0, 0, 0)))
        else: o_, d_ = pos((x, r.uniform(-14.5, -9.4), 1.5)), Vector((0, 0, -1))
        h = S.ray_cast(dg, o_, d_, distance=5)
        if not h[0] or 'vidro' in h[4].name or iv(h[1])[1] > -9.0: continue
        c = h[1]; ok = False
        for _ in range(60):
            a, e = r.uniform(0, 6.28), r.uniform(.2, .9); d = Vector((math.cos(a) * math.cos(e), math.sin(a) * math.cos(e), math.sin(e))); q = c + d * .60; k = S.ray_cast(dg, q, -d, distance=.7)
            if k[0] and (k[1] - c).length < .06 and iv(q)[1] < -9.4 and not S.ray_cast(dg, q, d, distance=.25)[0]: ok = True; break
        if not ok: continue
        CAM[f's{n}'] = (iv(q), iv(c), 35, 1.25, 9); CAMS.append(f's{n}'); print('sorteado', h[4].name, [round(v, 2) for v in iv(c)], flush=True); n += 1
# grava a cena e deixa a foto para outro processo, senão a memória da importação não volta: prova_rua.py cena | foto_rua.py fotografa
json.dump({q: CAM[q] for q in CAMS + [q for q in CAM if q.startswith(('padaria', 'subida', 'trinca', 'trapo'))] + ['meio', 'calcada', 'esquina', 'chao', 'gato', 'boca', 'tampa', 'cano', 'porta', 'hotel', 'hotel_calcada', 'hotel_porta', 'rua_toda', 'cantina', 'cantina_porta', 'cantina_calcada']}, open(SA + '.json', 'w')); S.render.use_simplify = False; bpy.ops.wm.save_as_mainfile(filepath=SA)
