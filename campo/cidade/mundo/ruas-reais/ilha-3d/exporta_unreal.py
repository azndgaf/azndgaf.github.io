# Pacote da ilha para a Unreal: tudo em centimetros, X leste, Y sul, Z para cima. Origem no centro da Paulista, nivel do mar em Z 0
import numpy as np,json,pickle,gzip,cv2,csv,os,math
from scipy.ndimage import zoom,map_coordinates
O='/home/claude/campo-repo/campo/unreal/prontos/mapa-ilha/'; b=json.load(open('base.json')); g=8.; W2,H2=int(b['W']*b['p']/g),int(b['H']*b['p']/g); z=np.fromfile('z.f32',np.float32).reshape(H2,W2); x0,y1=b['x0'],b['y1']
# altura: 16 bits, 8 m por ponto. Landscape: escala 800 x 800 cm; Z pela formula do LEIA
zmin,zmax=float(z.min()),float(z.max()); q=np.round((z-zmin)/(zmax-zmin)*65535).astype(np.uint16); cv2.imwrite(O+'altura-8m.png',q)
at=lambda x,y:map_coordinates(z,[(y1-np.asarray(y))/g-.5,(np.asarray(x)-x0)/g-.5],order=1,mode='nearest')
AR=pickle.load(open('malha.pkl','rb'))['ar']; D=pickle.load(open('mao.pkl','rb'))['D']; LG=dict(LOCAL=8.4,COLETORA=10.8,DIVISA=16,CONTORNO=16,ARTERIAL=16.4,MARGINAL=21,VTR=21,RODOVIA=21,SERRA=10); LG['VIA DE PEDESTRES']=5.2; lab=np.load('terra.npz')['lab']; ids=b['ids']
def bairro(m): 
    j=min(max(int((y1-m[1])/b['p']),0),b['H']-1); i=min(max(int((m[0]-x0)/b['p']),0),b['W']-1); return ids[int(lab[j,i])]
R=[dict(c=c,t=int(t),m=int(D[i]),l=LG[c],b=bairro(l[len(l)//2]),p=[[round(float(x)*100),round(float(-y)*100)] for x,y in l]) for i,(c,t,l) in enumerate(AR)]
J=lambda n,o:gzip.open(O+n,'wt',encoding='utf-8',compresslevel=9).write(json.dumps(o,ensure_ascii=False,separators=(',',':')))
J('ruas.json.gz',R); J('viadutos.json.gz',[dict(l=w*2,p=[[round(x*100),round(-y*100),round(h*100)] for x,y,h in l]) for w,l in json.load(open('decks.json'))]); J('tuneis.json.gz',[dict(l=w*2,p=[[round(x*100),round(-y*100),round(h*100),round(c*100)] for x,y,h,c in l]) for w,l in json.load(open('tuneis.json'))])
SR,SN=pickle.load(open('faixas.pkl','rb')); J('faixas.json.gz',dict(linhas=[dict(k=int(k),p=[[round(float(x)*100),round(float(-y)*100)] for x,y in l]) for k,l in SR],desenhos=[[int(k),round(float(x)*100),round(float(-y)*100),round(-math.degrees(an),1),round(float(w)*100),round(float(l)*100)] for k,x,y,an,w,l in SN]))
V=json.loads(open('dist/d/verde.js').read().split('window.VERDE=')[1].split(';window.VERDEB')[0]); J('trilhos.json.gz',[dict(n=l['n'],cor=l['c'],q=[[x*100,-y*100] for x,y in l['q']],elevado=[[[round(x*100),round(-y*100),round(h*100)] for x,y,h in t] for t in l['t']],estacoes=[dict(n=e[0],x=e[1]*100,y=-e[2]*100,elevada=e[3]) for e in l['e']]) for l in V['trilhos']])
P=pickle.load(open('parques.pkl','rb')); J('parques.json.gz',dict(parques=[dict(n=n.title(),p=[[[round(x*100),round(-y*100)] for x,y in q.exterior.simplify(1).coords] for q in getattr(u,'geoms',[u])]) for n,k,u,a in P],lagos=[dict(z=round(h*100),p=[[round(x*100),round(-y*100)] for x,y in p]) for h,p in V['lagos']]))
v=pickle.load(open('verde.pkl','rb')); X=v['X']; h=at(X[:,0],X[:,1]); a=np.zeros(len(X),dtype=[('x','<i4'),('y','<i4'),('z','<i4'),('e','u1'),('giro','u1')]); a['x']=X[:,0]*100; a['y']=-X[:,1]*100; a['z']=h*100-8; a['e']=v['E']; a['giro']=np.random.default_rng(2).integers(0,255,len(X)); gzip.open(O+'arvores.bin.gz','wb').write(a.tobytes())
meta=dict(pontos=[W2,H2],passo_cm=800,canto_x_cm=round(x0*100),canto_y_cm=round(-y1*100),z_min_cm=round(zmin*100),z_max_cm=round(zmax*100),arvores=len(X),especies=V['esp'],ruas=len(R)); json.dump(meta,open(O+'mapa.json','w'),indent=1); print(meta); print({f:os.path.getsize(O+f)//1024 for f in os.listdir(O)})
