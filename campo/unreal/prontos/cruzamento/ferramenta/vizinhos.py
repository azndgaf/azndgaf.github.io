# O que sobra do chao e da pintura da base depois de tirar o que esta pasta refez. python3 vizinhos.py
from planta import *; from sai import S
FORA={'chao':os.environ.get('FORA','M_pista,M_calcada,M_granito,M_asfalto,M_concreto,M_metal_r1_met,M_cimento,M_reboco').split(','),'pintura':['M_pintura_branca','M_pintura_amarela','M_pintura_ciclovia']}
def corta(P,at,t):      # guarda só o lado z < Z0 do triângulo, interpolando tudo
    v=[{k:a[i].astype(float) for k,a in at.items()} for i in t]; O=[]
    for a,b in zip(v,v[1:]+v[:1]):
        za,zb=a['z'][0],b['z'][0]
        if za<=Z0: O.append(a)
        if (za<=Z0)!=(zb<=Z0): q=(Z0-za)/(zb-za); O.append({k:a[k]+(b[k]-a[k])*q for k in a})
    return O
def faz(arq):
    J=None; B=bytearray(); V=[]; A=[]; M=[]; N=[]; tot=0
    def poe(a,tipo,comp,mm=False):
        while len(B)%4: B.append(0)
        V.append(dict(buffer=0,byteOffset=len(B),byteLength=a.nbytes)); B.extend(a.tobytes()); d=dict(bufferView=len(V)-1,componentType=comp,count=a.size if tipo=='SCALAR' else len(a),type=tipo)
        if mm: d['min']=a.min(0).tolist(); d['max']=a.max(0).tolist()
        A.append(d); return len(A)-1
    ms={}
    for n,p,j,ac in le_base(arq):
        J=j
        if 'M_asfalto' in FORA['chao'] and n['name'].startswith(('canteiro','ponta_','tatil')): continue
        mt=j['materials'][p['material']]['name']; T=np.array(n.get('translation',[0,0,0])); at={k:ac(i) for k,i in p['attributes'].items()}; I=ac(p['indices']).reshape(-1,3).astype(int); W=at['POSITION']+T; at['z']=W[:,2:3]
        if mt in FORA[arq]:
            z=W[I][:,:,2]; fica=(z<=Z0+1e-4).all(1); meio=~fica&(z<Z0-1e-4).any(1); nv=[]; K=[]; b=len(W)
            for t in I[meio]:
                q=corta(W,at,t); 
                if len(q)>2: K+=[(b+len(nv),b+len(nv)+i,b+len(nv)+i+1) for i in range(1,len(q)-1)]; nv+=q
            if nv: at={k:np.concatenate([a,np.array([q[k] for q in nv]).astype(a.dtype)]) for k,a in at.items()}
            I=np.concatenate([I[fica],np.array(K,int).reshape(-1,3)])
        if not len(I): continue
        if mt=='M_recorte_2': c=np.cross(W[I[:,1]]-W[I[:,0]],W[I[:,2]]-W[I[:,0]]) if len(W)==len(at['POSITION']) else None; v=(c*at['NORMAL'][I[:,0]]).sum(1)<0; I[v]=I[v][:,::-1]      # decalque da base vem de costas para a normal: fica preto
        us,inv=np.unique(I,return_inverse=True); tp={1:'SCALAR',2:'VEC2',3:'VEC3',4:'VEC4'}; pr=dict(attributes={k:poe(np.ascontiguousarray(a[us]),tp[a.shape[1]],{'f':5126,'u':5123}[a.dtype.kind],k=='POSITION') for k,a in at.items() if k!='z'},indices=poe(inv.astype('<u4').ravel(),'SCALAR',5125),material=p['material']); 
        for k,i in p['attributes'].items():
            if 'normalized' in j['accessors'][i]: A[pr['attributes'][k]]['normalized']=True
        ms.setdefault(n['name'],[n,[]])[1].append(pr); tot+=len(I)
    if not ms: print(arq,'nada sobra'); return
    for k,(n,ps) in ms.items(): N.append({**{a:b for a,b in n.items() if a!='children'},'mesh':len(M)}); M.append(dict(name=k,primitives=ps))
    im=[{**i,'uri':i['uri'].replace('../../../exporta','../../exporta')} for i in J.get('images',[])]; o={**{k:J[k] for k in('materials','textures','samplers') if k in J},'asset':J['asset'],'images':im,'scene':0,'scenes':[dict(nodes=list(range(len(N))))],'nodes':N,'meshes':M,'accessors':A,'bufferViews':V,'buffers':[dict(uri=f'vizinho_{arq}.bin',byteLength=len(B))]}; o={k:v for k,v in o.items() if v!=[]}
    for k in('extensionsUsed',): 
        if k in J: o[k]=J[k]
    open(f'{S}/vizinho_{arq}.bin','wb').write(B); json.dump(o,open(f'{S}/vizinho_{arq}.gltf','w'),ensure_ascii=False); print('vizinho_'+arq,tot,'tri',round(len(B)/1e6,1),'MB',[i['uri'] for i in im][:1])
faz('chao'); faz('pintura')
