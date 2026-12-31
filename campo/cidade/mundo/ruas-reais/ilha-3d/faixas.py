# Sinalizacao horizontal como a rua pede: o asfalto de guia a guia vira faixas; amarelo separa sentidos, branco separa faixas do mesmo sentido;
# cruzamento limpo; faixa de pedestre e retencao onde ha semaforo; PARE onde a rua cede. Medidas do manual brasileiro de sinalizacao horizontal.
import numpy as np,pickle,json,math,collections,gzip,base64,time
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter1d as g1
T0=time.time(); b=json.load(open('base.json')); p,x0,y1=b['p'],b['x0'],b['y1']; AR=pickle.load(open('malha.pkl','rb'))['ar']; DM=pickle.load(open('mao.pkl','rb'))['D']; d1=np.load('d1.npy').astype(np.float32); H,W=d1.shape
from scipy.ndimage import map_coordinates
ad=lambda x,y:map_coordinates(d1,[(y1-np.asarray(y))/p-.5,(np.asarray(x)-x0)/p-.5],order=1,mode='nearest')
LG=dict(LOCAL=4.2,COLETORA=5.4,DIVISA=8.,CONTORNO=8.,ARTERIAL=8.2,MARGINAL=10.5,VTR=10.5,RODOVIA=10.5,SERRA=5.); CL=dict(LOCAL=0,COLETORA=1,DIVISA=2,CONTORNO=2,ARTERIAL=2,MARGINAL=3,VTR=3,RODOVIA=3,SERRA=1)
ED=[i for i,(c,t,l) in enumerate(AR) if t==0 and c in CL]; ST=4.; P=[];U=[];I=[];ini={}; n0=0
for k,i in enumerate(ED):
    l=AR[i][2]; d=np.r_[0,np.cumsum(np.hypot(*np.diff(l,axis=0).T))]; m=max(2,int(round(d[-1]/ST))+1); t=np.linspace(0,d[-1],m); q=np.c_[np.interp(t,d,l[:,0]),np.interp(t,d,l[:,1])]; q2=np.c_[g1(q[:,0],1.2,mode='nearest'),g1(q[:,1],1.2,mode='nearest')] if m>5 else q; q2[0],q2[-1]=q[0],q[-1]; u=np.gradient(q2,axis=0); u/=np.hypot(*u.T)[:,None]+1e-9; P.append(q2);U.append(u);I.append(np.full(m,k)); ini[k]=(n0,n0+m); n0+=m
P=np.concatenate(P);U=np.concatenate(U);I=np.concatenate(I); N=np.c_[-U[:,1],U[:,0]]; w=np.array([LG[AR[i][0]] for i in ED]); c=np.array([CL[AR[i][0]] for i in ED]); D=np.array([DM[i] for i in ED]); print('pontos',len(P))
pr=cKDTree(P).query_pairs(30.,output_type='ndarray'); pr=pr[I[pr[:,0]]!=I[pr[:,1]]]; pr=np.r_[pr,pr[:,::-1]]; a,j=pr[:,0],pr[:,1]; r=P[j]-P[a]; lo=(r*U[a]).sum(1); la=(r*N[a]).sum(1); co=(U[a]*U[j]).sum(1); sn=np.abs(U[a][:,0]*U[j][:,1]-U[a][:,1]*U[j][:,0]); wa,wj=w[I[a]],w[I[j]]; print('pares',len(pr),round(time.time()-T0))
par=(sn<.28)&(np.abs(lo)<2.3)&(np.abs(la)>1.2)
# quem invade o corte da rua: cruzamento
inv=(sn>=.28)&(np.abs(lo)<wj/np.maximum(sn,.5)+1.2)&(np.abs(la)<wa+wj*.6); n=len(P); hi=np.zeros(n);lw=np.zeros(n); ia,ij,il=a[inv],j[inv],la[inv]; np.maximum.at(hi,ia,il); np.minimum.at(lw,ia,il); cinv=np.full(n,-1); np.maximum.at(cinv,ia,c[I[ij]]); own=c[I]
quem=collections.defaultdict(set)
for x,y in zip(ia,ij): quem[x].add(I[y])
corta=(cinv>=0)&~((own>=2)&(cinv==0)&~((hi>4)&(lw<-4)))      # travessinha de um lado so nao apaga a avenida
# corte da rua: junta as pistas que se encostam
viz=collections.defaultdict(dict)
for x,y,l_,cs in zip(a[par],j[par],la[par],co[par]):
    k=I[y]; 
    if k not in viz[x] or abs(l_)<abs(viz[x][k][0]): viz[x][k]=(l_,1 if cs>0 else -1)
