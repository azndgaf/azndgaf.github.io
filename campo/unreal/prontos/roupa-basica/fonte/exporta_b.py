import numpy as np,json,struct,pickle,sys,shutil;sys.path.insert(0,'.');import basico,prova_b as pb
from PIL import Image
D='campo/unreal/prontos/roupa-basica/';W='./'
Y=lambda v:np.asarray(v,float)[:,[0,2,1]]*[1,1,-1]
def grava(arq,q,partes):
    o=json.load(open(W+f'osso_{q}.json'));J,PA=o['J'],o['pais'];NO=[str(n) for n in np.load(W+pb.CORPO[q],allow_pickle=True)['nomes']];JJ=Y(np.array([J[n] for n in NO]));JJ[0]=[0,0,0]
    buf=bytearray();g=dict(asset=dict(version='2.0',generator='moda/roupa-basica'),scene=0,scenes=[dict(nodes=[0])],nodes=[],meshes=[],materials=[],images=[],textures=[],samplers=[dict(wrapS=10497,wrapT=10497,minFilter=9987,magFilter=9729)],accessors=[],bufferViews=[],skins=[])
    def ac(a,tp,al=None,norm=False):
        while len(buf)%4:buf.append(0)
        ct={'f':5126,'I':5125,'B':5121}[a.dtype.char];bv=dict(buffer=0,byteOffset=len(buf),byteLength=a.nbytes);al and bv.update(target=al);buf.extend(a.tobytes());g['bufferViews'].append(bv);d=dict(bufferView=len(g['bufferViews'])-1,componentType=ct,count=len(a) if a.ndim>1 else a.size,type=tp);norm and d.update(normalized=True)
        if tp=='VEC3' and ct==5126:d.update(min=a.min(0).tolist(),max=a.max(0).tolist())
        g['accessors'].append(d);return len(g['accessors'])-1
    for i,n in enumerate(NO):
        p=PA[n];d=dict(name=n,translation=(JJ[i]-(JJ[NO.index(p)] if p else 0)).tolist());c=[NO.index(m) for m in NO if PA[m]==n];c and d.update(children=c);g['nodes'].append(d)
    ib=np.tile(np.eye(4,dtype='f'),(len(JJ),1,1));ib[:,3,:3]=-JJ;g['skins'].append(dict(joints=list(range(len(NO))),skeleton=0,inverseBindMatrices=ac(ib.reshape(-1,16).astype('f'),'MAT4')))
    for p in partes:
        i4=np.argsort(-p['P'],1)[:,:4];w=np.take_along_axis(p['P'],i4,1);w[w<.004]=0;w/=w.sum(1,keepdims=True);i4=np.where(w>0,i4,0);at=dict(POSITION=ac(Y(p['x']).astype('f'),'VEC3',34962),NORMAL=ac(Y(p['n']).astype('f'),'VEC3',34962),JOINTS_0=ac(i4.astype('B'),'VEC4',34962),WEIGHTS_0=ac(w.astype('f'),'VEC4',34962),TEXCOORD_0=ac((np.asarray(p['uv'])*[1,-1]+[0,1]).astype('f'),'VEC2',34962))
        if p.get('m') is not None:at['TEXCOORD_1']=ac((np.asarray(p['m'])/.02).astype('f'),'VEC2',34962)
        at['COLOR_0']=ac((np.c_[p['solto'],0*p['solto'],0*p['solto'],1+0*p['solto']]*255).round().astype('B'),'VEC4',34962,True)
        k=len(g['textures'])
        for t in('cor','orm','normal'):g['images'].append(dict(uri=f"tex/{p['tex']}_{t}.jpg"));g['textures'].append(dict(source=len(g['images'])-1,sampler=0))
        g['materials'].append(dict(name='M_'+p['tex'],doubleSided=p['dupla'],pbrMetallicRoughness=dict(baseColorTexture=dict(index=k),metallicRoughnessTexture=dict(index=k+1)),occlusionTexture=dict(index=k+1),normalTexture=dict(index=k+2)))
        g['meshes'].append(dict(name=p['nome'],primitives=[dict(attributes=at,indices=ac(p['f'].astype('I').ravel(),'SCALAR',34963),material=len(g['materials'])-1)]));g['nodes'].append(dict(name=p['nome'],mesh=len(g['meshes'])-1,skin=0));g['scenes'][0]['nodes'].append(len(g['nodes'])-1)
    while len(buf)%4:buf.append(0)
    g['buffers']=[dict(byteLength=len(buf))];js=json.dumps(g,separators=(',',':')).encode();js+=b' '*(-len(js)%4);open(arq,'wb').write(struct.pack('<4sII',b'glTF',2,28+len(js)+len(buf))+struct.pack('<I4s',len(js),b'JSON')+js+struct.pack('<I4s',len(buf),b'BIN\0')+bytes(buf))
