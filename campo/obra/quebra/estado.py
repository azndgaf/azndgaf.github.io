# Monta um estado do poste no Blender: caso 'inteiro' | 'rachado' | 'livre' | 'carro', no instante t (None = parado no fim)
import sys,os; AQ=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[AQ,AQ+'/../perto']
import pickle,numpy as np,bpy,math; from mathutils import Matrix,Quaternion,Vector as V; from scipy.spatial import cKDTree
import base; from base import mat,obj,G,MATS; import ferros; S='/tmp/q/'
SEGUE={'tronco':('tronco','g_tronco'),'ponta':('ponta','g_ponta','g_cruzeta_alta','g_cruzeta_chaves','g_armacao','g_caixa','g_ganchos','g_suporte'),'trafo':('g_trafo',),'luminaria':('g_luminaria',)}
def quad(Q,t):
    q=Q['q']; dt=q[1][0]; k=len(q)-2 if t is None else min(len(q)-2,max(0,int(t/dt))); u=1 if t is None else min(1,max(0,t/dt-k)); o={}
    for n in Q['nomes']: a,b=q[k][1][n],q[k+1][1][n]; o[n]=Matrix.Translation(V(a[:3]).lerp(V(b[:3]),u))@Quaternion(a[3:]).slerp(Quaternion(b[3:]),u).to_matrix().to_4x4()
    return o,(q[k][2]*(1-u)+q[k+1][2]*u if q[k][2] is not None else None)
def tubos(C,p,nome):   # todas as cordas num só objeto por material, cortadas onde romperam, com fio de cobre na ponta
    morto=set(); A,B,K,vv=C['A'],C['B'],C['K'],C['viva_t']
    for a,b in zip(A[~vv],B[~vv]):
        if b==a+1: morto.add(int(a))
    por={}; R=np.random.default_rng(8); pontas=[]
    for f in C['info']:
        i=f['i']; seg=[i]
        for k in range(i,i+f['n']):
            if k==i+f['n']-1 or k in morto:
                if len(seg)>1: por.setdefault((f['mat'],f['lados']),[]).append((p[seg],f['r'])); 
                if k in morto and len(seg)>1: pontas.append((p[seg[-1]],p[seg[-1]]-p[seg[-2]],f)); pontas.append((p[k+1],p[k+1]-p[min(k+2,i+f['n']-1)],f)) if k+2<=i+f['n']-1 else None
                seg=[k+1]
            else: seg.append(k+1)
    def malha(L,n,m,nome):
        vs=[];fs=[];b=0
        for q,r in L:
            q=np.asarray(q,float); q=q[np.r_[True,np.linalg.norm(np.diff(q,axis=0),axis=1)>1e-5]]
            if len(q)<2: continue
            qq=np.vstack([2*q[0]-q[1],q,2*q[-1]-q[-2]]); a,B_,c,d=qq[:-3],qq[1:-2],qq[2:-1],qq[3:]; W=[]
            for t in(0,.34,.67): W.append(.5*((2*B_)+(c-a)*t+(2*a-5*B_+4*c-d)*t*t+(3*B_-a-3*c+d)*t**3))
            q=np.vstack([np.stack(W,1).reshape(-1,3),q[-1:]]); dd=np.diff(q,axis=0); dd/=np.linalg.norm(dd,axis=1)[:,None]+1e-12; fica=[0]; ref=dd[0]   # ponto só onde a corda dobra
            for k_ in range(1,len(q)-1):
                if dd[k_]@ref<.9945 or np.linalg.norm(q[k_]-q[fica[-1]])>.6: fica.append(k_); ref=dd[k_]
            q=q[fica+[len(q)-1]]
            if len(q)<2: continue
            t=np.gradient(q,axis=0); t/=np.linalg.norm(t,axis=1)[:,None]+1e-12; u=np.cross(t[0],[.3,.5,.81]); u/=np.linalg.norm(u); U=[]
            for tt in t: u=u-tt*(u@tt); u/=np.linalg.norm(u)+1e-12; U.append(u)
            U=np.array(U); w=np.cross(t,U); an=2*np.pi*np.arange(n)/n; v=q[:,None]+(U[:,None]*np.cos(an)[None,:,None]+w[:,None]*np.sin(an)[None,:,None])*r; vs.append(v.reshape(-1,3)); N=len(q); i=np.arange(N-1)[:,None]*n; k=np.arange(n)[None]; f=np.stack([i+k,i+(k+1)%n,i+n+(k+1)%n,i+n+k],-1).reshape(-1,4)+b; fs+=f.tolist(); fs+=[tuple(range(b,b+n))[::-1],tuple(range(b+(N-1)*n,b+N*n))]; b+=N*n
        return obj(nome,np.concatenate(vs),fs,bpy.data.materials[m]) if vs else None
    O=[malha(L,n,m,f'{nome}_{m}_{n}') for (m,n),L in por.items()]; F=[]
    for c,d,f in pontas:
        d=d/(np.linalg.norm(d)+1e-9)
        for k in range(7): e=R.normal(0,1,3); q0=c-d*.004; q1=c+d*R.uniform(.02,.05)+e*.006; q2=q1+d*.02+e*.012; F.append((np.array([q0,(q0+q1)/2+e*.001,q1,q2]).clip([-99,-99,.002],99),.0009))
    if F: O.append(malha(F,4,'cobre_velho',nome+'_cobre'))
    return [o for o in O if o]
