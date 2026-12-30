# Unreal de mentira, para testar a LÓGICA de importa_trecho.py. É severa: propriedade ou função que não está aqui dá erro, como no editor.
# O que ela NÃO prova: que os nomes existem na 5.9, que a imagem fica certa, que a física assenta. Isso é no PC.
import json, os, math, sys, tempfile, contextlib, struct, types
MODO = dict(assa=False, escala=1.0, recusa=set()); ASSETS = {}; ATORES = []; LOG = []; SAVED = tempfile.mkdtemp()
class Vector:
    def __init__(s, x=0., y=0., z=0.): s.x, s.y, s.z = x, y, z
class Name(str): pass
class LinearColor:
    def __init__(s, r, g, b, a=1): s.r, s.g, s.b, s.a = r, g, b, a
class Rotator:
    def __init__(s, q=(0, 0, 0, 1)): s.q = q
class Quat:
    def __init__(s, x, y, z, w): s.q = (x, y, z, w)
    def rotator(s): return Rotator(s.q)
def _roda(q, v):
    x, y, z, w = q; a, b, c = v; tx, ty, tz = 2*(y*c-z*b), 2*(z*a-x*c), 2*(x*b-y*a); return (a+w*tx+y*tz-z*ty, b+w*ty+z*tx-x*tz, c+w*tz+x*ty-y*tx)
class Obj:
    PROPS = {}
    def __init__(s): s.p = {k: (v() if isinstance(v, type) else (list(v) if isinstance(v, list) else v)) for c in reversed(type(s).__mro__) for k, v in getattr(c, 'PROPS', {}).items()}
    def get_editor_property(s, n):
        if n not in s.p: raise Exception("Failed to find property '%s' on '%s'" % (n, type(s).__name__))
        return s.p[n]
    def set_editor_property(s, n, v):
        if n not in s.p or n in MODO['recusa']: raise Exception("Failed to find property '%s' on '%s'" % (n, type(s).__name__))
        s.p[n] = v
def enum(nome, *v): return type(nome, (), {x: nome+'.'+x for x in v})
TextureCompressionSettings = enum('TCS', 'TC_NORMALMAP', 'TC_MASKS', 'TC_DEFAULT'); TextureGroup = enum('TG', 'TEXTUREGROUP_WORLD_NORMAL_MAP', 'TEXTUREGROUP_WORLD'); CollisionTraceFlag = enum('CTF', 'CTF_USE_COMPLEX_AS_SIMPLE', 'CTF_USE_DEFAULT'); ComponentMobility = enum('CM', 'MOVABLE', 'STATIC'); LightUnits = enum('LU', 'LUMENS', 'UNITLESS'); InterchangeCombineStaticMeshesBehavior = enum('ICB', 'DO_NOT_COMBINE', 'ALL'); InterchangeVertexColorImportOption = enum('IVC', 'IVCIO_REPLACE', 'IVCIO_IGNORE'); TraceTypeQuery = enum('TTQ', 'TRACE_TYPE_QUERY1'); DrawDebugTrace = enum('DDT', 'NONE')
class Asset(Obj):
    def __init__(s, cam): super().__init__(); s.cam = cam
    def get_name(s): return s.cam.split('/')[-1]
    def get_path_name(s): return s.cam+'.'+s.get_name()
class NaniteSettings(Obj): PROPS = dict(enabled=False)
class BodySetup(Obj): PROPS = dict(collision_trace_flag=CollisionTraceFlag.CTF_USE_DEFAULT)
class ImportData(Obj):
    f = ''
    def get_first_filename(s): return s.f
class StaticMesh(Asset):
    PROPS = dict(nanite_settings=NaniteSettings, body_setup=BodySetup, asset_import_data=ImportData)
    def get_bounding_box(s): return types.SimpleNamespace(min=Vector(*s.lo), max=Vector(*s.hi))
class Texture2D(Asset): PROPS = dict(srgb=True, compression_settings=TextureCompressionSettings.TC_DEFAULT, flip_green_channel=False, lod_group=TextureGroup.TEXTUREGROUP_WORLD, max_texture_size=0)
class MaterialInterface(Asset): pass
class MaterialInstanceConstant(MaterialInterface): pass
class Regra(Asset): PROPS = {}
class MatPipe(Obj):
    PROPS = dict(import_materials=True)
