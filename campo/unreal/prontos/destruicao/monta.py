# transforma o GLB num carro de nos e hastes -> carro.npz + carro.bin
import bpy,sys,numpy as np,bmesh; from scipy.spatial import cKDTree
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath='/home/claude/campo-repo/campo/unreal/exporta/carros/tor-quintal-l0.glb')
CEL=.056
# grupo: (massa kg, fy da haste curta N, fy da haste de dobra N, rompe)
G={'carroceria':(215,900,150,.9),'chassi':(120,1500,260,.9),'centro':(20,1500,260,.9),'capo':(13,620,115,.9),'paralama_e':(3.6,480,85,.9),'paralama_d':(3.6,480,85,.9),'parachoque_f':(5,260,60,.5),'parachoque_t':(5,260,60,.5),'grade':(1.2,140,40,.3),'farol_e':(2.4,300,120,.35),'farol_d':(2.4,300,120,.35),'lanterna_e':(1.3,260,110,.3),'lanterna_d':(1.3,260,110,.3),'tampa':(15,620,115,.9),'porta_f_e':(21,700,130,.9),'porta_f_d':(21,700,130,.9),'porta_t_e':(18,700,130,.9),'porta_t_d':(18,700,130,.9),'teto':(16,700,120,.9),'parabrisa':(11,400,200,.10),'vidro_t':(6,400,200,.08),'motor':(150,60000,60000,9),'bateria':(13,20000,20000,9),'radiador':(9,500,120,.6),'cofre':(14,700,140,.9),'banco':(62,2500,900,.9),'painel':(24,900,200,.9),'console':(8,700,200,.9),'malas':(10,300,80,.9),'escapamento':(11,1500,500,.9),'roda_f_e':(24,90000,90000,9),'roda_f_d':(24,90000,90000,9),'roda_t_e':(20,90000,90000,9),'roda_t_d':(20,90000,90000,9),'emblema_f':(.1,200,80,.9),'emblema_t':(.1,200,80,.9),'placa_f':(.3,120,40,.9),'placa_t':(.3,120,40,.9),'retrovisor_e':(1,400,200,.9),'retrovisor_d':(1,400,200,.9),'churrasqueira':(1,200,60,.9)}
def grupo(n):
    for g in (n,n[:-2] if n[-2:] in('_e','_d') else n):
        if g in G: return g
    for a in('banco','vidro_l','teto_int','tampao','quadro','volante','cinto','limpador'):
        if n.startswith(a): return {'banco':'banco','teto_int':None,'tampao':'malas','quadro':'painel','volante':'painel','cinto':'banco','limpador':'cofre'}.get(a,None)
    return None
pts={}
for o in bpy.data.objects:
    if o.type!='MESH': continue
    g=grupo(o.name)
    if not g: continue
    bm=bmesh.new(); bm.from_mesh(o.data); bm.transform(o.matrix_world)
    for alvo in(.16,.08,.045):
        ed=[e for e in bm.edges if e.calc_length()>alvo]
        if ed: bmesh.ops.subdivide_edges(bm,edges=ed,cuts=1); bmesh.ops.triangulate(bm,faces=[f for f in bm.faces if len(f.verts)>3])
    pts.setdefault(g,[]).append(np.array([v.co for v in bm.verts])); bm.free()
nomes=list(pts); P=[];M=[];Gi=[]
for i,g in enumerate(nomes):
    q=np.concatenate(pts[g]); c=CEL*(1.6 if g.startswith('roda') or g in('motor','banco') else 1.); k=np.round(q/c).astype(int); _,inv=np.unique(k,axis=0,return_inverse=True); inv=inv.ravel(); n=inv.max()+1; s=np.zeros((n,3)); np.add.at(s,inv,q); s/=np.bincount(inv)[:,None]; P.append(s); M.append(np.full(n,G[g][0]/n)); Gi.append(np.full(n,i))
# estrutura que nao se ve: longarinas, travessas, soleiras, colunas (tubo de 4 nos por estacao)
def viga(a,b,l=.07,passo=.06):
    a,b=np.array(a,float),np.array(b,float); n=max(2,int(np.linalg.norm(b-a)/passo)+1); d=(b-a)/np.linalg.norm(b-a); u=np.cross(d,[0,0,1.]); u=u/np.linalg.norm(u) if np.linalg.norm(u)>.1 else np.array([1.,0,0]); w=np.cross(d,u); return np.concatenate([[a+(b-a)*t+(u*i+w*j)*l/2 for i in(-1,1) for j in(-1,1)] for t in np.linspace(0,1,n)])
