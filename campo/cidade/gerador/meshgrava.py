"""Grava cada célula e nível num binário simples e pequeno: cabeçalho JSON + vértices compactos (20 bytes) + índices. Lido por ../cidade.js"""
import numpy as np, json, os, struct, glob, gzip
def grava(W,pasta):
    os.makedirs(pasta,exist_ok=True); [os.remove(f) for f in glob.glob(pasta+'/*')]; R={}
    for (i,j,l),m in sorted(W.c.items()):
        V=np.concatenate(m.V).astype(np.float64); N=np.concatenate(m.N); T=np.concatenate(m.T); C=np.concatenate(m.C); L=np.array(m.L,np.uint8); I=np.array(m.I,np.uint32)
        o=np.array([i*W.cel,0,j*W.cel+W.z0],float); q=np.round((V-o)*200).astype(np.int32)    # passo de 5 mm
        q=np.clip(q,-32767,32767); T=T.copy()
        # tira o inteiro comum de cada face para o UV caber em 16 bits
        t=np.clip(np.round(T*512),-32767,32767).astype(np.int16) if np.abs(T).max()<63 else None
        if t is None: T-=0; t=np.clip(np.round(T*64),-32767,32767).astype(np.int16); et=64
        else: et=512
        v=np.zeros(len(V),dtype=[('p','<i2',3),('l','u1'),('a','u1'),('n','i1',4),('t','<i2',2),('c','u1',4)])
        v['p']=q; v['l']=L; v['a']=np.clip(C[:,3]*255,0,255); v['n'][:,:3]=np.round(N*127); v['t']=t; v['c'][:,:3]=np.clip(C[:,:3],0,1)**(1/2.2)*255
        u,ix=np.unique(v,return_inverse=True); I=ix.reshape(-1)[I].astype(np.uint32)
        b=I.reshape(-1,3); b=b[(b[:,0]!=b[:,1])&(b[:,1]!=b[:,2])&(b[:,0]!=b[:,2])]; pq=u['p'].astype(float); I=b.reshape(-1)
        cx=V.min(0),V.max(0); h=json.dumps(dict(v=len(u),i=len(I),et=et,o=o.tolist(),min=cx[0].round(2).tolist(),max=cx[1].round(2).tolist())).encode(); h+=b' '*((4-(len(h)+4)%4)%4)
        nome=f'{i}_{j}-l{l}.bin'; dados=struct.pack('<I',len(h))+h+u.tobytes()+I.tobytes(); open(f'{pasta}/{nome}','wb').write(gzip.compress(dados,9,mtime=0))
        r=R.setdefault(f'{i}_{j}',dict(o=o.tolist(),min=cx[0].round(1).tolist(),max=cx[1].round(1).tolist(),tri=[],kb=[])); r['tri'].append(len(I)//3); r['kb'].append(os.path.getsize(f'{pasta}/{nome}')//1024)
    json.dump(dict(celula=W.cel,z0=W.z0,niveis=4,celulas=R),open(pasta+'/indice.json','w')); return R
