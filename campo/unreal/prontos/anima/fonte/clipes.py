"""Põe as poses para respirar, junta o andar e a corridinha, confere e grava anima-<quem>.glb. clipes.py ele|ela"""
from andar import *; import pickle,struct
DUR=10.; HZ=30
def tecla(t,ks):      # (tempo, valor) com chegada macia, em laço
    ks=sorted(ks); ks=ks+[(ks[0][0]+DUR,ks[0][1])]; t=t if t>=ks[0][0] else t+DUR
    for (a,x),(b,y) in zip(ks,ks[1:]):
        if a<=t<=b: u=(t-a)/(b-a) if b>a else 1; u=u*u*(3-2*u); return x+(y-x)*u
    return ks[0][1]
OLHA=dict(bolsos=[(0,0),(2.6,0),(3.2,-26),(6.0,-27),(6.8,4),(9.4,0)],cos=[(0,0),(3.4,2),(4.1,30),(6.6,28),(7.4,0)],bracos_cruzados=[(0,0),(4.2,-2),(4.9,18),(7.2,17),(8.1,0)],celular=[(0,0),(5.6,0),(6.1,10),(7.4,11),(8.0,0)],jaqueta=[(0,0),(5.6,0),(6.2,-22),(8.4,-20),(9.2,0)],parede=[(0,0),(2.4,-2),(3.2,-34),(6.4,-36),(7.4,0)],bolso=[(0,0),(3.0,1),(3.7,-28),(6.2,-27),(7.0,0)])
def sopro(t): f=(t*3/DUR)%1; return np.sin(np.pi*f/.42)**2*0+ (.5-.5*np.cos(np.pi*f/.42) if f<.42 else .5+.5*np.cos(np.pi*(f-.42)/.58))
def parado(C,q,n):
    d=pickle.load(open(f'p_{q}_{n}.pkl','rb')); p=d['p']; se=sen; N=int(DUR*HZ); A=[]; peso=1 if p['peso']=='l' else -1; enc='encosta' in p; am=.25 if enc else 1.; fe=(1. if q=='ele' else 1.15)
    for i in range(N):
        t=i/HZ; f=t/DUR; b=sopro(t); ol=tecla(t,OLHA[n]); lev=tecla(t,[(0,0),(5.6,0),(6.1,-15),(7.4,-15),(8.0,0)]) if n=='celular' else 0
        dt=dict(quadril=(am*fe*.9*se(f+.1),am*.35*se(2*f+.3),am*fe*(.8*se(f+.55)+.25*se(3*f))),peito=(am*(.7*se(f+.35))+.10*ol*(0 if enc else 1),-1.1*b+.3*se(2*f+.6)*am,am*.6*se(f+.05)),cabeca=(ol+.8*se(2*f+.2),lev+.5*b+.7*se(2*f+.7),-.06*ol+.6*se(f+.4)),desl=(peso*-.004*(1-np.cos(2*np.pi*f))*am*fe,.0025*se(2*f+.2)*am),ombro_r=(1.1*b,.3*b),ombro_l=(1.1*b,.3*b))
        tr=0
        if n=='jaqueta': tr=tecla(t,[(0,0),(2.2,0),(2.75,1),(3.15,.15),(3.6,1),(4.3,0)]); dt['ombro_r']=(dt['ombro_r'][0]+2.5*tr,dt['ombro_r'][1]-2*tr); dt['ombro_l']=(dt['ombro_l'][0]+(2.5*tr if q=='ele' else 0),dt['ombro_l'][1])
        Gs,O,_=tronco(C,p,dt=dt)
        for s in d['ordem']:
            b_=dict(d['pres'][s])
            if tr and p['mao_'+s]=='gola': b_['H']=b_['H']+np.array([(1 if s=='l' else -1)*.006,-.024,.012])*tr
            if p['mao_'+s]=='fone':      # o polegar rola a tela
                k=0
                for t0 in(.8,1.9,2.7,4.2,8.6): u=(t-t0)/.55; k+=np.sin(np.pi*u)**2*(1 if u<1 else 0) if 0<u<1 else 0
                de=dict(b_['dedos']); m=ESP if s=='l' else np.eye(3); e=m@(C.B.T@C.M.ax['thumb'][0])*(1 if s=='r' else -1); ax=de['thumb_02']@e; R1=eixo(ax,-.16*k); 
                for o in('thumb_02','thumb_03'): de[o]=R1@de[o]
                b_['dedos']=de
            solta(C,Gs,O,s,b_)
        A.append((Gs,C.fk(Gs,O[0])))
    return A,HZ,d
