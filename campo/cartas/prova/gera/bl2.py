import bpy,sys,math,random
import numpy as np
from mathutils import Vector
A=sys.argv[sys.argv.index('--')+1:];cena,saida,larg,amos=A[0],A[1],int(A[2]),int(A[3]);D='/tmp/g/'
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;C=S.collection
S.render.engine='CYCLES';S.cycles.device='CPU';S.cycles.samples=amos;S.cycles.use_denoising=True;S.cycles.use_adaptive_sampling=True;S.cycles.max_bounces=6;S.render.threads_mode='AUTO'
try:S.cycles.denoiser='OPENIMAGEDENOISE'
except Exception as e:print(e)
mm=.01 # 1 mm = 1 cm de Blender
img=lambda n,cs='sRGB':(lambda i:(setattr(i.colorspace_settings,'name',cs),i)[1])(bpy.data.images.load(D+n,check_existing=True))
class N:
    def __init__(s,nome): s.m=bpy.data.materials.new(nome);s.m.use_nodes=True;s.t=s.m.node_tree;s.t.nodes.clear()
    def n(s,tipo,ent={},**k):
        x=s.t.nodes.new('ShaderNode'+tipo)
        for a,b in k.items(): setattr(x,a,b)
        for a,b in ent.items():
            q=x.inputs[a]
            if hasattr(b,'links') or b.__class__.__name__.startswith('NodeSocket'): s.t.links.new(b,q)
            else: q.default_value=b
        return x
    def math(s,op,a,b=0.,c=0.): x=s.n('Math',{0:a,1:b},operation=op);x.inputs[2].default_value=c if not hasattr(c,'links') else 0;return x.outputs[0]
    def vm(s,op,a,b=(0,0,0)): return s.n('VectorMath',{0:a,1:b},operation=op)
    def mix(s,f,a,b,modo='MIX'):
        x=s.t.nodes.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type=modo
        for i,v in((0,f),(6,a),(7,b)):
            if v.__class__.__name__.startswith('NodeSocket'): s.t.links.new(v,x.inputs[i])
            else: x.inputs[i].default_value=v
        return x.outputs[2]
    def rampa(s,f,cs):
        x=s.n('ValToRGB',{0:f});e=x.color_ramp.elements
        while len(e)<len(cs): e.new(.5)
        for q,(p,c) in zip(e,cs): q.position=p;q.color=(*c,1)
        return x.outputs[0]
    def sai(s,sh,disp=None):
        o=s.n('OutputMaterial');s.t.links.new(sh,o.inputs[0]);return s.m
