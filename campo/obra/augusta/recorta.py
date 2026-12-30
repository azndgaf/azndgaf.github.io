# O que sobra da obra velha com os buracos dos dois lados. Rode DEPOIS de qualquer publicação de prontos/rua (o vizinho_chao de lá é a base). python3 recorta.py [ate]
import sys; from base import *; O=UN+'prontos/rua-la/'; os.makedirs(O,exist_ok=True); from entregas import ENT; ATE=int(sys.argv[1]) if len(sys.argv)>1 else max(ENT)
XA,XB=0.,ENT[ATE]['x'][1]
def fonte(n,viz): f=UN+'prontos/rua/'+viz+'.gltf'; return f if os.path.exists(f) else EX+n+'.gltf'
CHAO=[(XA,XB,'eixo',0.45,-9,9)]; PRED=[(-.055,XB if XB<22 else XB,-1.2,4.3,-9,1.885)]
def corta(arq,nomes,caixas,sai):
    g=G(arq); j=g.j; buf=[];off=0; bv=[];ac=[];me=[];no=[];usa=[]; pasta=os.path.relpath(os.path.dirname(arq),O)+'/'
    def poe(a,tp,ct,alvo,mm=False,norm=False):
        nonlocal off; b=a.tobytes(); b+=b'\0'*(-len(b)%4); bv.append(dict(buffer=0,byteOffset=off,byteLength=len(b),target=alvo)); off+=len(b); buf.append(b); q=dict(bufferView=len(bv)-1,componentType=ct,count=a.size if tp=='SCALAR' else len(a),type=tp); mm and q.update(min=a.min(0).tolist(),max=a.max(0).tolist()); norm and q.update(normalized=True); ac.append(q); return len(ac)-1
    for nd,pr,t in g.nos():
        if nomes and nd['name'] not in nomes: continue
        np_=[]; tot=0
        for p in pr:
            at={k:g.acc(v) for k,v in p['attributes'].items()}; I=g.acc(p['indices']).astype(int).reshape(-1,3); K=list(at); V=np.concatenate([at[k] for k in K],1); W=[at[k].shape[1] for k in K]; loc=lambda P:local(P[:,:3]+t)
            for x0,x1,y0,y1,z0,z1 in caixas:
                L=loc(V); yl=np.interp(L[:,0],[-8.6,-1.15,-.58,6.85,75],[-8.116,-8.158,-8.159,-8.136,-7.9]) if y0=='eixo' else None; D=np.stack([L[:,0]-x0,x1-L[:,0],L[:,1]-(yl if yl is not None else y0),y1-L[:,1],L[:,2]-z0,z1-L[:,2]],-1); T=D[I]; fora=(T<=1e-6).all(1).any(1); fica=[I[fora]]; novo=[];b0=len(V)
                for tr in I[~fora]:
                    pol=[(V[k],D[k]) for k in tr]
                    for e in range(6):
                        if len(pol)<3: break
                        de,fo=[],[]
                        for (q,dq),(r_,dr) in zip(pol,pol[1:]+pol[:1]):
                            (de if dq[e]>=0 else fo).append((q,dq))
                            if (dq[e]>=0)!=(dr[e]>=0): s=dq[e]/(dq[e]-dr[e]); m=(q+(r_-q)*s,dq+(dr-dq)*s); de.append(m); fo.append(m)
                        if len(fo)>2: k0=b0+len(novo); novo+=[q for q,_ in fo]; fica.append(np.array([(k0,k0+i,k0+i+1) for i in range(1,len(fo)-1)]))
                        pol=de if len(de)>2 else []
                V=np.concatenate([V,np.array(novo)]) if novo else V; I=np.concatenate(fica)
            if not len(I): continue
            u_,inv=np.unique(I,return_inverse=True); V=V[u_]; I=inv.reshape(-1,3); q={}; c=0
            for k,w in zip(K,W): v=V[:,c:c+w]; c+=w; q[k]=poe((np.clip(v,0,1)*65535).astype(np.uint16),f'VEC{w}',5123,34962,norm=True) if k.startswith('COLOR') else poe(v.astype(np.float32),f'VEC{w}',5126,34962,k=='POSITION')
            p['material'] in usa or usa.append(p['material']); np_.append(dict(attributes=q,indices=poe(I.astype(np.uint32).ravel(),'SCALAR',5125,34963),material=usa.index(p['material']))); tot+=len(I)
        if np_: me.append(dict(name=nd['name'],primitives=np_)); no.append({**{k:v for k,v in nd.items() if k!='mesh'},'mesh':len(me)-1}); print(sai,nd['name'],tot)
    d=dict(asset=dict(version='2.0',generator='campo/obra/augusta/recorta.py'),scene=0,scenes=[dict(nodes=list(range(len(no))))],nodes=no,meshes=me,materials=[j['materials'][i] for i in usa],accessors=ac,bufferViews=bv,buffers=[dict(uri=sai+'.bin',byteLength=off)],**{k:j[k] for k in('textures','samplers','extensionsUsed') if k in j})
    if 'images' in j: d['images']=[{**i,'uri':os.path.normpath(pasta+i['uri'])} for i in j['images']]
    json.dump(d,open(O+sai+'.gltf','w'),separators=(',',':')); open(O+sai+'.bin','wb').write(b''.join(buf))
corta(fonte('40_chao','vizinho_chao'),{'chao_039'},CHAO,'vizinho_chao'); corta(fonte('40_pintura','vizinho_pintura'),None,CHAO,'vizinho_pintura'); corta(fonte('40_rua','vizinho_recortes'),None,CHAO,'vizinho_recortes'); corta(EX+'40_predios.gltf',{'lote_007'},PRED,'vizinho_predios')
