import numpy as np, sys, json
from casca import *
from pecas import *
CFG=dict(ed=1.225,et=-1.235,rz=.290,ra=.338,boca=.011,eixo=.5,centro=dict(f=(1.2,0,.5),t=(-1.15,0,.6)),
 cf=(.13,.16),ct=(.10,.10),coroa=.075,abaula=.115,queda=(.36,.16),bojo=.012,
 raios=dict(quina_f=.26,quina_t=.17,ombro=.10,teto=.12,coluna_a=.05,coluna_c=.09,cinta=.010),
 parabrisa=((.985,.985),(.215,1.418),.20), vigia=((-1.80,.96),(-1.585,1.36),.17),
 curvas=dict(
  planta=[(2.03,.772),(1.7,.797),(1.23,.814),(.6,.823),(0,.827),(-.6,.827),(-1.23,.820),(-1.6,.806),(-1.9,.785)],
  perfil=[(.15,-.062),(.22,-.040),(.32,-.020),(.45,-.007),(.60,0),(.75,-.004),(.88,-.016),(1.0,-.036),(1.15,-.07)],
  frente=[(.14,1.93),(.20,1.975),(.28,2.012),(.38,2.03),(.48,2.034),(.56,2.026),(.63,2.008),(.70,1.98),(.80,1.92)],
  tras=[(.14,-1.76),(.22,-1.815),(.32,-1.855),(.44,-1.872),(.52,-1.868),(.60,-1.842),(.75,-1.840),(.90,-1.829),(1.05,-1.782)],
  capo=[(2.1,.655),(1.95,.725),(1.8,.782),(1.6,.843),(1.4,.888),(1.2,.924),(1.0,.952),(.7,.976),(.2,.990),(-.5,1.000),(-1.1,1.008),(-1.5,.995),(-1.75,.965),(-1.95,.92)],
  cabine=[(1.1,.690),(.8,.742),(.3,.764),(-.3,.768),(-.9,.756),(-1.4,.728),(-1.8,.690)],
  teto=[(.6,1.385),(.25,1.427),(-.1,1.449),(-.5,1.452),(-.9,1.440),(-1.3,1.410),(-1.6,1.372),(-1.9,1.325)]),
 conchas=[(-.075,.800,.085,.030,.012),(-.915,.812,.085,.030,.012)],
 vincos=[dict(linha=[(1.9,.655),(1.2,.705),(.3,.742),(-.8,.772),(-1.8,.795)],ini=-1.72,fim=1.78,some=.35,forca=.13,raio=.010,alcance=.16)],
 calhas=[dict(linha=[(1.2,.42),(-1.2,.45)],ini=-.86,fim=.84,some=.25,larg=.075,fundo=.010)],
 vincos_capo=[dict(linha=[(.95,.50),(1.5,.43),(1.95,.33)],ini=.9,fim=2.0,some=.12,forca=.16,raio=.012,lado=1,alcance=.07)])
CFG.update(bit=.708,friso=[(-.17,.735,.455),(-.775,-.255,.460)],placa_t=.665,placa_f=.475,emb_t=(.875,.036),interior=True,
 roda=dict(tipo='calota',raios=8,aro=.178,larg=.175),
 emblema=[[(-.66,-.42),(-.34,-.42),(.12,.50),(-.20,.50)],[(-.12,-.42),(.20,-.42),(.66,.50),(.34,.50)]],
 frente_=dict(bocas=[[(0,.372),(20,.370),(27,.350),(24,.292),(0,.288)],[(39,.392),(50,.396),(51,.335),(40,.325)]],saia=.262,g_cima=[(0,.700),(12,.703),(23,.710)],g_baixo=[(0,.612),(10,.611),(19,.603),(23,.589)],ga=23.2,barras=[.640,.668],mat_barra='cromado',emb=(.655,.040),filetes=3),
 farol=dict(lente='lente',fundo='farol_fundo',copos=[(37,.655,.056,.080,'baixo'),(51,.668,.044,.072,'baixo'),(29.0,.648,.030,.055,'seta')],prof=.135),
 lanterna=dict(lente='lanterna',fundo='refletor',prof=.07,enc=.86,faixas=[(.60,.822,'lanterna'),(.822,.905,'lente_re'),(.905,1.2,'lanterna')],copos=[(53,.775,.032,.040,'freio'),(54,.985,.034,.038,'freio'),(53,.863,.028,.036,'seta')]))