sig=[None]*n; mem=[None]*n
for i in range(n):
    k=I[i]; M=[(0.,k,1)]; v=viz.get(i)
    if v:
        L=sorted((l_,kk,s) for kk,(l_,s) in v.items()); 
        for sd in(1,-1):
            bd=w[k]
            for l_,kk,s in sorted([q for q in L if q[0]*sd>0],key=lambda q:abs(q[0])):
                if abs(l_)-w[kk]>bd+.5: break
                M.append((l_,kk,s)); bd=max(bd,abs(l_)+w[kk])
    M.sort(); mem[i]=M; sig[i]=tuple(sorted(q[1] for q in M))
# corte com cruzamento em qualquer uma das pistas juntas: tudo limpo. usa a vizinha mais proxima
print('cortes',round(time.time()-T0))
lider=lambda s:max(s,key=lambda k:(c[k],w[k],-k))
SR=[];SN=[]; st=collections.Counter(); km=0
KP=cKDTree(P); XN=np.array([AR[i][2][e] for i in ED for e in(0,-1)]); KX=cKDTree(XN); DX=np.array([(AR[i][2][1]-AR[i][2][0]) if e==0 else (AR[i][2][-2]-AR[i][2][-1]) for i in ED for e in(0,1)],float); DX/=np.hypot(*DX.T)[:,None]+1e-9
def saidas(X,u,meus):
    s=set()
    for q in KX.query_ball_point(X,15):
        k=q//2
        if k in meus: continue
        if not(D[k]==0 or (D[k]==1)==(q%2==0)): continue
        f=math.degrees(math.atan2(u[0]*DX[q][1]-u[1]*DX[q][0],u@DX[q])); s.add('F' if abs(f)<38 else 'E' if 38<=f<150 else 'D' if -150<f<=-38 else 'V')
    return s
