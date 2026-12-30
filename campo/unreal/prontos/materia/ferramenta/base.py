# Ruído, textura, distância e glTF da biblioteca de matéria
import numpy as np,cv2,os,json,math; f4=np.float32; S=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1)); mx=lambda a,b,t:a+(b-a)*(t[...,None] if np.ndim(t)==2 else t); A3=lambda *c:np.array(c,f4); u8=lambda a:(np.clip(a,0,1)*255+.5).astype(np.uint8)
def ruido(n,L,esc,sem,oit=4,ganho=.55,ax=1.,ay=1.,m=None):      # 0 a 1, tamanho em metros
    m=m or n; r=np.random.default_rng(sem); o=np.zeros((m,n),f4); w=1; t=0
    for k in range(oit): cx=max(2,int(round(L/(esc*ax)*2**k))); cy=max(2,int(round(L*m/n/(esc*ay)*2**k))); 
    for k in range(oit):
        cx=min(n,max(2,int(round(L/(esc*ax)*2**k)))); cy=min(m,max(2,int(round(L*m/n/(esc*ay)*2**k)))); q=np.pad(r.random((cy,cx)).astype(f4),3,mode='wrap'); X=((np.arange(n)+.5)/n*cx-.5+3).astype(f4); Y=((np.arange(m)+.5)/m*cy-.5+3).astype(f4); o+=w*cv2.remap(q,np.broadcast_to(X,(m,n)).copy(),np.broadcast_to(Y[:,None],(m,n)).copy(),cv2.INTER_CUBIC); t+=w; w*=ganho
    return np.clip(.5+(o/t-.5)*2.,0,1)
def jpg(n,a,q=90): cv2.imwrite(f'{S}/{n}.jpg',a[...,::-1] if a.ndim==3 else a,[cv2.IMWRITE_JPEG_QUALITY,q]+([cv2.IMWRITE_JPEG_SAMPLING_FACTOR,cv2.IMWRITE_JPEG_SAMPLING_FACTOR_444] if 'normal' in n else []))
def textura(nome,cor,h,rug,me,px,py,ao=(.006,.006),forca=1.,q=90,emenda=False,molhar=None):      # cor linear, h em metros, seca. Normal OpenGL
    h=h.astype(f4); g=cv2.copyMakeBorder(h,40,40,40,40,cv2.BORDER_WRAP if emenda else cv2.BORDER_REPLICATE); gx=(g[40:-40,41:-39]-g[40:-40,39:-41])/2/px; gy=(g[41:-39,40:-40]-g[39:-41,40:-40])/2/py; n=np.stack([-gx*forca,gy*forca,np.ones_like(h)],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True); k=max(1.5,min(12,ao[0]/px)); o=np.clip(1-np.maximum(cv2.GaussianBlur(g,(0,0),k)[40:-40,40:-40]-h,0)/ao[1],.2,1)
    jpg(f'T_{nome}_cor',u8(np.clip(cor,.002,.95)**(1/2.2)),q); jpg(f'T_{nome}_normal',u8(n*.5+.5),min(q,84)); jpg(f'T_{nome}_orm',u8(np.stack([o,np.clip(rug,.04,1)*np.ones_like(h),np.clip(me,0,1)*np.ones_like(h)],-1)),88); print(nome,h.shape,'albedo',cor.reshape(-1,3).mean(0).round(3),'rug',round(float(np.mean(rug)),2),flush=True)
def normais(P,F):
    P=np.asarray(P,np.float64); F=np.asarray(F); N=np.zeros_like(P); c=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]) if F.shape[1]==3 else np.cross(P[F[:,2]]-P[F[:,0]],P[F[:,3]]-P[F[:,1]])
    for i in range(F.shape[1]): np.add.at(N,F[:,i],c)
    return N/np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-20)
