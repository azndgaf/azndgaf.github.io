"""Põe os números de alvos.json no MetaHuman Creator (Unreal 5.8+). No Python do editor:  py "caminho/ficha.py"
Antes: duplique o rosto de partida (ficha.md) com o nome do id (nelson, gilson...) na pasta PASTA. Osso do rosto e tom de pele são na mão.
NÃO TESTADO. O que a versão não tiver, pula e escreve no Log. Rode uma vez com SO_LISTA=True para ver os nomes das medidas."""
import unreal,json,os
PASTA='/Game/Elenco/';SO_LISTA=True;AL=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'alvos.json'),encoding='utf-8'))
NOMES=dict(altura=['height'],peito=['chest','bust'],cintura=['waist'],quadril=['hip'],braco=['bicep','upper arm','upperarm'],antebraco=['forearm','lower arm'],punho=['wrist'])      # palavras procuradas no nome da medida
FORA=['length','height','width','front','depth'];S=unreal.get_editor_subsystem(unreal.MetaHumanCharacterEditorSubsystem)
def poe(o,k,v):
    try: o.set_editor_property(k,v);return True
    except Exception as e: unreal.log_warning(f'pulei {k}: {e}');return False
for nome,f in AL.items():
    c=unreal.load_asset(PASTA+nome) if unreal.EditorAssetLibrary.does_asset_exist(PASTA+nome) else None
    if not c: unreal.log_warning('falta criar '+nome);continue
    if not S.try_add_object_to_edit(c): unreal.log_warning('não abriu '+nome);continue
    try:
        try: med=S.get_body_constraints(c)
        except TypeError: med=S.get_body_constraints(c,False)
        if SO_LISTA:
            for m in med: unreal.log(f'{m.get_editor_property("name")} = {m.get_editor_property("target_measurement")}')
            break
        for k,pal in NOMES.items():
            ach=[m for m in med if any(p in str(m.get_editor_property('name')).lower() for p in pal) and (k=='altura' or not any(x in str(m.get_editor_property('name')).lower() for x in FORA))]
            if k=='altura': ach=[m for m in ach if str(m.get_editor_property('name')).lower().strip()=='height']
            if len(ach)!=1: unreal.log_warning(f'{nome} {k}: {len(ach)} medidas com esse nome, faça na mão ({f["corpo_cm"][k]} cm)');continue
            poe(ach[0],'target_measurement',float(f['corpo_cm'][k]));poe(ach[0],'is_active',True)
        S.set_body_constraints(c,med);S.commit_body_state(c);sk=c.get_editor_property('skin_settings');p=sk.get_editor_property('skin');poe(p,'roughness',f['rugosidade']);poe(sk,'skin',p);fr=sk.get_editor_property('freckles');poe(fr,'density',f['sarda'][0]);poe(fr,'strength',f['sarda'][1]);poe(sk,'freckles',fr);ac=sk.get_editor_property('accents')
        for k,v in f['vermelho'].items():
            try: r=ac.get_editor_property(k);poe(r,'redness',v);poe(ac,k,r)
            except Exception as e: unreal.log_warning(f'área {k}: {e}')
        poe(sk,'accents',ac);S.commit_skin_settings(c,sk);ey=c.get_editor_property('eyes_settings')
        for lado in('eye_left','eye_right'): o=ey.get_editor_property(lado);pu=o.get_editor_property('pupil');poe(pu,'dilation',f['pupila']);poe(o,'pupil',pu);sc=o.get_editor_property('sclera');poe(sc,'vascularity_intensity',f['veia_olho'][0]);poe(sc,'vascularity_coverage',f['veia_olho'][1]);poe(o,'sclera',sc);poe(ey,lado,o)
        S.commit_eyes_settings(c,ey);unreal.log('pronto '+nome)
    finally: S.remove_object_to_edit(c)
