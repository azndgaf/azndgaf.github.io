import bpy,sys,pickle,json,numpy as np,struct,os
sys.path.insert(0,'.');import foto,basico;from scipy.spatial import cKDTree
W='./'
def altura(q):
    d=open(basico.PR+f'{q}_corpo.glb','rb').read();l=struct.unpack('<I',d[12:16])[0];g=json.loads(d[20:20+l]);r=[n for n in g['nodes'] if n.get('name')=='root'][0];return json.load(open(W+f'osso_{q}.json'))['J']['root'][2]-r['translation'][1]
def posa(q,x,P,nm,M,h,n=None):
    y=np.c_[x[:,0],x[:,2]-h,-x[:,1]]*100;T=np.array([M[b] for b in nm]);A=np.einsum('vb,bij->vij',P,T);o=(np.einsum('vij,vj->vi',A[:,:3,:3],y)+A[:,:3,3])/100;o=np.c_[o[:,0],-o[:,2],o[:,1]+h]
    if n is None:return o
    m=np.c_[n[:,0],n[:,2],-n[:,1]];m=basico.nz(np.einsum('vij,vj->vi',A[:,:3,:3],m));return o,np.c_[m[:,0],-m[:,2],m[:,1]]
def tenis(q,tipo='jogo'):
    d=pickle.load(open(W+f'{q}_tenis.pkl','rb'))[tipo];J=json.load(open(W+f'osso_{q}.json'));import bota;c=np.array([*bota.CFG[q]['c'],0]);dd=np.array([*bota.CFG[q]['d'],0]);Lb=(np.array(J['J']['ball_l'])-c)@dd;nm=[str(n) for n in np.load(W+f'corpo_{q}.npz',allow_pickle=True)['nomes']]
    a=np.clip((d['L']-(Lb-.022))/.040,0,1);wb=a*a*(3-2*a);X=[];F=[];U=[];N=[];P=[];b=0
    for s,g in(('l',1),('r',-1)):
        p=np.zeros((len(wb),len(nm)));p[:,nm.index('ball_'+s)]=wb;p[:,nm.index('foot_'+s)]=1-wb;X.append(d['x']*[g,1,1]);N.append(d['n']*[g,1,1]);F.append((d['f'] if g>0 else d['f'][:,::-1])+b);U.append(d['uv']);P.append(p);b+=len(wb)
    return dict(x=np.concatenate(X),f=np.concatenate(F),uv=np.concatenate(U),n=np.concatenate(N),P=np.concatenate(P),nm=nm)
def mat_tenis(q):
    m=bpy.data.materials.new('tenis');m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];I=[]
    for k,c in(('cor',1),('orm',0),('normal',0)):i=t.nodes.new('ShaderNodeTexImage');i.image=foto.img(W+f'tex/{q}_tenis_{k}.jpg',bool(c));I.append(i)
    s=t.nodes.new('ShaderNodeSeparateColor');t.links.new(I[1].outputs[0],s.inputs[0]);t.links.new(I[0].outputs[0],b.inputs['Base Color']);t.links.new(s.outputs[1],b.inputs['Roughness']);t.links.new(s.outputs[2],b.inputs['Metallic']);n_=t.nodes.new('ShaderNodeNormalMap');t.links.new(I[2].outputs[0],n_.inputs['Color']);t.links.new(n_.outputs[0],b.inputs['Normal']);return m
TOP=dict(ele='camiseta',ela='regata')
CORPO=dict(ele='corpo_ele.npz',ela='corpo_ela84.npz')
def pele_visivel(q,f,Wc,nm,v):
    some=basico.esconde(q,W+CORPO[q]);return ~some[f].all(1),some
def cena(q,pose,saida,cam,px,am=28,tipo='jogo',esconde=True,lente=85):
    bpy.ops.wm.read_factory_settings(use_empty=True);R=pickle.load(open(W+f'{q}_basico.pkl','rb'));d=np.load(W+CORPO[q],allow_pickle=True);nm=[str(n) for n in d['nomes']];Wc=d['W'].astype(float);h=altura(q);M=basico.poses(q)['poses'][pose] if pose else None
    v=d['v'].astype(float);f=d['f'];vis,_=pele_visivel(q,f,Wc,nm,v);vv=posa(q,v,Wc/Wc.sum(1,keepdims=True),nm,M,h) if pose else v
    o=foto.malha('corpo',vv,f[vis] if esconde else f);o.data.materials.append(foto.liso('pele',(.50,.27,.175) if q=='ela' else (.42,.235,.15),.5,Subsurface_Weight=.1,Subsurface_Radius=(.012,.004,.002)))
    for p in R:
        r=R[p][tipo];x,n=r['x'],r['n']
        if pose:P,_=basico.pesa(q,p,x,r['f'],W+CORPO[q]);x,n=posa(q,x,P,nm,M,h,n)
        t=foto.TRAMA[f'{q}_{p}'];o=foto.malha(p,x,r['f'],r['uv'],r['m'],n);o.data.materials.append(foto.mat_peca(f'{q}_{p}',tipo,t[0],t[1],t[2],sheen=t[3],kc=t[4]))
    s=tenis(q,tipo);x,n=s['x'],s['n']
    if pose:x,n=posa(q,x,s['P'],nm,M,h,n)
    o=foto.malha('tenis',x,s['f'],s['uv'],None,n);o.data.materials.append(mat_tenis(q));foto.FL=float(x[:,2].min());foto.cena(q,saida,cam,px,am=am,lente=lente)
if __name__=='__main__':
    q=sys.argv[1]
    for k,(cam,px) in dict(frente=((( -.25,-1,.90),(0,.09,.88),1.95),(760,1300)),costas=(((.45,1.09,.95),(0,.09,.88),1.95),(760,1300)),pes=(((-.55,-.9,.55),(0,.02,.12),.62),(1300,1300))).items():cena(q,None,W+f'b_{q}_{k}.png',cam,px)
