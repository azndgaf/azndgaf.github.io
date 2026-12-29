# transforma o GLB num carro de nos e hastes -> carro.npz + carro.bin
import bpy,sys,json,numpy as np,bmesh; from scipy.spatial import cKDTree; from comum import *
abre(); s_=mede(); FI=FICHA
CEL=.056
# grupo: (massa kg, fy da haste curta N, fy da haste de dobra N, rompe)
G={'carroceria':(215,900,150,.9),'chassi':(120,1500,260,.9),'centro':(20,1500,260,.9),'capo':(13,620,115,.9),'paralama_e':(3.6,480,85,.9),'paralama_d':(3.6,480,85,.9),'parachoque_f':(5,260,60,.5),'parachoque_t':(5,260,60,.5),'grade':(1.2,140,40,.3),'farol_e':(2.4,300,120,.35),'farol_d':(2.4,300,120,.35),'lanterna_e':(1.3,260,110,.3),'lanterna_d':(1.3,260,110,.3),'tampa':(15,620,115,.9),'porta_f_e':(21,700,130,.9),'porta_f_d':(21,700,130,.9),'porta_t_e':(18,700,130,.9),'porta_t_d':(18,700,130,.9),'teto':(16,700,120,.9),'parabrisa':(11,400,200,.10),'vidro_t':(6,400,200,.08),'motor':(FI['motor'],60000,60000,9),'bateria':(13,20000,20000,9),'radiador':(9,500,120,.6),'cofre':(14,700,140,.9),'banco':(62,2500,900,.9),'painel':(24,900,200,.9),'console':(8,700,200,.9),'malas':(10,300,80,.9),'escapamento':(11,1500,500,.9),'roda_f_e':(24,90000,90000,9),'roda_f_d':(24,90000,90000,9),'roda_t_e':(20,90000,90000,9),'roda_t_d':(20,90000,90000,9),'emblema_f':(.1,200,80,.9),'emblema_t':(.1,200,80,.9),'placa_f':(.3,120,40,.9),'placa_t':(.3,120,40,.9),'retrovisor_e':(1,400,200,.9),'retrovisor_d':(1,400,200,.9),'churrasqueira':(1,200,60,.9)}
def grupo(n):
    for g in (n,n[:-2] if n[-2:] in('_e','_d') else n):
        if g in G: return g
    for a in('banco','vidro_l','teto_int','tampao','quadro','volante','cinto','limpador'):
        if a=='vidro_l' and n.startswith(a): return None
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
PELE_=np.concatenate([np.concatenate(pts[g]) for g in('carroceria','teto') if g in pts])
def teto_z(x,y): k=(abs(PELE_[:,0]-x)<.05)&(abs(PELE_[:,1]-y)<.07)&(PELE_[:,2]>s_.topo-.35); return PELE_[k,2].min()-.01 if k.any() else s_.topo-.06
V=[]; m_=s_.meia; xl=s_.xi-.19; B=s_.p1-.03; y0,y1=s_.vento-.12,min(s_.t0-.55,s_.fim+.30); X0=m_-.095
for s in(1,-1):
    V+= [('long_f',viga((s*xl,s_.fogo+.02,.40),(s*(xl+.02),s_.yf+.27,.44)),7),('long_t',viga((s*xl,s_.rt0,.42),(s*xl,s_.yb-.20,.44)),7),('sol',viga((s*(m_-.13),s_.fogo-.08,.27),(s*(m_-.13),s_.rt0,.27),.09),13),('barra_p',viga((s*X0,s_.p0+.21,.52),(s*X0,s_.p1-.11,.52),.04),4)]
    V+= [('coluna',viga((s*(m_-.12),B,.30),(s*(.64 if FI['coluna'] else m_-.14),B+.04,s_.topo-.10 if FI['coluna'] else .84),.07),7),('teto_l',viga((s*.55,y0,teto_z(.55,y0)),(s*.55,y1,teto_z(.55,y1)),.05),6)]
    V+= [('long_c',viga((s*(m_-.17),s_.fogo-.02,s_.cz1-.13),(s*(m_-.26),s_.yf+.42,s_.cz0-.05),.05),5)]   # longarina de cima: nao deixa o bico levantar
    V+= [('col_a',viga((s*(s_.a0[0]+.03),s_.a0[1]+.03,s_.a0[2]-.04),(s*(s_.a1[0]+.02),s_.a1[1]+.02,s_.a1[2]-.02),.05,.05),5),('col_b',viga((s*(m_-.17),s_.fogo-.02,s_.cz1-.13),(s*(m_-.15),s_.fogo+.02,.36),.07),5)]   # coluna do para-brisa e pe dela
    # caixa de roda e coluna de tras: segura o teto e o bagageiro do seda
    V+= [('col_t',viga((s*(m_-.17),s_.et-.02,.74),(s*.58,min(s_.t0-.45,s_.et+.05),s_.topo-.20),.07),6)]
    a_,b_=(s_.q0+.10,s_.q1-.29) if FI['portas']==4 else (s_.p1+.10,s_.rt0-.02)
    if b_-a_>.15: V+=[('barra_q',viga((s*X0,a_,.52),(s*X0,b_,.52),.04),4)]
