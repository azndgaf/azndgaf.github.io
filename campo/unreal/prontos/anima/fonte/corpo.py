"""Corpo de prova dos dois, nas medidas da tabela de campo/gente/CORPO.md. MakeHuman (CC0), ossos com o nome dos do MetaHuman."""
import numpy as np,json,sys; import mao as H
from scipy.spatial import ConvexHull
MED=dict(ele=dict(alt=1.81,braco=.59,mao=.19,biceps=.34,ante=.285,punho=.175,peito=1.02,cintura=.81,quadril=.97),ela=dict(alt=1.68,braco=.53,mao=.175,biceps=.27,ante=.23,punho=.155,peito=.88,cintura=.69,quadril=.96))
B=[('pelvis',None,['root','pelvis.L','pelvis.R'],'root'),('spine_01','pelvis',['spine05'],0),('spine_02','spine_01',['spine04'],0),('spine_03','spine_02',['spine03'],0),('spine_04','spine_03',['spine02','breast.L','breast.R'],'spine02'),('spine_05','spine_04',['spine01'],0),('neck_01','spine_05',['neck01','neck02'],'neck01'),('neck_02','neck_01',['neck03'],0),('head','neck_02',['head'],0)]
for s,L in(('l','L'),('r','R')):
    B+=[(f'clavicle_{s}','spine_05',[f'clavicle.{L}',f'shoulder01.{L}'],f'clavicle.{L}'),(f'upperarm_{s}',f'clavicle_{s}',[f'upperarm01.{L}'],0),(f'upperarm_twist_01_{s}',f'upperarm_{s}',[f'upperarm02.{L}'],0),(f'lowerarm_{s}',f'upperarm_{s}',[f'lowerarm01.{L}'],0),(f'lowerarm_twist_01_{s}',f'lowerarm_{s}',[f'lowerarm02.{L}'],0),(f'hand_{s}',f'lowerarm_{s}',[f'wrist.{L}'],0)]
    B+=[(f'thumb_0{k}_{s}',f'hand_{s}' if k==1 else f'thumb_0{k-1}_{s}',[f'finger1-{k}.{L}'],0) for k in(1,2,3)]
    for i,d in enumerate(('index','middle','ring','pinky')): B+=[(f'{d}_metacarpal_{s}',f'hand_{s}',[f'metacarpal{i+1}.{L}'],0)]+[(f'{d}_0{k}_{s}',f'{d}_metacarpal_{s}' if k==1 else f'{d}_0{k-1}_{s}',[f'finger{i+2}-{k}.{L}'],0) for k in(1,2,3)]
    B+=[(f'thigh_{s}','pelvis',[f'upperleg01.{L}',f'upperleg02.{L}'],f'upperleg01.{L}'),(f'calf_{s}',f'thigh_{s}',[f'lowerleg01.{L}',f'lowerleg02.{L}'],f'lowerleg01.{L}'),(f'foot_{s}',f'calf_{s}',[f'foot.{L}'],0),(f'ball_{s}',f'foot_{s}',[f'toe{i}-{k}.{L}' for i in range(1,6) for k in(1,2,3)],f'toe3-1.{L}')]
