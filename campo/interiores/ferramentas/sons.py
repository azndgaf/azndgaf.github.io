#!/usr/bin/env python3
"""Sons de dentro de casa, feitos das gravações CC0 que o Som já trouxe (campo/som). Só campainha e bipe são gerados, porque na vida também são. Uso: python3 sons.py -> ../som/*.mp3 e lista.json"""
import os, subprocess, json, numpy as np
from scipy.signal import butter, sosfilt, resample_poly
A=os.path.dirname(os.path.abspath(__file__)); G=A+'/../../som/'; S=A+'/../som/'; R=44100
def le(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',G+f,'-ac','1','-ar',str(R),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
def tr(x,a,b,e=.004,s=.03): y=x[int(a*R):int(b*R)].copy(); n=min(len(y)//2,int(e*R)); m=min(len(y)//2,int(s*R)); y[:n]*=np.linspace(0,1,n); y[-m:]*=np.linspace(1,0,m)**1.5; return y
def fil(x,lo=None,hi=None,o=2):
    if lo: x=sosfilt(butter(o,lo,'hp',fs=R,output='sos'),x)
    if hi: x=sosfilt(butter(o,hi,'lp',fs=R,output='sos'),x)
    return x
def tom(x,k): return resample_poly(x,100,int(100*k))     # k > 1: mais agudo e mais curto
def norm(x,p=1): return x/np.abs(x).max()*p
def soma(*c):
    n=max(int(t*R)+len(x) for t,x in c); y=np.zeros(n)
    for t,x in c: i=int(t*R); y[i:i+len(x)]+=x
    return y
def sala(x,t=.28,mix=.16,seed=3):   # um pouco de quarto fechado: cauda de ruído que cai
    r=np.random.default_rng(seed); n=int(t*1.6*R); h=r.standard_normal(n)*np.exp(-6.9*np.arange(n)/(t*R)); h=fil(h,180,3800); h/=np.sqrt((h**2).sum()); y=np.convolve(x,h)[:len(x)+n]; o=np.zeros(len(y)); o[:len(x)]+=x; return o+mix*y*np.sqrt((x**2).mean()/((y**2).mean()+1e-12))*1.6
def env(x,p): t=np.linspace(0,1,len(x)); return x*np.interp(t,[a for a,_ in p],[b for _,b in p])
O={}
def sai(nome,x,pico=-3,laco=None,**k):
    x=norm(x,10**(pico/20)); p=S+nome+'.mp3'; subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(R),'-ac','1','-i','-','-b:a','96k',p],input=x.astype(np.float32).tobytes(),check=True); O[nome]={'dur':round(len(x)/R,2),**({'laco':laco} if laco else {}),**k}