class TexPipe(Obj): PROPS = dict(import_textures=True)
MatPipe.PROPS['texture_pipeline'] = TexPipe
class MeshPipe(Obj): PROPS = dict(combine_static_meshes_behavior='ICB.ALL', build_nanite=True, collision=True, generate_lightmap_u_vs=True)
class ComPipe(Obj): PROPS = dict(bake_meshes=True, recompute_normals=False, vertex_color_import_option='IVC.IVCIO_IGNORE')
class RegraGltf(Regra): PROPS = dict(mesh_pipeline=MeshPipe, common_meshes_properties=ComPipe, material_pipeline=MatPipe)
class InterchangePipelineStackOverride:
    def __init__(s): s.l = []
    def add_pipeline(s, p): s.l.append(p)
class BodyInstance(Obj): PROPS = dict(start_awake=True)
class Comp(Obj):
    mob = ComponentMobility.STATIC
    def set_mobility(s, m): s.mob = m
class StaticMeshComponent(Comp):
    PROPS = dict(static_mesh=None, body_instance=BodyInstance); perfil = 'BlockAll'; simula = False; kg = None
    def __init__(s): super().__init__(); s.over = {}
    def set_static_mesh(s, m): s.p['static_mesh'] = m
    def get_material_slot_names(s): return [Name(n) for n in s.p['static_mesh'].slots]
    def get_material(s, i): return s.over.get(i) or s.p['static_mesh'].mats[i]
    def set_material(s, i, m): s.over[i] = m
    def set_collision_profile_name(s, n): s.perfil = n
    def set_simulate_physics(s, v): s.simula = v
    def set_mass_override_in_kg(s, osso, kg, v): s.kg = kg
class InstancedStaticMeshComponent(StaticMeshComponent): pass
class LocalLightComponent(Comp):
    PROPS = dict(intensity=0., intensity_units='LU.UNITLESS', use_temperature=False, temperature=6500., source_width=0., source_height=0., source_radius=0., attenuation_radius=1000.); cor = None
    def set_light_color(s, c, srgb): s.cor = c
class Actor(Obj):
    PROPS = dict(tags=[], hidden=False)
    def __init__(s, comp): super().__init__(); s.c = comp; s.loc = Vector(); s.r = Rotator(); s.e = Vector(1, 1, 1); s.rot = ''; s.col = True; s.ed = False
    def get_components_by_class(s, k): return [c for c in s.c if isinstance(c, k)]
    def get_component_by_class(s, k): return next(iter(s.get_components_by_class(k)), None)
    def get_actor_label(s): return s.rot
    def set_actor_label(s, n): s.rot = n
    def set_folder_path(s, n): s.pasta = n
    def get_actor_location(s): return s.loc
    def set_actor_location_and_rotation(s, l, r, sw, tp): s.loc, s.r = l, r
    def set_actor_scale3d(s, e): s.e = e
    def set_actor_hidden_in_game(s, v): s.p['hidden'] = v
    def set_is_temporarily_hidden_in_editor(s, v): s.ed = v
    def get_actor_enable_collision(s): return s.col
    def set_actor_enable_collision(s, v): s.col = v
    def get_actor_bounds(s, so):
        m = s.c[0].p.get('static_mesh') if s.c else None
        if not m: return s.loc, Vector()
        P = [_roda(s.r.q, (x*s.e.x, y*s.e.y, z*s.e.z)) for x in (m.lo[0], m.hi[0]) for y in (m.lo[1], m.hi[1]) for z in (m.lo[2], m.hi[2])]; lo = [min(p[i] for p in P) for i in range(3)]; hi = [max(p[i] for p in P) for i in range(3)]; L = (s.loc.x, s.loc.y, s.loc.z)
        return Vector(*[(a+b)/2+c for a, b, c in zip(lo, hi, L)]), Vector(*[(b-a)/2 for a, b in zip(lo, hi)])
class RectLight(Actor): pass
class PointLight(Actor): pass
class SpotLight(Actor): pass
class EditorAssetLibrary:
    load_asset = staticmethod(lambda c: ASSETS.get(c.split('.')[0])); does_asset_exist = staticmethod(lambda c: c.split('.')[0] in ASSETS); does_directory_exist = staticmethod(lambda d: any(c.startswith(d+'/') for c in ASSETS)); save_directory = staticmethod(lambda d, a, b: True)
    list_assets = staticmethod(lambda d, r, p: [a.get_path_name() for c, a in sorted(ASSETS.items()) if c.startswith(d+'/')])
    @staticmethod
    def duplicate_asset(a, b):
        if a not in ('/Interchange/Pipelines/DefaultGLTFAssetsPipeline', '/Interchange/Pipelines/DefaultGLTFPipeline'): raise Exception('não existe '+a)
        ASSETS[b] = (RegraGltf if 'Assets' in a else Regra)(b); return ASSETS[b]
