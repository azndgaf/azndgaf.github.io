from radio2 import *
C='boom/'
def monta():
    F=Fita_(); P=lambda a,b,ti='trailer',al=-14.5:trata(corte('padrao',a,b),ti,al); H=lambda a,b,q='host':trata(corte(q,a,b),'mic',-15.)
    marcas=[]
    def mk(n,t): marcas.append((round(t,1),n))
    def vinheta(t,v,nome,riser=.9,forte=.55,duck=0): F.m(varre(riser,250,9000,.45),t-riser); F.m(bomba(forte),t); return F.f(v,t+.03,duck,nome)
    def entra(t,p,bpm,intro,falas,corpo,respiro=.35,gap=.35,pre=1.2):
        d=sum(len(v)/SR for v,_ in falas)+gap*(len(falas)-1); al=0
        while (al+1)*intro*4*60/bpm<d+pre+respiro and al<6: al+=1
        x,post=faixa(C+p+'.wav',bpm,intro,al,-14.); x=x[:int((post+corpo)*SR)]; x=apaga(x,7.5); k=int(.9*SR); x[:k]*=(np.linspace(0,1,k)**1.2)[:,None]
        mk(p,t); F.m(x,t); q=t+post-respiro-d
        for v,n in falas: q=F.f(v,q,.66,n)+gap
        return t+len(x)/SR
    def sai(fim_mus,v,nome): return F.f(v,fim_mus-6.2,.35,nome) # fala por cima da cauda, enquanto a musica apaga
    # 1. alguem gira o dial
    F.m(clique(),.1); F.m(sinta(6.2)*np.minimum(1,np.arange(int(6.2*SR))/SR*3)[:,None],.2); F.m(estacao('saida/marginal.wav',30,1.5),.9); F.m(estacao('saida/some.wav',40,1.6),2.5); F.m(estacao('boom/portao.wav',30,1.9),4.4); F.m(clique(.25),6.2)
    t=6.45; e=vinheta(t+.9,trata(corte('id',0),'trailer',-14.5),'id'); s=P(0,1.35,'trailer',-13.5); e=e-1.3; F.m(risca(s),e); e=F.f(s,e+.98,0,'SUBSOLO'); F.m(bomba(.5),e-len(s)/SR); F.m(logo(),e-1.5)
    # 2. bloco 1
    m=entra(e-.4,'portao',90,4,[(H(0,12.15),'abre')],78); f=sai(m,H(0,4.3,'host2'),'saida portao')
    v=P(2.05,3.9); f=max(f,m-1.2); e=vinheta(f+1.0,v,'a gente nao para')-1.25; F.m(varre(.5,6000,200,.4,False),e); e=F.f(P(4.35,5.9,'mic',-15.5),e+.75,0,'exceto')
    # 3. comerciais
    a=trata(abre(V+'07_anuncio.mp3'),'anuncio',-15.); L=len(a)/SR; mk('cafe',e+.5); F.m(fim(trilha(L+1.4),900),e+.5); e=F.f(a,e+1.2,0,'ad cafe')
    a=trata(corte('colchao',0),'anuncio',-16.); L=len(a)/SR; mk('colchao',e+1.); F.m(fim(trilha_colchao(L+2.2),1500),e+1.); e=F.f(a,e+2.3,0,'ad colchao')
    e=vinheta(e+1.7,P(6.85,7.8),'voltamos',.8)-1.2; e=F.f(P(7.95,9.25,'mic',-15.5),e+.1,0,'ninguem'); F.m(logo(.9),e+.05)
    m=entra(e+1.7,'bebado',96,2,[(H(12.6,18.45),'dica')],74)
    # 4. noticia
    mk('noticia',m-1.4); F.m(varre(.7,300,8000,.35),m-2.0); F.m(chamada_news(),m-1.3); n1=trata(corte('news',0,7.65),'anuncio',-15.); n2=trata(corte('news',9.55),'anuncio',-15.); L=(len(n1)+len(n2))/SR+1.2; F.m(fim(trilha_news(L+.3),500),m+.5); e=F.f(n1,m+1.0,0,'news1'); e=F.f(n2,e+.55,0,'news2'); F.m(chamada_news()[:int(2.2*SR)]*.8,e+.15)
    m=entra(e+1.4,'sardinha',86,4,[(H(18.8,23.45),'fonte')],76); f=sai(m,H(5.25,9.6,'host2'),'saida sardinha')
    # 5. assinatura no grave, e o telefone interrompe
    e=vinheta(max(f,m-1.)+1.1,P(10.2,12.2),'nao pega sinal',1.0,.4)-1.15; e=F.f(P(12.6,13.6,'trailer',-14.),e+.15,0,'pega grave')
    g=b808(N('F1'),2.6,(.7,N('C1'),.9)); F.m(nivel(est(fim(g,400)),-15.),e-1.45)
    mk('telefone',e+.9); r=toque(); q=e+.9
    F.m(r,q); F.m(r,q+2.5); q=F.f(H(23.85,25.05),q+4.2,0,'ninguem vai'); F.m(r,q+.25); q=q+1.35; F.m(clique(.6),q); ch=nivel(np.repeat(filt(R.normal(0,1,int(14*SR)),'band',[400,2800])[:,None],2,1),-46); 
    q=F.f(H(25.3,28.8),q+.3,0,'eu atendo'); F.m(ch[:int(12*SR)],q-3); q=F.f(trata(corte('fone',0,1.6),'fone',-16.),q+.35,0,'pizzaria'); q=F.f(H(29.15,30.4),q+.45,0,'e da radio'); q=F.f(trata(corte('fone',2.7),'fone',-16.),q+.75,0,'entregam')
    m=entra(q+.15,'cimento',88,4,[(H(30.75,34.8),'entrega')],76); f=sai(m,H(10.5,13.87,'host2'),'saida cimento')
    # 6. promessa quebrada
    e=vinheta(max(f,m-1.)+1.1,P(14.6,16.75),'trinta minutos')-1.2; F.m(varre(.5,6000,200,.4,False),e); e=F.f(P(17.1,19.4,'mic',-15.5),e+.5,0,'comecando depois')
    a=trata(corte('gym',0),'anuncio',-14.); L=len(a)/SR; mk('ferro',e+.4); tr=trilha_ferro(L+1.); F.m(fim(tr,120),e+.4); e=F.f(a,e+.9,0,'ad ferro')
    F.m(varre(.8,400,9000,.35),e+.6); F.m(pip(),e+1.7); F.m(logo(.9),e+5.0); e=e+6.6
    m=entra(e,'marquise',95,4,[(H(35.05,43.23),'fecha')],70)
    e=vinheta(m-2.2,P(0,1.35,'trailer',-14.),'SUBSOLO'); F.m(logo(),e-1.2)
    x=F.fecha(e+2.4); x=apaga(x,1.5)
    x=fx(x,HighpassFilter(30),Compressor(-18,2.2,8,160),PeakFilter(3200,1.2,.7)); x=nivel(x,-14.5); x=np.where(np.abs(x)<.6,x,np.sign(x)*(.6+.28*np.tanh((np.abs(x)-.6)/.28))); x=fx(x,LowpassFilter(15500))
    return x,sorted(F.log+[(a,'# '+b) for a,b in marcas])
