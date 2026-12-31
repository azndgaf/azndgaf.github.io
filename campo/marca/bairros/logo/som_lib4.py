# Liberdade, versao com gongo GRAVADO (VCSL, CC0). melodia igual a do som_lib3 (aprovada 31/12), so muda gongo e bicho
import numpy as np,subprocess
src=open('som_lib3.py').read().split("for k,(n,a,b,s)")[0]; exec(src)
from scipy.signal import butter,sosfilt
def gongo(n,seg=5.0,desce=1.0):
    z=ataque(le(n),.06); z=no(z[:int(seg*R)])
    return no(tom(z,desce,1)) if desce!=1 else z      # desce>1 = mais grave e mais longo
def bicho(z,sai=.7,entra=.04):
    z=no(z.copy()); a,b=int(entra*R),int(sai*R); z[:a]*=np.linspace(0,1,a)[:,None]; z[-b:]*=(np.linspace(1,0,b)**1.6)[:,None]; return z
def toca(G,B,saida,vg=.95,vb=.95,quando=.75,seg=6.4):
    N=int(seg*R); M=np.zeros((N,2)); g=np.random.default_rng(2)
    def poe(z,t,v,pan=0): i=max(0,int(t*R)); z=z[:N-i]; M[i:i+len(z)]+=z*v*np.array([np.cos((pan+1)*np.pi/4),np.sin((pan+1)*np.pi/4)])*1.3
    t=.04
    for k,(n,d) in enumerate(((81,1),(81,1),(81,1),(81,1),(79,2),(79,2),(76,2),(76,2),(79,4))):
        v=(.80 if k<4 else 1)*g.uniform(.94,1.04); j=g.uniform(-.005,.005); poe(tom(XI,888,hz(n)),t+j,.62*v,-.12); poe(tom(XI,888,hz(n-5)),t+j+.004,.46*v,.14); poe(tom(KO,130.8,hz(n-24)),t+j,.50*v,-.3); poe(tom(KO,130.8,hz(n-29)),t+j+.007,.42*v,.3); u=t; t+=d*D
    if B is not None:                                   # o gongo abaixa um pouco quando o bicho abre a boca
        G=G.copy(); q=np.arange(len(G))/R; G*=(1-.45*np.clip((q-quando+.1)/.25,0,1))[:,None]
    poe(G,u,vg)
    if B is not None: poe(B,u+quando,vb)
    X=np.tanh(M*.85); X*=.70/np.abs(X).max(); f=int(1.3*R); X[-f:]*=(np.linspace(1,0,f)**1.6)[:,None]
    wavfile.write('t.wav',R,(X*32767).astype('i2')); subprocess.run(f'ffmpeg -y -loglevel error -i t.wav -b:a 224k {saida}.mp3',shell=True); m=X.mean(1)
    print(saida,'gongo em',round(u,2),[int(20*np.log10(np.sqrt((m[int(q*R):int((q+.2)*R)]**2).mean())+1e-6)) for q in np.arange(0,seg-.3,.3)]); return X,u
def corta(n,a,b,lo=45,hi=9000): z=le(n)[int(a*R):int(b*R)]; return sosfilt(butter(4,[lo,hi],'band',fs=R,output='sos'),z,axis=0)
def sala(z,dur=1.3,molha=.20):                          # um pouco de rua em volta, para o bicho nao ficar colado por cima
    from scipy.signal import fftconvolve
    g=np.random.default_rng(5); n=int(dur*R); ir=g.standard_normal((n,2))*np.exp(-np.arange(n)/R/(dur/6.9))[:,None]; ir=sosfilt(butter(2,[150,3500],'band',fs=R,output='sos'),ir,axis=0)
    s=np.stack([fftconvolve(z[:,c],ir[:,c]) for c in(0,1)],1); s*=molha*np.sqrt((z**2).mean())/np.sqrt((s[:len(z)]**2).mean())*1.6; o=np.zeros_like(s); o[:len(z)]=z; return no(o+s)
def gongao(): a,b=ataque(le('gong_fff'),.06),ataque(le('gong_f'),.06); n=int(5*R); return no(no(a[:n])+.75*no(b[:n]))   # mesmo gongo, forte + corpo grave
if __name__=='__main__':
    z=tom(corta('b149190',5.22,6.75),1.22,1); q=np.arange(len(z))/R; z=z*np.interp(q,[0,.88,.95,9],[2.6,2.6,1,1])[:,None]   # sobe o rosnado antes da explosao
    tigre=sala(bicho(z,.35,.10))
    leao=sala(bicho(tom(corta('b458903',37.15,39.25,45,3800),1.10,1),.6,.08))
    print('tigre',round(len(tigre)/R,2),'explode em',round(np.abs(tigre).max(1).argmax()/R,2),'leao',round(len(leao)/R,2))
    toca(gongao(),tigre,'liberdade-gongo1-tigre',quando=.55,vb=1.0)
    toca(gongo('hit_full2_loudest_ST',5,1.12),leao,'liberdade-gongo2-leao',quando=.70,vb=1.0)
