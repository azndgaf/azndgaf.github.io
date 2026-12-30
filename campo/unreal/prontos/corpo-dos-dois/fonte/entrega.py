import numpy as np,json,sys,bpy,osso as o,pele as pl,prova_corpo as pc,glb,corpo as cp
from scipy.spatial import cKDTree
R='/home/claude/tmp/ent2/gente/roupa/';me={}
for n in('ele','ela'):
    X0,_=o.corpo(n);X,F,W=o.usa(n);b=np.load(o.T+f'base_{n}.npz')
    # corpo mais leve, mesmo peso, com as máscaras de pele na cor do vértice
    N=pl.normais(X,F);m=pl.mascaras(n,X,N,W);C=np.stack([np.clip(m['junta']+m['dedo']*.6,0,1),np.clip(m['sol'],0,1),np.clip(m['claro'],0,1),np.clip(m['pelo'],0,1)],1)
    bpy.ops.wm.read_factory_settings(use_empty=True);u=np.unique(F);r=np.full(len(X),-1);r[u]=np.arange(len(u));a=bpy.data.meshes.new('c');a.from_pydata(X[u].tolist(),[],r[F].tolist());ob=bpy.data.objects.new('c',a);bpy.context.scene.collection.objects.link(ob);mo=ob.modifiers.new('d','DECIMATE');mo.ratio=.16;e=ob.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh();e.calc_loop_triangles();V=np.array([v.co for v in e.vertices]);T=np.array([t.vertices for t in e.loop_triangles]);i=cKDTree(X).query(V)[1]
    print(n,'corpo',len(T),'triângulos %.1f MB'%glb.grava(f'ent/{n}_corpo.glb',n,[dict(nome=f'{n}_corpo',V=V,F=T,W=W[i],C=C[i],cor=pl.TOM[n])]))
    # roupa pronta: acompanha o corpo novo e ganha osso
    D=X-X0;K=cKDTree(X0)
    for q in(['camiseta','jaqueta'] if n=='ela' else ['jaqueta']):
        g,ac=glb.le(R+f'{n}_{q}.glb');pa=[]
        for nd in g['nodes']:
            ms=g['meshes'][nd['mesh']]
            for p in ms['primitives']:
                P=ac(p['attributes']['POSITION']).astype(float)*100;kk=min(120,len(X0));d,i=K.query(P,k=48,workers=-1);w=np.exp(-((d-d[:,:1])/1.6)**2);w/=w.sum(1,keepdims=True)
                if 'botao' in ms['name']: ce=P.mean(0);d,i=K.query(ce,k=48);w=np.exp(-((d-d[0])/1.6)**2);w/=w.sum();P=P+(D[i]*w[:,None]).sum(0);Wp=np.repeat((W[i]*w[:,None]).sum(0)[None],len(P),0)
                else: P=P+(D[i]*w[...,None]).sum(1);Wp=(W[i]*w[...,None]).sum(1)
                mt=json.loads(json.dumps(g['materials'][p['material']]));pa.append(dict(nome=nd['name'],V=P,F=ac(p['indices']).astype(int).reshape(-1,3),N=ac(p['attributes']['NORMAL']),W=Wp,uv=[ac(p['attributes'][f'TEXCOORD_{k}']) for k in(0,1) if f'TEXCOORD_{k}' in p['attributes']],mat=mt))
        print(' ',q,'%.1f MB'%glb.grava(f'ent/roupa/{n}_{q}.glb',n,pa,{k:g[k] for k in('images','textures','samplers') if k in g}))
    P,rr=pl.pelo(n,X,F,N,W,26000 if n=='ele' else 9000);np.savez(f'fios_{n}_braco.npz',curto_P=P,curto_r0=rr,curto_r1=rr*.35,curto_tom=np.full(len(P),1.6))
    ch=X[:,1].min();j={b:(np.round(o.junta(n,b)-[0,ch,0],2)).tolist() for b in o.NO};me[n]=dict(medidas={k:round(float(v),1) for k,v in cp.medidas(n,X,W,lambda b:o.junta(n,b)).items()},juntas_cm_do_chao=j,olho_cm_do_chao=round(-ch,2))
    po={k:{b:np.round(M[o.IX[b]],5).tolist() for b in o.NO} for k,M in o.poses(n).items()};json.dump(dict(como='matriz 4x4 por osso, em cm: leva o ponto do repouso à pose. x=esquerda da pessoa, y alto, z frente, origem no meio dos olhos',poses=po),open(f'ent/{n}_dez_poses.json','w'))
json.dump(me,open('ent/medidas.json','w'),indent=1,ensure_ascii=False)
