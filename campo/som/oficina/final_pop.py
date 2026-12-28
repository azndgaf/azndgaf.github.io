# Popular 1.0: grava o banco de ciclos e refaz os laços antigos (mesmos nomes) com o próprio banco, 8 s cada e sem repetir a ordem
from banco import *
import soundfile as sf,glob
o=pickle.load(open('pop.pkl','rb'));y,m=faz(o,'popular',4,-20);sr=24000;A=RAIZ+'/arquivos/motor/'
os.makedirs('/tmp/b',exist_ok=True);y.astype(np.float32).tofile('/tmp/b/popular.f32');json.dump(m,open('/tmp/b/popular.json','w'))
q=S.resample_poly(y,1,2);sf.write('/tmp/b/p32.wav',q,sr,subtype='FLOAT');subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/b/p32.wav','-c:a','flac','-compression_level','12','-sample_fmt','s16','-dither_method','triangular_hp',A+'banco-popular.flac'],check=True)
B=json.load(open(RAIZ+'/bancos.json')) if os.path.exists(RAIZ+'/bancos.json') else {}
B['popular']=dict(arquivo='arquivos/motor/banco-popular.flac',sr=SR,passo=m['passo'],amostras=len(y),ganho=.73,fontes=['FS:141267','FS:141268','FS:141269','FS:141459','BSB:187'],kb=os.path.getsize(A+'banco-popular.flac')//1024,trechos=m['trechos']);B['popular-cabine']=dict(usa='popular',corte=3200,ganho=.73)
json.dump(B,open(RAIZ+'/bancos.json','w'),separators=(',',':'));print(B['popular']['kb'],'kB')
for f in glob.glob(REG+'motor-popular-*.json')+glob.glob(A+'motor-popular-*'):os.remove(f)
FT=['FS:141267','FS:141268','FS:141269','FS:141459','BSB:187']
J=[('popular',c,r) for c,L in(('pe',(820,1700,2500,3300,4300,5500)),('alivio',(820,1600,2400,3200,4200))) for r in L]+[('popular-cabine',c,r) for c,L in(('pe',(820,1700,2500,3500,4600,5600)),('alivio',(820,2000,3200))) for r in L]
json.dump([[f'{a}-{c}-{r}',r,int(c=='pe')] for a,c,r in J],open('/tmp/b/J.json','w'));subprocess.run(['node','laco.mjs','popular'],check=True)
import random
for a,c,r in J:
    x=np.fromfile(f'/tmp/b/{a}-{c}-{r}.f32',np.float32).astype(float)
    if 'cabine' in a:x=prat(prat(x,2500,-9,True),110,2)
    z,k=laco(x,8.,.09);id=f'motor-{a}-{c}-{r}';f=grava(id,z,'motor',FT,('Popular 1.0'+(' por dentro' if 'cab' in a else ''))+f', {r} rpm, '+('pé embaixo' if c=='pe' else 'aliviando'),loop=True,nivel=-20,motor=a,carga=c,giro=r,evento=id,segundos_reais=round(sum(t['n'] for t in m['trechos'])/SR,1),kb=96,nota='ciclos sorteados do banco de 130 s, sem repetir a ordem');print(id,'casa %.2f'%k,f['med']['lufs'],f['emenda'])