l_=m_-.15
V+=[('torpedo',viga((-(m_-.19),s_.fogo-.03,s_.cz1-.13),(m_-.19,s_.fogo-.03,s_.cz1-.13),.07),7),('trav_f',viga((-.60,s_.yf+.25,.46),(.60,s_.yf+.25,.46),.07),6),('trav_t',viga((-.58,s_.yb-.20,.46),(.58,s_.yb-.20,.46),.07),5),('fogo',viga((-l_,s_.fogo,.42),(l_,s_.fogo,.42),.08),10),('assoalho',viga((-l_,B,.25),(l_,B,.25),.08),9),('eixo_t',viga((-l_,s_.rt0,.36),(l_,s_.rt0,.36),.08),9),('banco_t',viga((-.52,s_.rt0+.10,.62),(.52,s_.rt0+.10,.62),.07),5)]
FV={'barra_p':(2600,1100),'barra_q':(2600,1100),'sol':(7000,3200),'coluna':(7500,3500),'col_t':(5000,2200),'banco_t':(5000,2200),'assoalho':(8000,3800),'long_f':(7200,3000),'long_c':(4200,1900),'long_t':(5600,2300),'col_a':(8000,3800),'col_b':(8000,3800),'torpedo':(8000,3800),'trav_f':(6500,3000),'trav_t':(5500,2500)}
for nm,q,kg in V: nomes.append('v_'+nm+str(len(nomes))); P.append(q); M.append(np.full(len(q),kg/len(q))); Gi.append(np.full(len(q),len(nomes)-1)); 
P=np.concatenate(P);M=np.concatenate(M);Gi=np.concatenate(Gi); N=len(P); M=np.maximum(M,.035); M*=FI['massa']/M.sum(); T=cKDTree(P); H=[]
FORCA=FI['forca']
def par(i,j,fy,rompe,tipo,ey=.012,kk=None):
    fy=fy*FORCA; L=np.linalg.norm(P[i]-P[j]); mr=M[i]*M[j]/(M[i]+M[j]); k=min(fy/(ey*L),mr*4e7); H.append((i,j,k,fy,rompe,tipo))
LADO={'barra_p':.7,'barra_q':.7,'sol':.85,'coluna':.85}   # a lateral nao engrossa com o peso do carro
cab=lambda y:3.2 if s_.fogo<y<s_.rt0+.04 else 1.
for i in range(N):
    g=nomes[Gi[i]]; viz=[j for j in T.query_ball_point(P[i],CEL*3.4 if not g.startswith(('roda','motor','bateria','banco')) else CEL*5) if j>i and Gi[j]==Gi[i]]
    if g.startswith('v_'):
        gg=g[2:].rstrip('0123456789'); a,b=FV.get(gg,(16000,8000))
        if gg in('long_f','trav_f','fogo','long_c'): a,b=a*FI['bico'],b*FI['bico']
        if gg in LADO: a,b=a*LADO[gg]/FORCA,b*LADO[gg]/FORCA
        for j in viz:
            d=np.linalg.norm(P[i]-P[j]); 
            if d<.135: par(i,j,a if d<.10 else b,.9,1)
        continue
    kg,a,b,r=G[g]; a,b=(a*.8/FORCA,b*.8/FORCA) if g.startswith(('porta','paralama')) else (a,b); w=cab(P[i,1]) if g in('carroceria','chassi','centro','teto') else 1.
    for j in viz:
        d=np.linalg.norm(P[i]-P[j]); fino=d<CEL*1.85
        if g.startswith(('roda','motor','bateria')): par(i,j,a,r,3)
        elif fino: par(i,j,a*w,r,0)
        elif (i*7+j*13)%3==0: par(i,j,b*w,r,0)
