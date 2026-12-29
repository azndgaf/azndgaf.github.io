# Lixeira de poste esmagada entre o para-choque e o cano: dobra em C, uma abraçadeira solta, a tampa salta
import sys,os,pickle; AQ=os.path.dirname(os.path.abspath(__file__)); PT=AQ+'/../perto/'; sys.path[:0]=[AQ,PT]; from ajuda import *; import numpy as np; from amassa import Modelo
SAI='/tmp/q/lix/'; os.makedirs(SAI,exist_ok=True); F=open(PT+'lixeira.py').read(); F=F[F.index("comeca();"):F.index("o=fim('lixeira'")]; c1=F.index("# cano e abraçadeira"); c2=F.index("# lixo\n"); ct=F.index("tampa(); yb="); 
exec(F[:c1]); corpo=list(G); n=len(G); exec(F[c1:c2]); cano=G[n:]; n=len(G); exec(F[c2:]); lixo=G[n:]
dep=bpy.context.evaluated_depsgraph_get(); bpy.context.view_layer.update(); dep=bpy.context.evaluated_depsgraph_get()
for o in G:
    if o.modifiers: me=bpy.data.meshes.new_from_object(o.evaluated_get(dep)); o.modifiers.clear(); o.data=me
cent=lambda o:sum((v.co for v in o.data.vertices),V())/len(o.data.vertices)
tampa_=[o for o in corpo if cent(o).z>1.098]; corpo=[o for o in corpo if o not in tampa_]; braco=[o for o in cano if cent(o).y<YC-.02 or o.name.startswith('tubo') and len(o.data.vertices)<400 and cent(o).z<1.1 and cent(o).z>.5]; cano=[o for o in cano if o not in braco]
M=Modelo(); nu,nz=60,24
def pan(e=0): return np.array([[tuple(pt(-pi+2*pi*i/nu,Z0+(Z1-Z0)*j/nz,e)) for j in range(nz+1)] for i in range(nu)])
C=pan(); I=M.poe(C.reshape(-1,3),3.2,'corpo').reshape(nu,nz+1); M.malha(I,120,16,.012,fechaU=True)
fu=np.array([tuple(p) for p in [V((x,y,Z0+.006)) for x in np.linspace(-.12,.12,9) for y in np.linspace(-.085,.085,7)]]); If=M.poe(fu,.5,'corpo').reshape(9,7); M.malha(If,170,30,.03); M.liga(I[:,0],If.ravel(),2,150,9,.12)
tp=np.array([(x,y,Z1+.03+.028*(1-(x/.21)**2)*(1-(y/.17)**2)) for x in np.linspace(-.20,.20,15) for y in np.linspace(-.158,.158,12)]); It=M.poe(tp,.8,'tampa').reshape(15,12); M.malha(It,130,16,.010); bo=np.unique(np.r_[It[0],It[-1],It[:,0],It[:,-1]]); M.liga(bo,I[:,-1],2,70,.25,.09)
nr,nl=10,42; zs=np.linspace(0,1.214,nl); an=2*pi*np.arange(nr)/nr; cn=np.array([[(.030*math.cos(a),YC+.030*math.sin(a),z) for z in zs] for a in an]); fx=np.array([[z<.03 for z in zs] for a in an]).ravel(); Ic=M.poe(cn.reshape(-1,3),3.6,'cano',fx).reshape(nr,nl); M.malha(Ic,2300,900,.014,fechaU=True); [M.haste(Ic[k],Ic[(k+nr//2)%nr],4000,.03) for k in range(nr//2)]
for z,fo,r in((.60,900,9.),(.98,60,.06)):   # a de cima arrebenta
    a=I[np.abs(C[:,:,2]-z)<.035]; a=a[(M.P()[a][:,1]>.08)&(abs(M.P()[a][:,0])<.07)]; b=Ic[:,np.argmin(abs(zs-z))-1:np.argmin(abs(zs-z))+2].ravel(); print('abraçadeira',M.liga(a,b,3,fo,r,.12))
x0=-.55; obs=[(-.62,-.36-.12,.40,.62,-.36-.12,.40),(-.62,-.36-.12,.55,.62,-.36-.12,.55),(-.60,-.36-.10,.68,.60,-.36-.10,.68),(-.55,-.36-.22,.80,.55,-.36-.22,.80)]
P1=M.roda(obs,[.12,.13,.11,.10],(.25,7.4,0),.122,.6,recuo=.12,rc=.020,pares=[('corpo','corpo',.36),('corpo','cano',.40),('tampa','cano',.4)],atrito=.5)
pickle.dump(dict(hist=M.hist),open(SAI+'h.pkl','wb'))
def junta(os_,nome):
    for o in os_:
        if not o.data.uv_layers: o.data.uv_layers.new(name='metros')
    [q.select_set(False) for q in list(bpy.context.selected_objects)]; [o.select_set(True) for o in os_]; bpy.context.view_layer.objects.active=os_[0]; len(os_)>1 and bpy.ops.object.join(); o=bpy.context.view_layer.objects.active; o.name=o.data.name=nome; return o
R={}
for nome,os_,gr in(('corpo',corpo,['corpo']),('tampa',tampa_,['tampa']),('cano',cano,['cano']),('abracadeiras',braco,['corpo','cano'])):
    if not os_: print('vazio',nome); continue
    o=junta(os_,nome); me=o.data; v=np.zeros(len(me.vertices)*3); me.vertices.foreach_get('co',v); v=v.reshape(-1,3); q,dob=M.veste(v,gr); q[:,2]=np.maximum(q[:,2],.001); o.shape_key_add(name='Basis'); k=o.shape_key_add(name='amassada_c'); k.data.foreach_set('co',q.ravel()); k.value=0
    uv=me.uv_layers[0]; u2=me.uv_layers.new(name='dano'); L=np.zeros(len(me.loops),'i4'); me.loops.foreach_get('vertex_index',L); u=np.zeros((len(L),2)); u[:,0]=np.clip(dob[L]/.9,0,1); u2.data.foreach_set('uv',u.ravel()); R[nome]=(float(np.quantile(dob,.5)),float(dob.max())); at=me.attributes.new('dob','FLOAT','POINT'); at.data.foreach_set('value',np.clip(dob/.9,0,1).astype('f4'))
print(R); [setattr(o,'name','lixo_%02d'%i) for i,o in enumerate(lixo)]
bpy.ops.wm.save_as_mainfile(filepath=SAI+'l.blend')