bate=le('arquivos/carro/porta-fecha-dentro-1.flac'); bate3=le('arquivos/carro/porta-fecha-dentro-3.flac'); poe=le('arquivos/carro/cinto-poe.flac'); tira=le('arquivos/carro/cinto-tira.flac'); solta=le('arquivos/carro/freio-mao-solta.flac'); cam=le('arquivos/carro/cambio-1.flac'); range_=le('fonte/1159.flac'); aco=le('arquivos/veiculo/porta-aco-desce-1.mp3'); eletr=le('arquivos/motor/motor-eletrico-pe-1500.mp3'); metro=le('arquivos/veiculo/metro-dentro.mp3'); papel=le('arquivos/ambiente/papel-vento-1.mp3'); moeda=[le(f'arquivos/capsula/capsula-concreto-{i}.flac') for i in (1,2,3,4)]; trava=le('arquivos/carro/trava-central-1.flac')
trinco=norm(fil(tom(tr(poe,.44,.62),.72),250,5200)); trinco2=norm(fil(tom(tr(tira,.02,.20),.70),250,4800))
# porta de madeira: trinco, folha que se move, dobradiça baixinha; e a batida seca na volta
rg=norm(fil(tom(tr(range_,5.45,6.2,.08,.25),.62),300,2600)); ar=np.random.default_rng(5).standard_normal(int(.8*R)); ar=norm(fil(ar,120,520)); ar=env(ar,[(0,0),(.3,1),(1,0)])
sai('porta-abre',sala(soma((0,trinco2*.8),(.10,ar*.07),(.14,rg*.11))),-5); sai('porta-fecha',sala(soma((0,ar[:int(.3*R)]*.05),(.24,norm(fil(tom(tr(bate,0,.5),1.12),70,1500))),(.255,trinco*.42)),.34,.22),-2)
sai('porta-tranca',sala(soma((0,trinco2*.8),(.17,trinco*.7),(.33,trinco2*.5)),.2,.12),-6)
# porta de vidro e ferro da portaria: puxador, mola e encosto pesado
fr=norm(tr(range_,.5,1.6,.15,.5)); sai('vidro-abre',sala(soma((0,norm(fil(tr(cam,0,.4),200,3000))*.6),(.05,fil(ar,200,900)*.10)),.6,.3),-6); sai('vidro-fecha',sala(soma((0,norm(fil(tr(bate3,0,.8),60,2200))),(.02,norm(fil(tr(cam,0,.4),900,5000))*.25)),.8,.32),-3)
sai('gaveta',sala(soma((0,env(norm(fil(tr(aco,1.7,2.05),300,2200)),[(0,.2),(.5,1),(1,.3)])*.28),(.30,norm(fil(tom(tr(bate3,0,.25),1.7),120,2400))*.8)),.2,.12),-7)
# elevador: folha correndo no trilho, encontro das duas, motor longe, parada e sino
tr1=norm(fil(tom(tr(aco,1.6,3.6),1.25),220,2600)); tr1=env(tr1,[(0,0),(.12,1),(.8,.8),(1,0)]); baque=norm(fil(tom(tr(bate,0,.4),1.35),90,1800))
sai('elevador-porta',sala(soma((0,norm(fil(solta[int(.45*R):int(.7*R)],300,4000))*.35),(.05,tr1*.55),(1.28,baque*.8),(1.30,trinco*.2)),.35,.2),-5)
m=norm(fil(tom(tr(eletr,1,7,.2,.2),.50),35,420)); z=norm(fil(tr(metro,4,16,.2,.2),40,260)); n=min(len(m),len(z)); mo=m[:n]*.8+z[:n]*.55; t=np.arange(n)/R; mo+=.10*np.sin(2*np.pi*100*t)+.05*np.sin(2*np.pi*200*t+.4); f=int(1.0*R); L=n-f; y=mo[:L].copy(); y[:f]=mo[:f]*np.sqrt(np.linspace(0,1,f))+mo[L:L+f]*np.sqrt(np.linspace(1,0,f)); y=np.concatenate([y[-int(.1*R):],y,y[:int(.1*R)]]); sai('elevador-anda',y,-8,laco=[.1,round(.1+L/R,4)])
sai('elevador-arranca',sala(soma((0,norm(fil(cam,150,2500))*.9),(.12,norm(fil(tom(tr(bate3,0,.5),.8),40,500))*.7)),.4,.2),-6); sai('elevador-para',sala(soma((0,norm(fil(tom(tr(bate3,0,.5),.75),40,600))),(.22,norm(fil(cam,200,3000))*.5)),.4,.2),-6)
def sino(f,d): t=np.arange(int(d*R))/R; return sum(a*np.sin(2*np.pi*f*k*t)*np.exp(-t/(d*q)) for k,a,q in [(1,1,.24),(2.756,.42,.11),(5.404,.18,.05),(.5,.12,.3)])*np.minimum(1,t/.002)*np.minimum(1,(d-t)/(d*.4))
sai('elevador-chega',sala(sino(784,2.2),.5,.14),-8); sai('botao',sala(soma((0,norm(fil(tom(tr(tira,.02,.14),1.25),500,6000)))),.15,.1),-12)
# caixa: bipe, papel, moeda, maquininha
bip=lambda f,d: np.sign(np.sin(2*np.pi*f*np.arange(int(d*R))/R))*np.interp(np.arange(int(d*R)),[0,60,int(d*R)-90,int(d*R)],[0,1,1,0]); sai('caixa-bipe',fil(bip(2050,.075),500,5000),-14); sai('maquininha',fil(soma((0,bip(1650,.09)),(.15,bip(2200,.13))),400,4500),-14); sai('maquininha-erro',fil(soma((0,bip(520,.16)),(.24,bip(520,.22))),300,3000),-14)
sai('papel',fil(tr(papel,.15,.75,.02,.15),400,9000),-9); sai('moeda',soma(*[(i*.09,norm(fil(tom(tr(q,.1,.6),.86),1500,9000))*(1-.18*i)) for i,q in enumerate(moeda)]),-9); sai('gaveta-caixa',sala(soma((0,trinco*.7),(.04,norm(tr(moeda[0],.12,.5))*.35),(.05,env(norm(fil(tr(aco,1.7,1.95),300,2600)),[(0,1),(1,.2)])*.35)),.2,.1),-7)
# produto que cai: lata (Tin can), caixa, plástico cheio e coisa mole. Curtos e secos, porque o chão é piso frio
lt=le('arquivos/impacto/impacto-lataria-2.flac'); bp=le('arquivos/batida/bate-plastico-2.flac'); bc=le('arquivos/impacto/impacto-corpo-1.flac')
def ataque(x,d,antes=.004): e=np.abs(x); k=int(np.argmax(e>e.max()*.35)); return tr(x,max(0,k/R-antes),k/R+d,.001,d*.6)
sai('cai-lata',sala(norm(fil(ataque(lt,.32),220,9000)),.22,.12),-5); sai('cai-plastico',sala(norm(fil(tom(ataque(bp,.22),1.35),110,5200)),.18,.10),-5); sai('cai-caixa',sala(soma((0,norm(fil(tom(ataque(bate3,.16),1.9),140,3800))),(.004,norm(fil(tr(papel,.2,.34,.004,.08),900,7000))*.16)),.16,.10),-6); sai('cai-mole',norm(fil(ataque(bc,.18),70,1500)),-8)
json.dump(O,open(S+'lista.json','w'),separators=(',',':')); print(len(O),'sons',sum(os.path.getsize(S+k+'.mp3') for k in O)//1024,'KB')
