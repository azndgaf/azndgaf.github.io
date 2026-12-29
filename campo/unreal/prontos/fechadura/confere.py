# Confere os GLB sem abrir motor: nomes, eixo, triângulos, textura dentro. python3 confere.py
import json,struct,glob,os,io,numpy as np,cv2
A=os.path.dirname(os.path.abspath(__file__)); ruim=0
for f in sorted(glob.glob(A+'/*.glb')):
    b=open(f,'rb').read(); n=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+n]); B=b[28+n:]; V=j['bufferViews']; tot=0; R=[]
    def ac(i): a=j['accessors'][i]; v=V[a['bufferView']]; o=v.get('byteOffset',0)+a.get('byteOffset',0); k={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}[a['type']]; t={5126:'<f4',5123:'<u2',5125:'<u4'}[a['componentType']]; return np.frombuffer(B,t,a['count']*k,o).reshape(-1,k)
    for d in j['nodes']:
        p=j['meshes'][d['mesh']]['primitives'][0]; at=p['attributes']; P=ac(at['POSITION']); N=ac(at['NORMAL']); U=ac(at['TEXCOORD_0']); t=len(ac(p['indices']))//3; tot+=t; ok=np.isfinite(P).all() and np.isfinite(N).all() and abs(np.linalg.norm(N,axis=1)-1).max()<.01 and U.min()>=0 and U.max()<=1 and 'TANGENT' in at; R.append(f"{d['name']} {t} tri, zero em {[round(1000*x,1) for x in d.get('translation',[0,0,0])]} mm"+('' if ok else ' RUIM')); ruim+=not ok
        if d['name']=='miolo': c=(P[:,:2].max(0)+P[:,:2].min(0))/2*1000; R[-1]+=f', centro do disco a {np.hypot(*c):.3f} mm do eixo'; ruim+=np.hypot(*c)>.05
    im=[cv2.imdecode(np.frombuffer(B[V[i['bufferView']].get('byteOffset',0):][:V[i['bufferView']]['byteLength']],np.uint8),1).shape[:2] for i in j['images']]; ext='uri' in str(j['images']); ruim+=ext; print(os.path.basename(f),f'{len(b)/1e6:.1f} MB,',tot,'tri,',len(im),'texturas',set(im),'materiais',len(j['materials'])); [print('   ',r) for r in R]
print('TUDO CERTO' if not ruim else f'{ruim} PROBLEMAS')
