from cena import *; import coisas; from PIL import ImageDraw, ImageFont; import json
salva_n(ruga(), RAIZ + 'T_saco_ruga_normal.png'); FICHA = {}
for nome, p in DADOS.items():
    D = np.load(f'/tmp/w/saco/{p}.npz'); G = monta(nome, D); np.save(f'/tmp/w/saco/G_{nome}.npy', G, allow_pickle=True); salva_n(G['N'], RAIZ + f'T_{nome}_normal.png'); Image.fromarray(G['mask']).save(RAIZ + f'T_{nome}_mask.png')
    if nome == 'mercado':  # plástico fino: o recheio aparece por trás, mais o carimbo vermelho
        n = 1024; tu, tv = np.meshgrid((np.arange(n) + .5) / n, 1 - (np.arange(n) + .5) / n); X = pega(D['X'], tu, tv); q = (X - D['o']) / D['h']; di = map_coordinates(D['D'], np.moveaxis(q, -1, 0).reshape(3, -1), order=1, mode='nearest').reshape(n, n); r = np.random.default_rng(3); pal = np.array([(.55, .42, .10), (.10, .30, .12), (.45, .10, .08), (.62, .60, .55), (.25, .17, .10), (.12, .2, .42), (.7, .5, .3)]); pt = r.uniform(-.13, .13, (60, 3)) + [0, 0, .11]; _, i = cKDTree(pt).query(X.reshape(-1, 3)); co = gaussian_filter(pal[r.integers(0, 7, 60)][i].reshape(n, n, 3), (5, 5, 0)); f = np.clip(.46 * np.exp(-np.clip(di, 0, 1) / .004), 0, 1)[..., None]; c = np.array([.86, .87, .88]) * (1 - f) + co * f
        im = Image.new('L', (int(.34 / float(D['C']) * n * 2), int(.085 / float(D['Lt']) * n * 2)), 0); d = ImageDraw.Draw(im); w, h = im.size
        for t, y, z in (('OBRIGADO', .0, .52), ('VOLTE SEMPRE', .56, .34)):
            F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 200); b = d.textbbox((0, 0), t, font=F); x = Image.new('L', (b[2] - b[0], b[3] - b[1]), 0); ImageDraw.Draw(x).text((-b[0], -b[1]), t, 255, font=F); im.paste(x.resize((w, int(h * z)), Image.LANCZOS), (0, int(h * y)))
        im = np.array(im.resize((w // 2, h // 2), Image.LANCZOS)) / 255.; h, w = im.shape; y0 = int(n * (1 - .715)); x0 = int(n * .75 - w / 2); m = im[..., None] * (.75 + .25 * gaussian_filter(r.random((h, w)), 2)[..., None]); c[y0:y0 + h, x0:x0 + w] = c[y0:y0 + h, x0:x0 + w] * (1 - m) + np.array([.62, .02, .03]) * m
        Image.fromarray(np.uint8(np.clip(c, 0, 1) ** (1 / 2.2) * 255)).save(RAIZ + 'T_mercado_cor.jpg', quality=92)
    limpa(); o = objeto(nome, G, material(nome, True)); ca = o.data.color_attributes.new('Col', 'BYTE_COLOR', 'POINT'); ca.data.foreach_set('color_srgb', np.stack([G['R'], G['O'] if 'O' in G else G['G'], 0 * G['R'], 0 * G['R'] + 1], -1).astype('f').ravel())
    a = bpy.data.armatures.new('ossos'); ar = bpy.data.objects.new('esqueleto_' + nome, a); bpy.context.scene.collection.objects.link(ar); bpy.context.view_layer.objects.active = ar; bpy.ops.object.mode_set(mode='EDIT'); pai = None
    for n_, q in zip(G['ossos'], G['P']): e = a.edit_bones.new(n_); e.head = q; e.tail = q + np.array([0, 0, .04]); e.parent = pai; pai = pai or e
    bpy.ops.object.mode_set(mode='OBJECT'); o.parent = ar; md = o.modifiers.new('a', 'ARMATURE'); md.object = ar
    for k, n_ in enumerate(G['ossos']):
        g = o.vertex_groups.new(name=n_)
        for i in np.flatnonzero(G['w'][:, k] > .004): g.add([int(i)], float(G['w'][i, k]), 'REPLACE')
    o.shape_key_add(name='Basis'); k = o.shape_key_add(name='espremido'); k.data.foreach_set('co', G['E'].astype('f').ravel()); k.value = 0
    bpy.ops.export_scene.gltf(filepath=RAIZ + nome + '.glb', export_format='GLB', export_yup=True, export_morph=True, export_skins=True, export_animations=False, export_vertex_color='ACTIVE', export_all_vertex_colors=True, export_tangents=False)
    kk, cc, al = molas(nome); FICHA[nome] = dict(massa_kg=MASSA[nome], triangulos=sum(len(f) - 2 for f in G['F']), caixa_cm=[round(float(x) * 100, 1) for x in np.ptp(G['V'], 0)], pesos=[dict(osso=n_, centro_cm=[round(float(x) * 100, 2) for x in (q[0], -q[1], q[2])], raio_cm=round(float(r) * 100, 2), massa_kg=round(float(m), 3), mola_N_m=round(float(x), 1), amortece_N_s_m=round(float(y), 2), alvo_da_mola_cm=[round(float(v) * 100, 2) for v in (t[0], -t[1], t[2])]) for n_, q, r, m, x, y, t in zip(G['ossos'], G['P'], G['r'], G['m'], kk, cc, al)])
limpa(); O = coisas.tudo(); MS = dict(casca=.045, latinha=.015, papel=.006, garrafinha=.018, caixinha=.030, copo=.003); FICHA['coisas'] = {}
for n_, me in O.items():
    o = bpy.data.objects.new(n_, me); bpy.context.scene.collection.objects.link(o); bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o; bpy.ops.export_scene.gltf(filepath=RAIZ + f'coisa_{n_}.glb', export_format='GLB', use_selection=True, export_vertex_color='ACTIVE'); me.calc_loop_triangles(); FICHA['coisas'][n_] = dict(massa_kg=MS[n_], triangulos=len(me.loop_triangles), caixa_cm=[round(x * 100, 1) for x in o.dimensions])
if os.path.exists('/tmp/w/saco/rasgado-coisas.json'): FICHA['rasgado']['coisas_em_volta'] = json.load(open('/tmp/w/saco/rasgado-coisas.json'))
json.dump(dict(leia='eixos da Unreal: X frente, Y direita, Z cima; origem no chão. alvo_da_mola é em relação ao miolo e já desconta o peso: não use o centro do osso como alvo', **FICHA), open(RAIZ + 'saco.json', 'w'), ensure_ascii=False, indent=1)
