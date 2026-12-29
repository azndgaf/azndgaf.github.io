import sys,os; sys.path.insert(0,'/home/claude/campo-repo/campo/obra/perto'); from base import *
D='/home/claude/campo-repo/campo/unreal/exporta/materiais/miudo/T_'; comeca()
def tx(n,lado,rel=1.,trans=0,tinta=None,esc=1):
    m=bpy.data.materials.new(n); m.use_nodes=True; t=m.node_tree; N,L=t.nodes,t.links; P=N['Principled BSDF']; u=N.new('ShaderNodeUVMap'); u.uv_map='metros'; mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(esc/lado,)*3; L.new(u.outputs[0],mp.inputs[0])
    def im(s,cs):
        f=D+n.split('.')[0]+s; f=f+'.jpg' if os.path.exists(f+'.jpg') else f+'.png'; i=N.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(f); i.image.colorspace_settings.name=cs; L.new(mp.outputs[0],i.inputs[0]); return i
    c=im('_cor','sRGB'); o=im('_orm','Non-Color'); nm=im('_normal','Non-Color'); sp=N.new('ShaderNodeSeparateColor'); L.new(o.outputs[0],sp.inputs[0]); L.new(sp.outputs[1],P.inputs['Roughness']); mu=N.new('ShaderNodeMix'); mu.data_type='RGBA'; mu.blend_type='MULTIPLY'; mu.inputs[0].default_value=.8; L.new(c.outputs[0],mu.inputs[6]); L.new(sp.outputs[0],mu.inputs[7]); L.new(mu.outputs[2],P.inputs['Base Color'])
    b=N.new('ShaderNodeNormalMap'); b.uv_map='metros'; b.inputs[0].default_value=rel; L.new(nm.outputs[0],b.inputs[1]); L.new(b.outputs[0],P.inputs['Normal'])
    if trans:
        tr=N.new('ShaderNodeBsdfTranslucent'); L.new(mu.outputs[2],tr.inputs[0]); ms=N.new('ShaderNodeMixShader'); ms.inputs[0].default_value=trans; L.new(P.outputs[0],ms.inputs[1]); L.new(tr.outputs[0],ms.inputs[2]); L.new(ms.outputs[0],N['Material Output'].inputs[0])
    return m
def uv(o,rot=None):
    me=o.data; l=me.uv_layers.new(name='metros')
    for q in me.polygons:
        n=q.normal; a=max(range(3),key=lambda i:abs(n[i])); i,j=[(1,2),(0,2),(0,1)][a]
        for k in q.loop_indices: c=me.vertices[me.loops[k].vertex_index].co; l.data[k].uv=(c[i],c[j]) if not rot else (c[j],c[i])
PA,PP,PO,IS,JU,SA,CX=tx('papelao',.4,1.6),tx('papel',.3,1.,.25),tx('papel_pao',.3,1.1),tx('isopor',.25,1.1),tx('juta',.2,1.3),tx('sacola',.3,1.2,.45),tx('caixote',.5,1.8)
def grade(nx,nz,f,m,nome,rot=None,fecha=False):
    vs=[f(i/nx,j/nz) for i in range(nx+1) for j in range(nz+1)]; fs=[(i*(nz+1)+j,(i+1)*(nz+1)+j,(i+1)*(nz+1)+j+1,i*(nz+1)+j+1) for i in range(nx) for j in range(nz)]; o=obj(nome,vs,fs,m); uv(o,rot); return o
# tábuas da banca
for i in range(7):
    y=-.42+i*.155; o=caixa((0,y,-.012+random.uniform(-.002,.002)),(2.2,.148,.024),CX,.003,Matrix.Rotation(random.uniform(-.006,.006),3,'Z')); uv(o)
    for l in o.data.uv_layers['metros'].data: l.uv.x+=i*.37; l.uv.y+=i*.21
