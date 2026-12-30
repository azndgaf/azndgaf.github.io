# Finaliza faixa cantada: grave firme e trabalhado, sem estourar. Nenhuma saturacao no total, limitador com antecipacao.
import sys; from radio import *
from scipy.signal import hilbert, sosfiltfilt, resample_poly
from scipy.ndimage import maximum_filter1d, uniform_filter1d, minimum_filter1d
bp=lambda x,t,f,o=2: sosfiltfilt(butter(o,np.array(f)/(SR/2),t,output='sos'),x,axis=0)
def segue(e,at,re):
    k=64; y=e[:len(e)//k*k].reshape(-1,k).max(1); a=np.exp(-k/SR/at); r=np.exp(-k/SR/re); o=np.empty_like(y); s=0.
    for i,v in enumerate(y): s=(a if v>s else r)*s+(1-(a if v>s else r))*v; o[i]=s
    return np.interp(np.arange(len(e)),np.arange(len(o))*k,o)
def aperta(x,ref,lim,raz,at,re): # compressor limpo
    e=20*np.log10(segue(np.abs(ref),at,re)+1e-6); return 10**(-np.maximum(0,e-lim)*(1-1/raz)/20)
def limita(x,teto=-1.):
    c=10**(teto/20); up=np.abs(resample_poly(x,4,1,axis=0)).max(1); up=up[:len(up)//4*4].reshape(-1,4).max(1)[:len(x)]; up=np.pad(up,(0,len(x)-len(up))); g=np.minimum(1,c/np.maximum(up,1e-9)); n=int(.006*SR); g=minimum_filter1d(g,2*n+1); r=np.exp(-1/(.09*SR)); 
    k=32; h=g[:len(g)//k*k].reshape(-1,k).min(1); o=np.empty_like(h); s=1.; rk=r**k
    for i,v in enumerate(h): s=min(v,1-(1-s)*rk); o[i]=s
    g=np.interp(np.arange(len(x)),np.arange(len(o))*k,o); g=np.minimum(uniform_filter1d(g,n),1); return x*g[:,None],20*np.log10(g.min())
def pesado(p,saida,titulo,sub=.55,grave=2.,alvo=-12.):
    x=nivel(abre(p),-16.); L=bp(x,'low',115); H=x-L; m=L.mean(1)
    g=aperta(m,m,-19,3.,.012,.14); m=m*g                       # nota de grave toda do mesmo tamanho
    a=hilbert(bp(m,'band',[38,110])); en=np.abs(a); f=np.unwrap(np.angle(a)); en=uniform_filter1d(en,int(.02*SR)); fi=uniform_filter1d(np.gradient(f)*SR/2/np.pi,int(.06*SR))
    quer=np.clip((fi-60)/12,0,1)*np.clip((en-.02)/.03,0,1); quer=uniform_filter1d(quer,int(.05*SR))
    s=bp(en*quer*np.cos(f/2),'band',[27,58])                    # oitava de baixo, senoide limpa
    tran=segue(np.abs(bp(x.mean(1),'band',[1500,6000])),.001,.05); 
    har=np.tanh(m/np.abs(m).max()*2.2); har=bp(har-m/np.abs(m).max(),'band',[95,260])*.10*np.abs(m).max() # corpo para caixa pequena
    G=m*10**(grave/20)+s*sub*2+har
    lama=bp(H,'band',[190,380]); gl=aperta(lama,lama.mean(1),-27,2.2,.02,.15); H=H-lama*(1-gl)[:,None]*.9   # tira lama so quando sobra
    y=H+G[:,None]; y=bp(y,'high',27); e=np.sqrt(uniform_filter1d((y**2).mean(1),int(.02*SR))+1e-12); gg=aperta(y,e,-13,1.7,.03,.18); y=y*gg[:,None]
    y=nivel(y,alvo); y,gr=limita(y); y=apaga(y,1.2) if True else y
    sf.write('/tmp/p.wav',y,SR,subtype='PCM_24'); os.system(f'ffmpeg -v error -y -i /tmp/p.wav -b:a 320k -metadata title="{titulo}" -metadata artist="Asen Studios" {saida}'); print(titulo,'reducao maxima do limitador %.1f dB'%gr,'| grave medio %.0f Hz'%np.average(fi[en>.05]) if (en>.05).any() else '')
if __name__=='__main__':
    pesado('cantadas/cep.mp3','cantadas/cep-teste.mp3','CEP (teste)'); pesado('cantadas/receipt.mp3','cantadas/buried-receipt-teste.mp3','Buried Receipt (teste)')
