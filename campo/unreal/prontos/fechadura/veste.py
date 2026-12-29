# Pinta e exporta. python3 veste.py comum|reforcada|multiponto|mixa [porta]. Textura toda em código; nada de foto, nada de marca.
import sys,os,time; from pecas import *; import cv2; from scipy.ndimage import map_coordinates,distance_transform_edt; from scipy.spatial import cKDTree
AQ=os.path.dirname(os.path.abspath(__file__)); f4=np.float32; RES=int(os.environ.get('TX','2048')); L3=lambda *c:np.array(c,f4); mi=lambda a,b,t:a+(b-a)*(t[:,None] if np.ndim(t)==1 and np.ndim(a+b)==2 else t); u8=lambda a:(np.clip(a,0,1)*255+.5).astype(np.uint8); VOL={}; exp=np.exp
def ru3(P,passo,sd):      # ruído liso no espaço; passo = tamanho da mancha em metros (número ou x,y,z)
    if ('3',sd) not in VOL: VOL['3',sd]=np.random.default_rng(sd).standard_normal((48,48,48)).astype(f4)*2.6
    return map_coordinates(VOL['3',sd],(P/np.asarray(passo,f4)+sd*3.7).T,order=3,mode='grid-wrap',prefilter=False,output=f4)
def ru2(a,b,sd):
    if ('2',sd) not in VOL: VOL['2',sd]=np.random.default_rng(sd).standard_normal((512,512)).astype(f4)*2.0
    return map_coordinates(VOL['2',sd],np.stack([a+sd*7.3,b+sd*3.1]),order=3,mode='grid-wrap',prefilter=False,output=f4)
def nuvem(P,passo,sd,oit=5,g=.55):
    s=0;w=1.;t=0.
    for k in range(oit): s=s+w*ru3(P,np.asarray(passo)/2.03**k,sd+k); t+=w*w; w*=g
    return s/math.sqrt(t)
class Tela:      # quadro de riscos em metros; risco com pressão que nasce e morre, nunca reto de régua
    def __init__(s,x0,x1,y0,y1,d=14000,sd=0): s.b=(x0,y0); s.d=d; s.C=np.zeros((int((y1-y0)*d),int((x1-x0)*d)),np.uint8); s.r=np.random.default_rng(sd)
    def traco(s,P,f=.6,w=1):
        P=np.asarray(P); n=len(P)-1; q=((P-s.b)*s.d*16).astype(int); fr=np.sin(np.pi*np.clip((np.arange(n)+.6)/(n+.2),0,1))**.6*(1+.25*s.r.normal(size=n)); [cv2.line(s.C,tuple(map(int,q[i])),tuple(map(int,q[i+1])),float(np.clip(f*fr[i],0,1)*255),w,cv2.LINE_AA,4) for i in range(n)]
    def arco(s,cx,cy,R,a,da,f=.5,w=1): k=max(6,int(R*abs(da)/.0008)); t=a+np.linspace(0,1,k)*da; o=s.r.normal(0,.00025)*np.sin(np.linspace(0,3,k)); s.traco(np.stack([cx+(R+o)*np.cos(t),cy+(R+o)*np.sin(t)],1),f,w)
    def livre(s,x,y,ang,l,cv,f=.5,w=1): k=max(5,int(l/.0007)); t=np.linspace(0,1,k); a=ang+cv*(t-.5); s.traco(np.stack([x+np.cumsum(np.cos(a))*l/k,y+np.cumsum(np.sin(a))*l/k],1),f,w)
    def digital(s,cx,cy,ang,f=1.,w=.0085,h=.0125):
        k=int(h*s.d*1.1); y,x=np.mgrid[-k:k+1,-k:k+1].astype(f4)/s.d; c,z=np.cos(ang),np.sin(ang); u=(x*c+y*z); v=(-x*z+y*c); r=s.r; q=np.sqrt((u*1.25)**2+(np.where(v<0,v*.55,v))**2+1e-9)+.0007*np.sin(u*700+r.random()*6)*np.cos(v*420+r.random()*6); on=.5+.5*np.sin(q*2*np.pi/.00046+r.random()*6); m=smo(1.,.72,np.hypot(u/w,v/h)); g=cv2.resize(r.random((6,6)).astype(f4),x.shape[::-1],interpolation=cv2.INTER_CUBIC); v_=on*m*smo(-.1,1.,g)*f*255; X=int((cx-s.b[0])*s.d)-k; Y=int((cy-s.b[1])*s.d)-k; H,W=s.C.shape; a,b=max(0,Y),min(H,Y+2*k+1); e,g_=max(0,X),min(W,X+2*k+1)
        if b>a and g_>e: s.C[a:b,e:g_]=np.maximum(s.C[a:b,e:g_],v_[a-Y:b-Y,e-X:g_-X].astype(np.uint8))
    def le(s,x,y,bl=.35):
        C=cv2.GaussianBlur(s.C,(0,0),bl) if bl else s.C; n=len(x); m=int(math.ceil(n/8192))*8192; X=np.full(m,-9,f4); Y=X.copy(); X[:n]=(x-s.b[0])*s.d-.5; Y[:n]=(y-s.b[1])*s.d-.5; return (cv2.remap(C,X.reshape(-1,8192),Y.reshape(-1,8192),cv2.INTER_LINEAR).ravel()[:n]/255.).astype(f4)
