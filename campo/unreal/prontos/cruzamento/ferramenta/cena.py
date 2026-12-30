# Material (o mesmo do asfalto.hlsl) e cena de prova no Blender. Blender: X = x, Y = -z, Z = y
import bpy,sys,os,math,numpy as np; from planta import *; AQ=os.path.dirname(os.path.abspath(__file__)); S=os.path.abspath(AQ+'/..'); UN=os.path.abspath(AQ+'/../../..'); MT=UN+'/exporta/materiais/'
NOMES=('oeste','leste')
class K:      # nós escritos como conta
    def __init__(s,nome): s.m=bpy.data.materials.new(nome); s.m.use_nodes=True; s.t=s.m.node_tree; s.t.nodes.clear(); s.o=s.n('ShaderNodeOutputMaterial'); s.b=s.n('ShaderNodeBsdfPrincipled'); s.l(s.b.outputs[0],s.o.inputs[0]); s.P=s.n('ShaderNodeNewGeometry').outputs['Position']
    def n(s,k,**p): x=s.t.nodes.new(k); [setattr(x,a,b) for a,b in p.items()]; return x
    def l(s,a,b): s.t.links.new(a,b)
    def p(s,k,v): s.l(v,k) if isinstance(v,bpy.types.NodeSocket) else setattr(k,'default_value',v)
    def M(s,op,*a): x=s.n('ShaderNodeMath',operation=op); [s.p(x.inputs[i],v) for i,v in enumerate(a)]; return x.outputs[0]
    def V(s,op,*a): x=s.n('ShaderNodeVectorMath',operation=op); [s.p(x.inputs[i],v) for i,v in enumerate(a)]; return x.outputs[0]
    def esc(s,v,k): x=s.n('ShaderNodeVectorMath',operation='SCALE'); s.p(x.inputs[0],v); s.p(x.inputs['Scale'],k); return x.outputs[0]
    ad=lambda s,*a:a[0] if len(a)==1 else s.M('ADD',a[0],s.ad(*a[1:])); mu=lambda s,*a:a[0] if len(a)==1 else s.M('MULTIPLY',a[0],s.mu(*a[1:])); su=lambda s,a,b:s.M('SUBTRACT',a,b); um=lambda s,a:s.M('SUBTRACT',1.,a)
    def mix(s,a,b,t): return s.V('ADD',s.esc(a,s.um(t)),s.esc(b,t))
    def mf(s,a,b,t): return s.ad(s.mu(a,s.um(t)),s.mu(b,t))
    def ss(s,a,b,x): r=s.n('ShaderNodeMapRange',interpolation_type='SMOOTHSTEP'); s.p(r.inputs[0],x); s.p(r.inputs[1],a); s.p(r.inputs[2],b); return r.outputs[0]
    def img(s,f,uv,cor=False,ext='REPEAT',cub=False): x=s.n('ShaderNodeTexImage'); x.image=bpy.data.images.load(f,check_existing=True); x.image.colorspace_settings.name='sRGB' if cor else 'Non-Color'; x.extension=ext; x.interpolation='Cubic' if cub else 'Linear'; s.l(uv,x.inputs[0]); return x.outputs[0]
    def rot(s,v,g): x=s.n('ShaderNodeVectorRotate',rotation_type='Z_AXIS'); s.p(x.inputs[0],v); x.inputs['Angle'].default_value=math.radians(g); return x.outputs[0]
    def sep(s,v): x=s.n('ShaderNodeSeparateXYZ'); s.l(v,x.inputs[0]); return x.outputs
    def com(s,x,y,z=0.): c=s.n('ShaderNodeCombineXYZ'); [s.p(c.inputs[i],v) for i,v in enumerate((x,y,z))]; return c.outputs[0]
    dec=lambda s,x:s.V('SUBTRACT',s.esc(x,2.),(1,1,1))
    def var(s,m,c,d=(0,0)): return s.sep(s.img(MT+'M_variacao.png',s.V('ADD',s.esc(s.P,1/m),(*d,0))))[c]
    def duas(s,arq,met,gira,desl,t,cor=False,sufs=('cor','normal','orm','altura')):      # duas leituras da mesma textura, trocadas por mancha
        A=s.esc(s.P,1/met); B=s.V('ADD',s.esc(s.rot(s.P,gira),1/met),(*desl,0)); I=lambda q,c=False:(s.img(f'{MT}T_{arq}_{q}.jpg',A,c),s.img(f'{MT}T_{arq}_{q}.jpg',B,c)); a,b=I('normal'); return s.mix(*I('cor',True),t),s.mix(s.dec(a),s.rot(s.dec(b),-gira),t),s.sep(s.mix(*I('orm'),t))[1],s.sep(s.mix(*I('altura'),t))[0]
