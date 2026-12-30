# O que todo trecho do lado de lá usa: ferramentas do Palmeiral, chão na cota velha, parede com vão, letra tirada do SVG da Marca, luz
import sys,os; AQ=os.path.dirname(os.path.abspath(__file__)); TN=int(os.environ.get('T','1')); os.environ['PF_TEX']='/tmp/pf/ft'; sys.path[:0]=[AQ,AQ+'/../palmeiral',AQ+'/../palmeiral/frente']
import lib; from coisas import *; from roupa import *; import roupa as RP; import re,json,cv2,base as BS; from base import UN,mundo
AQ=os.path.dirname(os.path.abspath(__file__)); S=f'/tmp/pf/au/t{TN}/'; bpy.ops.wm.read_factory_settings(use_empty=True); ESC.update(roupa=1); r=random.Random(TN*7+1)
ESP.update(vidro_loja=dict(c=(.93,.96,.95),r=.02,t=1),vidro_fosco=dict(c=(.80,.84,.83),r=.45,t=1),latao=dict(c=(.52,.37,.16),r=.30,m=1),aco=dict(c=(.055,.055,.06),r=.38,m=1),aceso_quente=dict(c=(1,.80,.56),e=26),aceso_neutro=dict(c=(1,.93,.84),e=20),aceso_halo=dict(c=(1,.84,.60),e=5),espelho=dict(c=(.80,.82,.81),r=.03,m=1),vinil_lilas=dict(c=(.30,.24,.46),r=.6),vinil_branco=dict(c=(.78,.77,.74),r=.55),esmalte=dict(c=(.02,.05,.16),r=.2),esmalte_branco=dict(c=(.75,.75,.71),r=.22))
_mat=lib.material
def material(n):   # calçada, asfalto e parede têm textura própria do trecho; o resto é o jogo comum
    if n not in('calcada','asfalto','parede'): return _mat(n)
    k=f'M_au{TN}_{n}'
    if k in bpy.data.materials: return bpy.data.materials[k]
    a=bpy.data.materials.new(k); a.use_nodes=True; a.use_backface_culling=False; N,L=a.node_tree.nodes,a.node_tree.links; p=N['Principled BSDF']; I={}
    for q in('cor','normal','orm'): x=N.new('ShaderNodeTexImage'); x.image=bpy.data.images.load(f'{S}T_au{TN}_{n}_{q}.jpg'); x.image.colorspace_settings.name='sRGB' if q=='cor' else 'Non-Color'; x.extension='EXTEND'; I[q]=x.outputs[0]
    L.new(I['cor'],p.inputs['Base Color']); nm=N.new('ShaderNodeNormalMap'); L.new(I['normal'],nm.inputs['Color']); L.new(nm.outputs[0],p.inputs['Normal']); s=N.new('ShaderNodeSeparateColor'); L.new(I['orm'],s.inputs[0]); L.new(s.outputs[1],p.inputs['Roughness']); L.new(s.outputs[2],p.inputs['Metallic']); return a
lib.material=material
# ---- cota velha: calçada, guia e pista, lidas do chão da obra
CV=np.load(AQ+'/chao_velho.npz'); XV,YV,HV=CV['X'],CV['Y'],CV['H']; from scipy.interpolate import RegularGridInterpolator as RG; from scipy.ndimage import gaussian_filter1d as g1
_yg=np.array([YV[np.nanargmax(-np.diff(HV[(YV<-1.2)&(YV>-2.6)][:,j]))+int(np.sum(YV>=-1.2))]-.025 for j in range(len(XV))]); _yg=g1(_yg,16); yguia=lambda x:np.interp(x,XV,_yg)      # onde a guia cai
_zc=g1(np.array([HV[np.argmin(abs(YV+1.0)),j] for j in range(len(XV))]),4); _zc2=g1(np.array([HV[np.argmin(abs(YV+.2)),j] for j in range(len(XV))]),4)
def zcal(x,y): return np.interp(x,XV,_zc)+(np.asarray(y)+1.0)/.8*(np.interp(x,XV,_zc2)-np.interp(x,XV,_zc))
_ha=HV[(YV<-2.6)]; _ya=YV[YV<-2.6]; _rg=RG((-_ya,XV),g1(g1(np.where(np.isnan(_ha),np.nanmean(_ha),_ha),4,axis=1),5,axis=0),bounds_error=False,fill_value=None); zpis=lambda x,y:_rg(np.stack(np.broadcast_arrays(-np.minimum(np.asarray(y,float),-2.7),x),-1))
EIXO=lambda x:np.interp(x,[-8.6,-1.15,-.58,6.85,75],[-8.116,-8.158,-8.159,-8.136,-7.9])      # beira do asfalto de Interiores 1
_C,_A=np.load(S+'calcada.npz'),np.load(S+'asfalto.npz'); Q=lambda D:RG((D['s'],D['x']),D['h'],bounds_error=False,fill_value=None); hC,hA=Q(_C),Q(_A)
def bordaE():   # cota da beira de lá, tirada do arquivo publicado, para a emenda fechar
    P=[]
    for t in('rua','rua-hotel','rua-cantina'):
        f=UN+f'prontos/{t}/chao.gltf'
        if not os.path.exists(f): continue
        g=BS.G(f)
        for nd,pr,tr in g.nos():
            if 'asfalto' in nd['name']: v=BS.local(g.acc(pr[0]['attributes']['POSITION'])+tr); P.append(v[v[:,1]>EIXO(v[:,0])-.012])
    v=np.concatenate(P); v=v[np.argsort(v[:,0])]; return v
