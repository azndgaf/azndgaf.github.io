# Monta a esquina em glTF para a Unreal, a partir do que despeja.mjs gravou. python3 monta.py /tmp/q1 SAIDA
import sys,json,os,numpy as np,collections
from PIL import Image
E,S=sys.argv[1:3]; os.makedirs(S,exist_ok=True); T=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../obra/tex/')
MET=[3.0,3.0,.8,2.4,2.4,2.0,.9,2.6,2.6,2.4,1.5,1.2,2.0,2.0,3.0,2.3,2.0,1.1]
NOME=['reboco','concreto','pastilha','marmore_xadrez','granito','porta_enrolar','metal','asfalto','cimento','placa','paralelepipedo','casca','zinco','folhagem','camada14','camada15','concreto_forma','camada17']
im=lambda n:np.asarray(Image.open(T+n+'.webp').convert('RGB')).astype(np.float32)/255
lin=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4); srgb=lambda c:np.where(c<=.0031308,c*12.92,1.055*np.maximum(c,1e-9)**(1/2.4)-.055)
def grava(a,n): Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8)).save(f'{S}/{n}',**({'quality':91} if n.endswith('jpg') else {}))
G={'imgs':[],'tex':{}}
def tex(n):
    if n not in G['tex']: G['tex'][n]=len(G['tex'])
    return {'index':G['tex'][n]}
feitos=set()
def camada(l):
    if l in feitos: return
    feitos.add(l)
    if l==6:   # caixilho, poste e chapa pintada: metal liso com pele de tinta, sem o xadrez de piso
        g=np.random.default_rng(6); q=np.asarray(Image.fromarray((g.random((256,256))*255).astype(np.uint8)).resize((1024,1024),Image.BICUBIC)).astype(np.float32)/255; w=np.asarray(Image.fromarray((g.random((9,9))*255).astype(np.uint8)).resize((1024,1024),Image.BICUBIC)).astype(np.float32)/255
        grava(np.repeat((.90+.05*w+.03*q)[...,None],3,2),'T_metal_cor.jpg'); gy,gx=np.gradient(q); n=np.stack([-gx*.9,gy*.9,np.ones_like(q)],-1); grava(n/np.linalg.norm(n,axis=-1,keepdims=True)*.5+.5,'T_metal_normal.jpg'); grava(np.stack([np.ones_like(q),.42+.22*w+.06*q,np.ones_like(q)],-1),'T_metal_orm.jpg'); return
    c=lin(im(f'c{l:02d}')); c=c*1.15 if l in(3,11,13) else c*4; grava(srgb(np.clip(c,0,1)),f'T_{NOME[l]}_cor.jpg')
    n=im(f'n{l:02d}'); x=n[...,0]*2-1; y=n[...,1]*2-1; z=np.sqrt(np.clip(1-x*x-y*y,.05,1)); grava(np.stack([x,y,z],-1)*.5+.5,f'T_{NOME[l]}_normal.jpg'); grava(np.stack([np.ones_like(x),n[...,2],np.ones_like(x)],-1),f'T_{NOME[l]}_orm.jpg')
imf=lambda n:im(n)[::-1]
def atlas():
    a=np.ones((2048,2048,4),np.float32); a[:]=0; a[48:304,:,:3]=imf('miudos_cor'); a[48:304,:,3]=imf('miudos_alfa')[...,0]; a[304:1024,:,:3]=imf('cartazes'); a[304:1024,:,3]=1; a[1024:,:1024,:3]=imf('folhas_cor'); a[1024:,:1024,3]=imf('folhas_alfa')[...,0]; a[1024:,1024:,:3]=imf('placas'); a[1024:,1024:,3]=1; grava(a[::-1],'T_atlas2.png')
    grava(np.dstack([im('marcas_cor'),im('marcas_alfa')[...,:1]]),'T_atlas3.png'); grava(im('letreiros'),'T_atlas0.jpg'); p=im('pixo')[...,:1]; grava(np.concatenate([np.ones(p.shape[:2]+(3,),np.float32),p],-1),'T_atlas1.png')
