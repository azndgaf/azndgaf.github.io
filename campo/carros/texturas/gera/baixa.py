"""Roda no GitHub Actions (materiais.yml). Só ambientCG e Poly Haven, os dois 100% CC0.
fonte/BUSCA: palavras; devolve folhas de miniaturas e candidatos.json para escolher.
fonte/LISTA: 'nome origem id [lado_m]'; baixa a versão 2K, reduz, confere a emenda (conserta se precisar) e grava fonte/<nome>_{cor,normal,dados}.webp + ORIGEM.json."""
import io, json, os, re, sys, time, urllib.parse, urllib.request, zipfile, numpy as np
from PIL import Image, ImageDraw
F=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','fonte')
def pega(u,n=3,t=45):
    for i in range(n):
        t0=time.time()
        try: return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Cr1meHed1ondo/1.0 (jogo gratuito; github.com/azndgaf)'}),timeout=t).read()
        except Exception as e: er=e; print('tentativa',i,round(time.time()-t0,1),'s',u[:110],repr(e)[:120],flush=True); time.sleep(1+2*i)
    print('FALHOU',u,er); return None
def linhas(a): p=os.path.join(F,a); return [l.split('#')[0].strip() for l in open(p) if l.split('#')[0].strip()] if os.path.exists(p) else []
def busca():
    L=linhas('BUSCA'); C=[]
    if not L: return
    ph=json.loads(pega('https://api.polyhaven.com/assets?t=textures') or b'{}'); print('polyhaven',len(ph),flush=True)
    for q in L:
        r=json.loads(pega('https://ambientcg.com/api/v2/full_json?type=Material&limit=60&include=displayData,dimensionsData,imageData&q='+urllib.parse.quote(q)) or b'{}'); print(q,'ambientcg',len(r.get('foundAssets',[])),flush=True)
        for a in r.get('foundAssets',[]):
            im=a.get('previewImage') or {}; C.append(dict(q=q,o='ambientcg',id=a['assetId'],dim=[a.get('dimensionX'),a.get('dimensionY')],mini=im.get('256-PNG') or im.get('256-JPG-FFFFFF') or next(iter(im.values()),None)))
        for i,a in ph.items():
            if q.lower() in (i+' '+' '.join(a.get('tags',[])+a.get('categories',[]))).lower(): C.append(dict(q=q,o='polyhaven',id=i,dim=a.get('dimensions'),mini=f'https://cdn.polyhaven.com/asset_img/thumbs/{i}.png?width=256&height=256'))
    vis=set(); C=[c for c in C if not ((c['o'],c['id']) in vis or vis.add((c['o'],c['id'])))]; json.dump(C,open(f'{F}/candidatos.json','w'),indent=0); print(len(C),'candidatos')
    from concurrent.futures import ThreadPoolExecutor
    ims=list(ThreadPoolExecutor(8).map(lambda c:pega(c['mini'],1,15) if c['mini'] else None,C)); n=70
    for k in range(0,len(C),n):
        S=Image.new('RGB',(10*200,7*216),(40,40,40)); d=ImageDraw.Draw(S)
        for i,(c,b) in enumerate(zip(C[k:k+n],ims[k:k+n])):
            x,y=i%10*200,i//10*216
            try: m=Image.open(io.BytesIO(b)).convert('RGBA').resize((198,198)); S.paste(m,(x,y),m)
            except Exception: pass
            d.text((x+2,y+200),('A ' if c['o']=='ambientcg' else 'P ')+c['id'][:30],fill='white')
        S.save(f'{F}/folha{k//n}.webp',quality=80)
def emenda(a):   # degrau da borda contra o de dentro
    r=[]
    for e in (0,1): d=np.abs(np.diff(a.astype(np.float32),axis=e)).mean(axis=(1-e,2)); r.append(np.abs(np.take(a,0,e).astype(np.float32)-np.take(a,-1,e)).mean()/max(np.percentile(d,99),.5))
    return max(r)
def costura(A):  # mistura cruzada nas bordas, só quando a fonte não repete
    n=A.shape[0]; b=n//8; m=n-b; t=np.linspace(0,1,b)[:,None,None]; w=np.sqrt(t); v=np.sqrt(1-t); me=A.mean((0,1)); A=A-me; B=A[:m].copy(); B[:b]=A[:b]*w+A[m:]*v; A=B; C=A[:,:m].copy(); w,v=w.transpose(1,0,2),v.transpose(1,0,2); C[:,:b]=A[:,:b]*w+A[:,m:]*v; return C+me