def quat(R): q=Ro.from_matrix(R).as_quat(); return q
def glb(C,arq,clipes,partes):
    n=len(C.nomes); buf=b''; views=[];acc=[]
    def poe(a,ct,ty,mm=False,alvo=None):
        nonlocal buf; a=np.ascontiguousarray(a); buf+=b'\0'*(-len(buf)%4); v=dict(buffer=0,byteOffset=len(buf),byteLength=a.nbytes); 
        if alvo: v['target']=alvo
        buf+=a.tobytes(); views.append(v); x=dict(bufferView=len(views)-1,componentType=ct,count=len(a),type=ty)
        if mm: x['min']=np.atleast_1d(a.min(0)).tolist(); x['max']=np.atleast_1d(a.max(0)).tolist()
        acc.append(x); return len(acc)-1
    fil=[[i+1 for i in range(n) if C.pai[i]==k] for k in range(n)]; nodes=[dict(name='root',children=[1])]+[dict(name=C.nomes[i],translation=(C.J[i]-(C.J[C.pai[i]] if C.pai[i]>=0 else 0)).tolist(),**({'children':fil[i]} if fil[i] else {})) for i in range(n)]
    ibm=np.repeat(np.eye(4,dtype=np.float32)[None],n+1,0); ibm[1:,3,:3]=-C.J; ib=poe(ibm.reshape(n+1,16),5126,'MAT4'); pr=[];mt=[]
    for nome,F,V,W,cor in partes:
        T=np.concatenate([F[:,[0,1,2]],F[:,[0,2,3]]]); T=T[(T[:,0]!=T[:,1])&(T[:,1]!=T[:,2])&(T[:,0]!=T[:,2])]; nn=np.zeros_like(V); fn=np.cross(V[T[:,1]]-V[T[:,0]],V[T[:,2]]-V[T[:,0]]); [np.add.at(nn,T[:,a],fn) for a in range(3)]
        nn/=np.linalg.norm(nn,axis=1)[:,None]+1e-12; j=np.argsort(-W,1)[:,:4]; w=np.take_along_axis(W,j,1); w/=w.sum(1)[:,None]; mt.append(dict(name=nome,pbrMetallicRoughness=dict(baseColorFactor=[*cor,1],metallicFactor=0,roughnessFactor=.8),doubleSided=True))
        pr.append(dict(attributes=dict(POSITION=poe(V.astype(np.float32),5126,'VEC3',True,34962),NORMAL=poe(nn.astype(np.float32),5126,'VEC3',alvo=34962),JOINTS_0=poe((j+1).astype(np.uint16),5123,'VEC4',alvo=34962),WEIGHTS_0=poe(w.astype(np.float32),5126,'VEC4',alvo=34962)),indices=poe(T.astype(np.uint32).ravel(),5125,'SCALAR',alvo=34963),material=len(mt)-1))
    nodes.append(dict(name='figura_de_prova',mesh=0,skin=0)); anims=[]
    for nome,(Q,hz,L) in clipes.items():
        N=len(Q); Q=Q+[Q[0]]; t=poe((np.arange(N+1)/hz).astype(np.float32),5126,'SCALAR',True); t2=poe(np.array([0,N/hz],np.float32),5126,'SCALAR',True); ch=[];sa=[]
        def canal(no,cam,val):
            c=np.abs(val-val[0]).max()<1e-6; sa.append(dict(input=t2 if c else t,output=poe((val[[0,-1]] if c else val).astype(np.float32),5126,'VEC4' if cam=='rotation' else 'VEC3'),interpolation='LINEAR')); ch.append(dict(sampler=len(sa)-1,target=dict(node=no,path=cam)))
        canal(0,'translation',np.array([[0,0,L*i/N] for i in range(N+1)])); canal(1,'translation',np.array([q[1][0] for q in Q]))
        for i in range(n):
            q=np.array([quat((x[0][C.pai[i]].T if C.pai[i]>=0 else np.eye(3))@x[0][i]) for x in Q]); 
            for k in range(1,len(q)):
                if q[k]@q[k-1]<0: q[k]*=-1
            canal(i+1,'rotation',q)
        anims.append(dict(name=nome,channels=ch,samplers=sa))
    g=dict(asset=dict(version='2.0',generator='Anima, Cr1me Hed1ondo'),scene=0,scenes=[dict(nodes=[0,n+1])],nodes=nodes,meshes=[dict(name='figura_de_prova',primitives=pr)],materials=mt,skins=[dict(joints=list(range(n+1)),skeleton=0,inverseBindMatrices=ib)],animations=anims,accessors=acc,bufferViews=views,buffers=[dict(byteLength=len(buf)+(-len(buf)%4))]); j=json.dumps(g,separators=(',',':')).encode(); j+=b' '*(-len(j)%4); buf+=b'\0'*(-len(buf)%4); open(arq,'wb').write(struct.pack('<III',0x46546C67,2,28+len(j)+len(buf))+struct.pack('<II',len(j),0x4E4F534A)+j+struct.pack('<II',len(buf),0x004E4942)+buf); return len(j)+len(buf)