V=[]; 
for s in(1,-1): V+= [('long_f',viga((s*.44,-.70,.40),(s*.46,-1.78,.44)),7),('long_t',viga((s*.46,.95,.42),(s*.46,1.62,.44)),6),('sol',viga((s*.70,-.80,.27),(s*.70,.95,.27),.09),13),('coluna',viga((s*.71,.18,.30),(s*.62,.22,1.30),.07),7),('teto_l',viga((s*.55,-.45,1.36),(s*.55,1.05,1.40),.06),6),('barra_p',viga((s*.735,-.62,.52),(s*.735,.12,.52),.04),4),('barra_q',viga((s*.735,.26,.52),(s*.735,.95,.52),.04),4)]
V+=[('trav_f',viga((-.60,-1.80,.46),(.60,-1.80,.46),.07),6),('trav_t',viga((-.55,1.62,.46),(.55,1.62,.46),.07),5),('fogo',viga((-.68,-.72,.42),(.68,-.72,.42),.08),10),('assoalho',viga((-.68,.20,.25),(.68,.20,.25),.08),9),('eixo_t',viga((-.68,.95,.36),(.68,.95,.36),.08),9)]
FV={'barra_p':(2600,1100),'barra_q':(2600,1100),'sol':(7000,3200),'coluna':(7500,3500),'assoalho':(8000,3800),'long_f':(7200,3000),'long_t':(6000,2500),'trav_f':(6500,3000),'trav_t':(5500,2500)}
for nm,q,kg in V: nomes.append('v_'+nm+str(len(nomes))); P.append(q); M.append(np.full(len(q),kg/len(q))); Gi.append(np.full(len(q),len(nomes)-1)); 
P=np.concatenate(P);M=np.concatenate(M);Gi=np.concatenate(Gi); N=len(P); M=np.maximum(M,.035); M*=985/M.sum(); T=cKDTree(P); H=[]
FORCA=1.0
def par(i,j,fy,rompe,tipo,ey=.012,kk=None):
    fy=fy*FORCA; L=np.linalg.norm(P[i]-P[j]); mr=M[i]*M[j]/(M[i]+M[j]); k=min(fy/(ey*L),mr*4e7); H.append((i,j,k,fy,rompe,tipo))
cab=lambda y:3.2 if -.72<y<.98 else 1.
for i in range(N):
    g=nomes[Gi[i]]; viz=[j for j in T.query_ball_point(P[i],CEL*3.4 if not g.startswith(('roda','motor','bateria','banco')) else CEL*5) if j>i and Gi[j]==Gi[i]]
    if g.startswith('v_'):
        a,b=FV.get(g[2:].rstrip('0123456789'),(16000,8000))
        for j in viz:
            d=np.linalg.norm(P[i]-P[j]); 
            if d<.135: par(i,j,a if d<.10 else b,.9,1)
        continue
    kg,a,b,r=G[g]; w=cab(P[i,1]) if g in('carroceria','chassi','centro','teto') else 1.
    for j in viz:
        d=np.linalg.norm(P[i]-P[j]); fino=d<CEL*1.85
        if g.startswith(('roda','motor','bateria')): par(i,j,a,r,3)
        elif fino: par(i,j,a*w,r,0)
        elif (i*7+j*13)%3==0: par(i,j,b*w,r,0)
# parafusos entre pecas
prende=lambda a,b:True
for i in range(N):
    g=nomes[Gi[i]]; J=[j for j in T.query_ball_point(P[i],.105) if Gi[j]!=Gi[i]]; J.sort(key=lambda j:np.linalg.norm(P[i]-P[j])); c=0
    for j in J:
        h=nomes[Gi[j]]; 
        if j<i and False: continue
        par_={g,h}
        if 'capo' in par_:
            y=P[i,1]; x=abs(P[i,0]); z_=P[i,2]
            if not ((y>-.86 and x>.38) or (y<-1.72 and x<.10)): continue
        if any(q.startswith('porta') for q in par_) and not any(q.startswith('v_barra') for q in par_):
            y=P[i,1]
            if not(min(abs(y+.72),abs(y-.17),abs(y-.24),abs(y-1.0))<.07): continue
        if 'tampa' in par_ and not(P[i,2]>1.2 or (P[i,2]<.80 and abs(P[i,0])<.12) or 'vidro_t' in par_ or 'placa_t' in par_ or 'emblema_t' in par_): continue
        if any(q.startswith('roda') for q in par_): continue
        forte=g.startswith('v_') and h.startswith('v_'); st=g.startswith('v_') or h.startswith('v_'); fy=14000 if forte else (2200 if st else 650); rm=.9 if forte else .45
        if any(q.startswith(('farol','grade','parachoque','lanterna','placa','emblema','retrovisor')) for q in par_): fy=420; rm=.30
        if 'motor' in par_ : fy=2600; rm=1.2
        if 'capo' in par_: fy=5200; rm=.9
        if 'tampa' in par_ and not par_&{'vidro_t','placa_t','emblema_t'}: fy=3000; rm=.8
        if 'radiador' in par_: fy=1500; rm=1.0
        par(i,j,fy,rm,2,ey=.03); c+=1
        if c>=3: break
