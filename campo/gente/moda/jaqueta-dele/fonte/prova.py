# prova da jaqueta sozinha, sem manequim: sol baixo e parede de reboco, a mesma luz da foto da Obra
import foto,sys;from foto import *
PF='../../../../../campo/unreal/prontos/palmeiral-fileira/'
def pano_forro():
    m=bpy.data.materials.new('forro');m.use_nodes=True;t=m.node_tree;N=t.nodes;L=t.links;b=N['Principled BSDF'];u=N.new('ShaderNodeUVMap');u.uv_map='metros';v=N.new('ShaderNodeVectorMath');v.operation='SCALE';v.inputs['Scale'].default_value=1/.12;L.new(u.outputs[0],v.inputs[0])
    def tx(f,c):i=N.new('ShaderNodeTexImage');i.image=img(f,c);L.new(v.outputs[0],i.inputs[0]);return i.outputs[0]
    L.new(tx(W+'tex/forro_cor.jpg',True),b.inputs['Base Color']);nm=N.new('ShaderNodeNormalMap');nm.uv_map='metros';L.new(tx(W+'tex/forro_normal.jpg',False),nm.inputs['Color']);L.new(nm.outputs[0],b.inputs['Normal']);b.inputs['Roughness'].default_value=.55;b.inputs['Sheen Weight'].default_value=.3;return m
def parede(p0,ex,ez,w,h,nome,tile):
    q=[p0,p0+ex*w,p0+ex*w+ez*h,p0+ez*h];uv=np.array([[0,0],[w/tile,0],[w/tile,h/tile],[0,h/tile]]);o=malha('parede',q,[(0,1,2),(0,2,3)],uv,uv);m=bpy.data.materials.new(nome);m.use_nodes=True;t=m.node_tree;N=t.nodes;L=t.links;b=N['Principled BSDF']
    def tx(f,c):i=N.new('ShaderNodeTexImage');i.image=img(PF+f,c);return i.outputs[0]
    L.new(tx(nome+'_cor.jpg',True),b.inputs['Base Color']);s=N.new('ShaderNodeSeparateColor');L.new(tx(nome+'_orm.jpg',False),s.inputs[0]);L.new(s.outputs[1],b.inputs['Roughness']);nm=N.new('ShaderNodeNormalMap');nm.uv_map='atlas';L.new(tx(nome+'_normal.jpg',False),nm.inputs['Color']);L.new(nm.outputs[0],b.inputs['Normal']);o.data.materials.append(m)
def cena_sol(alvo,dire,dist,lente,px,saida,am,sol=(-.75,-1,.62),fs=5.0,ceu=.55,noite=0):
    sc=bpy.context.scene;al=Vector(alvo);d=Vector(dire).normalized();c=bpy.data.cameras.new('c');c.lens=lente;co=bpy.data.objects.new('c',c);co.location=al+d*dist;co.rotation_euler=(al-co.location).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(co);sc.camera=co
    if dist<.7:c.dof.use_dof=True;c.dof.focus_distance=dist*.985;c.dof.aperture_fstop=11
    w=sc.world=bpy.data.worlds.new('w');w.use_nodes=True;b=w.node_tree.nodes['Background'];b.inputs[0].default_value=(.50,.63,.86,1);b.inputs[1].default_value=ceu
    l=bpy.data.lights.new('sol','SUN');l.energy=fs;l.angle=.012;l.color=(1,.86,.68);o=bpy.data.objects.new('sol',l);o.rotation_euler=(-Vector(sol)).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o)
    sc.render.engine='CYCLES';sc.cycles.samples=am;sc.cycles.use_denoising=True;sc.cycles.max_bounces=6;sc.render.resolution_x,sc.render.resolution_y=px;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=.25;sc.render.filepath=saida;sc.render.image_settings.file_format='JPEG';sc.render.image_settings.quality=94;bpy.ops.render.render(write_still=True)
VIS=dict(perto=((-.075,-.055,1.36),(-.35,-1,.12),.40,35),manga=((-.27,.05,1.20),(-1,-.45,.1),.40,35),gola=((.03,.03,1.52),(.35,-1,.35),.40,35),dois=((0,.09,1.22),(-.42,-1,.10),2.0,70),costas=((0,.09,1.22),(.45,1,.12),2.0,70))
def monta(tipo,vista):
    bpy.ops.wm.read_factory_settings(use_empty=True);d=pickle.load(open(W+'ele_jaqueta_m.pkl','rb'));q=d[tipo];o=malha('jaq',q['x'],q['f'],q['uv'],q['m'],q['n']);o.data.materials.append(mat_peca('ele_jaqueta',tipo,'couro2',.06,.90,kc=.45))
    r=d['forro'];o=malha('forro',r['x'],r['f'],None,None,r['n']);l=o.data.uv_layers.new(name='metros');l.data.foreach_set('uv',r['m'][np.asarray(r['f']).ravel()].ravel().astype('f'));o.data.materials.append(pano_forro())
    import acess;ex=[e for e in extras('ele',tipo) if e['peca']=='jaqueta'];acess.poe(ex,'ele')
    X=np.array
    if vista!='costas':parede(X([-2.5,.62,.0]),X([1.,0,0]),X([0,0,1.]),5,3,'T_pf_reboco',.8)
    else:parede(X([2.5,-.55,.0]),X([-1.,0,0]),X([0,0,1.]),5,3,'T_pf_reboco',.8)
if __name__=='__main__':
    dd=pickle.load(open(W+'ele_jaqueta_m.pkl','rb'));j=dd['jogo'];ip=dd['ordem'].index('manga-');n_=j['ncorpo'];ii=np.where(j['pn'][:n_]==ip)[0];i_=ii[np.argmin(np.linalg.norm(j['m'][ii]-[.006,-.475],axis=1))];p_=j['x'][i_];nn_=j['n'][i_];VIS['remendo']=(tuple(p_+[0,0,.03]),tuple(nn_+np.array([-.25,-.35,.15])),.40,45)
    v,tipo,px,am,sai=sys.argv[1],sys.argv[2],[int(a) for a in sys.argv[3].split('x')],int(sys.argv[4]),sys.argv[5];monta(tipo,v);a=VIS[v];so=(-.95,-1,.72) if v!='costas' else (.95,1,.72);cena_sol(a[0],a[1],a[2],a[3],px,sai,am,sol=so)