def mede(C,A,hz):
    ix=C.ix; r={}; P=np.array([a[1] for a in A]); r['pe_mexe_mm']=round(max(np.ptp(P[:,ix[f'{o}_{s}']],0).max() for o in('foot','ball') for s in 'lr')*1000,2); ang=np.array([[giro(A[i][0][k].T@A[(i+1)%len(A)][0][k]) for k in range(len(C.nomes))] for i in range(len(A))])*hz; r['mais_rapido_graus_s']=(round(ang.max()),C.nomes[ang.max(0).argmax()]); r['emenda_graus']=round(ang[-1].max()/hz,2)
    L0=np.array([np.linalg.norm(C.J[i]-C.J[C.pai[i]]) for i in range(1,len(C.nomes))]); L=np.array([np.linalg.norm(P[:,i]-P[:,C.pai[i]],axis=1) for i in range(1,len(C.nomes))]); r['osso_estica_%']=round(float(np.abs(L/L0[:,None]-1).max()*100),4); return r
if __name__=='__main__':
    from roupa import *
    for q in sys.argv[1].split(','):
        C=Corpo(q); R=Roupa(C); cl={}; guarda={}
        for n in POSES[q]:
            A,hz,d=parado(C,q,n); cl['parado_'+n]=(A,hz,0.); guarda[n]=A; m=mede(C,A,hz); a=np.array([giro(RX(0)) for _ in[0]]); g=A[0][0][0]; m['quadril_graus']=round(float(np.degrees(np.arcsin(abs((g@[1,0,0])[1])))),1); print(q,n,m,flush=True)
        for n in('andar','corridinha'):
            P=Passo(C,JEITO[q,n]).pronto(); cl[n]=([P.quadro(i)[:2] for i in range(P.N)],FPS,P.L); print(q,n,confere(P),flush=True)
        partes=[('pele',R.fpele,C.V,C.W,(.44,.25,.165))]+[(n,f,P_,W,dict(calca=(.03,.042,.07),blusa=(.17,.165,.155),sapato=(.55,.53,.5),cabelo=(.018,.012,.009),olho=(.62,.6,.57),iris=(.025,.015,.01))[n]) for n,f,P_,W in R.partes]
        print(q,'glb',round(glb(C,f'anima-{q}.glb',cl,partes)/1e6,1),'MB'); pickle.dump(cl,open(f'cl_{q}.pkl','wb'))