class Mapa:
    def __init__(s,pecas,cena=()):
        s.pc=pecas; s.il=[i for p in pecas for i in p.I]; s.e=empacota(s.il,RES); M,I=pinta_mapa(s.il,RES); s.m=I>=0; s.I=I[s.m]; s.P,s.N,s.UV,s.QA,s.K=[M[k][s.m] for k in('P','N','UV','QA','K')]; s.q,s.mao,s.fu=s.K.T; s.q=np.clip(s.q,0,1)**np.array([i.get('pot',1) for i in s.il],f4)[s.I]; s.x,s.p,s.z=s.P[:,0],-s.P[:,1],s.P[:,2]; s.ppm=np.array([i['ppm'] for i in s.il],f4)[s.I]; T=np.array([i['tipo'] for i in s.il]); s.T=T; s.tipo=lambda *n:np.isin(T,n)[s.I]; s.n=len(s.x); s.viz=distance_transform_edt(~s.m,return_distances=False,return_indices=True)
        s.ao=s.assa_ao(cena)
    def cheio(s,v): A_=np.zeros(s.m.shape+v.shape[1:],f4); A_[s.m]=v; return A_[s.viz[0],s.viz[1]]
    def assa_ao(s,cena):
        R=1024; bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; im=bpy.data.images.new('ao',R,R,float_buffer=True,is_data=True); mt=bpy.data.materials.new('a'); mt.use_nodes=True; n=mt.node_tree.nodes.new('ShaderNodeTexImage'); n.image=im; mt.node_tree.nodes.active=n; o=malha_bl('tudo',s.pc,mt); ot=bpy.data.materials.new('b'); [malha_bl('c',[c],ot) for c in cena]
        W=bpy.data.worlds.new('w'); sc.world=W; W.light_settings.distance=.018; sc.render.engine='CYCLES'; sc.cycles.samples=48; sc.cycles.use_denoising=False; bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o; bpy.ops.object.bake(type='AO',margin=6); a=np.empty(R*R*4,f4); im.pixels.foreach_get(a); a=a.reshape(R,R,4)[::-1,:,0]; a=cv2.bilateralFilter(a.copy(),5,.12,2); return cv2.resize(a,(RES,RES),interpolation=cv2.INTER_LINEAR)[s.m]
    def grava(s,nome,c,r,me,h,forca=3.):      # h em metros
        H=s.cheio(h.astype(f4)); pp=s.cheio(s.ppm); gx=np.zeros_like(H); gy=np.zeros_like(H); gx[:,1:-1]=(H[:,2:]-H[:,:-2])/2; gy[1:-1]=(H[2:]-H[:-2])/2; I=np.full(s.m.shape,-1,np.int32); I[s.m]=s.I; bx=np.zeros_like(s.m); bx[:,1:-1]=(I[:,2:]!=I[:,:-2]); by=np.zeros_like(s.m); by[1:-1]=(I[2:]!=I[:-2]); gx[bx]=0; gy[by]=0; n=np.stack([-gx*pp*forca,gy*pp*forca,np.ones_like(H)],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True); n=n[s.viz[0],s.viz[1]] if 0 else n
        D='/tmp/tx'; os.makedirs(D,exist_ok=True); esc=lambda k,a,q:cv2.imwrite(f'{D}/{nome}_{k}.png',a[...,::-1]); esc('cor',u8(s.cheio(np.clip(c,.0015,.95))**(1/2.2)),95); esc('normal',u8(n*.5+.5),95); esc('orm',u8(s.cheio(np.stack([np.clip(.25+.75*s.ao,0,1),np.clip(r,.045,1),np.clip(me,0,1)],1))),93); print(nome,'albedo',c.mean(0).round(3),'rug',round(float(r.mean()),2),'inclinação',round(float(np.abs(n[...,:2]).mean()),3),flush=True)
def malha_bl(nome,pecas,mat,rel=False):
    V=[];N=[];T=[];F=[];b=0
    for p in pecas:
        for i in p.I: V.append(i['P']-(p.o if rel else 0)); N.append(i['N']); T.append(i.get('T',np.zeros((len(i['P']),2)))); F+=[tuple(v+b for v in f) for f in i['F']]; b+=len(i['P'])
    V,N,T=map(np.concatenate,(V,N,T)); m=bpy.data.meshes.new(nome); m.from_pydata(V.tolist(),[],F); u=m.uv_layers.new(name='UVMap'); li=np.empty(len(m.loops),np.int32); m.loops.foreach_get('vertex_index',li); u.data.foreach_set('uv',T[li].astype(f4).ravel()); m.polygons.foreach_set('use_smooth',np.ones(len(m.polygons),bool)); m.normals_split_custom_set_from_vertices(N.tolist()); m.materials.append(mat); o=bpy.data.objects.new(nome,m); bpy.context.scene.collection.objects.link(o)
    if rel: o.location=pecas[0].o
    return o
