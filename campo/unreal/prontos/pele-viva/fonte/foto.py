"""foto.py tom luz vista largura amostras saida"""
import bpy,numpy as np,sys,os; from mathutils import Vector,Matrix; from mathutils.bvhtree import BVHTree; from scipy.spatial import cKDTree
TOM,LUZ,VISTA,LARG,AM,OUT=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4]),int(sys.argv[5]),sys.argv[6]; O='/tmp/pv/m/'; f=np.load(O+'forma.npz'); X,F,uv,N,D,VP,VW=[f[k] for k in('X','F','uv','N','D','VP','VW')]; S=.01
nor=lambda a:a/np.maximum(np.linalg.norm(a,axis=-1,keepdims=True),1e-9)
def sm(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; B=bpy.data; CO=sc.collection
dv,iv=cKDTree(VP).query(X); alt=VW[iv]*(.080-.022*sm(86,96,X[:,2]))*np.exp(-(dv/.17)**2)      # veia levantada, 0,3 a 0,85 mm
X=X+N*alt[:,None]
e0_,e1_=np.array([-203.6,.7,119.4]),np.array([-205.6,-.2,136.]); eu_=nor(e1_-e0_); q_=X-e0_; k=~((q_@eu_)>2.4)[F].any(1)&(X[F][:,:,2].max(1)<134); F=F[k]; uv=uv[k]; me=B.meshes.new('braco'); me.from_pydata((X*S).tolist(),[],F.tolist()); me.shade_smooth(); u=me.uv_layers.new(name='UV'); til=np.floor(uv.mean(1)).astype(int); u.data.foreach_set('uv',(uv-til[:,None]).astype('f4').ravel())
o=B.objects.new('braco',me); CO.objects.link(o); md=o.modifiers.new('s','SUBSURF'); md.levels=md.render_levels=1; idx=np.zeros(len(F),int)
def no(t,k,**v):
    n=t.nodes.new('ShaderNode'+k)
    for a,b in v.items(): setattr(n,a,b)
    return n
ESC=dict(claro=1.,dele=.90,escuro=.72)[TOM]
for i,(p,q) in enumerate((('mao',(2,2)),('ante',(3,2)),('bra0',(0,3)),('bra1',(1,3)))):
    m=B.materials.new(p); m.use_nodes=True; t=m.node_tree; L=t.links.new; b=t.nodes['Principled BSDF']; me.materials.append(m); idx[(til==q).all(1)]=i
    def img(a,cor=False): n=no(t,'TexImage',interpolation='Cubic'); n.image=B.images.load(O+p+a); n.image.colorspace_settings.name='sRGB' if cor else 'Non-Color'; return n.outputs[0]
    def conta(op,a,c): 
        n=no(t,'Math',operation=op)
        for j,x in enumerate((a,c)): (L(x,n.inputs[j]) if not isinstance(x,(int,float)) else setattr(n.inputs[j],'default_value',x))
        return n.outputs[0]
    cor=img(f'_cor_{TOM}.png',True); op=no(t,'SeparateColor'); L(img('_opp.png'),op.inputs[0]); vu=no(t,'SeparateColor'); L(img('_vul.png'),vu.inputs[0]); cc=no(t,'SeparateColor'); L(img('_ccl.png'),cc.inputs[0])
    L(cor,b.inputs['Base Color']); b.inputs['Subsurface Weight'].default_value=1; L(conta('SUBTRACT',1.,conta('MULTIPLY',vu.outputs[1],.45)),b.inputs['Subsurface Weight']); b.inputs['Subsurface Radius'].default_value=(1.56e-3,.45e-3,.34e-3); b.inputs['Subsurface Scale'].default_value=ESC; b.subsurface_method='RANDOM_WALK_SKIN'; b.inputs['Subsurface IOR'].default_value=1.4; b.inputs['Subsurface Anisotropy'].default_value=.8
    # dois brilhos: um largo e fosco (relevo), outro fino (óleo)
    r1=conta('SUBTRACT',.66,conta('MULTIPLY',op.outputs[0],.34)); un=vu.outputs[1]; mx=no(t,'Mix',data_type='FLOAT'); L(un,mx.inputs[0]); L(r1,mx.inputs[2]); mx.inputs[3].default_value=.30; L(mx.outputs[0],b.inputs['Roughness']); b.inputs['IOR'].default_value=1.42
    L(conta('ADD',conta('MULTIPLY',op.outputs[0],.34),conta('MULTIPLY',vu.outputs[1],.7)),b.inputs['Coat Weight']); L(conta('SUBTRACT',.27,conta('MULTIPLY',vu.outputs[1],.13)),b.inputs['Coat Roughness']); b.inputs['Coat IOR'].default_value=1.38
    L(conta('SUBTRACT',.5,conta('MULTIPLY',cc.outputs[0],.32)),b.inputs['Specular IOR Level'])
    bp=no(t,'Bump'); bp.inputs['Distance'].default_value=.002; bp.inputs['Strength'].default_value=1; L(img('_relevo.png'),bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal']); L(bp.outputs[0],b.inputs['Coat Normal'])
me.polygons.foreach_set('material_index',idx); me.update()
# ---- pelo
z=np.load(O+'raiz.npz'); P,Nn,W,tt,fi=[z[k] for k in('P','N','W','t','esp')]; rn=np.random.default_rng(3); n=len(P); nd=P+Nn*VW[cKDTree(VP).query(P)[1]][:,None]*0
ax=np.tile(nor(np.array([.42,-.2,-1.])),(n,1)); 
for k in range(5): ax=ax*(1-W[:,k:k+1])+D[k,1]*W[:,k:k+1]
mao=(P[:,2]<88); lado=np.where(mao[:,None],np.array([.0,.75,-.25]),np.array([.1,.55,.0])); di=nor(ax+lado*(.35+.55*rn.random(n))[:,None]+rn.normal(0,.20,(n,3))); di=nor(di-Nn*(di*Nn).sum(1)[:,None]); vel=fi<.38
co=np.where(vel,rn.uniform(.15,.4,n),np.where(W.sum(1)>.4,rn.uniform(.25,.7,n),np.where(mao,rn.uniform(.35,.95,n),rn.lognormal(.0,.33,n).clip(.4,1.9)))); ra=np.where(vel,.00065,rn.uniform(.0016,.0029,n)*np.where(W.sum(1)>.4,.8,1)); NP=7; p=P+Nn*(VW[cKDTree(VP).query(P)[1]]*.07*np.exp(-(cKDTree(VP).query(P)[0]/.17)**2)-.02)[:,None]; d=nor(di+Nn*rn.uniform(.35,.8,n)[:,None]); c1=rn.normal(0,.10,(n,3)); pt=[p]
for j in range(NP-1): p=p+d*(co/(NP-1))[:,None]; pt.append(p); d=nor(d-Nn*rn.uniform(.06,.16,n)[:,None]+c1)
pt=np.stack(pt,1); hc=B.hair_curves.new('pelo'); hc.add_curves([NP]*n); hc.attributes['position'].data.foreach_set('vector',(pt*S).astype('f4').ravel()); ra_=(ra[:,None]*np.linspace(1,.12,NP)**.7*S).astype('f4'); (hc.attributes.get('radius') or hc.attributes.new('radius','FLOAT','POINT')).data.foreach_set('value',ra_.ravel())
ho=B.objects.new('pelo',hc); CO.objects.link(ho); m=B.materials.new('pelo'); m.use_nodes=True; t=m.node_tree; hb=no(t,'BsdfHairPrincipled',parametrization='MELANIN'); hb.inputs['Melanin'].default_value=dict(claro=.62,dele=.86,escuro=.95)[TOM]; hb.inputs['Melanin Redness'].default_value=.35; hb.inputs['Roughness'].default_value=.32; hb.inputs['Random Color'].default_value=.3; t.links.new(hb.outputs[0],t.nodes['Material Output'].inputs[0]); hc.materials.append(m)
# ---- manga: malha de camiseta em volta do braço, com bainha de costura dupla
E0,E1=np.array([-203.6,.7,119.4]),np.array([-205.6,-.2,136.]); eu=nor(E1-E0); ea=nor(np.cross(eu,[0,1,0])); eb=np.cross(eu,ea); bv=BVHTree.FromPolygons(X.tolist(),F.tolist()); NA,NL=420,300; an=np.linspace(0,2*np.pi,NA,endpoint=False); s=np.linspace(-1.2,15,NL); R=np.zeros((NL,NA))
for a in range(0,NA,6):
    di_=ea*np.cos(an[a])+eb*np.sin(an[a])
    for j in range(0,NL,10):
        c=E0+eu*s[j]; h=bv.ray_cast(Vector(c),Vector(di_),14.); R[j,a]=h[3] if h[0] else 5.6
from scipy.ndimage import gaussian_filter as gf,zoom
Rb=R[::10,::6]; Rb=np.minimum(Rb,6.4); Rb=gf(Rb,(1.2,3),mode=('nearest','wrap')); j=np.clip(np.arange(NL)/10,0,Rb.shape[0]-1.001); a=np.arange(NA)/6; j0,a0=j.astype(int),a.astype(int); ja,aa=(j-j0)[:,None],(a-a0)[None]; q=lambda x,y:Rb[np.ix_(np.minimum(x,Rb.shape[0]-1),y%Rb.shape[1])]; R=(q(j0,a0)*(1-aa)+q(j0,a0+1)*aa)*(1-ja)+(q(j0+1,a0)*(1-aa)+q(j0+1,a0+1)*aa)*ja
A_,S_=np.meshgrid(an,s); fol=.55+.95*(.5+.5*np.cos(A_-2.4))**1.5+.10*S_*.35      # folga maior embaixo e atrás: a manga pende
dob=1.55*(.20*np.sin(A_*3+S_*.30+1.2*np.sin(S_*.25))*sm(-1,3,S_)+.13*np.sin(A_*5-S_*.42+2)*sm(0,5,S_)+.26*np.exp(-((S_-6.5-1.6*np.sin(A_*1.+.6))/.75)**2)*(.5+.5*np.cos(A_-.8))+.20*np.exp(-((S_-10-1.8*np.sin(A_+2))/.7)**2)-.24*np.exp(-((S_-3.6-1.9*np.sin(A_*1.-1.1))/.85)**2)*(.5+.5*np.cos(A_+1.)))+.16*np.sin(A_*2+.7)*sm(4,-1,S_)+.07*np.sin(A_*7+1)*sm(3,-1,S_)
be=.05*(np.exp(-((S_+1.2)/.10)**2)*-1.2)+.045*(S_<.95)-.05*np.exp(-((S_-.92)/.05)**2)-.035*np.exp(-((S_-.62)/.05)**2)+.02*np.sin(A_*46+2*np.sin(A_*7))*(S_<.95)*.6
R=R+fol+dob+be; Ps=E0+eu*S_[...,None]+(ea*np.cos(A_)[...,None]+eb*np.sin(A_)[...,None])*R[...,None]; Ri=R-.10; Pi=E0+eu*S_[...,None]+(ea*np.cos(A_)[...,None]+eb*np.sin(A_)[...,None])*Ri[...,None]; Pa=np.concatenate([Pi[::-1],Ps],0); H=len(Pa); id_=np.arange(H*NA).reshape(H,NA); f_=np.stack([id_[:-1],np.roll(id_[:-1],-1,1),np.roll(id_[1:],-1,1),id_[1:]],-1).reshape(-1,4)
if os.environ.get('EXPORTA'):
    j=np.r_[np.arange(0,NL,6),NL,np.arange(NL+2,H,3)]; j=np.unique(np.minimum(j,H-1)); i=np.arange(0,NA,3); q=Pa[np.ix_(j,i)]; hh,ww=q.shape[:2]; g=np.arange(hh*ww).reshape(hh,ww); r=np.roll(g,-1,1); np.savez(O+'web_pelo.npz',pt=pt,ra=ra,Pa=q.reshape(-1,3),f=np.r_[np.stack([g[:-1],r[:-1],r[1:]],-1).reshape(-1,3),np.stack([g[:-1],r[1:],g[1:]],-1).reshape(-1,3)],wh=[ww,hh]); sys.exit()
ms=B.meshes.new('manga'); ms.from_pydata((Pa.reshape(-1,3)*S).tolist(),[],f_.tolist()); ms.shade_smooth(); uvs=ms.uv_layers.new(name='UV'); ug=np.stack([np.tile(np.arange(NA+1)/NA,(H,1)),np.tile((np.arange(H)/H)[:,None],(1,NA+1))],-1); ig=np.arange(H*(NA+1)).reshape(H,NA+1); ui=np.stack([ig[:-1,:-1],ig[:-1,1:],ig[1:,1:],ig[1:,:-1]],-1).reshape(-1); uvs.data.foreach_set('uv',ug.reshape(-1,2)[ui].astype('f4').ravel()); so=B.objects.new('manga',ms); CO.objects.link(so); so.modifiers.new('s','SUBSURF').render_levels=1
m=B.materials.new('malha'); m.use_nodes=True; t=m.node_tree; L=t.links.new; b=t.nodes['Principled BSDF']; tc=no(t,'TexCoord'); sx=no(t,'SeparateXYZ'); L(tc.outputs['UV'],sx.inputs[0])
def mt(op,a,c=0.,t=t):
    n=no(t,'Math',operation=op)
    for j,x in enumerate((a,c)): (t.links.new(x,n.inputs[j]) if not isinstance(x,(int,float)) else setattr(n.inputs[j],'default_value',x))
    return n.outputs[0]
# meia-malha: 14 colunas por cm, cada ponto um V
col=mt('MULTIPLY',sx.outputs[0],560.); lin=mt('MULTIPLY',sx.outputs[1],32.4*18); fr=mt('ABSOLUTE',mt('SUBTRACT',mt('FRACT',col),.5)); v=mt('FRACT',mt('ADD',lin,mt('MULTIPLY',fr,1.3))); al=mt('ADD',mt('MULTIPLY',mt('SINE',mt('MULTIPLY',v,3.1416)),.6),mt('MULTIPLY',mt('SINE',mt('MULTIPLY',fr,6.283)),.7)); ns=no(t,'TexNoise'); ns.inputs['Scale'].default_value=900; ns.inputs['Detail'].default_value=4; L(tc.outputs['Object'],ns.inputs[0]); al=mt('ADD',al,mt('MULTIPLY',ns.outputs[0],.55)); bp=no(t,'Bump'); bp.inputs['Distance'].default_value=.00016; bp.inputs['Strength'].default_value=.85; L(al,bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal']); cr=no(t,'ValToRGB'); cr.color_ramp.elements[0].color=(.030,.036,.046,1); cr.color_ramp.elements[1].color=(.082,.095,.115,1); cr.color_ramp.elements[1].position=1.; L(mt('MULTIPLY',al,.6),cr.inputs[0]); L(cr.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.86; b.inputs['Sheen Weight'].default_value=.35; b.inputs['Sheen Roughness'].default_value=.5; b.inputs['Subsurface Weight'].default_value=.0; ms.materials.append(m)
# ---- câmera
V=lambda *a:Vector(a)*S; alvo=V(-187.2,-9.6,82.3)
CAM=dict(perto=((.80,-.62,.22),alvo,.30,30),dedos=((.93,-.35,.05),V(-184.8,-11.3,77.5),.24,50),contra=((.93,-.35,.12),V(-185.6,-11.0,80.2),.27,42),braco=((.86,-.50,.16),V(-194.6,-3.6,98.),.85,46),dois=((.78,-.62,.05),V(-195.,-3.2,98.9),2.0,106),punho=((.90,-.15,.42),V(-188.5,-6.,89.),.26,40))
dr,al,dist,ln=CAM[VISTA]; dr=Vector(dr).normalized(); ca=B.cameras.new('c'); cm=B.objects.new('c',ca); CO.objects.link(cm); sc.camera=cm; cm.location=al+dr*dist; cm.rotation_euler=(-dr).to_track_quat('-Z','Y').to_euler(); ca.lens=ln; ca.clip_start=.01; ca.dof.use_dof=True; fr=-dr; dirr=fr.cross(Vector((0,0,1))).normalized(); cima=dirr.cross(fr); foco=bv.ray_cast(cm.location/S,fr); ca.dof.focus_distance=(foco[3]*S if foco[0] else dist)+dict(perto=.004).get(VISTA,.003); ca.dof.aperture_fstop=dict(perto=7.1,dedos=8,contra=7,braco=5,dois=4,punho=7.1)[VISTA]
def area(p,a,w,h,en,c,vis=False): l=B.lights.new('a','AREA'); l.shape='RECTANGLE'; l.size=w; l.size_y=h; l.energy=en; l.color=c; x=B.objects.new('a',l); x.location=p; x.rotation_euler=(Vector(a)-Vector(p)).to_track_quat('-Z','Y').to_euler(); CO.objects.link(x); x.visible_camera=vis; return x
w=B.worlds.new('w'); sc.world=w; w.use_nodes=True; nt=w.node_tree; bg=nt.nodes.get('Background') or nt.nodes.new('ShaderNodeBackground'); ou=nt.nodes.get('World Output') or nt.nodes.new('ShaderNodeOutputWorld'); nt.links.new(bg.outputs[0],ou.inputs[0])
def fundo(arq,dist,larg,en,dy=0.):      # fundo: foto nossa, desfocada, sempre maior que o quadro
    from PIL import Image,ImageFilter; g_=Image.open(arq).convert('RGB').filter(ImageFilter.GaussianBlur(5)); arq=OUT+'.fundo.png'; g_.save(arq); im=B.images.load(arq); r=im.size[1]/im.size[0]; por=VISTA in('braco','dois'); hw=(dist)*36/ln; larg=max(hw/1.25 if por else hw,(hw if por else hw*.75)/r)*1.12; c=cm.location+fr*dist+cima*0; me_=B.meshes.new('f'); a,h=dirr*larg/2,cima*larg*r/2; me_.from_pydata([c-a-h,c+a-h,c+a+h,c-a+h],[],[(0,1,2,3)]); uu=me_.uv_layers.new(); uu.data.foreach_set('uv',[0,0,1,0,1,1,0,1]); m=B.materials.new('f'); m.use_nodes=True; t=m.node_tree; e=no(t,'Emission'); i=no(t,'TexImage'); i.image=im; t.links.new(i.outputs[0],e.inputs[0]); e.inputs[1].default_value=en; t.links.new(e.outputs[0],t.nodes['Material Output'].inputs[0]); me_.materials.append(m); x=B.objects.new('f',me_); CO.objects.link(x); x.visible_shadow=False; x.visible_diffuse=False; x.visible_glossy=False; x.visible_transmission=False
esq=-dirr
CP='/home/claude/azndgaf.github.io/campo/'; FU=dict(janela=CP+'interiores/fotos/sala-dia.jpg,3.2,3.4,.20,.1',sol=CP+'unreal/fotos/ordem2-dia.jpg,5,5.4,1.3,.3',contra=CP+'unreal/fotos/ordem2-dia.jpg,5,5.4,1.6,.3',poste=CP+'unreal/prontos/rua-padaria/foto-da-subida.jpg,5,5.4,.55,.3')[LUZ]
if LUZ=='janela':      # janela grande de lado, sala que devolve luz quente e pouca
    area(al+esq*1.1+cima*.45-fr*.35,al,.9,1.3,13,(.93,.96,1.)); area(al+dirr*1.4-fr*.4-cima*.2,al,1.4,1.4,1.5,(1.,.82,.64)); area(al+cima*1.6+fr*.6,al,1.6,1.6,2.2,(.95,.95,1.)); bg.inputs[0].default_value=(.50,.47,.45,1); bg.inputs[1].default_value=.25; ex=1.55
elif LUZ=='sol':
    l=B.lights.new('s','SUN'); l.energy=5.2; l.angle=.0093; l.color=(1.,.93,.83); x=B.objects.new('s',l); x.rotation_euler=(-(esq*.75+cima*.95-fr*.42)).to_track_quat('-Z','Y').to_euler(); CO.objects.link(x); area(al+cima*2.5,al,5,5,62,(.62,.78,1.)); area(al-cima*1.2-fr*.5,al,2.5,2.5,6,(1.,.88,.74)); bg.inputs[0].default_value=(.45,.6,.85,1); bg.inputs[1].default_value=.30; ex=.05
elif LUZ=='contra':      # sol baixo atrás da mão: acende a beira e a pele entre os dedos
    l=B.lights.new('s','SUN'); l.energy=19; l.angle=.0093; l.color=(1.,.90,.76); x=B.objects.new('s',l); x.rotation_euler=(-(fr*.90+cima*.18+esq*.42)).to_track_quat('-Z','Y').to_euler(); CO.objects.link(x); area(al-fr*1.2+cima*.8+dirr*.4,al,1.6,1.6,9,(1.,.94,.86)); bg.inputs[0].default_value=(.62,.62,.62,1); bg.inputs[1].default_value=.30; ex=-.35
else:      # poste: lâmpada quente no alto, vitrine de um lado, rua azul do outro
    area(al+cima*1.35+dirr*.45-fr*.75,al,.22,.22,13,(1.,.70,.40)); area(al+esq*1.2-fr*.7+cima*.0,al,.7,1.1,2.6,(.60,.75,1.)); area(al+fr*1.0+dirr*1.0+cima*.3,al,.5,.9,3.2,(1.,.78,.56)); bg.inputs[0].default_value=(.20,.22,.28,1); bg.inputs[1].default_value=.14; ex=1.35
if FU: a,b,c,d,e=FU.split(','); fundo(a,float(b),float(c),float(d),float(e))
else:
    bpy.ops.mesh.primitive_plane_add(size=9,location=al+fr*2.6); pl=bpy.context.object; pl.rotation_euler=(-fr).to_track_quat('Z','Y').to_euler(); m=B.materials.new('p'); m.use_nodes=True; m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.36,.34,.31,1); pl.data.materials.append(m)
r=sc.render; r.engine='CYCLES'; cy=sc.cycles; cy.samples=AM; cy.use_adaptive_sampling=True; cy.adaptive_threshold=.012; cy.use_denoising=True; cy.denoiser='OPENIMAGEDENOISE'; cy.denoising_input_passes='RGB_ALBEDO_NORMAL'; cy.denoising_prefilter='ACCURATE'; cy.max_bounces=8; cy.transparent_max_bounces=8; cy.sample_clamp_indirect=4; r.threads_mode='AUTO'; r.resolution_x=LARG; r.resolution_y=int(LARG*(1.25 if VISTA in('braco','dois') else .75)); r.film_transparent=False; r.image_settings.file_format='PNG'; r.image_settings.color_depth='16'
v=sc.view_settings; v.view_transform='AgX'; v.look='AgX - High Contrast'; v.exposure=ex+dict(claro=-.12,dele=.0,escuro=.22)[TOM]; r.filepath=os.path.abspath(OUT); bpy.ops.render.render(write_still=True)