class EditorActorSubsystem:
    def get_all_level_actors(s): return list(ATORES)
    def spawn_actor_from_object(s, o, l): c = StaticMeshComponent(); c.p['static_mesh'] = o; a = Actor([c]); a.loc = l; ATORES.append(a); return a
    def spawn_actor_from_class(s, k, l): a = k([LocalLightComponent()]); a.loc = l; ATORES.append(a); return a
    def destroy_actor(s, a): ATORES.remove(a); return True
class StaticMeshEditorSubsystem:
    def set_nanite_settings(s, m, n, ap): m.p['nanite_settings'] = n
    def set_convex_decomposition_collisions(s, m, n, v, p): m.convexo = n; return True
class UnrealEditorSubsystem:
    def get_editor_world(s): return 'mundo'
_sub = {}
def get_editor_subsystem(k): return _sub.setdefault(k, k())
class AssetImportTask(Obj): PROPS = dict(filename='', destination_path='', automated=False, replace_existing=False, save=False, async_=True, options=None)
def poe_malha(cam, g, no, assa=False):
    pr = g['meshes'][no['mesh']]['primitives']; a = [g['accessors'][p['attributes']['POSITION']] for p in pr]; lo = [min(x['min'][i] for x in a) for i in range(3)]; hi = [max(x['max'][i] for x in a) for i in range(3)]; t = no.get('translation', [0, 0, 0]) if assa else [0, 0, 0]; e = 100*MODO['escala']
    m = ASSETS.get(cam) or StaticMesh(cam); m.lo, m.hi = [((lo[i]+t[i])*e) for i in (0, 2, 1)], [((hi[i]+t[i])*e) for i in (0, 2, 1)]; m.slots = [g['materials'][p['material']]['name'] for p in pr if 'material' in p]; m.mats = [None]*len(m.slots); ASSETS[cam] = m; return m
IMPORTOU = []
class _Tools:
    def import_asset_tasks(s, l):
        for t in l:
            f, d = t.p['filename'], t.p['destination_path']; IMPORTOU.append(os.path.basename(f)); assert os.path.exists(f) and t.p['automated'] and not t.p['async_']
            if f.endswith('.png'): c = d+'/'+os.path.basename(f)[:-4]; ASSETS[c] = Texture2D(c); continue
            regra = t.p['options'].l[0]; assert regra.p['mesh_pipeline'].p['combine_static_meshes_behavior'] == 'ICB.DO_NOT_COMBINE'
            b = open(f, 'rb').read(); g = json.loads(b[20:20+struct.unpack('<I', b[12:16])[0]] if b[:4] == b'glTF' else b); com = regra.p['material_pipeline'].p['import_materials']
            for n in g['nodes']:
                if 'mesh' in n:
                    m = poe_malha(d+'/'+n['name'], g, n, MODO['assa']); m.p['nanite_settings'].p['enabled'] = regra.p['mesh_pipeline'].p['build_nanite']; m.p['asset_import_data'].f = f
                    for i, x in enumerate(m.slots):
                        if com: c = d+'/'+x; ASSETS.setdefault(c, MaterialInstanceConstant(c)); m.mats[i] = ASSETS[c]
            if com:
                for i in g.get('images', []): c = d+'/'+(os.path.basename(i['uri']).split('.')[0] if 'uri' in i else i['name']); ASSETS[c] = Texture2D(c)
class AssetToolsHelpers: get_asset_tools = staticmethod(lambda: _Tools())
class _Dado:
    def __init__(s, a): s.asset_name = Name(a.get_name()); s.a = a
    def get_asset(s): return s.a
class _Reg:
    def get_assets_by_class(s, c, sub): return [_Dado(a) for a in ASSETS.values() if isinstance(a, StaticMesh)]
class AssetRegistryHelpers: get_asset_registry = staticmethod(lambda: _Reg())
TopLevelAssetPath = lambda a, b: (a, b)
class MathLibrary: make_rot_from_x = staticmethod(lambda v: ('x', v.x, v.y, v.z))
class MaterialEditingLibrary: get_scalar_parameter_names = staticmethod(lambda m: ['EmissiveStrength']); set_material_instance_scalar_parameter_value = staticmethod(lambda m, p, v: setattr(m, 'forca', v))
class SystemLibrary: line_trace_single = staticmethod(lambda w, a, b, c, d, ig, e, f: types.SimpleNamespace(to_tuple=lambda: (True, False, 0, 0, None, Vector(a.x, a.y, a.z-3))))
class Paths: project_saved_dir = staticmethod(lambda: SAVED); convert_relative_path_to_full = staticmethod(lambda p: p)
@contextlib.contextmanager
def ScopedEditorTransaction(n): yield
log = LOG.append; log_warning = lambda s: LOG.append('! '+s)
