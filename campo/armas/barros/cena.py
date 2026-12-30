"""estúdio de foto: uso cena.py saida.png skin camera [samples] [larg]"""
import bpy, sys, os, math, numpy as np
from mathutils import Vector, Matrix
TMP=os.environ.get('G9_TMP','/tmp/g9')
def mat(nome, tex, base=TMP):
    m=bpy.data.materials.new(nome); nt=m.node_tree; b=nt.nodes['Principled BSDF']; L=nt.links
    def im(s,cs): 
        n=nt.nodes.new('ShaderNodeTexImage'); n.image=bpy.data.images.load(f'{base}/T_g9_{tex}_{s}.jpg',check_existing=True); n.image.colorspace_settings.name=cs; n.interpolation='Cubic'; return n
    c,no,o=im('cor','sRGB'),im('normal','Non-Color'),im('orm','Non-Color'); s=nt.nodes.new('ShaderNodeSeparateColor'); L.new(o.outputs[0],s.inputs[0]); L.new(s.outputs[1],b.inputs['Roughness']); L.new(s.outputs[2],b.inputs['Metallic'])
    mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=.6; L.new(c.outputs[0],mx.inputs[6]); g=nt.nodes.new('ShaderNodeCombineColor'); [L.new(s.outputs[0],g.inputs[i]) for i in range(3)]; L.new(g.outputs[0],mx.inputs[7]); L.new(mx.outputs[2],b.inputs['Base Color'])
    n=nt.nodes.new('ShaderNodeNormalMap'); L.new(no.outputs[0],n.inputs['Color']); L.new(n.outputs[0],b.inputs['Normal']); return m
def mesa(cor=(.42,.38,.33)):
    bpy.ops.mesh.primitive_plane_add(size=3); return bpy.context.object
def area(loc,alvo,e,sx,sy,cor=(1,1,1)):
    l=bpy.data.lights.new('a','AREA'); l.shape='RECTANGLE'; l.size=sx; l.size_y=sy; l.energy=e; l.color=cor; o=bpy.data.objects.new('a',l); bpy.context.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(alvo)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
def camera(loc,alvo,mm,f=8,rol=0):
    c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); bpy.context.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(alvo)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); c.lens=mm; c.dof.use_dof=True; c.dof.focus_distance=(Vector(alvo)-Vector(loc)).length; c.dof.aperture_fstop=f; c.clip_start=.005; bpy.context.scene.camera=o; return o
def render(saida,larg,alt,am):
    s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.samples=am; s.cycles.use_denoising=True; s.cycles.use_adaptive_sampling=True; s.cycles.max_bounces=8; s.render.resolution_x=larg; s.render.resolution_y=alt; s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; s.render.image_settings.file_format='PNG'; s.render.filepath=saida; bpy.ops.render.render(write_still=True)
def mundo(f=.35,cor=(.75,.82,1)):
    w=bpy.data.worlds.new('w'); bpy.context.scene.world=w; b=w.node_tree.nodes['Background']; b.inputs[0].default_value=(*cor,1); b.inputs[1].default_value=f
