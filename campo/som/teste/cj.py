# roda cenas no Chromium com o som.js de verdade e grava em wav para o juiz
import sys;sys.path.insert(0,'/home/claude/bancada')
from cena import *;import soundfile as sf
out='/tmp/cenas';os.makedirs(out,exist_ok=True)
L=[(a.rsplit('=',1)[0],int(a.rsplit('=',1)[1])) for a in sys.argv[1:]]
for n,(x,r) in roda(L).items():
    f=n.replace(':','--');m=np.abs(x).max();sf.write(f'{out}/{f}.wav',x/m*.7,48000);print(n,'pico %.1f LUFS %.1f'%(20*np.log10(m+1e-9),lufs(x,48000)),{k:(round(v,3) if isinstance(v,float) else v) for k,v in r.items() if k!='est'},r['est']['erros'][:3],r['est']['pico'])
