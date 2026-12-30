# Chapa do letreiro no quadro da portaria (glTF: x entra no conjunto, y sobe, z = -norte) e troca das letras velhas. python3 monta.py
import numpy as np,json,os,math,shutil
AQ=os.path.dirname(os.path.abspath(__file__));P=AQ+'/../../../unreal/prontos/portaria-principal/';FA=AQ+'/../../../unreal/prontos/farmacia/';OUT='/tmp/lpl/'
class G:
    """lê e regrava um glTF separado; só mexe na malha pedida"""
    def __init__(s,f): s.f=f;s.j=json.load(open(f));s.b=open(os.path.join(os.path.dirname(f),s.j['buffers'][0]['uri']),'rb').read()
    TP={5126:np.float32,5123:np.uint16,5125:np.uint32,5121:np.uint8};NC={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}
    def le(s,i): a=s.j['accessors'][i];v=s.j['bufferViews'][a['bufferView']];n=s.NC[a['type']];q=np.frombuffer(s.b,s.TP[a['componentType']],a['count']*n,v.get('byteOffset',0)+a.get('byteOffset',0));return q.reshape(-1,n) if n>1 else q
    def grava(s,novo):   # novo: {accessor: matriz}
        out=[];o=0;todos=[novo.get(i,s.le(i)) for i in range(len(s.j['accessors']))];VV=[]
        for i,a in enumerate(s.j['accessors']):
            q=todos[i].astype(s.TP[a['componentType']]);b=q.tobytes();b+=b'\0'*(-len(b)%4);v=dict(s.j['bufferViews'][a['bufferView']]);v.update(byteOffset=o,byteLength=len(q.tobytes()));v.pop('byteStride',None);VV.append(v);a['bufferView']=i;a.pop('byteOffset',None);a['count']=len(q);out.append(b);o+=len(b)
            if 'min' in a: a['min']=[float(x) for x in q.min(0)];a['max']=[float(x) for x in q.max(0)]
        s.j['bufferViews']=VV;s.j['buffers'][0]['byteLength']=o;json.dump(s.j,open(s.f,'w'),separators=(',',':'));open(os.path.join(os.path.dirname(s.f),s.j['buffers'][0]['uri']),'wb').write(b''.join(out))
    def malha(s,n): return next(m for m in s.j['meshes'] if m['name']==n)['primitives'][0]
    def limpa(s,pr,tira):   # tira triângulo e vértice solto
        A=pr['attributes'];I=s.le(pr['indices']).reshape(-1,3);I=I[~tira];u,inv=np.unique(I,return_inverse=True);return {a:s.le(a)[u] for a in A.values()}|{pr['indices']:inv.ravel().astype(np.uint32)},int(tira.sum())
def tira_letras():
    g=G(P+'ferragem.gltf');novo={};n=0
    for m in('ferro_grafite','ferro_branco','galvanizado'):
        pr=g.malha(m);V=g.le(pr['attributes']['POSITION'])[g.le(pr['indices']).reshape(-1,3)];t=(V[...,1].max(1)>4.436)&(V[...,0].min(1)>-5.045)&(V[...,0].max(1)<-4.5)&(V[...,1].min(1)>4.38)
        q,k=g.limpa(pr,t);novo|=q;n+=k;print(m,'saíram',k)
    if n: g.grava(novo)
    return n
# ---------------------------------------------------------------- a chapa
ZS=-.0265*3.2+4.08;TOPO=ZS+.44;L,A_=7.2,1.5;XF=-5.15+.17;Y0=TOPO+.10
class M:
    def __init__(s): s.P,s.N,s.U,s.C,s.I=[],[],[],[],[];s.n=0
    def poe(s,P_,N,U,C,I): s.P.append(np.asarray(P_,float));s.N.append(np.asarray(N,float));s.U.append(np.asarray(U,float));s.C.append(np.broadcast_to(np.asarray(C,float).reshape(-1,1) if np.ndim(C)==1 else np.full((len(P_),1),C),(len(P_),3)));s.I.append(np.asarray(I)+s.n);s.n+=len(P_)
    def junta(s): return [np.concatenate(q) for q in(s.P,s.N,s.U,s.C,s.I)]