def exporta(arq,nome,pecas):
    bpy.ops.wm.read_factory_settings(use_empty=True); mt=bpy.data.materials.new(nome); mt.use_nodes=True; nt=mt.node_tree; b=nt.nodes['Principled BSDF']; im=lambda k,d:(lambda n:(setattr(n,'image',bpy.data.images.load(f'/tmp/tx/{nome}_{k}.png')),setattr(n.image.colorspace_settings,'name','Non-Color' if d else 'sRGB'),n)[2])(nt.nodes.new('ShaderNodeTexImage')); c=im('cor',0); o=im('orm',1); n=im('normal',1); nt.links.new(c.outputs[0],b.inputs['Base Color']); s=nt.nodes.new('ShaderNodeSeparateColor'); nt.links.new(o.outputs[0],s.inputs[0]); nt.links.new(s.outputs[1],b.inputs['Roughness']); nt.links.new(s.outputs[2],b.inputs['Metallic']); nm=nt.nodes.new('ShaderNodeNormalMap'); nt.links.new(n.outputs[0],nm.inputs[1]); nt.links.new(nm.outputs[0],b.inputs['Normal'])
    g=bpy.data.node_groups.new('glTF Material Output','ShaderNodeTree'); g.interface.new_socket('Occlusion',in_out='INPUT',socket_type='NodeSocketFloat'); q=nt.nodes.new('ShaderNodeGroup'); q.node_tree=g; nt.links.new(s.outputs[0],q.inputs[0])
    for p in pecas: malha_bl(p.nome,[p],mt,True)
    bpy.ops.export_scene.gltf(filepath=arq,export_format='GLB',export_yup=True,export_image_format='JPEG',export_image_quality=90,export_tangents=True); print(arq.split('/')[-1],round(os.path.getsize(arq)/1e6,1),'MB',[(p.nome,p.tri()) for p in pecas],'soma',sum(p.tri() for p in pecas),flush=True)
# ================================================================ metal
def base(M):      # o que toda fechadura usada tem: risco de chave em volta do rasgo, varrida do molho pendurado, pano, batida, dedo
    r=np.random.default_rng(M.sd); u=M.uso; X=Tela(-.034,.034,-.115,.160,sd=M.sd+1); D=Tela(-.034,.034,-.115,.160,sd=M.sd+2)
    for k in range(int(70*u)): a=r.random()*6.28; R=.0035+.0125*r.random()**1.3; X.livre(R*math.cos(a),R*math.sin(a),r.normal(-1.25,.42) if r.random()<.72 else r.random()*6.28,.0015+.007*r.random()**2,r.normal(0,.5),.30+.70*r.random()**1.8,1+(r.random()<.35))
    for k in range(int(46*u)): R=r.normal(.034,.010); X.arco(r.normal(0,.0012),r.normal(-.002,.002),max(.017,R),-1.571+r.normal(0,.22),r.normal(0,.35),.16+.55*r.random()**2)
    for k in range(int(170*u)): X.arco(r.uniform(-.05,.05),r.uniform(-.14,.20),r.uniform(.03,.13),r.random()*6.28,r.uniform(.08,.5),.04+.16*r.random()**2)
    for k in range(int(9*u)): X.livre(r.uniform(-.02,.02),r.uniform(-.09,.135),r.normal(-1.57,.5),.004+.022*r.random(),r.normal(0,.3),.6+.4*r.random(),2)
    for x,z,a in M.dedos: D.digital(x,z,a)
    Y=Tela(-.01,.24,-.036,.036,sd=M.sd+3); E=Tela(-.01,.24,-.036,.036,sd=M.sd+4)      # alavanca aberta no plano: u ao longo, v em volta
    for k in range(int(260*u)): Y.livre(r.uniform(.03,.20),r.uniform(-.033,.033),r.normal(1.45,.45) if r.random()<.6 else r.normal(0,.35),.002+.014*r.random()**2,r.normal(0,.5),.05+.30*r.random()**2.4)
    for k in range(int(12*u)): Y.livre(r.uniform(.05,.20),r.uniform(-.03,.03),r.normal(.2,.6),.003+.010*r.random(),r.normal(0,.3),.5+.4*r.random())
    for k in range(4): E.digital(r.uniform(.08,.17),r.uniform(-.02,.02),1.57+r.normal(0,.4))
    al=M.tipo('macaneta')&(M.UV[:,0]>-.02); pl=~M.tipo('macaneta')&(M.N[:,1]<-.35); M.ris=np.where(pl,X.le(M.x,M.z),0)+np.where(al,Y.le(M.UV[:,0],M.UV[:,1]),0); M.dig=np.where(pl,D.le(M.x,M.z,.8),0)+np.where(al,E.le(M.UV[:,0],M.UV[:,1],.8),0)
    M.f1=nuvem(M.P,.021,M.sd+10,5); M.f2=nuvem(M.P,.013,M.sd+20,6,.62); M.f3=nuvem(M.P,.0035,M.sd+30,4); M.mic=nuvem(M.P,.00055,M.sd+40,3,.7); M.pit=smo(1.55,2.3,nuvem(M.P,.0011,M.sd+50,2,.5)); M.cav=smo(.80,.28,M.ao+.06*M.f3); M.rk=np.hypot(M.x,M.z); am=np.zeros(M.n,f4)
    for k in range(int(9*u)):      # mossa rasa
        j=r.integers(M.n); 
        if M.N[j,1]>-.5 and not al[j]: continue
        d=np.linalg.norm(M.P-M.P[j],axis=1); R=r.uniform(.0003,.0011); am-=exp(-(d/R)**2)*R*.05
    M.am=am; ci=M.tipo('miolo','cilindro'); M.qa=np.where(ci,M.rk,M.QA[:,0]); M.ga=np.where(ci,np.arctan2(M.z,M.x)*.006,M.QA[:,1])
def vao(M,c,r,me,h,cor,al=.0012,claro=.75):      # parede de furo: some no escuro; nada desenhado lá dentro
    for t,a in(('vao',al),('chapa_vao',.0045),('miolo_vao',al),('cilindro_vao',.0025)):
        m=M.tipo(t); k=exp(-M.fu[m]/a)*(.55+.45*M.ao[m]); c[m]=L3(*cor)*(claro*k)[:,None]+.0025; r[m]=.42+.35*(1-k); me[m]=k; h[m]=0
