import sys;sys.path[:0]=['/home/claude/bancada','/home/claude/som']
from cena import *;import soundfile as sf
L=sys.argv[1:];R=roda([(a,20) for a in L])
os.makedirs('/tmp/t',exist_ok=True)
for n,(x,r) in R.items():
    if n.startswith('dir'):print(n,'E %.1f D %.1f'%tuple(20*np.log10(x.std(0)+1e-9)));continue
    print(n,'LUFS %.1f pico %.1f'%(lufs(x,48000),20*np.log10(np.abs(x).max())),[round(20*np.log10(x[int(t*48000):int((t+.1)*48000)].std()+1e-9)) for t in np.arange(5.4,8,.15)],r['est']['pico'],r['est']['erros'],'ms',round(r['ms'],2));sf.write('/tmp/t/'+n.replace('rua3:','tiro--').replace(':','-')+'.wav',x/np.abs(x).max()*.8,48000)
