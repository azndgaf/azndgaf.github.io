import sys,numpy as np,soundfile as sf,glob,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from scipy.signal import spectrogram,welch
fs=sorted(glob.glob('saida/*.wav')); fig,ax=plt.subplots(len(fs),2,figsize=(18,3*len(fs)),width_ratios=(3,1))
for a,f in zip(ax,fs):
    x,s=sf.read(f); m=x.mean(1); F,P=welch(m,s,nperseg=16384); tot=P.sum(); b=lambda l,h:10*np.log10(P[(F>=l)&(F<h)].sum()/tot+1e-12)
    side=(x[:,0]-x[:,1])/2; st=20*np.log10(side.std()/m.std()); cr=20*np.log10(np.abs(x).max()/x.std())
    print(f[6:-4].ljust(11),'grave20-60 %.1f 60-150 %.1f 150-500 %.1f 500-2k %.1f 2-6k %.1f 6-16k %.1f'%tuple(b(*q) for q in((20,60),(60,150),(150,500),(500,2000),(2000,6000),(6000,16000))),'crista %.1f lado %.1f'%(cr,st))
    f_,t,S=spectrogram(m,s,nperseg=4096,noverlap=2048); a[0].pcolormesh(t,f_,10*np.log10(S+1e-12),vmin=-110,vmax=-35,cmap='magma',rasterized=True); a[0].set_yscale('symlog',linthresh=100); a[0].set_ylim(30,18000); a[0].set_title(f)
    e=np.sqrt(np.convolve(m**2,np.ones(4410)/4410,'same'))[::4410]; a[1].plot(np.arange(len(e))/10,20*np.log10(e+1e-6)); a[1].set_ylim(-40,0)
plt.tight_layout(); plt.savefig('/tmp/spec.png',dpi=60)
