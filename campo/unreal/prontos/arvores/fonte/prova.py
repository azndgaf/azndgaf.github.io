"""Fotos pelo próprio .gltf. python3 prova.py arquivo estacao vistas largura saida [EV] [fim|contra|rasante]"""
from cena import *; import cv2
D=os.path.join(AQ,'..','sibipiruna')+'/'
def abre(arq,est,x=0,y=0,g=0):
    n=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=D+arq+'.gltf')
    for o in set(bpy.data.objects)-n:
        k=o.name.split('.')[0].split('_')
        if k[0] in('folhas','tufos','chao','longe') and k[1]!=est: bpy.data.objects.remove(o); continue
        o.rotation_mode='XYZ'; o.rotation_euler=(0,0,g); o.location=(x,y,0)
        for i,m in enumerate(o.data.materials):
            if m.name.startswith('M_folha'): o.data.materials[i]=FO[0]
            if m.name.startswith(('M_casca','M_caiada')): o.data.materials[i]=FO[1] if 'casca' in m.name else FO[2]      # a cor de vértice é do vento, não pinta
VI.update(folha=((1.9,-3.05,3.15),(1.62,-2.50,3.35),42),contra=((2.5,-3.4,1.6),(.2,1.0,5.2),26),rua=((10.5,-9.5,1.65),(0.,1.,4.6),27),fila=((-16,-9,1.7),(14,6,3.4),28),raiz20=((.95,-.62,.33),(.48,-.10,.04),35))
SOL=dict(dia=(-.55,.35,-.72),fim=(-.75,-.45,-.26),contra=(-.35,-.70,-.42),rasante=(-.90,.25,-.20))
if __name__=='__main__':
    arq,est,vs,w,sai=sys.argv[1:6]; ev=float(sys.argv[6]) if len(sys.argv)>6 else .2; luz=sys.argv[7] if len(sys.argv)>7 else 'dia'; bpy.ops.wm.read_factory_settings(use_empty=True); FO=[mat_folha(),mat_tex('casca','casca'),mat_tex('caiada','caiada')]
    if arq=='fila': [abre(a,est,x,y,g) for a,x,y,g in (('sibipiruna-adulta-l0',-9,0,0),('sibipiruna-calcada',-9,0,0),('sibipiruna-larga-l1',2,1,1.),('sibipiruna-nova-l0',-2.5,-4.5,2.),('sibipiruna-adulta-l1',14,0,2.4),('sibipiruna-larga-l2',26,3,.5),('sibipiruna-adulta-l2',36,-6,1.2),('sibipiruna-adulta-l2',30,14,0),('sibipiruna-larga-l2',48,6,2))]
    else: abre(arq,est); arq=='sibipiruna-adulta-l0' and abre('sibipiruna-calcada',est)
    g=bpy.data.materials.new('chao'); g.use_nodes=True; g.node_tree.nodes['Principled BSDF'].inputs[0].default_value=(.10,.095,.085,1); g.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.9; z=-.002 if arq!='fila' else -.03; r=[(-1.5,-.95),(1.5,-.95),(1.5,1.65),(-1.5,1.65)]; R=[(-90,-90),(90,-90),(90,90),(-90,90)]; V=np.array([(*p,z) for p in r+R],float); obj('chao',V+([-9,0,0] if arq=='fila' else [0,0,0]),None,np.zeros((8,2)),[[4,5,1],[4,1,0],[5,6,2],[5,2,1],[6,7,3],[6,3,2],[7,4,0],[7,0,3]],[g]); w=int(w); S=ceu(w,int(w*.75),int(os.environ.get('AM','28')),ev,SOL[luz]); fs=[]
    if luz in('fim','contra'): bpy.data.lights['sol'].color=(1,.72,.44)
    for v in vs.split(','): f=f'{SAI}p_{est}_{v}.png'; foto(S,*VI[v],f); fs.append(cv2.imread(f))
    if len(fs)%2 and len(fs)>1: fs.append(fs[0]*0)
    cv2.imwrite(sai,np.vstack([np.hstack(fs[i:i+2]) for i in range(0,len(fs),2)]) if len(fs)>1 else fs[0],[1,90])
