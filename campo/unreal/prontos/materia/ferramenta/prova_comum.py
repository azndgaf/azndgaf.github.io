# python3 prova_comum.py pano textura luz saida.jpg [x z dist fino=areia]: material de três mapas mais o fino de 20 cm
from nos import *
def comum(t,l,fino='areia',forca=.8,chao=None):
    k=K(t); u=uvn(k,'UVMap'); k.uvn='UVMap'; m=k.esc(u,l); I=lambda f,v,c=False:k.img(f'{S}/{f}',v,c); f1=k.esc(m,5.); f2=k.V('ADD',k.esc(k.rot(m,37),5.),(.31,.17,0)); s=k.ss(.45,.55,k.var(.31,1)); n=k.dec(I(f'T_{t}_normal.jpg',u)); nf=k.mix(k.dec(I(f'T_{fino}_normal.jpg',f1)),k.rot(k.dec(I(f'T_{fino}_normal.jpg',f2)),-37),s); cf=k.mf(k.sep(I(f'T_{fino}_cor.jpg',f1))[0],k.sep(I(f'T_{fino}_cor.jpg',f2))[0],s); n=k.V('ADD',n,k.V('MULTIPLY',nf,(forca,forca,0))); o=k.sep(I(f'T_{t}_orm.jpg',u)); c=k.esc(I(f'T_{t}_cor.jpg',u,True),k.mu(k.mf(.72,1.32,cf),k.mf(.75,1.,o[0]))); return fecha(k,c,k.M('MINIMUM',k.ad(o[1],k.mu(.1,k.su(cf,.5))),1.),n)
if __name__=='__main__':
    pn,t,luz,arq=sys.argv[1:5]; al=(float(sys.argv[5]),float(sys.argv[6])) if len(sys.argv)>6 else (1.15,1.1); di=float(sys.argv[7]) if len(sys.argv)>7 else .2; sala(); bpy.ops.import_scene.gltf(filepath=f'{S}/{pn}.gltf'); o=[o for o in bpy.data.objects if o.type=='MESH'][0]; o.data.materials[0]=comum(t,1.2,forca=.35 if t=='tijolo' else .8)
    for a in range(3):
        for b in range(2): c=o.copy(); bpy.context.scene.collection.objects.link(c); c.location=(a*1.2,0,b*1.2)
    bpy.data.objects.remove(o); monta(luz,al); foto(arq,luz,al,di)