if __name__=='__main__':
    x,l=monta(); sf.write('radio/subsolo2.wav',x,SR,subtype='PCM_16'); print('%.2f min  %.1f LUFS  pico %.2f'%(len(x)/SR/60,lufs(x),np.abs(x).max()))
    for a in l: print(*a)
    h=SR; q=[np.sqrt((x[i:i+h]**2).mean()) for i in range(0,len(x)-h,h//2)]; print('silencios >0.5s:',[round(i/2,1) for i,v in enumerate(q) if v<.004])
    os.system('ffmpeg -v error -y -i radio/subsolo2.wav -b:a 192k -metadata title="Subsolo, segunda versao" -metadata artist="Asen Studios" radio/subsolo2.mp3')
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as p; f,a=p.subplots(5,1,figsize=(18,11)); n=len(x)//5
    for i in range(5):
        y=x[i*n:(i+1)*n].mean(1)[::200]; tt=np.arange(len(y))*200/SR+i*n/SR; a[i].plot(tt,y,lw=.3); a[i].set_xlim(tt[0],tt[-1]); a[i].set_ylim(-1.1,1.1)
        for s,nm in l:
            if tt[0]<=s<tt[-1]: a[i].axvline(s,c='r' if nm[0]!='#' else 'k',lw=.6); a[i].text(s,1.0 if nm[0]=='#' else -1.0,nm,fontsize=7,rotation=30)
    p.tight_layout(); p.savefig('/tmp/r.png',dpi=65)
