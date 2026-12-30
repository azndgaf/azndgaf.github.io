"""Pinta a cor do vértice do corpo por região, a partir dos ossos. Não depende do UV. Faça numa CÓPIA da malha. NÃO TESTADO na Unreal.
R = junta e ponta do dedo (vermelho) | G = sol (antebraço de fora, dorso da mão, braço abaixo da manga, pescoço) | B = claro (palma, lado de dentro) | A = pelo"""
import unreal,math,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
COPIAS={'/Game/Protagonistas/Ele/Body/SKM_Ele_BodyMesh_Cor':1.,'/Game/Protagonistas/Ela/Body/SKM_Ela_BodyMesh_Cor':0.}      # 1 = pelo na canela também
s=lambda a,b:tuple(x-y for x,y in zip(a,b));p=lambda a,b:sum(x*y for x,y in zip(a,b));no=lambda a:math.sqrt(p(a,a));un=lambda a:tuple(x/(no(a) or 1) for x in a);mais=lambda a,b,k=1.:tuple(x+y*k for x,y in zip(a,b));cz=lambda a,b:(a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def sm(a,b,x): t=min(max((x-a)/(b-a),0),1);return t*t*(3-2*t)
gs=lambda d,r:math.exp(-(d/r)**2)
def seg(v,a,b): d=s(b,a);t=p(s(v,a),d)/p(d,d);return t,no(s(s(v,a),tuple(x*min(max(t,0),1) for x in d)))
def lados(J):
    L=[]
    for k in 'lr':
        a,b,c=J['upperarm_'+k],J['lowerarm_'+k],J['hand_'+k];m=J['middle_01_'+k];u1,u2=un(s(b,a)),un(s(c,b));do=cz(un(s(m,c)),un(s(J['pinky_01_'+k],J['index_01_'+k])));do=un(do)
        if do[2]<0: do=tuple(-x for x in do)      # pose de repouso: o dorso olha para cima
        ext=un(mais(do,u2,-p(do,u2)));L.append(dict(a=a,b=b,c=c,u2=u2,do=do,ext=ext,cot=un(tuple(-x-y for x,y in zip(un(s(a,b)),un(s(c,b))))),nos=[(J[f'{d}_0{i}_{k}'],r,f) for d in('index','middle','ring','pinky','thumb') for i,r,f in((1,1.1,1.),(2,.75,.75),(3,.6,.5)) if f'{d}_0{i}_{k}' in J],joe=J['calf_'+k],pe=J['foot_'+k],lat=1 if a[0]>0 else -1))
    return L
def cor(v,n,L,pes,canela):
    R=G=B=A=0.
    for q in L:
        if v[0]*q['lat']<-1: continue
        t1,d1=seg(v,q['a'],q['b']);t2,d2=seg(v,q['b'],q['c']);dc=no(s(v,q['c']));mao=t2>1. and dc<24;de=p(n,q['ext']);dh=p(n,q['do'])
        if mao:
            for j,r,f in q['nos']:
                x=no(s(v,j))
                if x<4: R=max(R,f*gs(max(x-.6,0),r)*sm(.2,.8,dh))
            G=max(G,.9*sm(-.2,.5,dh));B=max(B,sm(-.15,-.75,dh));A=max(A,.28*sm(.5,.9,dh)*sm(8,4,dc))
        elif 0<=t2<=1. and d2<8: G=max(G,.45+.55*sm(-.5,.6,de));B=max(B,.55*sm(-.1,-.8,de));A=max(A,sm(-.55,.45,de)*(1-.55*sm(.75,1.,t2)))
        elif 0<t1<=1 and d1<10: G=max(G,sm(.44,.52,t1)*(.6+.4*sm(-.4,.5,n[0]*q['lat'])));A=max(A,.4*sm(.7,1.,t1)*sm(-.3,.4,de))
        R=max(R,.9*gs(no(s(v,mais(q['b'],q['cot'],3.2))),2.9)*sm(-.1,.7,p(n,q['cot'])),.8*gs(no(s(v,mais(q['joe'],(0,4.5,0)))),3.6)*sm(.1,.8,n[1]),.3*gs(no(s(v,mais(q['a'],(q['lat']*3.,0,2.5)))),5.)*sm(.2,.9,n[2]))
        if canela: t,d=seg(v,q['joe'],q['pe']);A=max(A,.8 if .1<t<.95 and d<9 else 0)
    if abs(v[0])<10: g=gs(v[2]-pes+2.5,5.5)*sm(9.5,6,abs(v[0]));G=max(G,g*(.75+.25*n[1]));R=max(R,.22*g*sm(.3,.9,n[1]))
    return tuple(min(max(x,0),1) for x in(R,G,B,A))
def pinta(cam,canela):
    from mede_corpo import malha
    dm,V,J=malha(cam);r=unreal.GeometryScript_Normals.get_mesh_per_vertex_normals(dm);l=next(x for x in r if isinstance(x,unreal.GeometryScriptVectorList));N=[un((q.x,q.y,q.z)) for q in unreal.GeometryScript_List.convert_vector_list_to_array(l)];L=lados(J);pes=J['neck_01'][2]
    C=[unreal.LinearColor(*cor(v,n,L,pes,canela)) for v,n in zip(V,N)];cl=unreal.GeometryScript_List.convert_array_to_color_list(C);unreal.GeometryScript_VertexColors.set_mesh_per_vertex_colors(dm,cl);unreal.GeometryScript_AssetUtils.copy_mesh_to_skeletal_mesh(dm,unreal.load_asset(cam),unreal.GeometryScriptCopyMeshToAssetOptions(),unreal.GeometryScriptMeshWriteLOD());unreal.EditorAssetLibrary.save_asset(cam);unreal.log('pintei '+cam)
if __name__=='__main__':
    for c,k in COPIAS.items():
        if unreal.EditorAssetLibrary.does_asset_exist(c): pinta(c,k)
        else: unreal.log_warning('faça a cópia antes: '+c)
