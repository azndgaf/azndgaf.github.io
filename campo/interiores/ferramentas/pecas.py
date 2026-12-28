#!/usr/bin/env python3
"""Tira das roupas vestíveis (../provador) a malha que fica pendurada na arara e sai em tex/pecas.json: décimo de milímetro x5, normal e triângulos. Uso: python3 pecas.py caio"""
import json,struct,sys,os,numpy as np
A=os.path.dirname(os.path.abspath(__file__));Q=sys.argv[1] if len(sys.argv)>1 else 'caio';S={}
for n in ('camiseta','moletom','camisa','jeans','tenis'):
    b=open(f'{A}/../provador/{Q}/{n}.glb','rb').read();k=struct.unpack('<I',b[12:16])[0];j=json.loads(b[20:20+k]);d=b[28+k:];p=j['meshes'][0]['primitives'][0]
    def le(i,c,t):
        a=j['accessors'][i];v=j['bufferViews'][a['bufferView']];return np.frombuffer(d,t,a['count']*c,v.get('byteOffset',0)+a.get('byteOffset',0))
    I=j['accessors'][p['indices']]['componentType'];S[n]=dict(P=np.round(le(p['attributes']['POSITION'],3,np.float32)*2000).astype(int).tolist(),N=np.round(le(p['attributes']['NORMAL'],3,np.float32)*127).astype(int).tolist(),I=le(p['indices'],1,np.uint16 if I==5123 else np.uint32).astype(int).tolist())
json.dump(S,open(A+'/../tex/pecas.json','w'),separators=(',',':'));print({k:len(v['I'])//3 for k,v in S.items()},os.path.getsize(A+'/../tex/pecas.json')//1024,'KB')
