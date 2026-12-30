import bpy, os, math; from mathutils import Vector
X0 = .3695
CAMS = {'sol': ((-.08, -.42, 1.17), (-.165, -.775, .99), 34), 'mao20': ((.62, -.40, 1.10), (.500, -.500, 1.02), 40), 'banco20': ((.30, -.42, .72), (.36, -.12, .50), 30), 'tapete': ((.36, -.42, .62), (.33, -.70, .21), 26), 'caderno': ((-.30, -.36, .80), (-.335, -.22, .50), 30), 'olho': ((X0, .015, 1.150), (.180, -.72, .905), 19), 'copiloto': ((-.02, .30, 1.16), (.10, -.55, .62), 19), 'banco': ((-.30, -.50, 1.02), (.34, .0, .60), 21), 'lado': ((.30, -.02, 1.02), (-.33, -.18, .52), 24), 'chaves': ((.20, -.33, .93), (.275, -.60, .835), 42), 'sapatinho': ((.10, -.10, 1.16), (0, -.33, 1.11), 50), 'atras': ((.05, .60, .86), (0, .10, .40), 28), 'pes': ((.36, -.28, .78), (.40, -.66, .21), 24), 'volante': ((.52, -.22, 1.10), (.40, -.55, .94), 35), 'torre': ((.05, -.27, 1.02), (-.04, -.70, .88), 30), 'volante20': ((.545, -.42, 1.09), (.505, -.50, 1.0), 32)}
def foto(S, L, sai, larg, am, cams, barro=False):
    S.render.engine = 'CYCLES'; y = S.cycles; y.samples = am; y.use_denoising = True; y.max_bounces = 7; y.transparent_max_bounces = 12; y.sample_clamp_indirect = 4; y.caustics_reflective = y.caustics_refractive = False; S.view_settings.view_transform = 'AgX'; S.view_settings.exposure = float(os.environ.get('EXP', '.55')); noite = os.environ.get('HORA') == 'noite'; S.world = bpy.data.worlds.new('w'); S.world.use_nodes = True; T = S.world.node_tree; T.nodes.clear(); o = T.nodes.new('ShaderNodeOutputWorld'); b = T.nodes.new('ShaderNodeBackground'); T.links.new(b.outputs[0], o.inputs[0])
    if noite: b.inputs[0].default_value = (.012, .015, .024, 1)
    else: k = T.nodes.new('ShaderNodeTexSky'); k.sun_elevation, k.sun_rotation = math.radians(34), math.radians(200); k.sun_disc = True; T.links.new(k.outputs[0], b.inputs[0]); b.inputs[1].default_value = .30
    for m in bpy.data.materials:
        n = next((q for q in m.node_tree.nodes if q.type == 'BSDF_PRINCIPLED'), None) if m.node_tree else None
        if n is None: continue
        if (m.name.startswith('vidro') and not m.get('cj')) or m.name.startswith('M_vidro'): [m.node_tree.links.remove(l) for k in ('Alpha', 'Transmission Weight') for l in list(n.inputs[k].links)]; n.inputs['Alpha'].default_value = .05; n.inputs['Transmission Weight'].default_value = 0
        if noite and m.name.startswith(('M_tela', 'M_mostrador', 'M_aceso')): n.inputs['Emission Strength'].default_value *= 2.2
    if noite:
        def area(p, a, e, c, s): d = bpy.data.lights.new('a', 'AREA'); d.energy = e; d.color = c; d.size = s; q = bpy.data.objects.new('a', d); S.collection.objects.link(q); q.location = p; q.rotation_euler = (Vector(a) - Vector(p)).to_track_quat('-Z', 'Y').to_euler()
        area((2.6, -2.2, 4.6), (.2, -.2, .8), 150, (1, .78, .52), .3); area((-3.4, 1.2, 4.2), (0, .2, .7), 70, (1, .80, .56), .3); area((0, -7, 1.2), (0, 0, .9), 50, (.9, .94, 1), .4)
    for q in cams:
        de, pa, mm = CAMS[q]; c = bpy.data.cameras.new(q); c.lens = mm; c.clip_start = .015; o = bpy.data.objects.new(q, c); S.collection.objects.link(o); o.location = de; o.rotation_euler = (Vector(pa) - Vector(de)).to_track_quat('-Z', 'Y').to_euler(); S.camera = o; S.render.resolution_x = larg; S.render.resolution_y = int(larg / 1.5); S.render.filepath = sai.replace('%', q); bpy.ops.render.render(write_still=True)
