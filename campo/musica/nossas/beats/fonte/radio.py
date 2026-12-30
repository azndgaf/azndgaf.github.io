# Monta uma hora de radio: faixas, locutor em cima da introducao, ouvinte no telefone, comercial com trilha propria e vinheta.
import warnings; warnings.filterwarnings('ignore')
from boombap2 import *
import pyloudnorm as pl, subprocess, json
V='/home/claude/campo-repo/campo/vozes/radio/subsolo/'; SOM='/home/claude/campo-repo/campo/som/arquivos/'
def abre(p):
    r=subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout; return np.frombuffer(r,np.float32).reshape(-1,2).astype(float)
def lufs(x): 
    if len(x)<SR: x=np.vstack([x]*int(np.ceil(SR*1.2/len(x))))
    return pl.Meter(SR).integrated_loudness(x)
def nivel(x,a): return x*10**((a-lufs(x))/20)
def voz(k,alvo=-15.5,tipo='mic'):
    p=[q for q in sorted(glob.glob(V+f'*_{k}.*'))]; p=([q for q in p if q.endswith('.mp3')] or p)[0]; x=abre(p); m=np.abs(x).max(1)>.012; i=np.nonzero(m)[0]; x=x[max(0,i[0]-int(.03*SR)):i[-1]+int(.12*SR)]; x=np.repeat(x.mean(1)[:,None],2,1)
    if tipo=='mic': x=fx(x,HighpassFilter(75),LowShelfFilter(170,3.5),PeakFilter(420,-2,.9),PeakFilter(4200,2.5,.8),Compressor(-24,3.5,4,90),LowpassFilter(13000)); x=sat(x/np.abs(x).max()*.8,1.3); x=x+reverb(x,.18,.5,.5,seed=8)*.03
    if tipo=='fone': x=fx(x,HighpassFilter(380,),HighpassFilter(300),LowpassFilter(3100),LowpassFilter(3300),PeakFilter(1500,5,.8),Compressor(-26,5,3,80)); x=sat(x/np.abs(x).max(),3.); n=R.normal(0,1,x.shape[0]); x=x+np.repeat(filt(filt(n,'high',500),'low',2800)[:,None],2,1)*.006
    if tipo=='anuncio': x=fx(x,HighpassFilter(110),PeakFilter(3000,3,.8),HighShelfFilter(8000,3),Compressor(-26,5,2,60)); x=sat(x/np.abs(x).max()*.9,1.6)
    if tipo=='vinheta': x=fx(x,HighpassFilter(90),LowShelfFilter(180,3),HighShelfFilter(7000,3),Compressor(-24,3,4,90)); x=np.vstack([x,np.zeros((int(2.6*SR),2))]); x=reverb(eco(x,.42,.5,.5,4200),2.2,.28)
    x=nivel(x,alvo); return fim(x,20)
class Fita_:
    def __init__(s): s.mus=np.zeros((SR*1200,2)); s.fal=np.zeros((SR*1200,2)); s.duck=np.zeros(SR*1200); s.log=[]
    def m(s,x,t): i=int(t*SR); s.mus[i:i+len(x)]+=x
    def f(s,x,t,duck=.62,nome=''): 
        i=int(t*SR); s.fal[i:i+len(x)]+=x; s.duck[max(0,i-int(.25*SR)):i+len(x)]=np.maximum(s.duck[max(0,i-int(.25*SR)):i+len(x)],duck); s.log.append((round(t,1),nome)); return t+len(x)/SR
    def fecha(s,fimt):
        n=int(fimt*SR); a=np.exp(-1/(.09*SR)); 
        from scipy.ndimage import uniform_filter1d
        g=1-uniform_filter1d(uniform_filter1d(s.duck[:n],int(.45*SR)),int(.3*SR)); return s.mus[:n]*g[:,None]+s.fal[:n]
def faixa(p,bpm,intro,alonga=0,alvo=-14.5):
    """alonga: repete a introducao (compassos so de disco) para o locutor caber antes da bateria"""
    x,_=sf.read(p); x=nivel(x,alvo); k=int(intro*4*60/bpm*SR); c=int(.02*SR); 
    for _ in range(alonga):
        h=x[:k+c].copy(); h[-c:]*=np.linspace(1,0,c)[:,None]; y=np.zeros((k+len(x),2)); y[:k+c]=h; z=x.copy(); z[:c]*=np.linspace(0,1,c)[:,None]; y[k:]+=z; x=y
    return x,(alonga+1)*k/SR
