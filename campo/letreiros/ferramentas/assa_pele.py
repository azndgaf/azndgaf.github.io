# Mapa da pele de uma cabeça. python3 assa_pele.py pessoa-l0.glb saida_pele.webp [lado] [malha]
# R espessura até o outro lado (raiz de mm/40: orelha e asa do nariz perto de 0) · G oleosidade (testa, nariz, queixo, lábio) · B oclusão de perto · A curvatura (0,5 = 5 mm de raio)
import sys,json,struct,numpy as np,cv2,trimesh
from trimesh.ray.ray_pyembree import RayMeshIntersector
F,S=sys.argv[1:3]; L=int(sys.argv[3]) if len(sys.argv)>3 else 1024; ALVO=sys.argv[4] if len(sys.argv)>4 else 'cabeca'
b=open(F,'rb').read(); n=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+n]); bn=b[28+n:]
def ac(i):
    a=j['accessors'][i]; v=j['bufferViews'][a['bufferView']]; dt={5121:np.uint8,5123:np.uint16,5125:np.uint32,5126:np.float32,5120:np.int8,5122:np.int16}[a['componentType']]; k={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}[a['type']]; o=v.get('byteOffset',0)+a.get('byteOffset',0); st=v.get('byteStride',0) or k*dt().itemsize
    r=np.lib.stride_tricks.as_strided(np.frombuffer(bn,np.uint8)[o:],(a['count'],k*dt().itemsize),(st,1)).copy().view(dt); return r.astype(np.float32)/np.iinfo(dt).max if a.get('normalized') else r
m=[m for m in j['meshes'] if m['name']==ALVO][0]['primitives'][0]; P=ac(m['attributes']['POSITION']).astype(float); N=ac(m['attributes']['NORMAL']).astype(float); UV=ac(m['attributes']['TEXCOORD_0']).astype(float); I=ac(m['indices']).reshape(-1,3).astype(int); N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9
esc=1.0 if np.ptp(P,0).max()<3 else .01; P=P*esc
T=trimesh.Trimesh(P,I,process=False); R=RayMeshIntersector(T); nv=len(P); rng=np.random.default_rng(3)
def cone(n,k,ab):
    a=np.where(np.abs(n[:,:1])<.9,[[1.,0,0]],[[0,1.,0]]); t=np.cross(n,a); t/=np.linalg.norm(t,axis=1,keepdims=True); u=np.cross(n,t); ph=2.399963*k+rng.random(len(n))*6.283; c=1-(k+.5)/K*(1-np.cos(ab)); s=np.sqrt(1-c*c); return n*c+t*(s*np.cos(ph))[:,None]+u*(s*np.sin(ph))[:,None]
K=24; E=np.zeros((K,nv)); O=np.zeros(nv)
for k in range(K):
    d=cone(-N,k,.75); o=P-N*2e-4; _,ri,loc=None,None,None; loc,ri,ti=R.intersects_location(o,d,multiple_hits=False); h=np.full(nv,.06); h[ri]=np.linalg.norm(loc-o[ri],axis=1); E[k]=h
    d=cone(N,k,1.35); o=P+N*2e-4; loc,ri,ti=R.intersects_location(o,d,multiple_hits=False); h=np.full(nv,1.); h[ri]=np.linalg.norm(loc-o[ri],axis=1); O+=np.clip(h/.035,0,1)
esp=np.median(E,0)*1000; ocl=O/K
# vizinhança por posição (as costuras do UV não podem aparecer) e curvatura
ch=np.round(P*2e4).astype(int); _,gr=np.unique(ch,axis=0,return_inverse=True); gr=gr.ravel(); ng=gr.max()+1
def junta(x): s=np.zeros(ng); c=np.zeros(ng); np.add.at(s,gr,x); np.add.at(c,gr,1); return s/c
G=np.vstack([gr[I[:,[0,1]]],gr[I[:,[1,2]]],gr[I[:,[2,0]]]]); G=np.unique(np.sort(G,1),axis=0); G=G[G[:,0]!=G[:,1]]; pg=np.stack([junta(P[:,i]) for i in range(3)],1); nw=np.stack([junta(N[:,i]) for i in range(3)],1); nw/=np.linalg.norm(nw,axis=1,keepdims=True)+1e-9
e=pg[G[:,1]]-pg[G[:,0]]; l2=(e**2).sum(1)+1e-12; kc=((nw[G[:,1]]-nw[G[:,0]])*e).sum(1)/l2; cu=np.zeros(ng); cc=np.zeros(ng)
for a in(0,1): np.add.at(cu,G[:,a],np.abs(kc)); np.add.at(cc,G[:,a],1)
cu/=np.maximum(cc,1)
def macia(x,v):
    for _ in range(v): s=x.copy(); c=np.ones(ng); np.add.at(s,G[:,0],x[G[:,1]]); np.add.at(s,G[:,1],x[G[:,0]]); np.add.at(c,G[:,0],1); np.add.at(c,G[:,1],1); x=s/c
    return x
