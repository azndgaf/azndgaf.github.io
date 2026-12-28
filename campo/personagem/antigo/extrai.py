import numpy as np,glob,os,json,base64,warnings
warnings.filterwarnings('ignore')
import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree
D='mh/makehuman/data/'; V=[];F=[];G=[];g=None
for l in open(D+'3dobjs/base.obj'):
    if l.startswith('v '): V.append([float(x) for x in l.split()[1:4]])
    elif l.startswith('g '): g=l.split()[1]
    elif l.startswith('f '): F.append([int(t.split('/')[0])-1 for t in l.split()[1:]]); G.append(g)
V=np.array(V); N0=len(V)
def T(n):
    d=np.zeros((N0,3)); p=D+'targets/'+n+'.target'
    a=[l.split() for l in open(p) if l.strip() and l[0]!='#']
    if a: a=np.array(a,float); d[a[:,0].astype(int)]=a[:,1:4]
    return d
W=V+T('macrodetails/caucasian-male-young')*.5+T('macrodetails/african-male-young')*.3+T('macrodetails/asian-male-young')*.2+T('macrodetails/universal-male-young-averagemuscle-averageweight')
ok=(W[:,1]>3.7)&(np.abs(W[:,0])<2.5)
Fb=[f for f,g in zip(F,G) if g=='body' and all(ok[i] for i in f)]
grp=lambda k:np.unique(np.concatenate([f for f,g in zip(F,G) if g==k]))
fg=lambda k:[f for f,g in zip(F,G) if g==k]
nb=np.unique(np.concatenate(Fb)); ex=['helper-l-eye','helper-r-eye','helper-l-eyelashes-1','helper-l-eyelashes-2','helper-r-eyelashes-1','helper-r-eyelashes-2']
ids=[nb]+[grp(k) for k in ex]; allv=np.concatenate(ids); loc=-np.ones(N0,int); loc[allv]=np.arange(len(allv)); nB=len(nb)
Fb=[[loc[i] for i in f] for f in Fb]
# --- Catmull-Clark: matriz S (linear)
from collections import defaultdict
ed={}; ef=defaultdict(list); vf=defaultdict(list); ve=defaultdict(set)
for k,f in enumerate(Fb):
    for a,b in zip(f,f[1:]+f[:1]): e=(min(a,b),max(a,b)); ed.setdefault(e,len(ed)); ef[e].append(k); ve[a].add(e); ve[b].add(e)
    for a in f: vf[a].append(k)
rows=[]
def add(r,i,w): r[i]=r.get(i,0)+w
for v in range(nB):
    r={}; be=[e for e in ve[v] if len(ef[e])==1]
    if be:
        add(r,v,.75); 
        for e in be[:2]: add(r,e[0]+e[1]-v,.125)
    else:
        n=len(vf[v])
        for k in vf[v]:
            for i in Fb[k]: add(r,i,1/(n*n*len(Fb[k])))
        for e in ve[v]: add(r,v,1/(n*n)); add(r,e[0]+e[1]-v,1/(n*n))
        add(r,v,(n-3)/n)
    rows.append(r)
for e in ed:
    r={}; fs=ef[e]
    if len(fs)==1: add(r,e[0],.5); add(r,e[1],.5)
    else:
        add(r,e[0],.25); add(r,e[1],.25)
        for k in fs:
            for i in Fb[k]: add(r,i,.25/len(Fb[k]))
    rows.append(r)
for f in Fb:
    r={}
    for i in f: add(r,i,1/len(f))
    rows.append(r)
E0=nB; F0=nB+len(ed); tri=[]
for k,f in enumerate(Fb):
    m=len(f)
    for j in range(m):
        a=f[j]; b=f[(j+1)%m]; c=f[j-1]; e1=E0+ed[(min(a,b),max(a,b))]; e0=E0+ed[(min(a,c),max(a,c))]; ce=F0+k
        tri+=[[a,e1,ce],[a,ce,e0]]
tri=np.array(tri); nS=len(rows); ptr=np.cumsum([0]+[len(r) for r in rows]); ci=np.concatenate([list(r.keys()) for r in rows]); cw=np.concatenate([list(r.values()) for r in rows])
def sub(x):
    o=np.zeros((nS,x.shape[1])); np.add.at(o,np.repeat(np.arange(nS),np.diff(ptr)),x[ci]*cw[:,None]); return o