atlas(); ARQ={0:'T_atlas0.jpg',1:'T_atlas1.png',2:'T_atlas2.png',3:'T_atlas3.png'}
def material(k):
    tp=k[0]; m={'name':'','pbrMetallicRoughness':{'metallicFactor':0.,'roughnessFactor':.8}}; p=m['pbrMetallicRoughness']
    if tp in(0,3,4):
        l,r,me=k[1:]; camada(l); m['name']=('M_pista' if tp==3 else 'M_calcada' if tp==4 else 'M_'+NOME[l])+(f'_r{r}' if r else '')+('_met' if me else ''); p['baseColorTexture']=tex(f'T_{NOME[l]}_cor.jpg'); p['metallicRoughnessTexture']=tex(f'T_{NOME[l]}_orm.jpg'); m['normalTexture']=tex(f'T_{NOME[l]}_normal.jpg'); p['roughnessFactor']=1-.35*r; p['metallicFactor']=.8 if me else 0.
        if tp==3: p['baseColorFactor']=[.088,.087,.088,1]
    elif tp==1:
        if k[1]==-2: m['name']='M_vidro_jateado'; p['roughnessFactor']=.5; p['baseColorFactor']=[.30,.33,.32,1]; m['emissiveFactor']=[.10,.085,.06]; return m
        m['name']='M_vidro_livre' if k[1]<0 else f'M_sala_{k[1]:02d}_'+('acesa' if k[3] else 'apagada'); p['roughnessFactor']=.05; p['baseColorFactor']=[.05,.06,.065,.3] if k[1]<0 else [.02,.02,.022,1]
        if k[1]<0: m['alphaMode']='BLEND'
        else:
            n=f'T_sala_{k[1]:02d}.jpg'; os.path.exists(f'{S}/{n}') or grava(im(f'sala_{k[1]:02d}'),n); m['emissiveTexture']=tex(n); m['emissiveFactor']=[1,1,1] if k[3] else [.05,.05,.06]
    elif tp==99: m['name']='M_pintura_branca'; p['baseColorFactor']=[.62,.62,.6,1]; p['roughnessFactor']=.65
    elif tp==2: m['name']=f'M_letreiro_{k[1]}'; p['baseColorTexture']=tex(ARQ[k[1]]); p['roughnessFactor']=.45; m['emissiveTexture']=tex(ARQ[k[1]]); m['emissiveFactor']=[.6,.6,.6]
    elif tp==5: m['name']=f'M_luz_{k[1]}'; m['emissiveFactor']=[1,1,1]
    elif tp==10: m['name']='M_luminoso'; m['emissiveFactor']=[.7,.7,.7]
    elif tp==6: m['name']='M_predio_fundo'
    elif tp==7: m['name']='M_gradil'; p['metallicFactor']=.3; p['roughnessFactor']=.5; m['doubleSided']=True
    elif tp in(8,9): m['name']=f'M_recorte_{k[1]}'; p['baseColorTexture']=tex(ARQ[k[1]]); m['alphaMode']='MASK'; m['alphaCutoff']=.4; m['doubleSided']=True
    return m
GRUPO={'lote':'predios','fundo':'fundos'}
arqs=collections.defaultdict(list); tot=0; L=json.load(open(E+'/lista.json'))
from scipy.spatial import cKDTree; RUA=[]
for l in L['lista']:
    b=f"{E}/{l['nome']}."; q=np.fromfile(b+'M',np.uint8).reshape(-1,4)[:,0]==3; q.any() and RUA.append((np.fromfile(b+'P',np.float32).reshape(-1,3)[q]+np.float32([l['ox'],0,l['oz']]))[::5])
