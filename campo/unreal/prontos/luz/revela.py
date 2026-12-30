# revela o EXR: ar pela distancia, brilho em volta da luz forte, exposicao, curva AgX, vinheta fraca. python3 revela.py COND CAM [EV]
import sys,json,math,numpy as np,OpenEXR,bpy; from scipy.ndimage import gaussian_filter as G, median_filter as MF, maximum_filter as MX
c,q=sys.argv[1:3]; P='/home/claude/previa/luz24/'; J=json.load(open(P+f'{c}-{q}.json'))
A={'amanhecer':-1.9,'manha':.10,'meiodia':.15,'nublado':-.85,'temporal':-2.0,'depois':-.8,'azul':-2.35,'noite':.0,'garoa':-.35,'inverno':-.85}
ev=J['ev']+A[c]+(float(sys.argv[3]) if len(sys.argv)>3 else 0)
f=OpenEXR.File(P+f'{c}-{q}.exr'); ch={}
for p in f.parts:
    for k,v in p.channels.items(): ch[k]=v.pixels
im=next((v for k,v in ch.items() if 'Combined' in k and v.ndim==3),None)
if im is None: im=np.stack([next(v for k,v in ch.items() if 'Combined' in k and k.endswith('.'+x)) for x in 'RGB'],-1)
im=im[...,:3].astype(np.float64); z=next(v for k,v in ch.items() if k.endswith(('Depth.Z','Depth.V','Depth'))).astype(float); z=z[...,0] if z.ndim==3 else z
z=MF(MX(z,3),7) if c in('temporal','garoa') else z; H,W=z.shape; ceu=z>1e4; zz=np.minimum(z,600)
cor=im[ceu&(np.arange(H)[:,None]>H*.30)].reshape(-1,3); cor=np.median(cor,0)*(.62 if J['cl']>5 else 1) if len(cor) else im.mean((0,1)); 
if J['cl']<5: b=np.stack([G(np.minimum(im[...,k],np.percentile(im[...,k],99.7)),W/14) for k in range(3)],-1); cor=b*1.1+cor
t=np.exp(-J['neb']*zz*(1 if not J['cl']<5 else 1.4))[...,None]; t=np.where(ceu[...,None],math.exp(-J['neb']*150) if J['neb']>.004 else 1.,t); im=im*t+cor*(1-t)*(.55 if c=='temporal' else 1)
e=im*2**ev; dia=J['cl']>300; f_=np.clip(e-(3.5 if dia else 1.8),0,30)/2**ev; gl=sum(w*np.stack([G(f_[...,k],W*s) for k in range(3)],-1) for w,s in(((.06,.004),(.02,.014),(.012,.045)) if dia else ((.10,.004),(.05,.014),(.030,.045))))
im=im+gl; yy,xx=np.mgrid[0:H,0:W]; r=np.hypot((xx-W/2)/(W/2),(yy-H/2)/(H/2)); im*=(1-.10*np.clip(r-.45,0,1)**1.5)[...,None]
rg=np.random.default_rng(3); im*=1+.018*rg.normal(0,1,(H,W,1))
bi=bpy.data.images.new('x',W,H,float_buffer=True); bi.colorspace_settings.name='Linear Rec.709'; bi.pixels=np.concatenate([im[::-1],np.ones((H,W,1))],-1).astype(np.float32).ravel(); S=bpy.context.scene; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; S.view_settings.exposure=ev; S.render.image_settings.file_format='JPEG'; S.render.image_settings.quality=94; bi.save_render(P+f'{c}-{q}.jpg',scene=S)
from PIL import Image; a=np.asarray(Image.open(P+f'{c}-{q}.jpg').convert('L')); print(c,'preto,meio,claro,pico',[int(np.percentile(a,p)) for p in(10,50,90,99)])
