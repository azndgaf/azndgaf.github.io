"""A prova: a mesma rua, a mesma camera e as mesmas contas do luz24.py, com o ceu desta pasta no lugar do degrade.
   python3 prova24.py COND LARG AMOSTRAS CAM     (depois: revela.py COND CAM)
   HORA=17.5 TIPO=fogo GIRO=40 trocam a hora, o ceu e o giro da casca"""
import sys,os,numpy as np; AQ=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,AQ); import compoe as CP
COND,LG,AM,Q=sys.argv[1],sys.argv[2],sys.argv[3],sys.argv[4]; PV='/home/claude/previa/luz24/'; DIA=os.environ.get('DIA','verao-temporal')
QUAL={'amanhecer':('fogo',150),'manha':('algodao',0),'meiodia':('algodao',120),'nublado':('nublado',0),'temporal':('chumbo',330),'depois':('fogo',90),'azul':('fogo',270),'noite':('noite',0),'garoa':('noite',90),'inverno':('limpo',200)}
tipo,giro=QUAL[COND]; tipo=os.environ.get('TIPO',tipo); giro=float(os.environ.get('GIRO',giro))
VISTO=dict(manha=1.7,meiodia=1.7,inverno=1.6,depois=1.2)      # a camera ve a nuvem mais clara do que ela ilumina (coluna sky_light = 1/isto)
def casca(t):
    f=AQ+'/../texturas/T_ceu_'+t
    if os.path.exists(f+'_lados.png') and not os.environ.get('CRU'):
        import cv2; a=cv2.cvtColor(cv2.imread(f+'_lados.png',-1),cv2.COLOR_BGRA2RGBA); b=cv2.cvtColor(cv2.imread(f+'_resto.png',-1),cv2.COLOR_BGRA2RGBA); a=(a/255.)**2*1.4; r=(b[...,:3]/255.)**2*1.4; return np.concatenate([a,r,b[...,3:]/255.],-1).astype(np.float32)
    return np.fromfile(f'/home/claude/trab/ceu/n{CP.TIPOS.index(t)}.raw',np.float32).reshape(-1,1024,8)
def panorama(A,t,az,al,giro,cidade,W=2048,sai=PV+'ceu.exr'):
    """equiretangular do Blender; so a metade de cima"""
    H=W//2; u=(np.arange(W)+.5)/W; v=1-(np.arange(H//2)+.5)/H; e=np.pi*(v-.5); h=2*np.pi*(u-.5); x=np.cos(e)[:,None]*-np.cos(h); y=np.cos(e)[:,None]*np.sin(h); d=np.stack([x,-y,np.repeat(np.sin(e)[:,None],W,1)],-1)
    c=np.concatenate([CP.pinta(A,k,t,(az-315)%360,al,giro,cidade) for k in np.array_split(d,8)]); im=np.vstack([c,np.zeros_like(c)]).astype(np.float32)
    import cv2; os.environ['OPENCV_IO_ENABLE_OPENEXR']='1'; np.save(sai[:-4]+'.npy',im); return im
def roda(antes=None,sufixo='',mol=None,linha=None):
    """linha: uma linha do dia/*.csv manda em tudo (sol, ceu, agua, nevoa, poste)"""
    src=open(AQ+'/../../luz24.py').read()
    src=src.replace("'M_hotel_calcada')","'M_hotel_calcada','M_cantina_asfalto','M_cantina_calcada')",1).replace("solto=n.startswith(('M_rua_','M_hotel_'))","solto=n.startswith(('M_rua_','M_hotel_','M_cantina_'))",1)      # o trecho 3 saiu depois do luz24.py
    if os.environ.get('HORA'): h=os.environ['HORA']; src=src.replace('=C[COND]\n',f'=C[COND]; h={h}\n',1)
    a=src.index("fo=mix(m2('LESS_THAN'"); b=src.index("bg=N('ShaderNodeBackground')")
    src=src[:a]+'''im_=PROVA.pinta(az,al); bi_=bpy.data.images.new('ceu',im_.shape[1],im_.shape[0],float_buffer=True); bi_.colorspace_settings.name='Linear Rec.709'; bi_.pixels.foreach_set(np.concatenate([im_[::-1],np.ones(im_.shape[:2]+(1,),np.float32)],-1).ravel()); bi_.update()
en_=N('ShaderNodeTexEnvironment'); en_.image=bi_; L(D_,en_.inputs[0]); fo=mix(m2('LESS_THAN',sp.outputs[2],0.),esc(en_.outputs[0],m2('MULTIPLY_ADD',N('ShaderNodeLightPath').outputs[0],PROVA.visto-1.,1.)),tuple(float(x)*.12 for x in im_[:im_.shape[0]//2].mean((0,1)))); '''+src[b:]
    if mol is not None: src=src.replace('=C[COND]\n',f'=C[COND]; mol={mol}\n',1) if '; h=' not in src.split('=C[COND]')[1][:4] else src.replace('=C[COND];',f'=C[COND]; mol={mol};',1)
    src=src.replace('CC.camera(S,Q,pos)','PROVA.antes and PROVA.antes(bpy,pos); CC.camera(S,Q,pos)',1).replace("{COND}-{Q}.","{COND}-{Q}"+sufixo+".")
    pinta_=lambda az,al:panorama(casca(tipo),tipo,az,al,giro,1.2 if al<-6 else .5 if al<0 else 0.); visto=VISTO.get(COND,1.)
    if linha:
        r=linha; f=lambda k:float(r[k]); q=lambda K:(lambda t:(min(1,(t/60.)**-.06 if t>66 else 1),max(0,min(1,(.39*np.log(t)-.632) if t<=66 else 1.13*(t-60)**-.0755)),1. if t>=66 else 0 if t<=19 else max(0,.543*np.log(t-10)-1.196)))(K/100.)
        sc=tuple(float(x)**2.2 for x in q(max(1500,f('sol_kelvin')))); nb=float(np.interp(f('nevoa'),[.002,.003,.005,.007,.01,.02,.045],[.0003,.0004,.0006,.0008,.0009,.0026,.012]))
        src=src.replace("=C[COND]\n",f"=({12 if 'verao' in DIA else 6},{29 if 'verao' in DIA else 21},{int(r['minuto'])/60},{f('sol_lux') if f('sol_lux')>60 else 0},{sc},{f('ceu_lux')},(.2,.4,1.),(.7,.8,1.),.45,{f('molhado')},{1 if f('chuva_mm_h')>5 else 0},{nb},{1 if f('postes')>.5 else 0},{f('letreiros')},.0)\n",1)
        visto=1/f('sky_light')
        def pinta_(az,al):
            a=panorama(casca(r['ceu_a']),r['ceu_a'],az,al,f('giro_a'),f('cidade')); m=f('mistura'); return a if m<.01 else a*(1-m)+m*panorama(casca(r['ceu_b']),r['ceu_b'],az,al,f('giro_b'),f('cidade'))
    import types; m=types.ModuleType('PROVA'); m.__dict__.update(pinta=pinta_,antes=antes,visto=visto); exec(compile(src,'luz24','exec'),dict(__name__='__main__',PROVA=m))
if __name__=='__main__': roda()