def redretg(x,z,W,H,R,cz): qx=np.abs(x)-W/2+R; qz=np.abs(z-cz)-H/2+R; return -(np.hypot(np.maximum(qx,0),np.maximum(qz,0))+np.minimum(np.maximum(qx,qz),0)-R)      # distância para dentro da borda
def m_comum(M):
    M.sd=100; M.uso=1.; M.dedos=[(-.012,.024,.4),(.010,-.036,-.5)]; base(M); al=M.tipo('macaneta'); ci=M.tipo('miolo','cilindro'); ch=M.tipo('chapa'); pf=M.tipo('parafuso')
    limpo=smo(-.35,.95,.42*M.f1+.30*M.f2+.95*M.q+1.25*M.mao+.35*al+.55*ci+.40*exp(-(M.rk/.019)**2)-1.5*M.cav-.28); esc=smo(.55,1.7,-M.f1*.75-.5*M.f2+.9*M.cav-.8*M.mao-.4*ci-.3*M.q)
    vz=(ch|al)*smo(-.05,.55,M.f2*.55+.25*M.f1-1.1*M.mao-.8*M.q-.35*exp(-(M.rk/.03)**2)+.02); bv=smo(-.35,.0,M.f2*.55+.25*M.f1-1.1*M.mao-.8*M.q-.35*exp(-(M.rk/.03)**2)+.02)*(1-vz)
    c=mi(np.ones((M.n,3),f4)*L3(.43,.255,.100),L3(.80,.565,.245),limpo); c=mi(c,L3(.145,.078,.034),esc*.85); c=mi(c,L3(.62,.385,.125),vz*.34); c=mi(c,L3(.16,.085,.036),bv*.16); c*=(1+.045*M.f3+.03*M.mic)[:,None]
    esv=ru2(M.qa/.00011,M.ga/.016,161); r=.34-.13*limpo+.10*esc-.09*vz+.035*M.f3+.05*np.abs(M.mic)+.018*esv; c=mi(c,L3(.86,.64,.30),np.clip(M.ris*1.5,0,1)*.85); r+=.06*M.ris+.05*M.dig*(1-.5*limpo)+.12*M.pit; c=mi(c,c*.60,M.pit*.9); c=mi(c,c*.94,M.dig*.7)
    h=.0000022*M.mic+.0000045*M.f3+.0000005*esv*(1+2*ci)-.0000130*M.ris-.0000085*M.pit+.0000020*vz+M.am; me=np.ones(M.n,f4)
    su=np.clip(M.cav*1.15+.5*smo(1.1,2.,M.f3+1.3*M.cav)*smo(.12,.45,M.cav),0,1)*(1-.8*M.mao); c=mi(c,L3(.030,.021,.014),su*.88); r=mi(r,.78+.05*M.f3,su); me=mi(me,.12,su); h+=.000012*su*(1+.5*M.f3); az=M.cav*smo(.7,1.5,nuvem(M.P,.006,171,3)); c=mi(c,L3(.085,.185,.130),az*.55)
    d=redretg(M.x,M.z,.046,.212,.0228,.022)+np.maximum(0,.0026-M.p)*-.6; ti=ch*smo(-.0001,.00022,.0011*nuvem(M.P,(.016,.016,.024),181,4)-.00045-d+.0010*smo(.0012,.0002,M.p)); ti=np.maximum(ti,pf*(M.cav>.45)*smo(.2,.6,nuvem(M.P,.002,185,2))*.8); c=mi(c,L3(.034,.100,.074)*(1+.10*M.f3[:,None]),ti); r=mi(r,.40+.05*M.f3,ti); me=me*(1-ti); h+=.000035*ti      # borrão da tinta da porta na beirada
    vao(M,c,r,me,h,(.62,.42,.18)); f=M.tipo('parafuso_fundo'); c[f]=L3(.020,.014,.010); r[f]=.85; me[f]=.1; q=M.tipo('quebra'); return c,r,me,h
def m_reforcada(M):
    M.sd=200; M.uso=.75; M.dedos=[(-.013,.052,.3),(.014,.040,-.4),(-.010,-.044,.2)]; base(M); al=M.tipo('macaneta'); ci=M.tipo('miolo','cilindro'); ch=M.tipo('chapa'); re=M.tipo('copo','rosca')
    b1=ru2(M.qa/.000085,M.ga/.030,261); b2=ru2(M.qa/.00024,M.ga/.055,262); b3=ru2(M.qa/.0011,M.ga/.09,263); b1=.75*b1+.65*ru2(M.qa/.00007,M.ga/.009,264); b2=.6*b2+.5*ru2(M.qa/.00016,M.ga/.020,265); esv=.85*b1+.30*b2; go=np.clip(M.mao*.8+ch*exp(-((M.x+.002)/.016)**2-((M.z-.055)/.016)**2)*.5,0,1)
    c=np.ones((M.n,3),f4)*L3(.545,.535,.515)*(1+.058*esv+.012*b3+.035*M.f1)[:,None]; c=mi(c,L3(.60,.585,.555),M.q*.6); r=.325+.060*esv+.006*b3+.030*M.f2-.075*M.q-.055*M.mao; me=np.ones(M.n,f4); h=.0000019*b1+.0000009*b2-.0000070*M.ris-.000005*M.pit*.5+M.am*.8
    c=mi(c,L3(.72,.71,.69),np.clip(M.ris*1.1,0,1)*.45); r+=.10*M.ris; gd=smo(-.2,1.4,M.f1+.8*go)*go; r+=.12*gd+.13*M.dig; c=mi(c,c*L3(.80,.775,.73),np.clip(gd*.75+M.dig*.55,0,1))      # gordura de mão
    ma=smo(.9,2.0,.55*nuvem(M.P,.004,271,5,.7)+2.2*M.cav+.5*smo(-.045,-.092,M.z)+.5*M.pit); c=mi(c,L3(.300,.180,.095),ma*.55); r+=.12*ma      # chá de ferrugem
    go2=nuvem(M.P,(.0045,.0045,.0045),281,2); an=smo(.10,0,np.abs(go2-1.15))*ch; c=mi(c,c*1.05,an*.10); r+=.018*an+.010*smo(1.15,1.3,go2)*ch      # marca de gota seca
    su=np.clip(M.cav*1.1,0,1)*(.75+.25*M.f3).clip(0,1); c=mi(c,L3(.034,.029,.024),su*.85); r=mi(r,.72,su*.9); me=mi(me,.2,su*.9); p=M.tipo('parafuso'); c[p]*=L3(.90,.90,.92); c*=(1-.10*ci)[:,None]; h+=.000003*M.mic*ci*.3
    vao(M,c,r,me,h,(.46,.45,.43)); return c,r,me,h
