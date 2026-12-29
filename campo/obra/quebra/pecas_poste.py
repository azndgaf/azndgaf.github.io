# Monta o poste inteiro em peças separadas e guarda em /tmp/q/pecas.blend (+ cordas.pkl). Tudo na posição de inteiro; os estados vêm depois.
import sys,pickle,re; from concreto import *; import ajuda,base
SAI=sys.argv[1] if len(sys.argv)>1 else '/tmp/q/'; comeca(); GR={}   # nome da peça -> objetos
i=FONTE.index("H=9.2"); j=FONTE.index("Z=passo("); exec(FONTE[FONTE.index('CON=mat'):i]); exec(FONTE[i:j]); P_,tab=malha_pele(LASCA,pele)
def suja(v):
    o=np.ones((len(v),3))
    for k,(x,y,z) in enumerate(v):
        s=1-(.05+.30*max(0,min(1,(.5-z)/.5)))*(.5+.5*noise.noise(V((x*9,y*9,z*9)))); c=V((s,s*.985,s*.96))
        a=math.atan2(y,x); f=0
        if z<3.3:
            fundo=raio(z)-math.hypot(x,y)
            for la,lz,lr,lf in LASCA:
                d=abs(a-la)*.15; w=lz-z
                if fundo>.006 and abs(w)<lr*1.3 and d<.09: f=max(f,.45*max(0,noise.noise(V((x,y,z))*70)+.45))
                if w>0: f=max(f,max(0,1-d/(.030+.016*noise.noise(V((z*7,la,0)))))*max(0,1-w/.62)*min(1,w/(lr*.5))*(.55+.6*max(0,noise.noise(V((a*38,z*1.6,la)))+.25)))
            for q in(.20,1.13,2.42):
                w=q-z
                if 0<w<.35: f=max(f,.38*(1-w/.35)*max(0,noise.noise(V((a*24,q,5)))+.05)*2)
        g=.72+.28*max(0,min(1,1-1.5*max(0,noise.noise(V((a*9,z*.35,2)))+.05))); c=c*g; f=min(1,f); o[k]=c*(1-f)+V((c.x*.62,c.y*.27,c.z*.10))*f
    return o
pcs,an,seg,z1,z2=monta(pele,tab,suja)
passo_=lambda a,b,f,g,perto:passo(a,b,f,g,perto)
A=passo(-pi,pi,.0034/.155,.05,lambda a:any(abs(a-q[0])<.50 for q in LASCA))[:-1]; ZL=lambda a,b:passo(a,b,.0034,.02,lambda z:any(abs(z-q[1])<q[2]*.95+.01 for q in LASCA)); AR=[-pi+2*pi*k/40 for k in range(40)]
t,m,p=pcs['toco'],pcs['tronco'],pcs['ponta']; low=lambda x:min(x,key=lambda q:q[0]); up=lambda x:max(x,key=lambda q:q[0])
# toco: do chão até a zona; tronco: entre as zonas; ponta: até o topo
seg('toco',[-.30]+ZL(0,.247),A,'pele',[(an(t,'pele',False)[0],-1)]); seg('toco',[-.30,.10,.247],AR,'oco',[(an(t,'oco',False)[0],-1)])
ap=an(m,'pele',True); bp=an(m,'pele',False); seg('tronco',ZL(.934,3.405),A,'pele',[(max(ap,key=lambda q:-abs(q[0]-.92)),0),(max(bp,key=lambda q:-abs(q[0]-3.42)),-1)])
ap=an(m,'oco',True); bp=an(m,'oco',False); seg('tronco',[.934,1.8,2.7,3.405],AR,'oco',[(max(ap,key=lambda q:-abs(q[0]-.92)),0),(max(bp,key=lambda q:-abs(q[0]-3.42)),-1)])
A2=[-pi+2*pi*k/90 for k in range(90)]; b,na,nz=seg('ponta',[3.996+(9.2-3.996)*k/60 for k in range(61)],A2,'pele',[(an(p,'pele',True)[0],0)]); seg('ponta',[3.996,5,7,9.1],AR,'oco',[(an(p,'oco',True)[0],0)]); p.f.append(tuple(b+(nz-1)*na+k for k in range(na))); p.m.append('concreto')
def mtex(n,arq):
    a=bpy.data.materials.new(n); a.use_nodes=True; t=a.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; I=[]
    for k in('cor','normal','orm'): x=N.new('ShaderNodeTexImage'); x.image=bpy.data.images.load(f'{AQ}/tex/{arq}_{k}.jpg',check_existing=True); x.image.colorspace_settings.name='sRGB' if k=='cor' else 'Non-Color'; I.append(x.outputs[0])
    vc=N.new('ShaderNodeVertexColor'); vc.layer_name='uso'; m=N.new('ShaderNodeMix'); m.data_type='RGBA'; m.blend_type='MULTIPLY'; m.inputs[0].default_value=1; L.new(I[0],m.inputs[6]); L.new(vc.outputs[0],m.inputs[7]); L.new(m.outputs[2],p.inputs['Base Color']); nm=N.new('ShaderNodeNormalMap'); nm.uv_map='metros'; L.new(I[1],nm.inputs['Color']); L.new(nm.outputs[0],p.inputs['Normal']); s=N.new('ShaderNodeSeparateColor'); L.new(I[2],s.inputs[0]); L.new(s.outputs[1],p.inputs['Roughness']); L.new(s.outputs[2],p.inputs['Metallic']); return a
