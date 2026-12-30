# python3 prova.py dia|noite saida.jpg "x,altura,z" "x,altura,z" lente [foco]
from cena import *
import sys; from mathutils import Vector
luz,OUT=sys.argv[1:3]; ch=luz=='noite'; B=lambda t:Vector((lambda q:(q[0],-q[2],q[1]))([float(v) for v in t.split(',')])); de,pa=B(sys.argv[3]),B(sys.argv[4]); lente=float(sys.argv[5]); bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
for l in(0,1): V,F,uv=malha_pista(l); faz('pista',V,F,asfalto(ch,l),uv)
def tenta(a,pasta=None):
    if os.path.exists(f'{pasta or S}/{a}.gltf'): return poe_gltf(a,ch,pasta)
    return []
for l,nm in enumerate(NOMES):      # calçada: entra o material de perto no lugar do mapa de longe
    PI={('calcada_' if not c else 'ciclovia_')+nm:calcada(ch,l,c) for c in(False,True)}; globals().setdefault('PISO',{}).update(PI)
for a in('tampas','calcada','canteiro','pecas','vizinho_chao'): tenta(a)
if 'vazio' not in sys.argv:
    for a in('predios','salas','vidro','longe','longe_vidro','rua'): tenta(a,BASE)
    tenta('40_predios',UN+'/exporta/obra')
for o in bpy.data.objects:
    if o.name in PISO: o.data.materials.clear(); o.data.materials.append(PISO[o.name])
W=bpy.data.worlds.new('w'); sc.world=W; W.use_nodes=True; nt=W.node_tree; bg=nt.nodes.get('Background') or nt.nodes.new('ShaderNodeBackground'); ou=nt.nodes.get('World Output') or nt.nodes.new('ShaderNodeOutputWorld'); nt.links.new(bg.outputs[0],ou.inputs[0]); e=nt.nodes.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load(UN+f"/../carros/visor/hdri/rua-{luz}.hdr"); nt.links.new(e.outputs[0],bg.inputs[0])
if not ch:
    k=nt.nodes.new('ShaderNodeTexSky'); tp=[i.identifier for i in k.bl_rna.properties['sky_type'].enum_items]; k.sky_type='MULTIPLE_SCATTERING' if 'MULTIPLE_SCATTERING' in tp else tp[0]; k.sun_disc=False; k.sun_elevation=math.radians(38); k.sun_rotation=math.radians(180-float(os.environ.get('SOL','35'))); hs=nt.nodes.new('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value=.55; nt.links.new(k.outputs[0],hs.inputs['Color']); nt.links.new(hs.outputs[0],bg.inputs[0])
bg.inputs[1].default_value=float(os.environ.get('CEU','.10' if not ch else '.18'))
def area(p,a,w,h,en,c): l=bpy.data.lights.new('a','AREA'); l.shape='RECTANGLE'; l.size=w; l.size_y=h; l.energy=en; l.color=c; o=bpy.data.objects.new('a',l); o.location=B(p); o.rotation_euler=(B(a)-B(p)).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(o)
if not ch: s=bpy.data.lights.new('s','SUN'); s.energy=3.6; s.angle=.0093; s.color=(1,.93,.82); o=bpy.data.objects.new('s',s); o.rotation_euler=(math.radians(52),0,math.radians(float(os.environ.get('SOL','35')))); sc.collection.objects.link(o)
else:
    for x,y,z in((-12,10.8,-25.8),(-12,10.8,-20.9),(43.1,10.8,-25),(43.1,10.8,-20),(12.6,9.3,-53.4),(-5.2,9.3,-49.6),(-43,10.8,-25),(-43,10.8,-21)): area(f'{x},{y},{z}',f'{x},0,{z}',.55,.22,620,(.96,1,1))
    area('9.9,3.6,-6.0','3,.5,-13',.25,.25,18,(.05,1,.35)); area('17.8,4.2,-37.','8,.5,-28',.25,.25,18,(1,.06,.03)); area('16,3.6,-6.5','10,.5,-14',4,.7,140,(1,.72,.38)); area('-14,3.6,-6.5','-8,.5,-14',3,.6,90,(.55,.75,1))
    for x,z in((44,-14),(46,-17),(-46,-26)): [area(f'{x},.7,{z+q}',f'{0},.2,{z}',.16,.12,120,(1,.95,.86)) for q in(-.65,.65)]
c=bpy.data.cameras.new('c'); c.lens=lente; c.clip_start=.02; o=bpy.data.objects.new('c',c); o.location=de; o.rotation_euler=(pa-de).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(o); sc.camera=o
if len(sys.argv)>6: c.dof.use_dof=True; c.dof.focus_distance=float(sys.argv[6]); c.dof.aperture_fstop=8
R=sc.render; R.engine='CYCLES'; sc.cycles.samples=int(os.environ.get('AM','32')); sc.cycles.use_denoising=True; sc.cycles.max_bounces=5; sc.cycles.sample_clamp_indirect=3; R.resolution_x,R.resolution_y=[int(v) for v in os.environ.get('RES','1200x800').split('x')]; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=float(os.environ.get('EV','.7' if luz=='dia' else '.35')); R.image_settings.file_format='JPEG'; R.image_settings.quality=92; R.filepath=os.path.abspath(OUT); bpy.ops.render.render(write_still=True)