def faz(ii,s):
    global km
    m=len(ii)
    if m<4: st['curto']+=1; return
    k=I[ii[0]]; Ms=[mem[i] for i in ii]; ids_=[q[1] for q in Ms[0]]
    off=np.array([[next(q[0] for q in M if q[1]==z) for z in ids_] for M in Ms]); sg=[next(q[2] for q in Ms[m//2] if q[1]==z) for z in ids_]; ord_=np.argsort(off.mean(0)); off=off[:,ord_]; ids_=[ids_[z] for z in ord_]; sg=[sg[z] for z in ord_]
    bo=[off[:,0]-w[ids_[0]]]; dr=[]
    for q in range(len(ids_)):
        d_=D[ids_[q]]*sg[q]; sup=off[:,q]+w[ids_[q]] if q==len(ids_)-1 else (off[:,q]+w[ids_[q]]+off[:,q+1]-w[ids_[q+1]])/2
        if d_==0: bo+= [ (bo[-1]+sup)/2, sup ]; dr+=[1,-1]        # mao dupla: vai pela direita
        else: bo.append(sup); dr.append(d_)
    B=[bo[0]];R=[]
    for q,d_ in enumerate(dr):
        if R and R[-1]==d_: B[-1]=bo[q+1]
        else: R.append(d_); B.append(bo[q+1])
    if len(R)>2 or R==[-1,1]:       # corredor no meio ou lado trocado: um sentido de cada lado e uma amarela so
        tot=B[-1]-B[0]; ida=sum((B[q+1]-B[q]) for q in range(len(R)) if R[q]==1)/np.maximum(tot,.1); ida=np.clip(np.median(ida),.3,.7); B=[B[0],B[0]+tot*ida,B[-1]]; R=[1,-1]; st['arrumada']+=1
    B=[g1(v,2.5,mode='nearest') for v in B]; pos=P[ii]; no=N[ii]; cm=max(c[z] for z in ids_); s_=np.r_[0,np.cumsum(np.hypot(*np.diff(pos,axis=0).T))]; Lr=s_[-1]; km+=Lr/1000
    ends=[]
    for e in(0,1):       # o que tem em cada ponta
        i=ii[0] if e==0 else ii[-1]; nx_=i-1 if e==0 else i+1; a0,a1=ini[k]; oc=-1
        if a0<=nx_<a1 and corta2[nx_]: oc=max((c[z] for z in quem2[nx_]),default=-1)
        elif corta2[i]: oc=max((c[z] for z in quem2[i]),default=-1)
        elif not a0<=nx_<a1:
            v=[z//2 for z in KX.query_ball_point(P[i],2.6) if z//2 not in s]; ang=[z for z in v if abs(U[ini[z][0]]@N[i])>.3 or abs(U[ini[z][1]-1]@N[i])>.3]
            if ang: oc=max(c[z] for z in ang)
        ut=(-1 if e==0 else 1)*U[i]; X=P[i]+ut*8; tp='livre'; sd=set()
        if oc>=0:
            sd=saidas(X,ut,s)
            if cm>=1 and oc>=1: tp='sinal'
            elif cm==0 and oc>=1: tp='pare'
            elif cm==0 and oc==0: tp='pare' if ('F' not in sd) or abs(U[i][0])<.6 else 'livre'
        ends.append((tp,sd))
    rec=[0.,0.]
    if Lr<16: ends=[('livre',set()),('livre',set())]
    elif Lr<36: ends=[('livre',set()) if q[0]=='sinal' else q for q in ends]
    pt=lambda s,o:( (lambda q,nn,oo:(q[0]+nn[0]*oo,q[1]+nn[1]*oo,math.atan2(-nn[0],nn[1])))((np.interp(s,s_,pos[:,0]),np.interp(s,s_,pos[:,1])),(lambda v:v/np.hypot(*v))(np.array([np.interp(s,s_,no[:,0]),np.interp(s,s_,no[:,1])])),o) )
    at=lambda v,s:float(np.interp(s,s_,v))
    for e in(0,1):
        tp,sd=ends[e]; sg_=1 if e==1 else -1; S0=(lambda q:Lr-q) if e==1 else (lambda q:q)
        if tp=='sinal':
            s=S0(2.4); l_,h_=at(B[0],s)+.35,at(B[-1],s)-.35; x,y,an=pt(s,(l_+h_)/2); SN.append((10,x,y,an,h_-l_,3.6)); st['faixa de pedestre']+=1; rec[e]=5.9
        elif tp=='pare': rec[e]=1.4
        if tp!='livre':
            s=S0(rec[e]); 
            for q,d_ in enumerate(R):
                if d_==sg_:
                    l_,h_=at(B[q],s)+.25,at(B[q+1],s)-.25; x,y,an=pt(s,(l_+h_)/2); SN.append((11,x,y,an,h_-l_,.4)); st['retencao']+=1
                    if tp=='pare' and h_-l_>2.6 and Lr>24: x,y,an=pt(S0(rec[e]+4.2),(l_+h_)/2+(0 if len(R)==1 else 0)); SN.append((17,x,y,an+(0 if e==1 else math.pi),min(h_-l_,3.2),2.4)); st['PARE']+=1
    a_,z_=rec[0]+.3,Lr-rec[1]-.3
    if ends[0][0]=='livre': a_=0
    if ends[1][0]=='livre': z_=Lr
    def risca(v,kind,s0,s1):
        if s1-s0<2.5: return
        t=np.linspace(s0,s1,max(2,int((s1-s0)/6)+1)); q=np.c_[np.interp(t,s_,pos[:,0]),np.interp(t,s_,pos[:,1])]; nn=np.c_[np.interp(t,s_,no[:,0]),np.interp(t,s_,no[:,1])]; nn/=np.hypot(*nn.T)[:,None]; SR.append((kind,q+nn*np.interp(t,s_,v)[:,None])); st['linha']+=1
    for q in range(1,len(R)):          # sentidos opostos: amarelo
        if cm>=2: risca(B[q],3,a_,z_)
        elif cm==1:
            f0=min(22,Lr*.35) if ends[0][0]!='livre' else 0; f1=min(22,Lr*.35) if ends[1][0]!='livre' else 0
            if f0: risca(B[q],5,a_,f0)
            risca(B[q],4,max(a_,f0),min(z_,Lr-f1)); 
            if f1: risca(B[q],5,Lr-f1,z_)
        else:
            if ends[0][0]=='pare': risca(B[q],5,a_,min(13,Lr*.4))
            if ends[1][0]=='pare': risca(B[q],5,max(Lr-13,Lr*.6),z_)
    for q,d_ in enumerate(R):
        la_=B[q+1]-B[q]; lm=np.percentile(la_,20); est=0 if cm==3 else 2.1*0; nf=max(1,int((lm-.4)/(3.4 if cm==3 else 3.05))); nf=min(nf,5)
        if cm==0: nf=1
        if cm==1 and len(R)==2: nf=1
        for f in range(1,nf): risca(B[q]+la_*f/nf,1 if cm==3 else 0,a_,z_)
        e=1 if d_==1 else 0; tp,sd=ends[e]; S0=(lambda q:Lr-q) if e==1 else (lambda q:q); an0=0 if d_==1 else math.pi
        cen=lambda f,s:at(B[q],s)+(at(B[q+1],s)-at(B[q],s))*(f+.5)/nf
        dirs=lambda:[('F' if 'F' in sd or not sd-{'V'} else 'D' if 'D' in sd else 'E')]*nf
        if tp=='sinal' and Lr>rec[e]+20 and nf>=1 and (cm>=2 or len(R)==1):
            dd=dirs(); dt=0 if d_==1 else nf-1; es=nf-1 if d_==1 else 0      # faixa da direita e da esquerda de quem vai
            if 'F' in sd:
                if 'D' in sd: dd[dt]='FD'
                if 'E' in sd and len(R)==1: dd[es]='FE' if nf>1 or 'D' not in sd else 'F'
            else:
                if 'D' in sd and 'E' in sd and nf>1:
                    for f in range(nf): dd[f]='D' if abs(f-dt)<nf/2 else 'E'
            for s in ([rec[e]+9]+([rec[e]+42] if Lr>90 and cm>=2 else [])):
                for f in range(nf): x,y,an=pt(S0(s),cen(f,S0(s))); SN.append(({'F':12,'FD':13,'FE':14,'D':15,'E':16}[dd[f]],x,y,an+an0,3.,5.)); st['seta']+=1
        elif len(R)==1 and Lr>30:            # mao unica: uma seta depois da esquina e outra no meio das longas
            for s in ([Lr*.5] if Lr<130 else [22,Lr*.55]):
                s=Lr-s if d_==1 and Lr>=130 and False else s
                for f in range(nf): x,y,an=pt(s,cen(f,s)); SN.append((12,x,y,an+an0,3.,5.)); st['seta']+=1
    if cm==3:
        for v,o in((B[0],.35),(B[-1],-.35)): risca(v+o,2,a_,z_)
# cruzamento vale para todas as pistas juntas
corta2=corta.copy(); quem2=collections.defaultdict(set)
for x,s_ in quem.items(): quem2[x]|=s_
KT=[None]
for i in range(n):
    if len(mem[i])>1 and not corta[i]:
        pass
xx=np.flatnonzero(corta); Kc=cKDTree(P[xx]); jc=I[xx]
for i in range(n):
    if len(mem[i])>1:
        S_=set(sig[i])
        for q in Kc.query_ball_point(P[i],30):
            if jc[q] in S_ and abs((P[xx[q]]-P[i])@U[i])<2.3: corta2[i]=True; quem2[i]|=quem[xx[q]]-S_
for k in range(len(ED)):
    a0,a1=ini[k]; r_=[]
    for i in range(a0,a1):
        ok=not corta2[i] and lider(sig[i])==k
        if ok and r_ and sig[r_[-1]]!=sig[i]: faz(r_,set(sig[r_[0]])); r_=[]
        if ok: r_.append(i)
        elif r_: faz(r_,set(sig[r_[0]])); r_=[]
    if r_: faz(r_,set(sig[r_[0]]))
print('trechos pintados km',round(km),dict(st),round(time.time()-T0))
# regua: nada fora do asfalto, linha nenhuma cruza outra
from shapely.geometry import LineString; from shapely.strtree import STRtree
LS=[LineString(l) for _,l in SR]; q=np.concatenate([l for _,l in SR]); v=ad(q[:,0],q[:,1]); print('ponto de linha fora do asfalto %.2f%%'%(100*(v>.3).mean())); t=STRtree(LS); pq=t.query(LS,predicate='crosses'); print('linhas que se cruzam',len(pq[0])//2,'de',len(LS)); cz={int(z) for z in pq.ravel()}
ruim={int(z) for z in np.flatnonzero([ (ad(l[:,0],l[:,1])>.6).any() for _,l in SR])}; tira=ruim|{max(x,y) for x,y in zip(*pq)}; SR=[s for i,s in enumerate(SR) if i not in tira]; print('linhas tiradas',len(tira))
sn_=np.array([(q[1],q[2]) for q in SN]); ok=ad(sn_[:,0],sn_[:,1])<-1.2; SN=[q for q,o in zip(SN,ok) if o]; print('desenhos fora tirados',int((~ok).sum()),'ficam',len(SN))
zb=[i for i,q in enumerate(SN) if q[0]==10]; Kz=cKDTree(np.array([(SN[i][1],SN[i][2]) for i in zb])); fo=set()
for x,y in sorted(Kz.query_pairs(13)):       # duas faixas de pedestre coladas: fica a maior
    if x in fo or y in fo or abs(math.sin(SN[zb[x]][3]-SN[zb[y]][3]))>.5: continue
    fo.add(x if SN[zb[x]][4]<SN[zb[y]][4] else y)
fo={zb[i] for i in fo}; SN=[q for i,q in enumerate(SN) if i not in fo]; print('faixas de pedestre coladas tiradas',len(fo))
# viadutos: faixas na chapa
DK=json.load(open('decks.json')); pickle.dump((SR,SN),open('faixas.pkl','wb'))
o=bytearray()
def vi(v):
    v=int(v)
    while v>127: o.append(v&127|128); v>>=7
    o.append(v)
zz=lambda v:vi(v*2 if v>=0 else -v*2-1); X=Y=0; vi(len(SR)); vi(len(SN))
for k,l in SR:
    q=np.round((l-[x0,y1])*20).astype(int); vi(k); vi(len(q))
    for a_,z_ in q: zz(int(a_-X)); zz(int(z_-Y)); X,Y=int(a_),int(z_)
for k,x,y,an,wd,ln in SN: a_,z_=round((x-x0)*20),round((y-y1)*20); vi(k); zz(a_-X); zz(z_-Y); X,Y=a_,z_; vi(round((an%(2*math.pi))*100)); vi(round(wd*20)); vi(round(ln*20))
z=gzip.compress(bytes(o),9); open('dist/d/vias.js','w').write('window.VIASB="%s";'%base64.b64encode(z).decode()); print('KB',len(z)//1024,round(time.time()-T0))