MT_={'concreto':mtex('concreto_poste','T_concreto_poste'),'concreto_quebrado':mtex('concreto_quebrado','T_concreto_quebrado')}
def faz(nome,p):
    v=np.concatenate(p.v); c=np.concatenate(p.c); me=bpy.data.meshes.new(nome); me.from_pydata(v.tolist(),[],p.f); ns=['concreto','concreto_quebrado']; [me.materials.append(MT_[q]) for q in ns]; me.polygons.foreach_set('material_index',[ns.index(q) for q in p.m]); me.polygons.foreach_set('use_smooth',[True]*len(p.f)); me.update()
    L=np.zeros(len(me.loops),'i4'); me.loops.foreach_get('vertex_index',L); st=np.zeros(len(p.f),'i4'); me.polygons.foreach_get('loop_start',st); nt=np.zeros(len(p.f),'i4'); me.polygons.foreach_get('loop_total',nt); fi=np.repeat(np.arange(len(p.f)),nt); fn=np.zeros(len(p.f)*3); me.polygons.foreach_get('normal',fn); fn=fn.reshape(-1,3); q=np.array([k=='concreto_quebrado' for k in p.m])[fi]; co=v[L]; uv=np.zeros((len(L),2)); ax=np.abs(fn).argmax(1)[fi]; idx=np.array([(1,2),(0,2),(0,1)])[ax]; k=np.arange(len(L)); uv[:,0]=co[k,idx[:,0]]/.5; uv[:,1]=co[k,idx[:,1]]/.5
    a=np.arctan2(co[:,1],co[:,0])/(2*pi); a0=a[st][fi]; a=a-np.round(a-a0); uv[~q,0]=a[~q]; uv[~q,1]=co[~q,2]; me.uv_layers.new(name='metros').data.foreach_set('uv',uv.ravel()); ca=me.color_attributes.new('uso','BYTE_COLOR','POINT'); ca.data.foreach_set('color',np.c_[np.clip(c,0,1),np.ones(len(c))].ravel()); me.color_attributes.active_color=ca
    o=bpy.data.objects.new(nome,me); bpy.context.scene.collection.objects.link(o); return o
CONC={n:faz(n,p) for n,p in pcs.items()}
alt={}   # altura da quebra perto de cada ferro
for nome,x,f in(('toco',z1[1],max),('tronco_a',z1[2],min),('tronco_b',z2[1],max),('ponta',z2[2],min)):
    v=x['quebra'][0]; alt[nome]=[float(f(v[np.hypot(v[:,0]-FERROS[k][0](v[:,2]),v[:,1]-FERROS[k][1](v[:,2]))<.014,2])) for k in range(NF)]
