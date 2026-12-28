
import json,struct,numpy as np,sys,subprocess
# le_glb.py entrada.glb saida.npz [cor]
subprocess.run(['node','abre1.mjs',sys.argv[1],'/tmp/_cru.glb'],check=True); b=open('/tmp/_cru.glb','rb').read(); n=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+n]); d=b[28+n:]; T={5126:'<f4',5125:'<u4',5123:'<u2',5121:'u1',5120:'i1',5122:'<i2'}; S=dict(SCALAR=1,VEC2=2,VEC3=3,VEC4=4)
def ac(i):
    a=j['accessors'][i]; v=j['bufferViews'][a['bufferView']]; t=np.dtype(T[a['componentType']]); c=S[a['type']]; st=v.get('byteStride',0) or t.itemsize*c; o=v.get('byteOffset',0)+a.get('byteOffset',0); r=np.ndarray((a['count'],c),t,d,o,(st,t.itemsize)).astype(float); return r/ {5120:127,5122:32767}.get(a['componentType'],1) if a.get('normalized') else r
V=[];N=[];F=[];M=[];P=[];k=0
for nd in j['nodes']:
    if 'mesh' not in nd: continue
    s=np.array(nd.get('scale',[1,1,1])); t=np.array(nd.get('translation',[0,0,0]))
    for p in j['meshes'][nd['mesh']]['primitives']: v=ac(p['attributes']['POSITION'])*s+t; f=ac(p['indices']).astype(int).reshape(-1,3)+k; V.append(v[:,[2,0,1]]); N.append(ac(p['attributes']['NORMAL'])[:,[2,0,1]]); F.append(f); M+=[p['material']]*len(f); P+=[nd['name']]*len(f); k+=len(v)
np.savez(sys.argv[2],v=np.vstack(V),n=np.vstack(N),f=np.vstack(F),uv=np.zeros((k,2)),m=np.array(M),p=np.array(P),nomes=np.array([m['name'] for m in j['materials']]),cor=np.array(sys.argv[3] if len(sys.argv)>3 else '#B9BCBE')); print('tri',sum(map(len,F)),'nós',len(set(P)))