def baixa(nome,o,i,lado=None):
    M={}; pag=lic=None
    if o=='ambientcg':
        pag=f'https://ambientcg.com/a/{i}'; b=pega(f'https://ambientcg.com/get?file={i}_2K-JPG.zip') or pega(f'https://ambientcg.com/get?file={i}_2K-PNG.zip')
        if not b: return None
        z=zipfile.ZipFile(io.BytesIO(b)); P=dict(cor='_Color',normal='_NormalGL',rug='_Roughness',alt='_Displacement',ao='_AmbientOcclusion',metal='_Metalness',alfa='_Opacity')
        for k,s in P.items():
            n=[a for a in z.namelist() if s+'.' in a and a.lower().endswith(('jpg','png'))]
            if n: M[k]=Image.open(io.BytesIO(z.read(n[0])))
        if not lado:
            r=json.loads(pega(f'https://ambientcg.com/api/v2/full_json?id={i}&include=dimensionsData') or b'{}').get('foundAssets',[{}])[0]; lado=(r.get('dimensionX') or 0)/100 or None
    else:
        pag=f'https://polyhaven.com/a/{i}'; f=json.loads(pega(f'https://api.polyhaven.com/files/{i}') or b'{}'); inf=json.loads(pega(f'https://api.polyhaven.com/info/{i}') or b'{}'); lado=lado or (inf.get('dimensions') or [0])[0]/1000 or None
        for k,c in dict(cor=('Diffuse','diff','col'),normal=('nor_gl',),rug=('Rough',),alt=('Displacement',),ao=('AO',),metal=('Metal',)).items():
            for x in c:
                if x in f and '2k' in f[x]: q=f[x]['2k']; q=q.get('jpg') or q.get('png'); b=q and pega(q['url']); 
                else: continue
                if b: M[k]=Image.open(io.BytesIO(b)); break
    if 'cor' not in M or 'normal' not in M: print('incompleto',nome,i,list(M)); return None
    def arr(k,c):
        if k not in M: return None
        a=np.asarray(M[k]); a=(a/257).astype(np.uint8) if a.dtype==np.uint16 or a.dtype==np.int32 else a.astype(np.uint8); return np.asarray(Image.fromarray(a).convert('RGB' if c==3 else 'L').resize((1024,1024),Image.LANCZOS)).reshape(1024,1024,c)
    cor,nor=arr('cor',3),arr('normal',3); D=[arr(k,1) for k in ('rug','alt','ao')]; D=np.dstack([d if d is not None else np.full((1024,1024,1),v,np.uint8) for d,v in zip(D,(180,128,255))]); T=np.dstack([cor,nor,D]); e=[round(float(emenda(x)),2) for x in (cor,nor)]; cost='alfa' not in M and max(e)>2.2
    if cost: T=np.clip(costura(T.astype(np.float32)),0,255).astype(np.uint8); lado=lado and lado*7/8
    for s,a,q in (('cor',T[...,:3],90),("normal",T[...,3:6],90),('dados',T[...,6:],86)): Image.fromarray(a).save(f'{F}/{nome}_{s}.webp',quality=q,method=5,use_sharp_yuv=True)
    if 'alfa' in M: Image.fromarray(arr('alfa',1)[...,0]).save(f'{F}/{nome}_alfa.webp',lossless=True)
    met=float(np.asarray(M['metal'].convert('L')).mean()/255) if 'metal' in M else 0
    return dict(origem=o,id=i,pagina=pag,licenca='CC0 1.0',licenca_url='https://docs.ambientcg.com/license/' if o=='ambientcg' else 'https://polyhaven.com/license',lado_m=lado,emenda=e,costurado=cost,metal=round(met,3),mapas=sorted(M))
if __name__=='__main__':
    busca(); p=f'{F}/ORIGEM.json'; O=json.load(open(p)) if os.path.exists(p) else {}
    for l in linhas('LISTA'):
        v=l.split(); n,o,i=v[:3]
        if O.get(n,{}).get('id')==i and os.path.exists(f'{F}/{n}_cor.webp'): continue
        try: r=baixa(n,o,i,float(v[3]) if len(v)>3 else None)
        except Exception as e: print('ERRO',n,i,repr(e)); r=None
        if r: O[n]=r; print('ok',n,i,r['lado_m'],r['emenda'])
    json.dump(O,open(p,'w'),ensure_ascii=False,indent=1)