def mat_carta(nome,frente,verso,tipo):
    """frente, verso e borda numa malha só; a borda gasta mostra o miolo branco"""
    M=N(nome);uv=M.n('UVMap',uv_map='uv').outputs[0];fa=M.n('Attribute',attribute_name='lado').outputs['Fac'];de=M.n('Attribute',attribute_name='gasto').outputs['Fac']
    f=M.n('TexImage',{0:uv},image=img(frente),interpolation='Cubic').outputs[0];v=M.n('TexImage',{0:uv},image=img(verso),interpolation='Cubic').outputs[0]
    co=M.n('TexCoord').outputs['Object'];fib=M.n('TexNoise',{'Vector':M.vm('MULTIPLY',co,(1,1,1)).outputs[0],'Scale':900.,'Detail':5.,'Roughness':.7}).outputs[0];fib2=M.n('TexNoise',{'Vector':M.vm('MULTIPLY',co,(180,2400,900)).outputs[0],'Scale':1.,'Detail':3.}).outputs[0]
    base=M.mix(M.math('GREATER_THAN',fa,.5),v,f)
    # gasto: o ruído come a tinta de fora para dentro
    g=M.math('ADD',de,M.math('MULTIPLY',M.math('SUBTRACT',fib,.5),1.5));g=M.n('MapRange',{0:g,1:.62,2:.80}).outputs[0]
    miolo=M.mix(fib2,(.62,.56,.47,1) if tipo=='velha' else (.80,.78,.74,1),(.86,.80,.70,1) if tipo=='velha' else (.97,.96,.93,1));cor=M.mix(g,base,miolo)
    r_=.62 if tipo=='velha' else .30;ris=M.n('TexNoise',{'Vector':M.vm('MULTIPLY',co,(300,14,1)).outputs[0],'Scale':1.,'Detail':6.}).outputs[0];ris=M.n('MapRange',{0:ris,1:.60,2:.72,3:0.,4:.25}).outputs[0]
    bump=M.n('Bump',{'Height':fib,'Strength':.10 if tipo!='velha' else .22,'Distance':.0004}).outputs[0]
    if tipo=='prisma':
        rel=M.n('TexImage',{0:uv},image=img('heroi_relevo.png','Non-Color')).outputs[0];h=M.math('MULTIPLY',rel,M.math('GREATER_THAN',fa,.5));bump=M.n('Bump',{'Height':h,'Strength':.55,'Distance':.0022,'Normal':bump}).outputs[0]
    bs=M.n('BsdfPrincipled',{'Base Color':cor,'Roughness':M.math('ADD',r_,ris),'Normal':bump,'Coat Weight':0. if tipo=='velha' else .5,'Coat Roughness':.14,'Specular IOR Level':.25 if tipo=='velha' else .5})
    sh=bs.outputs[0]
    if tipo in('holo','prisma'):
        # grade de difração de mentira: a cor sai do ângulo olho, carta e luz
        ma=M.n('TexImage',{0:uv},image=img('holo.png' if tipo=='holo' else 'heroi_prisma.png','Non-Color')).outputs[0];ge=M.n('NewGeometry')
        inc=ge.outputs['Incoming'];L=Vector((-.45,.62,.64)).normalized();ha=M.vm('ADD',inc,tuple(L)).outputs[0];tr=M.n('VectorTransform',{0:ha},vector_type='VECTOR',convert_from='WORLD',convert_to='OBJECT').outputs[0];xy=M.n('SeparateXYZ',{0:tr});hx_,hy=xy.outputs[0],xy.outputs[1]
        P=M.n('SeparateXYZ',{0:uv});ux,uy=P.outputs[0],P.outputs[1]
        if tipo=='holo': # chuva: risco inclinado, fino, com estrela solta
            di=M.math('ADD',M.math('MULTIPLY',ux,1.0),M.math('MULTIPLY',uy,.28));fa_=M.n('TexNoise',{'Vector':M.n('CombineXYZ',{0:M.math('MULTIPLY',di,70.),1:M.math('MULTIPLY',uy,1.6)}).outputs[0],'Scale':1.,'Detail':2.}).outputs[0]
            fase=M.math('ADD',M.math('ADD',M.math('MULTIPLY',hx_,5.2),M.math('MULTIPLY',hy,3.1)),M.math('ADD',M.math('MULTIPLY',di,2.3),M.math('MULTIPLY',fa_,.9)));bri=M.n('MapRange',{0:fa_,1:.40,2:.68,3:.16,4:1.}).outputs[0]
            vo=M.n('TexVoronoi',{'Vector':M.vm('MULTIPLY',uv,(26,36,1)).outputs[0],'Scale':1.},feature='F1');es_=M.n('MapRange',{0:vo.outputs['Distance'],1:.02,2:.13,3:1.,4:0.}).outputs[0];rs=M.n('SeparateColor',{0:vo.outputs['Color']}).outputs[0]
            pis=M.math('POWER',M.math('ADD',.5,M.math('MULTIPLY',M.math('SINE',M.math('ADD',M.math('MULTIPLY',hx_,38.),M.math('MULTIPLY',rs,40.))),.5)),5.);bri=M.math('ADD',bri,M.math('MULTIPLY',M.math('MULTIPLY',es_,pis),3.));forca=1.25
        else: # estilhaço: cada caco tem a sua fase e o seu lado
            ca=M.n('TexImage',{0:uv},image=img('heroi_cacos.png','Non-Color'),interpolation='Closest').outputs[0];an=M.math('MULTIPLY',ca,37.);dirx=M.math('ADD',M.math('MULTIPLY',hx_,M.math('COSINE',an)),M.math('MULTIPLY',hy,M.math('SINE',an)))
            fase=M.math('ADD',M.math('MULTIPLY',dirx,4.6),M.math('ADD',M.math('MULTIPLY',ca,9.),M.math('MULTIPLY',M.math('ADD',M.math('MULTIPLY',ux,M.math('COSINE',an)),M.math('MULTIPLY',uy,M.math('SINE',an))),2.4)));bri=M.math('POWER',M.math('ADD',.5,M.math('MULTIPLY',M.math('SINE',M.math('ADD',M.math('MULTIPLY',dirx,13.),M.math('MULTIPLY',ca,60.))),.5)),2.6);forca=.62
        c=lambda k:M.math('POWER',M.math('ADD',.5,M.math('MULTIPLY',M.math('COSINE',M.math('MULTIPLY',M.math('ADD',fase,k),6.2832)),.5)),1.5);arc=M.n('CombineColor',{0:c(0.),1:c(.34),2:c(.67)}).outputs[0]
        # só brilha perto do reflexo da luz
        cp_=M.vm('LENGTH',M.n('CombineXYZ',{0:hx_,1:hy}).outputs[0]).outputs['Value'];jan=M.n('MapRange',{0:cp_,1:.15,2:1.55,3:1.,4:.22},interpolation_type='SMOOTHSTEP').outputs[0]
        fr=M.math('MULTIPLY',M.math('GREATER_THAN',fa,.5),M.math('SUBTRACT',1.,g));i_=M.math('MULTIPLY',M.math('MULTIPLY',ma,bri),M.math('MULTIPLY',jan,M.math('MULTIPLY',fr,forca)))
        pin=M.mix(.62,f,(1,1,1,1));tom=M.mix(1.,arc,M.n('Gamma',{0:f,1:.55}).outputs[0],'MULTIPLY');gl=M.n('BsdfGlossy',{'Color':tom,'Roughness':.30,'Normal':bump}).outputs[0];em=M.n('Emission',{'Color':tom,'Strength':M.math('MULTIPLY',i_,.52)}).outputs[0];mx=M.n('MixShader',{0:M.math('MINIMUM',M.math('MULTIPLY',i_,.45),.50),1:sh,2:gl}).outputs[0];sh=M.n('AddShader',{0:mx,1:em}).outputs[0]
    return M.sai(sh)
