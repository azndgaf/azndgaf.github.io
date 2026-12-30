"""Prova do culpado: mede osso e volta do corpo, parado e com a animação. No Python do editor (ligue Geometry Script).
CORPOS: malha do corpo de cada um. ATORES (opcional): nome do ator na cena, com a animação rodando (Simulate), para medir o osso esticado.
Sai Saved/corpo_<nome>.json. Mande para campo/gente/. NÃO TESTADO."""
import unreal,json,math,os
CORPOS={'Ele':'/Game/Protagonistas/Ele/Body/SKM_Ele_BodyMesh','Ela':'/Game/Protagonistas/Ela/Body/SKM_Ela_BodyMesh'}
ATORES={}      # ex.: {'Ele':'BP_Ele_1'}
TABELA={'Ele':dict(braco_todo=59.,mao=19.,braco=34.,antebraco=28.5,punho=17.5),'Ela':dict(braco_todo=53.,mao=17.5,braco=27.,antebraco=23.,punho=15.5)}
s=lambda a,b:tuple(x-y for x,y in zip(a,b));p=lambda a,b:sum(x*y for x,y in zip(a,b));no=lambda a:math.sqrt(p(a,a));un=lambda a:tuple(x/(no(a) or 1) for x in a);cz=lambda a,b:(a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def malha(cam):
    dm=unreal.DynamicMesh();unreal.GeometryScript_AssetUtils.copy_mesh_from_skeletal_mesh(unreal.load_asset(cam),dm,unreal.GeometryScriptCopyMeshFromAssetOptions(),unreal.GeometryScriptMeshReadLOD())
    r=unreal.GeometryScript_MeshQueries.get_all_vertex_positions(dm,False);l=next(x for x in(r if isinstance(r,tuple) else (r,)) if isinstance(x,unreal.GeometryScriptVectorList));V=[(v.x,v.y,v.z) for v in unreal.GeometryScript_List.convert_vector_list_to_array(l)]
    r=unreal.GeometryScript_Bones.get_all_bones_info(dm);B=next(x for x in(r if isinstance(r,tuple) else (r,)) if not isinstance(x,unreal.DynamicMesh) and hasattr(x,'__len__'));return dm,V,{str(b.name):(b.world_transform.translation.x,b.world_transform.translation.y,b.world_transform.translation.z) for b in B}
def volta(V,a,b,t,raio):      # raio em 24 direções em volta do osso
    u=un(s(b,a));L=no(s(b,a));c=tuple(x+y*L*t for x,y in zip(a,u));e=un(cz(u,(0,1,0.01)));f=cz(u,e);R=[0]*24
    for v in V:
        q=s(v,c);h=p(q,u)
        if abs(h)>.8: continue
        x,y=p(q,e),p(q,f);r=math.hypot(x,y)
        if r<raio: k=int((math.atan2(y,x)%(2*math.pi))/(2*math.pi)*24)%24;R[k]=max(R[k],r)
    for k in range(24): R[k]=R[k] or (R[k-1]+R[(k+1)%24])/2
    P=[(r*math.cos(k*math.pi/12),r*math.sin(k*math.pi/12)) for k,r in enumerate(R)];return sum(math.dist(P[k-1],P[k]) for k in range(24)),[round(r,2) for r in R]
def ossos(J): return {q:round(no(s(J[a],J[b])),2) for q,a,b in(('braco','upperarm_l','lowerarm_l'),('antebraco','lowerarm_l','hand_l'),('coxa','thigh_l','calf_l'),('canela','calf_l','foot_l'))}
for nome,cam in CORPOS.items():
    if not unreal.EditorAssetLibrary.does_asset_exist(cam): unreal.log_warning('não achei '+cam);continue
    dm,V,J=malha(cam);o=ossos(J);a,b,c=J['upperarm_l'],J['lowerarm_l'],J['hand_l'];m=J.get('middle_03_l');d=dict(nome=nome,ossos_parado=o,altura=round(max(v[2] for v in V)-min(v[2] for v in V),1),braco_todo=round(o['braco']+o['antebraco'],1),mao=round(no(s(m,c))+2.3,1) if m else None)
    d['braco_volta']=round(volta(V,a,b,.55,8)[0],1);F=[volta(V,b,c,k/12,7.5) for k in range(1,13)];d['antebraco_volta']=round(max(f[0] for f in F[1:5]),1);d['punho_volta']=round(min(f[0] for f in F[9:]),1);d['aneis_antebraco_esq']=[f[1] for f in F]
    if nome in ATORES:
        for A in unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world() and unreal.get_editor_subsystem(unreal.EditorActorSubsystem).get_all_level_actors():
            if A.get_actor_label()!=ATORES[nome]: continue
            for k in A.get_components_by_class(unreal.SkeletalMeshComponent):
                if not k.does_socket_exist('lowerarm_l') : continue
                g=lambda q:(lambda v:(v.x,v.y,v.z))(k.get_socket_location(q));d['ossos_animado']=ossos({q:g(q) for q in('upperarm_l','lowerarm_l','hand_l','thigh_l','calf_l','foot_l')});break
        if 'ossos_animado' in d: d['mudou_%']={q:round((d['ossos_animado'][q]/o[q]-1)*100,1) for q in o}
    d['tabela']=TABELA.get(nome);json.dump(d,open(os.path.join(unreal.Paths.project_saved_dir(),f'corpo_{nome}.json'),'w'),indent=1,ensure_ascii=False);unreal.log(str({k:v for k,v in d.items() if k!='aneis_antebraco_esq'}))