print('base',nB,'subdiv',nS,'tri',len(tri),'nnz',len(ci))
# --- alvos
S=lambda *n:sum(T(x) for x in n); LR=lambda d,n:S(f'{d}/l-{n}',f'{d}/r-{n}')
A={} # nome:(menos,mais)
def par(k,d,a,b): A[k]=(S(f'{d}/{a}'),S(f'{d}/{b}'))
def lr(k,d,a,b): A[k]=(LR(d,a),LR(d,b))
for k,n in dict(nariz_tam='scale-vert',nariz_larg='scale-horiz',nariz_prof='scale-depth',nariz_vol='volume',narina_larg='nostrils-width',narina_aba='flaring',nariz_ponta_larg='point-width',nariz_osso='hump',nariz_grego='greek',ponte_larg='width1',meio_larg='width2',base_larg='width3').items(): par(k,'nose','nose-'+n+'-decr','nose-'+n+'-incr')
par('nariz_alt','nose','nose-trans-down','nose-trans-up'); par('nariz_ponta_alt','nose','nose-point-down','nose-point-up'); par('nariz_curva','nose','nose-curve-concave','nose-curve-convex'); par('nariz_base','nose','nose-base-down','nose-base-up'); par('nariz_desvio','nose','nose-trans-out','nose-trans-in')
lr('olho_tam','eyes','eye-scale-decr','eye-scale-incr'); lr('olho_alt','eyes','eye-trans-down','eye-trans-up'); lr('olho_dist','eyes','eye-trans-in','eye-trans-out'); lr('olho_abre','eyes','eye-height2-decr','eye-height2-incr'); lr('olho_canto_dentro','eyes','eye-corner1-down','eye-corner1-up'); lr('olho_canto_fora','eyes','eye-corner2-down','eye-corner2-up'); lr('olho_prega','eyes','eye-epicanthus-out','eye-epicanthus-in'); lr('olho_dobra','eyes','eye-eyefold-down','eye-eyefold-up'); lr('olho_bolsa','eyes','eye-bag-decr','eye-bag-incr'); lr('olho_fundo','eyes','eye-push1-in','eye-push1-out')
for k,n in dict(boca_larg='scale-horiz',boca_alt_l='scale-vert',boca_prof='scale-depth',labio_cima='upperlip-height',labio_baixo='lowerlip-height',labio_cima_vol='upperlip-volume',labio_baixo_vol='lowerlip-volume',arco='cupidsbow',filtro='philtrum-volume').items(): par(k,'mouth','mouth-'+n+'-decr','mouth-'+n+'-incr')
par('boca_alt','mouth','mouth-trans-down','mouth-trans-up'); par('boca_cantos','mouth','mouth-angles-down','mouth-angles-up'); par('covinha','mouth','mouth-dimples-out','mouth-dimples-in'); par('marca_riso','mouth','mouth-laugh-lines-out','mouth-laugh-lines-in')
for k,n in dict(queixo_alt='height',queixo_larg='width',queixo_frente='prominent',queixo_furo='cleft',mand_ossos='bones',mand_queda='jaw-drop',mand_progn='prognathism').items(): par(k,'chin','chin-'+n+'-decr','chin-'+n+'-incr')
lr('boch_vol','cheek','cheek-volume-decr','cheek-volume-incr'); lr('boch_osso','cheek','cheek-bones-decr','cheek-bones-incr'); lr('boch_dentro','cheek','cheek-inner-decr','cheek-inner-incr'); lr('boch_alt','cheek','cheek-trans-down','cheek-trans-up')
par('testa_alt','forehead','forehead-scale-vert-decr','forehead-scale-vert-incr'); par('testa_temp','forehead','forehead-temple-decr','forehead-temple-incr'); par('testa_incl','forehead','forehead-trans-backward','forehead-trans-forward'); par('testa_arco','forehead','forehead-nubian-decr','forehead-nubian-incr')
lr('orelha_tam','ears','ear-scale-decr','ear-scale-incr'); lr('orelha_abre','ears','ear-wing-decr','ear-wing-incr'); lr('orelha_lobo','ears','ear-lobe-decr','ear-lobe-incr'); lr('orelha_alt','ears','ear-trans-down','ear-trans-up'); lr('orelha_vert','ears','ear-scale-vert-decr','ear-scale-vert-incr')
par('sobr_alt','eyebrows','eyebrows-trans-down','eyebrows-trans-up'); par('sobr_ang','eyebrows','eyebrows-angle-down','eyebrows-angle-up'); par('sobr_frente','eyebrows','eyebrows-trans-backward','eyebrows-trans-forward')
for k,n in dict(cab_larg='scale-horiz',cab_alt='scale-vert',cab_prof='scale-depth',cab_gord='fat',cab_nuca='back-scale-depth').items(): par(k,'head','head-'+n+'-decr','head-'+n+'-incr')
par('cab_ang','head','head-angle-out','head-angle-in')
for n in ['oval','round','rectangular','square','triangular','invertedtriangular','diamond']: A['f_'+n]=(np.zeros((N0,3)),T('head/head-'+n))
par('pesc_larg','neck','neck-scale-horiz-decr','neck-scale-horiz-incr'); par('pesc_prof','neck','neck-scale-depth-decr','neck-scale-depth-incr'); par('pesc_alt','neck','neck-scale-vert-decr','neck-scale-vert-incr'); par('papada','neck','neck-double-decr','neck-double-incr')
for n in ['brown-1','brown-2','cheek-1','cheek-2','ear-1','ear-3','eye-1','eye-3','eye-5','eye-7','jaw-1','jaw-2','jaw-3','mouth-1','mouth-2','nose-1','nose-2','nose-3','nose-4','temple-1','top-1']: A['as_'+n]=(T(f'asym/asym-{n}-l'),T(f'asym/asym-{n}-r'))
X=lambda *n:sum(T('expression/units/caucasian/'+x) for x in n); Z=np.zeros((N0,3))
A['x_pisca']=(X('eye-left-opened-up','eye-right-opened-up'),X('eye-left-closure','eye-right-closure')); A['x_aperta']=(Z,X('eye-left-slit','eye-right-slit')); A['x_sobr']=(X('eyebrows-left-down','eyebrows-right-down'),X('eyebrows-left-up','eyebrows-right-up')); A['x_sobr_dentro']=(Z,X('eyebrows-left-inner-up','eyebrows-right-inner-up'))
A['x_sorri']=(X('mouth-depression'),X('mouth-corner-puller')); A['x_labio']=(X('mouth-pursing'),X('mouth-part-later')); A['x_sobr_e']=(X('eyebrows-left-down'),X('eyebrows-left-up')); A['x_sobr_fora']=(Z,X('eyebrows-left-extern-up','eyebrows-right-extern-up')); A['x_presa']=(Z,X('mouth-compression')); A['x_nojo']=(Z,X('nose-left-elevation','nose-right-elevation','mouth-upward-retraction')*.5); A['x_queixo']=(X('mouth-depression-retraction'),X('mouth-elevation')); A['x_estica']=(Z,X('mouth-retraction')); A['x_pescoco']=(Z,X('neck-platysma')); A['x_abre']=(Z,X('mouth-open')); A['x_narina']=(X('nose-compression'),X('nose-left-dilatation','nose-right-dilatation'))
for k,n in dict(velho='age').items(): A['cab_'+k]=(T('head/head-age-decr'),T('head/head-age-incr'))
M={}
for s in 'male','female','female':
    for a in 'young','old':
        for e in 'african','asian','caucasian': M[f'{e}-{s}-{a}']=T(f'macrodetails/{e}-{s}-{a}')
        for m,w in [('average','average'),('average','min'),('average','max'),('max','average'),('min','average')]: M[f'u-{s}-{a}-{m}-{w}']=T(f'macrodetails/universal-{s}-{a}-{m}muscle-{w}weight')