def monta(c=CFG,passo=.03):
    C=Casca(c); PA=[]
    P3=lambda *a:np.vstack(a)
    pol=lambda ch,*a:Polygon(C.volta(ch,P3(*a))).buffer(0)
    L=lambda p,n=60:C.da_lateral(curva(p,n)); LR=lambda p:C.da_lateral(densa(p,.012,False)); T=lambda p,n=60:C.de_cima(curva(p,n)); F=lambda p,n=60:C.volta_em('f',curva(p,n)); R=lambda p,n=60:C.volta_em('t',curva(p,n))
    FR=lambda p,r=.0,ch='f':C.volta_em(ch,densa(p,.5 if 0 else .4,False))
    # ---- linhas mestras (vista lateral)
    topo_porta=[(.835,.955),(.62,1.095),(.36,1.245),(.12,1.345),(-.15,1.385),(-.55,1.394),(-.95,1.377),(-1.22,1.335)]
    ch='l'; cen=.8*np.pi/2; base=Polygon([(-3,-1.0),(3,-1.0),(3,cen),(-3,cen)])
    sol=C.da_lateral(densa([(-1.78,.195),(1.9,.195)],.02,False)); s2=C.volta(ch,sol); base=Polygon(np.vstack([[[-3,s2[0,1]]],s2,[[3,s2[-1,1]],[3,cen],[-3,cen]]]))
    def arco(xe,r=c['ra']): a=np.radians(np.linspace(-20,200,90)); q=np.stack([xe+r*np.cos(a),c['rz']+r*np.sin(a)],-1); q=np.vstack([q,[[xe-r,.12]],[[xe+r,.12]]]); q[:,1]=np.maximum(q[:,1],.12); return Polygon(C.volta(ch,C.da_lateral(q))).buffer(0)
    ad,at=arco(c['ed']),arco(c['et'])
    # capô
    lc=[(.985,.700),(1.25,.705),(1.55,.665),(1.76,.600),(1.90,.515)]
    borda=F([(0,.700),(8,.7015),(16,.705),(24,.712),(31.5,.722)],40); lado=T(lc,60); lado=lado[lado[:,0]<borda[-1,0]]
    capo=pol(ch,borda,lado[::-1],T([(.985,.700),(1.02,.45),(1.045,.2),(1.05,0)],40))
    # parabrisa
    pb=pol(ch,T([(.955,0),(.935,.30),(.885,.58),(.862,.655)],50),T([(.862,.655),(.55,.600),(.215,.530)],50),T([(.195,.505),(.225,.30),(.238,0)],40))
    # portas
    dianteira=[(.835,.955),(.812,.80),(.800,.60),(.800,.42),(.79,.29),(.755,.243)]
    pd=pol(ch,L(topo_porta[:5],80),L([(-.15,1.385),(-.195,1.2),(-.215,1.0),(-.222,.8),(-.215,.5),(-.205,.245)],70),LR([(-.205,.243),(.755,.243)]),L(dianteira[::-1],50))
    tras_=L([(-.15,1.385),(-.195,1.2),(-.215,1.0),(-.222,.8),(-.215,.5),(-.205,.245)],70)
    ptr=pol(ch,tras_[::-1],L(topo_porta[4:],60),L([(-1.22,1.335),(-1.255,1.18),(-1.235,1.02),(-1.16,.88),(-1.02,.76),(-.90,.62),(-.845,.45),(-.83,.30),(-.80,.243)],80),LR([(-.80,.243),(-.205,.243)]))
    # vidros laterais: desenho único dividido pela coluna B
    dlo=Polygon(C.volta(ch,C.da_lateral(densa([(.742,.972),(.60,1.063),(.36,1.200),(.13,1.292),(-.15,1.335),(-.55,1.345),(-.93,1.326),(-1.13,1.27),(-1.165,1.15),(-1.13,1.022),(-.9,1.006),(-.2,.986),(.3,.974)],.012,True,.022)))).buffer(0)
    colB=pol(ch,LR([(-.150,.90),(-.110,1.42)]),LR([(-.225,1.42),(-.262,.90)]))
    vd=dlo.difference(colB); vs=sorted(vd.geoms,key=lambda g:-g.centroid.x); quebra=pol(ch,LR([(.485,.90),(.485,1.42)]),LR([(.462,1.42),(.462,.90)])); quebra2=pol(ch,LR([(-.985,.90),(-1.0,1.42)]),LR([(-1.02,1.42),(-1.008,.90)]))
    vidros=[*vs[0].difference(quebra).geoms,*vs[1].difference(quebra2).geoms]
    # frente
    far3=C.volta_em('f',densa([(23,.588),(30,.578),(42,.585),(54,.612),(64,.664),(70.5,.722),(66,.742),(56,.742),(44,.735),(32,.716),(24.5,.704)],.9,True,1.2) if 0 else np.array(LineString(curva([(23,.590),(31,.580),(43,.588),(55,.615),(64,.660),(70,.712)],60)).coords))
    far3b=C.volta_em('f',curva([(70,.712),(67.5,.738),(58,.745),(45,.738),(33,.719),(24.5,.706)],60)); farol3=P3(far3,far3b)
    # para-choque dianteiro: tudo abaixo da linha
    topo_pc=F([(0,.612),(10,.611),(19,.603),(23,.588),(31,.577),(43,.585),(55,.612),(62,.647)],70); emenda=L([(1.585,.640),(1.575,.60),(1.560,.545)],20)
    arq=lambda k,xe:Polygon(C.volta(k,C.da_lateral(np.stack([xe+c['ra']*np.cos(np.radians(np.linspace(-20,200,90))),np.maximum(c['rz']+c['ra']*np.sin(np.radians(np.linspace(-20,200,90))),.12)],-1)))).buffer(0)
    pcf=pol('f',topo_pc,emenda,L([(1.560,.545),(1.50,.40),(1.50,.195)],20),F([(74,.195),(40,.185),(0,.182)],50)).difference(arq('f',c['ed']))
    pcl=pol(ch,topo_pc[-30:],emenda,LR([(1.56,.545),(1.55,.10)]),np.array([[1.9,.5,.10],[2.3,.4,.10],[2.3,.3,.6]])).union(Polygon([(9,-2),(9,-1.9),(8.9,-2)]))
    farl=pol(ch,farol3)
    # traseira
    tampa3=R([(0,1.372),(14,1.370),(30,1.352),(38.5,1.318),(42,1.24),(43.5,1.10),(44,.98),(43,.86),(41.5,.72),(40.5,.585)],110); base_t=R([(40.5,.585),(38,.555),(20,.545),(0,.543)],50)
    tampa=pol('t',tampa3,base_t); tampal=pol(ch,tampa3,base_t,np.array([[-2.5,.01,.4],[-2.9,.3,.6],[-2.9,.01,1.5]]),np.array([[-1.9,0,1.42]]))
    lant3=C.volta_em('t',np.vstack([curva([(43.9,1.075),(44.3,.98),(43.3,.86),(41.9,.735)],30),curva([(42.2,.728),(52,.718),(62,.735),(67,.80),(66,.90),(61,1.0),(54,1.062),(45,1.082)],70)])); 
    vig=pol('t',R([(0,1.318),(15,1.316),(28,1.300),(34.5,1.268)],50),R([(37.2,1.22),(38.6,1.12),(38.2,1.05)],30),R([(35.5,1.017),(20,1.008),(0,1.004)],50))
    topo_pt=R([(0,.538),(20,.540),(38,.550),(48,.560),(66,.565),(76,.566)],70); em_t=L([(-1.525,.560),(-1.535,.50)],12)
    pct=pol('t',topo_pt,em_t,L([(-1.535,.50),(-1.50,.40),(-1.50,.195)],20),R([(76,.195),(40,.188),(0,.186)],50)).difference(arq('t',c['et']))
    pctl=pol(ch,topo_pt[-34:],em_t,LR([(-1.535,.50),(-1.54,.10)]),np.array([[-1.9,.5,.10],[-2.4,.4,.10],[-2.4,.3,.55]]))
    lanl=Polygon(C.volta(ch,lant3)).buffer(0)
    teto=pol(ch,T([(.205,0),(.190,.30),(.160,.485)],40),T([(.160,.485),(-.3,.520),(-.9,.515),(-1.50,.470)],70),np.array(tampa3[:36])[::-1])
    meia=Polygon([(-9,-9),(9,-9),(9,cen),(-9,cen)]); g=.0
    frente_porta=pol(ch,L(dianteira,50),LR([(.755,.243),(.755,.10)]),np.array([[2.6,.3,-.3],[2.9,.05,.5],[2.6,.05,.95]]),T([(1.6,.02),(1.0,.02)],20),T([(.985,.700),(.90,.715)],8))
    cort=unary_union([capo,ad,at,farl,pcl,tampal,pctl,lanl,pb,teto])
    para=frente_porta.intersection(base).difference(cort)
    corpo=base.difference(unary_union([cort,pd,ptr,dlo,frente_porta]))
    churr=pol(ch,T([(1.06,0),(1.05,.45),(.988,.704)],40),LR([(.985,.945),(.985,.944)])[:0].reshape(-1,3),T([(.988,.704),(.838,.752)],8),T([(.80,.70),(.80,0)],20)).difference(unary_union([capo,pb,pd]))
    churr=max(churr.geoms,key=lambda a:a.area) if hasattr(churr,'geoms') else churr
    corpo=corpo.difference(churr.buffer(.002)); para=para.difference(churr.buffer(.0005))
    big=lambda g:max(g.geoms,key=lambda a:a.area) if hasattr(g,'geoms') else g
    tem=lambda g,p:min(g.geoms,key=lambda a:a.distance(Point(p))) if hasattr(g,'geoms') else g
    para=big(para); teto=big(teto); corpo=tem(corpo,C.volta(ch,C.da_lateral([[-1.36,.80]]))[0]); limpo=lambda g:big(g.buffer(-.002).buffer(.002))
    return C,dict(teto=teto,para=limpo(para),corpo=limpo(corpo),churr=churr,lanl=lanl,base=base,ad=ad,at=at,capo=capo,pb=pb,pd=pd,ptr=ptr,dlo=dlo,vidros=vidros,farol3=farol3,farl=farl,pcf=pcf,pcl=pcl,tampa=tampa,tampal=tampal,lant3=lant3,vig=vig,pct=pct,pctl=pctl,colB=colB)
