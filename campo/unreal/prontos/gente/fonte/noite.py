# rua de noite na chuva: vitrine fria de um lado, farol quente do outro, fundo desfocado
bg.inputs[0].default_value=(.10,.115,.14,1);bg.inputs[1].default_value=EV('CEU',.045);CH=-1.56 if ELA else -1.66
def em(nome,cor,f):
    k=No(nome);e=k.n('Emission',{'Color':(*cor,1),'Strength':f});k.liga(e,k.o.inputs[0]);return k.m
def placa(c,t,cor,f,giro=0.):
    x0,y0,z0=c;a,h=t;cs,sn=math.cos(giro),math.sin(giro);m=bpy.data.meshes.new('p');m.from_pydata([(x0+s*a/2*cs,y0+s*a/2*sn,z0+u*h/2) for s,u in((-1,-1),(1,-1),(1,1),(-1,1))],[],[(0,1,2,3)]);m.materials.append(em('e',cor,f));o=bpy.data.objects.new('p',m);S.collection.objects.link(o);o.visible_diffuse=False;return o
# chão molhado
k=No('asfalto');tc=k.n('TexCoord');nz=k.n('TexNoise',{'Vector':tc.outputs['Object'],'Scale':3.5,'Detail':8.});n2=k.n('TexNoise',{'Vector':tc.outputs['Object'],'Scale':160.});k.p(Base_Color=(.012,.0125,.014,1),Roughness=k.mapa(nz,.42,.60,.06,.42),Normal=k.n('Bump',{'Strength':.5,'Distance':.004,'Height':n2}));m=bpy.data.meshes.new('ch');m.from_pydata([(-40,-6,CH),(40,-6,CH),(40,140,CH),(-40,140,CH)],[],[(0,1,2,3)]);m.materials.append(k.m);S.collection.objects.link(bpy.data.objects.new('ch',m))
# prédios escuros
k=No('muro');nz=k.n('TexNoise',{'Vector':k.n('TexCoord').outputs['Object'],'Scale':.8,'Detail':6.});k.p(Base_Color=k.n('Mix',{0:nz,6:(.012,.012,.013,1),7:(.05,.046,.042,1)},data_type='RGBA').outputs[2],Roughness=.6);rb=np.random.default_rng(3 if ELA else 8)
for l in(-1,1):
    y0=2.5
    while y0<110:
        lg_=rb.uniform(6,13);h_=rb.uniform(7,26);x0=l*rb.uniform(5.2,6.4);bpy.ops.mesh.primitive_cube_add(size=1,location=(x0+l*4,y0+lg_/2,CH+h_/2),scale=(8,lg_-.3,h_));bpy.context.object.data.materials.append(k.m)
        # janela acesa, poucas e de cor diferente
        for _ in range(rb.integers(0,4)): c_=[(1,.72,.42),(.75,.87,1),(1,.85,.62)][rb.integers(3)];placa((x0-l*.02,y0+rb.uniform(1,lg_-1),CH+rb.uniform(4,h_)),(.9,1.1),c_,rb.uniform(.5,2.2),math.pi/2)
        if rb.random()<.62: c_=[(.80,.92,1),(1,.93,.82),(.62,.85,1),(1,.60,.30)][rb.integers(4)];placa((x0-l*.03,y0+lg_/2,CH+1.5),(lg_*rb.uniform(.4,.8),2.1),c_,rb.uniform(1.2,4.),math.pi/2)
        if rb.random()<.5: c_=[(1,.10,.14),(.1,.8,.55),(1,.35,.65),(.25,.5,1),(1,.62,.12)][rb.integers(5)];placa((x0-l*.6,y0+rb.uniform(1,lg_-1),CH+rb.uniform(2.7,3.6)),(rb.uniform(.7,1.8),rb.uniform(.35,.8)),c_,rb.uniform(3,8.),rb.uniform(-.3,.3))
        y0+=lg_
def bola_(p,r,cor,f): bpy.ops.mesh.primitive_uv_sphere_add(segments=16,ring_count=10,radius=r,location=p);o=bpy.context.object;o.data.materials.append(em('b',cor,f));o.visible_diffuse=False
for i in range(6):
    y0=13+i*21
    for l in(-1,1): bola_((l*4.3,y0+l*2,CH+6.6),.10,(1,.80,.55) if (i+l)%3==0 else (.86,.93,1),42)
for x0,y0,s_ in((-1.55*FX,17,1),(-2.0*FX,29,1),(-1.3*FX,46,1),(1.5*FX,21,-1),(2.1*FX,34,-1),(1.3*FX,58,-1),(-.4*FX,70,1)):
    for q in(-.62,.62): bola_((x0+q,y0,CH+.68),.085,(1,.88,.68) if s_>0 else (1,.03,.02),110 if s_>0 else 22)
for x0,y0,c_ in((2.9*FX,24,(1,.03,.02)),(-3.1*FX,38,(.05,1,.42)),(3.2*FX,52,(1,.03,.02))): bola_((x0,y0,CH+3.1),.11,c_,60)
# as duas luzes do retrato
ev_=nor(np.array([.86*FX,1.12,0]))
for j_v,(a_v,l_v) in enumerate(((-.42,.34),(0.,.34),(.42,.34))): luz((1.12*FX-ev_[1]*a_v*FX,-.86+abs(ev_[0])*a_v*1.,.24),(0,.02,-.06),EV('VIT',23.)/3,l_v,(.80,.92,1.) if j_v else (.93,.95,1.),t2=1.35)
fa=EV('FAR',430.);bx,by=-3.1*FX,1.65
for q in(-.34,.34): luz((bx+q*.5,by+q,-.30),(0,.05,-.10),fa,.075,(1.,.76,.50),'SPOT')
luz((-.95*FX,-1.5,-.7),(0,0,-.1),EV('ENC',.55),1.2,(1.,.80,.62))        # o farol volta do chão molhado
luz((.6*FX,1.9,1.5),(0,.05,0),EV('POSTE',9.),.25,(.86,.93,1.))
# chuva: risco curto, aceso pelo farol
k=No('chuva');a=k.n('MixShader',{0:.55,1:k.n('BsdfTransparent'),2:k.n('AddShader',{0:k.n('BsdfTranslucent',{'Color':(.85,.9,1,1)}),1:k.n('Emission',{'Color':(.75,.86,1,1),'Strength':EV('RISCO',.35)})})});k.liga(a,k.o.inputs[0]);nc=EV('CHUVA',2600);y0=rn.uniform(.30,2.6,nc);x0=rn.uniform(-1,1,nc)*(.35+.32*(y0+1.62));z0=rn.uniform(-1,1,nc)*(.35+.40*(y0+1.62));L=rn.uniform(.018,.045,nc)*(1+.25*np.clip(y0,0,3));g_=np.stack([x0,y0,z0],1);k0=~((np.abs(x0)<.22)&(y0>-.25)&(y0<.35));g_,L=g_[k0],L[k0];ve=np.array([.10,0,-1.]);P=np.stack([g_+ve*(L*t)[:,None] for t in(-.5,0,.5)],1);c=bpy.data.hair_curves.new('chuva');c.add_curves([3]*len(L));c.points.foreach_set('position',P.astype('f4').ravel());'radius' in c.attributes or c.attributes.new('radius','FLOAT','POINT');c.attributes['radius'].data.foreach_set('value',np.tile(np.array([.1,1,.3])*.00042,len(L)).astype('f4'));c.materials.append(k.m);o=bpy.data.objects.new('chuva',c);S.collection.objects.link(o);o.visible_shadow=False
