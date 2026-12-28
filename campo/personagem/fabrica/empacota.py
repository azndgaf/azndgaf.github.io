"""Grava gente.bin.gz (dados do criador e do gerador)."""
from lab import *
import pickle,gzip,sys
z=np.load('/home/claude/tmp/monta.npz'); K=pickle.load(open('/home/claude/tmp/monta.pkl','rb')); nI,nB=int(z['nI']),int(z['nB']); uI,uM=z['uI'],z['uM']; Z=np.load('/home/claude/tmp/reg.npz')
V,VT,F,FT,G=obj(ICT+'generic_neutral_mesh.obj'); M,MT,MF,MFT,MG=obj(MH+'3dobjs/base.obj'); N0=len(M); nT=len(z['baseT'])
# --- pesos de osso: MakeHuman -> Biped
OS=['Pelvis','Spine','Spine1','Spine2','Neck','Head']
for s in 'LR':
    OS+=[f'{s} {b}' for b in ('Clavicle','UpperArm','Forearm','Hand','Thigh','Calf','Foot','Toe0')]+[f'{s} Finger{k}{q}' for k in range(5) for q in ('','1','2')]
OS+=['L Torce','R Torce']   # só para pôr na pose: metade de baixo do antebraço
oi={b:i for i,b in enumerate(OS)}
mapa={'root':'Pelvis','pelvis':'Pelvis','spine05':'Pelvis','spine04':'Spine','spine03':'Spine1','spine02':'Spine2','spine01':'Spine2','breast':'Spine2','neck01':'Neck','neck02':'Neck','neck03':'Neck','clavicle':'* Clavicle','shoulder01':'* Clavicle','upperarm01':'* UpperArm','upperarm02':'* UpperArm','lowerarm01':'* Forearm','lowerarm02':'* Torce','wrist':'* Hand','upperleg01':'* Thigh','upperleg02':'* Thigh','lowerleg01':'* Calf','lowerleg02':'* Calf','foot':'* Foot'}
WM=np.zeros((N0,len(OS)))
for b,l in json.load(open(MH+'rigs/default_weights.mhw'))['weights'].items():
    s=b[-1] if b[-2:-1]=='.' else ''; n=b[:-2] if s else b
    if n in mapa: t=mapa[n].replace('*',s)
    elif n.startswith('metacarpal'): t=f'{s} Hand'
    elif n.startswith('finger'): k,q=n[6:].split('-'); t=f'{s} Finger{int(k)-1}'+('' if q=='1' else str(int(q)-1))
    elif n.startswith('toe'): t=f'{s} Toe0'
    else: t='Head'
    for v,x in l: WM[v,oi[t]]+=x
WM/=WM.sum(1,keepdims=True)+1e-12
WI=np.zeros((len(V),len(OS))); WI[:,oi['Head']]=1; WI[:11248]=(Z['bar'][:,:,None]*WM[Z['tri']]).sum(1)
y=V[:11248,1]; face=(y>-7.5)|((V[:11248,2]>4.5)&(y>-8.6)); g=np.where(face,1,np.clip((y+10)/2.5,0,1))[:,None]; h=np.zeros(len(OS)); h[oi['Head']]=1; WI[:11248]=WI[:11248]*(1-g)+h*g
W=np.concatenate([WI[uI],WM[uM]]); ix=np.argsort(-W,1)[:,:4]; ww=np.take_along_axis(W,ix,1); ww/=ww.sum(1,keepdims=True); wq=np.round(ww*255).astype(int); wq[:,0]+=255-wq.sum(1)
# --- UV: rosto e nuca num quadro só (rosto 0..0.72, nuca 0.73..1); corpo no UV do MakeHuman. Vértice com duas UVs é repetido.
def uvI(t): u=VT[t]; return np.array([u[0]*.72,u[1]]) if u[0]<1 else np.array([.73+(u[0]%1)*.27,u[1]])
mI={int(v):i for i,v in enumerate(uI)}; mM={int(v):nI+i for i,v in enumerate(uM)}
tri_=dict(cabeca=[],corpo=[],boca=[],lingua=[],dentes=[],lagrima=[],oclusao=[],cilios=[]); uvs={}; 
def poe(n,vs,us): tri_[n].append([(a,(round(float(b[0]),5),round(float(b[1]),5))) for a,b in zip(vs,us)])
setT={k:set(map(lambda t:tuple(sorted(t)),z['T_'+k].tolist())) for k in ('cab','cor','boca','lingua','dentes','lagrima','oclusao','cilios')}
for f,ft,g in zip(F,FT,G):
    if not all(v in mI for v in f): continue
    q=[mI[v] for v in f]
    for i in range(1,len(f)-1):
        t=(q[0],q[i],q[i+1]); k=tuple(sorted(t)); us=[ft[0],ft[i],ft[i+1]]
        for n,s in (('cabeca','cab'),('boca','boca'),('lingua','lingua'),('dentes','dentes'),('lagrima','lagrima'),('oclusao','oclusao'),('cilios','cilios')):
            if k in setT[s]: poe(n,t,[uvI(u) if n in('cabeca','boca') else VT[u]%1 for u in us]); break
