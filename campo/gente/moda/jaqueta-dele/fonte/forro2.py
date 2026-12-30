import pickle,numpy as np;from scipy.spatial import cKDTree;from junta import dentro,normais;from mathutils.bvhtree import BVHTree;from mathutils import Vector
D=pickle.load(open('ele_jaqueta_m.pkl','rb'));import atlas,jaqueta;A=atlas.Atlas('ele_jaqueta',256);r=D['forro']
def solda(x,f):
    k=np.round(np.asarray(x)*2e4).astype(np.int64);_,ix,inv=np.unique(k,axis=0,return_index=True,return_inverse=True);inv=inv.ravel();f=inv[f];f=f[(f[:,0]!=f[:,1])&(f[:,1]!=f[:,2])&(f[:,0]!=f[:,2])];return np.asarray(x)[ix],f,inv
X,F,inv=solda(r['x'],np.asarray(r['f']));q=D['jogo'];nb=q['ncorpo'];sf=q['f'][(q['f']<nb).all(1)];Sx,Sf,_=solda(q['x'][:nb],sf);h=D['alta'];Hx,Hf,_=solda(h['x'],h['f'])
arv=[BVHTree.FromPolygons([Vector(v) for v in a],b.tolist()) for a,b in((Sx,Sf),(Hx,Hf))]
# tira o forro a menos de 22 mm da cava: ali so a costura do couro aparece
m=np.asarray(r['m']);c=m[np.asarray(r['f'])].mean(1);P=A.cont;cv=np.concatenate([atlas.reta(*np.asarray(k)) if 0 else np.asarray(k) for p in('frente+','frente-','costas') for a,k in P[p] if a.startswith('cava')])
ok=cKDTree(cv).query(c)[0]>.022
def fora(X,F):
    n=np.cross(X[F[:,1]]-X[F[:,0]],X[F[:,2]]-X[F[:,0]]);n/=np.linalg.norm(n,axis=1)[:,None]+1e-12;bad=np.zeros(len(F),bool);mi=1
    for w in((1/3,1/3),(.7,.15),(.15,.7),(.15,.15)):
        p=X[F[:,0]]*(1-w[0]-w[1])+X[F[:,1]]*w[0]+X[F[:,2]]*w[1]
        for t in arv:
            for i in range(len(F)):
                l,nn,j,d=t.find_nearest(Vector(p[i]),.03)
                if l is not None:
                    s=(p[i]-np.array(l))@np.array(nn)
                    if s>-.0008:bad[i]=1
    return bad
F2=inv[np.asarray(r['f'])[ok]];F2=F2[(F2[:,0]!=F2[:,1])&(F2[:,1]!=F2[:,2])&(F2[:,0]!=F2[:,2])];print('antes',fora(X,F2).sum(),'de',len(F2))
x=np.asarray(r['x']);ff=np.asarray(r['f']);dc=cKDTree(cv).query(m[ff].mean(1))[0]
def escapa(x,F):
    """raio do forro para fora tem de bater no couro; se nao bate, o forro esta do lado de fora"""
    n=-np.cross(x[F[:,1]]-x[F[:,0]],x[F[:,2]]-x[F[:,0]]);n/=np.linalg.norm(n,axis=1)[:,None]+1e-12;c=x[F].mean(1);e=np.zeros(len(F),bool)
    for t in arv:
        for i in range(len(F)):
            if t.ray_cast(Vector(c[i]),Vector(n[i]),.06)[0] is None:e[i]=1
    return e
e=escapa(x,ff);print('fura antes',int(e.sum()),'a menos de 60 mm da cava',int((e&(dc<.06)).sum()));keep=~(e&(dc<.06));ff=ff[keep];e=escapa(x,ff);c_=m[ff].mean(1);print('fura depois',int(e.sum()),'onde',np.round(c_[e][:12],3).tolist(),'restam',len(ff));r['f']=ff;D['forro']=r;pickle.dump(D,open('ele_jaqueta_m.pkl','wb'))
