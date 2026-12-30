# Põe na cena da foto a sala do Interiores 2 (campo/unreal/prontos/palmeiral), sem mudar nada dela. Versão "antes": é onde a história começa.
import bpy,json,math,os; from mathutils import Vector,Quaternion
COR={2200:(1,.50,.20),2700:(1,.62,.33),3000:(1,.70,.43),4000:(1,.90,.74),6500:(.80,.90,1.),9000:(.52,.72,1.)}
def poe_sala(O,noite,ve='antes'):
    Q=os.path.abspath(O+'../palmeiral')+'/'; J=json.load(open(Q+'casa.json')); e=json.load(open(O+'encaixe.json'))['origem']; V=lambda p:Vector((p[0],-p[2],p[1])); D=V(e); S=bpy.context.scene; M={}; antes=set(bpy.data.materials)
    def imp(f): a=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=Q+f,import_pack_images=False); return [o for o in bpy.data.objects if o not in a]
    for f in('casca','quarto_provisorio','moveis','mexem'):
        for o in (imp(f+'.gltf') if os.path.exists(Q+f+'.gltf') else []):
            if not o.parent: o.location=o.location+D
            o.name='sala_'+o.name
    for f in sorted({s['arquivo'] for s in J['soltos']}):
        for o in imp(f): M[o.name.split('.')[0]]=o.data; S.collection.objects.unlink(o)
    for s in J['soltos']:
        for u in s['unidades']:
            if ve in u['quando']: o=bpy.data.objects.new('sala_'+s['malha'],M[s['malha']]); S.collection.objects.link(o); o.location=V(u['pos'])+D; q=u['quat']; o.rotation_mode='QUATERNION'; o.rotation_quaternion=Quaternion((q[3],q[0],-q[2],q[1])); o.scale=[u['esc']]*3
    for m in set(bpy.data.materials)-antes:
        T=m.node_tree; b=T and next((n for n in T.nodes if n.type=='BSDF_PRINCIPLED'),None); n=m.name.split('.')[0]
        if not b: continue
        if n in J['forca_do_emissivo_na_foto']: b.inputs['Emission Strength'].default_value=J['forca_do_emissivo_na_foto'][n]*J['acende'].get(n,{}).get(ve,1)
        if n.startswith('M_pm_vidro'):
            c='canelado' in n; [T.links.remove(l) for l in list(b.inputs['Alpha'].links)]; b.inputs['Alpha'].default_value=1; b.inputs['Transmission Weight'].default_value=1; b.inputs['Base Color'].default_value=(.86,.93,.90,1) if c else (.95,.98,.96,1); b.inputs['IOR'].default_value=1.45; o=next(x for x in T.nodes if x.type=='OUTPUT_MATERIAL'); lp=T.nodes.new('ShaderNodeLightPath'); tr=T.nodes.new('ShaderNodeBsdfTransparent'); mx=T.nodes.new('ShaderNodeMixShader'); T.links.new(lp.outputs['Is Shadow Ray'],mx.inputs[0]); T.links.new(b.outputs[0],mx.inputs[1]); T.links.new(tr.outputs[0],mx.inputs[2]); T.links.new(mx.outputs[0],o.inputs[0])
        if n=='M_pm_voal': o=next(x for x in T.nodes if x.type=='OUTPUT_MATERIAL'); tr=T.nodes.new('ShaderNodeBsdfTranslucent'); mx=T.nodes.new('ShaderNodeMixShader'); T.links.new(b.inputs['Base Color'].links[0].from_socket,tr.inputs[0]); T.links.new(b.outputs[0],mx.inputs[1]); T.links.new(tr.outputs[0],mx.inputs[2]); T.links.new(mx.outputs[0],o.inputs[0])
    for o in S.objects:
        if o.name.startswith(('sala_aceso','sala_vidro','sala_P_aceso')): o.visible_shadow=False
    for l in J['luzes']:
        if ve not in l['quando'] or l['nome']=='poste_da_rua' or(l['nome']=='quintal' and not noite): continue
        pt=l['tipo']=='PointLight'; d=bpy.data.lights.new('sala_'+l['nome'],'POINT' if pt else 'AREA'); d.energy=l['lumens']*.034*(1 if pt else .5); d.color=COR[l['kelvin']]; o=bpy.data.objects.new('sala_luz_'+l['nome'],d); S.collection.objects.link(o); o.location=V(l['pos'])+D
        if pt: d.shadow_soft_size=l['raio_fonte_m']
        else: d.shape='RECTANGLE'; d.size,d.size_y=l['tamanho_m']; o.rotation_euler=V(l['aponta']).to_track_quat('-Z','Y').to_euler()
