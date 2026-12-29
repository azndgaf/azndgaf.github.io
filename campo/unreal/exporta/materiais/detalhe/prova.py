# As quatro fotos da rodada 2, no Blender. python3 prova.py seco|molhado fotos/pneu.jpg (ou porta, porta_chuva, frutas). O relevo é da malha: a altura empurra o vértice
import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','prova.py')).read().split("def chao(")[0])
import numpy as np,cv2; f4=np.float32; r=np.random.default_rng(7); qual=os.path.basename(OUT)
def cor(n,c,e=0,ru=.6,vidro=0):
    k=N(n); k.b.inputs['Base Color'].default_value=(*c,1); k.b.inputs['Roughness'].default_value=ru
    if e: k.b.inputs['Emission Color'].default_value=(*c,1); k.b.inputs['Emission Strength'].default_value=e
    if vidro: k.b.inputs['Transmission Weight'].default_value=1; k.b.inputs['IOR'].default_value=1.33
    return k.m
def alt(f,u,v,c=0,bl=.8):      # lê a textura como a placa lê: v para cima, repetindo
    a=cv2.imread(f'{A}/{f}',-1).astype(f4)/255; a=a if a.ndim==2 else a[...,2-c]; a=cv2.GaussianBlur(np.pad(a,8,mode='wrap'),(0,0),bl)[8:-8,8:-8]; H,W=a.shape; x=(u%1)*W-.5; y=((1-v)%1)*H-.5; p=np.pad(a,2,mode='wrap'); s=np.shape(u); sh=(s[0],-1); return cv2.remap(p,(x+2).astype(f4).reshape(sh),(y+2).astype(f4).reshape(sh),cv2.INTER_LINEAR).reshape(s)
def malha(P,NN,uv,mat):      # grade; normal lisa por baixo, porque a normal da textura entra por cima
    H,W=P.shape[:2]; a=np.arange(H*W).reshape(H,W); F=np.stack([a[:-1,:-1],a[:-1,1:],a[1:,1:],a[1:,:-1]],-1).reshape(-1,4); n1=np.cross(P[0:-1,1:]-P[0:-1,:-1],P[1:,:-1]-P[:-1,:-1]).reshape(-1,3); 
    if (n1*NN[:-1,:-1].reshape(-1,3)).sum()<0: F=F[:,::-1]
    m=bpy.data.meshes.new('g'); m.vertices.add(H*W); m.vertices.foreach_set('co',P.astype(f4).ravel()); m.loops.add(F.size); m.loops.foreach_set('vertex_index',F.ravel().astype(np.int32)); m.polygons.add(len(F)); m.polygons.foreach_set('loop_start',np.arange(0,F.size,4,dtype=np.int32)); m.update(calc_edges=True)
    u=m.uv_layers.new(name='UVMap'); u.data.foreach_set('uv',uv.reshape(-1,2)[F.ravel()].astype(f4).ravel()); m.polygons.foreach_set('use_smooth',np.ones(len(F),bool)); m.normals_split_custom_set_from_vertices(NN.reshape(-1,3).astype(f4)); m.materials.append(mat); o=bpy.data.objects.new('g',m); sc.collection.objects.link(o); return o