def m_multiponto(M):
    M.sd=300; M.uso=.55; M.dedos=[(-.009,.050,.3),(.009,-.034,-.5),(.006,.118,.1)]; base(M); al=M.tipo('macaneta'); ci=M.tipo('miolo','cilindro'); ch=M.tipo('chapa'); g1=ru3(M.P,.00042,361); g2=ru3(M.P,.00021,362); gr=.7*g1+.45*g2
    gasta=smo(.90,.97,M.q*.92+.05*M.f2+.05*M.f3+.05*M.mao*M.q-.06); pol=np.clip(M.mao*.75*smo(-1.2,1.,M.f1)+smo(.35,.95,M.q)*.35+.35*ch*exp(-(M.rk/.022)**2),0,1)
    c=np.ones((M.n,3),f4)*L3(.0125,.0123,.0122)*(1+.07*M.f1+.05*M.f3+.05*g2)[:,None]; r=.45+.035*M.f2+.040*g2-.19*pol; me=np.zeros(M.n,f4); h=.0000016*g1+.0000014*g2-.0000030*pol*g1
    ra=np.clip(M.ris*1.25,0,1); c=mi(c,L3(.115,.112,.106),ra*(1-gasta)*.85); r+=(-.10*ra+.10*M.dig); c=mi(c,L3(.022,.021,.020),M.dig*.6); h-=.000006*M.ris; fu=smo(.62,.85,ra)*ch; gasta=np.maximum(gasta,fu*.8)      # risco fundo chega no metal
    mt_=L3(.42,.41,.39)*(1+.06*M.f3)[:,None]; bo=smo(.74,.92,M.q*.92+.05*M.f2+.05*M.f3+.05*M.mao*M.q-.06)*(1-gasta); c=mi(c,L3(.045,.044,.043),bo*.6); c=mi(c,mt_,gasta); r=mi(r,.36+.05*M.f3,gasta); me=np.maximum(me,gasta); h-=.000022*gasta
    po=smo(.25,.9,M.N[:,2])*smo(-1.2,.8,M.f2)*(1-.8*M.mao); po=np.maximum(po,M.cav*.45); c=mi(c,L3(.115,.108,.098),po*.30); r=mi(r,.86,po*.6)
    n1=ru2(M.qa/.00008,M.ga/.010,371); cn=L3(.47,.445,.405)*(1+.025*n1+.05*M.f2)[:,None]; cn=mi(cn,L3(.66,.64,.60),np.clip(M.ris,0,1)*.5); c=np.where(ci[:,None],mi(cn,L3(.035,.030,.025),M.cav*.8),c); r=np.where(ci,.31+.05*n1+.04*M.f3+.08*M.ris+.4*M.cav,r); me=np.where(ci,1-.8*M.cav,me); h=np.where(ci,.0000012*n1-.000007*M.ris,h)
    vao(M,c,r,me,h,(.40,.38,.35)); q=M.tipo('chapa_vao'); c[q]=.006; me[q]=0; r[q]=.6; return c,r,me,h
