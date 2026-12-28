from motores import *
from giro import *
import glob
_c={}
def A(k):
    if k not in _c:_c[k]=le(F+k+'.flac')
    return _c[k]
sf=lambda ks:[('BSB:'+k) if k[0].isdigit() else ('FS:'+k[2:]) for k in ks]
def cor(k,t0,t1,m=True):x=A(k)[int(t0*SR):int(t1*SR)];return canal(x) if m else x
def gol(k,gap=.4,thr=.2,t0=0,t1=None):
    x=A(k);a=int(t0*SR);x=x[a:int(t1*SR) if t1 else None];m=np.abs(x).max(1);w=96;E=m[:len(m)//w*w].reshape(-1,w).max(1);t=E.max()*thr;o=[];i=0
    while i<len(E):
        if E[i]>t:o.append(t0+ataque(x,max(0,i*w/SR-.03),i*w/SR+.03,.12));i+=int(gap*SR/w)
        else:i+=1
    return o
def textura(id,Y,tipo,ks,nome,dur=3.,ov=.12,trat=None,mx=10,tc=.02,**ex):
    y,c=tece(uniforme(Y,mx),dur,tc,seed=len(id),ov=ov);y=trat(y) if trat else y;z,q=laco(y,dur,.12);ex.setdefault('nivel',-20)
    r=grava(id,z,tipo,sf(ks),nome,loop=True,evento=ex.pop('evento',id),**ex);print(id,r['dur'],r['med']['lufs'],r['med']['crista'],r['med']['cen'],r['emenda'])
def curto(id,x,tipo,ks,nome,ev=None,fim=.08,ini=.001,corte=60,**ex):
    x=hp(x,corte) if corte else x;r=grava(id,borda(x,ini,min(fim,len(x)/SR/2)),tipo,sf(ks),nome,evento=ev or id,**ex);return r
def serie(ev,k,tipo,nome,dur,n,gap=.4,thr=.2,t0=0,t1=None,antes=.004,trat=None,fim=.1,de=1,**ex):
    g=gol(k,gap,thr,t0,t1);x=canal(A(k));i=de-1
    for a in g[:n]:
        s=x[max(0,int((a-antes)*SR)):int((a+dur)*SR)]
        if len(s)<.05*SR:continue
        i+=1;curto(f'{ev}-{i}',trat(s) if trat else s,tipo,[k],f'{nome} {i}',ev,fim=fim,ini=.002,**ex)
    if i-de+1<n:print('  ',ev,k,'só',i-de+1,'de',n)
    return i
amp=lambda x:x/np.abs(x).max()
def soma(*P):  # P: (sinal, atraso s, ganho dB). cada camada entra com pico 1
    n=max(int(t*SR)+len(x) for x,t,g in P);y=np.zeros(n)
    for x,t,g in P:i=int(t*SR);y[i:i+len(x)]+=borda(amp(x)*lin(g),.0006,min(.3,len(x)/SR*.4))
    return y
def seca(x,tau,cheio=.02):t=np.arange(len(x))/SR;return x*np.exp(-np.maximum(0,t-cheio)/tau)
def lento(x,f):return S.resample_poly(x,int(round(100/f)),100)   # f<1: mais grave e longo

# ---------- pneu e freio ----------
def pneu():
    c=[cor('2368',.05,1.8),cor('2369',.05,1.75),cor('2370',.05,1.7)]
    textura('pneu-canto',c,'pneu',['2368','2369','2370'],'Canto de pneu no seco',2.6)
    textura('pneu-chiado',[lp(cor('500',a+.12,a+.75),4200,1) for a in gol('500',1.,.3)][:14],'pneu',['500'],'Chiado leve, pneu no limite',2.6,ganho=-6)
    tr=[cor('fs76804',7.62,9.3),cor('fs76806',7.25,8.6),cor('fs76805',2.95,3.6)]
    trat=lambda x:prat(x,220,4)
    textura('pneu-travada',tr,'pneu',['fs76804','fs76806','fs76805'],'Roda travada no seco',2.6,trat=trat)
    ar=[lento(cor('fs271337',.25,1.3),.8),lento(cor('fs76805',2.95,3.6),.72)]
    textura('pneu-arrasto',ar,'pneu',['fs271337','fs76805'],'Arrasto grave, pneu solto',2.4,trat=lambda x:lp(prat(x,300,5),3200,1))
    ag=[bp(cor('2987',7.2,9.2),500,9000,1),bp(cor('2996',6.5,8.5),500,9000,1)]
    if glob.glob(F+'fs795866.flac'):ag=[prat(hp(cor('fs795866',t,t+2),650),2600,9,True) for t in(10,20,34,50,66,80)];ks=['fs795866']
    else:ks=['2987','2996']
    textura('pneu-agua',ag,'pneu',ks,'Pneu na água',3.2,ganho=-4)
    textura('pneu-molhado',[bp(cor('fs76804',7.62,9.3),900,7000,1)*.35+0*1. for _ in(0,)]+[bp(cor('fs76806',7.25,8.6),900,7000,1)*.35],'pneu',['fs76804','fs76806'],'Derrapagem no molhado',2.6,trat=lambda x:prat(lp(x,5200,1),1150,-9),ganho=-4)
    textura('pneu-areia',[cor('fs390798',.1,5.2)],'pneu',['fs390798'],'Pneu em areia e brita',3.2,ganho=-6)
    # paralelepípedo: a roda bate em cada pedra; 11 pedras por segundo a uns 5 m/s
    x=le(F+'fs390798.flac');b=lento(canal(x)[int(.1*SR):int(5*SR)],.6);t=np.arange(len(b))/SR;r=np.random.default_rng(3);g=np.full(len(b),.25);k=.05
    while k<t[-1]:i=int(k*SR);n=int(.05*SR);e=min(n,len(g)-i);g[i:i+e]+=np.exp(-np.arange(e)/SR/.014)*r.uniform(.6,1.3);k+=r.normal(.09,.012)
    textura('pneu-pedra',[prat(b*g,140,8)],'pneu',['fs390798'],'Rodando em paralelepípedo',3.4,mx=4,nota='rolagem gravada em brita, marcada pedra a pedra: montagem')
    ty=tece(uniforme(tr),4,.02,ov=.12)[0][:int(3.4*SR)];ty2=tece(uniforme([bp(q,900,7000,1) for q in tr[:2]]),4,.02,ov=.12)[0][:int(3.4*SR)];t=np.arange(len(ty))/SR
    def abs_(x,hz):n=int(round(3*hz));L=n/hz;f=(t*hz)%1;g=np.where(f<.55,1,.12);g=S.filtfilt(np.ones(190)/190,1,g);return (x*g)[:int((L+.4)*SR)],L
    for id,x,nm in(('pneu-abs-seco',ty,'Freada com ABS no seco'),('pneu-abs-molhado',lp(prat(ty2,1150,-9),5200,1),'Freada com ABS no molhado')):
        y,L=abs_(x,11.);n=int(L*SR);z=y[:n].copy();q=int(.01*SR);u=np.linspace(0,1,q);z[:q]=z[:q]*u+y[n:n+q]*(1-u);grava(id,z,'pneu',sf(['fs76804','fs76806','fs76805'][:3 if 'seco' in id else 2]),nm,loop=True,nivel=-20,evento=id)
    curto('freio-guincho',hp(cor('fs456764',.95,3.55),900),'pneu',['fs456764'],'Guincho de pastilha gasta',fim=.3,ini=.08,ganho=-14)
    x=cor('fs456764',.95,3.5);curto('freio-fim',lento(bp(x[-int(.5*SR):],2500,9000),.45),'pneu',['fs456764'],'Fim da freada, rangido curto',fim=.15,ini=.05,ganho=-18)
    for i,(k,a,b) in enumerate([('2368',.0,2.2),('2369',0,2.2),('2371',4.45,6.4),('fs76804',7.5,9.7),('fs76806',7.15,9.1),('fs71741',6.1,7.5)],1):curto(f'freada-inteira-{i}',cor(k,a,b),'pneu',[k],f'Freada inteira {i}','freada-inteira',fim=.25,ini=.01,ganho=-3)
    textura('pastilha',[bp(cor('1159',.55,2.5),120,2600,1),bp(cor('1159',4.1,5.4),120,2600,1)],'pneu',['1159'],'Pastilha raspando no disco',2.8,ganho=-12)
# ---------- batida ----------
def batida():
    port=[canal(A('2358'))[int(1.82*SR):int(3.4*SR)]]+[canal(A(k))[int((ataque(A(k),.2)-.003)*SR):][:int(1.5*SR)] for k in('2359','2360')]
    suc=[canal(A('fs587443'))[int(a*SR):int((a+1.3)*SR)] for a in gol('fs587443',1.7,.25)][:7]
    car=[cor('fs237375',.37,1.9),cor('fs592388',max(0,ataque(A('fs592388'),lim=.5)-.004),2.5)]
    port=[p[int((ataque(p,lim=.4)-.002)*SR) if ataque(p,lim=.4)>.002 else 0:] for p in port];baque=[seca(lento(lp(p,420,2),.62),.1,.03) for p in port];port=[seca(p,.2,.04) for p in port];fer=[canal(A(k))[int((ataque(A(k))-.002)*SR):][:int(1.6*SR)] for k in('1774','1776','1778','1771')]
    vid=[cor('148',0,1.7),cor('387',max(0,ataque(A('387'))-.003),1.9)]+[canal(A('771'))[int((a-.003)*SR):int((a+1)*SR)] for a in gol('771',1.,.25)][:4]
    lat=[canal(A('1266'))[int((a-.003)*SR):int((a+.7)*SR)] for a in gol('1266',1.,.4)][:4]
    ent=cor('fs703247',0,3.6);r=np.random.default_rng(5);K=['2358','2359','2360'];cal=[cor('fs73198',a,b) for a,b in((.2,1.6),(2.2,3.6),(5.5,8.2))]
    for v in range(3):
        p=port[v];b=baque[v];s=suc[(v*2)%len(suc)];s2=suc[(v*2+1)%len(suc)];c=car[v%2];g=vid[(v*2)%len(vid)];g2=vid[(v*2+1)%len(vid)];f=fer[v]
        N=[('1','Toque de estacionamento',soma((seca(lp(lat[v],2600),.07),0,-3),(seca(b[:int(.4*SR)],.05),0,-2)),['1266',K[v]],.14),
           ('2','Batida leve, 20 km/h',soma((seca(lat[v],.15),0,-4),(seca(lp(p,5200,1),.1),0,-3),(b,0,-1),(seca(lp(s,6000,1),.2),.02,-11)),['1266',K[v],'fs587443'],.3),
           ('3','Batida média, 40 km/h',soma((c,0,0),(b,0,0),(p,.004,-5),(seca(s,.35),.03,-8),(g,.05,-13)),['fs237375','fs592388',K[v],'fs587443'],.5),
           ('4','Batida forte, 60 km/h',soma((c,0,0),(b,0,2),(p,.003,-3),(s,.02,-5),(g,.03,-8),(s2,.16,-10),(f,.42,-16)),['fs237375','fs592388',K[v],'fs587443','148','387','771','1774'],.7),
           ('5','Batida destruidora, 90 km/h',soma((c,0,0),(b,0,4),(lento(p,.8),.002,-1),(s,.012,-3),(g,.02,-5),(s2,.11,-5),(ent,.14,-9),(g2,.3,-9),(f,.7,-13),(cal[v],1.0,-17)),['fs237375','fs592388',K[v],'fs587443','fs703247','148','387','771','1774','fs73198'],.9)]
        for n,nm,x,ks,fim in N:
            x=sat(x,6+int(n)*1.6);curto(f'batida-{n}-{v+1}',x,'batida',ks,f'{nm} {v+1}',f'batida-{n}',fim=fim,corte=34,ganho=[0,-15,-9,-5,-2,0][int(n)],forca=[(int(n)-1)/5,int(n)/5])
    for i in range(3):
        curto(f'bate-poste-{i+1}',sat(soma((port[i],0,0),(fer[i],.004,-6)),6),'batida',[K[i],['1774','1776','1778'][i]],f'Poste ou grade {i+1}','bate-poste',fim=.5,ganho=-4)
        y=canal(A('fs755522'));g=gol('fs755522',.8,.3);a=g[i%len(g)];curto(f'bate-concreto-{i+1}',sat(soma((baque[i],0,-1),(y[int(a*SR):int((a+1.1)*SR)],0,-2),(lp(suc[i],3500),.01,-10)),6),'batida',[K[i],'fs755522','fs587443'],f'Muro de concreto {i+1}','bate-concreto',fim=.4,ganho=-3)
        g=gol('543',.6,.35);a=g[i*2%len(g)];curto(f'bate-plastico-{i+1}',lp(sat(canal(A('543'))[int((a-.003)*SR):int((a+.45)*SR)],5),3600,1),'batida',['543'],f'Para-choque de plástico {i+1}','bate-plastico',fim=.2,ganho=-9,nota='balde gravado, abafado: substituto')
    for i,(x,k) in enumerate([(vid[0],'148'),(vid[1],'387'),(cor('fs669718',8.62,13),'fs669718'),(vid[2],'771'),(vid[4] if len(vid)>4 else vid[3],'771')],1):curto(f'vidro-{i}',x,'batida',[k],f'Vidro estilhaçando {i}','vidro',fim=.3,corte=120,ganho=-5)
    curto('para-brisa',soma((vid[1],0,0),(lp(cor('fs669718',8.62,9.6),2600),0,-2)),'batida',['387','fs669718'],'Para-brisa trincando',fim=.4,ganho=-5)
    textura('metal-arrasta',[cor('1159',.55,2.55),cor('1159',4.05,5.5)]+[cor('fs73198',.4,6.2)],'batida',['1159','fs73198'],'Peça de metal arrastando no asfalto',3.2,trat=lambda x:prat(x,2600,4,True),ganho=-5)
    textura('metal-raspa',[cor('2355',.25,1.5),cor('2357',.2,1.6)],'batida',['2355','2357'],'Lataria raspando em lataria',2.4,ganho=-4)
    for i,(k,a,b) in enumerate([('fs73198',5.5,8.4),('1774',0,2.4),('1776',0,2.2),('235',0,2.),('1778',0,3)],1):curto(f'peca-cai-{i}',cor(k,max(0,(ataque(A(k)) if a==0 else a)-.003),b),'batida',[k],f'Peça caindo no asfalto {i}','peca-cai',fim=.4,corte=90,ganho=-10)
    textura('vapor-radiador',[hp(cor('227',.02,1.1),900,4),hp(cor('228',1.,3.7),900,4)],'batida',['227','228'],'Vapor do radiador',2.6,ov=.09,ganho=-14,nota='vapor de locomotiva gravado, sem o grave')
def eletrico():
    # inversor de bonde elétrico: a nota sobe com o giro, como em carro elétrico
    x=bp(cor('3540',2.9,4.25),1500,7000,2);y=bp(cor('3541',10,20),1800,6000,2)
    for r,f,g in((1500,.5,-6),(3000,1.,0),(6000,1.6,0)):
        for c,k in(('pe',0),('alivio',-7)):
            z=[S.resample_poly(x,100,int(100*f))];h=[S.resample_poly(y,100,int(100*f))];a,_=tece(uniforme(z),2.8,.02,seed=r,ov=.1);b,_=tece(uniforme(h),2.8,.02,seed=r+1,ov=.12);n=min(len(a),len(b));w,q=laco(a[:n]+.5*b[:n],2.6,.1);grava(f'motor-eletrico-{c}-{r}',w,'motor',sf(['3540','3541']),f'Elétrico, {r} rpm, '+('pé embaixo' if c=='pe' else 'aliviando'),loop=True,nivel=-20,motor='eletrico',carga=c,giro=r,evento=f'motor-eletrico-{c}-{r}',ganho=k-12+g,nota='chiado do inversor de um bonde elétrico')
if __name__=='__main__':pneu();batida();eletrico()
