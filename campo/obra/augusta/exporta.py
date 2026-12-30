# cena.blend -> glTF na origem da obra (570, 0, 20), com rua.json no formato de prontos/rua. T=1 python3 exporta.py
import bpy,os,sys,json,shutil,glob,numpy as np; from mathutils import Matrix; AQ=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,AQ); from base import *; from entregas import ENT; TN=int(os.environ.get('T','1')); E=ENT[TN]; S=f'/tmp/pf/au/t{TN}/'; O=UN+f"prontos/{E['pasta']}/"; os.makedirs(O,exist_ok=True); [os.remove(f) for f in glob.glob(O+'*.gltf')+glob.glob(O+'*.bin')]
bpy.ops.wm.open_mainfile(filepath=S+'cena.blend'); C=json.load(open(S+'cena.json')); M=np.eye(4)      # local (x,y,z) -> Blender do mundo (X, -Z, Y)
X=mundo(np.array([[0,0,0],[1,0,0],[0,1,0],[0,0,1.]])); q=np.stack([X[:,0],-X[:,2],X[:,1]],-1); M[:3,3]=q[0]; M[:3,:3]=(q[1:]-q[0]).T; Mw=Matrix(M.tolist())
R3=Mw.to_3x3().to_4x4()
for o in bpy.data.objects:      # giro na malha, só o lugar no nó, igual a prontos/rua
    p=Mw@o.matrix_world.translation
    if o.type=='MESH': o.data.transform(R3)
    o.matrix_world=Matrix.Translation(p)
bpy.context.view_layer.update()
for i in bpy.data.images:
    n=os.path.basename(i.filepath); f=bpy.path.abspath(i.filepath)
    if os.path.exists(f) and n.startswith('T_'): shutil.copy(f,O); i.filepath=O+n
[shutil.copy(f,O) for f in glob.glob(S+'M_au*.png')]; us=set(); tri={}
for a,l in E['arquivos'].items():
    [o.select_set(o.name in l) for o in bpy.data.objects]; us|=set(l); bpy.ops.export_scene.gltf(filepath=O+a+'.gltf',export_format='GLTF_SEPARATE',use_selection=True,export_yup=True,export_apply=True,export_keep_originals=True,export_vertex_color='ACTIVE',export_all_vertex_colors=False,export_animations=False,export_extras=False); j=json.load(open(O+a+'.gltf')); assert all('/' not in i['uri'] and os.path.exists(O+i['uri']) for i in j.get('images',[])),a; tri[a]=sum(C['tri'].get(n,0) for n in l)
    for m in j.get('materials',[]):
        if 'aceso' in m['name']: m.setdefault('extras',{})['forca']=m.get('extensions',{}).get('KHR_materials_emissive_strength',{}).get('emissiveStrength',1)
    json.dump(j,open(O+a+'.gltf','w'),separators=(',',':'))
falta=[o.name for o in bpy.data.objects if o.type=='MESH' and o.name not in us]; print(tri,sum(tri.values()),'FALTOU',falta)
r4=lambda v:[round(float(x),4) for x in v]; ue=lambda p:[round(float(p[0])*100,2),round(float(p[2])*100,2),round(float(p[1])*100,2)]; dirv=lambda a,b:(lambda d:r4(d/np.linalg.norm(d)))(mundo(np.array(b))-mundo(np.array(a)))
LZ=[dict(nome=l['nome'],pos=r4(mundo(np.array(l['p']))),**({'aponta':dirv(l['p'],l['alvo'])} if l['alvo'] else {}),lumens=l['lm'],kelvin=l['K'],nota=l['nota'],**({'cone_graus':round(np.degrees(l['ang']))} if l.get('ang') else {}),unreal=dict(pos_cm=ue(mundo(np.array(l['p']))),tipo=l['tipo'],tamanho_cm=l['tam'] or [round(l['raio']*100,1)])) for l in C['luzes']]
SL=[]
for n,s in C['soltos'].items(): p=mundo(np.array(E['pivo'].get(n,[0,0,0]),float)); SL.append(dict(malha=n,arquivo='solto.gltf',**s,triangulos=C['tri'][n],nota='já no lugar; pivô em pos',pos=r4(p),unreal=dict(pos_cm=ue(p))))
json.dump(dict(trecho=E['nome_trecho'],nome=E['nome'],lado='de lá',z_na_rua=E['z'],x_local=E['x'],origem_no_jogo=[570,0,20],troca=dict(some=E['some'],entra=list(E['arquivos']),vizinho=['../rua-la/'+v for v in E['vizinho']]),soltos=SL,de_fora=E.get('de_fora',[]),luzes=LZ,tecidos=C['tecidos'],esconderijo=E.get('esconderijo'),agua_corre=dict(de=r4(mundo(np.array([E['x'][1],-2.3,0.]))),para=r4(mundo(np.array([E['x'][0],-2.3,0.]))),nota='onde a máscara agua_asfalto tem G: arraste a normal a 0,5 m/s nesse rumo'),triangulos=tri),open(O+'rua.json','w'),ensure_ascii=False,separators=(',',':'))