def pingo(k,n,a,forca):      # anel de pingo onde há água
    P=k.P; f=lambda m,g,c:k.V('MULTIPLY',k.V('ADD',k.V('FRACTION',k.esc(k.rot(P,g),1/m)),(*c,0)),(.25,.25,0)); CH=S+'/../chuva/T_pingo_normal_4x4.png'; q=k.V('ADD',k.dec(k.img(CH,f(1.,0,(1,2)))),k.dec(k.img(CH,f(1.4,37,(3,1))))); return k.V('ADD',n,k.esc(k.V('MULTIPLY',q,(1,1,0)),k.mu(a,forca)))
def asfalto(chuva,lado):
    X0=QX[lado]; k=K('asfalto_'+NOMES[lado]); s=k; x,y,_=k.sep(k.P); uv=k.com(k.M('DIVIDE',k.su(x,X0),LADO),k.M('DIVIDE',k.ad(y,-(-(Z0+LADO))),LADO)); L=lambda f:k.sep(k.img(f'{S}/M_cruz_{NOMES[lado]}_{f}.png',uv,cub=True)); ti,da,tr,ag=L('tinta'),L('dano'),L('trato'),L('agua')
    v3=k.var(.9,1); v4=k.var(.37,0,(.3,.1)); v2=k.var(9.3,1); v5=k.var(2.7,1,(.6,.2)); dist=k.n('ShaderNodeCameraData').outputs['View Distance']; f=k.um(k.ss(6.,11.,dist))
    cA,nA,rA,hA=k.duas('asfalto_velho',4.,37,(.37,.61),k.ss(.45,.55,v2)); cB,nB,rB,hB=k.duas('brita_detalhe',1.,53,(.37,.61),k.ss(.46,.54,k.var(3.1,1))); hb=k.mf(hA,hB,f)
    c=k.mix(cA,k.mix(cA,cB,.80),f); n=k.mix(nA,k.V('ADD',k.V('MULTIPLY',nA,(.5,.5,0)),nB),f); r=k.mf(rA,rB,f); H=k.mu(hb,.0)
    tom=k.mu(k.mf(.30,1.34,tr[2]),k.mf(.80,1.16,k.var(17.,1))); c=k.esc(c,tom); alto=k.ss(.48,.74,hb); po=k.mu(tr[0],alto); c=k.mix(c,k.V('ADD',k.esc(c,1.15),(.010,.0098,.0095)),k.mu(po,.70)); c=k.esc(c,k.mf(1.,.62,k.mu(tr[0],k.um(alto)))); r=k.su(r,k.mu(.17,tr[0]))      # o pneu lustra o topo da pedra e enche o fundo de borracha
    # remendo
    dR=k.mu(k.su(da[2],.5),.16); hp=k.sep(k.img(MT+'T_brita_detalhe_altura.jpg',k.esc(k.rot(k.P,17),1/.62)))[0]; np_=k.rot(k.dec(k.img(MT+'T_brita_detalhe_normal.jpg',k.esc(k.rot(k.P,17),1/.62))),-17); q=k.ss(-.003,.003,k.ad(dR,k.mu(.014,k.su(hb,.5)))); cr=k.esc((.046,.0445,.043),k.mu(k.mf(.34,1.55,tr[2]),k.mf(.55,1.45,hp))); c=k.mix(c,cr,k.mu(q,.93)); n=k.mix(n,k.V('MULTIPLY',np_,(.75,.75,1)),q); r=k.mf(r,k.mf(.62,.82,tr[2]),q); hb2=k.mf(hb,hp,q)
    bd=k.mu(k.M('EXPONENT',k.mu(-1.,k.M('POWER',k.M('DIVIDE',k.ad(dR,.006),.016),2.))),k.ss(.36,.56,v3)); c=k.mix(c,(.011,.0105,.011),k.mu(bd,.85)); r=k.mf(r,.42,bd)      # cordão de piche na emenda do remendo
    # piche que selou a trinca
    dP=k.mu(k.um(da[1]),.10); pi=k.ss(.004,-.004,k.su(dP,k.ad(.016,k.mu(.028,k.su(v4,.35)),k.mu(-.016,k.su(hb2,.5))))); c=k.mix(c,(.0125,.012,.0128),k.mu(pi,.92)); r=k.mf(r,k.mf(.34,.52,v3),pi); n=k.mix(n,k.V('MULTIPLY',n,(.35,.35,1)),pi)
    # tinta
    d=lambda i:k.mu(k.su(ti[i],.5),.16); gasto=k.ad(.17,k.mu(.62,tr[0]),k.mu(.75,k.su(v3,.5)),k.mu(.55,k.su(v5,.5)))
    def pinta(i,extra,cc,suja):
        fica=k.ss(-.16,.16,k.su(k.mu(1.05,k.um(k.ad(gasto,extra))),k.mu(.80,hb2))); m=k.mu(k.ss(-.0015,.0020,k.su(d(i),k.mu(.007,hb2))),fica); return m,k.mix(cc,k.V('MULTIPLY',cc,(.42,.41,.40)),k.M('MINIMUM',k.ad(k.mu(.55,tr[0]),k.mu(suja,v4)),1.))
    mv,cv_=pinta(2,.30,(.235,.066,.046),.8); my,cy_=pinta(1,.04,(.560,.330,.030),.45); mw,cw=pinta(0,0.,(.600,.590,.550),.45)
    for m,cc in((mv,cv_),(my,cy_),(mw,cw)): c=k.mix(c,k.esc(cc,k.mf(.86,1.10,hb2)),m)
    tt=k.M('MAXIMUM',mw,k.M('MAXIMUM',my,mv)); r=k.mf(r,.58,tt); n=k.mix(n,k.V('MULTIPLY',n,(.55,.55,1)),tt)
    # óleo e trinca por cima de tudo
    ol=k.ss(.18,.75,k.ad(tr[1],k.mu(.5,k.su(v4,.5),tr[1]),k.mu(.20,k.su(.5,hb2),tr[1]))); c=k.mix(c,k.V('ADD',k.esc(c,.16),(.006,.0055,.005)),k.mu(ol,.86)); r=k.mf(r,.36,k.mu(ol,.8))
    dT=k.mu(k.um(da[0]),.06); lar=k.mu(k.ad(.0025,k.mu(.0085,k.ss(.25,.80,v3))),1.); dt=k.ad(dT,k.mu(.0045,k.su(hb2,.5))); fr=k.um(k.ss(k.mu(lar,.45),lar,dt)); fr=k.mu(fr,k.ss(.10,.30,v5)); hal=k.um(k.ss(0.,.028,dT)); c=k.esc(c,k.mf(1.,.55,k.mu(hal,k.mf(.4,1.,v4)))); c=k.mix(c,(.0045,.004,.0035),k.mu(fr,.93)); r=k.mf(r,.9,fr)
    H=k.ad(k.mu(fr,-.0075),k.mu(tt,.0012),k.mu(pi,-.0015),k.mu(q,.0008),k.mu(bd,.0010)); a=None
    if chuva:
        pp=k.ad(.5,k.mu(.72,k.su(k.ad(k.sep(k.img(MT+'M_poca.jpg',k.esc(k.P,1/12.)))[0],k.sep(k.img(MT+'M_poca.jpg',k.esc(k.rot(k.P,37),1/17.3)))[0]),1.))); a=k.ss(.42,.72,k.ad(k.mu(.95,ag[0]),k.mu(.55,k.su(pp,.5)),k.mu(.20,k.su(.5,hb2)),k.mu(.45,fr),k.mu(-.18,tt)))
        c=k.esc(c,k.mf(k.mf(.50,.66,tt),.42,a)); r=k.M('MAXIMUM',k.mu(r,k.mf(.17,.42,tt)),.09); n=k.V('MULTIPLY',n,k.com(k.mf(2.2,1.2,tt),k.mf(2.2,1.2,tt),1.)); n=k.mix(n,(0,0,1),k.mu(a,.97)); n=pingo(k,n,k.ad(.05,k.mu(.5,a)),1.); r=k.mf(r,.035,a); H=k.mu(H,k.um(k.mu(a,.9)))
    bu=k.n('ShaderNodeBump'); bu.inputs['Distance'].default_value=1.; k.l(H,bu.inputs['Height']); k.l(k.V('NORMALIZE',n),bu.inputs['Normal']); k.l(bu.outputs[0],k.b.inputs['Normal']); k.l(c,k.b.inputs['Base Color']); k.l(k.M('MINIMUM',r,1.),k.b.inputs['Roughness']); return k.m
