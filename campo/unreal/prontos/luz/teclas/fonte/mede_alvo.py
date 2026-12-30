import OpenEXR,json,numpy as np,sys,math; sys.path.insert(0,'/home/claude/trab/ceu'); import filme as F; P='/home/claude/previa/luz24/'; K=.052
for k,c in(('3','manha'),('2','depois'),('1','garoa')):
    try: f=OpenEXR.File(P+f'{c}-tudo-T{k}c.exr')
    except Exception as e: print(e); continue
    ch={a:v.pixels for p in f.parts for a,v in p.channels.items()}; im=next(v for a,v in ch.items() if 'Combined' in a and v.ndim==3)[...,:3].astype(float); H,W=im.shape[:2]; print('tecla',k); V={}
    for n,(x,y) in json.load(open(P+f'T{k}-pontos.json')).items():
        i,j=int((1-y)*H),int(x*W); a=np.median(im[i-1:i+2,j-3:j+4].reshape(-1,3),0); L=(a@[.2126,.7152,.0722])/K; V[n]=L*math.pi/.18; print(f'  {n:8} pixel {j},{i}  {V[n]:9.1f} lux   {L:8.2f} nits  cor r/b {a[0]/a[2]:.2f}')
    if 'sol' in V: print('  RAZAO sol/sombra %.1f'%(V['sol']/V['sombra']))