_be=bordaE()
def zeixo(x): z=zpis(x,EIXO(x)); return np.where((x>_be[0,0])&(x<_be[-1,0]),np.interp(x,_be[:,0],_be[:,2]),z)
def zchao(x,y):
    yg=yguia(x)
    if y>yg-.0: return float(zcal(x,y)+hC([[min(2.0,-y*2.17/-(yg-.0)),x]])[0])
    s=float(np.interp(y,[float(EIXO(x)),float(yg)],[6.,0.])); return float(np.ravel(zpis(x,y))[0]+hA([[s,x]])[0])
def monta_chao(x0,x1):
    p=Peca('calcada_e_guia'); xs,ss=_C['x'],_C['s']; h=_C['h']; X_,_=np.meshgrid(xs,ss); yg=yguia(X_); R_=.028; V=np.empty(X_.shape+(3,))
    for j,s in enumerate(ss):
        y0=yg[j]
        if s<=2.145: y=y0*s/2.17; z=zcal(xs,y); n=(0,1)
        else: a=min((s-2.145)/R_,1.45); rest=max(0,s-2.145-R_*1.45); y=y0*2.145/2.17-R_*math.sin(a)-rest*.11; z=zcal(xs,y0)-R_*(1-math.cos(a))-rest*.99; n=(-math.sin(a),math.cos(a))
        V[j]=np.stack([xs,y+h[j]*n[0],z+h[j]*n[1]],-1)
    nx=len(xs); f=[(j*nx+i,(j+1)*nx+i,(j+1)*nx+i+1,j*nx+i+1) for j in range(len(ss)-1) for i in range(nx-1)]; uv=[[((xs[b]-x0)/(x1-x0),1-ss[a]/2.42) for a,b in((j,i),(j+1,i),(j+1,i+1),(j,i+1))] for j in range(len(ss)-1) for i in range(nx-1)]; p.add(V.reshape(-1,3),f,'calcada','#ffffff',uv,True,0)
    p=Peca('asfalto'); xs,ss=_A['x'],_A['s']; h=_A['h']; X_,_=np.meshgrid(xs,ss); yg,ye=yguia(X_)-.035,EIXO(X_); t=(ss/6.)[:,None]; Y=yg+(ye-yg)*t; Zv=zpis(X_,Y); dz=zeixo(xs)-Zv[-1]-h[-1]; k=np.clip((ss-5.2)/.8,0,1)[:,None]; Z=Zv+h+dz[None]*k*k*(3-2*k); Z[0]+=.0; V=np.stack([X_,Y,Z],-1); nx=len(xs); f=[(j*nx+i,(j+1)*nx+i,(j+1)*nx+i+1,j*nx+i+1) for j in range(len(ss)-1) for i in range(nx-1)]; uv=[[((xs[b]-x0)/(x1-x0),1-ss[a]/6.) for a,b in((j,i),(j+1,i),(j+1,i+1),(j,i+1))] for j in range(len(ss)-1) for i in range(nx-1)]; p.add(V.reshape(-1,3),f,'asfalto','#ffffff',uv,True,0)
def eixo(a,b,cortes,q=.02): e=sorted({a,b,*[c for c in cortes if a<c<b]}); o=[]; [o.extend(np.linspace(u,w,max(1,int((w-u)/q))+1)[:-1]) for u,w in zip(e,e[1:])]; return np.array(o+[b])
def monta_parede(x0,x1,z0,z1,vaos,ch=lambda x:-99):   # vaos: (x0,x1,z0,z1)
    p=Peca('parede'); G=np.load(S+'parede.npy').astype('f4'); h,w=G.shape; X=eixo(x0,x1,[q for v in vaos for q in v[:2]]); Z=eixo(z0,z1,[q for v in vaos for q in v[2:]]); U,W=np.meshgrid(X,Z,indexing='ij'); H=cv2.remap(G,((U-x0)/(x1-x0)*(w-1)).astype('f4'),((z1-W)/(z1-z0)*(h-1)).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); H[0]=H[-1]=0; n=len(Z); f=[];uv=[]; T=lambda i,j:((X[i]-x0)/(x1-x0),(Z[j]-z0)/(z1-z0))
    for i in range(len(X)-1):
        for j in range(n-1):
            a,b=(X[i]+X[i+1])/2,(Z[j]+Z[j+1])/2
            if any(v[0]<a<v[1] and v[2]<b<v[3] for v in vaos) or b<ch(a): continue
            f.append((i*n+j,(i+1)*n+j,(i+1)*n+j+1,i*n+j+1)); uv.append([T(i,j),T(i+1,j),T(i+1,j+1),T(i,j+1)])
    v=np.stack([U.ravel(),-H.ravel()-.006,W.ravel()],-1); us=sorted({k for q in f for k in q}); mp={k:m for m,k in enumerate(us)}; p.add(v[us],[tuple(mp[k] for k in q) for q in f],'parede','#ffffff',uv,True,0); return p