def monta(caso,t=None,abre=True):
    if abre: bpy.ops.wm.open_mainfile(filepath=S+'pecas.blend')
    G.clear(); MATS.clear(); MATS.update({m.name:m for m in bpy.data.materials}); ob=bpy.data.objects; D=pickle.load(open(S+'poste.pkl','rb')); nc={c['nome'] for c in D['cordas']}; FE=bpy.data.materials['ferrugem']; car=None
    if caso=='inteiro': po=None
    else: Q=pickle.load(open(S+f'queda_{caso}.pkl','rb')); po,car=quad(Q,t)
    if po:
        for b,ns in SEGUE.items():
            for n in ns:
                if n in ob: ob[n].matrix_world=po[b]
        for n in Q['nomes'][4:]: ob[n].matrix_world=po[n]
        C=pickle.load(open(S+f'cordas_{caso}.pkl','rb')); tt=[s[0] for s in C['sai']]; k=len(tt)-1 if t is None else int(np.argmin(abs(np.array(tt)-t))); p=C['sai'][k][1]; P0=C['P0']; C['viva_t']=C['viva'].copy()
        if t is not None:   # só os cortes que já aconteceram
            for a in np.where(~C['viva'])[0]:
                if C['B'][a]==C['A'][a]+1 and np.linalg.norm(p[C['A'][a]]-p[C['B'][a]])<1.3*np.linalg.norm(P0[C['A'][a]]-P0[C['B'][a]])+.002: C['viva_t'][a]=True
        for n in list(nc):
            if n in ob: bpy.data.objects.remove(ob[n])
        fios=tubos(C,p,'fios')
        # miudeza: acompanha o ponto de corda mais perto
        T=cKDTree(P0); mi=[o for o in ob if o.type=='MESH' and o.name.startswith(('miudeza__','pipa__'))]
        def base_(X,i): 
            f=next(f for f in C['info'] if f['i']<=i<f['i']+f['n']); a,b=max(f['i'],i-1),min(f['i']+f['n']-1,i+1); t=V(X[b]-X[a]).normalized(); z=V((0,0,1)); y=z.cross(t); y=y.normalized() if y.length>.05 else V((0,1,0)); return Matrix((t,y,t.cross(y))).transposed()
        for o in mi:
            v=np.zeros(len(o.data.vertices)*3); o.data.vertices.foreach_get('co',v); v=v.reshape(-1,3); c=v.mean(0); g=c; folga=0
            for c0,ax,l in D['torp']:
                w=c-np.array(c0); s=w@np.array(ax)
                if -.12<s<l+.05 and np.linalg.norm(w-np.array(ax)*s)<.085: g=np.array(c0)+np.array(ax)*l*.4; folga=.07
            if o.name.startswith('pipa__') and np.linalg.norm(c-np.array(P0[T.query(c)[1]]))>.0: pass
            i=int(T.query(g)[1]); M=base_(p,i)@base_(P0,i).transposed(); n=(np.array(M)@(v-P0[i]).T).T+p[i]; zm=n[:,2].min(); n[:,2]+=max(0,.002-zm); o.data.vertices.foreach_set('co',n.ravel()); o.data.update()
        # ferros
        G.clear(); d0=(po['tronco'].to_3x3()@V((0,0,1))); d0=V((d0.x,d0.y,0)); d0=d0.normalized() if d0.length>.05 else V((-1,0,0))
        if caso=='rachado':
            M=po['tronco']; a1,a2=D['alt']['toco'],D['alt']['tronco_a']
            for k in range(8):
                c=math.cos(ferros.af[k]); z1=a1[k]-.05; z2=a2[k]+.05; P=[ferros.ponto(k,z1-.02),ferros.ponto(k,z1+.045)]; b=.055*max(0,-c-.15)**.6 if c<-.15 else 0; e=V((math.cos(ferros.af[k]),math.sin(ferros.af[k]),0)); q=[M@ferros.ponto(k,z2-.045),M@ferros.ponto(k,z2+.02)]
                if b>0 and z2-z1>.14: P+=[P[-1].lerp(q[0],u)+e*b*math.sin(pi_*u)+V((0,.012*math.sin(k*2.1+u*5),0)) for u in(.2,.4,.55,.72,.88)]
                ferros.verg(ferros.curva(P+q,8),FE,.0048,k,False)
            for i,z in enumerate((.475,.535,.60,.665,.73)): u=(z-.45)/.3; ferros.estribo(z,FE,.0 if i in(0,4) else .55+.2*i,i,lambda p,u=u:p.lerp(M@p,max(0,min(1,u))))
        elif t is None or t>Q['TI']+.02:
            ferros.tocos(D['alt']['toco'],1,V((1.5,-.3,-.25)) if caso=='carro' else d0,FE,11,(.03,.085) if caso=='carro' else (.16,.44)); ferros.estribo(.475,FE,.8,2); a=list(ferros.G); L=po['tronco'].to_3x3().inverted(); G.clear(); cima=L@V((0,0,1)); ferros.tocos(D['alt']['tronco_a'],-1,cima*.55,FE,23,(.12,.38)); b=list(G)
            tb=next((x[0] for x in Q['ev'] if x[1]=='segunda quebra'),9e9); fa=[(b,'tronco')]
            if t is None or t>tb: G.clear(); ferros.tocos(D['alt']['tronco_b'],1,cima*.5,FE,37,(.08,.26)); fa.append((list(G),'tronco')); G.clear(); ferros.tocos(D['alt']['ponta'],-1,(po['ponta'].to_3x3().inverted()@V((0,0,1)))*.5,FE,41,(.08,.26)); fa.append((list(G),'ponta'))
            for os_,b in fa:
                for o in os_: o.matrix_world=po[b]
    return D,po,car
