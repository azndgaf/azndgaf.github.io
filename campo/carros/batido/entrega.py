# Tor Quintal com as formas amassadas como morph targets. python3 entrega.py saida.glb
import bpy,sys,numpy as np,math,bmesh,json
src=open('campo/carros/batido/faz.py').read()
ns={}
# aproveita as funcoes de vinco
i=src.index("rng=np.random"); j=src.index("def amassa(p,n,nome):"); exec("import numpy as np\n"+src[i:j],ns)
smooth,vinco,miudo=ns['smooth'],ns['vinco'],ns['miudo']
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath='campo/unreal/exporta/carros/tor-quintal-l0.glb')
def ponta(p,n,nome,D,perfil,ini,tras=False):
    if nome.startswith('tampao'):
        q=p.copy(); q[:,1]-=D*1.12*smooth(1.05,1.5,p[:,1]); q[:,2]-=D*.05; return q,np.zeros(len(p))
    x,z=p[:,0].copy(),p[:,2].copy(); f=(p[:,1] if tras else -p[:,1]).copy()
    F0,F1=(1.28,1.80) if tras else (.78,2.06)
    u=np.clip((f-F0)/(F1-F0),0,1); L=perfil(x); e=smooth(ini,1,u)*L; f2=f-D*e-(e if not tras else 1)*({'radi':.15,'cofr':.05,'moto':.05,'grad':.062}.get(nome[:4],0) if not tras else e*0+smooth(0,.35,u)*{'mala':.09,'chas':.07}.get(nome[:4],0)); meio=np.clip((u-ini)/(1-ini),0,1)
    arco=np.where(meio<.55,meio/.55,(1-meio)/.45).clip(0,1)
    cap=nome.startswith(('capo','tampa')); lat=nome.startswith(('paralama','farol','lanterna')) or (tras and nome.startswith('carroceria'))
    if cap: z=z+D*(.62 if not tras else .16)*arco*L**.5
    elif lat: z=z+D*(.10 if not tras else .04)*arco; x=x+np.sign(x)*D*(.20 if not tras else .10*smooth(.55,.72,np.abs(p[:,0])))*arco*L
    elif nome.startswith('parachoque'): z=z-D*.18*smooth(.35,1,np.abs(x)/.8)*(x>0)
    des=smooth(0,.5,meio)*L*(1-.45*smooth(.93,1,meio))
    am=D*{'capo':.165,'tamp':.11,'para':.13,'grad':.07,'faro':.03,'lant':.03,'plac':.11 if tras else .04,'embl':.11 if tras else .04}.get(nome[:4],.04)
    if nome.startswith('parachoque'): am=D*.05
    P=np.stack([x,f,z],1); v=vinco(P)*am*des+miudo(P)*D*.030*smooth(.72,1,meio)*L*(0 if nome.startswith('parachoque') else 1); v=v*(u>0)
    q=np.stack([x+n[:,0]*v,(f2 if tras else -f2)+n[:,1]*v,z+n[:,2]*v],1)
    if tras: q=np.stack([x,f2+v*.8,z],1) if not lat else np.stack([x+np.sign(x)*v*.5,f2,z],1)
    return q,np.clip((des*1.1+smooth(.6,1,meio)*L*.35)*(u>0),0,1)*min(1,D/.3)
def lado(p,n,nome,s,D):
    if nome.startswith('banco'):  # banco e trilho: anda inteiro para dentro, inclina um pouco
        q=p.copy(); q[:,0]-=s*D*(.62 if '_f_' in nome else .50)*(.55+.45*smooth(.2,.9,p[:,2])); return q,np.zeros(len(p))
    # carro bate na porta: centro entre as duas portas, na altura do para-choque
    x,y,z=p[:,0],p[:,1],p[:,2]; k=np.exp(-(np.abs(y+.02)/.78)**3.2)*np.exp(-(np.abs(z-.58)/.34)**3); fora=np.ones(len(p)) if nome.startswith(('porta','vidro_l','retrovisor')) else smooth(.30,.50,x*s)
    e=k*fora; P=np.stack([y,z,0*x],1); v=vinco(P)*D*.10*e*(1-e*.5)*2
    q=p.copy(); q[:,0]=x-s*D*e+s*v; q[:,2]+=D*.04*e; return q,np.clip(e*.9,0,1)*min(1,D/.25)
quina=lambda s:(lambda x:np.exp(-(np.clip(.62-x*s,0,9)/.62)**2.2))
def roda(P,q,not_chassi=True):
    # nada entra no pneu: ponto que cair dentro da roda e empurrado para fora do circulo
    for cy in(-1.232,1.232):
        for v,ref in((q,P),):
            w=smooth(.34,.64,np.abs(v[:,0])); lado_=w>0; u0=v.copy(); dy,dz=v[:,1]-cy,v[:,2]-.288; r=np.hypot(dy,dz); r0=np.hypot(ref[:,1]-cy,ref[:,2]-.288); R2=.44; lim=.318+r*(R2-.318)/R2  # comprime em camadas: duas chapas nunca caem no mesmo lugar
            k=lado_&(r<R2)&(r0>=.29)&(np.linalg.norm(q-P,axis=1)>.004)&(not_chassi); a=np.arctan2(dz,dy); a=np.where(dz<-.15,np.arctan2(np.full_like(dz,-.15),dy),a)
            v[k,1]=cy+lim[k]*np.cos(a[k]); v[k,2]=.288+lim[k]*np.sin(a[k]); v[k]=u0[k]+(v[k]-u0[k])*w[k][:,None]
    return q