# --- máscaras na base
mg=lambda d:np.linalg.norm(d,axis=1)
def nm(d): m=mg(d)[allv][:nB]; return m/(m.max()+1e-9)
lab=np.maximum(nm(A['labio_cima_vol'][1]),nm(A['labio_baixo_vol'][1])); 
reg_t=dict(ponta=['nariz_ponta_larg','nariz_ponta_alt'],ponte=['nariz_osso','ponte_larg','meio_larg'],narina=['narina_larg','narina_aba'],olho=['olho_tam','olho_abre'],sobr=['sobr_alt'],boca=['labio_cima_vol','labio_baixo_vol','boca_cantos'],queixo=['queixo_larg','queixo_frente'],mand=['mand_ossos'],boch=['boch_vol','boch_osso'],testa=['testa_alt','testa_arco','testa_temp'],orelha=['orelha_tam','orelha_abre'],pesc=['pesc_larg'])
RN=list(reg_t); Rm=np.stack([np.max([np.maximum(nm(A[k][0]),nm(A[k][1])) for k in reg_t[r]],0) for r in RN],1)
P=W[allv]; Ps=sub(P[:nB]); 
bv=BVHTree.FromPolygons([Vector(p) for p in Ps],[list(map(int,t)) for t in tri]); n=np.zeros_like(Ps); fn=np.cross(Ps[tri[:,1]]-Ps[tri[:,0]],Ps[tri[:,2]]-Ps[tri[:,0]])
for j in range(3): np.add.at(n,tri[:,j],fn)
n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-12
rng=np.random.default_rng(1); K=72; u=rng.random((K,2)); ph=2*np.pi*u[:,0]; r=np.sqrt(u[:,1]); L=np.stack([r*np.cos(ph),r*np.sin(ph),np.sqrt(1-u[:,1])],1)
ao=np.zeros(nS)
for i in range(nS):
    nn=n[i]; t=np.cross(nn,[0,1,0] if abs(nn[1])<.9 else [1,0,0]); t/=np.linalg.norm(t); b=np.cross(nn,t); d=L[:,:1]*t+L[:,1:2]*b+L[:,2:]*nn; o=Vector(Ps[i]+nn*.012); h=0
    for q in d:
        x=bv.ray_cast(o,Vector(q),1.6); h+= 0 if x[0] is None else 1-min(1,x[3]/1.6)**.7
    ao[i]=1-h/K
