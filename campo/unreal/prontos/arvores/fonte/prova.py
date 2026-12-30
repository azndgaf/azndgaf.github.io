"""Fotos pelo próprio .gltf. python3 prova.py arquivo estacao vistas largura saida [EV] [fim|contra|rasante]"""
from cena import *; import cv2
ESP=os.environ.get('ARV_ESP','sibipiruna'); D=os.path.join(AQ,'..',ESP)+'/'
def mat_flor(c):
    m=bpy.data.materials.new('flor'); m.use_nodes=True; t=m.node_tree; b=t.nodes['Principled BSDF']; i=t.nodes.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(f'{SAI}T_ipe_flor_{c}_cor.jpg',check_existing=True); L=t.links.new; L(i.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.55; tr=t.nodes.new('ShaderNodeBsdfTranslucent'); L(i.outputs[0],tr.inputs[0]); x=t.nodes.new('ShaderNodeMixShader'); x.inputs[0].default_value=.48; L(b.outputs[0],x.inputs[1]); L(tr.outputs[0],x.inputs[2]); L(x.outputs[0],t.nodes['Material Output'].inputs[0]); return m
def abre(arq,est,x=0,y=0,g=0):
    n=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=D+arq+'.gltf')
    for o in set(bpy.data.objects)-n:
        k=o.name.split('.')[0].split('_')
        if os.environ.get('ARV_MOSTRA'):
            if o.name.split('.')[0] not in os.environ['ARV_MOSTRA'].split(','): bpy.data.objects.remove(o); continue
        elif o.name.startswith('flor.') or o.name=='flor':
            if 'flor' not in est: bpy.data.objects.remove(o); continue
        elif k[0]=='tapete': pass
        elif k[0]=='vagens' and 'vagens' not in os.environ.get('ARV_NO',''): bpy.data.objects.remove(o); continue
        elif k[0] in('folhas','tufos','chao','longe','flor') and o.name.split('.')[0]!=est and '_'.join(k[1:])!=est and '_'.join(k[1:])!=os.environ.get('ARV_NO','-'): bpy.data.objects.remove(o); continue
        o.rotation_mode='XYZ'; o.rotation_euler=(0,0,g); o.location=(x,y,0)
        for i,m in enumerate(o.data.materials):
            if m.name.startswith('M_folha'): o.data.materials[i]=FO[0]
            if m.name.startswith('M_flor'): o.data.materials[i]=mat_flor(est.split('_')[-1] if 'flor' in est else 'roxo')
            if m.name.startswith(('M_casca','M_caiada')): o.data.materials[i]=FO[1] if 'casca' in m.name else FO[2]      # a cor de vértice é do vento, não pinta
