# Banca de jornal batida na lateral das revistas: a chapa afunda, o canto fecha, a porta salta do trilho. Formas a 20 e a 45 km/h
import sys,os,pickle; AQ=os.path.dirname(os.path.abspath(__file__)); PT=AQ+'/../perto/'; sys.path[:0]=[AQ,PT]; from ajuda import *; import numpy as np; from amassa import Modelo; from lixeira_util import junta,veste_em
SAI='/tmp/q/banca/'; os.makedirs(SAI,exist_ok=True); F=open(PT+'banca.py').read(); F=F[F.index("comeca();"):F.index("from collections import Counter")].replace("os.path.isdir(FT)","False")
F=F.replace("AQ+'/","PT+'/").replace("mat('dentro',(.30,.31,.31),.6,0,.3,gota=0)","mat('dentro',(.12,.105,.09),.75,0,.9,(.11,.045,.018),0,0,.4,2)")
# marca o grupo de cada trecho
MAR=[('casca',"comeca();"),('portas',"# portas de enrolar"),('casca',"# soleira, piso e luz por dentro"),('portas',"# cadeado\n"),('casca',"# descascado: a borda"),('portas',"for _ in range(26):   # porta"),('vitrine',"# vitrine de revista na lateral"),('adesivos',"# adesivos\n"),('casca',"# plaqueta, caixa de luz"),('jornal',"# maço de jornal"),('fim',"# fim: UV da arte")]
FZ=F; ps=[F.index(m) for _,m in MAR]+[len(F)]; GR={}
for (zN,_),zA,zB in zip(MAR,ps,ps[1:]):
    zK=len(G); exec(FZ[zA:zB],globals()); zK=0 if zA==0 else zK; GR.setdefault(zN,[]).extend(G[zK:])
dep=bpy.context.evaluated_depsgraph_get(); bpy.context.view_layer.update(); dep=bpy.context.evaluated_depsgraph_get()
for o in G:
    if o.modifiers: me=bpy.data.meshes.new_from_object(o.evaluated_get(dep)); o.modifiers.clear(); o.data=me
def cx(o): v=np.zeros(len(o.data.vertices)*3); o.data.vertices.foreach_get('co',v); return v.reshape(-1,3)
nm=lambda o:o.name.split('.')[0]; X={o.name:cx(o) for o in G}; ce={n:(x.min(0)+x.max(0))/2 for n,x in X.items()}
pe=[];pd=[];casca=list(GR['casca'])
for o in GR['portas']:
    c=ce[o.name]; t=X[o.name].max(0)-X[o.name].min(0)
    if t[0]<.05 and t[2]>1.5: casca.append(o)            # trilho e coluna do meio
    elif c[0]<-.045: pe.append(o)
    else: pd.append(o)
for o in GR['adesivos']:   # adesivo colado em porta vai com a porta
    c=ce[o.name]; (casca if abs(c[0])>1.25 or abs(c[0])<.05 else pe if c[0]<0 else pd).append(o)
cad=[o for o in pe if nm(o) in('cadeado',) or (ce[o.name][2]<.17 and abs(ce[o.name][0]+.625)<.04 and (X[o.name].max(0)-X[o.name].min(0)).max()<.09)]; pe=[o for o in pe if o not in cad]
vit=GR['vitrine']; grav=[o for o in vit if nm(o) in('revista','miolo')]; vit=[o for o in vit if o not in grav]
print({k:len(v) for k,v in dict(casca=casca,pe=pe,pd=pd,cad=cad,vit=vit,grav=grav,jornal=GR['jornal']).items()})
def modelo():
    M=Modelo(); pz=.075; ny=int(round(2*D2/pz)); nz=int(round((Z1+.03-.03)/pz)); nx=int(round(2*W2/pz)); zs=np.linspace(.03,Z1+.03,nz+1); ys=np.linspace(-D2,D2,ny+1); xs=np.linspace(-W2,W2,nx+1)
    # casca fechada: lateral esq, fundo, lateral dir e teto, com os cantos em comum
    per=[(-W2,y) for y in ys]+[(x,D2) for x in xs[1:]]+[(W2,y) for y in ys[::-1][1:]]; q=np.array([[(x,y,z) for z in zs] for x,y in per]); m=len(per); can=[0,ny,ny+nx,m-1]
    fx=np.zeros((m,len(zs)),bool); fx[[can[2],can[3]],0]=True; J=M.poe(q.reshape(-1,3),185,'casca',fx.ravel()).reshape(m,-1); M.malha(J,900,150,.012)
    te=np.array([[(x,y,Z1+.035) for y in ys] for x in xs]); T=M.poe(te.reshape(-1,3),48,'casca').reshape(nx+1,ny+1); M.malha(T,800,130,.012); M.liga(np.unique(np.r_[T[0],T[-1],T[:,-1]]),J[:,-1],3,1500,9,.13)
    tb=np.array([[(x,y,z) for z in np.linspace(CX0,Z1,5)] for x in xs for y in(-D2-.06,-D2+.13)]); B_=M.poe(tb.reshape(-1,3),30,'casca'); P=M.P(); M.liga(B_,B_,12,1400,9,.20); M.liga(B_,np.r_[T[:,0],T[:,1]],3,1200,9,.2); M.liga(B_,J[[0,m-1]].ravel(),3,1500,9,.2)
    qu=[]   # quadro de cantoneira: colunas e travessas
    for x,y in((-W2+.012,-D2+.012),(-W2+.012,D2-.012),(W2-.012,-D2+.012),(W2-.012,D2-.012),(0,-D2-.012)):
        c=np.array([(x+a,y+b,z) for z in np.linspace(.03,Z1,33) for a in(-.028,.028) for b in(-.028,.028)]); f=(c[:,2]<.05)&((x>0)|(y>0)); I=M.poe(c,13,'casca',f); M.liga(I,I,14,2300,9,.12); qu.append(I)
    piso=np.array([(x,y,.10) for x in xs[::2] for y in ys[::2]]); Pi=M.poe(piso,40,'casca',(piso[:,0]>.2)); M.liga(Pi,Pi,9,1600,9,.24); allc=np.r_[J.ravel(),T.ravel(),B_]; P=M.P()
    for I in qu: M.liga(I,allc,2,1500,9,.09)
    M.liga(J[:,1],Pi,2,1500,9,.12); M.liga(qu[0],Pi,1,2500,9,.2); M.liga(qu[4],B_,2,1500,9,.15)
    for sx,x0,x1 in((-1,-1.205,-.045),(1,.045,1.205)):   # portas de lâmina: macias de uma lâmina para outra, presas no trilho
        a=np.linspace(x0,x1,16); z=np.linspace(Z0+.02,TI,26); q=np.array([[(x,YF+.045,w) for w in z] for x in a]); g='pe' if sx<0 else 'pd'; I=M.poe(q.reshape(-1,3),15,g).reshape(16,26); M.malha(I,420,60,.012); M.malha(I[:,::25],900,400,.012) if 0 else None
        tr=np.r_[qu[0 if sx<0 else 2],qu[4]]; tr2=np.r_[tr,allc[(np.abs(P[allc][:,0])>1.2)&(P[allc][:,1]<-.75)]]; M.liga(np.r_[I[0],I[-1]],tr2,2,260,.32 if sx<0 else .9,.13); M.liga(I[:,-1],B_,3,500,.5,.16)
    return M