def farol(M,C,ch,p3,cfg):
    M.peca='farol' if ch=='f' else 'lanterna'; g=1 if ch=='f' else -1; pol=Polygon(C.volta(ch,p3)).buffer(0); fr=cfg.get('faixas')
    if not fr: painel(C,ch,pol,M,cfg['lente'],passo=.016,vao=.0016,dobra=.0022,aba=.006)
    else:
        for z0,z1,mt in fr:
            f=Polygon(C.volta(ch,C.volta_em(ch,densa([(20,z0),(85,z0),(85,z1),(20,z1)],1.,True)))).buffer(0); painel(C,ch,pol.intersection(f),M,mt,passo=.016,vao=.0004 if z0>.7 else .0016,dobra=.0012,aba=.006)
    q=limpa(densa(np.array(pol.buffer(-.003).exterior.coords)[:-1],.012),.004); a=C.vai(ch,q); d=norm(np.array([-g,-.30 if ch=='f' else -.55,0])); ce=a.mean(0); pr=cfg.get('prof',.115); e=cfg.get('enc',.90)
    T=tr.triangulate(dict(vertices=q,segments=np.stack([np.arange(len(q)),(np.arange(len(q))+1)%len(q)],-1)),'pqa.0004Q'); W=C.vai(ch,T['vertices']); X=ce+(W-ce)*e+d*pr; F=T['triangles']; N=normais(X,F); N=N*np.sign((N*-d).sum(1,keepdims=True)); poe_ori(M,X,N,F,cfg['fundo'])
    L=[ce+(a-ce)*(1+(e-1)*t)+d*pr*t for t in (0.,.33,.66,1.)]; nn=norm(ce-a); poe_ori(M,np.vstack(L),np.vstack([nn]*4),grade(4,len(a)),cfg['fundo'])
    for (ang,z,R,rec,tipo) in cfg['copos']:
        s=C.volta_em(ch,[[ang,z]])[0]; o=s+d*rec; k=.9/R*.62; rr=np.linspace(.010,R,12); eixo=(g,0.10*0,0)
        revolve(M,[[(r,k*r*r*.9-k*R*R*.9) for r in rr[::-1]]],o,eixo,'refletor',n=40)
        revolve(M,[[(R+.007,-.004),(R+.0065,-.0008),(R+.004,.0006),(R+.001,.0002),(R,-.002)]],o,eixo,'cromado' if ch=='f' else 'refletor',n=40)
        if tipo=='proj':
            revolve(M,[[(R*.72*np.cos(t),-R*.45+R*.55*np.sin(t)) for t in np.linspace(0,1.5707,10)]],o,eixo,'lente_grossa',n=36); revolve(M,[[(R*.86,-R*.5),(R*.86,-R*.12),(R*.80,-R*.06),(R*.73,-R*.10),(R*.72,-R*.5)]],o,eixo,'cromado',n=36)
        else:
            m={'baixo':'bulbo','seta':'ambar','freio':'bulbo','re':'bulbo'}[tipo]; h0=-k*R*R*.9
            revolve(M,[[(.0075,h0),(.0075,h0+.030)],[(.0075*np.cos(t),h0+.030+.009*np.sin(t)) for t in np.linspace(0,1.57,6)]],o,eixo,m,n=16)
            if tipo=='baixo': revolve(M,[[(.0125*np.cos(t),h0+.040+.008*np.sin(t)) for t in np.linspace(0,1.57,6)]],o,eixo,'cromado',n=20)
