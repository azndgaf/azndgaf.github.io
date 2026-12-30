# Nivela as sete placas da Rua do Meio: emenda na mesma altura, sarjeta contínua, sem degrau. As malhas originais ficam; o mapa passa a usar as cópias em /Game/Fatia1/Nivel.
# No console Python: import nivelar_rua; nivelar_rua.nivela()
import bisect, os, sys
import unreal
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ORDEM = ['chao_canto', 'chao_13', 'chao_14', 'chao_15', 'chao_16', 'chao_17', 'chao_18']; PASTA = '/Game/Fatia1/Nivel'; ALCANCE = 1.8; PISO = -.25
suave = lambda t: 0. if t <= 0 else 1. if t >= 1 else t*t*(3-2*t)
def mediana(v): v = sorted(v); return v[len(v)//2]
class Perfil:                                            # altura ao longo de z, de 5 em 5 cm, alisada
    def __init__(s, pts):
        C = {}
        for z, y in pts: C.setdefault(round(z*20), []).append(y)
        s.z = [k/20 for k in sorted(C)]; h = [mediana(C[k]) for k in sorted(C)]; s.h = [sum(h[max(0, i-1):i+2])/len(h[max(0, i-1):i+2]) for i in range(len(h))]
    def __call__(s, z):
        i = bisect.bisect_left(s.z, z)
        if i <= 0: return s.h[0]
        if i >= len(s.z): return s.h[-1]
        t = (z-s.z[i-1])/(s.z[i]-s.z[i-1]); return s.h[i-1]+(s.h[i]-s.h[i-1])*t
def vetor(r, t): return next(z for z in (r if isinstance(r, tuple) else (r,)) if isinstance(z, t))
def nivela(mede_so=False):
    import montar_fatia1 as MF
    U = unreal; EA = U.get_editor_subsystem(U.EditorActorSubsystem); EAL = U.EditorAssetLibrary; AU = U.GeometryScript_AssetUtils; GQ = U.GeometryScript_MeshQueries; GL = U.GeometryScript_List
    FORA = MF.planta()[1]; inv = FORA.inv(); A = {a.get_actor_label(): a for a in EA.get_all_level_actors()}; w = U.get_editor_subsystem(U.UnrealEditorSubsystem).get_editor_world(); S = {}
    todas = {p.split('.')[-1]: p.split('.')[0] for p in EAL.list_assets('/Game/Fatia1/Malhas', True)}      # parte sempre da original
    for n in ORDEM:
        c = A[n].get_component_by_class(U.StaticMeshComponent); m = c.static_mesh
        if m.get_name().endswith('_nivel') and not mede_so: m = EAL.load_asset(todas[m.get_name()[:-6]])
        d = U.DynamicMesh(); AU.copy_mesh_from_static_mesh(m, d, U.GeometryScriptCopyMeshFromAssetOptions(), U.GeometryScriptMeshReadLOD())
        T = A[n].get_actor_transform(); V = []
        for v in GL.convert_vector_list_to_array(vetor(GQ.get_all_vertex_positions(d, False), U.GeometryScriptVectorList)): q = U.MathLibrary.transform_location(T, v); V.append(inv.p((q.x/100, q.z/100, q.y/100)))
        S[n] = dict(c=c, m=m, d=d, T=T, V=V, x0=min(p[0] for p in V), x1=max(p[0] for p in V))
    def borda(n, lado): s = S[n]; x = s[lado]; return Perfil([(p[2], p[1]) for p in s['V'] if abs(p[0]-x) < .10 and p[2] >= -.02 and -.135 < p[1] < .1])
    B = {n: (borda(n, 'x0'), borda(n, 'x1')) for n in ORDEM}; zs = [i*.05 for i in range(0, 133)]; antes = {}; alvo = {}
    for a, b in zip(ORDEM, ORDEM[1:]):
        antes[a+'|'+b] = round(max(abs(B[a][1](z)-B[b][0](z)) for z in zs)*100, 1); f = 1. if b == 'chao_14' else 0. if a == 'chao_14' else .5      # a 14 é a que nasceu sem sarjeta: quem cede é ela
        alvo[a, b] = (lambda z, p=B[a][1], q=B[b][0], f=f: p(z)*f+q(z)*(1-f))
    if mede_so: return antes
    def alem(x, z=6.72):                                 # a altura do chão logo depois da placa
        p = FORA.p((x, .6, z)); q = FORA.p((x, -.6, z)); h = U.SystemLibrary.line_trace_single(w, U.Vector(p[0]*100, p[2]*100, p[1]*100), U.Vector(q[0]*100, q[2]*100, q[1]*100), U.TraceTypeQuery.TRACE_TYPE_QUERY1, True, [], U.DrawDebugTrace.NONE, True)
        if not h: return None
        t = h.to_tuple(); return inv.p((t[5].x/100, t[5].z/100, t[5].y/100))[1]
    mexeu = {}; ponta = {}
    for n, x, k in (('chao_canto', S['chao_canto']['x0']-.06, 0), ('chao_18', S['chao_18']['x1']+.06, 1)):       # nas duas pontas a rua continua mais alta: sobe em rampa
        ponta[n, k] = Perfil([(i*.1, h) for i in range(0, 67) for h in [alem(x, i*.1)] if h is not None and abs(h) < .12])
    for i, n in enumerate(ORDEM):
        s = S[n]; e, r = ORDEM[i-1] if i else None, ORDEM[i+1] if i+1 < len(ORDEM) else None; x0, x1 = s['x0'], s['x1']
        def dy(x, z):
            k = suave((z+.5)/.5) if n == 'chao_canto' else 1.; o = 0.
            if (n, 0) in ponta: o += (ponta[n, 0](z)-B[n][0](z))*suave(1-(x-x0)/ALCANCE)*k
            if (n, 1) in ponta: o += (ponta[n, 1](z)-B[n][1](z))*suave(1-(x1-x)/ALCANCE)*k
            if e: o += (alvo[e, n](z)-B[n][0](z))*suave(1-(x-x0)/ALCANCE)*k
            if r: o += (alvo[n, r](z)-B[n][1](z))*suave(1-(x1-x)/ALCANCE)*k
            return o
        fim = {}; F = {}                                 # a beira do fundo encontra o chão que continua
        for p in s['V']:
            if p[2] > 6.5 and -.135 < p[1] < .1: F.setdefault(round(p[0]*4), []).append(p[1]+dy(p[0], p[2]))
        for k, v in F.items(): h = alem(k/4); fim[k] = max(-.08, min(.08, h-mediana(v))) if h is not None and abs(h-mediana(v)) < .12 else 0.
        def df(x): k = int(x*4//1); t = x*4-k; a_ = fim.get(k, fim.get(k+1, 0.)); b_ = fim.get(k+1, a_); return a_+(b_-a_)*t
        N = []; mx = 0.; ti = s['T']
        for p in s['V']:
            o = (dy(p[0], p[2])+df(p[0])*suave(1-(6.6-p[2])/1.1)) if p[2] > -.5 else 0.; mx = max(mx, abs(o)); q = FORA.p((p[0]+(.025 if (n, 1) in ponta and p[0] > x1-.02 else -.025 if (n, 0) in ponta and p[0] < x0+.02 else 0.), p[1]+o, p[2]+(.025 if p[2] > 6.585 else 0.))); N.append(U.MathLibrary.inverse_transform_location(ti, U.Vector(q[0]*100, q[2]*100, q[1]*100)))
        U.GeometryScript_MeshEdits.set_all_mesh_vertex_positions(s['d'], vetor(GL.convert_array_to_vector_list(N), U.GeometryScriptVectorList))
        cam = PASTA+'/'+s['m'].get_name()+'_nivel'; novo = EAL.load_asset(cam) if EAL.does_asset_exist(cam) else EAL.duplicate_asset(s['m'].get_path_name().split('.')[0], cam)
        op = U.GeometryScriptCopyMeshToAssetOptions(); op.set_editor_property('enable_recompute_normals', False); op.set_editor_property('enable_recompute_tangents', False); op.set_editor_property('replace_materials', False)
        AU.copy_mesh_to_static_mesh(s['d'], novo, op, U.GeometryScriptMeshWriteLOD()); EAL.save_asset(cam, False); mats = s['c'].get_materials(); s['c'].set_static_mesh(novo); [s['c'].set_material(j, x) for j, x in enumerate(mats)]; mexeu[n] = round(mx*100, 1)
    for n in ('caixa_piso_de_seguranca_rua', 'caixa_piso_de_seguranca_canto'):
        a = A[n]; p = a.get_actor_location(); p.z = (FORA.p((0, PISO, 0))[1])*100; a.set_actor_location(p, False, False)
    return dict(degrau_antes_cm=antes, mexeu_cm=mexeu)
