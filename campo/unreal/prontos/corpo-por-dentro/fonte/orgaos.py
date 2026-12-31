import numpy as np,trimesh,pickle,re,sys
from scipy import ndimage as nd
from scipy.spatial import cKDTree,ConvexHull,Delaunay
from skimage.measure import marching_cubes
from junta import *
def tampa(v,f):      # fecha as bocas de cada peca com um leque
    m=trimesh.Trimesh(v,f,process=False); m.merge_vertices(digits_vertex=5); v,f=m.vertices,m.faces; e=np.sort(np.vstack([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]),1); u,c=np.unique(e,axis=0,return_counts=True); b=u[c==1]
    if not len(b): return v,f
    import networkx as nx; g=nx.Graph(); g.add_edges_from(b.tolist()); nv=[v]; nf=[f]; n=len(v)
    for q in nx.connected_components(g):
        q=list(q); ce=v[q].mean(0); E=[x for x in g.subgraph(q).edges]; nv.append(ce[None]); nf.append(np.array([[a,b_,n] for a,b_ in E])); n+=1
    return np.vstack(nv),np.vstack(nf)
def malha(ids,tp=False):
    V=[];F=[];n=0
    for i in ids:
        v,f=peca(i)
        if tp: v,f=tampa(v,f)
        V.append(v); F.append(f+n); n+=len(v)
    return trimesh.Trimesh(np.vstack(V),np.vstack(F),process=False)
def solido(m,q,pad=6,fecha=1):       # voxel cheio
    a=m.bounds[0]-pad*q; S=np.ceil((m.bounds[1]-m.bounds[0])/q).astype(int)+2*pad+1; n=int(m.area/(q*q)*14)+2000; p=m.sample(min(n,12000000)); B=np.zeros(S,bool); B[tuple(((p-a)/q+.5).astype(int).T)]=1; B[tuple(((m.vertices-a)/q+.5).astype(int).T)]=1
    B=nd.binary_closing(B,iterations=fecha); return nd.binary_fill_holes(B),a
def pele(B,a,q,s=.9,alvo=30000,maior=1):
    if maior:
        L,k=nd.label(B)
        if k>1: c=np.bincount(L.ravel()); c[0]=0; B=np.isin(L,np.argsort(c)[-maior:])
    v,f,_,_=marching_cubes(nd.gaussian_filter(B.astype(np.float32),s),.5); m=trimesh.Trimesh(v*q+a,f[:,::-1],process=False)
    if m.volume<0: m.invert()
    trimesh.smoothing.filter_taubin(m,iterations=12)
    if len(m.faces)>alvo: m=m.simplify_quadric_decimation(face_count=alvo)
    return m
O={}
def faz(k,ids,q=.0014,s=.9,alvo=30000,maior=1,fecha=1):
    m=malha(ids,True)
    a=m.bounds[0]-10*q; S=np.ceil((m.bounds[1]-m.bounds[0])/q).astype(int)+21; B=np.zeros(S,bool)
    for i in ids:       # peca por peca: cada uma enche sozinha
        p=malha([i],True)
        for f in(fecha,2,4):
            b,c=solido(p,q,pad=8,fecha=f); V=b.sum()*q**3
            if V>p.area*q*2.6: break
        d=np.round((c-a)/q).astype(int); z=np.argwhere(b)+d; z=z[np.all((z>=0)&(z<S),1)]; B[tuple(z.T)]=1
    B=nd.binary_closing(B,iterations=2)
    O[k]=pele(B,a,q,s,alvo,maior); print(k,len(ids),len(O[k].faces),'cm3 %.0f'%(O[k].volume*1e6),flush=True)
