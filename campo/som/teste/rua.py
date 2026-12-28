# mede a cena da avenida inteira e corta em janelas de 20 s para o juiz
import sys;sys.path[:0]=['/home/claude/bancada','/home/claude/som']
from cena import *;import soundfile as sf
from rua_mede import vida,curva
seg=int(sys.argv[1]);os.makedirs('/tmp/cenas',exist_ok=True)
for n,(x,r) in roda([(a,seg) for a in sys.argv[2:]]).items():
    f=n.replace(':','--');print(n,'LUFS %.1f pico %.1f'%(lufs(x,48000),20*np.log10(np.abs(x).max())),vida(x),curva(x),'ms %.2f'%r['ms'],'vozes',r['est']['pico'],'rec',r['est']['recusadas'],r['est']['erros'][:4]);print('  ',[(d[0],d[1],d[2],d[3],d[4]) for d in (r['diario'] or [])])
    np.save('/tmp/cenas/'+f+'.npy',x)
    for k in range(0,seg-19,20):y=x[k*48000:(k+20)*48000];sf.write(f'/tmp/cenas/{f}-{k}.wav',y/np.abs(y).max()*.7,48000)
