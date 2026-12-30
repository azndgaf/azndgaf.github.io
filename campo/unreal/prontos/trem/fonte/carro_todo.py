"""python3 carro_todo.py barro VISTAS largura saida : o carro inteiro montado, com as peças da Obra (sem assar)"""
from monta import *
import fora,carro
from forma import Obra
def obras():
    """(nome, obra) de cada bloco; o módulo por dentro é o pedaço de 6 m cortado"""
    r={}
    for n,f in (('modulo',fora.modulo),('ponta',fora.ponta),('embaixo',fora.embaixo),('truque',fora.truque)): o=Obra(); f(o); r[n]=o
    carro.LIM[:]=[1.,7.]; return r
LUG=dict(modulo=[(-5.10,0),(0,0),(5.10,0)],ponta=[(0,0),(0,1)],embaixo=[(0,0)],truque=[(-7.0,0),(7.0,0)])
if __name__=='__main__':
    modo,vs,w,saida=sys.argv[1:5]; R=obras(); MB.limpa(); mats=todos({p['mat'] for o in R.values() for p in o.p},modo=='barro')
    for n,o in R.items():
        ob=MB.objetos(o,mats)
        for i,(x,g) in enumerate(LUG[n]):
            for k in ob.values():
                c=k if i==0 else k.copy()
                if i: bpy.context.scene.collection.objects.link(c)
                c.location=(x,0,0); c.rotation_euler=(0,0,math.pi*g)
    S=cena(int(w),int(int(w)*.6),False,int(os.environ.get('AM','20'))); me=bpy.data.meshes.new('chao'); me.from_pydata([(-60,-60,-1.52),(60,-60,-1.52),(60,60,-1.52),(-60,60,-1.52)],[],[(0,1,2,3)]); me.materials.append(MT.simples('chao',(.22,.20,.18),.9)); S.collection.objects.link(bpy.data.objects.new('chao',me)); fs=[]
    for v in vs.split(','): MB.foto(S,v,*VI[v],f'{SAI}t_{v}.png'); fs.append(f'{SAI}t_{v}.png')
    MB.junta_fotos(fs,saida,2 if len(fs)>1 else 1)
