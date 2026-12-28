# Compara uma cena com a rua gravada: curva de frequência, variação de nível e eventos por minuto
from oficina import *
def vida(x):
    m=x.mean(1) if x.ndim>1 else x;w=lp(hp(m,150,2),10000,1);n=int(.125*SR);e=10*np.log10((w[:len(w)//n*n].reshape(-1,n)**2).mean(1)+1e-12);sl=np.convolve(e,np.ones(8)/8,'valid')
    from scipy.ndimage import percentile_filter
    # evento: sobe 4 dB acima do fundo (percentil 30 em volta de 12 s) por pelo menos 0,25 s
    f=percentile_filter(sl,30,size=97);on=sl>f+4;ini=np.where(on&~np.r_[False,on[:-1]])[0];ev=[i for k,i in enumerate(ini) if k==0 or i-ini[k-1]>8]
    return dict(L10_L90=round(float(np.percentile(sl,90)-np.percentile(sl,10)),1),desvio=round(float(sl.std()),1),ev_min=round(len(ev)/(len(m)/SR/60),1))
def curva(x):
    m=x.mean(1) if x.ndim>1 else x;f,p=S.welch(m,SR,nperseg=8192);c=[63,125,250,500,1000,2000,4000,8000];v=np.array([10*np.log10(p[(f>=q/1.41)&(f<q*1.41)].sum()+1e-14) for q in c]);return np.round(v-v[4]).astype(int).tolist()
def abre(p):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','2','-ar','48000','-'],capture_output=True).stdout,np.float32).reshape(-1,2).astype(float)
if __name__=='__main__':
    for p in sys.argv[1:]:x=abre(p);print(p.split('/')[-1],round(len(x)/SR),'s',vida(x),curva(x))