print('ao',ao.min(),ao.mean())
labS=sub(lab[:,None])[:,0]; RS=sub(Rm)
# --- grava
B=bytearray(); H={'reg':RN,'nB':nB,'nV':len(allv),'nS':nS,'partes':{},'alvos':[],'macro':[]}
def put(a,t): 
    while len(B)%4: B.append(0)
    o=len(B); B.extend(np.asarray(a,t).tobytes()); return [o,int(np.asarray(a).size)]
def grade(k):
    q=[[int(loc[i]) for i in f] for f in fg(k)]; ad=defaultdict(set); cnt=defaultdict(int)
    for f in q:
        for a,b in zip(f,f[1:]+f[:1]): ad[a].add(b); ad[b].add(a); cnt[(min(a,b),max(a,b))]+=1
    bd=defaultdict(list)
    for (a,b),c in cnt.items():
        if c==1: bd[a].append(b); bd[b].append(a)
    cor=[v for v in ad if len(ad[v])==2]; v0=cor[0]; res=[]
    for d in bd[v0]:
        p=[v0,d]
        while p[-1] not in cor: p.append([x for x in bd[p[-1]] if x!=p[-2]][0])
        res.append(p)
    res.sort(key=len); curto,longo=res
    linhas=[longo]; vis=set(longo)
    for c in curto[1:]:
        nx=[]
        for v in linhas[-1]:
            w=[x for x in ad[v] if x not in vis]; nx.append(w)
        r=[]
        for j,w in enumerate(nx): r.append(w[0] if len(w)==1 else w[0])
        linhas.append(r); vis|=set(r)
    c0=P[H['partes'][k][0]:][:1]; eye=P[ids_off['helper-'+k[7]+'-eye']].mean(0)
    dl=[np.linalg.norm(P[l]-eye,axis=1).mean() for l in linhas]
    if dl[0]>dl[-1]: linhas=linhas[::-1]
    if P[linhas[0][0],0]>P[linhas[0][-1],0]: linhas=[l[::-1] for l in linhas]
    return linhas
o=0
for k,i in zip(['corpo']+ex,ids): H['partes'][k]=[int(o),len(i)]; o+=len(i)
ids_off={k:np.arange(H['partes'][k][0],H['partes'][k][0]+H['partes'][k][1]) for k in ex}
H['cil']={}
for k in ex[2:]:
    g=grade(k); H['cil'][k]=[len(g),len(g[0]),put(np.array(g).ravel(),'<u2')]; print(k,len(g),len(g[0]),len(set(np.array(g).ravel())))
for k in ex: H['partes'][k].append(put([[loc[i] for i in ([f[0],f[1],f[2]] if j==0 else [f[0],f[2],f[3%len(f)]])] for f in fg(k) for j in range(2)],'<u2'))
H['base']=put(V[allv],'<f4'); H['tri']=put(tri,'<u2' if nS<65536 else '<u4'); H['ptr']=put(ptr,'<u4'); H['ci']=put(ci,'<u2'); H['cw']=put(cw,'<f4')
H['ao']=put((ao*255).clip(0,255),'<u1'); H['lab']=put((labS*255).clip(0,255),'<u1'); H['rm']=put((RS*255).clip(0,255),'<u1')
def esp(d):
    d=d[allv]; m=mg(d)>2e-4; i=np.nonzero(m)[0]; 
    if len(i)==0: return None
    s=float(np.abs(d[i]).max()/32000); return [s,put(i,'<u2'),put(np.round(d[i]/s),'<i2')]
for k,(a,b) in A.items(): H['alvos'].append([k,esp(a),esp(b)])
for k,d in M.items(): H['macro'].append([k,esp(d)])
js='window.ROSTO='+json.dumps(H,separators=(',',':'))+';window.ROSTO_BIN="'+base64.b64encode(bytes(B)).decode()+'";'
os.makedirs('web',exist_ok=True); open('web/rosto-dados.js','w').write(js); print('alvos',len(A),'MB',len(js)/1e6,'y cabeca',Ps[:,1].max(),'olho',P[H['partes']['helper-l-eye'][0]:][:72].mean(0))
np.savez('dbg.npz',Ps=Ps,tri=tri,ao=ao,lab=labS,R=RS,n=n)