def m_mixa(M):
    P=M.P; n1=ru2(M.UV[:,1]/.00007,M.UV[:,0]/.012,461); f1=nuvem(P,.008,462,4); f3=nuvem(P,.0016,466,3); mic=nuvem(P,.0004,470,2); T=Tela(-.01,.2,-.02,.02,sd=9); r_=T.r
    for k in range(260): T.livre(r_.uniform(0,.19),r_.uniform(-.0035,.0035),r_.normal(0,.35),.001+.006*r_.random()**2,r_.normal(0,.4),.1+.6*r_.random()**2)
    ri=T.le(M.UV[:,0],M.UV[:,1]); lim=smo(-.022,-.006,-M.p); c=np.ones((M.n,3),f4)*L3(.50,.50,.505)*(1+.06*n1+.06*f1)[:,None]; c=mi(c,L3(.30,.24,.19),smo(.4,1.6,f1+.4*f3)*.55); c=mi(c,L3(.70,.70,.70),np.clip(ri+M.q*.5,0,1)*.6); r=.25+.05*n1+.06*f3+.08*ri; me=np.ones(M.n,f4); h=.0000010*n1-.000005*ri+.0000015*f3; fe=smo(1.2,1.9,f3+.5*f1); c=mi(c,L3(.17,.070,.028),fe*.8); r=mi(r,.8,fe); me=mi(me,.1,fe)
    F=M.tipo('fita'); u=M.UV[:,0]; v=M.UV[:,1]; fase=((u+v*.18)/.0085)%1; em=exp(-((np.minimum(fase,1-fase))/.045)**2); ds=(fase<.10)*(fase>.0); ru_=ru2((u+v*.5)/.0011,v/.006,471); ru4=nuvem(P,.0011,472,3); gas=smo(.5,1.6,nuvem(P,.012,476,4)+.35*ru4); cf=np.ones((M.n,3),f4)*L3(.019,.0185,.018)*(1+.12*ru4)[:,None]; cf=mi(cf,L3(.075,.068,.060),gas*.55); cf=mi(cf,L3(.105,.090,.072),em*smo(-.3,1.,ru4)*.65); rf=.50+.06*ru4-.10*gas+.20*em; hf=.00005*smo(.0,.09,fase)*smo(1.,.93,fase)*0+.00007*np.where(fase<.06,fase/.06,1-.35*fase)+.000010*ru_*(.4+.6*smo(.5,1.5,ru_))+.0000045*ru4
    c[F]=cf[F]; r[F]=rf[F]; me[F]=0; h[F]=hf[F]; q=M.tipo('quebra'); g=nuvem(P,.00016,481,2,.8); c[q]=(L3(.60,.60,.60)*(1+.18*g)[:,None])[q]; r[q]=(.42+.10*g)[q]; h[q]=(.000022*g)[q]; return c,r,me,h
# ================================================================ porta
def veio(x,z,sd,esc=1.):      # tábua serrada: arco de catedral, lenho tardio escuro, fibra e poro
    P=np.stack([x,0*x,z],1).astype(f4); w=x+.0035*ru3(P,(.05,1,.16),sd)+.0008*ru3(P,(.012,1,.07),sd+1); d=np.sqrt((w+.075)**2+((z-.09)*.30)**2+1e-7)/(.0058*esc)+.75*ru3(P,(.045,1,.12),sd+2)+.10*ru3(P,(.006,1,.05),sd+6); a=d%1; d2=d+.22*ru2(d*.9,z/.5,sd+7); a=d2%1; fo=.35+.65*(np.sin(np.floor(d2)*12.9898)*43758.5453%1); anel=smo(.0,.78,a)*smo(1.,.90,a)*fo; fi=ru2(w/.00022,z/.022,sd+3); fi2=ru2(w/.0007,z/.05,sd+4); po=smo(1.25,1.9,ru2(w/.00020,z/.0032,sd+5)+.3*anel); return anel,fi,fi2,po
