"""Mede osso parado contra osso animado, dentro do editor da Unreal (Tools > Execute Python Script).
Troque os caminhos. Passa quando nenhum osso muda mais de 1%.
Escrito pela documentação da API; NÃO foi rodado por quem escreveu. Se um nome mudou na 5.9, o erro diz qual."""
import unreal, json, os

MALHA = "/Game/Protagonistas/Ele/CAMINHO_DO_CORPO"          # SkeletalMesh do corpo MetaHuman
ANIMACOES = ["/Game/Protagonistas/Ele/CAMINHO_DA_ANIMACAO"]  # AnimSequence já no esqueleto do MetaHuman
LADOS = ("l", "r")
CADEIAS = [("clavicle_", "upperarm_"), ("upperarm_", "lowerarm_"), ("lowerarm_", "hand_"), ("thigh_", "calf_"), ("calf_", "foot_"), ("foot_", "ball_")]
for d in ("index", "middle", "ring", "pinky"):
    CADEIAS += [("hand_", d + "_metacarpal_"), (d + "_metacarpal_", d + "_01_"), (d + "_01_", d + "_02_"), (d + "_02_", d + "_03_")]
CADEIAS += [("hand_", "thumb_01_"), ("thumb_01_", "thumb_02_"), ("thumb_02_", "thumb_03_")]
CENTRO = [("pelvis", "spine_01"), ("spine_01", "spine_02"), ("spine_02", "spine_03"), ("spine_03", "spine_04"), ("spine_04", "spine_05"), ("spine_05", "neck_01"), ("neck_01", "neck_02"), ("neck_02", "head")]
E = unreal.AnimPoseExtensions
MUNDO = unreal.AnimPoseSpaces.WORLD

def dist(a, b):
    a, b = a.translation, b.translation
    return ((a.x - b.x) ** 2 + (a.y - b.y) ** 2 + (a.z - b.z) ** 2) ** 0.5

malha = unreal.load_asset(MALHA)
op = unreal.AnimPoseEvaluationOptions()
op.set_editor_property("optional_skeletal_mesh", malha)      # sem isto ele mede o esqueleto padrão, não o corpo dele ou dela
pares = CENTRO + [(a + s, b + s) for s in LADOS for a, b in CADEIAS]
saida = {}
for caminho in ANIMACOES:
    an = unreal.load_asset(caminho)
    dura = an.get_play_length()
    pior = {}
    parado = {}
    for i in range(21):
        pose = E.get_anim_pose_at_time(an, dura * i / 20.0, op)
        nomes = set(str(n) for n in E.get_bone_names(pose))
        for a, b in pares:
            if a not in nomes or b not in nomes:
                continue
            r = dist(E.get_ref_bone_pose(pose, a, MUNDO), E.get_ref_bone_pose(pose, b, MUNDO))
            v = dist(E.get_bone_pose(pose, a, MUNDO), E.get_bone_pose(pose, b, MUNDO))
            parado[a + ">" + b] = r
            if r > 0.01:
                pior[a + ">" + b] = max(pior.get(a + ">" + b, 0.0), abs(v / r - 1.0) * 100.0)
    ruins = sorted(((p, k) for k, p in pior.items() if p > 1.0), reverse=True)
    unreal.log("%s: %s" % (caminho, "PASSA, nenhum osso muda mais de 1%%" if not ruins else "NAO PASSA"))
    for p, k in ruins:
        unreal.log("   %-34s %.1f%%" % (k, p))
    for s in LADOS:
        u, f = "upperarm_%s>lowerarm_%s" % (s, s), "lowerarm_%s>hand_%s" % (s, s)
        if u in parado and f in parado:
            unreal.log("   ombro ao punho %s, parado: %.1f cm (alvo: ele 59, ela 53)" % (s, parado[u] + parado[f]))
    saida[caminho] = {"parado_cm": parado, "pior_por_cento": pior}
arq = os.path.join(unreal.Paths.project_saved_dir(), "mede-osso.json")
with open(arq, "w") as h:
    json.dump(saida, h, indent=1)
unreal.log("gravado em " + arq + ": mande para a Anima em campo/equipe/unreal.md")
