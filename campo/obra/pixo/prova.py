# Prova: o mesmo pixo na porta de enrolar, do jeito velho (placa na frente) e do jeito novo (tinta que segue a lâmina)
import sys,os; sys.path.insert(0,os.path.abspath('../perto')); from base import *
import numpy as np; from PIL import Image
comeca(); LG,AL=3.6,2.3; nx,nz=900,1150; at=Image.open('T_pixo_tinta.png'); ce=lambda c,l: at.crop((c*1024,l*512,c*1024+1024,l*512+512))
def lam(z):  # lâmina de porta de enrolar: barriga e dobra funda a cada 7,5 cm
    t=(z/.075)%1; return .013*math.sin(pi*min(1,t/.80))**.7 if t<.80 else -.006*math.sin(pi*(t-.80)/.20)
X=np.linspace(-LG/2,LG/2,nx+1); Zz=np.linspace(0,AL,nz+1); D=np.array([lam(z) for z in Zz]); vs=[];fs=[]
def am(x,z): return .016*math.exp(-((x-.75)**2+(z-.55)**2)/.05)+.003*noise.noise(V((x*2,z*2,1)))
for x in X:
    for j,z in enumerate(Zz): vs.append(V((x,1.0-D[j]+am(x,z),z)))
for i in range(nx):
    for j in range(nz): fs.append((i*(nz+1)+j,(i+1)*(nz+1)+j,(i+1)*(nz+1)+j+1,i*(nz+1)+j+1))
PO=mat('porta',(.085,.125,.105),.42,.35,.85,(.055,.028,.012),.5,0,.25,1.1); o=obj('porta',vs,fs,PO)
# tinta por vértice nao basta: textura projetada de frente
W,Hh=3600,2300; T=Image.new('RGB',(W,Hh)); 
for (c,l),(x,z,lg) in (((2,2),(-1.62,1.02,1.95)),((3,0),(.10,.95,1.62)),((0,1),(-1.3,.22,2.5))):
    q=ce(c,l).resize((int(lg*1000),int(lg*500)),Image.LANCZOS); k=np.asarray(q); px,py=int((x+LG/2)*1000),Hh-int((z)*1000)-q.size[1]; B=np.asarray(T).copy(); y0=max(0,py); reg=B[y0:y0+k.shape[0],max(0,px):px+k.shape[1]]; B[y0:y0+k.shape[0],max(0,px):px+k.shape[1]]=np.maximum(reg,k[:reg.shape[0],:reg.shape[1]]); T=Image.fromarray(B)
# a lâmina filtra: o jato vem de frente, a dobra funda pega menos e a barriga gasta com o abre e fecha
a=np.asarray(T).astype('f4')/255; z=(Hh-1-np.arange(Hh))/1000; t=(z/.075)%1; pega=np.where(t<.80,1-.16*np.exp(-((t-.42)/.16)**2),.42)[:,None]; rn=np.random.default_rng(2); from scipy.ndimage import gaussian_filter as gf
g=gf(rn.standard_normal((Hh,W)),(1.2,14)); g/=g.std(); risco=np.clip(g-1.7,0,1)*np.exp(-((t-.42)/.2)**2)[:,None]; tinta=np.clip(a[...,0]*pega-risco*.9+a[...,1]*.55*pega,0,1); Image.fromarray((tinta*255).astype('u1')).save('/tmp/tinta.png'); Image.fromarray((np.clip(a[...,2]*pega,0,1)*255).astype('u1')).save('/tmp/esp.png')
uv=o.data.uv_layers.new(name='proj'); co=[(v.x/LG+.5,v.z/AL) for v in vs]
for i,l in enumerate(o.data.loops): uv.data[i].uv=co[l.vertex_index]
n=PO.node_tree; N,L=n.nodes,n.links; P=N['Principled BSDF']; u=N.new('ShaderNodeUVMap'); u.uv_map='proj'
def im(f): i=N.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(f); i.image.colorspace_settings.name='Non-Color'; L.new(u.outputs[0],i.inputs[0]); return i.outputs[0]
ti,es=im('/tmp/tinta.png'),im('/tmp/esp.png')
def mix(sock,val,tipo):
    e=P.inputs[sock]; m=N.new('ShaderNodeMix'); m.data_type=tipo; k=(6,7,2) if tipo=='RGBA' else (2,3,0); L.new(ti,m.inputs[0])
    if e.links: L.new(e.links[0].from_socket,m.inputs[k[0]])
    else: m.inputs[k[0]].default_value=e.default_value
    m.inputs[k[1]].default_value=val; L.new(m.outputs[k[2]],e)
mix('Base Color',(.012,.012,.014,1),'RGBA'); mix('Roughness',.50,'FLOAT'); mix('Metallic',0.,'FLOAT')
b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.5; b.inputs['Distance'].default_value=.0009; L.new(es,b.inputs['Height']); L.new(P.inputs['Normal'].links[0].from_socket,b.inputs['Normal']); L.new(b.outputs[0],P.inputs['Normal'])
for x in(-LG/2-.04,LG/2+.04): caixa((x,.98,AL/2),(.08,.10,AL),mat('trilho',(.20,.21,.21),.45,.8,.8,(.08,.035,.015),.6),.004)
s=bpy.context.scene; foto([((-1.55,-1.05,1.45),(-.15,1.0,1.18),30,0)],sys.argv[1],40,1250,900)
