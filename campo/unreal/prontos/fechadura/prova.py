# Foto colada, montada com os GLB como eles vão para a Unreal. python3 prova.py comum quente|rua saida.jpg [mixa_inteira|partida|nada] [giro]
import bpy,math,os,sys; from mathutils import Vector
AQ=os.path.dirname(os.path.abspath(__file__)); n,luz,OUT=sys.argv[1:4]; MX=sys.argv[4] if len(sys.argv)>4 else 'nada'; G=float(sys.argv[5]) if len(sys.argv)>5 else 0; bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
def poe(f): a=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f'{AQ}/{f}'); return {o.name:o for o in set(bpy.data.objects)-a}
if n!='mixas':
    F=poe(f'fechadura-{n}.glb'); poe(f'porta-{n}.glb'); mi=F['miolo']; mi.rotation_mode='XYZ'; mi.rotation_euler=(0,math.radians(G),0); p1=dict(comum=.0069,reforcada=.0139,multiponto=.0107)[n]
    if MX!='nada':
        X=poe('mixa.glb'); 
        for k,o in X.items():
            if (MX=='mixa_inteira')!=(k=='mixa_inteira'): bpy.data.objects.remove(o); continue
            o.rotation_mode='XYZ'; o.rotation_euler=(0,math.radians(G+24),0); o.location=Vector(o.location)+Vector((0,-p1,-.0008))
else:
    X=poe('mixa.glb'); poe('porta-reforcada.glb'); [setattr(o,'rotation_mode','XYZ') for o in X.values()]      # de perfil, para ver a dobra, a fita e a quebra
    from mathutils import Matrix
    def vira(o,x,z,g,p=.006): c=o.location.copy(); o.matrix_world=Matrix.Translation((x,-p,z))@Matrix.Rotation(math.radians(g),4,'Y')@Matrix.Rotation(math.radians(-90),4,'Z')
    vira(X['mixa_inteira'],.050,.085,24); vira(X['mixa_partida_cabo'],.050,.046,24); vira(X['mixa_partida_toco'],.030,.012,55,.004)
def area(p,a,w,h,en,c):
    l=bpy.data.lights.new('a','AREA'); l.shape='RECTANGLE'; l.size=w; l.size_y=h; l.energy=en; l.color=c; o=bpy.data.objects.new('a',l); o.location=p; o.rotation_euler=(Vector(a)-Vector(p)).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(o); o.visible_camera=False
W=bpy.data.worlds.new('w'); sc.world=W; W.use_nodes=True; nt=W.node_tree; bg=nt.nodes.get('Background') or nt.nodes.new('ShaderNodeBackground'); ou=nt.nodes.get('World Output') or nt.nodes.new('ShaderNodeOutputWorld'); nt.links.new(bg.outputs[0],ou.inputs[0]); e=nt.nodes.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load(f'{AQ}/../../../carros/visor/hdri/rua-noite.hdr'); m=nt.nodes.new('ShaderNodeMapping'); c=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(c.outputs['Generated'],m.inputs[0]); nt.links.new(m.outputs[0],e.inputs[0]); m.inputs['Rotation'].default_value=(0,0,math.radians(200)); nt.links.new(e.outputs[0],bg.inputs[0])
if luz=='quente': bg.inputs[1].default_value=.35; area((-.42,-.40,.52),(0,0,.02),.07,.07,2.6,(1,.60,.29)); area((-.1,-1.6,.5),(0,0,0),.9,.5,6.0,(1,.74,.48)); area((.75,-.35,.05),(0,0,0),.10,.55,.55,(.50,.68,1))
else: bg.inputs[1].default_value=.42; area((.50,-.62,1.00),(0,0,0),.12,.05,3.6,(.80,.90,1)); area((-.9,-.7,.25),(0,0,0),.5,.10,.65,(1,.33,.10)); area((-.2,-1.9,.2),(0,0,0),.10,.9,.9,(.40,.62,1))
cd=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',cd); sc.collection.objects.link(o); sc.camera=o; DI=float(os.environ.get('DIST','.200')); al=Vector((-.014,-.012,.030)) if DI<.3 else Vector((-.045,-.01,.012)); o.location=al+Vector((.060,-.182,.034)).normalized()*DI
if n=='mixas': al=Vector((-.014,-.010,.026)); o.location=al+Vector((.02,-.19,.05)).normalized()*.200
o.rotation_euler=(al-o.location).to_track_quat('-Z','Y').to_euler(); cd.lens=36 if n!='mixas' else 32; cd.clip_start=.01; cd.dof.use_dof=True; cd.dof.focus_distance=(Vector((0,-.010,.004))-o.location).length if n!='mixas' else .197; cd.dof.aperture_fstop=5.6 if n!='mixas' else 11; cd.dof.aperture_blades=7
R=sc.render; sc.cycles.samples=int(os.environ.get('AM','96')); R.engine='CYCLES'; sc.cycles.use_denoising=True; sc.cycles.max_bounces=6; sc.cycles.sample_clamp_indirect=3; R.resolution_x,R.resolution_y=[int(v) for v in os.environ.get('RES','1600x1000').split('x')]; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=float(os.environ.get('EV','.55')); R.image_settings.file_format='JPEG'; R.image_settings.quality=93; R.filepath=os.path.abspath(OUT); bpy.ops.render.render(write_still=True)