def roda(M,c,xe,tras=False):
    r=c['roda']; R,ar,lg=c['rz'],r['aro'],r['larg']/2; o=np.array([xe,c['bit'],c['rz']]); ex=(0,1,0); M.peca='roda_'+('t' if tras else 'f'); s=(R-ar)/.1137
    H=lambda q:[(ar+(a-.178)*s,b/.0875*lg) for a,b in q]
    lat=H([(.178,.064),(.184,.073),(.196,.0795),(.212,.0850),(.230,.0875),(.248,.0866),(.264,.0815),(.276,.0745),(.2835,.0670),(.2875,.0590),(.2895,.0500)])
    b=[-.05,-.034,-.026,-.0125,-.0045,.0045,.0125,.026,.034,.05]; top=[]; q=lambda h:R-.6*(h/.05)**2*.0016
    for i in range(len(b)-1):
        h0,h1=b[i]/.0875*lg,b[i+1]/.0875*lg
        if i%2==0: top+=[[(q(b[i]),h0),(q(0.5*(b[i]+b[i+1])),(h0+h1)/2),(q(b[i+1]),h1)]]
        else: top+=[[(q(b[i]),h0),(q(b[i])-.0075,h0+.0012)],[(q(b[i])-.0075,h0+.0012),(q(b[i])-.0075,h1-.0012)],[(q(b[i])-.0075,h1-.0012),(q(b[i+1]),h1)]]
    revolve(M,[[(a,-h) for a,h in lat]],o,ex,'pneu',n=96); revolve(M,top,o,ex,'banda',n=96,uvs=(1,1)); revolve(M,[lat[::-1]],o,ex,'pneu_lado',n=96)
    # aro: talão, tambor
    revolve(M,[[(ar+.007,lg-.022),(ar+.0085,lg-.017),(ar+.006,lg-.0125),(ar,lg-.0118),(ar-.004,lg-.014),(ar-.006,lg-.020)],[(ar-.006,lg-.020),(ar-.012,lg-.045),(ar-.020,lg-.07),(ar-.020,-lg+.03),(ar-.006,-lg+.012)]][::1],o,(0,-1,0) if 0 else ex,'aro',n=96)
    revolve(M,[[(ar-.0265,-lg+.02),(ar-.0265,lg-.07)]],o,ex,'preto',n=48)
    # freio
    revolve(M,[[(.118,.012),(.118,.022)],[(.118,.022),(.062,.022)],[(.062,.022),(.060,.040),(.02,.042)]],o-np.array([0,.0,0]),ex,'disco' if not tras else 'tambor',n=64)
    if not tras: esculpe(M,lambda p:rmax(rmax(np.hypot(p[:,0]-o[0],p[:,2]-o[2])-.128,.066-np.hypot(p[:,0]-o[0],p[:,2]-o[2]),.008),np.maximum(np.abs(np.arctan2(p[:,2]-o[2],p[:,0]-o[0]-0)-2.6)*.1-.055,np.abs(p[:,1]-o[1]-.022)-.026),.006),o+[-.15,-.03,-.03],o+[.02,.06,.15],.007,'pinca')
    B=np.array([[1.,0,0],[0,0,1.],[0,1.,0]]); rf=ar-.0075; hf=r.get('face',lg-.022)
    def rad(p,q): return np.hypot(p,q)
    n=r['raios']; tipo=r['tipo']; J=[]
    if tipo=='calota':
        for k in range(n):
            a=2*np.pi*k/n+np.pi/2; w=np.pi/n; r0,r1=rf*.60,rf*.885; pts=[(r1,a-w*.60),(r1,a+w*.42),(r0*1.02,a+w*.50),(r0*.96,a-w*.18)]; pp=[]
            for (ra,aa),(rb,ab) in zip(pts,pts[1:]+pts[:1]): pp+= [((ra+(rb-ra)*t)*np.cos(aa+(ab-aa)*t),(ra+(rb-ra)*t)*np.sin(aa+(ab-aa)*t)) for t in np.linspace(0,1,8)[:-1]]
            J.append(Polygon(pp).buffer(-.007).buffer(.007))
        def hh(x,y):
            q=rad(x,y)/rf; an=np.arctan2(y,x)*n+0*q; b=degrau((q-.32)/.2)*degrau((.97-q)/.12); return hf-.004*(1-q)-.020*np.exp(-((q-.62)/.30)**2)*0-.016*(1-degrau((q-.18)/.75))+.0035*b*np.cos(an-np.pi/2*n+1.2*q)+.010*np.exp(-(q/.24)**4)
        relevo(M,Point(0,0).buffer(rf,64).difference(unary_union(J)),hh,o,B,'calota',passo=.007,lado=.010,bisel=.0018,borda=.006)
        revolve(M,[[(rf*.93,hf-.045),(.03,hf-.055)]],o,ex,'preto',n=48)
    else:
        for k in range(n):                      # liga leve: raio duplo, janelas grandes
            a=2*np.pi*k/n+np.pi/2; w=np.pi/n; 
            for (e0,e1,ri,rs) in r['janelas']:
                pp=[]; pts=[(rf*rs,a+w*e0),(rf*rs,a+w*e1),(rf*ri,a+w*(e1*.93+e0*.07 if ri>.3 else (e0+e1)/2+.02)),(rf*ri,a+w*(e0*.93+e1*.07 if ri>.3 else (e0+e1)/2-.02))]
                for (ra,aa),(rb,ab) in zip(pts,pts[1:]+pts[:1]): pp+= [((ra+(rb-ra)*t)*np.cos(aa+(ab-aa)*t),(ra+(rb-ra)*t)*np.sin(aa+(ab-aa)*t)) for t in np.linspace(0,1,9)[:-1]]
                J.append(Polygon(pp).buffer(0).buffer(-.006).buffer(.006))
        J=unary_union(J); bo=J.boundary
        def hh(x,y): q=rad(x,y)/rf; d=np.minimum(shapely.distance(shapely.points(x,y),bo),.03); return hf-.030*(1-degrau((q-.10)/.9))+.012*np.exp(-(q/.22)**6)-.006*np.exp(-(d/.006)**2)*degrau((.96-q)/.06)
        relevo(M,Point(0,0).buffer(rf,64).difference(J),hh,o,B,'aro',passo=.0065,lado=.032,bisel=.0025,mat_lado='aro_escuro',borda=.006)
        for k in range(r.get('paraf',4)):
            a=2*np.pi*(k+.5)/r.get('paraf',4); u=.050; q=o+np.array([u*np.cos(a),0,u*np.sin(a)]); h0=float(hh(np.array([u]),np.array([0.]))[0])-.006; revolve(M,[[(.0095,h0),(.0095,h0+.012)],[(.0095,h0+.012),(.001,h0+.0135)]],q,ex,'cromado',n=6)
    h0=float(np.atleast_1d(hh(np.array([.0]),np.array([0.0])))[0]); revolve(M,[[(.031,h0-.010),(.031,h0+.001)],[(.031*np.cos(t),h0+.001+.0035*np.sin(t)) for t in np.linspace(0,1.57,7)]],o,ex,'miolo',n=40)
