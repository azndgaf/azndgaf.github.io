import json,numpy as np,trimesh
A=json.load(open('r/public/models/atlas.json')); BUF=[open('r/public'+c['url'],'rb').read() for c in A['chunks']]; P={p['id']:p for p in A['parts']}
def peca(i):
    p=P[i]; b=BUF[p['chunk']]; v=np.frombuffer(b,np.float32,p['vertexCount']*3,p['positions']).reshape(-1,3); f=np.frombuffer(b,np.uint32,p['indexCount'],p['indices']).reshape(-1,3); return v.copy(),f.copy()