fich={}
for q in('ele','ela'):
    R=pickle.load(open(W+f'{q}_basico.pkl','rb'));fich[q]={}
    for p in list(R)+['tenis']:
        if p=='tenis':r=pb.tenis(q);P=r['P'];sol=np.zeros(len(P));m=None
        else:
            r=R[p]['jogo'];P,_=basico.pesa(q,p,r['x'],r['f'],W+pb.CORPO[q]);z=r['x'][:,2];m=r['m']
            sol=np.clip((.16-z)/.14,0,1)*.6 if p=='calca' else np.clip((z.min()+.22-z)/.22,0,1)*.9
        nome=f'{q}_{p}';grava(D+nome+'.glb',q,[dict(nome=nome,x=r['x'],n=r['n'],f=np.asarray(r['f']),uv=r['uv'],m=m,P=P,tex=nome,solto=sol,dupla=True)]);fich[q][p]=dict(triangulos=int(len(r['f'])),vertices=int(len(r['x'])))
        for t in('cor','orm','normal'):
            a=Image.open(W+f'tex/{nome}_{t}.jpg');a=a.resize((2048,2048),Image.LANCZOS) if a.width>2048 else a;a.save(D+f'tex/{nome}_{t}.jpg',quality=90,subsampling=0 if t=='normal' else 2)
    # pele que some, em cm ao longo do osso
    d=np.load(W+pb.CORPO[q],allow_pickle=True);v=d['v'];s=basico.esconde(q,W+pb.CORPO[q]);nm=[str(n) for n in d['nomes']];J=json.load(open(W+f'osso_{q}.json'))['J'];k=np.argmax(d['W'],1);pe={}
    for b,f_ in(('upperarm','lowerarm'),('calf','foot'),('thigh','calf'),('foot','ball')):
        a,c=np.array(J[b+'_l']),np.array(J[f_+'_l']);m=(k==nm.index(b+'_l'));t=(v[m]-a)@(c-a)/((c-a)@(c-a));e=s[m];pe[b+'_l e _r']=dict(some_de=round(float(np.percentile(t[e],2)),2) if e.any() else None,some_ate=round(float(np.percentile(t[e],98)),2) if e.any() else None,parte_que_some_pct=int(100*e.mean()))
    for b in('pelvis','spine_01','spine_02','spine_03','spine_04','spine_05','clavicle_l','neck_01','ball_l'):pe[b]=dict(parte_que_some_pct=int(100*s[k==nm.index(b)].mean()))
    fich[q]['pele_que_some']=pe
for a,b in(('det_jeans.png','jeans_fio_normal.png'),('det_malha.png','malha_fio_normal.png')):shutil.copy(W+'tex/'+a,D+'tex/'+b)
json.dump(fich,open(D+'ficha.json','w'),indent=1,ensure_ascii=False);print(json.dumps(fich,indent=0,ensure_ascii=False)[:2600])