def local(C,x,z,inc=0.):
    s=C.da_lateral([[x,z]])[0]; w=C.n(s[None])[0]; u=norm(np.array([np.cos(inc),0,np.sin(inc)])-w*np.dot([np.cos(inc),0,np.sin(inc)],w)); return s,np.stack([u,np.cross(w,u),w],0)
def macaneta(M,C,x,z,peca):
    M.peca=peca; s,B=local(C,x,z,-.02)
    def f(p):
        q=(p-s)@B.T; u,v,w=q[:,0],q[:,1],q[:,2]; ar=.0245-.55*u*u*1.6; e=np.stack([u,v,(w-ar)*1.0],-1); bar=caixa(e,(0,.001,0),(.088,.0125,.0062),.0058); p1=caixa(q,(.074,0,.004),(.014,.012,.014),.006); p2=caixa(q,(-.076,0,.004),(.012,.012,.014),.006); return suave_min(bar,np.minimum(p1,p2),.008)
    m=s; esculpe(M,f,m-[.11,.06,.05],m+[.11,.06,.05],.0052,'pintura')
def retrovisor(M,C):
    M.peca='retrovisor'; c0=np.array([.600,.905,1.035]); s=C.da_lateral([[.66,.990]])[0]
    def f(p):
        q=p-c0; u=q[:,0]+.18*q[:,1]; v=q[:,1]; w=q[:,2]+.06*v; g=(np.abs(u/.105)**2.4+np.abs(v/.103)**2.7+np.abs(w/.074)**2.7+1e-12)**(1/2.5)-1; g=g*.075; g=rmax(g,-(u+.012),.007)
        br=caixa((p-np.array([.650,.800,.985])),(0,0,0),(.040,.075,.017),.014); return suave_min(g,br,.02)
    esculpe(M,f,(.46,.70,.90),(.76,1.03,1.14),.0075,'pintura',mats=lambda c:np.where((c[:,1]<.812)|(c[:,2]<.978),'plastico','pintura'))
    # espelho
    n=[-1,.18*-1*0-.18,0]; B=base(norm(np.array([-1.,-.18,0]))); o=c0+np.array([-.0125,.002,0]); pol=Polygon(oval(.088,.060,48,2.7)); relevo(M,pol,lambda x,y:0*x,o,B,'espelho',passo=.03,lado=.004,bisel=.001)