# caixa de papelão aberta, com a onda aparecendo na borda
def chapa(o0,a,b,esp=.0045,amassa=.004,k=0):
    o0,a,b=V(o0),V(a),V(b); n=a.cross(b).normalized(); w=lambda u,v:(noise.noise(V((u*2.4+k,v*2.4,k*3)))+.35*noise.noise(V((u*8,v*8,k))))*amassa
    for s in(0,1): grade(40,30,lambda u,v:o0+a*u+b*v+n*(w(u,v)+s*esp),PA,'chapa')
    L=a.length; m=int(L/.0035); pts=[]   # onda
    for t in(1,):
        vs=[];fs=[]; q=0
        for i in range(m*4+1):
            u=i/(m*4); z=(math.sin(i/4*2*pi)*.5+.5)*esp; c=o0+a*u+b*t+n*(w(u,t)+z); vs+=[c,c-b.normalized()*.006]
        fs=[(2*i,2*i+2,2*i+3,2*i+1) for i in range(m*4)]; g=obj('onda',vs,fs,PA,True); uv(g); g.modifiers.new('s','SOLIDIFY').thickness=.0005
x,y,l,p,h=-.50,.10,.40,.28,.20; Rz=Matrix.Rotation(.22,3,'Z'); T=lambda v:Rz@V(v)+V((x,y,0))
lados=[((-l/2,-p/2,0),(l,0,0)),((l/2,-p/2,0),(0,p,0)),((l/2,p/2,0),(-l,0,0)),((-l/2,p/2,0),(0,-p,0))]
for i,(o0,a) in enumerate(lados):
    chapa(T(o0),Rz@V(a),V((0,0,h)),k=i); fora=(Rz@V(a)).normalized().cross(V((0,0,1))); ab=(.95,.55,.8,1.15)[i]; chapa(T(o0)+V((0,0,h)),Rz@V(a),(fora*math.sin(ab)+V((0,0,1))*math.cos(ab))*(.13),k=i+5,amassa=.007)
# isopor com tampa
o=caixa((.02,.24,.075),(.34,.24,.15),IS,.012,Matrix.Rotation(-.12,3,'Z'),5); uv(o); o=caixa((.03,.235,.168),(.355,.255,.032),IS,.010,Matrix.Rotation(-.16,3,'Z'),5); uv(o)
# saco de juta caído, boca enrolada
def saco(u,v):
    a=2*pi*u; z=v; r=.155*(math.sin(pi*min(1,.10+z*.86))**.42)*(1+.10*noise.noise(V((math.cos(a)*1.5,math.sin(a)*1.5,z*2.5)))+.05*noise.noise(V((math.cos(a)*4,math.sin(a)*4,z*7)))+.035*math.sin(a*9+z*3)*max(0,z-.6)*2)
    return V((.50+math.cos(a)*r*(1.12-.12*z)+.03*z,.12+math.sin(a)*r,.36*z*(1-.06*math.cos(a))))
grade(260,170,lambda u,v:saco(u,v*.86),JU,'saco')
c0=saco(0,.86).z; pts=[saco(i/120,.86)+V((0,0,.004*math.sin(i))) for i in range(120)]; t=tubo(pts,.017,JU,16,True); uv(t)
bt=mat('batata',(.30,.185,.085),.75,0,.9,(.10,.055,.025),0,0,.8,6)
for i in range(16):
    a=random.random()*2*pi; r=random.random()**.5*.085; bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=4,radius=1); e=V((random.uniform(.036,.05),random.uniform(.028,.036),random.uniform(.026,.034))); M=Matrix.Rotation(random.random()*6,3,'Z')@Matrix.Rotation(random.uniform(-.5,.5),3,'Y'); q=V((.53+math.cos(a)*r,.12+math.sin(a)*r,c0+.006+.028*(1-r/.085)+random.random()*.01)); vs=[q+M@V([v.co[k]*e[k]*(1+.10*noise.noise(v.co*2+V((i,0,0)))) for k in range(3)]) for v in bm.verts]; obj('batata',vs,[tuple(v.index for v in f.verts) for f in bm.faces],bt); bm.free()
# saco de pão em pé
def pao(u,v):
    a=2*pi*u; w,d=.075,.045; q=(abs(math.cos(a))**4+abs(math.sin(a))**4)**(-.25); s=1-.10*v+.05*noise.noise(V((math.cos(a)*2,math.sin(a)*2,v*4))); p=V((math.cos(a)*q*w*s,math.sin(a)*q*d*s*(1-.55*v**2.5),.235*v)); return Matrix.Rotation(-.35,3,'Z')@(p+p.normalized()*.004*noise.noise(p*28))+V((.20,-.17,0))