def gltf(arq,malhas,mats,nos=None):      # malhas: nome, mat, P (x,y,z do jogo), UV (v para baixo), F, N e C opcionais; várias com o mesmo nome viram partes
    B=bytearray(); V=[]; A=[]; ml=list(mats); im=[]; tx=[]; M=[]; soma=0
    def poe(a,tipo,comp,alvo,mm=False):
        while len(B)%4: B.append(0)
        V.append(dict(buffer=0,byteOffset=len(B),byteLength=a.nbytes,target=alvo)); B.extend(a.tobytes()); d=dict(bufferView=len(V)-1,componentType=comp,count=len(a) if tipo!='SCALAR' else a.size,type=tipo); 
        if mm: d['min']=[float(x) for x in a.min(0)]; d['max']=[float(x) for x in a.max(0)]
        A.append(d); return len(A)-1
    def t(u):
        if u not in im: im.append(u); tx.append(dict(source=len(im)-1,sampler=0))
        return dict(index=im.index(u))
    for k in ml:
        o=mats[k]; T=o.get('tex','T_'+k); p=dict(metallicFactor=o.get('metal',1.),roughnessFactor=o.get('rug',1.)); d=dict(name=k,pbrMetallicRoughness=p)
        if T: p['baseColorTexture']=t(T+'_cor.'+o.get('ext','jpg')); p['metallicRoughnessTexture']=t(T+'_orm.jpg'); d['occlusionTexture']=t(T+'_orm.jpg')
        if T and o.get('normal',1): d['normalTexture']=t(T+'_normal.jpg')
        if 'cor' in o: p['baseColorFactor']=o['cor']
        if 'luz' in o: d['emissiveTexture']=t(o['luz']); d['emissiveFactor']=[1,1,1]
        if 'brilho' in o: d['emissiveFactor']=o['brilho']; d['extras']=dict(forca=o.get('forca',1))
        if o.get('alfa'): d['alphaMode']=o['alfa']; d['alphaCutoff']=.5 if o['alfa']=='MASK' else None; d={a:b for a,b in d.items() if b is not None}
        if o.get('dupla'): d['doubleSided']=True
        M.append(d)
    ms={}
    for g in malhas:
        F=np.asarray(g['F']); N=g.get('N'); N=normais(g['P'],F) if N is None else N; F3=F if F.shape[1]==3 else np.concatenate([F[:,[0,1,2]],F[:,[0,2,3]]]); a=dict(POSITION=poe(np.asarray(g['P'],'<f4'),'VEC3',5126,34962,True),NORMAL=poe(np.asarray(N,'<f4'),'VEC3',5126,34962),TEXCOORD_0=poe(np.asarray(g['UV'],'<f4'),'VEC2',5126,34962))
        if g.get('UV1') is not None: a['TEXCOORD_1']=poe(np.asarray(g['UV1'],'<f4'),'VEC2',5126,34962)
        if g.get('C') is not None: a['COLOR_0']=poe(np.asarray(g['C'],'<f4'),'VEC4' if np.shape(g['C'])[1]==4 else 'VEC3',5126,34962)
        ms.setdefault(g['nome'],[]).append(dict(attributes=a,indices=poe(F3.astype('<u4').ravel(),'SCALAR',5125,34963),material=ml.index(g['mat']))); soma+=len(F3)
    nm=list(ms); N_=[]
    for o in (nos or [dict(nome=k,malha=k,pos=[0,0,0],giro=0) for k in nm]): N_.append(dict(name=o['nome'],mesh=nm.index(o['malha']),translation=[round(float(v),5) for v in o['pos']],rotation=[round(float(v),6) for v in o.get('quat') or [0,math.sin(o.get('giro',0)/2),0,math.cos(o.get('giro',0)/2)]]))
    J=dict(asset=dict(version='2.0',generator='Cr1me Hed1ondo, Materiais'),scene=0,scenes=[dict(nodes=list(range(len(N_))))],nodes=N_,meshes=[dict(name=k,primitives=v) for k,v in ms.items()],materials=M,textures=tx,images=[dict(uri=u) for u in im],samplers=[dict(wrapS=10497,wrapT=10497)],accessors=A,bufferViews=V,buffers=[dict(uri=arq+'.bin',byteLength=len(B))]); J={k:v for k,v in J.items() if v!=[]}; open(f'{S}/{arq}.bin','wb').write(B); json.dump(J,open(f'{S}/{arq}.gltf','w'),ensure_ascii=False); print(arq,nm,soma,'tri',round(len(B)/1e6,1),'MB',flush=True); return soma

def perto(im,px,mx_):      # distância em metros até o que está pintado, repetindo na borda
    p=int(mx_/px)+4; g=cv2.copyMakeBorder(im,p,p,p,p,cv2.BORDER_WRAP); return cv2.distanceTransform((g<128).astype(np.uint8),cv2.DIST_L2,5)[p:-p,p:-p]*px
def png(n,a): cv2.imwrite(f'{S}/{n}.png',a,[cv2.IMWRITE_PNG_COMPRESSION,9])
def curva(P,n,s=1.,w=1,im=None):      # linha que repete na borda da textura (P em 0..1)
    for i in(-1,0,1):
        for j in(-1,0,1): cv2.polylines(im,[np.round((np.asarray(P)+[i,j])*n*16).astype(np.int32)],False,255,w,cv2.LINE_8,4)

def grao(n,px,menor,maior,sem):      # ruído sem grade: branco filtrado entre dois tamanhos; média 0, desvio 1, repete
    b=np.random.default_rng(sem).normal(0,1,(n,n)); f=np.hypot(*np.meshgrid(np.fft.fftfreq(n,px),np.fft.fftfreq(n,px))); q=np.fft.ifft2(np.fft.fft2(b)*np.exp(-(f*menor*.75)**2)*(1-np.exp(-(f*maior*1.1)**2))).real; return (q/q.std()).astype(f4)
