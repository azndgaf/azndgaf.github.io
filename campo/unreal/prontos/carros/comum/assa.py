"""Assa um conjunto (cor, relevo OpenGL, oclusão/rugosidade/metal) e guarda a malha pronta. Usado por cidadao/fonte/pronto.py."""
import bpy,numpy as np,math,time,os
from PIL import Image
def arr(c,k,n,t=np.float32): a=np.zeros(n,t); c.foreach_get(k,a); return a
def assa(nome,obs,sai,res=4096,res2=2048,margem=.0010,am=(6,4,10),ao_d=.10):
    """obs: objetos do conjunto; materiais M_* ficam de fora. Devolve {objeto: dict(P,N,UV,UV1,M)} por canto de triângulo"""
    t0=time.time(); S=bpy.context.scene; S.render.engine='CYCLES'; S.cycles.use_denoising=False; S.render.bake.margin=10; S.render.bake.use_clear=True; tmp=[]; faixa=[]
    for o in obs:                                           # cópia sem as peças de vidro e de símbolo, com a normal guardada
        me=o.data; L=len(me.loops); li=arr(me.loops,'vertex_index',L,np.int32); co=arr(me.vertices,'co',len(me.vertices)*3).reshape(-1,3); no=arr(me.corner_normals,'vector',L*3).reshape(-1,3); mi=arr(me.polygons,'material_index',L//3,np.int32); esp=np.array([m.name.startswith('M_') for m in me.materials])[mi]; uv=arr(me.uv_layers['UVMap'].data,'uv',L*2).reshape(-1,2); p=co[li]; t=np.round(p.reshape(-1,3,3),6); ok=np.linalg.norm(np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]),axis=1)>1e-11; ch=t[np.arange(len(t))[:,None],np.lexsort(t.transpose(2,0,1),axis=1)].reshape(-1,9); un=np.zeros(len(t),bool); un[np.unique(ch,axis=0,return_index=True)[1]]=True; ok&=un; f3=np.repeat(ok,3); print('  ',o.name,len(t),'fora',(~ok).sum()) if (~ok).any() else 0; faixa.append((o,p[f3],no[f3],uv[f3],mi[ok],esp[ok],[m.name for m in me.materials]))
    Pf=np.concatenate([p.reshape(-1,3,3)[~e] for _,p,_,_,_,e,_ in faixa]); 
    # malha única, soldada
    P=Pf.reshape(-1,3); q,inv=np.unique(np.round(P,6),axis=0,return_inverse=True); inv=inv.ravel(); nm=[]; idx=[]
    for _,_,_,_,mi,e,ms in faixa: [nm.append(m) for m in ms if m not in nm]; idx.append(np.array([nm.index(m) for m in ms])[mi][~e])
    me=bpy.data.meshes.new('assando'); n=len(P); me.vertices.add(len(q)); me.vertices.foreach_set('co',q.astype(np.float32).ravel()); me.loops.add(n); me.loops.foreach_set('vertex_index',inv.astype(np.int32)); me.polygons.add(n//3); me.polygons.foreach_set('loop_start',np.arange(n//3,dtype=np.int32)*3); me.polygons.foreach_set('material_index',np.concatenate(idx).astype(np.int32)); me.update(calc_edges=True); [me.materials.append(bpy.data.materials[m]) for m in nm]
    me.polygons.foreach_set('use_smooth',[True]*(n//3)); Nf=np.concatenate([x.reshape(-1,3,3)[~e] for _,_,x,_,_,e,_ in faixa]).reshape(-1,3); me.normals_split_custom_set(Nf.tolist()); ob=bpy.data.objects.new('assando',me); S.collection.objects.link(ob); [setattr(o,'hide_render',True) for o in S.objects]; ob.hide_render=False; [o.select_set(False) for o in S.objects]; ob.select_set(True); bpy.context.view_layer.objects.active=ob
    uv=me.uv_layers.new(name='Assado'); me.uv_layers.active=uv; bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=math.radians(70),island_margin=margem,area_weight=.4,correct_aspect=False,scale_to_bounds=False); bpy.ops.object.mode_set(mode='OBJECT'); assert len(me.loops)==n; u=arr(me.uv_layers['Assado'].data,'uv',n*2).reshape(-1,2); lv=arr(me.loops,'vertex_index',n,np.int32); assert (lv==inv).all()
    T=u.reshape(-1,3,2); e1,e2=T[:,1]-T[:,0],T[:,2]-T[:,0]; a=np.abs(e1[:,0]*e2[:,1]-e1[:,1]*e2[:,0]).sum()/2; A=np.linalg.norm(np.cross(Pf[:,1]-Pf[:,0],Pf[:,2]-Pf[:,0]),axis=1).sum()/2; print(nome,n//3,'tri, área %.2f m2, uso da folha %.0f%%, %.2f pontos/mm'%(A,a*100,math.sqrt(a/A)*res/1000),round(time.time()-t0),'s',flush=True)
    vol={}
    for m in me.materials:
        nt=m.node_tree; out=next(x for x in nt.nodes if x.type=='OUTPUT_MATERIAL'); b=next(x for x in nt.nodes if x.type=='BSDF_PRINCIPLED'); N=nt.nodes.new; im=N('ShaderNodeTexImage'); em=N('ShaderNodeEmission'); cb=N('ShaderNodeCombineColor'); ao=N('ShaderNodeAmbientOcclusion'); ao.samples=4; ao.inputs['Distance'].default_value=ao_d; nt.links.new(ao.outputs['AO'],cb.inputs[0])
        for k,s in ((1,'Roughness'),(2,'Metallic')): q_=b.inputs[s]; nt.links.new(q_.links[0].from_socket,cb.inputs[k]) if q_.is_linked else setattr(cb.inputs[k],'default_value',q_.default_value)
        nt.nodes.active=im; vol[m.name]=(nt,out,b,im,em,cb)
    for (tipo,r),s_ in zip((('cor',res),('normal',res),('orm',res2)),am):
        img=bpy.data.images.new(f'{nome}_{tipo}',r,r); img.colorspace_settings.name='sRGB' if tipo=='cor' else 'Non-Color'
        for nt,out,b,im,em,cb in vol.values():
            im.image=img; q_=b.inputs['Base Color']
            if tipo=='normal': nt.links.new(b.outputs[0],out.inputs[0])
            else:
                [nt.links.remove(l) for l in list(em.inputs[0].links)]; nt.links.new(em.outputs[0],out.inputs[0])
                if tipo=='orm': nt.links.new(cb.outputs[0],em.inputs[0])
                elif q_.is_linked: nt.links.new(q_.links[0].from_socket,em.inputs[0])
                else: em.inputs[0].default_value=q_.default_value
        S.cycles.samples=s_; bpy.ops.object.bake(type='NORMAL' if tipo=='normal' else 'EMIT'); px=np.zeros(r*r*4,np.float32); img.pixels.foreach_get(px); a_=px.reshape(r,r,4)[::-1,:,:3]; Image.fromarray((np.clip(a_,0,1)*255+.5).astype(np.uint8)).save(f'{sai}T_{nome}_{tipo}.jpg',quality=92 if tipo!='orm' else 90); bpy.data.images.remove(img); print(' ',tipo,round(time.time()-t0),'s',flush=True)
    R={}; k=0
    for o,p,no,uv0,mi,e,ms in faixa:
        z=uv0.copy(); f=np.repeat(~e,3); c=f.sum(); z[f]=u[k:k+c]; k+=c; R[o.name]=dict(P=p,N=no,UV=z,M=np.array([ms[i] if ms[i].startswith('M_') else 'M_'+nome for i in mi]))
    np.save(f'{sai}{nome}.npy',R,allow_pickle=True); [nt.links.new(b.outputs[0],out.inputs[0]) for nt,out,b,*_ in vol.values()]; bpy.data.objects.remove(ob); return R
def gltf(R,piv,mats,arq,pai=None,detalhe=.10,inst=None):
    """inst: malha -> [(nome do nó, deslocamento em x, meia-volta 0/1)]"""
    """escreve .gltf + .bin: um nó por peça, pivô no zero da malha. Y para cima, metros. mats: nome -> dict do glTF com caminhos de imagem em vez de índice"""
    import json; J=dict(asset=dict(version='2.0',generator='cr1me hed1ondo / catalogo'),scene=0,scenes=[dict(nodes=[])],nodes=[],meshes=[],accessors=[],bufferViews=[],buffers=[],materials=[],textures=[],images=[],samplers=[dict(magFilter=9729,minFilter=9987,wrapS=10497,wrapT=10497)]); B=bytearray(); usados=[]
    y=lambda a:np.stack([a[:,0],a[:,2],-a[:,1]],-1).astype(np.float32)
    def ac(a,tp,ct,alvo,mm=False):
        while len(B)%4: B.append(0)
        J['bufferViews'].append(dict(buffer=0,byteOffset=len(B),byteLength=a.nbytes,target=alvo)); B.extend(a.tobytes()); d=dict(bufferView=len(J['bufferViews'])-1,componentType=ct,count=len(a),type=tp); mm and d.update(min=a.min(0).tolist(),max=a.max(0).tolist()); J['accessors'].append(d); return len(J['accessors'])-1
    nt=nd=0
    for no,d in R.items():
        o=np.array(piv[no]['pivo'] if no in piv else (0,0,0),float); P=y(d['P']-o); N=y(d['N']); N/=np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9); UV=np.stack([d['UV'][:,0],1-d['UV'][:,1]],-1).astype(np.float32); t=d['P'].reshape(-1,3,3); g=np.abs(np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0])).argmax(1); e=np.array([[1,2],[0,2],[0,1]])[g]; U1=np.take_along_axis(t,np.repeat(e[:,None],3,1),2).reshape(-1,2).astype(np.float32)/detalhe; pr=[]
        for m in sorted(set(d['M'])):
            f=np.repeat(d['M']==m,3); a=np.hstack([P[f],N[f],UV[f],U1[f]]+([d['C'][f]] if 'C' in d else [])); _,i,v=np.unique(np.round(a,5),axis=0,return_index=True,return_inverse=True); a=a[i]; v=v.ravel().astype(np.uint32); nt+=len(v)//3
            if m not in usados: usados.append(m)
            at=dict(POSITION=ac(a[:,:3].copy(),'VEC3',5126,34962,True),NORMAL=ac(a[:,3:6].copy(),'VEC3',5126,34962))
            if 'C' in d:                                    # planta: UV em 16 bits quando cabe na folha, vento e sombra da copa na UV 1 e na UV 2 (cor de vértice pintaria a folha)
                w=a[:,6:8]; u16=lambda q:(np.clip(q,0,1)*65535+.5).astype(np.uint16); cab=w.min()>=0 and w.max()<=1; at.update(TEXCOORD_0=ac(u16(w),'VEC2',5123,34962) if cab else ac(w.copy(),'VEC2',5126,34962),TEXCOORD_1=ac(u16(a[:,10:12]),'VEC2',5123,34962),TEXCOORD_2=ac(u16(a[:,12:14]),'VEC2',5123,34962)); [J['accessors'][at[k]].update(normalized=True) for k in ('TEXCOORD_0','TEXCOORD_1','TEXCOORD_2') if J['accessors'][at[k]]['componentType']!=5126]
            else: at.update(TEXCOORD_0=ac(a[:,6:8].copy(),'VEC2',5126,34962),TEXCOORD_1=ac(a[:,8:10].copy(),'VEC2',5126,34962))
            pr.append(dict(attributes=at,indices=ac(v,'SCALAR',5125,34963),material=usados.index(m)))
        J['meshes'].append(dict(name=no,primitives=pr)); tm=sum(J['accessors'][p['indices']]['count'] for p in pr)//3
        for nm,dx,g in (inst[no] if inst else [(no,0,0)]):
            c=o*[-1,-1,1] if g else o; c=c+[dx,0,0]; q=dict(name=nm,mesh=len(J['meshes'])-1,translation=(y(c[None])[0].astype(float).round(6)+0.).tolist()); q.update(rotation=[0,1,0,0]) if g else 0; J['nodes'].append(q); J['scenes'][0]['nodes'].append(len(J['nodes'])-1); nd+=tm
    im={}
    def tex(x):
        if isinstance(x,dict): return {k:(tex(v) if k!='index' else tx(v)) for k,v in x.items()}
        return x
    def tx(p):
        if p not in im: J['images'].append(dict(uri=p)); J['textures'].append(dict(sampler=0,source=len(J['images'])-1)); im[p]=len(J['textures'])-1
        return im[p]
    J['materials']=[dict(name=m,**tex(mats[m])) for m in usados]; b=os.path.basename(arq)[:-5]; J['buffers']=[dict(uri=b+'.bin',byteLength=len(B))]; open(arq[:-5]+'.bin','wb').write(B); json.dump(J,open(arq,'w'),separators=(',',':')); print(arq,nt,'triângulos',round(len(B)/1e6,1),'MB'); return (nd,nt) if inst else nt