def frente(M,C,c,r):
    F=lambda p,n=50:C.volta_em('f',curva(p,n)); E=lambda q:Polygon(C.volta('f',C.volta_em('f',q))).buffer(0); K=dict(M=M,passo=.03)
    fr=c['frente_']; M.peca='parachoque_f'; tom=[E(densa(p,.6,True)) for p in fr['bocas']]; tom=[t.buffer(-.012).buffer(.012) for t in tom]; meias=[t if i else Polygon([(-0.0,-1),(2,-1),(2,1),(0,1)]).intersection(E(densa(fr['bocas'][0]+[(-a,z) for a,z in fr['bocas'][0][::-1]] if 0 else fr['bocas'][0],.6,True)).union(E(densa([(0,fr['bocas'][0][0][1]),(8,fr['bocas'][0][0][1]),(8,fr['bocas'][0][-1][1]),(0,fr['bocas'][0][-1][1])],.6,True)))) for i,t in enumerate(tom)]
    faixa=E(densa([(-1,.05),(80,.05),(80,fr['saia']),(-1,fr['saia'])],.8,True)); pc=r['pcf'].difference(unary_union(meias)); painel(C,'f',pc.difference(faixa),mat='pintura',meio=True,linhas=[],**K); painel(C,'f',pc.intersection(faixa),mat='plastico',meio=True,vao=.0006,**K)
    for i,t in enumerate(meias): painel(C,'f',t.buffer(.004) if i else t.buffer(.004).intersection(Polygon([(0,-1),(2,-1),(2,1),(0,1)])),mat='preto',fundo=.055,meio=(i==0),aba=.004,**K)
    # colmeia da entrada de baixo
    z0,z1=min(z for _,z in fr['bocas'][0]),max(z for _,z in fr['bocas'][0]); am=max(a for a,_ in fr['bocas'][0])
    for z in np.linspace(z0,z1,fr.get('filetes',4)+2)[1:-1]: q=F([(0,z),(am*.5,z),(am*.97,z)],24); q=q-C.n(q)*.020; varre(M,q,oval(.011,.0035,10,3),'plastico',tampas=False)
    for i,t in enumerate(meias[1:]):
        a,z=np.mean([p[0] for p in fr['bocas'][i+1]]),np.mean([p[1] for p in fr['bocas'][i+1]]); s=C.volta_em('f',[[a,z]])[0]; o=s+np.array([-.028,-.012,0]); revolve(M,[[(.040*np.cos(t),.010*np.sin(t)) for t in np.linspace(0,1.57,8)]],o,(1,.12,0),'lente',n=36); revolve(M,[[(.047,-.03),(.047,.004),(.044,.008),(.040,.006),(.040,-.004)]],o,(1,.12,0),'plastico',n=36); revolve(M,[[(q_,14*q_*q_-.026) for q_ in np.linspace(.038,.006,8)]],o,(1,.12,0),'refletor',n=32)
    # grade
    M.peca='grade'; gp=E(np.vstack([curva(fr['g_cima']+[(24.8,fr['g_cima'][-1][1]+.002)],30),curva([(24.0,fr['g_baixo'][-1][1])]+fr['g_baixo'][::-1],30)])).buffer(.005).intersection(Polygon([(0,-1),(2,-1),(2,1),(0,1)])); painel(C,'f',gp,mat='preto',meio=True,fundo=.036,aba=.030,vao=0,**K)
    for z in fr['barras']: q=F([(0,z),(10,z-.0005),(fr['ga']+.4,z-.004)],30); q=q-C.n(q)*.007; varre(M,q,oval(.010,fr.get('esp',.0055),12,2.6),fr['mat_barra'],tampas=False)
    M.peca='emblema_f'; s=C.volta_em('f',[[0,fr['emb'][0]]])[0]; emblema(M,c,s+np.array([.004,0,0]),(1,0,.10),fr['emb'][1])