cu=macia(cu,3); esp=macia(junta(esp),2); ocl=macia(junta(ocl),1)
# zonas oleosas, medidas a partir da ponta do nariz (o ponto mais à frente do meio do rosto)
meio=np.abs(P[:,0]-np.median(P[:,0]))<.012; yt=P[:,1].max(); face=meio&(P[:,1]>yt-.21)&(P[:,1]<yt-.08); nz=P[np.where(face)[0][P[face,2].argmax()]]; q=pg-nz; g=lambda c,s:np.exp(-(((q-np.array(c))/np.array(s))**2).sum(1))
ole=.22+.62*g((0,.062,-.02),(.042,.022,.05))+.85*g((0,.002,-.008),(.017,.016,.022))+.55*g((0,.028,-.012),(.010,.028,.02))+.42*g((0,-.062,-.015),(.016,.013,.03))+.5*g((0,-.024,-.012),(.024,.010,.022))+.16*(g((.034,-.004,-.03),(.02,.018,.03))+g((-.034,-.004,-.03),(.02,.018,.03)))
print('nariz',nz.round(3),'espessura mm p5/50/95',np.percentile(esp,[5,50,95]).round(1),'ocl',np.percentile(ocl,[5,50]).round(2),'curv 1/m',np.percentile(cu,[50,95]).round(0))
C=np.stack([np.sqrt(np.clip(esp,0,40)/40),np.clip(ole,0,1),ocl,np.clip(cu/400,0,1)],1)[gr]
# desenha no UV com folga de 6 px
im=np.zeros((L,L,4),np.float32); w=np.zeros((L,L),np.float32)
for t in I:
    p=UV[t]*L-.5; x0,y0=np.floor(p.min(0)).astype(int); x1,y1=np.ceil(p.max(0)).astype(int); x0,y0=max(x0,0),max(y0,0); x1,y1=min(x1,L-1),min(y1,L-1)
    if x1<x0 or y1<y0: continue
    X,Y=np.meshgrid(np.arange(x0,x1+1),np.arange(y0,y1+1)); d=(p[1,1]-p[2,1])*(p[0,0]-p[2,0])+(p[2,0]-p[1,0])*(p[0,1]-p[2,1])
    if abs(d)<1e-9: continue
    a=((p[1,1]-p[2,1])*(X-p[2,0])+(p[2,0]-p[1,0])*(Y-p[2,1]))/d; bb=((p[2,1]-p[0,1])*(X-p[2,0])+(p[0,0]-p[2,0])*(Y-p[2,1]))/d; c=1-a-bb; ok=(a>-.02)&(bb>-.02)&(c>-.02)
    im[Y[ok],X[ok]]=a[ok][:,None]*C[t[0]]+bb[ok][:,None]*C[t[1]]+c[ok][:,None]*C[t[2]]; w[Y[ok],X[ok]]=1
for _ in range(6):
    k=np.ones((3,3)); s=cv2.filter2D(im*w[...,None],-1,k,borderType=cv2.BORDER_CONSTANT); c=cv2.filter2D(w,-1,k,borderType=cv2.BORDER_CONSTANT); z=(w<.5)&(c>0); im[z]=s[z]/c[z][:,None]; w[z]=1
im=np.clip(im*255+.5,0,255).astype(np.uint8)
from PIL import Image
# alfa em imagem separada: navegador mistura cor com alfa. Curvatura vai embaixo, em cinza
sai=np.zeros((L,L,3),np.uint8); sai[...]=im[...,:3]; Image.fromarray(sai).save(S,quality=92,method=6); Image.fromarray(im[...,3]).resize((L//2,L//2),Image.LANCZOS).save(S.replace('.webp','_curva.webp'),quality=90)
np.save('/tmp/pele_nz.npy',nz)
