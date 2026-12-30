# GLB da jaqueta: metros, Y alto, origem no chao entre os pes. texturas ao lado, por nome
import numpy as np,pickle,json,struct,shutil,sys
W='./';OUT=sys.argv[1]+'/'
def grava(arq,partes,mats,imgs):
    bufs=[];bv=[];ac=[];off=0
    def acc(a,tipo,alvo):
        nonlocal off
        ct={'f':5126,'I':5125,'B':5121}[a.dtype.char];b=a.tobytes();b+=b'\0'*(-len(b)%4);bv.append(dict(buffer=0,byteOffset=off,byteLength=len(b),target=alvo));off+=len(b);bufs.append(b);d=dict(bufferView=len(bv)-1,componentType=ct,count=len(a),type=tipo)
        if ct==5121:d['normalized']=True
        if tipo=='VEC3' and ct==5126:d['min']=a.min(0).tolist();d['max']=a.max(0).tolist()
        ac.append(d);return len(ac)-1
    me=[];no=[]
    for p in partes:
        y=lambda v:np.asarray(v)[:,[0,2,1]]*[1,1,-1];at=dict(POSITION=acc(y(p['x']).astype('f').copy(),'VEC3',34962),NORMAL=acc(y(p['n']).astype('f').copy(),'VEC3',34962))
        for i,u in enumerate(p.get('uv',[])):at[f'TEXCOORD_{i}']=acc((np.asarray(u)*[1,-1]+[0,1]).astype('f').copy(),'VEC2',34962)
        if p.get('c') is not None:at['COLOR_0']=acc((np.clip(np.c_[p['c'],0*p['c'],0*p['c'],0*p['c']+1],0,1)*255).astype(np.uint8),'VEC4',34962)
        me.append(dict(name=p['nome'],primitives=[dict(attributes=at,indices=acc(np.asarray(p['f']).astype(np.uint32).ravel(),'SCALAR',34963),material=p['mat'])]));no.append(dict(name=p['nome'],mesh=len(me)-1))
    g=dict(asset=dict(version='2.0',generator='campo/gente/moda'),scene=0,scenes=[dict(nodes=list(range(len(no))))],nodes=no,meshes=me,materials=mats,images=[dict(uri=i) for i in imgs],textures=[dict(source=i,sampler=0) for i in range(len(imgs))],samplers=[dict(wrapS=10497,wrapT=10497)],accessors=ac,bufferViews=bv,buffers=[dict(byteLength=off)])
    j=json.dumps(g,separators=(',',':'),ensure_ascii=False).encode();j+=b' '*(-len(j)%4);b=b''.join(bufs);open(arq,'wb').write(struct.pack('<4sII',b'glTF',2,28+len(j)+len(b))+struct.pack('<I4s',len(j),b'JSON')+j+struct.pack('<I4s',len(b),b'BIN\0')+b)
def suave(x,f):
    k=np.round(np.asarray(x)*1e5).astype(np.int64);_,inv=np.unique(k,axis=0,return_inverse=True);inv=inv.ravel();q=np.cross(x[f[:,1]]-x[f[:,0]],x[f[:,2]]-x[f[:,0]]);N=np.zeros((inv.max()+1,3))
    for i in range(3):np.add.at(N,inv[f[:,i]],q)
    return (N/(np.linalg.norm(N,axis=1)[:,None]+1e-15))[inv]
D=pickle.load(open(W+'ele_jaqueta_m.pkl','rb'));E=pickle.load(open(W+'extras2_ele.pkl','rb'));tot={}
for t in('jogo','alta'):
    n=['jaqueta_cor.jpg','jaqueta_orm.jpg','jaqueta_normal.jpg' if t=='jogo' else 'jaqueta_normal_alta.jpg','forro_cor.jpg','forro_normal.jpg']
    M=[dict(name='M_couro',doubleSided=True,pbrMetallicRoughness=dict(baseColorTexture=dict(index=0),metallicRoughnessTexture=dict(index=1)),normalTexture=dict(index=2),occlusionTexture=dict(index=1)),dict(name='M_forro',doubleSided=True,pbrMetallicRoughness=dict(baseColorTexture=dict(index=3),metallicFactor=0,roughnessFactor=.55),normalTexture=dict(index=4)),
       dict(name='M_metal',pbrMetallicRoughness=dict(baseColorFactor=[.40,.38,.35,1],metallicFactor=1,roughnessFactor=.34)),dict(name='M_fita',doubleSided=True,pbrMetallicRoughness=dict(baseColorFactor=[.012,.012,.013,1],metallicFactor=0,roughnessFactor=.9))]
    q=D[t];m=np.asarray(q['m']);pn=np.asarray(q['pn']);o=D['ordem'];import jaqueta;K=jaqueta.ELE;c=np.zeros(len(m))
    for i,p in enumerate(o):
        s=pn==i
        if p.startswith('frente'):c[s]=np.maximum(np.clip(1-abs(m[s,0])/.13,0,1)*np.clip((-m[s,1]-.20)/.20,0,1),np.clip(1-(m[s,1]+K['comp'])/.10,0,1)*.6)
        elif p=='costas':c[s]=np.clip(1-(m[s,1]+K['comp'])/.10,0,1)*.6
    P=[dict(nome='jaqueta_couro',x=q['x'],n=q['n'],f=q['f'],uv=[q['uv'],np.asarray(m)/.06],c=c*.7,mat=0)];r=D['forro'];P.append(dict(nome='jaqueta_forro',x=r['x'],n=r['n'],f=r['f'],uv=[r['m']/.12],mat=1))
    for mt,nm,i in(('metal','jaqueta_metal',2),('fita_ziper','jaqueta_fita',3)):
        x=[];f=[];b=0
        for d in E[t]:
            if d['peca']=='jaqueta' and d['mat'].startswith(mt):
                X=np.asarray(d['x'])[np.asarray(d['f']).ravel()] if len(d['x'])%8==0 and d['mat']=='metal_ziper' and len(d['f'])%10==0 and len(d['x'])/8==len(d['f'])/10 else np.asarray(d['x']);F=np.arange(len(X)).reshape(-1,3) if len(X)!=len(d['x']) else np.asarray(d['f']);x.append(X);f.append(F+b);b+=len(X)
        x=np.concatenate(x);f=np.concatenate(f);P.append(dict(nome=nm,x=x,f=f,n=suave(x,f) if mt!='metal' else np.concatenate([suave(a,b_) for a,b_ in [(x,f)]]),mat=i))
    grava(OUT+f'jaqueta_{t}.glb',P,M,n);tot[t]={p['nome']:len(p['f']) for p in P};tot[t]['total']=sum(tot[t].values())
print(tot)
for a,b in(('ele_jaqueta_cor.jpg','jaqueta_cor.jpg'),('ele_jaqueta_orm.jpg','jaqueta_orm.jpg'),('ele_jaqueta_normal.jpg','jaqueta_normal.jpg'),('ele_jaqueta_normal_alta.jpg','jaqueta_normal_alta.jpg'),('ele_jaqueta_mascara.jpg','jaqueta_mascara.jpg'),('forro_cor.jpg','forro_cor.jpg'),('forro_normal.jpg','forro_normal.jpg'),('det_couro2.png','couro_poro_normal.png'),('detcor_couro2.png','couro_poro_claro.png')):shutil.copy(W+'tex/'+a,OUT+b)
