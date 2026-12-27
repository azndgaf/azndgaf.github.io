import sys, numpy as np, pygltflib, struct
def acc(g, i):
    a=g.accessors[i]; bv=g.bufferViews[a.bufferView]; blob=g.binary_blob()
    n={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}[a.type]; dt={5126:'<f4',5123:'<u2',5125:'<u4',5121:'u1',5120:'i1',5122:'<i2'}[a.componentType]
    off=(bv.byteOffset or 0)+(a.byteOffset or 0); st=bv.byteStride or np.dtype(dt).itemsize*n
    raw=np.frombuffer(blob,dtype=np.uint8,count=st*(a.count-1)+np.dtype(dt).itemsize*n,offset=off)
    out=np.lib.stride_tricks.as_strided(raw,shape=(a.count,np.dtype(dt).itemsize*n),strides=(st,1)).copy().view(dt).reshape(a.count,n)
    return out.astype(np.float64)
for path in sys.argv[1:]:
    g=pygltflib.GLTF2().load(path); P=[];R=[]
    import json as _j,struct as _s
    b=open(path,'rb').read(); J=_j.loads(b[20:20+_s.unpack('<I',b[12:16])[0]])
    for pr in J['meshes'][0]['primitives']:
        at=pr['attributes']
        if '_RODA' not in at: continue
        P.append(acc(g,at['POSITION'])); R.append(acc(g,at['_RODA']))
    if not P: print(path.split('/')[-1],'sem _roda'); continue
    P=np.vstack(P); R=np.vstack(R); w=R[:,2]>0
    keys=np.unique(np.round(R[w][:, [0,1,3,2]],3),axis=0)
    out=[]
    for k in keys:
        s=w&(np.abs(R[:,0]-k[0])<2e-3)&(np.abs(R[:,3]-k[2])<2e-3); v=P[s]
        c=v.mean(0); ev,evec=np.linalg.eigh(np.cov((v-c).T)); ax=evec[:,0]; ax=ax*np.sign(ax[2] or 1)
        tilt=np.degrees(np.arccos(min(1,abs(ax[2])))); camber=np.degrees(np.arctan2(ax[1],abs(ax[2]))); toe=np.degrees(np.arctan2(ax[0],abs(ax[2])))
        bb=v.min(0),v.max(0); bc=(bb[0]+bb[1])/2
        out.append(f"  roda x{k[0]:+.2f} z{k[2]:+.2f} raio decl {k[3]:.3f} cy decl {k[1]:.3f} | n {len(v)} | eixo fora de Z {tilt:4.1f}° (cambagem {camber:+.1f}°, esterço {toe:+.1f}°) | centro real x{bc[0]:+.3f} y{bc[1]:.3f} z{bc[2]:+.3f} | diâm. real {max(bb[1][0]-bb[0][0],bb[1][1]-bb[0][1]):.3f} | y mín {bb[0][1]:+.3f}")
    print(path.split('/')[-1]); print('\n'.join(out))