o=grade(200,170,pao,PO,'pao'); o.modifiers.new('s','SOLIDIFY').thickness=.0006
# folha de papel amassada e etiqueta de preço escrita à mão
def folha(u,v): X=(u-.5)*.21; Yy=(v-.5)*.297; h=.012*abs(noise.noise(V((X*9,Yy*9,1))))+.030*max(0,abs(u-.5)*2-.55)**2+.02*max(0,v-.8); return Matrix.Rotation(.5,3,'Z')@V((X,Yy,.004+h))+V((-.12,-.22,0))
grade(120,160,folha,PP,'folha')
Tm=Matrix.Rotation(-.10,3,'Z')@Matrix.Rotation(math.radians(66),3,'X'); et=lambda u,v:Tm@V(((u-.5)*.17,(v-.5)*.11,.003*noise.noise(V((u*3,v*3,2)))))+V((-.40,-.245,.052)); o=grade(60,40,et,PA,'etiqueta'); o.modifiers.new('s','SOLIDIFY').thickness=.004
cn=mat('caneta',(.012,.012,.016),.35,0,0,gota=0)
for tx_,tm,dy in(('BATATA',.030,.014),('4,99',.044,-.034)):
    bpy.ops.object.text_add(); q=bpy.context.object; q.data.body=tx_; q.data.size=tm; q.data.align_x='CENTER'; q.data.shear=.12; q.data.offset=.0005; bpy.ops.object.convert(target='MESH'); q=bpy.context.object
    for v in q.data.vertices: v.co=Tm@V((v.co.x+.0009*math.sin(v.co.y*300),v.co.y+dy+.002*math.sin(v.co.x*60),.0042))+V((-.40,-.245,.052))
    q.data.materials.clear(); q.data.materials.append(cn)
# sacola murcha
def sac(u,v): a=2*pi*u; r=.085*(1-.45*v**2)*(1+.30*noise.noise(V((math.cos(a)*1.8,math.sin(a)*1.8,v*2.5+4)))+.12*noise.noise(V((math.cos(a)*6,math.sin(a)*6,v*8)))); return V((.74+math.cos(a)*r*1.15,-.16+math.sin(a)*r*.8,.13*v*(1+.35*math.cos(2*a)*v)+.002))
o=grade(200,120,sac,SA,'sacola'); o.modifiers.new('s','SOLIDIFY').thickness=.0002
s=bpy.context.scene; w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; b=w.node_tree.nodes['Background']; b.inputs[0].default_value=(.12,.15,.20,1); b.inputs[1].default_value=.35
obj('fundo',[(-3,1.1,-1),(3,1.1,-1),(3,1.1,2.5),(-3,1.1,2.5)],[(0,1,2,3)],mat('fundo',(.10,.13,.10),.7,0,.6,gota=0))
def luz(p,e,c,t,al): d=bpy.data.lights.new('l','AREA'); d.energy=e; d.color=c; d.size=t; q=bpy.data.objects.new('l',d); q.location=p; q.rotation_euler=(V(al)-V(p)).to_track_quat('-Z','Y').to_euler(); s.collection.objects.link(q)
luz((-1.1,-.35,1.0),26,(1,.76,.50),.16,(.05,.05,.08)); luz((1.6,-.9,.9),7,(.55,.75,1),.7,(.2,0,.1)); luz((.4,.95,.9),9,(1,.8,.6),.3,(.3,.1,.2))
c=bpy.data.objects.new('c',bpy.data.cameras.new('c')); s.collection.objects.link(c); s.camera=c; c.location=(.10,-1.42,.62); c.rotation_euler=(V((.10,.05,.105))-c.location).to_track_quat('-Z','Y').to_euler(); c.data.lens=42; s.render.engine='CYCLES'; s.cycles.samples=44; s.cycles.use_denoising=True; s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; s.view_settings.exposure=.5; s.render.resolution_x=1500; s.render.resolution_y=880; s.render.filepath='/tmp/miudo0.png'; bpy.ops.render.render(write_still=True)
