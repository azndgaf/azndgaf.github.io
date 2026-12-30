"""python3 pacote.py pasta id... : corpo com osso, cabelo, manias em pose, folha de corpo inteiro"""
import sys,os,json,numpy as np,pickle,subprocess;sys.path.insert(0,'/home/claude/tmp/rou');sys.path.insert(0,'/home/claude/tmp/ele')
import gente_corpo as gc;os.chdir('/home/claude/tmp/rou');import osso as o,pele as pl,prova_corpo as pc,glb,bpy
from scipy.spatial import cKDTree
A='/home/claude/tmp/ele/';sai=A+sys.argv[1];ids=sys.argv[2:];TOM=json.load(open(A+'tom.json'));os.makedirs(sai+'/fotos',exist_ok=True)
X_,Y_,Z_=o.XX,o.YY,o.ZZ;rot,per=o.rot,o.perna
def base(n,cur,quad=5):      # em pé como gente: peso na direita, quadril e ombro ao contrário, costas da idade
    g={**{f'spine_0{i}':rot(X_,cur/3 if i>2 else -cur*.12)@rot(Z_,-quad/5) for i in range(1,6)},'pelvis':rot(Z_,quad),'neck_01':rot(X_,-cur*.35),'head':rot(X_,-cur*.45)@rot(Z_,0),**per(1,3,1,-quad+4,'l')}
    f=lambda a:(lambda M:(M[o.IX['ball_r']]@np.r_[o.junta(n,'ball_r'),1])[1]-(M[o.IX['ball_l']]@np.r_[o.junta(n,'ball_l'),1])[1])(o.monta(n,{**g,**per(a,2*a,a*.85,quad-3,'r')}))
    from scipy.optimize import brentq
    a=brentq(f,2,35) if f(2)*f(35)<0 else 8;return {**g,**per(a,2*a,a*.85,quad-3,'r')}
b=lambda n,s,d,c:o.braco(n,s,d,0,c)
from scipy.optimize import minimize
def toca(n,G,s,alvo,polo,ponta=.86,pc_=.10):
    """leva a ponta da mão até o alvo; polo = para onde o cotovelo olha. alvo: função das matrizes -> ponto"""
    sg=1 if s=='l' else -1;H,Hf=o.junta(n,f'hand_{s}'),o.junta(n,f'hand_{s}',True);pt=H+(Hf-H)*ponta;po=np.array(polo,float)*[sg,1,1];po/=np.linalg.norm(po)
    M0=o.monta(n,G);T=alvo(M0)
    def arma(v): return {**G,**o.braco(n,s,v[:3]/np.linalg.norm(v[:3]),0,v[3:]/np.linalg.norm(v[3:]))}
    def f(v):
        if min(np.linalg.norm(v[:3]),np.linalg.norm(v[3:]))<.05: return 1e3
        M=o.monta(n,arma(v));p=(M[o.IX[f'hand_{s}']]@np.r_[pt,1])[:3];e=(M[o.IX[f'lowerarm_{s}']]@np.r_[o.junta(n,f'lowerarm_{s}'),1])[:3];a=(M[o.IX[f'upperarm_{s}']]@np.r_[o.junta(n,f'upperarm_{s}'),1])[:3];return ((p-T)**2).sum()-pc_*30*((e-a)@po)/30*3+5*((np.linalg.norm(v[:3])-1)**2+(np.linalg.norm(v[3:])-1)**2)
    b_=min((minimize(f,x0,method='Nelder-Mead',options=dict(maxiter=1500,xatol=1e-3,fatol=1e-3)) for x0 in(np.r_[.3,-.7,.5,-.3,.3,.8],np.r_[.6,-.3,.5,-.5,.8,.1])),key=lambda r:r.fun);G2=arma(b_.x);M=o.monta(n,G2);print('   mão',s,'a %.1f cm do alvo'%np.linalg.norm((M[o.IX[f'hand_{s}']]@np.r_[pt,1])[:3]-T));return G2