def grade(P_,U,cor,m,vira=False):   # P_ (a,b,3)
    a,b=P_.shape[:2];dA=np.gradient(P_,axis=0);dB=np.gradient(P_,axis=1);N=np.cross(dA,dB);N/=np.linalg.norm(N,axis=-1,keepdims=True)+1e-12;i=np.arange(a*b).reshape(a,b);q=np.stack([i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,:-1],i[1:,1:],i[:-1,1:]],-1).reshape(-1,3)
    if vira: N=-N;q=q[:,::-1]
    m.poe(P_.reshape(-1,3),N.reshape(-1,3),U.reshape(-1,2),np.asarray(cor).reshape(-1) if np.ndim(cor) else cor,q)
def barra(m,a,b,w,h,cor=.8,esc=1.):   # perfil retangular de a até b, com quina quebrada
    a,b=np.array(a,float),np.array(b,float);d=b-a;c=np.linalg.norm(d);d/=c;up=np.array([0,1,0]) if abs(d[1])<.9 else np.array([1,0,0]);r=np.cross(d,up);r/=np.linalg.norm(r);u=np.cross(r,d);e=.0025;S=[(-w/2+e,-h/2),(w/2-e,-h/2),(w/2,-h/2+e),(w/2,h/2-e),(w/2-e,h/2),(-w/2+e,h/2),(-w/2,h/2-e),(-w/2,-h/2+e)];n=max(2,int(c/.25)+1)
    for i in range(8):
        p,q=np.array(S[i]),np.array(S[(i+1)%8]);nn=np.array([q[1]-p[1],-(q[0]-p[0])]);nn/=np.linalg.norm(nn);N=r*nn[0]+u*nn[1];t=np.linspace(0,c,n);V=np.concatenate([a+d*t[:,None]+r*k[0]+u*k[1] for k in(p,q)]);U=np.concatenate([np.stack([t,np.full(n,i*.05+z)],-1) for z in(0,np.linalg.norm(q-p))])/esc
        I=[];[I.extend([(k,k+1,n+k+1),(k,n+k+1,n+k)]) for k in range(n-1)];I=np.array(I);f=np.cross(V[I[0,1]]-V[I[0,0]],V[I[0,2]]-V[I[0,0]]);I=I if f@N>0 else I[:,::-1];m.poe(V,np.tile(N,(2*n,1)),U,cor,I)
    for z,s in((a,-1),(b,1)):
        V=np.array([z+r*p[0]+u*p[1] for p in S]);I=np.array([(0,k,k+1) for k in range(1,7)]);f=np.cross(V[1]-V[0],V[3]-V[0]);I=I if (f@d)*s>0 else I[:,::-1];m.poe(V,np.tile(d*s,(8,1)),np.array(S)/esc,cor,I)
def chapa():
    f=M();fe=M();rg=np.random.default_rng(3);on=lambda x,y,s:.0045*np.sin(x*2.1+s)*np.sin(y*2.6+s*2)+.0018*np.sin(x*7.3+s*3)*np.sin(y*5.1)
    def ponto(u,v,k,fundo=0.): e=np.minimum(np.minimum((u-k*2.4),(k+1)*2.4-u),np.minimum(v,A_-v));pr=1-np.exp(-np.clip(e,0,1)/.10);x=XF-on(u,v,k*1.7)*pr-(.0016 if k==1 else 0)+fundo;return np.stack([x,Y0+A_-v,-(L/2-u)],-1)      # u=0 à esquerda de quem olha da rua, que é o norte
    for k in range(3):
        u,v=np.meshgrid(np.linspace(k*2.4+.0001,(k+1)*2.4-.0001,41),np.linspace(0,A_,27),indexing='ij');cor=1-.20*np.exp(-(A_-v)/.10);grade(ponto(u,v,k),np.stack([u/L,v/A_],-1),cor,f,True);grade(ponto(u,v,k,.0012),np.stack([u,v],-1),.62,fe)
        for (us,vs) in((u[:,0],v[:,0]),(u[:,-1],v[:,-1]),(u[0],v[0]),(u[-1],v[-1])): q=np.stack([ponto(us,vs,k),ponto(us,vs,k,.0012)],1);grade(q,np.stack([np.stack([us+vs,0*us],-1),np.stack([us+vs,0*us+.01],-1)],1),.7,fe)
    z=lambda u:-(L/2-u);xb=XF+.024
    for y in(Y0+.022,Y0+A_/2,Y0+A_-.022): barra(fe,(xb,y,z(.01)),(xb,y,z(L-.01)),.034,.034,.72)
    for u in(.03,1.2,2.4,3.6,4.8,6.0,L-.03):
        barra(fe,(xb+.036,TOPO-.004,z(u)),(xb+.036,Y0+A_-.03,z(u)),.040,.040,.70);barra(fe,(xb+.05,Y0+A_*.78,z(u)),(xb+1.02,TOPO+.012,z(u)),.030,.030,.70)
        for x in(xb+.036,xb+1.02): barra(fe,(x-.06,TOPO+.003,z(u)),(x+.06,TOPO+.003,z(u)),.12,.008,.62)
    # rebites nos mesmos pontos em que a pintura enferrujou
    pts=[(x,y) for x in np.arange(.05,L,.297) for y in(.028,A_-.028)]+[(x+s,y) for x in(2.4,4.8) for s in(-.022,.022) for y in np.arange(.17,A_-.1,.29)]
    for (a,b) in pts:
        c=ponto(np.array(a),np.array(b),min(2,int(a/2.4)));t=np.linspace(0,2*np.pi,11);V=[];N=[];U=[]
        for r,h in((.0066,0.),(.0058,.0020),(.0032,.0036),(.0001,.0041)): V.append(np.stack([np.full(11,c[0]-h),c[1]+r*np.sin(t),c[2]+r*np.cos(t)],-1));n=np.stack([np.full(11,-h/.0041-.05),r/.0066*np.sin(t),r/.0066*np.cos(t)],-1);N.append(n/np.linalg.norm(n,axis=-1,keepdims=True));U.append(np.tile([a/L,b/A_],(11,1))+np.stack([r*np.cos(t)/L,-r*np.sin(t)/A_],-1))
        i=np.arange(44).reshape(4,11);q=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[:-1,:-1],i[1:,1:],i[1:,:-1]],-1).reshape(-1,3);V=np.concatenate(V);N=np.concatenate(N);fn=np.cross(V[q[0,1]]-V[q[0,0]],V[q[0,2]]-V[q[0,0]]);f.poe(V,N,np.concatenate(U),.92,q if fn@N[q[0,0]]>0 else q[:,::-1])
    return f,fe