RUA=np.concatenate(RUA); KR=cKDTree(RUA[:,[0,2]])
for l in L['lista']:
    if not l['n']: continue
    b=f"{E}/{l['nome']}."; rd=lambda c,t,w:np.fromfile(b+c,t).reshape(-1,w); P=rd('P',np.float32,3)+np.float32([l['ox'],0,l['oz']]); N=rd('N',np.int8,4)[:,:3].astype(np.float32); N/=np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-6); UV=rd('UV',np.float32,2); K=rd('K',np.uint8,4); M=rd("M",np.uint8,4).astype(int); A=rd('A',np.float32,4); I=rd('I',np.uint32,3)
    C=np.power(K[:,:3]/255.,2.2); tp=M[:,0].astype(int); uv=UV.copy(); ch=np.zeros((len(P),4),np.int32); ch[:,0]=tp
    s=tp==0; la=M[:,1].astype(int); la=np.select([la==14,la==15,la==16],[6,9,1],la); la=np.minimum(la,17); uv[s]/=np.float32(MET)[la[s]][:,None]; ch[s,1]=la[s]; ch[s,2]=np.round(M[s,2]/255*2); ch[s,3]=M[s,3]>110
    for t,c in((3,7),(4,8)): s=tp==t; uv[s]/=2.6; ch[s,1]=c
    C[tp==3]=1; C[tp==4]*=.75; C[(tp==1)|(tp==2)]=1
    s=tp==1; ch[s,1]=np.where(K[s,3]>127,-1,M[s,1]); uv[s]/=np.maximum(A[s,:2],.01); h=np.modf(np.abs(np.sin(A[s,3]*7717.3))*43.7)[0]; ch[s,3]=np.where(K[s,3]>127,0,(M[s,3]>2)|(h<.35))   # vidro com sala: a foto da sala ocupa a vidraça inteira; loja sempre acesa, janela 35%
    s=(tp==1)&(ch[:,1]>=0); alt=np.full(len(P),99.); alt[s]=P[s,1]-RUA[KR.query(P[s][:,[0,2]])[1],1]; ch[s&((ch[:,1]==10)|((alt<3.6)&(ch[:,1]>=11)&(ch[:,1]<=18))),1]=-2; ch[ch[:,1]==-2,3]=0   # térreo que não abre: vidro jateado, sem sala desenhada
    for t in(2,8): s=tp==t; ch[s,1]=np.clip(np.round(A[s,0]),0,3) if t==2 else np.where(A[s,0]>2.5,3,2)
    s=(tp==8)&(A[:,0]<=1.5); uv[s]=np.stack([uv[s,0]*.25,.75+uv[s,1]*.25],-1); s=tp==8; C[s]=C[s]*2.2+.05; ch[tp==9,1]=1; ch[tp==5,1]=np.round(M[tp==5,2]/25.5)
    uv[:,1]=1-uv[:,1]   # o jogo lê as imagens de baixo para cima; o glTF, de cima para baixo
    C=np.clip(C,0,1); fx=l['faixas'] or [['recortes',0,0,I.size,l['ox'],l['oz']]]
    for t,i,a,n,x,z in fx:
        q=I[a//3:(a+n)//3]
        if not len(q): continue
        g=GRUPO.get(t,'chao' if t not in('peca','fio','marco','recortes') else 'rua'); prims=[]; kk=ch[q[:,0]]; u,inv=np.unique(kk,axis=0,return_inverse=True); inv=inv.ravel()
        for j,k in enumerate(u):
            f=q[inv==j]; v,ix=np.unique(f,return_inverse=True); prims.append((tuple(int(e) for e in k),P[v],N[v],uv[v],C[v],ix.reshape(-1,3).astype(np.uint32)))
        arqs[f"{l['nome'].split('_')[0]}{l['nome'].split('_')[1]}_{g}"].append((f'{t}_{i:03d}',prims)); tot+=len(q)
rel=[]
# faixas pintadas: a malha da pista guarda s (ao longo) e l (através); acha o ponto do mundo para cada traço
from scipy.interpolate import LinearNDInterpolator
Q=[]; R=[]
for l in L['lista']:
    if not l['nome'].endswith('_m'): continue
    b=f"{E}/{l['nome']}."; M=np.fromfile(b+'M',np.uint8).reshape(-1,4); q=M[:,0]==3
    if q.sum()<100: continue
    A=np.fromfile(b+'A',np.float32).reshape(-1,4)[q]; P=np.fromfile(b+'P',np.float32).reshape(-1,3)[q]+np.float32([l['ox'],0,l['oz']]); W=np.median(M[q,2])/255*40; nf=int(np.median(M[q,3])/25.5+.5); e=np.unique(np.concatenate([A[:,:2],P],1).round(3),axis=0); f=LinearNDInterpolator(e[:,:2],e[:,2:]); s1=A[:,0].max(); V=[]; s=max(1.,float(A[:,0].min())+1)
    s=np.ceil(s/6)*6
    while s+2<s1:
        for n in range(1,nf):
            c=W/nf*n
            for i in range(4): a=f([[s+i*.5,c-.06],[s+i*.5,c+.06],[s+i*.5+.5,c+.06],[s+i*.5+.5,c-.06]]); np.isfinite(a).all() and V.append(a+[0,.006,0])
        s+=6
    v=np.concatenate(V).astype(np.float32); n=len(v)//4; ix=np.concatenate([np.array([[0,1,2],[0,2,3]])+4*i for i in range(n)]).astype(np.uint32); g=np.cross(v[1]-v[0],v[2]-v[0]); ix=ix[:,::-1] if g[1]<0 else ix
    arqs[f"{l['nome'].split('_')[0]}{l['nome'].split('_')[1]}_pintura"].append(('faixas',[((99,0,0,0),v,np.tile(np.float32([0,1,0]),(len(v),1)),np.tile(np.float32([[0,0],[1,0],[1,1],[0,1]]),(n,1)),np.ones((len(v),3)),ix)])); R.append((W,nf,n)); Q.append(P[::7])
print('pista: largura, faixas, traços',R); from scipy.spatial import cKDTree; Q=np.concatenate(Q); kd=cKDTree(Q[:,[0,2]])
D=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../obra/dados/quadra1.json'))); postes=[]
for p in D['mobilia']:
    if p.get('luz') or p.get('so_luz'): g=np.radians(p.get('giro',0)); w=-2.35 if p.get('luz') else -2.0-(.5 if p.get('alto') else 0); y=Q[kd.query([p['x'],p['z']])[1],1]+.15+(8.8 if p.get('luz') else 8.75+p.get('alto',0)); postes.append([p['x']+np.sin(g)*w,float(y),p['z']+np.cos(g)*w])
def fim(nome,objs):
    G['tex']={}; bufs=[];views=[];acc=[];mats=[];mi={};nodes=[];meshes=[];o=0
    def poe(a,t,ct,alvo,mm=False,norm=False):
        nonlocal o; b=a.tobytes(); b+=b'\0'*(-len(b)%4); views.append({'buffer':0,'byteOffset':o,'byteLength':len(b),'target':alvo}); o+=len(b); bufs.append(b); q={'bufferView':len(views)-1,'componentType':ct,'count':a.size if t=='SCALAR' else len(a),'type':t}
        if mm: q['min']=a.min(0).tolist(); q['max']=a.max(0).tolist()
        if norm: q['normalized']=True
        acc.append(q); return len(acc)-1
    for n,prims in objs:
        ce=np.concatenate([p[1] for p in prims]); c=np.float32([(ce[:,0].min()+ce[:,0].max())/2,ce[:,1].min(),(ce[:,2].min()+ce[:,2].max())/2]); pr=[]
        for k,P,N,U,C,I in prims:
            if k not in mi: mi[k]=len(mats); mats.append(material(k))
            c4=np.concatenate([C,np.ones((len(C),1))],1); pr.append({'attributes':{'POSITION':poe((P-c).astype(np.float32),'VEC3',5126,34962,True),'NORMAL':poe(N.astype(np.float32),'VEC3',5126,34962),'TEXCOORD_0':poe(U.astype(np.float32),'VEC2',5126,34962),'COLOR_0':poe((c4*65535).astype(np.uint16),'VEC4',5123,34962,norm=True)},'indices':poe(I.ravel(),'SCALAR',5125,34963),'material':mi[k]})
        nodes.append({'name':n,'mesh':len(meshes),'translation':[float(c[0]-ORI[0]),float(c[1]-ORI[1]),float(c[2]-ORI[2])]}); meshes.append({'name':n,'primitives':pr})
    t=sorted(G['tex'],key=G['tex'].get); j={'asset':{'version':'2.0','generator':'campo/unreal/ferramentas/monta.py'},'scene':0,'scenes':[{'nodes':list(range(len(nodes)))}],'nodes':nodes,'meshes':meshes,'materials':mats,'textures':[{'source':i,'sampler':0} for i in range(len(t))],'samplers':[{'wrapS':10497,'wrapT':10497}],'images':[{'uri':x} for x in t],'accessors':acc,'bufferViews':views,'buffers':[{'uri':nome+'.bin','byteLength':o}]}
    if not t:
        for q in('textures','samplers','images'): del j[q]
    json.dump(j,open(f'{S}/{nome}.gltf','w'),separators=(',',':')); open(f'{S}/{nome}.bin','wb').write(b''.join(bufs)); rel.append((nome,len(objs),sum(len(p[5]) for _,q in objs for p in q),round(o/1e6,1),len(mats)))
ORI=(570.,0.,20.)
for n,ob in sorted(arqs.items()):
    lim=22e6; lote=[];ac=0;parte=0; tam=lambda ps:sum(len(p[1])*40+p[5].size*4 for p in ps)
    grande=sum(tam(p) for _,p in ob)>lim
    for x in ob:
        if ac+tam(x[1])>lim and lote: fim(f'{n}_{parte}',lote); parte+=1; lote=[];ac=0
        lote.append(x); ac+=tam(x[1])
    fim(f'{n}_{parte}' if grande else n,lote)
for r in rel: print(*r)
print('triangulos',tot); json.dump({'origem_no_jogo':ORI,'nota':'metros, Y para cima, mesma origem dos glTF. postes: ponto da lâmpada, foco para baixo, 3000 K. vitrines: [x,y,z,largura], luz da loja que cai na calçada','postes':[[round(a-b,2) for a,b in zip(q,ORI)] for q in postes],'vitrines':[[round(a-b,2) for a,b in zip(q[:3],ORI)]+[round(q[3],1)] for q in L['luzes'] if q[4]!=7 or q[3]!=1]},open(S+'/luzes.json','w'))