def poe(o,loc=(0,0,0),rot=(0,0,0),e=1.): o.location=loc; o.rotation_euler=[math.radians(x) for x in rot]; o.scale=(e,)*3 if np.isscalar(e) else e; return o
def luz(t,loc,alvo,en,tam,c=(1,1,1)):
    from mathutils import Vector; l=bpy.data.lights.new('l',t); l.energy=en; l.color=c; o=bpy.data.objects.new('l',l); o.location=loc; o.rotation_euler=(Vector(alvo)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(o)
    if t=='AREA': l.size=tam
    else: l.angle=tam
def cam(loc,alvo,lente,f=None): from mathutils import Vector; c=bpy.data.cameras.new('c'); c.lens=lente; c.clip_start=.01; o=bpy.data.objects.new('c',c); o.location=loc; o.rotation_euler=(Vector(alvo)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(o); sc.camera=o; c.dof.use_dof=bool(f); c.dof.focus_distance=f or 1; c.dof.aperture_fstop=11
def mundo(c,s): W=bpy.data.worlds.new('w'); sc.world=W; W.use_nodes=True; nt=W.node_tree; bg=nt.nodes.get('Background') or nt.nodes.new('ShaderNodeBackground'); ou=nt.nodes.get('World Output') or nt.nodes.new('ShaderNodeOutputWorld'); nt.links.new(bg.outputs[0],ou.inputs[0]); bg.inputs[0].default_value=(*c,1); bg.inputs[1].default_value=s
class K(N):
    def __init__(s,n): super().__init__(n); s.uv=s.n('ShaderNodeUVMap').outputs[0]
    def T(s,f,mu=(1,1),d=(0,0),c=False): return s.img(f,s.V('ADD',s.V('MULTIPLY',s.uv,(*mu,1)),(*d,0)),c).outputs[0]
    def dec(s,x): return s.V('SUBTRACT',s.esc(x,2.),(1,1,1))
    def nor(s,v,bump=None):      # v: normal já em -1..1, tangente
        c=s.V('ADD',s.esc(s.V('NORMALIZE',v),.5),(.5,.5,.5)); nm=s.n('ShaderNodeNormalMap'); s.l(c,nm.inputs[1]); o=nm.outputs[0]
        for h,d in bump or []: b=s.n('ShaderNodeBump'); s.l(h,b.inputs['Height']); b.inputs['Distance'].default_value=d; s.l(o,b.inputs['Normal']); o=b.outputs[0]
        s.l(o,s.b.inputs['Normal'])
    def fim(s,c,ru,me=0): s.l(c,s.b.inputs['Base Color']); s.l(s.M('MINIMUM',s.M('MAXIMUM',ru,.03),1.),s.b.inputs['Roughness']); s.p(s.b.inputs['Metallic'],me); return s.m
def lathe(pf,mat,M=96,plano=0):      # torno simples, pf = [(raio, z)]
    t=np.linspace(0,2*np.pi,M+1); pf=np.array(pf); P=np.stack([pf[:,:1]*np.cos(t),pf[:,:1]*np.sin(t),np.broadcast_to(pf[:,1:],(len(pf),M+1))],-1); d=np.gradient(pf,axis=0); n=np.stack([d[:,1:]*np.cos(t),d[:,1:]*np.sin(t),np.broadcast_to(-d[:,:1],(len(pf),M+1))],-1); n/=np.maximum(np.linalg.norm(n,axis=-1,keepdims=True),1e-9); u=np.stack([np.broadcast_to(t/6.2832,(len(pf),M+1)),np.broadcast_to(np.linspace(0,1,len(pf))[:,None],(len(pf),M+1))],-1); u=P[...,:2]/(2*pf[:,0].max())+.5 if plano else u; return malha(P,n,u,mat)
# ---------------------------------------------------------------- PNEU
if qual.startswith('pneu'):
    R=.317; PB=.0086; PL=.00395
    k=K('banda'); c=k.T('T_pneu_banda_cor.jpg',c=True); o=k.sep(k.T('T_pneu_banda_orm.jpg')); u=k.sep(k.T('M_pneu_uso.jpg')); va=k.sep(k.T('../M_variacao.png',(1/7.3,1/3.1)))[1]; g=k.M('MULTIPLY',u[0],k.mf(.55,1.15,va)); po=k.M('MULTIPLY',u[2],k.mf(.3,1.2,va)); pd=k.M('MULTIPLY',k.sm(.12,.35,u[1]),k.sm(.51,.53,k.sep(k.T('../M_variacao.png',(1/5.3,1/2.1)))[1])); n=k.dec(k.T('T_pneu_banda_normal.jpg'))
    c=k.mix(c,(.092,.090,.088),k.M('MULTIPLY',g,.90)); c=k.mix(c,(.105,.088,.066),k.M('MULTIPLY',po,.26)); c=k.mix(c,k.mix((.055,.052,.048),(.17,.155,.135),va),pd); c=k.esc(c,k.mf(.12,1.,o[0])); ru=k.mf(k.mf(o[1],.50,g),.80,po); k.nor(k.V('MULTIPLY',n,(1,1,1))); mb=k.fim(c,k.mf(ru,.7,pd))
    def lateral(sx):
        k=K('lat'); c=k.T('T_pneu_lateral_185_60_r15_cor.jpg',c=True); o=k.sep(k.T('T_pneu_lateral_185_60_r15_orm.jpg')); n=k.dec(k.T('T_pneu_lateral_185_60_r15_normal.jpg')); h=k.sep(k.T('T_pneu_lateral_185_60_r15_altura.jpg'))[0]; va=k.sep(k.T('../M_variacao.png',(1.3,.7)))[1]; v=k.sep(k.uv)[1]
        p=k.mf(.05,.26,k.sm(.30,.80,va)); c=k.mix(k.esc(c,.55),(.095,.082,.066),k.M('MULTIPLY',p,k.mf(.75,.25,k.sm(.66,.80,h)))); fr=k.M('MULTIPLY',k.sm(.24,.0,v) if 0 else k.M('SUBTRACT',1.,k.sm(.0,.24,v)),.6); c=k.mix(c,(.040,.020,.011),fr); k.nor(n); return k.fim(c,k.M('ADD',k.M('SUBTRACT',o[1],k.M('MULTIPLY',.10,k.sm(.66,.80,h))),k.M('MULTIPLY',.22,p)))
    ml=lateral(1); pr=np.array([(0,.26,.681),(.092,.296,.698),(.19,.322,.732),(.305,.345,.776),(.422,.355,.827),(.538,.351,.877),(.652,.331,.922),(.752,.302,.956),(.837,.272,.977),(.916,.239,.988),(1,.203,.9945)])
    from scipy.interpolate import PchipInterpolator as PI; fx,fr_=PI(pr[:,0],pr[:,1]),PI(pr[:,0],pr[:,2])
    def aro(f0,f1,nf,nl,nb):
        f=np.linspace(f0,f1,nf); ph=f[None,:]; cs,sn=np.cos(ph),np.sin(ph)
        for s in(1,-1):
            v=np.linspace(0,1,nl)[:,None]; x,rr=fx(v),fr_(v); dx,dr=np.gradient(x[:,0])[:,None],np.gradient(rr[:,0])[:,None]; l=np.hypot(dx,dr); nx,nr=dr/l,-dx/l; u=(ph-math.radians(14))/np.pi+.25; u=np.broadcast_to(u,(nl,nf)); vv=np.broadcast_to(v,(nl,nf)); d=(alt('T_pneu_lateral_185_60_r15_altura.jpg',u,vv,bl=.6)-.60)*PL*sm_(1.,.97,vv); X=(x*R+nx*d)*s; Q=rr*R+nr*d; malha(np.stack([X,-Q*cs,Q*sn],-1),np.stack([np.broadcast_to(nx*s,(nl,nf)),-nr*cs,nr*sn],-1),np.stack([u*s,vv],-1),ml)
        v=np.linspace(0,1,nb)[:,None]; w=(v-.5)*2; x=-w*.203*R; co=.9995-.005*np.abs(w)**2.5; u=np.broadcast_to(ph/(2*np.pi)*16,(nb,nf)); vv=np.broadcast_to(v,(nb,nf)); h=(alt('T_pneu_banda_altura.jpg',u,vv,bl=.6)-.90)*PB; ped=alt('M_pneu_uso.jpg',u,vv,1,.8)*(alt('../M_variacao.png',u/5.3,vv/2.1,1)>.52); ga=alt('M_pneu_uso.jpg',u,vv,0,1.5); h=np.where(ga>.25,np.minimum(h,0),h); h=np.maximum(h,np.where(ped>.12,-.0072+.0072*ped,-1)); rr=co*R+h; nx=np.broadcast_to(-w*np.abs(w)**1.5*.12*-1,(nb,nf))*0; malha(np.stack([np.broadcast_to(x,(nb,nf)),-rr*cs,rr*sn],-1),np.stack([nx,-np.broadcast_to(cs,(nb,nf)),np.broadcast_to(sn,(nb,nf))],-1),np.stack([u,vv],-1),mb)
    sm_=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
    aro(math.radians(-40),math.radians(75),1500,240,380); aro(math.radians(75),math.radians(320),900,60,130)
    k=K('roda'); c=k.T('T_metal_mao_cor.jpg',(9,5),c=True); n=k.dec(k.T('T_metal_mao_normal.jpg',(9,5))); va=k.sep(k.T('../M_variacao.png',(2,1.)))[1]; p=k.mf(.12,.34,k.sm(.2,.8,va)); c=k.mix(k.V('MULTIPLY',c,(.60,.61,.63)),(.055,.036,.024),p); k.nor(k.V('MULTIPLY',n,(.5,.5,1))); mr=k.fim(c,k.mf(.36,.75,p),.55)
    q=R*.681; ro=lathe([(.001,.052),(.026,.052),(.030,.046),(.034,.030),(.075,.026),(.120,.040),(.160,.034),(.180,.020),(.190,.030),(.196,.062),(q-.010,.070),(q-.002,.076),(q+.004,.084),(q+.006,.086),(q+.004,.080),(q-.004,.05),(q-.01,-.08)],mr,160); ro.rotation_euler=(0,math.radians(90),0)
    for a in range(4): b=lathe([(.0,.012),(.007,.012),(.0085,.010),(.0085,0)],mr,6); b.rotation_euler=(0,math.radians(90),0); b.location=(.036,.048*math.cos(a*1.571+.4),.048*math.sin(a*1.571+.4))
    # chão: a brita nova
    W,H=3.6,3.4; nx,ny=1200,1130; xx,yy=np.meshgrid(np.linspace(0,W,nx),np.linspace(0,H,ny)); h=(alt('../T_brita_detalhe_altura.jpg',xx,yy)-.6)*.0046; k=K('chao'); c=k.T('../T_brita_detalhe_cor.jpg',c=True); o=k.sep(k.T('../T_brita_detalhe_orm.jpg')); k.nor(k.dec(k.T('../T_brita_detalhe_normal.jpg'))); mc=k.fim(k.esc(c,k.mf(.35,1.,o[0])),o[1]); g=malha(np.stack([xx,yy,h],-1),np.broadcast_to(np.array([0,0,1.],f4),(ny,nx,3)),np.stack([xx,yy],-1),mc); g.location=(-2.9,-1.0,-.3155)
    luz('SUN',(1.15,-.50,.66),(0,0,0),7.0,.02,(1,.88,.72)); mundo((.50,.64,.90),.30); cam((.50,-.60,.27),(.045,-.19,.055),30,.46); EV=-.15
# ---------------------------------------------------------------- PORTA DE AÇO
if qual.startswith('porta'):
    ZS=.100; Z0=.180      # a soleira tem 11 cm; a lâmina começa em cima dela, no mesmo trecho de desenho de antes
    W,H=1.25,.54; nx,ny=2000,1100; u,v=np.meshgrid(np.linspace(0,W,nx),np.linspace(Z0,Z0+H,ny)); am=(alt('M_porta_grande.jpg',u/2.4+.30,v/2.4+.22,0,3)-.5)*.055; h=alt('T_porta_lamina_altura.jpg',u/.36,v/.36,bl=1.)*.0211+am
    def pinta_porta(plano):
        k=K('porta'+str(plano)); g1=1/.36; g2=1/.72; gg=(1/2.4,)*2; gv=(g1,g1*.2) if plano else (g1,g1); dv=(0,.347) if plano else (0,0)
        c=k.V('MULTIPLY',k.T('T_porta_lamina_cor.jpg',gv,dv,c=True),(.20,.46,.47)); o=k.sep(k.T('T_porta_lamina_orm.jpg',gv,dv)); n=k.dec(k.T('T_porta_lamina_normal.jpg',gv,dv)); p=k.sep(k.T('M_porta_perto.jpg',(g2,g2),(.18,.11))); G=k.sep(k.T('M_porta_grande.jpg',gg,(.30,.22))); va=k.sep(k.T('../M_variacao.png',(.9,.9),(.2,.4))); L=k.M('MULTIPLY',p[0],k.sm(.22,.55,G[1])); fe=k.M('MULTIPLY',p[1],k.sm(.30,.62,G[1]))
        pd=k.sep(k.uv)[1]; sol=k.mf(.82,1.18,va[1]); c=k.esc(c,sol); fo=k.M('SUBTRACT',1.,k.sm(.0,.45,pd)); suj=k.M('MULTIPLY',fo,k.mf(.15,.70,va[1])); c=k.mix(c,(.17,.14,.105),k.M('MULTIPLY',suj,.6))
        c=k.mix(c,(.56,.50,.36),k.sm(.16,.24,L)); c=k.mix(c,(.27,.060,.030),k.sm(.42,.50,L)); me=k.sm(.60,.68,L); c=k.mix(c,(.44,.44,.43),me); FC=k.T('T_ferrugem_cor.jpg',(1/.3,1/.3),c=True); fs=k.sm(.10,.45,fe); c=k.mix(c,k.esc(FC,1.7),fs); es=k.M('MULTIPLY',k.M('MULTIPLY',p[2],k.sm(.30,.62,G[1])),k.M('SUBTRACT',1.,fs)); c=k.mix(c,(.20,.075,.025),k.M('MULTIPLY',k.sm(.18,.95,es),.62)); ez=k.M('MULTIPLY',k.sm(.45,.95,G[2]),.30); c=k.mix(c,k.V('MULTIPLY',c,(.45,.42,.37)),ez)
        ru=k.M('ADD',k.mf(k.mf(o[1],.38,me),.86,fs),k.M('MULTIPLY',.18,k.M('ADD',suj,es))); n=k.mix(n,k.V('ADD',n,k.V('MULTIPLY',k.dec(k.T('T_ferrugem_normal.jpg',(1/.3,1/.3))),(1.6,1.6,0))),fs); met=k.M('MULTIPLY',me,k.M('SUBTRACT',.9,k.M('MULTIPLY',fs,.9))); c=k.esc(c,k.mf(.30,1.,o[0])); bu=[(k.M('SUBTRACT',1.,k.sm(.12,.70,L)),.00045)]
        if MOLH:      # gota nas partes altas, filme na lâmina, fio que desce
            go=k.T('M_gotas.jpg',(10,10)); q=k.sep(go); gn=k.dec(k.T('T_gotas_normal.jpg',(10,10))); fio=k.M('MULTIPLY',k.sm(.40,.60,k.sep(k.T('M_porta_grande.jpg',(1.7,.23),(.1,.3)))[2]),k.sm(.42,.58,k.sep(k.T('../M_variacao.png',(2.2,1.1),(.7,.1)))[1])); w=k.M('MULTIPLY',k.M('MULTIPLY',k.sm(.05,.25,q[0]),k.sm(.24,.27,q[1])),k.M('SUBTRACT',1.,fio)); w2=k.M('MAXIMUM',w,k.M('MULTIPLY',k.sm(.2,.5,q[2]),.6))
            c=k.esc(c,k.mf(.74,.50,fs)); ru=k.M('MULTIPLY',ru,k.mf(.55,.45,fs)); ru=k.mf(ru,.04,k.M('MAXIMUM',w2,fio)); n=k.mix(n,k.V('MULTIPLY',n,(.35,.8,1)),fio); n=k.mix(n,k.V('ADD',k.V('MULTIPLY',n,(.6,.6,1)),k.V('MULTIPLY',gn,(1.5,1.5,0))),w2); c=k.esc(c,k.mf(1.,.80,w2))
        k.nor(n,bu); return k.fim(c,ru,met)
    por=malha(np.stack([u,-h,v-Z0+ZS],-1),np.broadcast_to(np.array([0,-1.,0],f4),(ny,nx,3)),np.stack([u,v],-1),pinta_porta(0))
    fe=open(f'{A}/ferragem.py').read().split("if __name__==")[0]; exec(fe,globals()); so=soleira(1.25); so.data.materials.append(pinta_porta(1))
    def metal():      # um material para toda a ferragem; quem manda é o Vertex Color
        k=K('ferragem'); a=k.n('ShaderNodeVertexColor'); a.layer_name='Col'; v=k.sep(a.outputs[0]); c=k.T('T_metal_mao_cor.jpg',c=True); o=k.sep(k.T('T_metal_mao_orm.jpg')); gr=k.sep(k.T('../M_variacao.png',(1.3,1.3)))[0]; m2=k.sep(k.T('M_mao.jpg',(.8,.8)))
        lat=k.M('SUBTRACT',1.,k.M('MULTIPLY',2.,k.M('ABSOLUTE',k.M('SUBTRACT',v[2],.5)))); crm=k.sm(.6,.95,v[2]); base=k.mix(k.mix((.92,.92,.93),(1.18,.80,.31),lat),(1.30,1.32,1.36),crm); lim=k.V('MULTIPLY',c,base); vel=k.V('MULTIPLY',lim,k.mix((.30,.275,.25),(.62,.55,.44),k.M('MAXIMUM',lat,crm))); pol=k.sm(.25,.75,k.M('ADD',v[0],k.M('MULTIPLY',.35,k.M('SUBTRACT',gr,.5)))); c=k.mix(vel,lim,pol)
        fe=k.M('MULTIPLY',k.sm(.40,.66,k.M('ADD',v[1],k.M('MULTIPLY',.9,k.M('SUBTRACT',gr,.5)))),k.M('SUBTRACT',1.,k.sm(.35,.65,v[0]))); FC=k.esc(k.T('T_ferrugem_cor.jpg',(1/3.,1/3.),c=True),1.5); c=k.mix(c,FC,fe); ru=k.mf(k.mf(k.M('ADD',.44,k.M('MULTIPLY',.18,gr)),k.M('MULTIPLY',o[1],.85),pol),.86,fe); n=k.V('MULTIPLY',k.dec(k.T('T_metal_mao_normal.jpg')),(.8,.8,1)); n=k.mix(n,k.V('MULTIPLY',k.dec(k.T('T_ferrugem_normal.jpg',(1/3.,1/3.))),(1.5,1.5,1)),fe)
        if MOLH: g=k.T('M_gotas.jpg',(1,1)); q=k.sep(g); w=k.M('MULTIPLY',k.sm(.05,.25,q[0]),k.sm(.44,.47,q[1])); c=k.esc(c,k.mf(1.,.62,fe)); ru=k.mf(k.M('MULTIPLY',ru,.75),.04,w); n=k.V('ADD',n,k.esc(k.V('MULTIPLY',k.dec(k.T('T_gotas_normal.jpg',(1,1))),(1.2,1.2,0)),k.sm(.44,.47,q[1])))
        k.nor(n); return k.fim(c,ru,k.mf(.96,.02,fe))
    mt=metal(); ys=-.0205; pux=puxador(); mi=espelho(); fb,fh=ferrolho(); cc,ch=cadeado(); [o.data.materials.append(mt) for o in(pux,mi,fb,fh,cc,ch)]
    pux.location=(.365,ys-.0002,.034); mi.location=(.545,ys,.060); fb.location=(.735,ys,.062); fh.location=(.735+.012,ys-.0028,.062); cx=.735-.016+.0; [setattr(o,'location',(cx,ys-.0275,.0555)) for o in(cc,ch)]; [setattr(o,'rotation_euler',(math.radians(5),math.radians(-4),math.radians(9))) for o in(cc,ch)]
    tr=cor('trilho',(.10,.105,.105),0,.5)
    for d,l in(((.004,.060,.7),(.862,-.022,.35)),((.055,.004,.7),(.888,-.052,.35)),((.004,.030,.7),(.914,-.037,.35))): b=bloco('tr',d,l,.0009); b.data.materials.append(tr)
    X,Y=np.meshgrid(np.linspace(0,1.25,900),np.linspace(-.75,.10,700)); k=K('piso'); mu=(1/3.6,1/3.6); c=k.T('../T_cimento_gasto_cor.jpg',mu,(.35,.40),True); o=k.sep(k.T('../T_cimento_gasto_orm.jpg',mu,(.35,.40))); n=k.dec(k.T('../T_cimento_gasto_normal.jpg',mu,(.35,.40))); ru=o[1]; hz=(alt('../T_cimento_gasto_altura.jpg',X/3.6+.35,Y/3.6+.40)-.6)*.0071
    if MOLH: w=k.sm(.40,.55,k.sep(k.T('../M_poca.jpg',(1/2.2,1/2.2),(.1,.2)))[0]); c=k.esc(c,k.mf(.55,.42,w)); ru=k.mf(k.M('MULTIPLY',ru,.42),.03,w); n=k.mix(n,(0,0,1),w)
    k.nor(n); malha(np.stack([X,Y,hz+.002],-1),np.broadcast_to(np.array([0,0,1.],f4),(700,900,3)),np.stack([X,Y],-1),k.fim(c,ru))
    if MOLH:      # gota pendurada na dobra de baixo de cada lâmina
        ag=cor('agua',(1,1,1),0,.0,1); g0=lathe([(0,-.0034),(.0010,-.0032),(.0018,-.0024),(.0020,-.0014),(.0017,-.0002),(.0010,.0012),(.0004,.0024),(0,.0028)],ag,20)
        for j in range(5):
            for q in range(26):
                xx=r.random()*W; zz=ZS+j*.09+.0055; iu=int(xx/W*(nx-1)); iv=min(ny-1,int(max(0,zz-ZS+.004)/H*(ny-1))); o=bpy.data.objects.new('g',g0.data); sc.collection.objects.link(o); s=1.+1.0*r.random(); o.scale=(s,s,s*(.8+.5*r.random())); o.location=(xx,-h[iv,iu]-.0004,zz-.0005)
        g0.hide_render=True; luz('AREA',(-.35,-.75,1.10),(.55,0,.12),26,.35,(1,.80,.55)); luz('AREA',(1.7,-.9,.45),(.55,0,.12),9,.5,(.45,.62,1)); mundo((.10,.14,.22),.5); EV=.75
    else: luz('SUN',(-.9,-.42,.75),(0,0,0),7.,.012,(1,.89,.74)); mundo((.55,.67,.88),.40); EV=.15
    cam((.585,-.455,.215),(.560,0,.108),29,.44)
# ---------------------------------------------------------------- FRUTAS
if qual.startswith('frutas'):
    def pele(n,mu,tom=(1,1,1),bat=.3,mur=0.,ver=0.,cv=(.20,.30,.05),gota=0,selo=0,d=(0,0),lx=.0,polo=None,alb=1.):
        k=K('p_'+n); j=lambda x:f'T_casca_{n}_{x}.jpg'; c=k.V('MULTIPLY',k.T(j('cor'),mu,d,True),tom); o=k.sep(k.T(j('orm'),mu,d)); nn=k.dec(k.T(j('normal'),mu,d)); f=k.sep(k.T('M_fruta_uso.jpg',(mu[0]*.5,mu[1]*.5),(d[1],d[0]+.3))); va=k.sep(k.T('../M_variacao.png',(.35,.35),d))[1]; b=k.M('MULTIPLY',k.sm(.15,.85,f[0]),bat)
        if ver: c=k.mix(c,cv,k.M('MULTIPLY',k.sm(.40,.62,va),ver))
        if polo: v=k.sep(k.uv)[1]; [None for _ in(0,)]; 
        for a,q,cc,fo in(polo or []): c=k.mix(c,cc,k.M('MULTIPLY',k.sm(a,q,v) if a<q else k.M('SUBTRACT',1.,k.sm(q,a,v)),fo))
        c=k.mix(c,k.V('MULTIPLY',c,(.38,.27,.20)),b); po=k.M('MULTIPLY',f[2],.10); c=k.mix(c,(.55,.50,.42),k.M('MULTIPLY',po,.35)); ru=k.M('ADD',k.M('ADD',o[1],po),k.M('ADD',k.M('MULTIPLY',b,.18),lx)); c=k.esc(c,k.mf(.45,1.,o[0])); bu=[(f[1],.0011*mur)] if mur else []; bu+=[(k.M('SUBTRACT',1.,b),.0010*bat)]
        if selo: q=k.V('SUBTRACT',k.uv,(*selo,0)); x=k.sep(k.rot(q,24)); e=k.M('SQRT',k.M('ADD',k.M('POWER',k.M('DIVIDE',x[0],.155),2.),k.M('POWER',k.M('DIVIDE',x[1],.115),2.))); dn=k.M('SUBTRACT',1.,k.sm(.97,1.,e)); mi=k.M('SUBTRACT',1.,k.sm(.76,.79,e)); fa=k.M('LESS_THAN',k.M('ABSOLUTE',x[1]),.030); c=k.mix(c,k.mix((.85,.84,.80),k.mix((.02,.16,.07),(.80,.62,.05),fa),mi),dn); ru=k.mf(ru,.35,dn); bu+=[(dn,.00012)]
        if gota: g=k.T('M_gotas.jpg',(gota,gota),d); g3=k.sep(g); w=k.M('MULTIPLY',k.sm(.05,.25,g3[0]),k.sm(.55,.57,g3[1])); nn=k.V('ADD',nn,k.esc(k.V('MULTIPLY',k.dec(k.T('T_gotas_normal.jpg',(gota,gota),d)),(1.3,1.3,0)),k.sm(.55,.57,g3[1]))); ru=k.mf(ru,.03,w); c=k.esc(c,k.mf(1.,.95,w))
        k.nor(nn,bu); s=k.b.inputs.get('Subsurface Weight'); s.default_value=.12; k.b.inputs['Subsurface Radius'].default_value=(.006,.003,.0015); k.b.inputs['Subsurface Scale'].default_value=.5; return k.fim(c,ru)
    def cubo(R,mat,forma,n=110,amp=None):      # bola em 6 faces: a casca não aperta no polo
        obs=[]; a=np.linspace(-1,1,n); s,t=np.meshgrid(a,a); q=np.tan(s*np.pi/4),np.tan(t*np.pi/4); o=np.ones_like(s)
        for i,(X,Y,Z) in enumerate(((q[0],-o,q[1]),(o,q[0],q[1]),(-q[0],o,q[1]),(-o,-q[0],q[1]),(q[0],q[1],o),(q[0],-q[1],-o))):
            D=np.stack([X,Y,Z],-1); D/=np.linalg.norm(D,axis=-1,keepdims=True); f=lambda D:D*forma(D)[...,None]*R; P=f(D); e=1e-3; du=np.gradient(P,axis=1); dv=np.gradient(P,axis=0); nn=np.cross(du,dv); nn/=np.maximum(np.linalg.norm(nn,axis=-1,keepdims=True),1e-12); nn*=np.sign((nn*D).sum(-1,keepdims=True)); uv=np.stack([(s+1)/2+i*1.37,(t+1)/2+i*.61],-1) if i else np.stack([(s+1)/2,(t+1)/2],-1)
            if amp: tx,mu,al,d=amp; b=np.clip((1-np.maximum(abs(s),abs(t)))*12,0,1); P=P+nn*((alt(tx,uv[...,0]*mu+d[0],uv[...,1]*mu+d[1])-.5)*al*b)[...,None]
            obs.append(malha(P,nn,uv,mat))
        return obs
    onda=lambda D,p,a:a*np.sin(D[...,0]*p[0]+p[1])*np.cos(D[...,1]*p[2]+p[3])+a*.6*np.sin(D[...,2]*p[4]+p[0])
    def junta(obs,loc,rot,e=1.): v=bpy.data.objects.new('v',None); sc.collection.objects.link(v); [setattr(x,'parent',v) for x in obs]; return poe(v,loc,rot,e)
    cab=cor('cabo',(.085,.060,.022),0,.8); cabv=cor('cabov',(.075,.115,.025),0,.7); madeira=cor('mad',(.23,.125,.055),0,.6)
    def cabo(R,z,m=cab,h=.012,r0=.0022,rx=0): return poe(lathe([(r0*1.9,-.003),(r0*1.2,.001),(r0,h*.5),(r0*1.15,h*.9),(r0*.7,h),(0,h)],m,14),(0,0,z),(rx,rx*.6,0))
    def folhas(n,R,L,m,z,cai=.0):
        O=[]
        for i in range(n):
            an=i/n*6.283+r.normal(0,.15); s,t=np.meshgrid(np.linspace(0,1,24),np.linspace(-1,1,9)); wd=.17*L*np.sin(np.pi*np.clip(s*.92+.06,0,1))**.8*t; X=s*L; Z=z+.10*L*np.sin(s*2.2)-cai*s*s*L+.05*L*np.abs(t)*np.sin(np.pi*s); P=np.stack([X*np.cos(an)-wd*np.sin(an),X*np.sin(an)+wd*np.cos(an),Z],-1); nn=np.cross(np.gradient(P,axis=1),np.gradient(P,axis=0)); nn/=np.linalg.norm(nn,axis=-1,keepdims=True)+1e-9; nn*=np.sign(nn[...,2:]+1e-9); O.append(malha(P,nn,np.stack([s,t],-1),m))
        return O
    zt=0.; tb=0
    for i in range(7):      # tábua da banca, cada uma com o seu tom e folga
        k=K('tab'); va=k.sep(k.T('../M_variacao.png',(.9,.06),(r.random(),r.random()))); fi=k.sep(k.T('T_casca_maca_altura.jpg',(6.,.35),(r.random(),r.random())))[0]; c=k.V('MULTIPLY',k.mix((.10,.052,.024),(.33,.195,.095),fi),(1,1,1)); c=k.esc(c,k.mf(.55,1.25,va[1])*1. if 0 else k.mf(.55,1.25,va[1])); k.nor(k.dec(k.T('T_casca_maca_normal.jpg',(6.,.35))),[(fi,.0007)]); m=k.fim(c,k.mf(.75,.5,va[0])); w=.098; x,y=np.meshgrid(np.linspace(-.8,.8,40),np.linspace(0,w,24)); e=np.minimum(y,w-y); z=-.004*np.clip(1-e/.004,0,1)**2; ny_=np.where(y<.004,-.6*(1-y/.004),np.where(w-y<.004,.6*(1-(w-y)/.004),0)); nn=np.stack([0*x,ny_,np.ones_like(x)],-1); nn/=np.linalg.norm(nn,axis=-1,keepdims=True); o=malha(np.stack([x,y,z],-1),nn,np.stack([y/.10,x/.10],-1),m); poe(o,(0,-.34+i*.101,r.normal(0,.0008)),(0,0,r.normal(0,.15)))
    # laranja
    for i,(x,y,e,rt,q) in enumerate(((-.225,-.165,1.,(8,5,20),{}),(-.148,-.180,.95,(-14,20,120),dict(bat=.9)),(-.190,-.095,1.03,(30,-10,220),dict(ver=.75)),(-.112,-.108,.97,(-6,12,-14),dict(selo=(.52,.55))),(-.170,-.140,.96,(20,40,80),dict(mur=.8,tom=(.86,.80,.8))))):
        p=r.random(5)*5+1; d=tuple(r.random(2)); m=pele('laranja',(1.0,1.0),d=d,**q); f=lambda D,p=p:(1-.045*D[...,2]**2-.035*np.exp(-((1-D[...,2])/.012))-.02*np.exp(-((1+D[...,2])/.01))+onda(D,p*.5,.012)); O=cubo(.0385,m,f,amp=('T_casca_laranja_altura.jpg',1.0,.0009,d)); O+=[cabo(.0385,.0355,cabv,.003,.0028)]; junta(O,(x,y,.037 if i<4 else .094),rt,e)
    # limão
    for i,(x,y,z,rt,q) in enumerate(((-.045,-.215,.026,(70,10,30),{}),(.012,-.225,.025,(80,-20,100),dict(ver=.8,cv=(.45,.40,.05))),(-.018,-.165,.026,(60,30,200),dict(bat=.8)),(.040,-.172,.026,(85,0,-30),{}),(.008,-.200,.066,(75,14,65),dict(tom=(.85,.9,.8))))):
        p=r.random(5)*5+1; d=tuple(r.random(2)); m=pele('limao',(.95,.95),d=d,gota=.55,**q); f=lambda D,p=p:(1+.10*np.abs(D[...,2])**3+.10*np.exp(-((1-D[...,2])/.02))+onda(D,p*.5,.012)); O=cubo(.0265,m,f,amp=('T_casca_limao_altura.jpg',.95,.0006,d)); O+=[cabo(.0265,.0305,cabv,.002,.0018)]; junta(O,(x,y,z),rt)
    # tomate
    for i,(x,y,z,rt,q) in enumerate(((.120,-.205,.029,(10,-8,30),{}),(.188,-.200,.030,(-20,10,90),dict(ver=.45,cv=(.42,.20,.030))),(.152,-.145,.030,(16,20,160),{}),(.225,-.140,.029,(-10,-22,10),dict(bat=.9,mur=.5)),(.165,-.180,.077,(14,-6,70),{}))):
        p=r.random(5)*5+1; d=tuple(r.random(2)); m=pele('tomate',(.95,.95),d=d,gota=.62,**q); f=lambda D,p=p:(1-.17*D[...,2]**2-.10*np.exp(-((1-D[...,2])/.03))+.020*np.cos(5*np.arctan2(D[...,1],D[...,0])+p[0])*(1-D[...,2]**2)*(.4+.6*D[...,2])+onda(D,p*.4,.012)); O=cubo(.0360,m,f); O+=folhas(6,.036,.024,cabv,.0278,3.)+[cabo(.036,.0272,cabv,.010,.0017,14)]; junta(O,(x,y,z),rt)
    # maçã: torno, risco do cabo ao fundo
    def torno(mat,pf,n,M,uv,des=None,on=0,p=None):
        pf=np.array(pf); s=np.linspace(0,1,len(pf)); S_=np.linspace(0,1,n); R_=PI(s,pf[:,0])(S_)[:,None]; Z_=PI(s,pf[:,1])(S_)[:,None]; t=np.linspace(0,2*np.pi,M)[None]; ond=1+on*(np.cos(2*t+p[0])+.7*np.cos(5*t+p[1])*np.clip(S_[:,None],0,1)); P=np.stack([R_*np.cos(t)*ond,R_*np.sin(t)*ond,np.broadcast_to(Z_,(n,M))],-1); dt=np.stack([-np.sin(t),np.cos(t),0*t],-1); dt=np.broadcast_to(dt,(n,M,3)); dv=np.gradient(P,axis=0); nn=np.cross(dt,dv); nn/=np.maximum(np.linalg.norm(nn,axis=-1,keepdims=True),1e-9); ar=np.r_[0,np.cumsum(np.hypot(np.diff(R_[:,0]),np.diff(Z_[:,0])))]; ar=ar/ar[-1]; U=np.stack([np.broadcast_to(t/6.2832,(n,M)),np.broadcast_to(ar[:,None],(n,M))],-1)
        if des: tx,mu,al,q0=des; b=np.clip(np.minimum(ar,1-ar)*14,0,1)[:,None]; P=P+nn*((alt(tx,U[...,0]*mu[0],U[...,1]*mu[1])-q0)*al*b)[...,None]
        return malha(P,nn,U,mat)
    from scipy.interpolate import PchipInterpolator as PI
    pm=[(0,-.024),(.008,-.0255),(.016,-.031),(.026,-.028),(.036,-.012),(.0405,.008),(.038,.025),(.027,.0345),(.014,.033),(.005,.026),(0,.0225)]
    for i,(x,y,z,rt,q) in enumerate(((.300,-.215,.031,(6,-10,40),{}),(.385,-.195,.031,(-16,8,150),dict(ver=.8,cv=(.42,.44,.07))),(.335,-.140,.031,(12,22,250),dict(bat=.9)),(.425,-.120,.031,(-8,-20,10),dict(mur=.7,bat=.5)),(.345,-.180,.098,(22,-18,-30),{}))):
        d=tuple(r.random(2)); m=pele('maca',(3,1.5),d=d,polo=[(.90,1.0,(.30,.30,.06),.75)],**q); a=torno(m,pm,130,260,0,None,.012,r.random(2)*6); junta([a,cabo(0,.0225,cab,.022,.0013,10)],(x,y,z),rt,.97+.08*r.random())
    # banana: tubo curvo de cinco quinas
    m0=dict(polo=[(.84,.95,(.20,.26,.045),.9),(.055,.02,(.030,.017,.009),.95)])
    for i in range(6):
        d=tuple(r.random(2)); q=dict(tom=(1,1,1),bat=.5+.5*(i==2),ver=.55 if i==4 else .0,cv=(.30,.38,.05)); m=pele('banana',(1.35,2.),d=d,**q,**m0); n=300; M=150; s=np.linspace(0,1,n); L=.185*(.95+.1*r.random()); cv_=1.25+.12*r.normal(); an=(s-.5)*cv_; Rz=L/cv_; C0=np.stack([Rz*np.sin(an),0*s,-Rz*np.cos(an)+Rz],-1); Tn=np.stack([np.cos(an),0*s,np.sin(an)],-1); N1=np.stack([-np.sin(an),0*s,np.cos(an)],-1); B1=np.array([0,1.,0]); rr=.0178*np.clip(np.interp(s,[0,.012,.03,.09,.22,.6,.80,.885,.93,1.],[.16,.27,.32,.62,.95,1.,.86,.42,.30,.36]),0,2); rr=np.convolve(np.pad(rr,6,mode='edge'),np.ones(13)/13,'valid'); t=np.linspace(0,2*np.pi,M); qn=1+.055*np.abs(np.cos(2.5*t))**6-.02; D=N1[:,None]*np.cos(t)[None,:,None]+B1*np.sin(t)[None,:,None]; P=C0[:,None]+D*(rr[:,None]*qn[None])[...,None]; nn=np.cross(np.gradient(P,axis=1),np.gradient(P,axis=0)); nn/=np.linalg.norm(nn,axis=-1,keepdims=True)+1e-12; nn*=np.sign((nn*D).sum(-1,keepdims=True)); o=malha(P,nn,np.stack([np.broadcast_to(t/6.2832,(n,M)),np.broadcast_to(s[:,None],(n,M))],-1),m); f=i-2.5; junta([o],(.055+f*.004,-.062+f*.030,.026+.004*abs(f)+.003*r.random()),(-90+90+f*7,0,f*6.5+4),1.)
    poe(lathe([(0,-.01),(.012,-.008),(.016,0),(.013,.012),(.006,.016),(0,.017)],pele('banana',(1,1),ver=1.,cv=(.10,.085,.035),bat=1.),30),(.142,-.062,.050),(0,60,0),(1,3.2,1))
    # mamão, melancia, abacaxi
    pp=[(0,-.095),(.013,-.093),(.030,-.083),(.047,-.055),(.053,-.020),(.049,.020),(.038,.055),(.024,.082),(.012,.092),(0,.094)]
    for x,y,rt,q in((-.075,.045,(84,0,68),dict(ver=.35)),(-.085,.150,(86,0,112),dict(bat=1.,mur=.5))): d=tuple(r.random(2)); junta([torno(pele('mamao',(2.3,1.6),d=d,**q),pp,260,360,0,('T_casca_mamao_altura.jpg',(2.3,1.6),.0019,.5),.018,r.random(2)*6),cabo(0,.092,cab,.007,.005)],(x,y,.052),rt)
    pw=[(0,-.150),(.030,-.146),(.066,-.128),(.096,-.090),(.112,-.035),(.112,.035),(.096,.090),(.066,.128),(.030,.146),(0,.148)]
    junta([torno(pele('melancia',(4,1.),bat=.25),pw,420,700,0,('T_casca_melancia_altura.jpg',(4,1.),.0020,.5),.010,r.random(2)*6),cabo(0,.147,cab,.030,.0035,20)],(-.290,.085,.110),(78,0,64))
    pa=[(0,-.082),(.030,-.080),(.044,-.068),(.053,-.040),(.056,0),(.053,.040),(.044,.068),(.032,.080),(.016,.084),(0,.085)]; k=K('fol'); s=k.sep(k.uv); va=k.sep(k.T('../M_variacao.png',(.7,.2)))[1]; c=k.mix((.035,.075,.030),(.150,.215,.085),k.M('MULTIPLY',va,1.2)); c=k.mix(c,(.26,.13,.05),k.sm(.86,1.,s[0])); k.nor(k.dec(k.T('T_casca_banana_normal.jpg',(.2,.4)))); mf_=k.fim(c,.48); O=[torno(pele('abacaxi',(4,2.),tom=(1.1,1.05,1.),bat=.1,lx=.05),pa,420,900,0,('T_casca_abacaxi_altura.jpg',(4,2.),.0089,.6),.012,r.random(2)*6)]
    for i in range(46):
        an=i*2.39996; q=i/46; L=.075+.085*math.sin(3.1416*(.25+.6*q)); s,t=np.meshgrid(np.linspace(0,1,26),np.linspace(-1,1,7)); inc=math.radians(18+66*q); rx=.020*(1-q)+.003; wd=.0085*(1-s**2.2)*t; cu=inc-s*(1.05*(1-q)); X=rx+np.cumsum(np.cos(cu)*L/26,axis=1); Z=.080+.012*q+np.cumsum(np.sin(cu)*L/26,axis=1)+.0035*np.abs(t); P=np.stack([X*np.cos(an)-wd*np.sin(an),X*np.sin(an)+wd*np.cos(an),Z],-1); nn=np.cross(np.gradient(P,axis=1),np.gradient(P,axis=0)); nn/=np.linalg.norm(nn,axis=-1,keepdims=True)+1e-9; O.append(malha(P,nn,np.stack([s,t],-1),mf_))
    junta(O,(.215,.055,.082),(-4,6,30),1.05)
    bpy.ops.mesh.primitive_plane_add(size=3,location=(0,.55,0),rotation=(math.radians(90),0,0)); bpy.context.object.data.materials.append(cor('fundo',(.05,.075,.06),0,.8))
    luz('AREA',(-.95,-.22,.46),(.05,-.08,.03),20,.10,(1,.86,.68)); luz('AREA',(.7,-.9,1.3),(0,0,0),7,.9,(.75,.86,1)); mundo((.6,.7,.85),.16); cam((.060,-.53,.315),(.060,-.045,.062),24,.44); EV=.35
sc.render.engine='CYCLES'; sc.cycles.device='CPU'; sc.cycles.samples=int(os.environ.get('AM','96')); sc.cycles.use_denoising=True; sc.cycles.max_bounces=6; sc.cycles.sample_clamp_indirect=4; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=EV; R_=sc.render; R_.resolution_x,R_.resolution_y=[int(v) for v in os.environ.get('RES','1500x1000').split('x')]; R_.image_settings.file_format='JPEG'; R_.image_settings.quality=92; R_.filepath=OUT; bpy.ops.render.render(write_still=True)
