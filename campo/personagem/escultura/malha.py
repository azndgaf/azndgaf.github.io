"""Ela, etapa 2: subdivide (Catmull-Clark, Blender) e devolve a malha densa em numpy. python3 malha.py [nivel]"""
import bpy,sys,os;A=os.path.dirname(os.path.abspath(__file__));niv=int(sys.argv[1]) if len(sys.argv)>1 else 3
sys.path[:0]=[A,A+'/../fabrica'];os.chdir(A+'/../fabrica')
from forma import *
d=np.load('/home/claude/tmp/ela_base.npz');Q=d['Q'];T=d['T'];uI=z['uI'];uM=z['uM']
T=T[(Q[T][:,:,1].min(1)>-27)]
def fam(t): return tuple(sorted(t))
tem={fam(t):i for i,t in enumerate(T.tolist())};gasto=np.zeros(len(T),bool);F=[]
mapa=np.full(40000,-1);mapa[uI]=np.arange(len(uI));_,_,fi,_,_=obj(ICT+'generic_neutral_mesh.obj')
mm=np.full(40000,-1);mm[uM]=nI+np.arange(len(uM));import glob
_,_,fm,_,_=obj(MH+'3dobjs/base.obj')
for fs,mp in((fi,mapa),(fm,mm)):
    for f in fs:
        if len(f)!=4: continue
        g=[int(mp[v]) for v in f]
        if min(g)<0: continue
        for a,b in(((0,1,2),(0,2,3)),((0,1,3),(1,2,3))):
            i,j=tem.get(fam([g[k] for k in a])),tem.get(fam([g[k] for k in b]))
            if i is not None and j is not None and not gasto[i] and not gasto[j]: F.append(g);gasto[i]=gasto[j]=True;break
F+=T[~gasto].tolist();print('quads',int(gasto.sum()/2),'triângulos soltos',int((~gasto).sum()))
us=np.unique(np.concatenate([np.array(f) for f in F]));nv=np.full(len(Q),-1);nv[us]=np.arange(len(us))
me=bpy.data.meshes.new('ela');me.from_pydata(Q[us].tolist(),[],[[int(nv[i]) for i in f] for f in F]);rf=np.full((len(Q),3),0.);rf[:nI]=R;rf[nI:]=Q[nI:]+np.array([0,0,0]);cb=(np.arange(len(Q))<nI).astype(float)
a=me.attributes.new('ref','FLOAT_VECTOR','POINT');a.data.foreach_set('vector',rf[us].astype('f4').ravel());a=me.attributes.new('cab','FLOAT','POINT');a.data.foreach_set('value',cb[us].astype('f4'))
o=bpy.data.objects.new('ela',me);bpy.context.scene.collection.objects.link(o);m=o.modifiers.new('s','SUBSURF');m.levels=m.render_levels=niv;m.boundary_smooth='PRESERVE_CORNERS'
e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).data;n=len(e.vertices);X=np.empty(n*3,'f4');e.vertices.foreach_get('co',X);N=np.empty(n*3,'f4');e.vertices.foreach_get('normal',N);r=np.empty(n*3,'f4');e.attributes['ref'].data.foreach_get('vector',r);cb=np.empty(n,'f4');e.attributes['cab'].data.foreach_get('value',cb);L=np.empty(len(e.loops),'i4');e.loops.foreach_get('vertex_index',L)
np.savez('/home/claude/tmp/ela_densa.npz',X=X.reshape(-1,3),N=N.reshape(-1,3),ref=r.reshape(-1,3),cab=cb,F=L.reshape(-1,4));print('densa',n,'vértices',len(L)//4*2,'triângulos')
