"""monta.py: junta tudo num arquivo só (../ver.html). Precisa de node com three e esbuild em $NM"""
import base64,json,os,subprocess,sys,io; from PIL import Image,ImageFilter
A=os.path.dirname(os.path.abspath(__file__)); W='/tmp/pv/web/'; NM=os.environ.get('NM','/tmp/gel/r/node_modules'); T='/tmp/pv/wb/'; os.makedirs(T,exist_ok=True); sys.path.insert(0,A+'/../fonte'); import cor
b=lambda x,m:f'data:{m};base64,'+base64.b64encode(x).decode(); d=dict(bin=base64.b64encode(open(W+'b.bin','rb').read()).decode(),lut=b(open(A+'/../mapas/T_pele_lut.png','rb').read(),'image/png'))
for f in os.listdir(W):
    if f.endswith('.webp'): d[f[:-5]]=b(open(W+f,'rb').read(),'image/webp')
C=A+'/../../../../'
for n,f in dict(janela='interiores/fotos/sala-dia.jpg',sol='unreal/fotos/ordem2-dia.jpg',poste='unreal/prontos/rua-padaria/foto-da-subida.jpg').items(): i=Image.open(C+f).convert('RGB').resize((960,540)).filter(ImageFilter.GaussianBlur(9)); s=io.BytesIO(); i.save(s,'JPEG',quality=80); d['f_'+n]=b(s.getvalue(),'image/jpeg')
d['f_contra']=d['f_sol']; j=json.load(open(W+'b.json')); j['tom']={k:dict(M=float(cor.acha(*v)),L=v[0]) for k,v in cor.TONS.items()}
open(T+'dados.js','w').write('export default '+json.dumps(d)); json.dump(j,open(T+'b.json','w')); open(T+'app.js','w').write(open(A+'/app.js').read())
if not os.path.exists(T+'node_modules'): os.symlink(NM,T+'node_modules')
subprocess.run([NM+'/.bin/esbuild',T+'app.js','--bundle','--minify','--format=esm','--outfile='+T+'o.js'],check=True); h=open(A+'/base.html').read().replace('/*APP*/',open(T+'o.js').read().replace('</script','<\\/script')); open(A+'/../ver.html','w').write(h); print(round(len(h)/1e6,2),'MB')
