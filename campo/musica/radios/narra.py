# Narrador: respeita ponto, virgula e nome de musica; respira; e abre a entonacao. Voz guia, so para montar.
from kokoro_onnx import Kokoro; import pyworld as pw, numpy as np, re, soundfile as sf
K=Kokoro('/home/claude/guia/k.onnx','/home/claude/guia/voices.bin'); SR0=24000; PI={}
def piper(n):
    if n not in PI:
        from piper import PiperVoice; PI[n]=PiperVoice.load(f'/home/claude/guia/modelos/vits-piper-pt_BR-{n}-medium/vits-piper-pt_BR-{n}-medium/pt_BR-{n}-medium.onnx')
    return PI[n]
def bruto(t,voz,vel):
    if voz[:2] in('pm','pf'): a,r=K.create(t,voice=voz,speed=vel,lang='pt-br')
    else:
        from piper import SynthesisConfig; c=list(piper(voz).synthesize(t,syn_config=SynthesisConfig(length_scale=1/vel,noise_scale=.8,noise_w_scale=.95))); a=np.concatenate([q.audio_float_array for q in c]); r=c[0].sample_rate
    a=np.asarray(a,float); 
    if r!=SR0: a=np.interp(np.arange(int(len(a)*SR0/r))*r/SR0,np.arange(len(a)),a)
    e=np.convolve(np.abs(a),np.ones(240)/240,'same'); i=np.nonzero(e>.0025)[0]; return a[max(0,i[0]-int(.03*SR0)):i[-1]+int(.05*SR0)] if len(i) else a
def abre_tom(a,quanto,sobe=0): # aumenta o sobe e desce da voz sem mudar o timbre
    if quanto==1 and not sobe: return a
    a=np.ascontiguousarray(a); f,t=pw.harvest(a,SR0,f0_floor=60,f0_ceil=420); sp=pw.cheaptrick(a,f,t,SR0); ap=pw.d4c(a,f,t,SR0); v=f>0
    if v.sum()<5: return a
    l=np.log2(f[v]); m=np.median(l); g=f.copy(); g[v]=2**(m+np.clip((l-m)*quanto,-.8,.8)+sobe/12); y=pw.synthesize(g,sp,ap,SR0); return y[:len(a)]*(np.sqrt((a**2).mean())/np.sqrt((y[:len(a)]**2).mean()))
PAUSA={',':.17,';':.30,':':.34,'.':.42,'!':.34,'?':.50}
def narra(texto,voz='pm_santa',vel=1.,exp=1.25,musica=None,punch=True):
    """Le frase por frase. O nome da musica ganha uma parada antes. A ultima frase e a piada: respira antes e anda mais devagar."""
    if musica:
        texto=re.sub(r'(?<=\w) ('+re.escape(musica)+')',r', \1',texto,flags=re.I)
        texto=re.sub(r'('+re.escape(musica)+r') (?=\w)',r'\1, ',texto,flags=re.I)
    fr=[q.strip() for q in re.findall(r'[^.!?]+[.!?]+',texto if texto.strip()[-1] in '.!?' else texto+'.')]; out=[]; r=np.random.default_rng(len(texto)); sil=lambda s:np.zeros(int(s*SR0))
    j=[]
    for q in fr: # frase de uma palavra nao se le sozinha
        if j and len(q)<8 and len(j[-1])<40: j[-1]+=' '+q
        else: j.append(q)
    for i,q in enumerate(j):
        ult=i==len(j)-1 and len(j)>1 and punch; s=vel*r.uniform(.97,1.04)*(1.05 if q[-1]=='!' else 1)*(.94 if ult else 1); x=bruto(q,voz,s); x=estica(x); x=abre_tom(x,exp*(1.12 if q[-1] in '!?' else 1))
        if ult: out.append(sil(.18))
        out.append(x)
        if i<len(j)-1: out.append(sil(PAUSA[q[-1]]*r.uniform(.85,1.2)))
    x=np.concatenate(out); return x/np.abs(x).max()*.9
def estica(x,mini=.05,alvo=.20): # a virgula que a voz engole vira uma parada de verdade
    k=int(.01*SR0); e=np.sqrt(np.convolve(x**2,np.ones(k)/k,'same')); q=e<.03*e.max(); out=[]; i=0; n=len(x); u=0
    while i<n:
        if q[i]:
            j=i
            while j<n and q[j]: j+=1
            d=(j-i)/SR0
            if mini<d<alvo and i>.15*SR0 and j<n-.15*SR0: m=(i+j)//2; out+=[x[u:m],np.zeros(int((alvo-d)*SR0*.8))]; u=m
            i=j
        else: i+=1
    out.append(x[u:]); return np.concatenate(out)
if __name__=='__main__':
    from ouve import *; import os; os.makedirs('t',exist_ok=True)
    t='Essa é Ladeira de Ré. Fecha o vidro, que ninguém no ponto de ônibus pediu.'; m='Ladeira de Ré'
    def var(p):
        a,r=sf.read(p); a=a if a.ndim==1 else a.mean(1); a=np.ascontiguousarray(a.astype(float)); f,_=pw.harvest(a,r); f=f[f>0]; return '%.0f Hz, varia %.1f semitons'%(np.median(f),12*np.std(np.log2(f)))
    for v in('pm_santa','pm_alex','faber','cadu','jeff'):
        a=bruto(t,v,1.08); sf.write(f't/{v}_a.wav',a,SR0); b=narra(t,v,1.,musica=m); sf.write(f't/{v}_b.wav',b,SR0); print(v,'antes',var(f't/{v}_a.wav'),falta(t,ouve(f't/{v}_a.wav')),'| depois',var(f't/{v}_b.wav'),falta(t,ouve(f't/{v}_b.wav')),'%.1fs>%.1fs'%(len(a)/SR0,len(b)/SR0))