casos={
 'frente_leve':  lambda p,n,m:ponta(p,n,m,.10,lambda x:np.ones_like(x),.62),
 'frente_forte': lambda p,n,m:ponta(p,n,m,.38,lambda x:np.ones_like(x)*.95,.16),
 'frente_quina_e':lambda p,n,m:ponta(p,n,m,.40,quina(1),.18),
 'frente_quina_d':lambda p,n,m:ponta(p,n,m,.40,quina(-1),.18),
 'frente_poste': lambda p,n,m:ponta(p,n,m,.52,lambda x:.30+.70*np.exp(-(np.abs(x-.02)/.30)**2.2),.08),
 'tras_leve':    lambda p,n,m:ponta(p,n,m,.09,lambda x:np.ones_like(x),.45,True),
 'tras_forte':   lambda p,n,m:ponta(p,n,m,.25,lambda x:np.ones_like(x)*.97,.0,True),
 'lado_e':       lambda p,n,m:lado(p,n,m,1,.20),
 'lado_d':       lambda p,n,m:lado(p,n,m,-1,.20)}
FR=('capo','paralama','parachoque_f','grade','farol','placa_f','emblema_f','radiador','cofre','motor','bateria','churrasqueira','limpador')
TR=('tampa','parachoque_t','lanterna','placa_t','emblema_t','malas','vidro_t','escapamento','teto_int')
LA=('banco','porta','retrovisor','vidro_l','teto_int','cinto')
AM=('carroceria','chassi','centro')
FINO=('chassi','capo','paralama','parachoque','carroceria','porta','tampa')
tot=0; info={}
for o in [o for o in bpy.data.objects if o.type=='MESH']:
    nm=o.name
    usa=[c for c in casos if (c.startswith('frente') and nm.startswith(FR+AM)) or (c.startswith('tras') and nm.startswith(TR+AM)) or (c.startswith('lado') and nm.startswith(LA+AM) and (nm.endswith(c[-2:]) or nm in('centro',)))]
    me=o.data; M=o.matrix_world.copy(); R=np.array(M)
    if usa and nm.startswith(FINO):
        bm=bmesh.new(); bm.from_mesh(me); 
        for alvo in (.10,.055):
            ed=[]
            for e in bm.edges:
                a,b=(M@e.verts[0].co,M@e.verts[1].co); y=(a.y+b.y)/2; z=(a.z+b.z)/2
                if (a-b).length>alvo and (y<-.7 or y>.9 or (nm.startswith(('porta','chassi')) and z<1.0)): ed.append(e)
            if ed: bmesh.ops.subdivide_edges(bm,edges=ed,cuts=1); bmesh.ops.triangulate(bm,faces=[f for f in bm.faces if len(f.verts)>3])
        bm.to_mesh(me); bm.free(); me.validate(); me.update()
    tot+=sum(len(p.vertices)-2 for p in me.polygons)
    if not usa: continue
    N=len(me.vertices); a=np.empty(N*3); me.vertices.foreach_get('co',a); a=a.reshape(-1,3); P=a@R[:3,:3].T+R[:3,3]; n=np.empty(N*3); me.vertices.foreach_get('normal',n); n=n.reshape(-1,3)@R[:3,:3].T
    Ri=np.linalg.inv(R); mx=np.zeros(N); my=np.zeros(N); o.shape_key_add(name='Basis',from_mix=False)
    for c in usa:
        q,f=casos[c](P,n,nm); q=roda(P,q.copy(),not nm.startswith(('banco','motor','radiador','cofre','bateria','malas','chassi'))); d=np.linalg.norm(q-P,axis=1)
        if d.max()<.002: continue
        k=o.shape_key_add(name=c,from_mix=False); k.value=0; k.data.foreach_set('co',(q@Ri[:3,:3].T+Ri[:3,3]).ravel()); mx=np.maximum(mx,f) if not c.startswith('lado') else mx; my=np.maximum(my,f) if c.startswith('lado') else my; info.setdefault(c,{})[nm]=round(float(d.max()),3)
    while len(me.uv_layers)<1: me.uv_layers.new(name='UVMap')
    uv=me.uv_layers.new(name='dano'); vi=np.empty(len(me.loops),'i4'); me.loops.foreach_get('vertex_index',vi); uv.data.foreach_set('uv',np.stack([mx[vi],1-my[vi]],1).astype('f4').ravel())
print('triangulos',tot); [print(c,len(v),'pecas, max',max(v.values())) for c,v in info.items()]
S=sys.argv[-1]
if S.endswith('.glb'):
    bpy.ops.export_scene.gltf(filepath=S,export_format='GLB',export_morph=True,export_morph_normal=True,export_morph_tangent=False,export_yup=True,export_animations=False,export_vertex_color='ACTIVE')
    json.dump(info,open(S.replace('.glb','.json'),'w'),indent=1)