def carta(nome,mat,sd,curva=(.6,.3),desg=1.,mordida=None,dobra=None):
    """63 x 88 x 0,32 mm, canto de 3 mm, borda esfiapada de verdade na malha"""
    r=random.Random(sd);W,H,R=63.,88.,3.;nx,ny=190,264;rng=np.random.default_rng(sd)
    gx=np.linspace(-W/2,W/2,nx+1);gy=np.linspace(-H/2,H/2,ny+1);gxx,gyy=np.meshgrid(gx,gy);dx=np.maximum(np.abs(gxx)-(W/2-R),0);dy=np.maximum(np.abs(gyy)-(H/2-R),0);l=np.hypot(dx,dy);k=np.where(l>R,R/np.maximum(l,1e-6),1);px=np.where(l>R,np.sign(gxx)*(W/2-R+dx*k),gxx);py=np.where(l>R,np.sign(gyy)*(H/2-R+dy*k),gyy)
    q=np.maximum(np.maximum(np.abs(px)-(W/2-R),0)**2+np.maximum(np.abs(py)-(H/2-R),0)**2,0)**.5;d=np.minimum(np.minimum(W/2-np.abs(px),H/2-np.abs(py)),R-q)
    canto=np.exp(-((W/2-np.abs(px))**2+(H/2-np.abs(py))**2)/(2*4.2**2));fi=rng.normal(0,1,px.shape)
    enc=np.where(d<.02,.05+.07*np.abs(fi)*desg*(1+1.5*canto),0);nrm=np.hypot(px,py);px=px-px/nrm*enc;py=py-py/nrm*enc
    if mordida: cx,cy,rr=mordida;dd=np.hypot(px-cx,py-cy);m=dd<rr;px=np.where(m,cx+(px-cx)*rr/np.maximum(dd,.01)*(1+.03*fi),px);py=np.where(m,cy+(py-cy)*rr/np.maximum(dd,.01)*(1+.03*fi),py);d=np.where(dd<rr+.9,np.minimum(d,np.maximum(dd-rr,0)*.8),d);canto=np.maximum(canto,np.exp(-(dd-rr)**2/1.5)*(dd<rr+3))
    z=curva[0]*(px/31.5)**2*1.0+curva[1]*(py/44)**2+.05*np.sin(px*.11+sd)*np.cos(py*.08);z=z+canto*fi*.012
    ga=np.exp(-d/.32)*(.55+.45*desg)+canto*np.exp(-d/1.1)*.85*desg
    if dobra: # canto dobrado e desdobrado
        cx,cy,nx_,ny_,o,al=dobra;s_=(px-cx)*nx_+(py-cy)*ny_;z=z+np.maximum(s_-o,0)*al;ga=np.maximum(ga,.95*np.exp(-((s_-o)/.16)**2))
    n=(nx+1)*(ny+1);e=.32;top=np.stack([px,py,z+e/2-.05*np.exp(-d/.25)],-1).reshape(-1,3);bot=np.stack([px,py,z-e/2+.05*np.exp(-d/.25)],-1).reshape(-1,3);vs=np.vstack([top,bot])*mm
    I=np.arange(n).reshape(ny+1,nx+1);F=np.stack([I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1]],-1).reshape(-1,4);per=np.concatenate([I[0,:-1],I[:-1,-1],I[-1,:0:-1],I[:0:-1,0]]);pn=np.roll(per,-1);side=np.stack([per+n,pn+n,pn,per],-1);faces=np.vstack([F,F[:,::-1]+n,side])
    me=bpy.data.meshes.new(nome);me.from_pydata(vs.tolist(),[],faces.tolist());me.update();ob=bpy.data.objects.new(nome,me);C.objects.link(ob);ob.data.materials.append(mat);me.shade_smooth()
    u=np.stack([gxx/W+.5,gyy/H+.5],-1).reshape(-1,2);nf=len(F);li=faces.reshape(-1);uv=np.zeros((len(li),2));t=li<n;uv[t]=u[li[t]];b=~t;uv[b]=u[li[b]-n];uv[nf*4:nf*8,0]=1-uv[nf*4:nf*8,0];me.uv_layers.new(name='uv').data.foreach_set('uv',uv.reshape(-1))
    la=me.attributes.new('lado','FLOAT','FACE');la.data.foreach_set('value',np.concatenate([np.ones(nf),np.zeros(nf),np.ones(len(side))]).astype(np.float32));gg=np.concatenate([ga.reshape(-1),ga.reshape(-1)]).clip(0,1.2);gl=gg[li];gl[nf*8:]=1.6;at=me.attributes.new('gasto','FLOAT','CORNER');at.data.foreach_set('value',gl.astype(np.float32))
    return ob