def emblema(M,c,o,eixo,R):
    """emblema próprio da montadora: anel com desenho em relevo"""
    B=base(eixo); o=np.array(o,float); revolve(M,[[(R,-.012),(R,.001),(R*.985,.0032),(R*.94,.0042),(R*.89,.0032),(R*.875,.0005)]],o,eixo,'cromado',n=56); revolve(M,[[(R*.88,.0002),(.0005,.0012)]],o,eixo,'preto_liso',n=48)
    for p in c['emblema']: relevo(M,Polygon(np.array(p)*R).buffer(-.0004),lambda x,y:.0042+0*x,o,B,'cromado',passo=.01,lado=.004,bisel=.0009,borda=.004)
def placa(M,o,eixo,tex='placa'):
    B=base(eixo); x=Polygon([(-.2,-.065),(.2,-.065),(.2,.065),(-.2,.065)]).buffer(-.012).buffer(.012); o=np.array(o,float); q=np.array([[-.2,-.065],[.2,-.065],[.2,.065],[-.2,.065]]); relevo(M,x,lambda a,b:0*a+.0015,o,B,'placa',passo=.05,lado=.002,bisel=.0008)
def limpador(M,C,a,b,sg=1):
    A=C.de_cima(curva([a,((a[0]+b[0])/2,(a[1]+b[1])/2),b],24)); n=C.n(A); A=A+n*.014; varre(M,A,oval(.0045,.0025,8,3),'plastico',cima=n); varre(M,A-n*.009,oval(.0016,.006,8,3),'borracha',cima=n)
