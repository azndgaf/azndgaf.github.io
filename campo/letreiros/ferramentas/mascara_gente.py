# Que tecido é cada pedaço do corpo das pessoas do jogo (Microsoft Rocketbox, MIT). python3 mascara_gente.py PASTA/paulista/assets/pessoas SAIDA
# Uma folha só para todas: cada pessoa tem uma casa de 256; valor 0 = sem trama (pele, sapato, fundo), 1 a 8 = tecido + 1
import sys,json,struct,glob,os,numpy as np,cv2
D,S=sys.argv[1:3]; L=256
# (de cima, de baixo) na ordem alfabética: j jeans p popeline m malha o moletom r ribana f flanelado c couro l linho
T='pp fp fp pp pp pp pp pp pp pp pj pp pp fj pp pp pp pp pp pp pp fj mj mj mp cp pj pp cj mj fp pp mm oj mj fj mp mj mj mp pp mp pp fp op lp mj oj pj mj oo pj jj oj pp ll mj oj op ll mj ll pp pp pp pp pp pp pp pp pp pp mm mj mj mm mm mm jj'.split()
I=dict(zip('jpmorfcl',range(1,9))); N=[os.path.basename(f)[:-10] for f in sorted(glob.glob(D+'/*_body.webp'))]; assert len(N)==len(T),(len(N),len(T))
def le(f):
    b=open(f,'rb').read(); n=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+n]); bn=b[28+n:]
    def ac(i):
        a=j['accessors'][i]; v=j['bufferViews'][a['bufferView']]; dt={5121:np.uint8,5123:np.uint16,5125:np.uint32,5126:np.float32,5120:np.int8,5122:np.int16}[a['componentType']]; k={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}[a['type']]; o=v.get('byteOffset',0)+a.get('byteOffset',0); st=v.get('byteStride',0) or k*dt().itemsize
        r=np.lib.stride_tricks.as_strided(np.frombuffer(bn,dt,offset=o,count=(st*(a['count']-1))//dt().itemsize+k),(a['count'],k),(st,dt().itemsize)).copy(); return r.astype(np.float32)/np.iinfo(dt).max if a.get('normalized') else r
    return j,ac
C=9; folha=np.zeros((-(-len(N)//C)*L,C*L),np.uint8); lista={}
for q,nome in enumerate(N):
    j,ac=le(f'{D}/{nome}.glb'); reg=np.zeros((L,L),np.uint8)
    for m in j['meshes']:
        for p in m['primitives']:
            if j['materials'][p['material']]['name'].lower().find('body')<0: continue
            sk=[n for n in j['nodes'] if n.get('mesh')==j['meshes'].index(m)][0]['skin']; os_=[j['nodes'][i]['name'] for i in j['skins'][sk]['joints']]; A=p['attributes']; uv=ac(A['TEXCOORD_0']); J=ac(A['JOINTS_0']).astype(int); W=ac(A['WEIGHTS_0']); ix=ac(p['indices']).reshape(-1,3).astype(int)
            def parte(n): return 4 if any(k in n for k in('Hand','Finger')) else 5 if any(k in n for k in('Foot','Toe')) else 3 if any(k in n for k in('Head','Neck','Jaw','Eye')) else 2 if any(k in n for k in('Thigh','Calf','Pelvis')) else 1
            pt=np.array([parte(n) for n in os_]); v=np.zeros((len(uv),6)); 
            for k in range(4): v[np.arange(len(uv)),pt[J[:,k]]]+=W[:,k]
            d=v.argmax(1)
            for t in ix: 
                c=np.bincount(d[t],minlength=6).argmax(); pts=np.round((uv[t]%1.0001)*L*16).astype(np.int32); cv2.fillConvexPoly(reg,pts,int(c),shift=4)
    im=cv2.imread(f'{D}/{nome}_body.webp'); g=cv2.resize(im,(L,L),interpolation=cv2.INTER_AREA); lab=cv2.cvtColor(g.astype(np.float32)/255,cv2.COLOR_BGR2LAB)
    mao=lab[(reg==4)&(lab[...,0]>25)]; ref=np.median(mao,0) if len(mao)>50 else np.array([65,17,22])
    luva=np.hypot(ref[1]-17,ref[2]-20)>17                                       # luva de trabalho: a referência passa a ser a pele comum
    if luva: ref=np.array([65,17,22])
    dc=np.hypot(lab[...,1]-ref[1],lab[...,2]-ref[2]); pele=((dc<11)&(lab[...,0]>ref[0]-32)&(lab[...,1]>8)).astype(np.uint8)
    pele=cv2.morphologyEx(pele,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)); pele=cv2.dilate(cv2.morphologyEx(pele,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8)),np.ones((3,3),np.uint8))
    r=cv2.dilate(reg,np.ones((3,3),np.uint8)); o=np.zeros((L,L),np.uint8); a,b=T[q]; o[r==1]=I[a]; o[r==2]=I[b]
    nc,cc=cv2.connectedComponents((r>0).astype(np.uint8)); tronco=np.zeros((L,L),bool)
    for k in range(1,nc):
        z=cc==k
        if (r[z]==1).mean()>.5: tronco|=z
    o[tronco&(r==2)]=I[a]
    # a barra da camisa cai sobre o quadril: ali quem manda é a cor do peito
    cima=lab[(reg==1)&(pele==0)]; baixo=lab[(reg==2)&(pele==0)]
    if a!=b and len(cima) and len(baixo):
        ca,cb=np.median(cima,0),np.median(baixo,0)
        if np.linalg.norm(ca-cb)>14: z=(reg==2)&~tronco; w=(reg==2)&tronco; o[w&(np.linalg.norm(lab-cb,axis=2)+12<np.linalg.norm(lab-ca,axis=2))]=I[b]; o[z&(np.linalg.norm(lab-ca,axis=2)+6<np.linalg.norm(lab-cb,axis=2))]=I[a]
    o[(pele>0)]=0; o=np.where(o>0,o,0).astype(np.uint8); o=cv2.medianBlur(o,5); y,x=divmod(q,C); folha[y*L:y*L+L,x*L:x*L+L]=o; lista[nome]=[x,y]
cv2.imwrite(S+'/pessoas_tecido.png',folha); json.dump({'lado':L,'col':C,'lin':folha.shape[0]//L,'casa':lista},open(S+'/pessoas_tecido.json','w'),separators=(',',':'))
cor=np.array([[0,0,0],[200,90,40],[230,230,230],[80,200,80],[60,60,230],[0,220,220],[200,0,200],[30,90,150],[180,220,255]],np.uint8)[folha]; cv2.imwrite('/tmp/m/ver.png',cv2.resize(cor,None,fx=.75,fy=.75,interpolation=cv2.INTER_NEAREST))