# ---- mesa de bar: fórmica velha com friso, copo americano sem marca, tampinha, guardanapo
def poe(o,x,y,z,rx=0,ry=0,rz=0): o.location=(x*mm,y*mm,z*mm);o.rotation_euler=[math.radians(q) for q in(rx,ry,rz)];return o
def mesa():
    M=N('formica');co=M.n('TexCoord').outputs['Object'];v=M.vm('MULTIPLY',co,(2.2,34,1)).outputs[0];on=M.n('TexNoise',{'Vector':v,'Scale':1.6,'Detail':7.,'Distortion':1.3}).outputs[0];fi=M.n('TexNoise',{'Vector':M.vm('MULTIPLY',co,(9,260,1)).outputs[0],'Scale':1.4,'Detail':4.}).outputs[0]
    c=M.rampa(on,[(.28,(.055,.020,.009)),(.45,(.15,.058,.022)),(.58,(.24,.10,.040)),(.74,(.10,.036,.014))]);c=M.mix(M.n('MapRange',{0:fi,1:.42,2:.70}).outputs[0],c,(.045,.016,.007,1));ri=M.n('TexNoise',{'Vector':M.vm('MULTIPLY',co,(3,70,1)).outputs[0],'Scale':3.,'Detail':8.,'Distortion':2.}).outputs[0];su=M.n('TexNoise',{'Vector':co,'Scale':5.,'Detail':5.}).outputs[0]
    # rodela molhada
    p=M.vm('SUBTRACT',co,(-.62,.42,0)).outputs[0];dl=M.vm('LENGTH',p).outputs['Value'];an=M.n('MapRange',{0:M.math('ABSOLUTE',M.math('SUBTRACT',dl,.335)),1:.006,2:.020,3:1.,4:0.}).outputs[0]
    ro=M.math('SUBTRACT',M.n('MapRange',{0:su,1:.3,2:.7,3:.20,4:.44}).outputs[0],M.math('MULTIPLY',an,.17));bu=M.n('Bump',{'Height':M.math('ADD',M.math('MULTIPLY',ri,.3),M.math('MULTIPLY',an,1.2)),'Strength':.10,'Distance':.004}).outputs[0]
    m=M.sai(M.n('BsdfPrincipled',{'Base Color':M.mix(M.math('MULTIPLY',an,.35),c,(.03,.012,.006,1)),'Roughness':ro,'Normal':bu,'Coat Weight':.35,'Coat Roughness':.22}).outputs[0]);bpy.ops.mesh.primitive_plane_add(size=9);bpy.context.object.data.materials.append(m)