def calcada(chuva,lado,ciclo=False):      # concreto da Paulista; no canteiro, o mesmo com a tinta vermelha por cima
    X0=QX[lado]; k=K(('ciclovia_' if ciclo else 'calcada_')+NOMES[lado]); x,y,_=k.sep(k.P); uv=k.com(k.M('DIVIDE',k.su(x,X0),LADO),k.M('DIVIDE',k.ad(y,Z0+LADO),LADO)); L=lambda f:k.sep(k.img(f'{S}/M_cruz_{NOMES[lado]}_piso_{f}.png',uv,cub=True)); a_,b_,c_=L('a'),L('b'),L('c'); pe=L('d')[0]
    v3=k.var(.9,1); v4=k.var(.37,0,(.3,.1)); v5=k.var(2.7,1,(.6,.2)); t=k.ss(.45,.55,k.var(7.1,1)); A=k.esc(k.P,.5); B=k.V('ADD',k.esc(k.rot(k.P,37),.5),(.37,.61,0)); I=lambda q,c=False:(k.img(f'{S}/T_cruz_concreto_{q}.jpg',A,c),k.img(f'{S}/T_cruz_concreto_{q}.jpg',B,c)); n1,n2=I('normal'); c=k.mix(*I('cor',True),t); n=k.mix(k.dec(n1),k.rot(k.dec(n2),-37),t); r=k.sep(k.mix(*I('orm'),t))[1]; hb=k.sep(k.mix(*I('altura'),t))[0]
    tom,dJ,ma=a_[2],k.M('ABSOLUTE',k.mu(k.su(a_[0],.5),.16)),b_[1]; dR=k.mu(k.su(a_[1],.5),.16); dT=k.mu(k.um(b_[2]),.06); ag=b_[0]; dD=k.M('ABSOLUTE',k.mu(k.su(c_[2],.5),.16)); dY=k.mu(k.su(c_[1],.5),.16); dW=k.mu(k.su(c_[0],.5),.16)
    c=k.esc(c,k.mu(k.mf(.62,1.34,tom),k.mf(.82,1.14,k.var(17.,1)))); c=k.mix(c,k.V('MULTIPLY',c,(.70,.685,.66)),k.mu(k.ss(.42,.80,k.ad(k.mu(.6,v5),k.mu(.4,v4))),k.mf(.9,.35,pe))); r=k.su(r,k.mu(.12,pe))
    bR=k.mu(k.M('EXPONENT',k.mu(-1.,k.M('POWER',k.M('DIVIDE',dR,.0045),2.))),k.ss(.30,.5,v4)); c=k.esc(c,k.um(k.mu(.55,bR)))      # risca em volta do remendo
    H=k.ad(k.mu(bR,-.0022),0.); tt=0.
    if ciclo:
        ga=k.ad(.13,k.mu(.70,pe),k.mu(.85,k.su(v3,.5)),k.mu(.75,k.su(v5,.5)))
        def pinta(cc,m0,ex,cc0,suja): fica=k.ss(-.13,.13,k.su(k.mu(1.05,k.um(k.ad(ga,ex))),k.mu(.75,hb))); m=k.mu(m0,fica); return m,k.mix(cc,k.V('MULTIPLY',cc,(.50,.49,.48)),k.M('MINIMUM',k.ad(k.mu(.40,pe),k.mu(suja,v4)),1.))
        d3=lambda d:k.ss(-.0015,.0020,k.su(d,k.mu(.004,hb))); m,cc=pinta(k.mix((.205,.062,.045),(.305,.160,.125),k.mu(.85,k.ss(.15,.95,v5))),1.,-.06,0,.75); c=k.mix(c,k.esc(cc,k.mf(.84,1.12,hb)),m); tt=m
        for d,cc0 in((dY,(.52,.315,.045)),(dW,(.58,.57,.53))): m,cc=pinta(cc0,d3(d),.02,0,.5); c=k.mix(c,k.esc(cc,k.mf(.86,1.10,hb)),m); tt=k.M('MAXIMUM',tt,m)
        r=k.mf(r,.60,tt); n=k.mix(n,k.V('MULTIPLY',n,(.7,.7,1)),tt)
    lj=k.ad(.0040,k.mu(.0012,k.su(v4,.5)),k.mu(.0022,k.su(hb,.5))); fj=k.um(k.ss(k.mu(lj,.7),k.mu(lj,1.35),dJ)); hj=k.um(k.ss(.002,.045,dJ)); c=k.esc(c,k.mf(1.,.50,k.mu(hj,k.mf(.45,1.,v3)))); terra=k.mix((.020,.017,.014),(.075,.060,.044),k.ss(.35,.7,v3)); c=k.mix(c,terra,k.mu(fj,.94)); r=k.mf(r,.95,fj); H=k.ad(H,k.mu(fj,-.0035))      # junta serrada, com terra dentro
    pi=k.um(k.ss(.0085,.0110,k.ad(dD,k.mu(.006,k.su(v4,.5)),k.mu(.003,k.su(hb,.5))))); c=k.mix(c,(.014,.0135,.0135),k.mu(pi,.95)); r=k.mf(r,k.mf(.42,.62,v3),pi); H=k.ad(H,k.mu(pi,.0022)); n=k.mix(n,k.V('MULTIPLY',n,(.3,.3,1)),pi)      # dilatação com mástique
    lar=k.ad(.0008,k.mu(.0040,k.ss(.25,.85,v3))); dt=k.ad(dT,k.mu(.0022,k.su(hb,.5))); fr=k.mu(k.um(k.ss(k.mu(lar,.5),k.mu(lar,1.2),dt)),k.ss(.12,.34,v5)); c=k.esc(c,k.mf(1.,.72,k.mu(k.um(k.ss(0.,.016,dT)),v4))); c=k.mix(c,(.012,.010,.009),k.mu(fr,.92)); H=k.ad(H,k.mu(fr,-.004))
    mm=k.ss(.22,.70,k.ad(ma,k.mu(.35,k.su(v4,.5),ma))); c=k.mix(c,k.V('MULTIPLY',c,(.34,.31,.27)),k.mu(mm,.85)); r=k.mf(r,.52,k.mu(mm,.7))
    if chuva:
        pp=k.ad(.5,k.mu(.72,k.su(k.ad(k.sep(k.img(MT+'M_poca.jpg',k.esc(k.P,1/12.)))[0],k.sep(k.img(MT+'M_poca.jpg',k.esc(k.rot(k.P,37),1/17.3)))[0]),1.))); a=k.ss(.44,.70,k.ad(k.mu(.95,ag),k.mu(.50,k.su(pp,.5)),k.mu(.16,k.su(.5,hb)),k.mu(.40,k.M('MAXIMUM',fr,fj)))); c=k.esc(c,k.mf(.52,.44,a)); r=k.M('MAXIMUM',k.mu(r,k.mf(.30,.42,tt) if ciclo else .30),.12); n=k.V('MULTIPLY',n,(1.5,1.5,1)); n=k.mix(n,(0,0,1),k.mu(a,.97)); n=pingo(k,n,k.ad(.05,k.mu(.5,a)),1.); r=k.mf(r,.035,a); H=k.mu(H,k.um(k.mu(a,.9)))
    bu=k.n('ShaderNodeBump'); bu.inputs['Distance'].default_value=1.; k.l(H,bu.inputs['Height']); k.l(k.V('NORMALIZE',n),bu.inputs['Normal']); k.l(bu.outputs[0],k.b.inputs['Normal']); k.l(c,k.b.inputs['Base Color']); k.l(k.M('MINIMUM',r,1.),k.b.inputs['Roughness']); return k.m
