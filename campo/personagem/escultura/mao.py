"""Mão com osso, sobre a base do Blender Studio. python3 mao.py ela|ele [triângulos por mão]  -> ../protagonistas/<nome>_maos.glb
Ossos com os nomes e os eixos da Animação: X ao longo do osso, Y para a palma, Z eixo de dobrar (giro positivo fecha). Finger0..02 polegar, 1..12 indicador, 2 médio, 3 anular, 4 mínimo."""
import numpy as np,sys,os,json,struct
from scipy.sparse import coo_matrix,diags
from scipy.sparse.csgraph import dijkstra,connected_components
from scipy.spatial import cKDTree
A=os.path.dirname(os.path.abspath(__file__));SA=A+'/../protagonistas/'
nor=lambda v:v/(np.linalg.norm(v,axis=-1,keepdims=True)+1e-12)
def sm(a,b,x): t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def normais(V,F):
    n=np.cross(V[F[:,2]]-V[F[:,0]],V[F[:,3]]-V[F[:,1]]) if F.shape[1]==4 else np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);o=np.zeros_like(V)
    for i in range(3):
        for j in range(F.shape[1]): o[:,i]+=np.bincount(F[:,j],n[:,i],len(V))
    return nor(o)
def carrega(sx):
    d=np.load(f'/home/claude/tmp/mao/{sx}.npz');X,F,uv=d['X'],d['F'],d['uv'];E=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,3]],F[:,[3,0]]]);n=len(X);G=coo_matrix((np.linalg.norm(X[E[:,0]]-X[E[:,1]],axis=1),(E[:,0],E[:,1])),shape=(n,n)).tocsr();G=G.maximum(G.T);c,l=connected_components(G,False);k=l==l[X[:,0].argmax()]
    f=k[F].all(1);F=F[f];uv=uv[f];us=np.nonzero(k)[0];nv=np.full(n,-1);nv[us]=np.arange(len(us));return X[us],nv[F],uv,G[us][:,us]
def esqueleto(X,F,G):
    """juntas medidas na malha: anel de pele em volta do dedo dá o centro; o alargar da raiz dá a membrana entre os dedos"""
    a=dijkstra(G,indices=int(X[:,1].argmax()));T=[];livre=np.ones(len(X),bool);D=[]
    while len(T)<5:          # ponta é máximo local de verdade, não a borda do que já foi descartado
        i=int(np.where(livre,a,-1).argmax());dt=dijkstra(G,indices=i)
        if a[dt<2.0].max()>a[i]+1e-6: livre&=dt>.6;continue
        T.append(i);D.append(dt);livre&=dt>8.5
    N=normais(X,F);pl=int(np.argmin([a[i] for i in T]));o=[k for k in np.argsort([X[i,2] for i in T]) if k!=pl]+[pl];T=[T[i] for i in o];D=[D[i] for i in o]          # do mínimo (atrás) ao indicador (na frente), e o polegar
    anel=lambda dt,t:X[np.abs(dt-t)<.14].mean(0);J={}
    for nome,i,dt in zip((4,3,2,1),T,D):
        ts=np.arange(4.4,10,.25);di=np.array([2*np.linalg.norm(X[np.abs(dt-t)<.14]-anel(dt,t),axis=1).mean() for t in ts]);L=ts[np.nonzero(np.diff(di)>.13)[0][0]];J[nome]=dict(tip=X[i],dt=dt,L=L,d=anel(dt,.40*L),p=anel(dt,.72*L),w=anel(dt,L-.35))
    up=nor(X[a<3].mean(0)-J[2]['w']);W0=np.array([J[k]['w'] for k in(1,2,3,4)])
    late=nor(J[4]['w']-J[1]['w']);xh=nor(J[2]['w']-X[np.abs(a-(a[T[1]]-19.5))<.2].mean(0));late=nor(late-xh*(late@xh));palma=nor(np.cross(late,xh))          # Y=Z×X
    KD=cKDTree(X)
    for k in(1,2,3,4):
        q=J[k];dr=nor(q['w']-q['p']);m=q['w']+dr*.30*q['L'];cand=np.nonzero((np.linalg.norm(np.cross(X-m,palma),axis=1)<.35)&((N@palma)<-.4))[0]          # nó do dedo: 1 cm abaixo da pele de cima
        s=X[cand[((X[cand]-m)@palma).argmin()]];q['m']=m+palma*((s-m)@palma+(1.02 if k<4 else .92))
    # punho: o anel mais estreito entre 7 e 11 cm atrás do nó do médio
    c0=J[2]['m'];pr=(X-c0)@xh;best=min(((np.ptp((X[np.abs(pr+t)<.15]-c0)@late),t) for t in np.arange(6.8,10.6,.2)));pu=X[np.abs(pr+best[1])<.15].mean(0)+xh*1.0
    dt=D[4];pol=dict(tip=X[T[4]],dt=dt,ip=anel(dt,3.05),mp=anel(dt,6.0));ax=nor(pol['mp']-pol['ip']);pol['cm']=pu+xh*1.9-late*1.75+palma*.75
    br=X[a<1.5].mean(0);return J,pol,pu,xh,late,palma,br,N,a