def p_comum(M):
    x,z=M.x,M.z; P=M.P; X=np.where(M.tipo('frente'),M.UV[:,0],x); an,fi,fi2,po=veio(X,z,500); f1=nuvem(P,.045,510,5); f2=nuvem(P,(.020,.020,.026),520,7,.66); f3=nuvem(P,.0045,530,4); mic=nuvem(P,.0010,540,3); trav=(X<-.088)&(z<-.098)&(z>-.160); a=np.where(trav,z,X); b=np.where(trav,X,z)
    mad=mi(np.ones((M.n,3),f4)*L3(.265,.140,.066),L3(.120,.056,.026),np.clip(.75*an+.16*fi+.1*fi2,0,1)); mad=mi(mad,L3(.040,.022,.012),po*.7); mad*=(1+.10*f1)[:,None]; hm=-.00003*po+.000012*fi-.00003*an
    dl=np.abs(redretg(x,z,.046,.212,.0228,.022)); perto=exp(-(np.maximum(0,-redretg(x,z,.046,.212,.0228,.022))/.0045)**1.); ch=exp(-(np.hypot(x-.004,(z+.018)/1.6)/.034)**2); d=f2*.36+.12*f1+.42*M.q+.20*perto+.13*ch+.10*smo(.045,.060,X)-.60; j1=.022*nuvem(P,.006,550,4); j2=.03*nuvem(P,.010,560,4)
    k1=smo(0,.010,d); k2=smo(0,.010,d-.085+2.4*j1); k3=smo(0,.012,d-.125+2.*j2+2.4*j1); k4=smo(0,.014,d-.140+j1*3.+j2)
    aw=a+.0009*ru3(P,.022,573); md=.35+.65*smo(-1.2,1.2,ru3(P,(.018,.018,.03),574)); pin=md*(.7*ru2(aw/.00055,b/.016,571)+.5*ru2(aw/.00030,b/.007,576)); pin2=ru2(aw/.0034,b/.030,572)*md; vd=mi(np.ones((M.n,3),f4)*L3(.028,.092,.068),L3(.050,.135,.100),smo(-1.4,1.6,f1+.06*pin2)); vd*=(1+.045*pin+.04*f3)[:,None]; cr=L3(.52,.445,.315)*(1+.06*f1+.04*f3)[:,None]; az=L3(.105,.200,.265)*(1+.08*f3)[:,None]; ocr=L3(.40,.255,.115)*(1+.08*f3)[:,None]
    c=mi(vd,cr,k1); c=mi(c,az,k2); c=mi(c,ocr,k3); c=mi(c,mad,k4); al=.000100*(1-k1)+.000095*(1-k2)+.000085*(1-k3)+.000080*(1-k4); ab=smo(-.040,-.004,d)*(1-k1); al+=.000040*ab      # beirada da casca levanta
    h=al+(1-k4)*(.0000085*pin+.000008*pin2)+k4*hm+.0000040*f3+.0000015*mic; r=.33+.07*smo(-1,1.5,f1)+.04*f3+.02*pin+.14*k1+.10*k3+.10*k4
    V=np.random.default_rng(58).random((5200,2))*[.32,.40]+[-.23,-.20]; q=np.stack([X+.0016*nuvem(P,.006,580,2),z+.0016*nuvem(P,.006,585,2)],1); dd,_=cKDTree(V).query(q,k=2,workers=-1); tr=smo(.00026,.00004,(dd[:,1]-dd[:,0]).astype(f4))*smo(.7,1.5,nuvem(P,.040,590,3)+.3*(M.fu>.004))*(1-k1); h-=.00004*tr; c=mi(c,c*.32,tr*.75)      # craquelado só em mancha
    T=Tela(-.21,.115,-.19,.19,9000,61); g=T.r
    for x0,z0,l in((-.0935,.135,.018),(-.0965,.040,.026),(-.121,-.030,.013),(-.150,.098,.010),(.041,-.095,.016),(-.045,.150,.012)): T.C[:]=T.C; [cv2.circle(T.C,(int((x0+.00025*math.sin(s*9)+.21)*9000),int((z0-s*l+.19)*9000)),int((.0007+.0010*s**5)*9000),255,-1,cv2.LINE_AA) for s in np.linspace(0,1,120)]
    es=T.le(X,z,5.); h+=.00026*np.sqrt(es)*(1-k1); R=Tela(-.21,.115,-.19,.19,12000,62); g=R.r
    for k in range(130): R.arco(g.normal(0,.004),g.normal(-.002,.004),g.uniform(.026,.062),-1.57+g.normal(0,.28),g.normal(0,.30),.12+.5*g.random()**2)      # molho de chave batendo na tinta
    for k in range(70): R.livre(g.uniform(-.2,.06),g.uniform(-.18,.18),g.normal(-1.5,.7),.004+.03*g.random()**2,g.normal(0,.4),.1+.5*g.random()**2)
    ri=R.le(X,z); c=mi(c,np.maximum(c*1.5,.02)+.02,ri*.42*(1-k4)); h-=.000016*ri; r+=.10*ri
    mao=np.clip(exp(-(np.hypot((x+.052)/.050,(z-.050)/.030))**2)+.8*exp(-(np.maximum(0,-redretg(x,z,.046,.212,.0228,.022))/.010)),0,1)*smo(-1.4,1.2,f1+.5*f3); c=mi(c,c*L3(.52,.46,.40),mao*.62); r-=.09*mao*(1-k4); su=np.clip(smo(.86,.35,M.ao+.05*f3)+.55*smo(.004,.0105,M.fu)*smo(-.6,1.2,f3+.6*f1)+.75*(ab*smo(-.5,1.,f3))*.6,0,1); c=mi(c,L3(.040,.033,.025),su*.62); r=mi(r,.72,su*.7); lin=k1*(1-smo(.008,.030,d)); c=mi(c,L3(.060,.045,.030),lin*.45)
    q=M.tipo('corte'); c[q]=(mad*1.15)[q]; h[q]=(hm+.00002*fi)[q]; r[q]=.75; return c,r,np.zeros(M.n,f4),h
def p_reforcada(M):
    x,z=M.x,M.z; P=M.P; X=np.where(M.tipo('frente'),M.UV[:,0],x); an,fi,fi2,po=veio(X,z,600,1.15); f1=nuvem(P,.050,610,5); f2=nuvem(P,.018,620,5,.6); f3=nuvem(P,.0040,630,4); mic=nuvem(P,.0009,640,2)
    c=mi(np.ones((M.n,3),f4)*L3(.250,.112,.046),L3(.088,.034,.014),np.clip(.10+.80*an+.20*fi+.16*fi2,0,1)); chama=ru2(X/.030+.5*f1,z/.010,651); c*=(1+.07*chama+.10*f1)[:,None]; c=mi(c,L3(.022,.010,.005),po*.80); W=-redretg(x,z,.056,.232,.0045,.026); mao=np.clip(exp(-(np.hypot((x+.060)/.055,(z-.062)/.034))**2)+.65*exp(-np.maximum(0,W)/.012),0,1); ga=smo(.35,1.05,mao*1.0+.35*f2+.12*f1-.05)*(W>-.001); ga=np.maximum(ga,smo(.45,.75,M.q*.7+.22*f2)); c=mi(c,(c*1.30+L3(.045,.030,.018)),ga*.75); c=mi(c,c*L3(.60,.53,.46),mao*smo(-.4,1.2,f3+f1)*.55)
    h=-.000020*po*(1+.8*ga)+.0000060*fi*(.35+ga)-.000010*an*(.4+.6*ga)+.0000085*nuvem(P,.0032,660,2)*(1-ga)-.000014*ga; r=.30+.035*f1+.03*f3+.02*mic+.25*ga+.12*po
    R=Tela(-.21,.12,-.19,.19,12000,63); g=R.r
    for k in range(80): R.arco(g.normal(0,.004),g.normal(-.002,.004),g.uniform(.038,.070),-1.57+g.normal(0,.25),g.normal(0,.28),.10+.45*g.random()**2)
    for k in range(320): R.arco(g.uniform(-.3,.2),g.uniform(-.3,.3),g.uniform(.08,.30),g.random()*6.28,g.uniform(.04,.25),.04+.18*g.random()**2)
    for k in range(16): R.livre(g.uniform(-.2,.05),g.uniform(-.17,.17),g.normal(-1.5,.6),.006+.03*g.random(),g.normal(0,.3),.45+.4*g.random())
    ri=R.le(X,z); c=mi(c,c*1.35+.018,ri*.55); h-=.000010*ri; r+=.12*ri; su=np.clip(smo(.86,.35,M.ao)+smo(.0008,.0035,M.fu)*.8,0,1); c=mi(c,L3(.018,.012,.008),su*.65); r=mi(r,.7,su*.7); pz=smo(.6,1.7,f2+.5*f3)*.35; r+=.10*pz; q=M.tipo('corte'); c[q]=(c*1.35)[q]; r[q]=.72; return c,r,np.zeros(M.n,f4),h