def liso(nome,cor,r=.6,m=0,em=0):
    k=K(nome); k.b.inputs['Base Color'].default_value=(*cor,1); k.b.inputs['Roughness'].default_value=r; k.b.inputs['Metallic'].default_value=m
    if em: k.b.inputs['Emission Color'].default_value=(*cor,1); k.b.inputs['Emission Strength'].default_value=em
    return k.m
def faz(nome,V,F,mat,uv=None,N=None):      # V já no Blender
    m=bpy.data.meshes.new(nome); V=np.asarray(V,f4); F=np.asarray(F,np.int32); q=F.shape[1]; m.vertices.add(len(V)); m.vertices.foreach_set('co',V.ravel()); m.loops.add(F.size); m.loops.foreach_set('vertex_index',F.ravel()); m.polygons.add(len(F)); m.polygons.foreach_set('loop_start',np.arange(0,F.size,q,dtype=np.int32)); m.update(calc_edges=True); m.polygons.foreach_set('use_smooth',np.ones(len(F),bool))
    if uv is not None: u=m.uv_layers.new(name='UVMap'); u.data.foreach_set('uv',np.asarray(uv,f4)[F.ravel()].ravel())
    if mat: m.materials.append(mat)
    o=bpy.data.objects.new(nome,m); bpy.context.scene.collection.objects.link(o); return o