def svg(loja):   # grupos do letreiro da Marca -> polígonos em metros, centrados na origem da peça
    t=open(UN+f'../marca/letreiros/{loja}.svg').read(); o={}
    for g in re.finditer(r'<g id="([\w-]+)"[^>]*data-origem="([\d.\- ]+)"[^>]*>(.*?)</g>',t,re.S):
        ox,oy=map(float,g[2].split()); L=[]
        for q in re.finditer(r'<path class="([\w-]+)" id="([\w-]+)" d="([^"]+)"',g[3]): L.append((q[1],q[2],[[((float(a)-ox)/1000,(oy-float(b))/1000) for a,b in re.findall(r'(-?[\d.]+) (-?[\d.]+)',s_)] for s_ in q[3].split('Z') if s_.strip()]))
        o[g[1]]=L
    return o
def chapa(p,polis,P,fundo,m,cor='#ffffff',mlado=None,bisel=0.):   # recorte com furo; P(u,w,d) põe no mundo, d para a rua
    cu=bpy.data.curves.new('c','CURVE'); cu.dimensions='2D'; cu.fill_mode='FRONT' if not fundo else 'BOTH'; cu.extrude=fundo/2; cu.bevel_depth=bisel; cu.bevel_resolution=1
    for q in polis:
        q=[a for a,b in zip(q,q[1:]+q[:1]) if abs(a[0]-b[0])+abs(a[1]-b[1])>1e-5]
        if len(q)<3: continue
        s_=cu.splines.new('POLY'); s_.points.add(len(q)-1); [setattr(s_.points[i],'co',(a,b,0,1)) for i,(a,b) in enumerate(q)]; s_.use_cyclic_u=True
    o=bpy.data.objects.new('c',cu); bpy.context.scene.collection.objects.link(o); me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); v=[P(a.co.x,a.co.y,a.co.z+fundo/2) for a in me.vertices]; fr=[];la=[]
    for q in me.polygons: (fr if abs(q.normal.z)>.7 else la).append(tuple(q.vertices))
    fr and p.add(v,fr,m,cor,None,False,0); la and p.add(v,la,mlado or m,cor,None,False,0); bpy.data.objects.remove(o)
def perfil(p,a,b,w,d,m='aco',cor='#ffffff',bev=.002):   # barra reta de a até b no plano da fachada
    a,b=np.array(a,float),np.array(b,float); c=(a+b)/2; L=np.abs(b-a); bx(p,c,(max(L[0],w),d,max(L[2],w)),m,cor,bev)
def sala(p,x0,x1,y0,y1,z0,z1,piso,par,teto,mp='cimento'):
    gr(p,lambda u,v:(x0+(x1-x0)*u,y0+(y1-y0)*v,z0),30,14,mp,piso,suja=0); gr(p,lambda u,v:(x0+(x1-x0)*u,y0+(y1-y0)*v,z1),10,6,'reboco',teto,suja=0)
    for a,b in(((x0,y0),(x0,y1)),((x1,y0),(x1,y1)),((x0,y1),(x1,y1))): gr(p,lambda u,v:(a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u,z0+(z1-z0)*v),16,12,'reboco',par,suja=0)
_suj=lib.sujeira
def sujeira(v,nz,s): q=np.array(v,float); q[:,2]-=zcal(q[:,0],0.); return _suj(q,nz,s)      # aqui o chão não é o zero
lib.sujeira=sujeira
LUZ=[]
def luz(nome,p,lm,K,cor,tipo='PointLight',raio=.05,alvo=None,tam=None,nota='',ang=None): LUZ.append(dict(nome=nome,p=list(map(float,p)),lm=lm,K=K,cor=cor,tipo=tipo,raio=raio,alvo=alvo and list(map(float,alvo)),tam=tam,nota=nota,ang=ang))
SOLTOS={}; TECIDOS=[]
def solto(nome,kg,mt): SOLTOS[nome]=dict(massa_kg=kg,material=mt)
def fim():
    bpy.context.scene.frame_set(1); OB=[fecha(p) for p in TODAS if p.b]; tri={}
    for o in OB: o.data.calc_loop_triangles(); tri[o.name]=len(o.data.loop_triangles)
    print(sorted(tri.items(),key=lambda q:-q[1])); print('TOTAL',sum(tri.values())); json.dump(dict(luzes=LUZ,soltos=SOLTOS,tecidos=TECIDOS,tri=tri),open(S+'cena.json','w')); bpy.ops.wm.save_as_mainfile(filepath=S+'cena.blend')
