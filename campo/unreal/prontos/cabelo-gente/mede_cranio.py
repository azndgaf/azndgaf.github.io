"""Mede o crânio do MetaHuman escolhido para eu refazer o cabelo no tamanho dele. No Python do editor:  py "caminho/mede_cranio.py"
Troque CABECAS pelos seus Skeletal Mesh de cabeça (pose parada). Sai Saved/cranio_<nome>.json: só distâncias do meio dos olhos até o couro, 24 x 13 direções. Mande o arquivo para campo/gente/.
NÃO TESTADO: escrito pela documentação do Geometry Script (ligue o plugin)."""
import unreal,json,math,os
CABECAS={'ELE_1':'/Game/GenteTeste/ELE_1/Face/SKM_ELE_1_FaceMesh','ELA_1':'/Game/GenteTeste/ELA_1/Face/SKM_ELA_1_FaceMesh'}
for nome,cam in CABECAS.items():
    sk=unreal.load_asset(cam)
    if not sk: unreal.log_warning('não achei '+cam);continue
    dm=unreal.DynamicMesh();unreal.GeometryScript_AssetUtils.copy_mesh_from_skeletal_mesh(sk,dm,unreal.GeometryScriptCopyMeshFromAssetOptions(),unreal.GeometryScriptMeshReadLOD());r=unreal.GeometryScript_MeshQueries.get_all_vertex_positions(dm,False);lst=next(x for x in (r if isinstance(r,tuple) else (r,)) if hasattr(x,'list') or isinstance(x,unreal.GeometryScriptVectorList));V=unreal.GeometryScript_List.convert_vector_list_to_array(lst);V=[(v.x,v.y,v.z) for v in V]
    zt=max(v[2] for v in V);lad=0 if (max(v[0] for v in V)-min(v[0] for v in V))<(max(v[1] for v in V)-min(v[1] for v in V)) else 1;cab=[v for v in V if v[2]>zt-24]      # 24 cm de cabeça
    eixo_frente=lad;nar=max(cab,key=lambda v:abs(v[eixo_frente]));sinal=1 if nar[eixo_frente]>0 else -1;oz=zt-11.3;of=nar[eixo_frente]*sinal-2.3;D=[]      # olho: meia altura da cabeça, 2,3 cm atrás da ponta do nariz
    for i in range(24):
        for j in range(13):
            a=math.radians(i*15);b=math.radians(-20+j*9);d=(math.cos(b)*math.cos(a),math.cos(b)*math.sin(a),math.sin(b));m=0
            for v in cab:
                p=(v[eixo_frente]*sinal-(of-7.5),v[1-eixo_frente],v[2]-oz);t=sum(x*y for x,y in zip(p,d))
                if t>m and sum(x*x for x in p)-t*t<.8: m=t
            D.append(round(m,2))
    s=os.path.join(unreal.Paths.project_saved_dir(),f'cranio_{nome}.json');json.dump(dict(nome=nome,topo=zt,olho_z=oz,olho_frente=of,centro='7,5 cm atras dos olhos',passos='24 giros de 15 graus a partir da frente, 13 alturas de -20 a 88 graus',cm=D),open(s,'w'));unreal.log('gravei '+s)