pi_=math.pi
def poe_carro(x,formas,poste=None):
    from carro import CAR; antes=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=CAR); novos=[o for o in bpy.data.objects if o not in antes]; M=Matrix(((0,0,1,x),(1,0,0,0),(0,1,0,0),(0,0,0,1)))@Matrix.Rotation(-math.pi/2,4,'X')
    # o importador já pôs Z para cima: frente do GLB (+Z) virou -Y
    M=Matrix.Translation((x,0,0))@Matrix.Rotation(math.pi/2,4,'Z')
    for o in novos:
        if o.parent is None: o.matrix_world=M@o.matrix_world
    bpy.context.view_layer.update()
    for o in novos:
        if o.type!='MESH': continue
        k=o.data.shape_keys
        if not k: continue
        n=len(o.data.vertices); b=np.zeros(n*3); k.key_blocks[0].data.foreach_get('co',b); t=b.copy()
        for f,w in formas.items():
            if f in k.key_blocks: q=np.zeros(n*3); k.key_blocks[f].data.foreach_get('co',q); t+=w*(q-b)
        W=np.array(o.matrix_world); v=t.reshape(-1,3)@W[:3,:3].T+W[:3,3]
        for a,b_,r0,r1 in(poste or []):   # o poste por cima amassa mais um pouco: nada fica dentro dele
            a,b_=np.array(a),np.array(b_); d=b_-a; L=d@d; u=((v-a)@d)/L; ok=(u>0)&(u<1); e=v-a-np.outer(u,d); R_=r0+(r1-r0)*u; l=np.hypot(e[:,0]*0+np.linalg.norm(e[:,:2]-0,axis=1),0); lat=e-np.outer(e@np.array([0,0,1.]),[0,0,1]); la=np.linalg.norm(lat,axis=1); fundo=a[2]+u*d[2]-np.sqrt(np.maximum(R_**2-np.minimum(la,R_)**2,0))-.006; perto=np.clip(1-(la-R_*.8)/.42,0,1)**2; lim=np.where(la<R_,fundo,a[2]+u*d[2]-R_*0+(la-R_)*.9); m=ok&(v[:,2]>lim)&(v[:,2]>.55); v[m,2]=v[m,2]+(lim[m]-v[m,2])*np.where(la[m]<R_[m],1,perto[m])
        if o.name.startswith(('roda_f','roda_t')): v[:,2]-=v[:,2].min()   # a forma levanta a roda; na rua ela fica no chão
        iv=np.linalg.inv(W); q=v@iv[:3,:3].T+iv[:3,3]; o.shape_key_clear(); o.data.vertices.foreach_set('co',q.ravel()); o.data.update()
    return novos
