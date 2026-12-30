"""Abre o .gltf pronto e fotografa, com uma paisagem borrada só para a foto. python3 prova.py arquivo vistas largura saida [noite] [no=valor,...]"""
from monta import *
import json,cv2
def paisagem(noite):
    g=np.random.default_rng(5); W,H=6000,900; i=np.zeros((H,W,3),np.float32); y=np.linspace(0,1,H)[:,None]; c0,c1=((.010,.013,.030),(.075,.048,.040)) if noite else ((.30,.48,.80),(.78,.84,.90)); i[:]=(np.array(c0)*(1-y)+np.array(c1)*y)[:,None]
    x=np.arange(W); 
    for k,(b,a,n) in enumerate(((430,70,330),(520,60,420),(620,40,300))):
        top=b+a*np.sin(x/W*TAU_*(2+k)+k*2)+a*.5*np.sin(x/W*TAU_*(7+k)+k); v=np.array([.10,.13,.07])*(1.1-.2*k)*(.08 if noite else 1)
        for j in range(W): i[int(top[j]):,j]=v
        for _ in range(n):
            X=int(g.integers(0,W-80)); w,h=int(g.integers(26,64)),int(g.integers(24,70)); Y=int(top[X]+g.uniform(0,150)); cor=np.array([(.50,.24,.13),(.52,.30,.18),(.46,.45,.42),(.62,.58,.50),(.30,.42,.46),(.60,.50,.24)][g.integers(0,6)])*g.uniform(.7,1.1)*(.05 if noite else 1); i[Y:Y+h,X:X+w]=cor; i[Y:Y+4,X:X+w]=cor*.5
            for q in range(3): 
                a_,b_=X+6+q*18,Y+10
                if a_+9<X+w: i[b_:b_+12,a_:a_+9]=(np.array([(1.,.62,.25),(.8,.9,1.)][g.integers(0,2)])*g.uniform(.4,1.6) if g.random()<.45 else .01) if noite else cor*.25
    for X in range(200,W,900): i[250:,X:X+9]=.02 if noite else .28; 
    if noite:
        for X in range(200,W,900): i[244:258,X-60:X+4]=(3.,1.7,.7)
    i=cv2.GaussianBlur(cv2.blur(i,(200,5)),(0,0),3); i=i if noite else i*.62+np.array([.20,.24,.28])*.38*(1-np.clip(np.arange(H)/H*1.1-.5,0,1))[:,None,None]; f=np.zeros_like(i); m=np.zeros((H,W),np.float32); t=(800+22*np.sin(x/90)+14*np.sin(x/37)).astype(int)
    for j in range(W): m[t[j]:,j]=1
    i=i*(1-cv2.blur(m,(161,31))[...,None])+np.array([.055,.075,.03])*(.06 if noite else 1)*cv2.blur(m,(161,31))[...,None]; return i
TAU_=2*math.pi
def fundo(noite):
    a=paisagem(noite)[::-1]; H,W=a.shape[:2]; im=bpy.data.images.new('pais',W,H,float_buffer=True); im.colorspace_settings.name='Non-Color'; im.pixels.foreach_set(np.dstack([a,np.ones((H,W),np.float32)]).astype(np.float32).ravel()); m=bpy.data.materials.new('pais'); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); e=t.nodes.new('ShaderNodeEmission'); o=t.nodes.new('ShaderNodeOutputMaterial'); i=t.nodes.new('ShaderNodeTexImage'); i.image=im; t.links.new(i.outputs[0],e.inputs[0]); e.inputs[1].default_value=1.2 if noite else 2.2; t.links.new(e.outputs[0],o.inputs[0])
    for s in (1,-1):
        me=bpy.data.meshes.new('p'); me.from_pydata([(-27,s*12,-3.4),(35,s*12,-3.4),(35,s*12,5.9),(-27,s*12,5.9)],[],[(0,1,2,3)]); u=me.uv_layers.new(); [setattr(u.data[k],'uv',v) for k,v in enumerate([(0,0),(1,0),(1,1),(0,1)])]; me.materials.append(m); ob=bpy.data.objects.new('p',me); bpy.context.scene.collection.objects.link(ob); ob.visible_shadow=False; ob.visible_diffuse=noite
if __name__=='__main__':
    arq,vs,w,saida=sys.argv[1:5]; noite='noite' in sys.argv; w=int(w); MB.limpa(); bpy.ops.import_scene.gltf(filepath=os.path.join(AQ,'..',arq+'.gltf'))
    for m in bpy.data.materials:
        b=next((x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'),None)
        if m.name.startswith('M_aceso_luz'): b.inputs['Emission Strength'].default_value=LUZ if noite else 7
        if m.name.startswith('M_letreiro'): b.inputs['Emission Strength'].default_value=5
    mv=[a for a in sys.argv[5:] if '=' in a]
    if mv:
        from mathutils import Quaternion
        G=dict(p.split('=') for p in mv[0].split(','))
        for p in json.load(open(os.path.join(AQ,'..','trem.json' if '6m' in arq else 'trem-carro.json')))['pecas']:
            for k,v in G.items():
                if p['no'].startswith(k):
                    ob=bpy.data.objects[p['no']]; e=Vector((p['eixo'][0],-p['eixo'][2],p['eixo'][1]))
                    if p['unidade']=='metros': ob.location+=e*float(v)
                    else: ob.rotation_mode='QUATERNION'; ob.rotation_quaternion=Quaternion(e,math.radians(float(v)))
    fr=any(v in ('fora','fora_perto','truque','ponta') for v in vs.split(','))
    S=cena(w,int(w*.6),noite,int(os.environ.get('AM','28'))); fundo(noite) if not fr else None; fs=[]
    if fr: me=bpy.data.meshes.new('chao'); me.from_pydata([(-60,-60,-1.56),(60,-60,-1.56),(60,60,-1.56),(-60,60,-1.56)],[],[(0,1,2,3)]); me.materials.append(MT.simples('chao',(.16,.145,.125),.95)); S.collection.objects.link(bpy.data.objects.new('chao',me)); [bpy.data.objects.new('t',None) for _ in ()]
    for v in vs.split(','): MB.foto(S,v,*VI[v],f'{SAI}p_{v}{"_n" if noite else ""}.png'); fs.append(f'{SAI}p_{v}{"_n" if noite else ""}.png')
    MB.junta_fotos(fs,saida,2 if len(fs)>1 else 1)
