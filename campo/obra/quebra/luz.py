import bpy,math
from mathutils import Vector as V
def luz(p,e,c,t,al,tipo='AREA'):
    d=bpy.data.lights.new('k',tipo); d.energy=e; d.color=c
    if tipo=='AREA': d.size=t
    else: d.shadow_soft_size=t
    o=bpy.data.objects.new('k',d); o.location=p; o.rotation_euler=(V(al)-V(p)).to_track_quat('-Z','Y').to_euler(); bpy.context.scene.collection.objects.link(o); return o
def cena(w=900,h=900,am=24,exp=0.):
    s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.samples=am; s.cycles.use_denoising=True; s.cycles.max_bounces=6; s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; s.view_settings.exposure=exp; s.render.resolution_x=w; s.render.resolution_y=h; s.render.threads_mode='AUTO'
    wd=bpy.data.worlds.new('w'); s.world=wd; wd.use_nodes=True; b=wd.node_tree.nodes['Background']; b.inputs[0].default_value=(.10,.13,.20,1); b.inputs[1].default_value=.5; return s
def tira(P,A,l,arq,f=0,foco=None):
    s=bpy.context.scene; c=s.camera
    if not c: c=bpy.data.objects.new('c',bpy.data.cameras.new('c')); s.collection.objects.link(c); s.camera=c
    c.location=P; c.rotation_euler=(V(A)-V(P)).to_track_quat('-Z','Y').to_euler(); c.data.lens=l; c.data.clip_start=.01; c.data.dof.use_dof=f>0; c.data.dof.focus_distance=(V(foco or A)-V(P)).length; c.data.dof.aperture_fstop=max(f,.5); s.render.filepath=arq; bpy.ops.render.render(write_still=True)