for f,ft,g in zip(MF,MFT,MG):
    if g!='body' or not all(v in mM for v in f): continue
    q=[mM[v] for v in f]
    for i in range(1,len(f)-1): poe('corpo',(q[0],q[i],q[i+1]),[MT[u] for u in (ft[0],ft[i],ft[i+1])])
feito=set(tuple(sorted(a for a,b in t)) for t in tri_['cabeca']); uvv={}
for t in tri_['cabeca']:
    for a,b in t: uvv.setdefault(a,b)
# costura: usa o UV da cabeça; vértice do corpo pega o UV do vizinho da cabeça mais perto
P0=z['baseT']; lig=sorted({v for t in z['T_cab'] if tuple(sorted(t)) not in feito for v in t if v<nI})
for t in z['T_cab']:
    if tuple(sorted(t)) in feito: continue
    us=[]; ref=[v for v in t if v<nI][0]
    for v in t:
        if v<nI: us.append(uvv[v])
        else: j=min(lig,key=lambda a:np.linalg.norm(P0[a]-P0[v])); us.append((uvv[j][0],max(0.002,uvv[j][1]-.012)))
    poe('cabeca',list(t),us)
# vértice de desenho = (vértice de forma, uv)
dv={}; dl=[]; TR={}
for n,ts in tri_.items():
    o=[]
    for t in ts:
        for a,b in t:
            k=(a,b,n in('cabeca','boca')) ; 
            if k not in dv: dv[k]=len(dl); dl.append((a,b))
            o.append(dv[k])
    TR[n]=np.array(o,'u4')
Dv=np.array([a for a,b in dl],'u4'); Du=np.array([b for a,b in dl],'f4'); print('vértices de desenho',len(Dv),{k:len(v)//3 for k,v in TR.items()})
# --- gravação
B=bytearray(); H=dict(nPele=int((uI<11248).sum()),nI=nI,nB=nB,nT=nT,ossos=OS,juntas=K['nomesJ'])
def put(a,t):
    while len(B)%4: B.append(0)
    a=np.ascontiguousarray(a,t); o=len(B); B.extend(a.tobytes()); return [o,int(a.size),t]
H['base']=put(z['baseT'],'f4'); H['wi']=put(ix,'u1'); H['ww']=put(wq,'u1'); H['dv']=put(Dv,'u2'); H['du']=put(Du,'f4'); H['tri']={k:put(v,'u2') for k,v in TR.items()}
H['anel']=[put(z['anelE'],'u2'),put(z['anelD'],'u2')]; H['uI']=put(uI,'u2'); H['uM']=put(uM,'u2'); H['pesc']=put(np.round(np.r_[z['w'],np.zeros(nB-nI)]*255),'u1')
def esp(d):
    if d is None: return None
    m=np.linalg.norm(d,axis=1)>1.5e-4; i=np.nonzero(m)[0]
    if len(i)==0: return None
    s=max(float(np.abs(d[i]).max()/32700),2.5e-4); q=np.round(d[i]/s).astype('i2')
    # guarda por eixo e em diferenças: comprime muito melhor
    di=np.diff(np.r_[0,i]).astype('u2'); dq=np.diff(q.astype('i4'),axis=0,prepend=0).astype('i2').T.copy()
    u=np.ascontiguousarray(dq).ravel().view('u1').reshape(-1,2); return [s,put(di,'u2'),put(np.r_[u[:,0],u[:,1]],'u1')]
H['alvos']={k:[esp(a),esp(b)] for k,(a,b) in K['A'].items()}
usa=lambda k: not k.startswith('u-') or sum(x!='average' for x in k.split('-')[3:])<2 or k.endswith('max-max')
H['macro']={k:esp(d) for k,d in K['mac'].items() if usa(k)}; H['refM']=K['refM']
H['ident']=[esp(d) for d in K['ide'][:32]]; H['expr']={k:esp(d) for k,d in K['exp'].items() if not k.startswith(('PupilDilate','eyeLookX'))}
H['ictDe']=dict(Ro=Z['Ro'].round(6).tolist(),es=float(Z['es']),sm=Z['sm'].round(6).tolist(),dm=Z['dm'].round(6).tolist()); H['repouso']={}
for s in 'homem','mulher':
    r=json.load(open(f'/home/claude/ref/repouso-{s}.json')); H['repouso'][s]=[[b['osso'],b['pai'],b['posMundo'],b['rotLocal'],b['transLocal']] for b in r]
for k,p in (sorted(json.load(open('/home/claude/tmp/extra.json')).items()) if os.path.exists('/home/claude/tmp/extra.json') else []): a=np.load(p); a=np.array([a[i] if i<11248 else (-32000 if k=='campoH' else 0) for i in uI],a.dtype); H[k]=put(a,a.dtype.str[1:])
j=json.dumps(H,separators=(',',':')).encode(); j+=b' '*((4-len(j)%4)%4); raw=np.uint32(len(j)).tobytes()+j+bytes(B); g=gzip.compress(raw,9,mtime=0); open('../gente.bin.gz','wb').write(g); print('MB',len(raw)/1e6,'gz',len(g)/1e6)
