"""Ficha dos seis no MetaHuman Creator (Unreal 5.8 ou mais nova). Rode no Python do editor:  py "caminho/ficha.py"
Antes: plugin MetaHuman Character ligado e seis personagens criados à mão, chamados ELE_1, ELE_2, ELE_3, ELA_1, ELA_2, ELA_3, na pasta PASTA.
Faz o que é número: medida do corpo, rugosidade, sarda, vermelhos, pupila e veia do olho. Osso do rosto, tom de pele e cor da íris são na mão, pela ficha.md.
NÃO TESTADO: escrito pela documentação. O que a sua versão não tiver, ele pula e escreve no Log. Rode uma vez com SO_LISTA=True: ele só mostra os nomes."""
import unreal
PASTA='/Game/GenteTeste/';SO_LISTA=True
E_={ # altura cm; rugosidade .85 a 1.15; sarda (densidade, força, saturação, tom); vermelho por área; pupila; veia (força, cobertura)
 'ELE_1':dict(altura=179,rug=1.06,sarda=(.15,.10,.5,.5),verm=dict(nose=.55,cheeks=.35,under_eye=.30,chin=.15,ears=.35,forehead=.15),pupila=.42,veia=(.50,.45)),
 'ELE_2':dict(altura=183,rug=1.10,sarda=(.0,.0,.5,.5),verm=dict(nose=.35,cheeks=.15,under_eye=.55,chin=.10,ears=.25,forehead=.10),pupila=.38,veia=(.65,.60)),
 'ELE_3':dict(altura=176,rug=1.03,sarda=(.30,.22,.5,.5),verm=dict(nose=.45,cheeks=.45,under_eye=.20,chin=.20,ears=.40,forehead=.25),pupila=.45,veia=(.40,.35)),
 'ELA_1':dict(altura=168,rug=1.02,sarda=(.35,.30,.5,.5),verm=dict(nose=.35,cheeks=.25,under_eye=.40,chin=.10,ears=.20,forehead=.05),pupila=.52,veia=(.35,.35)),
 'ELA_2':dict(altura=165,rug=1.05,sarda=(.20,.18,.5,.5),verm=dict(nose=.25,cheeks=.30,under_eye=.30,chin=.10,ears=.20,forehead=.05),pupila=.48,veia=(.30,.30)),
 'ELA_3':dict(altura=171,rug=1.00,sarda=(.55,.42,.5,.5),verm=dict(nose=.50,cheeks=.40,under_eye=.45,chin=.15,ears=.30,forehead=.10),pupila=.55,veia=(.45,.45))}
S=unreal.get_editor_subsystem(unreal.MetaHumanCharacterEditorSubsystem)
def poe(o,k,v):
    try: o.set_editor_property(k,v);return True
    except Exception as e: unreal.log_warning(f'pulei {k}: {e}');return False
for nome,f in E_.items():
    c=unreal.load_asset(PASTA+nome)
    if not c: unreal.log_warning('falta criar '+nome);continue
    if not S.try_add_object_to_edit(c): unreal.log_warning('não abriu '+nome);continue
    try:
        try: med=S.get_body_constraints(c)
        except TypeError: med=S.get_body_constraints(c,False)
        if SO_LISTA:
            for m in med: unreal.log(f'{nome} medida {m.get_editor_property("name")} = {m.get_editor_property("target_measurement")}')
            unreal.log('áreas de vermelho: '+', '.join(a for a in dir(unreal.MetaHumanCharacterAccentRegions) if a[0]!='_'));unreal.log('desenho de íris: '+', '.join(a for a in dir(unreal.MetaHumanCharacterEyesIrisPattern) if a.isupper()));break
        for m in med:
            if str(m.get_editor_property('name')).lower()=='height': poe(m,'target_measurement',float(f['altura']));poe(m,'is_active',True)
        S.set_body_constraints(c,med);S.commit_body_state(c)
        sk=c.get_editor_property('skin_settings');p=sk.get_editor_property('skin');poe(p,'roughness',f['rug']);poe(sk,'skin',p);fr=sk.get_editor_property('freckles')
        for k,v in zip(('density','strength','saturation','tone_shift'),f['sarda']): poe(fr,k,v)
        poe(sk,'freckles',fr);ac=sk.get_editor_property('accents')
        for k,v in f['verm'].items():
            try: r=ac.get_editor_property(k);poe(r,'redness',v);poe(ac,k,r)
            except Exception as e: unreal.log_warning(f'área {k}: {e}')
        poe(sk,'accents',ac);S.commit_skin_settings(c,sk);ey=c.get_editor_property('eyes_settings')
        for lado in('eye_left','eye_right'):
            o=ey.get_editor_property(lado);pu=o.get_editor_property('pupil');poe(pu,'dilation',f['pupila']+(.02 if lado=='eye_left' else 0));poe(o,'pupil',pu);sc=o.get_editor_property('sclera');poe(sc,'vascularity_intensity',f['veia'][0]);poe(sc,'vascularity_coverage',f['veia'][1]);poe(o,'sclera',sc);poe(ey,lado,o)
        S.commit_eyes_settings(c,ey);unreal.log('pronto '+nome)
    finally: S.remove_object_to_edit(c)