# parafusos entre pecas
TRINCO=[s_.p0+.11,s_.p1-.05]+([s_.q0+.08,s_.q1-.24] if FI['portas']==4 else [])
for i in range(N):
    g=nomes[Gi[i]]; J=[j for j in T.query_ball_point(P[i],.105) if Gi[j]!=Gi[i]]; J.sort(key=lambda j:np.linalg.norm(P[i]-P[j])); c=0
    for j in J:
        h=nomes[Gi[j]]; 
        if j<i and False: continue
        par_={g,h}
        if 'capo' in par_:
            y=P[i,1]; x=abs(P[i,0]); z_=P[i,2]
            if not (y<s_.capo0+.23 and x<.10): continue
        if any(q.startswith('porta') for q in par_) and not any(q.startswith('v_barra') for q in par_):
            y=P[i,1]
            if min(abs(y-q) for q in TRINCO)>=.07: continue
        if 'tampa' in par_ and not((P[i,2]<s_.tz0+.20 and abs(P[i,0])<.12 and P[i,1]>s_.t1-.30) or 'placa_t' in par_ or 'emblema_t' in par_): continue
        if any(q.startswith('roda') for q in par_): continue
        forte=g.startswith('v_') and h.startswith('v_'); st=g.startswith('v_') or h.startswith('v_'); fy=14000 if forte else (2200 if st else 650); rm=.9 if forte else .45
        if any(q.startswith(('farol','grade','parachoque','lanterna','placa','emblema','retrovisor')) for q in par_): fy=420; rm=.30
        if 'motor' in par_ : fy=2600; rm=1.2
        if 'capo' in par_: fy=5200; rm=.9
        if 'tampa' in par_ and not par_&{'placa_t','emblema_t'}: fy=3000; rm=.8
        if 'radiador' in par_: fy=1500; rm=1.0
        par(i,j,fy,rm,2,ey=.03); c+=1
        if c>=3: break
# rodas no monobloco e motor nas longarinas
for r,(x,y) in {'roda_f_e':(1,-1),'roda_f_d':(-1,-1),'roda_t_e':(1,1),'roda_t_d':(-1,1)}.items():
    I=np.where(Gi==nomes.index(r))[0]; c=P[I].mean(0); al=[j for j in np.argsort(np.linalg.norm(P-(c-[x*.22,0,-.12]),axis=1))[:400] if nomes[Gi[j]].startswith(('v_','chassi','carroceria'))][:14]; I=I[np.argsort(np.linalg.norm(P[I]-(c-[x*.09,0,0]),axis=1))[:8]]
    for i in I:
        for j in al: par(i,j,5200,.8,2,ey=.03)
# torre do amortecedor: o pneu segura a frente em pe
TORRE=np.where([nomes[g].startswith('v_long_c') for g in Gi])[0]
for r,s in(('roda_f_e',1),('roda_f_d',-1)):
    I=np.where(Gi==nomes.index(r))[0]; c=P[I].mean(0); I=I[np.argsort(np.linalg.norm(P[I]-(c-[s*.09,0,0]),axis=1))[:8]]; al=TORRE[np.argsort(np.linalg.norm(P[TORRE]-[s*abs(c[0]),c[1],.75],axis=1))[:8]]
    for i in I:
        for j in al: par(i,j,1500,.8,2,ey=.03)
    # bandeja: a roda nao anda a vontade para tras
    B_=np.where([nomes[g].startswith(('v_sol','v_fogo')) for g in Gi])[0]; al=B_[np.argsort(np.linalg.norm(P[B_]-[s*(abs(c[0])-.05),s_.fogo,.30],axis=1))[:10]]
    for i in I:
        for j in al: par(i,j,4200*FI['bico'],.8,2,ey=.03)
I=np.where(Gi==nomes.index('motor'))[0]
for s in(1,-1):
    al=np.argsort(np.linalg.norm(P-np.array([s*xl,s_.motor[1],.42]),axis=1)); al=[j for j in al if nomes[Gi[j]].startswith('v_long_f')][:8]; me=I[np.argsort(np.linalg.norm(P[I]-np.array([s*.3,s_.motor[1],.5]),axis=1))[:5]]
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
Tm=eh('tampa'); do_t=Tm[(P[Tm,1]<s_.t0+.12)&(abs(P[Tm,0])>.36)]; liga(do_t,eh('carroceria','v_col_t'),6,2600,.8,.30); tb=Tm[(P[Tm,2]<P[Tm,2].min()+.12)&(abs(P[Tm,0])<.16)]; liga(tb,eh('v_trav_t','v_long_t','chassi'),5,1800,.5,.45)
for q in('parachoque_f','parachoque_t'):
    I=eh(q); I=I[abs(P[I,0])<.60]; liga(I[::3],eh('v_trav_f' if q[-1]=='f' else 'v_trav_t'),3,260,.8,.32)
D={}; 
for h in H: D[(min(h[0],h[1]),max(h[0],h[1]))]=h
H=list(D.values()); 
with open(W+'/carro.bin','wb') as f:
    f.write(np.array([N,len(H)],'i4').tobytes()); f.write(P.astype('f4').tobytes()); f.write(M.astype('f4').tobytes()); f.write(Gi.astype('i4').tobytes()); f.write(np.array([(a,b,k,y,r,t) for a,b,k,y,r,t in H],dtype=[('a','i4'),('b','i4'),('k','f4'),('y','f4'),('r','f4'),('t','i4')]).tobytes())
json.dump(casos(s_),open(W+'/casos.json','w'),indent=0); np.savez(W+'/carro.npz',P=P,M=M,G=Gi,nomes=np.array(nomes),lim=[s_.fogo,s_.yf]); print('nos',N,'hastes',len(H),'massa',M.sum().round(),'massa min',M.min().round(3),'centro',(P*M[:,None]).sum(0)/M.sum())