C=lambda rx:[e for c in A['concepts'] if re.fullmatch(rx,c['name'].lower()) for e in c['elements']]
if __name__=='__main__':
    faz('figado',acha('^hepatovenous segment|caudate lobe of liver$'),.0016,1.0,34000); faz('estomago',acha('^stomach$')); faz('baco',acha('^spleen$')); faz('rim_e',acha('^left kidney$'),.001); faz('rim_d',acha('^right kidney$'),.001); faz('bexiga',acha('^urinary bladder$'),.001); faz('vesicula',acha('^gallbladder$'),.0008,.8,8000); faz('pancreas',acha('^pancreas$|parenchyma of pancreas'),.0009,.8,16000)
    faz('coracao',acha('^wall of (left|right) atrium|^wall of ventricle|^cavity of (left|right) (atrium|ventricle)'),.0011,.9,44000)
    faz('grosso',acha('ascending colon|transverse colon|descending colon|^rectum|ileocecal|taenia|appendix'),.0012,.8,46000); faz('fino',acha('ileum$|jejunum$|^duodenum'),.0011,.75,90000,maior=4)
    faz('traqueia',acha('^trachea$|main bronchus'),.0008,.8,16000,maior=3); faz('esofago',acha('^esophagus'),.0009,.8,9000); faz('cerebelo',acha('^cerebellum|^pons|medulla|^midbrain'),.0011,.7,26000)
    cer=[p['id'] for p in sis('nervous') if re.search('gyrus|lobe|lobule|white matter|insula|corpus callosum',N(p))]; faz('cerebro',cer,.0008,.55,90000,maior=2)
    # pulmao: o vazio da caixa das costelas, menos coracao, espinha e vasos, acima do diafragma
    q=.0022; co=malha(G['costelas']+acha('intercostal')); d=malha(acha('^diaphragm$')); a=co.bounds[0]-.01; S=np.ceil((co.bounds[1]-co.bounds[0]+.02)/q).astype(int); ys=a[1]+np.arange(S[1])*q; X,Z=np.meshgrid(a[0]+np.arange(S[0])*q,a[2]+np.arange(S[2])*q,indexing='ij'); B=np.zeros(S,bool); cp=malha(G['costelas']+G['coluna']).sample(260000); dp=d.sample(300000)
    top=np.full(X.shape,-9.); ix=((dp[:,0]-a[0])/q+.5).astype(int); iz=((dp[:,2]-a[2])/q+.5).astype(int); ok=(ix>=0)&(iz>=0)&(ix<S[0])&(iz<S[2]); np.maximum.at(top,(ix[ok],iz[ok]),dp[ok,1]); fal=top<-5; top[fal]=nd.distance_transform_edt(fal,return_distances=False,return_indices=True)[0].size*0+1.02; top=nd.maximum_filter(top,5); top=nd.gaussian_filter(top,2)
    for j,y in enumerate(ys):
        s=cp[np.abs(cp[:,1]-y)<.016]
        if len(s)<60 or y>1.455: continue
        h=s[:,[0,2]]; H=Delaunay(h[ConvexHull(h).vertices]); I=H.find_simplex(np.c_[X.ravel(),Z.ravel()]).reshape(X.shape)>=0; I=nd.distance_transform_edt(I)*q>.0135; B[:,j,:]=I&(y>top+.004)
    pts=np.vstack([malha(acha('^wall of|^cavity of (left|right)|arch of aorta|ascending aorta|descending thoracic aorta|superior vena cava|^trachea$|^esophagus|brachiocephalic')).sample(200000),malha(G['coluna']).sample(120000),malha(G['costelas']).sample(200000)]); g=np.argwhere(B)*q+a; t,_=cKDTree(pts).query(g,distance_upper_bound=.02); B[tuple(np.argwhere(B)[t<.0055].T)]=0; cb,ca=solido(malha(acha('^wall of|^cavity of (left|right)')),.0022); g=np.argwhere(B); w=((g*q+a-ca)/.0022+.5).astype(int); ok=np.all((w>=0)&(w<np.array(cb.shape)),1); den=np.zeros(len(g),bool); den[ok]=cb[tuple(w[ok].T)]; B[tuple(g[den].T)]=0
    gx=(a[0]+np.arange(S[0])*q)[:,None,None]
    for k,s in(('pulmao_e',1),('pulmao_d',-1)): b=B&(gx*s>.020); b=nd.binary_opening(b,iterations=4); O[k]=pele(np.pad(b,6),a-6*q,q,2.0,40000); print(k,'litros %.2f'%(O[k].volume*1e3))
    pickle.dump({k:(m.vertices.astype(np.float32),m.faces.astype(np.int32)) for k,m in O.items()},open('orgaos.pkl','wb'))