VI.update(folha=((1.9,-3.05,3.15),(1.62,-2.50,3.35),42),contra=((2.5,-3.4,1.6),(.2,1.0,5.2),26),rua=((10.5,-9.5,1.65),(0.,1.,4.6),27),fila=((-16,-9,1.7),(14,6,3.4),28),chao20=((.13,-.27,.17),(.0,.0,.0),38),chao1m=((.75,-1.05,1.15),(.12,.05,0),36),lado=((-11,8,1.65),(0,0,4.8),27),raiz20=((.95,-.62,.33),(.48,-.10,.04),35))
SOL=dict(dia=(-.55,.35,-.72),fim=(-.75,-.45,-.26),contra=(-.35,-.70,-.42),rasante=(-.90,.25,-.20))
def perto_da_folha(pre='folhas'):
    """acha uma folha baixa da borda e põe a câmera embaixo dela, com o sol atrás"""
    o=next(x for x in bpy.data.objects if x.name.startswith(pre)); P=np.zeros(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',P); P=P.reshape(-1,3); s=-np.array(SOL['contra']); s/=np.linalg.norm(s); r=np.hypot(P[:,0],P[:,1]); k=np.where((P[:,2]<5.2)&(r>1.4)&(P[:,:2]@s[:2]>0))[0]; m=P[k[np.argmax(P[k]@s-.6*np.abs(P[k][:,2]-3.6))]]; return tuple(m-s*.62+[0,0,-.05]),tuple(m+np.array([.05,.08,.17])),45
if __name__=='__main__':
    arq,est,vs,w,sai=sys.argv[1:6]; ev=float(sys.argv[6]) if len(sys.argv)>6 else .2; luz=sys.argv[7] if len(sys.argv)>7 else 'dia'; bpy.ops.wm.read_factory_settings(use_empty=True); FO=[mat_folha(),mat_tex('casca','casca'),mat_tex('caiada','caiada') if os.path.exists(SAI+PRE+'caiada_cor.jpg') else None]
    if arq=='fila': [abre(a,est,x,y,g) for a,x,y,g in (('sibipiruna-adulta-l0',-9,0,0),('sibipiruna-calcada',-9,0,0),('sibipiruna-larga-l1',2,1,1.),('sibipiruna-nova-l0',-2.5,-4.5,2.),('sibipiruna-adulta-l1',14,0,2.4),('sibipiruna-larga-l2',26,3,.5),('sibipiruna-adulta-l2',36,-6,1.2),('sibipiruna-adulta-l2',30,14,0),('sibipiruna-larga-l2',48,6,2))]
    elif arq=='chao_ipe':
        abre('ipe-tapete-perto',est); import types
        for o in list(bpy.data.objects):
            if o.type=='MESH':
                if o.name.startswith('tapete_perto_b'): o.location=(.75,.35,0)
                m=bpy.data.materials.new('c'); m.use_nodes=True; t=m.node_tree; b=t.nodes['Principled BSDF']; i=t.nodes.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(f"{SAI}T_ipe_caida_{est.split('_')[-1]}_cor.jpg"); L=t.links.new; L(i.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.62; tr=t.nodes.new('ShaderNodeBsdfTranslucent'); L(i.outputs[0],tr.inputs[0]); x=t.nodes.new('ShaderNodeMixShader'); x.inputs[0].default_value=.45; L(b.outputs[0],x.inputs[1]); L(tr.outputs[0],x.inputs[2]); L(x.outputs[0],t.nodes['Material Output'].inputs[0]); o.data.materials[0]=m
    elif arq=='fila_ipe': [abre(a,e,x,y,g) for a,e,x,y,g in (('ipe-adulto-l0','flor_roxo',-8,1,0),('ipe-novo-l0','flor_amarelo',-3,-4,1.),('ipe-adulto-l1','flor_amarelo',3,3,1.7),('ipe-adulto-l0','folhas_verao',10,-2,.6),('ipe-adulto-l1','flor_branco',16,6,2.),('ipe-adulto-l2','flor_roxo',28,-4,.4),('ipe-adulto-l2','flor_amarelo',34,8,.9),('ipe-adulto-l2','folhas_verao',46,0,.2))]
    else: abre(arq,est); arq=='sibipiruna-adulta-l0' and abre('sibipiruna-calcada',est)
    g=bpy.data.materials.new('chao'); g.use_nodes=True; g.node_tree.nodes['Principled BSDF'].inputs[0].default_value=(.10,.095,.085,1); g.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.9; z=-.002 if arq!='fila' else -.03; r=[(-1.5,-.95),(1.5,-.95),(1.5,1.65),(-1.5,1.65)]; R=[(-90,-90),(90,-90),(90,90),(-90,90)]; V=np.array([(*p,z) for p in r+R],float); obj('chao',V+([-9,0,0] if arq=='fila' else [0,0,0]),None,np.zeros((8,2)),[[4,5,1],[4,1,0],[5,6,2],[5,2,1],[6,7,3],[6,3,2],[7,4,0],[7,0,3]]+([] if 'sibipiruna' in arq or arq=='fila' else [[0,1,2],[0,2,3]]),[g]); w=int(w); S=ceu(w,int(w*.75),int(os.environ.get('AM','28')),ev,SOL[luz]); fs=[]
    if luz in('fim','contra'): bpy.data.lights['sol'].color=(1,.72,.44)
    if 'folha20' in vs: VI['folha20']=perto_da_folha('flor' if 'flor' in est else 'folhas'); print(VI['folha20'])
    for v in vs.split(','): f=f'{SAI}p_{est}_{v}.png'; foto(S,*VI[v],f); fs.append(cv2.imread(f))
    if len(fs)%2 and len(fs)>1: fs.append(fs[0]*0)
    cv2.imwrite(sai,np.vstack([np.hstack(fs[i:i+2]) for i in range(0,len(fs),2)]) if len(fs)>1 else fs[0],[1,90])
