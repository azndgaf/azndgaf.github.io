# Lê o Tor Quintal destruível: posições por forma, para saber onde o poste para e quanto o teto cede
import json,struct,numpy as np,os
CAR=os.path.dirname(os.path.abspath(__file__))+'/../../unreal/prontos/destruicao/tor-quintal-destruicao.glb'
def le(formas,so=None):
    d=open(CAR,'rb').read(); n=struct.unpack('<I',d[12:16])[0]; j=json.loads(d[20:20+n]); b=d[28+n:]; A=j['accessors']; BV=j['bufferViews']; T={5126:'<f4',5123:'<u2',5125:'<u4',5122:'<i2',5120:'i1',5121:'u1'}; K={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}
    def ac(i):
        a=A[i]; k=K[a['type']]; dt=np.dtype(T[a['componentType']]); x=np.zeros((a['count'],k),'f8')
        def bruto(bv,of,ct,cnt,k):
            v=BV[bv]; o=v.get('byteOffset',0)+of; t=np.dtype(T[ct]); st=v.get('byteStride',0) or t.itemsize*k; r=np.lib.stride_tricks.as_strided(np.frombuffer(b[o:o+st*(cnt-1)+t.itemsize*k],'u1'),(cnt,t.itemsize*k),(st,1)); return np.frombuffer(r.tobytes(),t).reshape(cnt,k)
        if 'bufferView' in a: x[:]=bruto(a['bufferView'],a.get('byteOffset',0),a['componentType'],a['count'],k)
        if 'sparse' in a: s=a['sparse']; I=bruto(s['indices']['bufferView'],s['indices'].get('byteOffset',0),s['indices']['componentType'],s['count'],1)[:,0]; x[I]=bruto(s['values']['bufferView'],s['values'].get('byteOffset',0),a['componentType'],s['count'],k)
        if a.get('normalized'): x/=np.iinfo(dt).max
        return x
    o={}
    for q in j['nodes']:
        if 'mesh' not in q or(so and not so(q['name'])): continue
        t=np.array(q.get('translation',[0,0,0])); m=j['meshes'][q['mesh']]; nm=m['extras']['targetNames']; P=[];D={f:[] for f in formas}
        for p in m['primitives']:
            x=ac(p['attributes']['POSITION'])*np.array(q.get('scale',[1,1,1])); P.append(x+t)
            for f in formas: D[f].append(ac(p['targets'][nm.index(f)]['POSITION'])*np.array(q.get('scale',[1,1,1])) if f in nm else np.zeros_like(x))
        o[q['name']]=(np.concatenate(P),{f:np.concatenate(v) for f,v in D.items()})
    return o
if __name__=='__main__':
    o=le(['poste_45','poste_65','capotou']); 
    for f in('poste_45','poste_65'):
        P=np.concatenate([p+d[f] for p,d in o.values()]); m=(abs(P[:,0])<.12)&(P[:,1]>.35)&(P[:,1]<.75); print(f,'frente no meio',P[m,2].max(),'quina',P[(abs(P[:,0])>.6)][:,2].max())
        for z in np.arange(1.0,2.4,.05): c=(np.hypot(P[:,0],P[:,2]-z)<.155)&(P[:,1]>.15); print(round(z,2),c.sum(),end=' | ')
        print()
    P=np.concatenate([p+d['poste_65']+d['capotou'] for p,d in o.values()]); P0=np.concatenate([p for p,d in o.values()]); T=P0[:,1]>1.40; print('teto',P0[T,1].max(),P[T,1].max(),P[T,1].min(),'z teto',P0[T,2].min(),P0[T,2].max())