def grava(f,fe):
    r=json.load(open(P+'ferragem.gltf'));no=r['nodes'][0];b=[];o=0;j=dict(asset=dict(version='2.0',generator='campo/marca/letreiro-palm-lame/gera/monta.py'),scene=0,scenes=[dict(nodes=[0,1])],nodes=[],meshes=[],accessors=[],bufferViews=[],buffers=[dict(uri='letreiro.bin')])
    tx=['T_port_letreiro_cor.jpg','T_port_letreiro_normal.jpg','T_port_letreiro_orm.jpg','T_port_galvanizado_cor.jpg','T_port_galvanizado_normal.jpg','T_port_galvanizado_orm.jpg'];j.update(samplers=[dict(wrapS=10497,wrapT=10497)],images=[dict(uri=t) for t in tx],textures=[dict(source=i,sampler=0) for i in range(6)])
    ma=lambda n,k,**e:dict(name=n,pbrMetallicRoughness=dict(baseColorTexture=dict(index=k),metallicRoughnessTexture=dict(index=k+2)),normalTexture=dict(index=k+1),occlusionTexture=dict(index=k+2),**e);j['materials']=[ma('M_port_letreiro',0),ma('M_port_galvanizado',3)];tri=0
    for i,(n,m) in enumerate((('letreiro',f),('letreiro_ferro',fe))):
        P_,N,U,C,I=m.junta();tri+=len(I);U=U if i==0 else U/.6;C=(np.clip(np.concatenate([C,np.ones((len(C),1))],1),0,1)*65535).astype(np.uint16);ac=[]
        for q,tp,ct,al,mm,no_ in((P_.astype(np.float32),'VEC3',5126,34962,1,0),(N.astype(np.float32),'VEC3',5126,34962,0,0),(U.astype(np.float32),'VEC2',5126,34962,0,0),(C,'VEC4',5123,34962,0,1),(I.astype(np.uint32).ravel(),'SCALAR',5125,34963,0,0)):
            z=q.tobytes();z+=b'\0'*(-len(z)%4);j['bufferViews'].append(dict(buffer=0,byteOffset=o,byteLength=len(q.tobytes()),target=al));a=dict(bufferView=len(j['bufferViews'])-1,componentType=ct,count=len(q),type=tp);mm and a.update(min=q.min(0).tolist(),max=q.max(0).tolist());no_ and a.update(normalized=True);j['accessors'].append(a);ac.append(len(j['accessors'])-1);b.append(z);o+=len(z)
        j['meshes'].append(dict(name=n,primitives=[dict(attributes=dict(POSITION=ac[0],NORMAL=ac[1],TEXCOORD_0=ac[2],COLOR_0=ac[3]),indices=ac[4],material=i)]));j['nodes'].append(dict(name=n,mesh=i,translation=no['translation'],rotation=no['rotation']))
    j['buffers'][0]['byteLength']=o;json.dump(j,open(P+'letreiro.gltf','w'),separators=(',',':'));open(P+'letreiro.bin','wb').write(b''.join(b));[shutil.copy(OUT+t,P+t) for t in tx[:3]];return tri