def p_multiponto(M):
    x,z=M.x,M.z; P=M.P; fr=M.tipo('frente'); X=np.where(fr,M.UV[:,0],x); f1=nuvem(P,.060,710,5); f2=nuvem(P,.020,720,5); f3=nuvem(P,.0045,730,4); ca=ru3(P,.0024,740)+.5*ru3(P,.0011,741); c=np.ones((M.n,3),f4)*L3(.310,.283,.245)*(1+.020*f1+.012*f3)[:,None]; r=.27+.025*f1+.02*f3+.012*ca; h=.0000042*ca+.0000008*ru3(P,.00045,742); me=np.zeros(M.n,f4); W=-redretg(x,z,.040,.262,.003,.020)
    mao=np.clip(exp(-(np.hypot((x+.060)/.050,(z-.060)/.030))**2)+.5*exp(-np.maximum(0,W)/.010),0,1)*smo(-1.2,1.3,f2+.5*f3); c=mi(c,c*L3(.80,.75,.67),mao*.50); r+=.06*mao; D=Tela(-.21,.15,-.19,.19,14000,71); [D.digital(a,b,g,.9) for a,b,g in((-.046,.118,.3),(-.031,.128,.1),(-.040,-.020,-.5),(-.075,.030,1.2),(.031,.058,-.2),(-.034,.012,.6))]; dg=D.le(X,z,.8)*fr; r+=.11*dg; c=mi(c,c*.90,dg*.6)
    R=Tela(-.21,.15,-.19,.19,12000,72); g=R.r
    for k in range(36): R.arco(g.normal(0,.004),g.normal(-.002,.004),g.uniform(.030,.055),-1.57+g.normal(0,.22),g.normal(0,.22),.08+.35*g.random()**2)
    for k in range(240): R.arco(g.uniform(-.3,.2),g.uniform(-.3,.3),g.uniform(.08,.30),g.random()*6.28,g.uniform(.04,.25),.04+.14*g.random()**2)
    ri=R.le(X,z)*fr; c=mi(c,c*1.18+.02,ri*.5); r+=.10*ri; h-=.000006*ri
    for k in range(5): a,b=g.uniform(-.2,.04),g.uniform(-.17,-.05); t=smo(.0016,.0004,np.abs((z-b)-.25*(X-a)+.0006*f3)+.0*x)*smo(.016,.006,np.abs(X-a))*smo(-.4,.9,f3)*fr; c=mi(c,L3(.05,.045,.04),t*.45); r+=.1*t      # raspão de borracha
    fil=fr&(np.abs(X+.118)<.0036); b1=ru2(X/.00009,z/.03,751); c[fil]=(L3(.50,.485,.46)*(1+.06*b1+.04*f2)[:,None])[fil]; r[fil]=(.30+.05*b1+.03*f3)[fil]; me[fil]=1; h[fil]=(.0000013*b1)[fil]; su=np.clip(smo(.86,.35,M.ao)+(fr&(np.abs(X+.118)<.0046)&~fil)*.9,0,1); c=mi(c,L3(.040,.035,.030),su*.60); r=mi(r,.7,su*.6)
    lt=fr&(M.p<-.0055); b2=ru2(z/.00012,M.p/.02,761); c[lt]=(L3(.40,.40,.395)*(1+.05*b2+.07*f2)[:,None])[lt]; r[lt]=(.42+.05*f3)[lt]; me[lt]=1; h[lt]=(.000001*b2)[lt]; bo=fr&(M.p<-.0150)&(M.p>-.0245); c[bo]=.014; me[bo]=0; r[bo]=.78; q=M.tipo('corte'); c[q]=(L3(.33,.33,.325)*(1+.08*f2)[:,None])[q]; me[q]=1; r[q]=.5; return c,r,me,h
if __name__=='__main__':
    n=sys.argv[1]; pt=len(sys.argv)>2; t0=time.time()
    if n=='mixa': L=list(mixas()); O=[p.o.copy() for p in L]; M=Mapa(L); M.grava('mixa',*m_mixa(M)); exporta(f'{AQ}/mixa.glb','mixa',L)
    elif pt: L=[porta(n)]; M=Mapa(L,globals()[n]()); M.grava('porta_'+n,*globals()['p_'+n](M)); exporta(f'{AQ}/porta-{n}.glb','porta_'+n,L)
    else: L=list(globals()[n]()); M=Mapa(L,[porta(n)]); M.grava(n,*globals()['m_'+n](M)); exporta(f'{AQ}/fechadura-{n}.glb',n,L)
    print(round(time.time()-t0),'s')
