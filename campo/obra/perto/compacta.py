# Emagrece o GLB sem mudar a forma: cor do vértice em byte, sem a segunda UV onde ela não serve, sem dado repetido. Uso: from compacta import compacta; compacta('x.glb', com_arte={'revista'})
import json,struct,numpy as np,os
TP={5120:'i1',5121:'u1',5122:'<i2',5123:'<u2',5125:'<u4',5126:'<f4'}; NC={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4,'MAT4':16}
def compacta(arq,com_arte=()):   # com_arte=None: mantém todas as UVs. Formas (morph) são mantidas
    d=open(arq,'rb').read(); n=struct.unpack('<I',d[12:16])[0]; j=json.loads(d[20:20+n]); b=d[28+n:]; A=j['accessors']; V=j['bufferViews']; novo=bytearray(); VV=[]; AA=[]; feito={}
    def bv(raw,alvo=None):
        while len(novo)%4: novo.append(0)
        v=dict(buffer=0,byteOffset=len(novo),byteLength=len(raw)); alvo and v.update(target=alvo); novo.extend(raw); VV.append(v); return len(VV)-1
    def le(i): a=A[i]; v=V[a['bufferView']]; o=v.get('byteOffset',0)+a.get('byteOffset',0); k=NC[a['type']]; return np.frombuffer(b,TP[a['componentType']],a['count']*k,o).reshape(-1,k)
    def poe(i,cor=False,indice=False):
        ch=(i,cor)
        if ch in feito: return feito[ch]
        x=le(i); a=dict(A[i]); a.pop('byteOffset',0)
        if cor: x=x.astype('f8')/(65535 if a['componentType']==5123 else 255 if a['componentType']==5121 else 1); x=(x.clip(0,1)*255+.5).astype('u1'); x=np.c_[x,np.full(len(x),255,'u1')] if x.shape[1]==3 else x; a.update(componentType=5121,type='VEC4',normalized=True); a.pop('min',0); a.pop('max',0)
        if indice and x.max()<65535: x=x.astype('<u2'); a['componentType']=5123
        a['bufferView']=bv(x.tobytes(),34963 if indice else 34962 if a['type']!='MAT4' else None); AA.append(a); feito[ch]=len(AA)-1; return feito[ch]
    for m in j['meshes']:
        for p in m['primitives']:
            nome=j['materials'][p['material']]['name']
            if com_arte is not None and nome not in com_arte: p['attributes'].pop('TEXCOORD_1',0)
            p['attributes']={k:poe(i,k.startswith('COLOR')) for k,i in p['attributes'].items()}; p['indices']=poe(p['indices'],False,True)
            if 'targets' in p: p['targets']=[{k:poe(i) for k,i in t.items()} for t in p['targets']]
    for im in j.get('images',[]):
        if 'bufferView' in im: v=V[im['bufferView']]; o=v.get('byteOffset',0); im['bufferView']=bv(b[o:o+v['byteLength']])
    j['accessors']=AA; j['bufferViews']=VV; j['buffers']=[dict(byteLength=len(novo))]; t=json.dumps(j,separators=(',',':'),ensure_ascii=False).encode(); t+=b' '*(-len(t)%4); novo+=b'\0'*(-len(novo)%4)
    open(arq,'wb').write(struct.pack('<4sII',b'glTF',2,28+len(t)+len(novo))+struct.pack('<I4s',len(t),b'JSON')+t+struct.pack('<I4s',len(novo),b'BIN\0')+novo); print(arq,'MB',round(os.path.getsize(arq)/1e6,2))