cen_=.8*np.pi/2
def constroi(c=CFG,passo=.03):
    C,r=monta(c); M=Malha(); K=dict(M=M,passo=passo); ln=[]
    for v in c['vincos']: x=np.linspace(v['ini']-v['some']*.0,v['fim'],90); ln.append(C.volta('l',C.da_lateral(np.stack([x,sp(v['linha'])(x)],-1))))
    cap=[]
    for v in c['vincos_capo']: x=np.linspace(v['ini'],v['fim'],50); cap.append(C.volta('l',C.de_cima(np.stack([x,sp(v['linha'])(x)],-1))))
    for (a,b,ra,rb,_) in c['conchas']:
        for e in (.62,.9,1.15): t=np.linspace(0,2*np.pi,40); ln.append(C.volta('l',C.da_lateral(np.stack([a+ra*e*np.cos(t),b+rb*e*np.sin(t)],-1))))
    M.peca='capo'; painel(C,'l',r['capo'],mat='pintura',meio=True,linhas=cap,**K); M.peca='teto'; painel(C,'l',r['teto'],mat='pintura',meio=True,**K); M.peca='paralama'; painel(C,'l',r['para'],mat='pintura',linhas=ln[:1],**K); M.peca='carroceria'; painel(C,'l',r['corpo'],mat='pintura',linhas=ln[:1],**K)
    moldura=r['dlo'].buffer(.011); vb=unary_union(r['vidros'])
    fx=[Polygon(C.volta('l',C.da_lateral(densa([(x0,z-.021),(x1,z-.021),(x1,z+.021),(x0,z+.021)],.012,True,.010)))).buffer(0) for x0,x1,z in c['friso']]
    for nome,g,i in (('porta_f',r['pd'],0),('porta_t',r['ptr'],1)):
        M.peca=nome; painel(C,'l',g.difference(moldura),mat='pintura',linhas=ln,**K); painel(C,'l',moldura.difference(vb.buffer(-.001)).intersection(g.buffer(-.0018)),mat='borracha',vao=0,dobra=.003,fundo=-.0006,aba=.004,**K)
        painel(C,'l',fx[i],mat='plastico',fundo=-.0085,vao=0,dobra=.004,aba=.010,**K)
    macaneta(M,C,*c['conchas'][0][:2],'porta_f'); macaneta(M,C,*c['conchas'][1][:2],'porta_t')
    M.peca='vidro'
    for i,v in enumerate(r['vidros']): M.peca='vidro_l%d'%i; painel(C,'l',v,mat='vidro',fundo=.004,aba=.001,**K)
    M.peca='parabrisa'; painel(C,'l',r['pb'],mat='vidro',meio=True,fundo=.0005,aba=.001,**K); painel(C,'l',r['pb'].difference(r['pb'].union(Polygon([(-3,cen_),(3,cen_),(3,cen_+.2),(-3,cen_+.2)]).buffer(.002)).buffer(-.030)),mat='serigrafia',vao=.002,fundo=.0025,aba=.001,meio=True,**K)
    M.peca='churrasqueira'; painel(C,'l',r['churr'].buffer(.004),mat='plastico',meio=True,vao=0,fundo=.010,**K)
    limpador(M,C,(.925,.10),(.50,.52)); 
    frente(M,C,c,r); farol(M,C,'f',r['farol3'],c['farol']); farol(M,C,'t',r['lant3'],c['lanterna'])
    t=Polygon(C.volta('t',r['lant3'])).buffer(0); M.peca='tampa'; painel(C,'t',r['tampa'].difference(r['vig'].buffer(.004)).difference(t.buffer(.0005)),mat='pintura',meio=True,**K); painel(C,'t',r['vig'].buffer(.004).difference(r['vig'].buffer(-.001)),mat='borracha',meio=True,vao=.0,fundo=.0005,aba=.002,**K); M.peca='vidro_t'; painel(C,'t',r['vig'],mat='vidro',meio=True,fundo=.001,aba=.001,**K); painel(C,'t',r['vig'].difference(r['vig'].union(Polygon([(.002,-1),(.002,2),(-.2,2),(-.2,-1)])).buffer(-.022)),mat='serigrafia',vao=.002,meio=True,fundo=.003,aba=.001,**K)
    M.peca='parachoque_t'; fa=Polygon(C.volta('t',C.volta_em('t',densa([(-1,.05),(80,.05),(80,.275),(-1,.275)],.8,True)))).buffer(0); painel(C,'t',r['pct'].difference(fa),mat='pintura',meio=True,**K); painel(C,'t',r['pct'].intersection(fa),mat='plastico',vao=.0006,meio=True,**K)
    # cascas de dentro: caixa de roda, assoalho, forro
    M.peca='chassi'
    for xe in (c['ed'],c['et']):
        R=c['ra']-.004; a=np.linspace(-.25,np.pi+.25,30); V=np.vstack([np.stack([xe+R*np.cos(a),0*a+y,c['rz']+R*np.sin(a)],-1) for y in (.80,.70,.56,.50)]); V[:30,1]=np.minimum(C.da_lateral(np.stack([xe+(R)*np.cos(a),np.maximum(c['rz']+R*np.sin(a),.2)],-1))[:,1]-.012,.82); N=np.vstack([np.stack([-np.cos(a),0*a,-np.sin(a)],-1)]*4); poe_ori(M,V,N,grade(4,30,False),'preto'); fa=np.vstack([[[xe,.50,c['rz']]],V[-30:]]); poe_ori(M,fa,np.tile([0,1.,0],(31,1)),np.stack([np.zeros(29,int),np.arange(1,30),np.arange(2,31)],-1),'preto')
    e=[(1.88,.0),(1.88,.52),(1.62,.70),(1.55,.50),(.88,.50),(.86,.765),(-.88,.765),(-.90,.50),(-1.55,.50),(-1.58,.72),(-1.72,.52),(-1.74,0)]; relevo(M,Polygon(e),lambda x,y:0*x,(0,0,.205),np.array([[1.,0,0],[0,-1.,0],[0,0,-1.]])*[1,1,1] if 0 else np.array([[1.,0,0],[0,1.,0],[0,0,1.]]),'preto',passo=.3,lado=.02)
    retrovisor(M,C); roda(M,c,c['ed']); roda(M,c,c['et'],True)
    if c.get('interior',True):
        import interior; interior.monta(M,C,c,r)
    M.espelha()
    if c.get('interior',True): interior.centro(M,C,c)
    tr3=C.volta_em('t',[[0,c['placa_t']]])[0]; M.peca='placa_t'; placa(M,tr3+np.array([-.004,0,0]),C.n(tr3[None])[0]); f3=C.volta_em('f',[[0,c['placa_f']]])[0]; M.peca='placa_f'; placa(M,f3+np.array([.006,0,0]),(1,0,0))
    M.peca='emblema_t'; e3=C.volta_em('t',[[0,c['emb_t'][0]]])[0]; emblema(M,c,e3-np.array([.002,0,0]),C.n(e3[None])[0],c['emb_t'][1])
    return C,r,M
def _mapa(r,arq):
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as pl
    fg,ax=pl.subplots(figsize=(16,8))
    for n,cor in zip(['teto','para','corpo','churr','lanl','capo','pb','pd','ptr','farl','pcl','tampal','pctl'],pl.cm.tab20.colors):
        for q in (r[n].geoms if hasattr(r[n],'geoms') else [r[n]]): ax.fill(*q.exterior.xy,color=cor,alpha=.5); ax.text(q.centroid.x,q.centroid.y,n)
    ax.set_xlim(-3,3); ax.set_ylim(-.6,1.3); pl.savefig(arq,dpi=60,bbox_inches='tight')
if __name__=='__main__':
    import time; t=time.time(); C,r,M=constroi(); _mapa(r,'/tmp/reg.png'); v,n,uv,f,m=M.junta(); u=sorted(set(m)); np.savez('/tmp/carro.npz',v=v,n=n,uv=uv,f=f,m=np.array([u.index(a) for a in m]),nomes=np.array(u),p=np.array(M.p)); print('tri',len(f),'t',round(time.time()-t,1),v.min(0),v.max(0))
