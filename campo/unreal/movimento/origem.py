# O movimento importado precisa dizer de que corpo ele veio. Sem isso a Unreal acha que é o do corpo padrão e aplica a proporção duas vezes: ele ficava com 20 cm a mais, de tronco, pescoço e braço.
import unreal
CORPO = dict(Ele='/Game/Protagonistas/Ele/Vestido/SKM_Ele_corpo', Ela='/Game/Protagonistas/Ela/Vestido/SKM_Ela_corpo')
def mede(a, malha):
    Q = unreal.AnimPoseExtensions; o = unreal.AnimPoseEvaluationOptions(); o.set_editor_property('optional_skeletal_mesh', malha); p = Q.get_anim_pose_at_time(a, 0., o)
    return [round(f(p, 'head', unreal.AnimPoseSpaces.WORLD).translation.z, 1) for f in (Q.get_ref_bone_pose, Q.get_bone_pose)]
def conserta(pasta):
    r = {}; E = unreal.EditorAssetLibrary
    for c in E.list_assets(pasta, True):
        n = c.split('/')[-1].split('.')[0]; q = 'Ele' if n.startswith('A_Ele_') else 'Ela' if n.startswith('A_Ela_') else None; a = E.load_asset(c) if q else None
        if not isinstance(a, unreal.AnimSequence): continue
        m = unreal.load_asset(CORPO[q]); v = mede(a, m); a.set_editor_property('retarget_source_asset', unreal.SoftObjectPath(CORPO[q]) if False else m); E.save_loaded_asset(a, False); r[n] = v+[mede(a, m)[1]]       # repouso, antes, depois
    return r
