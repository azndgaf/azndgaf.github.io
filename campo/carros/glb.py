# npz -> glb (um nó por peça, primitivas por material, normais e UV do ateliê)
import numpy as np, json, struct, sys
def salva(arq,npz,filtro=None):
    D=np.load(npz) if isinstance(npz,str) else npz; v,n,uv,f,m,p=[D[k] for k in ('v','n','uv','f','m','p')]; nomes=[str(a) for a in D['nomes']]
    bl=[];bv=[];ac=[];me=[];nd=[]; off=0
    def buf(a,alvo):
        nonlocal off
        b=a.tobytes(); b+=b'\0'*(-len(b)%4); bl.append(b); bv.append(dict(buffer=0,byteOffset=off,byteLength=len(b),target=alvo)); off+=len(b); return len(bv)-1
    conv=lambda a:np.stack([a[:,1],a[:,2],a[:,0]],-1).astype('<f4')     # ateliê: x frente, y esquerda, z cima -> glTF: +Z frente, +Y cima, +X esquerda
    for pe in sorted(set(p.tolist())):
        pr=[]; ip=p==pe
        for k in sorted(set(m[ip].tolist())):
            t=f[ip&(m==k)]; u,i=np.unique(t,return_inverse=True); i=i.reshape(-1).astype('<u4'); V=conv(v[u]); N=conv(n[u]); N/=np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9); U=uv[u].astype('<f4')
            a=len(ac); ac+= [dict(bufferView=buf(V,34962),componentType=5126,count=len(V),type='VEC3',min=V.min(0).tolist(),max=V.max(0).tolist()),dict(bufferView=buf(N,34962),componentType=5126,count=len(N),type='VEC3'),dict(bufferView=buf(U,34962),componentType=5126,count=len(U),type='VEC2'),dict(bufferView=buf(i,34963),componentType=5125,count=len(i),type='SCALAR')]
            pr.append(dict(attributes=dict(POSITION=a,NORMAL=a+1,TEXCOORD_0=a+2),indices=a+3,material=int(k)))
        nd.append(dict(name=pe,mesh=len(me))); me.append(dict(name=pe,primitives=pr))
    j=dict(asset=dict(version='2.0',generator='Atelie Cr1me Hed1ondo'),scene=0,scenes=[dict(nodes=list(range(len(nd))))],nodes=nd,meshes=me,materials=[dict(name=a,pbrMetallicRoughness=dict(baseColorFactor=[.5,.5,.5,1],roughnessFactor=.5,metallicFactor=0)) for a in nomes],accessors=ac,bufferViews=bv,buffers=[dict(byteLength=off)])
    js=json.dumps(j,separators=(',',':')).encode(); js+=b' '*(-len(js)%4); b=b''.join(bl); open(arq,'wb').write(struct.pack('<III',0x46546C67,2,28+len(js)+len(b))+struct.pack('<II',len(js),0x4E4F534A)+js+struct.pack('<II',len(b),0x004E4942)+b); return len(f)
if __name__=='__main__': print(salva(sys.argv[2],sys.argv[1]))
