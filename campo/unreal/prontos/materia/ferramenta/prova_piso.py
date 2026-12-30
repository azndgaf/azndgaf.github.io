# python3 prova_piso.py rasante|frente|reflexo saida.jpg [x z]: chão deitado; x, z do jogo
from nos import *; import nos
def piso():
    k=K('piso'); u=uvn(k,'UVMap'); k.uvn='UVMap'; m=k.esc(u,6.); I=lambda f,v,c=False:k.img(f'{S}/{f}',v,c,cub=True); g=k.sep(I('M_piso_uso.png',u))[0]; n=k.dec(I('T_piso_normal.jpg',u)); ri=k.mix(k.dec(I('T_risco_normal.png',m)),k.dec(I('T_risco_normal.png',k.V('ADD',k.esc(k.rot(m,90),.77),(.3,.6,0)))),.5); n=k.V('ADD',n,k.V('MULTIPLY',ri,k.com(k.mf(.12,1.05,g),k.mf(.12,1.05,g),0.))); o=k.sep(I('T_piso_orm.jpg',u)); return fecha(k,I('T_piso_cor.jpg',u,True),o[1],n)
if __name__=='__main__':
    luz,arq=sys.argv[1:3]; ax,az=(float(sys.argv[3]),float(sys.argv[4])) if len(sys.argv)>4 else (.76,.50); sala(); bpy.ops.import_scene.gltf(filepath=f'{S}/piso_pano.gltf'); o=bpy.context.selected_objects[0]; o.data.materials[0]=piso(); sc=bpy.context.scene
    for a in range(-1,3):
        for b in range(2): c=o.copy(); sc.collection.objects.link(c); c.location=(a*1.2,-.3-b*1.2+.0,0)
    bpy.data.objects.remove(o); monta(luz,(1.2,1.1)); bpy.data.objects['piso'].location.z=-.02
    for q in [q for q in sc.objects if q.type=='LIGHT']: bpy.data.objects.remove(q) if luz!='reflexo' else 0
    x,y=ax,-.3-az; quadro('rod',1.2,-.02,1.3,7,2.6,(0,-1,0),liso('rod',(.52,.47,.38),.7))
    def area(p,a,w,en,c): l=bpy.data.lights.new('a','AREA'); l.size=w; l.energy=en; l.color=c; q=bpy.data.objects.new('a',l); q.location=p; q.rotation_euler=(Vector(a)-Vector(p)).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(q)
    if luz=='rasante': area((x-.55,y+.40,.07),(x,y,0),.04,6.,(1,.82,.60))
    if luz=='frente': area((x-.55,y-.2,1.2),(x,y,0),.35,14,(1,.93,.84))
    de,pa={'rasante':((x+.02,y-.05,.21),(x,y,0)),'frente':((x,y-.035,.24),(x,y,0)),'reflexo':((x-.20,y,.20),(x+.10,y,0))}[luz]; c=bpy.data.cameras.new('c'); c.lens=24; c.clip_start=.005; q=bpy.data.objects.new('c',c); q.location=de; q.rotation_euler=(Vector(pa)-Vector(de)).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(q); sc.camera=q; c.dof.use_dof=True; c.dof.focus_distance=(Vector(pa)-Vector(de)).length; c.dof.aperture_fstop=14
    R=sc.render; R.engine='CYCLES'; sc.cycles.samples=int(os.environ.get('AM','24')); sc.cycles.use_denoising=True; sc.cycles.max_bounces=5; sc.cycles.sample_clamp_indirect=4; R.resolution_x,R.resolution_y=[int(v) for v in os.environ.get('RES','1200x900').split('x')]; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; R.image_settings.file_format='JPEG'; R.image_settings.quality=93; R.filepath=os.path.abspath(arq); bpy.ops.render.render(write_still=True)
