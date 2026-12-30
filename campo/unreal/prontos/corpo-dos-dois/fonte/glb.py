"""Grava GLB com osso e peso (nomes do MetaHuman). Metros, Y alto, origem no meio dos olhos."""
import numpy as np,json,struct,osso as o
def grava(arq,n,partes,extra=None):
    buf=bytearray();g=dict(asset=dict(version='2.0',generator='gente/glb.py'),scene=0,scenes=[dict(nodes=[])],nodes=[],meshes=[],materials=[],accessors=[],bufferViews=[],skins=[])
    def vis(b,al=None):
        while len(buf)%4: buf.append(0)
        d=dict(buffer=0,byteOffset=len(buf),byteLength=len(b));al and d.update(target=al);g['bufferViews'].append(d);buf.extend(b);return len(g['bufferViews'])-1
    def ac(a,tp,al=None,norm=False):
        ct={'f':5126,'I':5125,'H':5123,'B':5121}[a.dtype.char if a.dtype.char!='L' else 'I'];d=dict(bufferView=vis(a.tobytes(),al),componentType=ct,count=len(a) if a.ndim>1 else a.size,type=tp);norm and d.update(normalized=True)
        if tp=='VEC3' and ct==5126: d['min'],d['max']=a.min(0).tolist(),a.max(0).tolist()
        g['accessors'].append(d);return len(g['accessors'])-1
    J=np.stack([o.junta(n,b) for b in o.NO])/100
    for i,(b,p) in enumerate(o.PAI): t=J[i]-(J[o.IX[p]] if p else 0);d=dict(name=b,translation=t.tolist());c=[o.IX[q] for q,r in o.PAI if r==b];c and d.update(children=c);g['nodes'].append(d)
    ib=np.tile(np.eye(4,dtype='f4'),(len(J),1,1));ib[:,3,:3]=-J;g['skins'].append(dict(joints=list(range(len(J))),skeleton=0,inverseBindMatrices=ac(ib.reshape(-1,16),'MAT4')));g['scenes'][0]['nodes'].append(0)
    for q in partes:
        V=(q['V']/100).astype('f4');F=q['F'];T=np.concatenate([F[:,[0,1,2]],F[:,[0,2,3]]]) if F.shape[1]==4 else F;fn=np.cross(V[T[:,1]]-V[T[:,0]],V[T[:,2]]-V[T[:,0]]);N=np.zeros_like(V);[np.add.at(N,T[:,k],fn) for k in range(3)];N=(q['N'] if 'N' in q else o.nor(N)).astype('f4');W=q['W'];i4=np.argsort(-W,1)[:,:4];w=np.take_along_axis(W,i4,1);w=(w/w.sum(1,keepdims=True)).astype('f4');i4=np.where(w>0,i4,0)
        at=dict(POSITION=ac(V,'VEC3',34962),NORMAL=ac(N,'VEC3',34962),JOINTS_0=ac(i4.astype('u1'),'VEC4',34962),WEIGHTS_0=ac(w,'VEC4',34962))
        if 'C' in q: at['COLOR_0']=ac((np.clip(q['C'],0,1)*255+.5).astype('u1'),'VEC4',34962,True)
        for k,u in enumerate(q.get('uv',[])): at[f'TEXCOORD_{k}']=ac(u.astype('f4'),'VEC2',34962)
        if 'mat' in q: g['materials'].append(q['mat'])
        else: g['materials'].append(dict(name=q['nome'],doubleSided=True,pbrMetallicRoughness=dict(baseColorFactor=[*map(float,q['cor']),1],metallicFactor=0,roughnessFactor=.6)))
        g['meshes'].append(dict(name=q['nome'],primitives=[dict(attributes=at,indices=ac(T.astype('u4').ravel(),'SCALAR',34963),material=len(g['materials'])-1)]));g['nodes'].append(dict(name=q['nome'],mesh=len(g['meshes'])-1,skin=0));g['scenes'][0]['nodes'].append(len(g['nodes'])-1)
    if extra: g.update(extra)
    while len(buf)%4: buf.append(0)
    g['buffers']=[dict(byteLength=len(buf))];js=json.dumps(g,separators=(',',':')).encode();js+=b' '*(-len(js)%4);open(arq,'wb').write(struct.pack('<III',0x46546C67,2,28+len(js)+len(buf))+struct.pack('<II',len(js),0x4E4F534A)+js+struct.pack('<II',len(buf),0x004E4942)+buf);return (28+len(js)+len(buf))/1e6
def le(arq):
    d=open(arq,'rb').read();l=struct.unpack('<I',d[12:16])[0];g=json.loads(d[20:20+l]);b=d[28+l:];CT={5126:'f4',5125:'u4',5123:'u2',5121:'u1'};NC=dict(SCALAR=1,VEC2=2,VEC3=3,VEC4=4,MAT4=16)
    def a(i): x=g['accessors'][i];v=g['bufferViews'][x['bufferView']];n=NC[x['type']];r=np.frombuffer(b,CT[x['componentType']],x['count']*n,v.get('byteOffset',0)+x.get('byteOffset',0));return r.reshape(-1,n) if n>1 else r
    return g,a