_H=None
def relevo(x,z):
    from planta import _C; campo('yp',0,0)
    if 'rel' not in _C: _C['rel']=np.load(f'{GUARDA}/relevo.npy')
    return campo('rel',x,z)/1000
cota=lambda x,z:campo('yp',x,z)+relevo(x,z)      # altura do asfalto, em metros
def malha_pista(lado,passo=.15):
    xs=np.linspace(max(QX[lado],-46),min(QX[lado]+LADO,56),int(round((min(QX[lado]+LADO,56)-max(QX[lado],-46))/passo))+1); zs=np.linspace(Z0,ZF,int(round((ZF-Z0)/passo))+1); X,Z=[a.copy() for a in np.meshgrid(xs,zs)]; d=sd_pista(X,Z); e=.03; gx=(sd_pista(X+e,Z)-sd_pista(X-e,Z))/2/e; gz=(sd_pista(X,Z+e)-sd_pista(X,Z-e))/2/e; q=np.maximum(np.hypot(gx,gz),.5); gx/=q; gz/=q; D=d<0; c=D[:-1,:-1]|D[1:,:-1]|D[:-1,1:]|D[1:,1:]; f=np.where(d>.04,d-.04,0); f=np.minimum(f,.2); bx=(X>xs[0])&(X<xs[-1]); bz=(Z>zs[0])&(Z<zs[-1]); X-=f*gx*bx; Z-=f*gz*bz      # a beirada entra 4 cm debaixo da guia
    y=cota(X,Z); I=np.arange(X.size).reshape(X.shape); F=np.stack([I[:-1,:-1],I[1:,:-1],I[1:,1:],I[:-1,1:]],-1)[c]; us,inv=np.unique(F,return_inverse=True); V=np.stack([X,-Z,y],-1).reshape(-1,3)[us]; uv=np.stack([(X-QX[lado])/LADO,1-(Z-Z0)/LADO],-1).reshape(-1,2)[us]; return V,inv.reshape(F.shape),uv