# rodas no monobloco e motor nas longarinas
for r,(x,y) in {'roda_f_e':(1,-1),'roda_f_d':(-1,-1),'roda_t_e':(1,1),'roda_t_d':(-1,1)}.items():
    I=np.where(Gi==nomes.index(r))[0]; c=P[I].mean(0); al=[j for j in np.argsort(np.linalg.norm(P-(c-[x*.22,0,-.12]),axis=1))[:400] if nomes[Gi[j]].startswith(('v_','chassi','carroceria'))][:14]; I=I[np.argsort(np.linalg.norm(P[I]-(c-[x*.09,0,0]),axis=1))[:8]]
    for i in I:
        for j in al: par(i,j,5200,.8,2,ey=.03)
I=np.where(Gi==nomes.index('motor'))[0]
for s in(1,-1):
    al=np.argsort(np.linalg.norm(P-np.array([s*.45,-1.2,.42]),axis=1)); al=[j for j in al if nomes[Gi[j]].startswith('v_long_f')][:8]; me=I[np.argsort(np.linalg.norm(P[I]-np.array([s*.3,-1.2,.5]),axis=1))[:5]]
    for i in me:
        for j in al: par(i,j,1800,1.2,2,ey=.03)
def liga(A,Bi,n,fy,rm,raio):
    if not len(A) or not len(Bi): return
    t=cKDTree(P[Bi]); d,j=t.query(P[A],k=n)
    for a,dd,jj in zip(A,d,j):
        for q,w in zip(np.atleast_1d(jj),np.atleast_1d(dd)):
            if w<raio: par(a,Bi[q],fy,rm,2,ey=.03)
eh=lambda *g:np.where(np.isin(Gi,[i for i,x in enumerate(nomes) if x.startswith(g)]))[0]
C_=eh('capo'); tr=C_[(P[C_,1]<P[C_,1].min()+.13)&(abs(P[C_,0])<.16)]; do_=C_[(P[C_,1]>P[C_,1].max()-.13)&(abs(P[C_,0])>.40)]
liga(tr,eh('v_trav_f','radiador','v_long_f'),5,1500,.45,.45); liga(do_,eh('v_fogo','carroceria'),6,3000,.8,.40)
Tm=eh('tampa'); tb=Tm[(P[Tm,2]<P[Tm,2].min()+.12)&(abs(P[Tm,0])<.16)]; liga(tb,eh('v_trav_t','v_long_t','chassi'),5,1800,.5,.45)
for q in('parachoque_f','parachoque_t'):
    I=eh(q); I=I[abs(P[I,0])<.60]; liga(I[::3],eh('v_trav_f' if q[-1]=='f' else 'v_trav_t'),3,260,.8,.32)
D={}; 
for h in H: D[(min(h[0],h[1]),max(h[0],h[1]))]=h
H=list(D.values()); 
with open('/tmp/feixe/carro.bin','wb') as f:
    f.write(np.array([N,len(H)],'i4').tobytes()); f.write(P.astype('f4').tobytes()); f.write(M.astype('f4').tobytes()); f.write(Gi.astype('i4').tobytes()); f.write(np.array([(a,b,k,y,r,t) for a,b,k,y,r,t in H],dtype=[('a','i4'),('b','i4'),('k','f4'),('y','f4'),('r','f4'),('t','i4')]).tobytes())
np.savez('/tmp/feixe/carro.npz',P=P,M=M,G=Gi,nomes=np.array(nomes)); print('nos',N,'hastes',len(H),'massa',M.sum().round(),'massa min',M.min().round(3),'centro',(P*M[:,None]).sum(0)/M.sum())
