"""Confere: emenda (degrau na borda contra o degrau médio de dentro), versão 512, direção média da normal e peso total."""
from comum import *
from PIL import Image
D=json.load(open(IDX)); ruim=[]; tot=0
for n,d in sorted(D.items()):
    for s in d['arquivos']:
        f=f"{RAIZ}/{n}{'_'+s if s else ''}.webp"; g=f"{RAIZ}/512/{n}{'_'+s if s else ''}.webp"
        for q in (f,g):
            if not os.path.exists(q): ruim.append('falta '+q)
        a=np.asarray(Image.open(f).convert('RGB'),np.float32)
        if s=='normal' and np.abs(a.reshape(-1,3).mean(0)[:2]-127.5).max()>4: ruim.append(f'normal torta {n} {a.reshape(-1,3).mean(0).round(1)}')
        if d.get('repete') is False: continue
        for e in (1,) if n.startswith(('pneu/','metal/disco')) else (0,1):
            tol=10 if n=='pintura/flocos' else 7 if d.get('foto') else 3.6            # o ruído da compressão WebP na borda chega a 3 níveis de 255; antes de comprimir a emenda é zero
            dif=np.abs(np.diff(a,axis=e)).mean(axis=(1-e,2)); b=np.abs(np.take(a,0,e)-np.take(a,-1,e)).mean()
            if b>np.sort(dif)[-10]*1.25+tol: ruim.append(f'emenda {n}_{s} eixo {e}: {b:.1f} contra {dif.mean():.1f}')
for r,_,F in os.walk(RAIZ):
    if os.path.basename(r) not in ('fonte','fotos'): tot+=sum(os.path.getsize(os.path.join(r,x)) for x in F if x.endswith('.webp'))
print(len(D),'conjuntos;',round(tot/1e6,1),'MB em WebP;','tudo certo' if not ruim else '\n'.join(ruim))