if __name__=='__main__':
    NOME=sys.argv[1];ALVO=int(sys.argv[2]) if len(sys.argv)>2 else 14000;ELA=NOME=='ela';X,F,uv,G=carrega('female' if ELA else 'male');J,pol,pu,xh,late,palma,br,N,a=esqueleto(X,F,G)
    # ---------- quadros dos ossos na pose da escultura
    def quadro(x,yref): x=nor(x);y=nor(yref-x*(yref@x));return np.stack([x,y,np.cross(x,y)],1)
    B={};R={};P_={};pai={}
    def osso(n,p,M,pa): R[n]=M;P_[n]=p;pai[n]=pa
    br_=X[np.abs((X-pu)@xh+20)<.8] if ((X-pu)@xh).min()<-20 else X[a<2];xf=nor(pu-br_.mean(0))
    osso('Forearm',pu-xf*(20.3 if ELA else 24.0),quadro(xf,-late),None)          # como no Biped: Z do antebraço é quase -Y da mão
    R['Forearm']=quadro(xf,palma*.23+late*.97)
    osso('Hand',pu,np.stack([xh,palma,np.cross(xh,palma)],1),'Forearm')
    for k in(1,2,3,4):
        q=J[k];pl=palma-.0*late
        for n,p,p2,pa in((f'Finger{k}',q['m'],q['p'],'Hand'),(f'Finger{k}1',q['p'],q['d'],f'Finger{k}'),(f'Finger{k}2',q['d'],q['tip'],f'Finger{k}1')): osso(n,p,quadro(p2-p,pl),pa)
    yt=xh*.45+palma*.89
    for n,p,p2,pa in(('Finger0',pol['cm'],pol['mp'],'Hand'),('Finger01',pol['mp'],pol['ip'],'Finger0'),('Finger02',pol['ip'],pol['tip'],'Finger01')): osso(n,p,quadro(p2-p,yt),pa)
    NM=list(R);idx={n:i for i,n in enumerate(NM)};LEN={n:np.linalg.norm(P_[f]-P_[n]) for n in NM for f in NM if pai[f]==n and f[-1]!='0'};fim={**{f'Finger{k}2':J[k]['tip'] for k in(1,2,3,4)},'Finger02':pol['tip'],'Hand':J[2]['m'],'Forearm':pu}
    # ---------- pesos: cada ponto é do osso mais perto pelo raio dele; depois o calor espalha na pele, mais no lado de fora da junta
    seg=[]
    for n in NM:
        f=fim.get(n);
        if f is None: f=[P_[m] for m in NM if pai[m]==n][0]
        seg.append((idx[n],P_[n],f,{'Forearm':2.6,'Hand':1.5}.get(n,.95)))
    for k in(1,2,3,4): seg.append((idx['Hand'],pu*.75+J[2]['m']*.25,J[k]['m'],1.25))
    seg.append((idx['Hand'],pu,pu+xh*4.5-late*.6,1.5))
    best=np.full(len(X),9e9);own=np.zeros(len(X),int)
    for b,p,f,r in seg:
        v=f-p;t=np.clip(((X-p)@v)/(v@v),0,1);dd=np.linalg.norm(X-p-t[:,None]*v,axis=1)-r;m=dd<best;best[m]=dd[m];own[m]=b
    # membrana: ponto entre dois dedos antes da raiz é da mão
    Wt=np.eye(len(NM))[own];S=(G>0).astype(float);S=diags(1/np.asarray(S.sum(1)).ravel())@S
    grande=np.isin(own,[idx['Forearm'],idx['Hand'],idx['Finger0']]);W=Wt.copy()
    for it in range(120):
        W=.5*W+.5*(S@W)
        if it==22: W1=W.copy()
    gr=sm(0,.22,W[:,[idx['Forearm'],idx['Hand'],idx['Finger0']]].sum(1))[:,None];W=W1*(1-gr)+W*gr
    # giro do punho espalhado no antebraço
    W/=W.sum(1,keepdims=True)
    def pose(giros):
        Rm={};Pm={}
        for n in NM:
            pa=pai[n];L=np.eye(3)
            if n in giros:
                for eixo,g in giros[n]:
                    c_,s_=np.cos(g),np.sin(g);L=L@{'z':np.array([[c_,-s_,0],[s_,c_,0],[0,0,1]]),'y':np.array([[c_,0,s_],[0,1,0],[-s_,0,c_]]),'x':np.array([[1,0,0],[0,c_,-s_],[0,s_,c_]])}[eixo]
            if pa is None: Rm[n]=R[n]@L;Pm[n]=P_[n]
            else: Rm[n]=Rm[pa]@(R[pa].T@R[n])@L;Pm[n]=Pm[pa]+Rm[pa]@(R[pa].T@(P_[n]-P_[pa]))
        o=np.zeros_like(X)
        for n in NM: o+=W[:,[idx[n]]]*((X-P_[n])@(Rm[n]@R[n].T).T+Pm[n])
        return o,Pm
    c=lambda p,q:np.linalg.norm(p-q)
    print(NOME,'mão %.1f cm (punho à ponta do médio), palma %.1f de largura'%(c(pu,J[2]['m'])+c(J[2]['m'],J[2]['p'])+c(J[2]['p'],J[2]['d'])+c(J[2]['d'],J[2]['tip']),np.ptp((X[np.abs((X-J[2]['m'])@xh+1)<.3])@late)))
    for k in(1,2,3,4): q=J[k];print('dedo',k,'membrana %.1f'%q['L'],'falanges %.1f %.1f %.1f'%(c(q['m'],q['p']),c(q['p'],q['d']),c(q['d'],q['tip'])))
    print('polegar %.1f %.1f %.1f'%(c(pol['cm'],pol['mp']),c(pol['mp'],pol['ip']),c(pol['ip'],pol['tip'])))
    # ---------- malha leve e GLB com as duas mãos
    import bpy
    bpy.ops.wm.read_factory_settings(use_empty=True);corta=((X-pu)@xh)>-17;k=corta[F].all(1);F1=F[k];us=np.unique(F1);nv=np.full(len(X),-1);nv[us]=np.arange(len(us))
    me=bpy.data.meshes.new('m');me.vertices.add(len(us));me.vertices.foreach_set('co',X[us].astype('f4').ravel());me.loops.add(len(F1)*4);me.loops.foreach_set('vertex_index',nv[F1].astype('i4').ravel());me.polygons.add(len(F1));me.polygons.foreach_set('loop_start',np.arange(0,len(F1)*4,4,dtype='i4'));me.update();u_=me.uv_layers.new(name='u');u_.data.foreach_set('uv',uv[k].astype('f4').ravel());ob=bpy.data.objects.new('m',me);bpy.context.scene.collection.objects.link(ob)
    ob.modifiers.new('t','TRIANGULATE');d_=ob.modifiers.new('d','DECIMATE');d_.ratio=ALVO/(len(F1)*2);d_.use_collapse_triangulate=True;e=ob.evaluated_get(bpy.context.evaluated_depsgraph_get()).data;n=len(e.vertices);V=np.empty(n*3,'f4');e.vertices.foreach_get('co',V);V=V.reshape(-1,3).astype(float);T_=np.empty(len(e.loops),'i4');e.loops.foreach_get('vertex_index',T_);T_=T_.reshape(-1,3);U_=np.empty(len(e.loops)*2,'f4');e.uv_layers[0].data.foreach_get('uv',U_);U_=U_.reshape(-1,2)
    _,ii=cKDTree(X).query(V,k=4);wv=W[ii].mean(1);nvn=nor(N[ii].mean(1));ch=np.concatenate([T_.reshape(-1,1).astype('f8'),np.round(U_*65536)],1);_,i0,inv=np.unique(ch,axis=0,return_index=True,return_inverse=True);vi=T_.ravel()[i0];V=V[vi];NV=nvn[vi];WV=wv[vi];U_=U_[i0];T_=inv.reshape(-1,3)
    o4=np.argsort(-WV,1)[:,:4];w4=np.take_along_axis(WV,o4,1);w4/=w4.sum(1,keepdims=True)
    # raio de cada falange, para a Animação parar o dedo no contato: polpa (lado da palma) e média em volta
    cap={}
    for n_ in NM[2:]:
        f=[P_[m] for m in NM if pai[m]==n_] or [fim[n_]];v=f[0]-P_[n_];L_=np.linalg.norm(v);q=(X-P_[n_])@R[n_];k=(own==idx[n_])&(q[:,0]>.25*L_)&(q[:,0]<.75*L_);cap[n_]=dict(comprimento=round(L_/100,4),raio=round(float(np.linalg.norm(q[k][:,1:],axis=1).mean())/100,4),polpa=round(float(np.percentile(q[k][:,1],99))/100,4))
    J_=dict(asset=dict(version='2.0'),scene=0,scenes=[dict(nodes=[0])],nodes=[dict(name=NOME+'_maos',children=[],extras=dict(capsulas=cap))],meshes=[],skins=[],materials=[dict(name='mao',doubleSided=False)],accessors=[],bufferViews=[],buffers=[]);BN=b''
    def acc(a_,tipo,alvo,ct=5126):
        global BN
        a_=np.ascontiguousarray(a_,{5126:'<f4',5125:'<u4',5123:'<u2',5121:'u1'}[ct]);q=a_.tobytes();q+=b'\0'*(-len(q)%4);bv=dict(buffer=0,byteOffset=len(BN),byteLength=len(q));
        if alvo: bv['target']=alvo
        J_['bufferViews'].append(bv);BN+=q;c_=dict(bufferView=len(J_['bufferViews'])-1,componentType=ct,count=len(a_),type=tipo)
        if tipo=='VEC3': c_.update(min=a_.min(0).tolist(),max=a_.max(0).tolist())
        J_['accessors'].append(c_);return len(J_['accessors'])-1
    def quat(M):
        w=np.sqrt(max(0,1+M[0,0]+M[1,1]+M[2,2]))/2;x=np.copysign(np.sqrt(max(0,1+M[0,0]-M[1,1]-M[2,2]))/2,M[2,1]-M[1,2]);y=np.copysign(np.sqrt(max(0,1-M[0,0]+M[1,1]-M[2,2]))/2,M[0,2]-M[2,0]);z=np.copysign(np.sqrt(max(0,1-M[0,0]-M[1,1]+M[2,2]))/2,M[1,0]-M[0,1]);q=np.array([x,y,z,w]);return (q/np.linalg.norm(q)).tolist()
    for lado_,s_ in(('L',1),('R',-1)):
        E_=np.array([s_,1,1.]);P2={n:P_[n]*E_ for n in NM};R2={}
        for n_ in NM: M=R[n_]*E_[:,None];R2[n_]=np.stack([M[:,0],M[:,1],np.cross(M[:,0],M[:,1])],1)
        nn={}
        for n_ in NM:
            pa=pai[n_];M=R2[n_] if pa is None else R2[pa].T@R2[n_];p=P2[n_] if pa is None else R2[pa].T@(P2[n_]-P2[pa]);nn[n_]=len(J_['nodes']);J_['nodes'].append(dict(name=f'Bip01 {lado_} {n_}',translation=(p/100).tolist(),rotation=quat(M)))
            (J_['nodes'][nn[pa]] if pa else J_['nodes'][0]).setdefault('children',[]).append(nn[n_])
        ib=[]
        for n_ in NM: M=np.eye(4);M[:3,:3]=R2[n_].T;M[:3,3]=-R2[n_].T@(P2[n_]/100);ib.append(M.T.ravel())
        T2=T_ if s_>0 else T_[:,::-1];w=np.cross(V[T_[:,1]]-V[T_[:,0]],V[T_[:,2]]-V[T_[:,0]])
        if (w*NV[T_].mean(1)).sum()<0: T2=T2[:,::-1]
        at=dict(POSITION=acc(V*E_/100,'VEC3',34962),NORMAL=acc(NV*E_,'VEC3',34962),TEXCOORD_0=acc(U_,'VEC2',34962),JOINTS_0=acc(o4,'VEC4',34962,5123),WEIGHTS_0=acc(w4,'VEC4',34962))
        J_['skins'].append(dict(joints=[nn[n_] for n_ in NM],inverseBindMatrices=acc(np.array(ib),'MAT4',None),skeleton=nn['Forearm']));J_['meshes'].append(dict(name='mao_'+lado_,primitives=[dict(attributes=at,indices=acc(T2.ravel(),'SCALAR',34963,5123 if len(V)<65535 else 5125),material=0)]))
        J_['nodes'].append(dict(name='mao_'+lado_,mesh=len(J_['meshes'])-1,skin=len(J_['skins'])-1));J_['nodes'][0]['children'].append(len(J_['nodes'])-1)
    J_['buffers']=[dict(byteLength=len(BN))];js=json.dumps(J_).encode();js+=b' '*(-len(js)%4);open(SA+NOME+'_maos.glb','wb').write(struct.pack('<III',0x46546C67,2,28+len(js)+len(BN))+struct.pack('<II',len(js),0x4E4F534A)+js+struct.pack('<II',len(BN),0x4E4942)+BN);print(NOME,len(T_),'triângulos por mão',os.path.getsize(SA+NOME+'_maos.glb')>>10,'KB',{k:v for k,v in cap.items() if k in('Finger0','Finger1','Finger12')})
    if 'ver' in sys.argv:
        sys.path.insert(0,'/home/claude/tmp');from regua import foto,lado
        from PIL import ImageDraw
        g=np.radians;fe={}
        for k in(1,2,3,4): fe[f'Finger{k}']=[('z',g(78))];fe[f'Finger{k}1']=[('z',g(92))];fe[f'Finger{k}2']=[('z',g(55))]
        fe.update(Finger0=[('z',g(28)),('y',g(0))],Finger01=[('z',g(35))],Finger02=[('z',g(50))])
        T3=np.concatenate([F[:,[0,1,2]],F[:,[0,2,3]]]);I=[];M=np.stack([-late,xh,-palma],1)          # costas da mão para a câmera
        for gi in({},{k:[(e,v*.45) for e,v in q] for k,q in fe.items()},fe):
            V,Pm=pose(gi)
            for vira in(1,-1):
                Q=(V-pu)@M*np.array([vira,1,vira]);i=foto(Q,T3,0,W=430,H=620,centro=[0,7.5,0],escala=27);dr=ImageDraw.Draw(i)
                if not gi:
                    for n in NM: p=(Pm[n]-pu)@M*np.array([vira,1,vira]);u,v=215+p[0]*27,310-(p[1]-7.5)*27;dr.ellipse([u-4,v-4,u+4,v+4],fill=(255,60,60))
                I.append(i)
        lado(*I).save(f'/home/claude/tmp/mao_{NOME}.png')