def poe_gltf(arq,chuva=False,pasta=None):      # traz a peça como ela foi entregue e troca o material por um que molha
    a=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f'{pasta or S}/{arq}.gltf'); O=[o for o in bpy.data.objects if o not in a]
    if chuva:
        for m in {m for o in O if o.type=='MESH' for m in o.data.materials if m}: molha(m)
    return O
def molha(m,cor=.62,rug=.30):
    if m.get('ja'): return
    m['ja']=1; t=m.node_tree; b=next((n for n in t.nodes if n.type=='BSDF_PRINCIPLED'),None)
    if not b: return
    for nome,f,mi in(('Base Color',cor,0),('Roughness',rug,.07)):
        i=b.inputs[nome]
        if nome=='Roughness':
            x=t.nodes.new('ShaderNodeMath'); x.operation='MULTIPLY'; y=t.nodes.new('ShaderNodeMath'); y.operation='MAXIMUM'; y.inputs[1].default_value=mi; x.inputs[1].default_value=f
            if i.is_linked: t.links.new(i.links[0].from_socket,x.inputs[0])
            else: x.inputs[0].default_value=i.default_value
            t.links.new(x.outputs[0],y.inputs[0]); t.links.new(y.outputs[0],i)
        else:
            x=t.nodes.new('ShaderNodeVectorMath'); x.operation='SCALE'; x.inputs['Scale'].default_value=f
            if i.is_linked: t.links.new(i.links[0].from_socket,x.inputs[0])
            else: x.inputs[0].default_value=tuple(i.default_value)[:3]
            t.links.new(x.outputs[0],i)