def girado(nome,perf,seg,mat,fac=None):
    vs=[];n=len(perf)
    for i in range(seg):
        a=2*math.pi*i/seg
        for r_,z in perf: k=fac(a,z) if fac else 1;vs.append((r_*k*math.cos(a)*mm,r_*k*math.sin(a)*mm,z*mm))
    fs=[(i*n+j,((i+1)%seg)*n+j,((i+1)%seg)*n+j+1,i*n+j+1) for i in range(seg) for j in range(n-1)];me=bpy.data.meshes.new(nome);me.from_pydata(vs,[],fs);me.shade_smooth();o=bpy.data.objects.new(nome,me);C.objects.link(o);me.materials.append(mat);return o
def adere(cheio=.62):
    V=N('vidro');vi=V.sai(V.n('BsdfPrincipled',{'Base Color':(.96,.99,.97,1),'Roughness':.02,'IOR':1.5,'Transmission Weight':1.}).outputs[0]);fc=lambda a,z:1-.030*(max(0,math.cos(a*14))**.5)*(8<z<62)
    o=girado('copo',[(0,0),(22,0),(25,1.5),(27,8),(32.5,70),(33.6,88),(33.2,89),(32.2,88),(30.6,70),(25.2,9),(23,6),(0,6)],168,vi,fc);h=6.2+80*cheio;B=N('cafe');ca=B.sai(B.n('BsdfPrincipled',{'Base Color':(.30,.115,.022,1),'Roughness':.05,'IOR':1.33,'Transmission Weight':.72}).outputs[0]);r=25.2+(30.6-25.2)*(h-9)/61;c=girado('dentro',[(0,6.1),(22.6,6.1),(24.9,9),(r-.2,h-.3),(r+.0,h),(0,h)],96,ca);return o,c
