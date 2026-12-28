# gabarito.py <id>: quatro vistas retas do carro em escala, para desenhar película (1 px = 2 mm)
import bpy,sys,numpy as np,json,os; from mathutils import Vector
i=sys.argv[1]; out=sys.argv[2]; D=np.load(f'/tmp/{i}.npz'); bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene
me=bpy.data.meshes.new('c'); me.from_pydata(D['v'].tolist(),[],D['f'].tolist()); nm=[str(n) for n in D['nomes']]
cor=dict(pintura=(.9,.9,.9),vidro=(.25,.3,.35),borracha=(.02,.02,.02),plastico=(.12,.12,.12),lanterna=(.7,.05,.05),lente=(.6,.65,.7),refletor=(.7,.7,.7),farol_fundo=(.4,.4,.4),placa=(.95,.95,.6),pneu=(.03,.03,.03),aro=(.6,.6,.6))
for n in nm:
    m=bpy.data.materials.new(n); m.diffuse_color=(*cor.get(n,(.2,.2,.2)),1); me.materials.append(m)
me.polygons.foreach_set('material_index',D['m'].astype(int).tolist()); me.update(); me.normals_split_custom_set_from_vertices(D['n'].tolist()); o=bpy.data.objects.new('c',me); S.collection.objects.link(o)
S.render.engine='BLENDER_WORKBENCH'; sh=S.display.shading; sh.light='STUDIO'; sh.color_type='MATERIAL'; sh.show_cavity=True; S.render.film_transparent=True; S.view_settings.view_transform='Standard'
cam=bpy.data.objects.new('k',bpy.data.cameras.new('k')); S.collection.objects.link(cam); S.camera=cam; cam.data.type='ORTHO'; lo,hi=D['v'].min(0),D['v'].max(0); E=.002; ficha={}
def foto(n,pos,para,u,v,espelho):
    w,h=u[1]-u[0],v[1]-v[0]; cam.data.ortho_scale=max(w,h); S.render.resolution_x=int(w/E); S.render.resolution_y=int(h/E); cam.location=pos; cam.rotation_euler=(Vector(para)-Vector(pos)).to_track_quat('-Z','Y').to_euler(); S.render.filepath=f'{out}/{i}-{n}.png'; bpy.ops.render.render(write_still=True); ficha[n]=dict(img=f'{i}-{n}.png',u=[round(float(a),3) for a in u],v=[round(float(a),3) for a in v],mm_por_px=2,**espelho)
x=(lo[0]-.05,hi[0]+.05); z=(0,float(hi[2]) if hi[2]<1.6 else 1.6); y=(-1.05,1.05); cx,cz=(x[0]+x[1])/2,(z[0]+z[1])/2
os.makedirs(out,exist_ok=True)
foto('lado-direito',(cx,-9,cz),(cx,0,cz),x,z,dict(eixo_u='x para a direita (frente do carro à direita)',eixo_v='altura'))
foto('lado-esquerdo',(cx,9,cz),(cx,0,cz),x,z,dict(eixo_u='x para a esquerda (frente do carro à esquerda)',eixo_v='altura'))
foto('frente',(9,0,cz),(0,0,cz),y,z,dict(eixo_u='y para a direita (esquerda do carro à direita)',eixo_v='altura')); foto('tras',(-9,0,cz),(0,0,cz),y,z,dict(eixo_u='y para a esquerda',eixo_v='altura'))
cam.rotation_euler=(0,0,0); w,h=x[1]-x[0],2.1; cam.data.ortho_scale=max(w,h); S.render.resolution_x=int(w/E); S.render.resolution_y=int(h/E); cam.location=(cx,0,9); cam.rotation_euler=(0,0,0); S.render.filepath=f'{out}/{i}-cima.png'; bpy.ops.render.render(write_still=True); ficha['cima']=dict(img=f'{i}-cima.png',u=[round(float(a),3) for a in x],v=list(y),mm_por_px=2,eixo_u='x para a direita (frente à direita)',eixo_v='y para cima (esquerda do carro em cima)')
json.dump(ficha,open(f'{out}/{i}.json','w'),ensure_ascii=False,indent=1)