from amassa import *
FO={20:(.25,.0),45:(.62,.0)}; MO={}
for K,(par,_) in FO.items():
    M=modelo(); v=K/3.6; x0=-W2-.16; y0=-.12; w=.72; obs=[(x0-.12,y0-w,.42,x0-.12,y0+w,.42),(x0-.12,y0-w,.56,x0-.12,y0+w,.56),(x0-.24,y0-w+.05,.70,x0-.24,y0+w-.05,.70),(x0-.50,y0-w+.06,.80,x0-.50,y0+w-.06,.80),(x0-.95,y0-w+.06,.87,x0-.95,y0+w-.06,.87)]; ro=[.12,.12,.10,.10,.10]
    M.roda(obs,ro,(v,v*.10,0),(par+.04)/v/.775,(par+.04)/v/.775+.45,recuo=.12,dt=5e-5,rc=.045,pares=[('pe','casca',.22),('pe','pd',.3)],quadros=40,atrito=.45); MO[K]=M; pickle.dump(dict(hist=M.hist),open(SAI+f'h{K}.pkl','wb'))
OB=[]
def miuda(o,l):   # face grande não dobra: parte em pedaços de até l antes de vestir
    bm=bmesh.new(); bm.from_mesh(o.data)
    for _ in range(7):
        ed=[e for e in bm.edges if e.calc_length()>l]
        if not ed: break
        bmesh.ops.subdivide_edges(bm,edges=ed,cuts=1,use_grid_fill=True); bmesh.ops.triangulate(bm,faces=[f for f in bm.faces if len(f.verts)>4 or max(e.calc_length() for e in f.edges)>l*1.0])
    bm.to_mesh(o.data); bm.free(); o.data.update()
for nome,os_,gr in(('casca',casca,['casca']),('vitrine',vit,['casca']),('porta_e',pe,['pe']),('porta_d',pd,['pd']),('cadeado',cad,['pe']),('jornal',GR['jornal'],None)):
    if not os_: print('vazio',nome); continue
    o=junta(os_,nome); OB.append(nome)
    if gr: miuda(o,.075)
    if gr: [veste_em(o,M,gr,f'afundada_{K}',K=6,p1=M.p1) for K,M in MO.items()]
# revista: capa e miolo juntos, uma por uma
CH=[]; i=0; caps=[o.name for o in grav if nm(o)=='revista']; mio=[o.name for o in grav if nm(o)=='miolo']
for on in caps:
    o=bpy.data.objects[on]
    c=ce[o.name]; mn=min(mio,key=lambda q:np.linalg.norm(ce[q]-c)); mio.remove(mn); m=bpy.data.objects[mn]; r=junta([o,m],'revista_%02d'%i); i+=1
    n_=i-1; cai=(n_*7)%19<10; v=cx(r)
    for K,M in MO.items():   # acompanha a chapa; a 45, metade cai e fica aberta no chão
        q,_=M.veste(v,['casca'],M.p1,6)
        if K==45 and cai:
            rr=random.Random(n_*13+5); g=v.mean(0); w=v-g; th=rr.uniform(0,6.28); h=w[:,0]; h=h-h.min() if rr.random()<.5 else h.max()-h; u=w[:,1]; t=w[:,2]; l=.10; fo=.05*np.exp(-((u-.03)/.035)**2)*(1 if rr.random()<.45 else .15); xy=np.stack([u*math.cos(th)-t*math.sin(th),u*math.sin(th)+t*math.cos(th)],1); 
            for _k in range(400):
                c0=np.array([-1.55-abs(rr.gauss(0,.55)),-.1+rr.gauss(0,.75)])
                if all(np.linalg.norm(c0-z)>.31 for z in CH): break
            CH.append(c0); q=np.c_[xy+c0,.0015+h+fo]
        (r.shape_key_add(name='Basis') if not r.data.shape_keys else 0); k=r.shape_key_add(name=f'afundada_{K}'); k.data.foreach_set('co',q.ravel()); k.value=0
bpy.ops.wm.save_as_mainfile(filepath=SAI+'b.blend'); print('ok')