def tampinha(cor):
    M=N('lata');m=M.sai(M.n('BsdfPrincipled',{'Base Color':(*cor,1),'Metallic':.55,'Roughness':.32}).outputs[0]);return girado('tampinha',[(0,6),(11,6),(13,5.3),(14.4,3),(15.8,0)],168,m,lambda a,z:1+.045*math.cos(a*21)*(z<5))
mesa();co_m=mat_carta('comum','frente_gasta.png','verso_gasto.png','comum');cx=mat_carta('holo','frente.png','verso.png','holo')
def luz(t,loc,alvo,en,tam,cor,tam2=None):
    l=bpy.data.lights.new('l','AREA');l.energy=en;l.size=tam;l.color=cor
    if tam2: l.shape='RECTANGLE';l.size_y=tam2
    o=bpy.data.objects.new('l',l);o.location=loc;C.objects.link(o);o.rotation_euler=(Vector(alvo)-Vector(loc)).to_track_quat('-Z','Y').to_euler();return o
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.05,.07,.11,1);w.node_tree.nodes['Background'].inputs[1].default_value=.55
luz('lamp',(-1.9,2.0,2.7),(0,0,0),150,.7,(1,.80,.56));luz('rua',(2.7,-.3,1.6),(0,0,0),70,1.6,(.62,.78,1.));luz('neon',(.4,3.2,.55),(0,.3,0),16,2.2,(1,.42,.30),.10)
cam=bpy.data.cameras.new('c');co_=bpy.data.objects.new('c',cam);C.objects.link(co_);S.camera=co_;cam.sensor_width=36
def camera(loc,alvo,lente,f,rol=0,foco=None):
    co_.location=loc;co_.rotation_euler=(Vector(alvo)-Vector(loc)).to_track_quat('-Z','Y').to_euler();co_.rotation_euler.rotate_axis('Z',math.radians(rol));cam.lens=lente;cam.dof.use_dof=True;cam.dof.focus_distance=(Vector(foco or alvo)-Vector(loc)).length;cam.dof.aperture_fstop=f
prop=(3,2)
DB=(31.5,44,.707,.707,-7.5,.13)
if cena=='mesa':
    poe(carta('v',co_m,5,(-.8,-.5),1.25),38,1,.9,0,180,-8);poe(carta('f',co_m,2,(1.0,.7),1.35,dobra=DB),-35,-1,.9,0,0,6)
    a,b=adere();[poe(o,4,98,0,0,0,9) for o in(a,b)];poe(tampinha((.62,.06,.05)),86,62,0,0,0,20);poe(tampinha((.75,.55,.10)),-84,64,0,0,0,60);camera((0,-1.05,2.2),(0,.07,0),52,2.2,0,(0,0,.01))
if cena in('holo1','holo2','holo3'):
    q={'holo1':-1,'holo2':0,'holo3':1}[cena];poe(carta('a',cx,1,(.7,.5),.9),0,0,.8,0,0,18*q+2);poe(tampinha((.62,.06,.05)),58,-30,0,0,0,20);a,b=adere(.4);[poe(o,-50,82,0) for o in(a,b)];camera((.48*q,-1.10+.06*abs(q),1.42),(.0,.06,.0),58,2.2,0,(0,0,.01));prop=(4,5)
if cena=='perto':
    poe(carta('f',co_m,2,(1.2,.9),1.5,dobra=DB),0,0,1.0,0,0,-14);camera((-.42,-.80,.72),(-.02,.12,.0),62,3.2,-3,(-.05,.10,.01))
S.render.resolution_x=larg;S.render.resolution_y=int(larg*prop[1]/prop[0]);S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=.35;S.render.filepath=saida;S.render.image_settings.file_format='PNG'
bpy.ops.render.render(write_still=True)