def bueiro():   # troca só as letras da tampa
    import importlib.util;from fontTools.ttLib import TTFont
    sp=importlib.util.spec_from_file_location('arte',AQ+'/arte.py');ar=importlib.util.module_from_spec(sp);sp.loader.exec_module(ar);from shapely.geometry import Polygon,LinearRing;from shapely.ops import unary_union;from shapely import constrained_delaunay_triangles as cdt
    g=G(FA+'fora_rua.gltf');pr=g.malha('bueiro');A=pr['attributes'];V=g.le(A['POSITION']);T=V[g.le(pr['indices']).reshape(-1,3)];cx,cz=(V[:,0].min()+V[:,0].max())/2,(V[:,2].min()+V[:,2].max())/2
    t=(np.abs(T[...,0]-cx).max(1)<.125)&(np.abs(T[...,2]-cz).max(1)<.032);h=T[t];
    if t.sum()!=204: print('bueiro: já trocado');return
    y=float(h[...,1].mean());C=[];x=0
    for ch in 'PALM LAME':
        c,w=ar.glifo('archivo-black-400-normal.ttf',ch) if ch!=' ' else ([],ar.glifo('archivo-black-400-normal.ttf','n')[1]*.55);C.append([k+[x,0] for k in c]);x+=w
    mn=min(k[:,0].min() for c in C for k in c);mx=max(k[:,0].max() for c in C for k in c);al=max(k[:,1].max() for c in C for k in c);e=.23/(mx-mn);T2=[]
    for c in C:
        if not c: continue
        q=[Polygon(k) for k in c];q=sorted([p if p.is_valid else p.buffer(0) for p in q],key=lambda p:-p.area);pol=q[0]
        for p in q[1:]: pol=pol.difference(p) if pol.contains(p.representative_point()) else pol.union(p)
        T2+=[np.array(z.exterior.coords)[:3] for z in cdt(pol).geoms]
    T2=np.array(T2);X=cx+.001+(T2[...,0]-mn)*e-.115;Z=cz-(T2[...,1]-al/2)*e;Vn=np.stack([X,np.full(X.shape,y),Z],-1);k=np.cross(Vn[:,1]-Vn[:,0],Vn[:,2]-Vn[:,0])[:,1]<0;Vn[k]=Vn[k][:,::-1];Vn=Vn.reshape(-1,3)
    i0=g.le(pr['indices']).reshape(-1,3)[t][0,0];amostra={a:g.le(a)[i0] for a in A.values()};U0=g.le(A['TEXCOORD_0'])[i0];p0=V[i0];novo,_=g.limpa(pr,t);nv=len(novo[A['POSITION']])
    for nome,a in A.items():
        z=Vn if nome=='POSITION' else U0+(Vn[:,[0,2]]-p0[[0,2]]) if nome=='TEXCOORD_0' else np.tile(amostra[a],(len(Vn),1));novo[a]=np.concatenate([novo[a],z.astype(novo[a].dtype)])
    novo[pr['indices']]=np.concatenate([novo[pr['indices']],np.arange(len(Vn),dtype=np.uint32)+nv]);g.grava(novo);print('bueiro: letra nova',len(T2),'altura',round(al*e,4))
if __name__=='__main__':
    if not os.path.exists(P+'letreiro.gltf'): print('letras velhas:',tira_letras())
    f,fe=chapa();n=grava(f,fe);print('letreiro',n,'triângulos')
    q=json.load(open(P+'portaria.json'));fr=json.load(open(P+'ferragem.gltf'));q['triangulos']['ferragem']=sum(fr['accessors'][m['primitives'][0]['indices']]['count']//3 for m in fr['meshes']);q['triangulos']['letreiro']=n;q['nome']=q['nome'].replace('Conjunto Palmeiral','Residencial Palm Lame');json.dump(q,open(P+'portaria.json','w'),ensure_ascii=False,indent=1);bueiro()