# ---- o resto: papel, fita, conduíte, luminária (perto/poste.py)
n0=len(G); src=FONTE[FONTE.index("random.seed(3)\nfor _ in range(240)"):FONTE.index("o=fim('poste'")]; src=src.replace("z=random.uniform(.12,3.0)","z=random.uniform(.93,3.0)").replace("tubo([V((math.cos(CA)*(raio(z)+.021),math.sin(CA)*(raio(z)+.021),z)) for z in(0,1,2,3,4.5)],.0165,PVC,20)","None")
zK=src.index("tubo(curva([(0,-.10,8.5)"); zSRC=src; zn=len(G); exec(zSRC[:zK]); feitos=G[zn:]; zn=len(G); exec(zSRC[zK:]); GR['luminaria']=G[zn:]
for o in feitos: z=sum(v.co.z for v in o.data.vertices)/len(o.data.vertices); GR.setdefault('toco' if z<.6 else 'tronco' if z<3.7 else 'ponta',[]).append(o)
def eletro(z0,z1,q0,q1,nome):   # conduíte partido: cano oco, dente igual dos dois lados
    n=36; vs=[]; Z=list(np.linspace(z0,z0+.05,12))+list(np.linspace(z0+.06,z1-.06,14))+list(np.linspace(z1-.05,z1,12)); den=lambda k,s:.012*math.sin(k*2*pi/n*2+s)+.007*math.sin(k*2*pi/n*5+s*2)+.004*((k*7)%5-2)/2
    for r_ in(.0165,.0138):
        for i,z in enumerate(Z):
            for k in range(n): zz=z+(den(k,z0)*(1-i/11) if q0 and i<12 else den(k,z1)*(1-(len(Z)-1-i)/11) if q1 and i>=len(Z)-12 else 0); a=2*pi*k/n; e=raio(z)+.021; vs.append((math.cos(CA)*e+math.cos(a)*r_,math.sin(CA)*e+math.sin(a)*r_,zz))
    m=len(Z)*n; fs=[((i*n+k),(i*n+(k+1)%n),((i+1)*n+(k+1)%n),((i+1)*n+k)) for i in range(len(Z)-1) for k in range(n)]; fs+=[tuple(q+m for q in f[::-1]) for f in fs]+[(e*n+k,e*n+(k+1)%n,m+e*n+(k+1)%n,m+e*n+k)[::1 if e else -1] for e in(0,len(Z)-1) for k in range(n)]; GR.setdefault(nome,[]).append(obj('conduite',vs,fs,PVC))
eletro(0,.62,0,1,'toco'); eletro(.62,3.70,1,1,'tronco'); eletro(3.70,4.5,1,0,'ponta')
# ---- o alto (perto/poste_alto.py), separado por peça; o que é corda fica anotado para cair de verdade
S=open(PT+'poste_alto.py').read(); S=S[S.index('FIO=mat('):S.index('from collections import Counter')]; S=S.replace('comeca();','')
CORDA=[]; _tubo=tubo; pendente=None
def tubo(P,r,m,n=14,fecha=False,nome='tubo'):
    o=_tubo(P,r,m,n,fecha,nome)
    if pendente is not None and not fecha and len(P)>6: CORDA.append(dict(o=o,P=[tuple(q) for q in P],r=r if not hasattr(r,'__len__') else max(r),m=m.name,n=n,tipo=pendente))
    return o
