from oficina import *
FF='FFSL'
P={'X':'Walther PPQ','A':'1911','G':'Carl Gustav M45_Swedish K','C':'AK-47','D':'AR-15','O':'Nova','V':'Smith & Wesson 642'}
def adensa(x,a=.45,gmax=26,seg=.004,corta=.09,tau=.07):
    # compressão para cima: levanta o corpo e a cauda que já estão na gravação, sem mexer no estalo
    from scipy.ndimage import maximum_filter1d,uniform_filter1d
    n=int(seg*SR);e=np.sqrt(uniform_filter1d(x*x,n)+1e-14);e=uniform_filter1d(maximum_filter1d(e,n),n);r=e/e.max()
    g=np.minimum(np.maximum(r,1e-6)**(-a),lin(gmax));t=np.arange(len(x))/SR;return x*g*np.where(t<corta,1,np.exp(-(t-corta)/tau))
cache={}
def T(k,n):
    if (k,n) not in cache:cache[k,n]=le(f'{G}{P[k]}/{k}_{n}.wav')
    return cache[k,n]
def golpes(x,gap=1.2):
    m=np.abs(x).max(1);t=m.max()*.25;o=[];i=0;w=96;E=m[:len(m)//w*w].reshape(-1,w).max(1)
    while i<len(E):
        if E[i]>t:o.append(ataque(x,max(0,i*w/SR-.02),i*w/SR+.02,.2));i+=int(gap*SR/w)
        else:i+=1
    return o
def tiro(arma,nome,perto,atras,longe,drive,corpo,dur,cal):
    # perto: microfone ao lado do cano (estalo). atras: onde fica o ouvido de quem atira (corpo e ação da arma)
    k=0
    for (n1,n2) in zip(perto,atras):
        a,b=T(*n1),T(*n2);ga,gb=golpes(a),golpes(b)
        for ta,tb in zip(ga,gb):
            k+=1
            if k>5:break
            p=canal(pega(a,ta,dur));q=canal(pega(b,tb,dur));p=p/np.abs(p).max();q=q/np.abs(q).max();n=min(len(p),len(q));p,q=p[:n],q[:n]
            if (p[:200]*q[:200]).sum()<0:q=-q
            x=p*.75+q;x=hp(x,32);x=prat(x,130,corpo);x=adensa(x,.62,34);x=sat(x,drive-1);x=prat(x,7000,1.5,True)
            x=x[:int(min(dur,.62)*SR)];grava(f'{arma}-tiro-{k}',borda(x,.0004,.2),'arma',[f'{FF}:{n1[0]}_{n1[1]}',f'{FF}:{n2[0]}_{n2[1]}'],f'{nome}, tiro perto {k}',evento=f'{arma}-tiro',calibre=cal)
    k=0
    for n1 in longe:
        a=T(*n1)
        for ta in golpes(a):
            k+=1
            if k>3:break
            x=canal(pega(a,ta,1.8,.004));x=hp(x,30);x=sat(adensa(prat(x,140,corpo+1),.5,28,.004,.3,.35),drive-2);x=lp(x,5200,1)
            grava(f'{arma}-longe-{k}',borda(x,.001,.8),'arma',[f'{FF}:{n1[0]}_{n1[1]}'],f'{nome}, tiro de longe {k}',evento=f'{arma}-longe',calibre=cal,ganho=-3)
tiro('pistola','Pistola 9 mm',[('X',39),('X',41)],[('X',38),('X',40)],[('X',31),('X',33)],14,3,.9,'9 mm')
tiro('submetralhadora','Submetralhadora 9 mm',[('G',25),('G',31)],[('G',26),('G',32)],[('G',13),('G',19)],14,2,.7,'9 mm')
tiro('fuzil','Fuzil 5,56',[('D',31),('D',32)],[('D',27),('D',29)],[('D',25),('D',26)],16,4,1.1,'5,56')
tiro('fuzil762','Fuzil 7,62',[('C',25),('C',28)],[('C',39),('C',42)],[('C',17),('C',24)],16,5,1.1,'7,62')
tiro('calibre12','Calibre 12',[('O',19),('O',21)],[('O',18),('O',20)],[('O',15),('O',17)],17,6,1.2,'12')
tiro('revolver','Revólver .38',[('V',25),('V',27)],[('V',24),('V',26)],[('V',21),('V',23)],14,3,.9,'.38')
# estalo supersônico: no microfone à frente do atirador, a bala chega uns 14 ms antes do estampido
k=0
for c,ns in(('D',(25,26)),('C',(17,24))):
    for n in ns:
        x=T(c,n)
        for t in golpes(x):
            m=np.abs(canal(x));a=int((t-.02)*SR);j=m[a:a+int(.05*SR)];lim=j.max()
            i0=int(np.argmax(j>.12*lim));bo=i0+int(.006*SR)+int(np.argmax(j[i0+int(.006*SR):]>.45*lim));d=(bo-i0)/SR
            if d<.008:continue
            y=canal(x)[a+i0-48:a+bo-48]
            f_,P_=S.welch(y,SR,nperseg=min(512,len(y)))
            if (f_*P_).sum()/P_.sum()<2500 or k>=3:continue
            k+=1;y=y*1.0;y=hp(y,500);y=np.concatenate([y,np.zeros(int(.02*SR))])
            grava(f'bala-passa-{k}',borda(sat(y,5),.0003,.004),'arma',[f'{FF}:{c}_{n}'],f'Bala passando, estalo {k}',evento='bala-passa',ganho=-4,nota=f'a bala chegou {d*1000:.0f} ms antes do estampido')
def pecas(arma,nome,lst):
    for (ev,rot,c,n,t0,dur) in lst:
        x=T(c,n);t=ataque(x,*(t0 if t0 else (0,None)),lim=.06);y=hp(canal(pega(x,t,dur,.012)),90)
        grava(f'{arma}-{ev}',borda(sat(y,4),.004,.12),'arma',[f'{FF}:{c}_{n}'],f'{nome}, {rot}',evento=f'{arma}-{ev}',ganho=-16)
pecas('pistola','Pistola',[('pente-sai','tira o carregador','X',3,None,.6),('pente-entra','põe o carregador','X',2,None,.4),('ferrolho','puxa e solta o ferrolho','X',21,(0,2),1.0),('seco','sem munição','X',18,None,.35)])
pecas('submetralhadora','Submetralhadora',[('pente-sai','tira o carregador','G',9,(0,1),.55),('pente-entra','põe o carregador','G',8,(0,1.3),.6),('ferrolho','arma o ferrolho','G',2,(0,3),.9),('seco','sem munição','G',3,(0,1.8),.4)])
pecas('fuzil','Fuzil 5,56',[('pente-sai','tira o carregador','D',3,(3.2,5),.7),('pente-entra','põe o carregador','D',2,(6,10),.9),('ferrolho','solta o ferrolho','D',13,(0,1),.5),('seco','sem munição','D',16,None,.4)])
pecas('fuzil762','Fuzil 7,62',[('pente-sai','tira o carregador','C',11,None,.6),('pente-entra','põe o carregador','C',10,None,.5),('ferrolho','puxa e solta o ferrolho','C',2,(0,1.1),.8),('seco','sem munição','C',7,None,.4)])
pecas('calibre12','Calibre 12',[('bombeia','bombeia','O',6,None,.9),('cartucho','põe um cartucho','O',3,(1,4),.9),('seco','sem munição','O',8,None,.4)])
pecas('revolver','Revólver',[('abre','abre o tambor','V',11,None,.6),('cartucho','põe um cartucho','V',18,(5,6.5),.6),('gira','gira o tambor','V',19,(0,1.5),.9),('fecha','fecha o tambor','V',12,(0,2),.6),('seco','sem munição','V',8,None,.4)])
