"""A mão de prova: malha MakeHuman (CC0) com os mesmos 20 ossos da mão do MetaHuman. mao.py -> mao_ele.npz, mao_ela.npz"""
import numpy as np,json,gzip,sys
D='/home/claude/mh/mpfb2/src/mpfb/data/'
OS=['hand','thumb_01','thumb_02','thumb_03']+[f'{d}_{k}' for d in('index','middle','ring','pinky') for k in('metacarpal','01','02','03')]+['lowerarm']
MH={'hand':'wrist.R','lowerarm':'lowerarm02.R'}
for k in(1,2,3): MH[f'thumb_0{k}']=f'finger1-{k}.R'
for i,d in enumerate(('index','middle','ring','pinky')):
    MH[d+'_metacarpal']=f'metacarpal{i+1}.R'
    for k in(1,2,3): MH[f'{d}_0{k}']=f'finger{i+2}-{k}.R'
PAI=[-1,0,1,2]+sum([[0,4+4*i,5+4*i,6+4*i] for i in range(4)],[])+[-1]
def base():
    V=[];F=[];FT=[];T=[];g='';G={}
    for l in open(D+'3dobjs/base.obj'):
        p=l.split()
        if not p: continue
        if p[0]=='v': V.append([float(x) for x in p[1:4]])
        elif p[0]=='vt': T.append([float(x) for x in p[1:3]])
        elif p[0]=='g': g=p[1]
        elif p[0]=='f':
            q=[x.split('/') for x in p[1:]]; G.setdefault(g,set()).update(int(x[0])-1 for x in q)
            if g=='body': F.append([int(x[0])-1 for x in q]); FT.append([int(x[1])-1 for x in q])
    return np.array(V),F,np.array(T),FT,G
def alvo(V,f,w):
    for l in gzip.open(D+'targets/'+f+'.target.gz','rt'):
        p=l.split()
        if len(p)==4 and p[0]!='#': V[int(p[0])]+=w*np.array([float(x) for x in p[1:]])
def faz(q,comp):
    V,F,T,FT,G=base(); s=dict(ele='male',ela='female')[q]
    alvo(V,f'macrodetails/universal-{s}-young-averagemuscle-averageweight',1)
    if q=='ele': alvo(V,'macrodetails/caucasian-male-young',1); alvo(V,'hands/r-hand-fingers-diameter-incr',.12)
    else: alvo(V,'macrodetails/asian-female-young',.4); alvo(V,'macrodetails/caucasian-female-young',.6); alvo(V,'hands/r-hand-fingers-length-incr',.15)
    V*=.1; R=json.load(open(D+'rigs/standard/rig.default.json')); R=R.get('bones',R); W=json.load(open(D+'rigs/standard/weights.default.json'))['weights']
    c=lambda e:V[sorted(G[e['cube_name']])].mean(0) if e.get('strategy')=='CUBE' else (V[e['vertex_index']] if 'vertex_index' in e else V[e['vertex_indices']].mean(0))
    J=np.array([c(R[MH[o]]['head']) for o in OS]); X=np.array([c(R[MH[o]]['tail']) for o in OS])
    w=np.zeros((len(V),len(OS)))
    for i,o in enumerate(OS):
        for a in ([MH[o]] if o!='lowerarm' else ['lowerarm01.R','lowerarm02.R']):
            for v,x in W[a]: w[v,i]+=x
    tot=w.sum(1); K=np.nonzero(tot>.5)[0]; w/=np.maximum(tot,1e-9)[:,None]; m=-np.ones(len(V),int); m[K]=np.arange(len(K))
    ok=[i for i,f in enumerate(F) if all(m[v]>=0 for v in f)]; f=np.array([[m[v] for v in (F[i]+[F[i][2]])[:4]] if len(F[i])==3 else m[F[i]] for i in ok]); ft=np.array([FT[i] for i in ok])
    V=V[K]; w=w[K]
    # eixos da mão: f = punho ao nó do médio; p = sai da palma; t = para o polegar. zero = punho
    f_=J[OS.index('middle_01')]-J[0]; f_/=np.linalg.norm(f_); t=J[OS.index('index_01')]-J[OS.index('pinky_01')]; t-=f_*(t@f_); t/=np.linalg.norm(t); p=np.cross(t,f_)   # mão direita
    B=np.stack([f_,p,t]); V=(V-J[0])@B.T; X=(X-J[0])@B.T; J=(J-J[0])@B.T; z=w[:,1:4].sum(1)>.8
    if V[z][:,1].mean()<0: print('palma invertida'); 
    tip=V[w[:,OS.index('middle_03')]>.5][:,0].max(); e=comp/tip; V*=e;J*=e;X*=e
    print(q,'comprimento natural',round(tip*1000,1),'-> ',comp*1000,'verts',len(V),'faces',len(f)); 
    for o,a,b in zip(OS,J,X): print(f'  {o:18s}',np.round(a*1000,1),round(np.linalg.norm(b-a)*1000,1))
    np.savez(f'mao_{q}.npz',V=V,F=f,FT=ft,UV=T,J=J,X=X,W=w,pai=PAI,nomes=OS,B=B)
if __name__=='__main__': faz('ele',.190); faz('ela',.174)