CORTES=[('cruzeta_alta',"# ---------- média tensão"),('cruzeta_chaves',"# ---------- chaves fus"),('trafo',"# ---------- transformador"),('suporte',"for z in(TZ+.22,TZ-.22):"),('armacao',"# ---------- rede baixa"),('ganchos',"# ---------- telefonia"),('miudeza',"def perto(i,x)"),('caixa',"# caixa de atendimento"),('caixa',"for i in range(8):\n    q=CX"),('miudeza',"# fio que cruza"),('terra',"# fio terra descendo"),('pipa',"# pipa enroscada")]
ps=[S.index(c) for _,c in CORTES]+[len(S)]; random.seed(31); VAO=35.; exec(S[:ps[0]])
def marca(q):
    global pendente; pendente=q
_cb=cabo
def cabo(P,r,m,n=7,k=8,torce=0): marca('cabo'); o=_cb(P,r,m,n,k); marca(None); return o
for zNOME,zA,zB in[(c[0],a,b) for c,a,b in zip(CORTES,ps,ps[1:])]:
    zN=len(G); zT=S[zA:zB].replace("    tubo(P,r,m,7)\n    for a in NO:","    marca('rolo'); tubo(P,r,m,7); marca(None)\n    for a in NO:").replace("tubo(curva([V((.13,TY","marca('terra'); tubo(curva([V((.13,TY"); exec(zT); marca(None); GR.setdefault(zNOME,[]).extend(G[zN:])
nomeia={o.name for o in G}; cn={c['o'].name:c for c in CORDA}; print({k:len(v) for k,v in GR.items()},'cordas',len(CORDA))
dep=bpy.context.evaluated_depsgraph_get(); bpy.context.view_layer.update(); dep=bpy.context.evaluated_depsgraph_get()
for k,os_ in GR.items():
    for i,o in enumerate(os_):
        if o.modifiers: me=bpy.data.meshes.new_from_object(o.evaluated_get(dep)); o.modifiers.clear(); o.data=me
_t=GR['trafo']; _m=[o for o in _t if o.name not in cn and sum(v.co.y for v in o.data.vertices)/len(o.data.vertices)<.15]; GR['trafo']=[o for o in _t if o not in _m]; GR['miudeza']+=_m; print('caixinhas do fio',len(_m))   # conector mora no fio, não no transformador
for k,os_ in GR.items():
    soltos=[o for o in os_ if o.name in cn or k in('miudeza','pipa')]; firmes=[o for o in os_ if o not in soltos]
    for i,o in enumerate(soltos):
        novo=f'{k}__{i:03d}'
        if o.name in cn: cn[o.name]['nome']=novo
        o.name=novo
    if firmes:
        for q in bpy.context.selected_objects: q.select_set(False)
        for o in firmes: o.select_set(True)
        bpy.context.view_layer.objects.active=firmes[0]; bpy.ops.object.join(); bpy.context.view_layer.objects.active.name='g_'+k
for c in CORDA: c.pop('o'); c.setdefault('nome',None)
XS=np.unique(np.round(np.r_[np.arange(-4,4.001,.05),np.arange(4,12,.16),-np.arange(4,12,.16),np.linspace(12,35,50),-np.linspace(12,35,50)],3)); lim=lambda x:min(max(x,-34.999),34.999)
tel=[[tuple(perto(i,lim(x))) for x in XS] for i in range(len(TEL))]; par_=lambda y,z,f:[(x,y,z-4*f*(abs(x)/VAO)*(1-abs(x)/VAO)) for x in XS]
mt=[[(p[0]+XM,p[1],p[2]) for p in par_(y,z,.36+.02*i)] for i,(y,z) in enumerate(MT)]; bt=[par_(y-.030,z,.46+.035*i) for i,(y,z) in enumerate(BT)]
pickle.dump(dict(cordas=CORDA,XS=XS,mt=mt,bt=bt,torp=[(tuple(T[0]),tuple(T[1]),l) for T,l in((T1,.44),(T2,.36))],tel=tel,telinfo=[(q[2],q[4].name) for q in TEL],MT=MT,BT=BT,XM=XM,alt=alt),open(SAI+'poste.pkl','wb'))
bpy.ops.wm.save_as_mainfile(filepath=SAI+'pecas.blend'); print('objetos',len(bpy.data.objects))