def apaga(x,s): k=int(s*SR); x=x.copy(); x[-k:]*=(np.linspace(1,0,k)**1.5)[:,None]; return x
def trilha(seg): # do comercial: feliz, curta, propria
    B=int(np.ceil(seg/(4*60/118)))+2; M=Mesa(118,B,.12); 
    for c in range(B-1):
        r,a=(('C2',('E4','G4','C5')),('A1',('E4','A4','C5')),('F1',('F4','A4','C5')),('G1',('F4','G4','B4')))[c%4]
        for q in(0,2): M.poe('m',BAIXO(N(r),.4,1.),c*4+q,.6)
        for q in(1,1.5,3,3.5): 
            for n in a: M.poe('m',PIANO(N(n),.18,.9),c*4+q,.22)
        for q,n in((0,a[2]),(.5,a[1]),(1,a[2]),(2,a[0]),(2.5,a[1]),(3,a[2])): M.poe('m',CLS(N(n)+12 if N(n)<72 else N(n),.16,.9),c*4+q,.28,.2)
    return nivel(M.c['m'][:int(seg*SR)+SR],-23.5)
def baque(): t=T(2.4); return est(fim(np.sin(2*np.pi*np.cumsum(34+70*np.exp(-t*6))/SR)*np.exp(-t*1.9)*.5,80))
def monta():
    F=Fita_(); s=lambda k,*a,**b:voz(k,*a,**b); C='boom/'; D2='boom2/'
    t=0.6; F.m(fim(vinil(SR*9,.05),2000),0); F.m(baque(),t); e=F.f(s('vinheta',-15.5,'vinheta'),t,0,'vinheta')
    def entra(t,p,bpm,intro,falas,respiro=.5,gap=.6,pre=1.6,alvo=-14.5,fx_=None):
        """toca a faixa e encaixa as falas na introducao: a ultima termina logo antes da bateria"""
        d=sum(len(v)/SR for v,_ in falas)+gap*(len(falas)-1); al=0
        while (al+1)*intro*4*60/bpm<d+pre+respiro and al<5: al+=1
        x,post=faixa(p,bpm,intro,al,alvo); F.m(x,t); q=t+post-respiro-d
        for v,n in falas: q=F.f(v,q,.70,n)+gap
        return t+len(x)/SR
    t=entra(e-1.9,C+'portao.wav',90,4,[(s('abre'),'abre')])
    t=entra(t-1.2,C+'bebado.wav',96,2,[(s('bebado'),'bebado')])
    # telefone
    t=F.f(s('linha'),t-.8,.5,'linha')+.25; est_=nivel(filt(R.normal(0,1,(int(.09*SR),2)),'band',[400,3000]),-26); F.m(est_,t); t=F.f(s('ouvinte',-16.5,'fone'),t+.15,0,'ouvinte'); t=F.f(s('alo'),t+1.5,0,'alo'); t=F.f(s('ouvinte2',-17,'fone'),t+.9,0,'ouvinte2')
    t=entra(t+.5,C+'sardinha.wav',86,4,[(s('alo2'),'alo2')])
    a=s('anuncio',-15,'anuncio'); L=len(a)/SR; tr=trilha(L+1.6); F.m(fim(tr,900),t-.6); t=F.f(a,t+.5,.0,'anuncio'); t=F.f(s('anuncio2'),t+1.2,.3,'anuncio2')
    ch=abre(SOM+'chuva/chuva-bueiro.mp3'); ch=ch[SR*4:SR*30] if len(ch)>SR*30 else ch; ch=nivel(ch,-27); k=int(1.5*SR); ch=ch[:int(20*SR)]; ch[:k]*=np.linspace(0,1,k)[:,None]; ch=apaga(ch,7); F.m(ch,t+.3)
    v=s('chuva'); t=entra(t+3.0,C+'cimento.wav',88,4,[(v,'chuva')])
    t=F.f(s('vinheta2',-16,'vinheta'),t-1.0,0,'vinheta2')-2.0
    t=entra(t,D2+'feira.wav',97,2,[(s('estreia'),'estreia')])
    t=F.f(s('recado'),t-.8,.4,'recado')+.2
    t=entra(t+.1,C+'marquise.wav',95,4,[(s('fim'),'fim')])
    x=F.fecha(t+.3); x=apaga(x,3.5); x=fx(x,HighpassFilter(28),Compressor(-13,1.6,12,180)); x=nivel(x,-14); x=np.where(np.abs(x)<.6,x,np.sign(x)*(.6+.28*np.tanh((np.abs(x)-.6)/.28))); return x,F.log
if __name__=='__main__':
    os.makedirs('radio',exist_ok=True); x,l=monta(); sf.write('radio/subsolo.wav',x,SR,subtype='PCM_16'); print(len(x)/SR/60,'min LUFS %.1f'%lufs(x)); print(l)
    os.system('ffmpeg -v error -y -i radio/subsolo.wav -b:a 160k -metadata title="Rádio Subsolo, com Quase Nada" -metadata artist="Asen Studios" radio/subsolo.mp3'); json.dump(l,open('radio/log.json','w'))
