# corpo da Gente (osso e peso) -> formato do pano. chao em z=0, metros, z alto
import bpy,numpy as np,json,sys
D='../../../../../campo/unreal/prontos/corpo-dos-dois/'
for q in('ela','ele'):
    bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=D+q+'_corpo.glb')
    o=[o for o in bpy.data.objects if o.type=='MESH' and o.vertex_groups][0];ar=[a for a in bpy.data.objects if a.type=='ARMATURE'][0]
    me=o.data;v=np.array([o.matrix_world@x.co for x in me.vertices]);me.calc_loop_triangles();f=np.array([t.vertices[:] for t in me.loop_triangles])
    B=[b.name for b in ar.data.bones];h={b.name:np.array(ar.matrix_world@b.head_local) for b in ar.data.bones};nomes=[g.name for g in o.vertex_groups];W=np.zeros((len(v),len(nomes)),'f')
    for i,x in enumerate(me.vertices):
        for g in x.groups:W[i,g.group]=g.weight
    # solda vertice repetido
    k=np.round(v*1e5).astype(np.int64);u,ix,inv=np.unique(k,axis=0,return_index=True,return_inverse=True);inv=inv.ravel();v2=v[ix];W=W[ix];f=inv[f];f=f[(f[:,0]!=f[:,1])&(f[:,1]!=f[:,2])&(f[:,0]!=f[:,2])]
    # uma subdivisao plana, para os cortes terem ponto
    e=np.sort(np.r_[f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]],1);ue,ie=np.unique(e,axis=0,return_inverse=True);ie=ie.ravel().reshape(3,-1)+len(v2);v2=np.r_[v2,(v2[ue[:,0]]+v2[ue[:,1]])/2];W=np.r_[W,(W[ue[:,0]]+W[ue[:,1]])/2]
    f=np.r_[np.c_[f[:,0],ie[0],ie[2]],np.c_[ie[0],f[:,1],ie[1]],np.c_[ie[2],ie[1],f[:,2]],np.c_[ie[0],ie[1],ie[2]]]
    dz=v2[:,2].min();v2=v2-[0,0,dz];J={b:(h[b]-[0,0,dz]).tolist() for b in B}
    print(q,len(v2),len(f),'alt',v2[:,2].max(),'dz',dz,v2.min(0).round(3),v2.max(0).round(3));print([b for b in B if not any(t in b for t in('thumb','index','middle','ring','pinky','toe'))])
    for b in('upperarm_l','lowerarm_l','hand_l','foot_l','ball_l','calf_l','thigh_l'):print(b,np.round(J.get(b,[0]),3))
    ig=[i for i,n in enumerate(nomes) if any(t in n for t in('upperarm','lowerarm','hand','thumb','index','middle','ring','pinky'))];arm=W[:,ig].sum(1)>.5
    H=v2[:,2].max();s=1 if J['upperarm_l'][0]>0 else -1;P=lambda b:np.array(J[b])*[s,1,1]
    np.savez(f'corpo_{q}.npz',v=v2,f=f,arm=arm,om=P('upperarm_l'),co=P('lowerarm_l'),pu=P('hand_l'),z=[.72*H,.62*H,.51*H],ax=[0,0],W=W,nomes=np.array(nomes),dz=dz)
    p=v2[(v2[:,0]>0)&(v2[:,2]<.06)][:,:2];c=p.mean(0);w=np.linalg.svd(p-c)[2][0];w=w*np.sign(-w[1]);e_=np.array([-w[1],w[0]]);r=v2[(v2[:,0]>0)&(abs(v2[:,2]-.0325)<.006)][:,:2];al,at=dict(ele=(-.172,-.0065),ela=(-.157,-.0045))[q];L=(r-c)@w;E=(r-c)@e_;c=c+w*(L.min()-al)+e_*((E.min()+E.max())/2-at);print('pe',c,w,'comp',np.ptp((p-c)@w));PE=(c.tolist(),w.tolist())
    json.dump(dict(pe=PE,J=J,pais={b.name:(b.parent.name if b.parent else None) for b in ar.data.bones}),open(f'osso_{q}.json','w'))
    for z in np.arange(.80*H,.60*H,-.004):
        m=(abs(v2[:,2]-z)<.006)&(v2[:,0]>.03);xs=np.sort(v2[m,0]);g=np.diff(xs)
        if len(g) and g.max()>.016:i=g.argmax();print('axila',(xs[i]+xs[i+1])/2,z);d=dict(np.load(f'corpo_{q}.npz'));d['ax']=np.array([(xs[i]+xs[i+1])/2,z]);np.savez(f'corpo_{q}.npz',**d);break
d=json.load(open(D+'ele_dez_poses.json'));print(type(d),list(d)[:12] if isinstance(d,dict) else d[0]);a=d[list(d)[-1]];print(str(a)[:600])
