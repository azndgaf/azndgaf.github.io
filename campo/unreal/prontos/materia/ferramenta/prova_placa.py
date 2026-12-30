# python3 prova_placa.py madeira_tampo|inox_chapa luz saida.jpg x z [dist]
from nos import *
def placa(t,fibra=.30,verniz=False,cf_=.0):
    k=K(t); u=uvn(k,'UVMap'); k.uvn='UVMap'; q=k.sep(u); m=k.com(k.mu(q[0],8.),k.mu(q[1],4.)); I=lambda f,v,c=False:k.img(f'{S}/{f}',v,c,cub=True); n=k.dec(I(f'T_{t}_normal.jpg',u)); fi=k.dec(I('T_fibra_normal.jpg',m)); fc=k.sep(I('T_fibra_cor.jpg',m))[0]; o=k.sep(I(f'T_{t}_orm.jpg',u)); c=I(f'T_{t}_cor.jpg',u,True); r=o[1]; b=k.b.inputs
    if verniz:      # verniz: película lisa por cima; onde gastou, só a madeira
        g=k.sep(I('M_madeira_uso.png',u))[0]; ca=k.dec(I('T_esmalte_fino_normal.jpg',m)); c=k.esc(c,k.mf(.80,1.22,fc)); n=k.V('ADD',n,k.mix(k.V('MULTIPLY',ca,(.35,.35,0)),k.V('MULTIPLY',fi,(.33,.33,0)),g)); r=k.ad(r,k.mu(.10,k.mu(g,fc)))
    else: n=k.V('ADD',k.V('MULTIPLY',n,(.333,.333,1)),k.V('MULTIPLY',fi,(fibra*.2,fibra*.2,0))); r=k.ad(r,k.mu(.06,k.su(fc,.5))); k.b.inputs['Anisotropic'].default_value=.45
    return fecha(k,c,r,n,None,o[2])
if __name__=='__main__':
    p,luz,arq=sys.argv[1:4]; al=(float(sys.argv[4]),float(sys.argv[5])); di=float(sys.argv[6]) if len(sys.argv)>6 else .2; t='madeira' if 'mad' in p else 'inox'; sala(); bpy.ops.import_scene.gltf(filepath=f'{S}/{p}.gltf'); o=[o for o in bpy.data.objects if o.type=='MESH'][0]; M=placa(t,verniz=t=='madeira')
    for i in range(len(o.data.materials)): o.data.materials[i]=M
    o.location=(.3,0,.8); c=o.copy(); bpy.context.scene.collection.objects.link(c); c.location=(1.503,0,.8); quadro('par',1.2,.0,1.2,7,2.6,(0,-1,0),liso('par',(.5,.46,.38),.8)).location.y=.031; monta(luz,al); foto(arq,luz,al,di)