NOMES=[b[0] for b in B]
def volta(P): return ConvexHull(P).area      # 2D: perímetro
def faz(q):
    V0,F,T,FT,G=H.base(); s=dict(ele='male',ela='female')[q]; R=json.load(open(H.D+'rigs/standard/rig.default.json')); R=R.get('bones',R); W=json.load(open(H.D+'rigs/standard/weights.default.json'))['weights']
    def al(f,w): V=np.zeros_like(V0); H.alvo(V,f,w); return V
    b0=V0+al(f'macrodetails/universal-{s}-young-averagemuscle-averageweight',.6)+al(f'macrodetails/universal-{s}-young-maxmuscle-averageweight',.4)+(al('macrodetails/caucasian-male-young',1) if q=='ele' else al('macrodetails/asian-female-young',.4)+al('macrodetails/caucasian-female-young',.6))
    par=[('arms/measure-upperarm-length',),('arms/measure-lowerarm-length',),('arms/measure-upperarm-circ',),('arms/l-lowerarm-scale-horiz','arms/r-lowerarm-scale-horiz','arms/l-lowerarm-scale-depth','arms/r-lowerarm-scale-depth'),('hands/measure-wrist-circ',),('torso/measure-bust-circ',),('torso/measure-waist-circ',),('torso/measure-hips-circ',)]; import os
    ex=lambda f:os.path.exists(H.D+'targets/'+f+'.target.gz'); D=[]
    for p in par:
        p=[f if ex(f+'-incr') else f.replace('torso/','hip/') for f in p]; D.append((sum(al(f+'-incr',1) for f in p),sum(al(f+'-decr',1) for f in p)))
    corpo=sorted(G['body']); pt=lambda V,n:V[sorted(G[n])].mean(0)
    def osso(V,e): return pt(V,e['cube_name']) if e.get('strategy')=='CUBE' else (V[e['vertex_index']] if 'vertex_index' in e else V[e['vertex_indices']].mean(0))
    w_={n:np.array([a for a,x in W[n] if x>.5],int) for n in('upperarm01.R','upperarm02.R','lowerarm01.R','lowerarm02.R','wrist.R')}; brv=np.concatenate(list(w_.values())); noarm=np.array(sorted(set(corpo)-set(brv)-{a for k in W if k.endswith('.L') or k.endswith('.R') for a,x in W[k] if x>.4 and any(z in k for z in('arm','wrist','finger','metac','shoulder'))}))
    def monta(x):
        V=b0+sum(np.maximum(a,0)*i-np.minimum(a,0)*d for a,(i,d) in zip(x,D)); c=V[corpo]; e=MED[q]['alt']/(c[:,1].max()-c[:,1].min()); return V*e
    def mede(V):
        J=lambda n:osso(V,R[n]['head']); a,b,c=J('upperarm01.R'),J('lowerarm01.R'),J('wrist.R')
        def fat(o,d,P,t): u=(P-o)@d; s_=abs(u-t)<.012; Q=P[s_]; e1=np.cross(d,[0,0,1.]); e1/=np.linalg.norm(e1); e2=np.cross(d,e1); return volta(np.c_[Q@e1,Q@e2])
        u=(b-a)/np.linalg.norm(b-a); l=(c-b)/np.linalg.norm(c-b); P=V[brv]; La,Lb=np.linalg.norm(b-a),np.linalg.norm(c-b); X=V[noarm]; y0=V[corpo][:,1].min(); A=MED[q]['alt']; h=lambda f0,f1,op:op([volta(X[abs(X[:,1]-y0-f*A)<.016][:,[0,2]]) for f in np.linspace(f0,f1,7)])
        return np.array([La,Lb,fat(a,u,P,La*.55),fat(b,l,P,Lb*.22),fat(b,l,P,Lb*.96),h(.70,.75,max),h(.59,.65,min),h(.47,.53,max)])
    m=MED[q]; alvo=np.array([m['braco']*.547,m['braco']*.453,m['biceps'],m['ante'],m['punho'],m['peito'],m['cintura'],m['quadril']]); x=np.zeros(8)
    for _ in range(12):
        r=mede(monta(x)); J=np.stack([(mede(monta(x+np.eye(8)[i]*.05))-r)/.05 for i in range(8)],1); x=np.clip(x+np.linalg.lstsq(np.r_[J/.01,np.eye(8)*.05],np.r_[(alvo-r)/.01,-x*.05],rcond=None)[0]*.8,-1.6,1.6)
    V=monta(x); print(q,'alvos',x.round(2)); print('  quer',(alvo*100).round(1)); print('  tem ',(mede(V)*100).round(1))
    Jt=np.array([osso(V,R[(b[3] or b[2][0])]['head']) for b in B]); w=np.zeros((len(V),len(B))); usado={n for b in B for n in b[2]}
    for i,b in enumerate(B):
        for n in b[2]:
            for v,p in W.get(n,[]): w[v,i]+=p
    hd=NOMES.index('head')
    for n in W:
        if n not in usado:
            for v,p in W[n]: w[v,hd]+=p
    y0=V[corpo][:,1].min(); V[:,1]-=y0; Jt[:,1]-=y0
    # mão no tamanho da tabela, em volta do punho
    for s in 'lr':
        i=[k for k,n in enumerate(NOMES) if n.endswith('_'+s) and any(z in n for z in('hand','thumb','index','middle','ring','pinky'))]; h=w[:,i].sum(1); c=Jt[NOMES.index('hand_'+s)]; f=Jt[NOMES.index('middle_01_'+s)]-c; f/=np.linalg.norm(f); L=((V-c)@f)[h>.9].max(); e=m['mao']/L; V=V+(V-c)*((e-1)*h)[:,None]; Jt[i]=c+(Jt[i]-c)*e
    ol=np.array([[*V[sorted(G[f'helper-{a}-eye'])].mean(0),np.ptp(V[sorted(G[f'helper-{a}-eye'])][:,1])/2] for a in 'lr']); K=np.array(corpo); mp=-np.ones(len(V),int); mp[K]=np.arange(len(K)); f=np.array([(mp[x+[x[2]]] if len(x)==3 else mp[x]) for x in F]); w=w[K]; w/=w.sum(1)[:,None]; V=V[K]
    fio=V[:,1].max(); print('  altura',round(fio,3),'virilha~',round(Jt[NOMES.index('thigh_r')][1],3),'ossos',len(B),'verts',len(V)); np.savez(f'corpo_{q}.npz',V=V,F=f,J=Jt,W=w,olhos=ol,nomes=NOMES,pai=[-1 if b[1] is None else NOMES.index(b[1]) for b in B])
if __name__=='__main__': faz('ele'); faz('ela')