def manias(i,n,cur,X,W):
    B=base(n,cur);sol={**b(n,'l',(.16,-1,-.02),(.08,-1,.20)),**b(n,'r',(.16,-1,-.02),(.08,-1,.20))};B={**B,**sol};R={'em pé':B};J=lambda q:o.junta(n,q);cab=lambda p:(lambda M:(M[o.IX['head']]@np.r_[p,1])[:3]);tro=lambda p,q='spine_02':(lambda M:(M[o.IX[q]]@np.r_[p,1])[:3]);ci=J('spine_03')[1]
    def frente(y): m=(np.abs(X[:,1]-y)<1)&(np.abs(X[:,0])<6)&(W[:,[o.IX[f'{q}_{s}'] for q in('upperarm','lowerarm','hand') for s in 'lr']].sum(1)<.3);return X[m,2].max()
    olha=lambda G,x,y=0,nc=0:{**G,'head':G['head']@rot(Y_,y)@rot(X_,x),'neck_01':G['neck_01']@rot(X_,nc)}
    if i=='nelson':
        R['lápis na orelha']=toca(n,olha(B,6,0),'r',cab((-8.6,.8,-7.)),(1,-.2,.2))
        G=olha(B,16,0,8);R['gira a fruta']=toca(n,toca(n,G,'l',tro((5.,ci+2,frente(ci)+19)),(1,-.8,-.4),.6),'r',tro((-5.,ci+2,frente(ci)+19)),(1,-.8,-.4),.6)
        G=olha(B,4,-22);R['limpa a mão no avental']=toca(n,toca(n,G,'l',tro((3.,ci-9,frente(ci-9)+2.5)),(1,-.5,-.3)),'r',tro((-4.,ci-6,frente(ci-6)+2.5)),(1,-.5,-.3))
    if i=='gilson': G=olha(B,16,0,10);R['escreve no livro']=toca(n,toca(n,G,'l',tro((9.,ci-2,frente(ci)+22)),(1,-.8,-.3)),'r',tro((-5.,ci-1,frente(ci)+20)),(1,-.8,-.3))
    if i=='marluce': R['mão no quadril, aponta com o queixo']=toca(n,olha(B,-8,-24),'l',tro((max(X[(np.abs(X[:,1]-J('pelvis')[1]-6)<1.5)&(W[:,[o.IX[f'{q}_l'] for q in('upperarm','lowerarm','hand')]].sum(1)<.3),0])+2.2,J('pelvis')[1]+6,-5.),'pelvis'),(1,.0,-.75),.62)
    if i=='edmar': G=olha(B,12,18);R['confere os bolsos']=toca(n,toca(n,G,'l',tro((12.,J('thigh_l')[1]-1,frente(J('pelvis')[1])-1),'pelvis'),(1,-.3,-.5)),'r',tro((-10.,J('thigh_r')[1]+2,X[(np.abs(X[:,1]-J('thigh_r')[1])<2)&(np.abs(X[:,0])<14),2].min()-1.5),'pelvis'),(1,.1,-.9))
    if i=='odete': R['mão na testa para enxergar longe']=toca(n,olha(B,-4,14),'r',cab((-3.2,3.3,5.4)),(1,-.1,.4),.8)
    if i=='vando': R['apostila no balcão']=toca(n,toca(n,olha(B,12,0,8),'l',tro((7.,ci,frente(ci)+24)),(1,-.8,-.3)),'r',cab((-4.6,-12.6,.6)),(.7,-1,.45),.60)
    if i=='jeferson':
        G={**olha(B,14,0,6),**b(n,'l',(.20,-.92,.32),(-.50,.02,.85))};R['puxa a manga comprida']=toca(n,G,'r',lambda M:(M[o.IX['lowerarm_l']]@np.r_[J('hand_l')*.93+J('lowerarm_l')*.07+[0,1.5,1.5],1])[:3],(1,-.7,-.2),.8)
    out={}
    for k,G in R.items(): M=o.monta(n,G);y=min((M[o.IX[f'ball_{s}']]@np.r_[o.junta(n,f'ball_{s}'),1])[1] for s in 'lr');out[k]=o.monta(n,G,(0,o.junta(n,'ball_l')[1]-y,0))
    return out
pc.BARRIGA=True
C=[];chao0=None
for i in ids:
    n,X,F,W,cur=gc.usa(i);cor=(np.array(TOM[i][1])/255.)**2.2;pl.TOM[n]=cor;o.usa=lambda _,r=(X,F,W):r
    N=pl.normais(X,F);m=pl.mascaras(n,X,N,W);CV=np.stack([np.clip(m['junta']+m['dedo']*.6,0,1),np.clip(m['sol'],0,1),np.clip(m['claro'],0,1),np.clip(m['pelo'],0,1)],1);bpy.ops.wm.read_factory_settings(use_empty=True);u=np.unique(F);r=np.full(len(X),-1);r[u]=np.arange(len(u));a=bpy.data.meshes.new('c');a.from_pydata(X[u].tolist(),[],r[F].tolist());ob=bpy.data.objects.new('c',a);bpy.context.scene.collection.objects.link(ob);mo=ob.modifiers.new('d','DECIMATE');mo.ratio=.16;e=ob.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh();e.calc_loop_triangles();V=np.array([v.co for v in e.vertices]);T=np.array([t.vertices for t in e.loop_triangles]);k=cKDTree(X).query(V)[1];print(i,len(T),'tri %.1f MB'%glb.grava(f'{sai}/{i}_corpo.glb',n,[dict(nome=f'{i}_corpo',V=V,F=T,W=W[k],C=CV[k],cor=cor)]))
    po=manias(i,n,cur,X,W);json.dump(dict(como='matriz 4x4 por osso, em cm: leva o ponto do repouso à pose. x=esquerda da pessoa, y alto, z frente, origem no meio dos olhos. Sem dedos.',poses={k:{q:np.round(M[o.IX[q]],5).tolist() for q in o.NO} for k,M in po.items()}),open(f'{sai}/{i}_poses.json','w'),ensure_ascii=False)
    f=dict(np.load(f'{A}fios_{i}.npz'));i=='nelson' and f.update(dict(np.load(A+'fios_nelson_rosto.npz')))
    gi={'em pé':28} 
    for k,M in po.items():
        c=pc.cena(n,[(k,M,gi.get(k,30))],elev=3,dist=5.0,mm=62)[0];c['nome']=(f'{i} ' if len(ids)>1 else '')+k;y0=min(q['V'][:,1].min() for q in c['m']);c['alvo']=(0,y0+86,-8);c['chao']=y0;H=M[o.IX['head']];c['fio']=[]
        for g in [q[:-2] for q in f if q.endswith('_P')]:
            P=f[g+'_P'].astype(float);st=max(1,P.shape[1]//14);P=P[:,::st];Q=np.einsum('ij,nkj->nki',H[:3,:3],P)+H[:3,3];co=f[g+'_cor'];lu=co.mean(1);q=lu>np.median(lu)*2
            for mk in(q,~q):
                if mk.sum()>5: c['fio'].append(dict(P=Q[mk],r=f[g+'_r0'][mk]*1.15,cor=tuple(co[mk].mean(0))))
        C.append(c)
pickle.dump(C,open(A+'c.pkl','wb'))
