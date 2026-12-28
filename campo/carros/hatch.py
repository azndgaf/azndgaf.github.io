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
CFG.update(colb=-.15,nariz_x=2.03,tras_x=-1.87,dlo=dict(fim=-1.165,ponta=[(-1.175,1.15)],quebras=[(.485,.462,0),(-.985,-1.008,-.012)]),
 capo_lado=[(.985,.700),(1.25,.705),(1.55,.665),(1.76,.600),(1.90,.515)],capo_frente=[(0,.700),(8,.7015),(16,.705),(24,.712),(31.5,.722)],
 farol_pts=[[(23,.590),(31,.580),(43,.588),(55,.615),(64,.660),(70,.712)],[(70,.712),(67.5,.738),(58,.745),(45,.738),(33,.719),(24.5,.706)]],
 pc_topo=[(0,.612),(10,.611),(19,.603),(23,.588),(31,.577),(43,.585),(55,.612),(62,.647)],pc_emenda=[(1.585,.640),(1.575,.60),(1.560,.545)],
 tampa=[(0,1.372),(14,1.370),(30,1.352),(38.5,1.318),(42,1.24),(43.5,1.10),(44,.98),(43,.86),(41.5,.72),(40.5,.585)],tampa_base=[(40.5,.585),(38,.555),(20,.545),(0,.543)],
 lant_pts=[[(43.9,1.075),(44.3,.98),(43.3,.86),(41.9,.735)],[(42.2,.728),(52,.718),(62,.735),(67,.80),(66,.90),(61,1.0),(54,1.062),(45,1.082)]],
 vig_pts=[[(0,1.318),(15,1.316),(28,1.300),(34.5,1.268)],[(37.2,1.22),(38.6,1.12),(38.2,1.05)],[(35.5,1.017),(20,1.008),(0,1.004)]],
 pt_topo=[(0,.538),(20,.540),(38,.550),(48,.560),(66,.565),(76,.566)],pt_emenda=[(-1.525,.560),(-1.535,.50)])
def smin2(a,b,k): return .5*(a+b-np.sqrt((a-b)**2+k*k))
def monta(c=CFG,passo=.03):
    """recortes dos painéis a partir das linhas mestras do projeto c"""
    C=Casca(c); P3=lambda *a:np.vstack(a); pol=lambda ch,*a:Polygon(C.volta(ch,P3(*a))).buffer(0); ch='l'; K=C.k
    L=lambda p,n=60:C.da_lateral(curva(p,n)); LR=lambda p:C.da_lateral(densa(p,.012,False)); T=lambda p,n=60:C.de_cima(curva(p,n)); F=lambda p,n=60:C.volta_em('f',curva(p,n)); R=lambda p,n=60:C.volta_em('t',curva(p,n))
    big=lambda g:max(g.geoms,key=lambda a:a.area) if hasattr(g,'geoms') and len(g.geoms) else g; meia_t=Polygon([(0,-3),(3,-3),(3,3),(0,3)])
    cen=.8*np.pi/2; (xb,zb),(xt,zt),cv=c['parabrisa']; (vb,vz),(vt,vzt),vcv=c['vigia']; e=c['et']; s3=c.get('portas',5); B=c['colb']; soleira=c.get('soleira',.243); y_e=c.get('meia_cab',.62)
    # topo das portas: menor entre a linha do para-brisa e a do teto (e a do vidro traseiro)
    pbz=lambda x:zb+(zt-zb)*(xb-cv*y_e**2-c.get('col_a',.080)-x)/(xb-xt); viz=lambda x:vz+(vzt-vz)*(x-vb-vcv*y_e**2-c.get('col_c',.10))/(vt-vb); tet=lambda x:K['teto'](x)-c['abaula']*.30-c.get('calha',.028)
    ztop=lambda x:smin2(smin2(pbz(x),tet(x),c.get('canto_a',.05)),viz(x),c.get('canto_c',.05))+0*x
    cint=lambda x:K['capo'](x)-c['coroa']*.72**2
    sol=C.da_lateral(densa([(c['tras_x']+.10,.195),(c['nariz_x']-.12,.195)],.02,False)); s2=C.volta(ch,sol); base=Polygon(np.vstack([[[-3.5,s2[0,1]]],s2,[[3.5,s2[-1,1]],[3.5,cen],[-3.5,cen]]]))
    def arco(k,xe,r=c['ra']): a=np.radians(np.linspace(-20,200,90)); q=np.stack([xe+r*np.cos(a),np.maximum(c['rz']+r*np.sin(a),.12)],-1); q=np.vstack([q,[[xe-r,.12]],[[xe+r,.12]]]); return Polygon(C.volta(k,C.da_lateral(q))).buffer(0)
    ad,at=arco(ch,c['ed']),arco(ch,e)
    # capô
    borda=F(c['capo_frente'],60); lado=T(c['capo_lado'],70); lado=lado[lado[:,0]<borda[-1,0]-.004]; y0=c['capo_lado'][0][1]; x0=c['capo_lado'][0][0]
    capo=pol(ch,borda,lado[::-1],T([(x0,y0),(x0+cv*.17,y0*.64),(x0+cv*.32,y0*.28),(x0+cv*.36,0)],40))
    capo=big(capo.difference(Polygon(C.volta(ch,P3(*[C.volta_em('f',curva(p,60) if len(p)>2 else densa(p,.5,False)) for p in c['farol_pts']]))).buffer(.0)))
    # para-brisa
    bx=lambda y,d:xb-cv*y*y-d; w0=c.get('pb_base',.655); w1=c.get('pb_topo',.530)
    pb=pol(ch,T([(bx(0,.03),0),(bx(w0*.46,.03),w0*.46),(bx(w0*.88,.03),w0*.88),(bx(w0,.036),w0)],50),T([(bx(w0,.036),w0),((bx(w0,.036)+bx(w1,0)-(xb-xt))/2,(w0+w1)/2),(bx(w1,-.006)-(xb-xt),w1)],50),T([(xt-cv*w1**2+.03,w1-.025),(xt+.018-cv*.08,.30),(xt+.022,0)],40))
    # portas
    xa=xb-cv*y_e**2-c.get('col_a',.080)-.005+c.get('porta_ini',0); fr=c.get('porta_f',[(0,0),(-.023,-.155),(-.035,-.355),(-.035,-.535),(-.045,-.665)]); za=float(cint(xa))+.012
    pfr=[(xa+dx,za+dz) for dx,dz in fr]+[(xa+c.get('porta_pe',-.08),soleira)]; xs=np.linspace(xa,B-.0,60); topo=np.stack([xs,ztop(xs)],-1); topo[0]=(xa,max(za,min(topo[0,1],za+.02)))
    zB=float(ztop(np.array([B]))[0]); inc=c.get('colb_inc',.055); lb=[(B,zB),(B-inc*.8,1.2),(B-inc*1.2,1.0),(B-inc*1.3,.8),(B-inc*1.2,.5),(B-inc,soleira+.002)]; lb=[(x,min(z,zB-.0*i)) for i,(x,z) in enumerate(lb)]
    pd=pol(ch,C.da_lateral(topo),L(lb,70),LR([(lb[-1][0],soleira),(pfr[-1][0],soleira)]),L(pfr[::-1],50)); dc=c.get('porta_t_d',0)
    if s3>=4:
        fim=[(e+dx+dc*min(1,max(0,(z-.70)/.4)),z) for dx,z in c.get('porta_t_fim',[(-.02,1.18),(0,1.02),(.075,.88),(.215,.76),(.335,.62),(.39,.45),(.405,.30),(.435,.243)])]; xf=fim[0][0]+c.get('porta_t_topo',.035); xs=np.linspace(B,xf,50); tp=np.stack([xs,ztop(xs)],-1); fim=[q for q in fim if q[1]<tp[-1,1]-.10]; fim[-1]=(fim[-1][0],soleira)
        ptr=pol(ch,L(lb,70)[::-1],C.da_lateral(tp),L([tuple(tp[-1])]+fim,80),LR([fim[-1],(lb[-1][0],soleira)]))
    else: ptr=Polygon()
    # vidros laterais: desenho único, dividido pelas colunas
    D=c['dlo']; xs=np.linspace(xa-.012,D['fim'],70); zc=cint(xs)+D.get('folga',.022); zt_=ztop(xs)-D.get('moldura',.050); m=zt_>zc+.004; xs,zc,zt_=xs[m],zc[m],zt_[m]; fimz=D.get('ponta',[]) 
    dlo=Polygon(C.volta(ch,C.da_lateral(densa([*zip(xs,zt_)]+list(fimz)+[*zip(xs[::-1],zc[::-1])],.012,True,D.get('raio',.022))))).buffer(0); dlo=big(dlo)
    faixa=lambda x1,x2,i=0:pol(ch,LR([(x1,.85),(x1+i,1.60)]),LR([(x2+i,1.60),(x2,.85)])); lb_=c.get('larg_b',.112); xB=B-inc*1.1+lb_*.35
    colB=faixa(xB,xB-lb_,inc*.75); vd=dlo.difference(colB); 
    for (x1,x2,i) in D.get('quebras',[]): vd=vd.difference(faixa(x1,x2,i))
    vidros=[g for g in sorted(getattr(vd,'geoms',[vd]),key=lambda g:-g.centroid.x) if g.area>.004]
    # frente
    farol3=P3(*[C.volta_em('f',curva(p,60) if len(p)>2 else densa(p,.5,False)) for p in c['farol_pts']]); 
    tp3=F(c['pc_topo'],80); em=L(c['pc_emenda'],20); xe_=c['pc_emenda'][-1]
    pcf=pol('f',tp3,em,L([xe_,(c['ed']+c['ra']*.8,.40),(c['ed']+c['ra']*.8,.195)],20),F([(74,.195),(40,.185),(0,.182)],50)).difference(arco('f',c['ed'])).intersection(meia_t); pcf=big(pcf.difference(Polygon(C.volta('f',farol3)).buffer(0)))
    nx=c['nariz_x']; V_=lambda p:C.volta(ch,p); pcl=Polygon(np.vstack([V_(tp3),V_(em),V_(LR([xe_,(xe_[0]-.01,.10)])),[[3.45,-1.0],[3.45,cen]]])).buffer(0); farl=pol(ch,farol3); am_=np.radians(c['capo_frente'][-1][0]); an_=np.arctan2(tp3[:,1],tp3[:,0]-c['centro']['f'][0]); nariz=Polygon(np.vstack([V_(borda),V_(tp3[an_<=am_])[::-1]])).buffer(0).union(farl)
    # traseira
    lant3=P3(*[C.volta_em('t',curva(p,50) if len(p)>2 else densa(p,.5,False)) for p in c['lant_pts']]); lanl=Polygon(C.volta(ch,lant3)).buffer(0); tx=c['tras_x']
    base_t=R(c['tampa_base'],50)
    if c.get('tipo','hatch')=='hatch':
        RV=lambda p,n:C.da_ponta(curva(p,n),-1); tampa3=RV(c['tampa_yz'],110) if 'tampa_yz' in c else R(c['tampa'],110); tampa=pol('t',tampa3,base_t); tampal=pol(ch,tampa3,base_t,np.array([[tx-.6,.01,.4],[tx-1.,.3,.6],[tx-1.,.01,1.5]]),np.array([[tx-.03,0,1.42]])); vig=pol('t',*([RV(p,45) for p in c['vig_yz']] if 'vig_yz' in c else [R(p,45) for p in c['vig_pts']])); fundo_teto=tampa3[:1+int(np.argmin(np.abs(tampa3[:60,1]-c.get('teto_tras',.465))))][::-1]
    else:                                   # sedã / picape: tampa do porta-malas separada do vidro
        q=c['mala_lado']; tl=T(q,60); pf=C.de_cima([q[-1]])[0]; td=[p for p in c['tampa'] if p[1]<pf[2]-.045]; td=P3(pf[None],R([(float(np.degrees(np.arctan2(pf[1],abs(pf[0]-c['centro']['t'][0])))),pf[2]-.03)]+td,60)); rente=c.get('mala_rente'); q0=[(vb+rente+vcv*(q[0][1]*k_)**2,q[0][1]*k_) for k_ in (0,.3,.6,.85,1)] if rente is not None else [(q[0][0],0),(q[0][0]+.02,q[0][1]*.6),q[0]]; tl=T([q0[-1]]+list(q[1:]),60); td=td if rente is None else P3(pf[None],(lambda k_:(lambda z_:C.volta_em('t',np.stack([sp(k_,False)(z_),z_],-1)))(np.linspace(k_[0][0],k_[-1][0],70)))(sorted([(z,a_) for a_,z in c['tampa'] if z<pf[2]-.045]+[(pf[2]-.004,float(np.degrees(np.arctan2(pf[1],abs(pf[0]-c['centro']['t'][0]))))) ])[::-1])); tampa3=P3(T(q0,30),tl,td); tampa=pol('t',tampa3,base_t); tampal=pol(ch,tampa3,base_t,np.array([[tx-.6,.01,.4],[tx-1.,.3,.6],[tx-1.,.01,1.2]]))
        rv=lambda y,d:vb+vcv*y*y+d; v0=c.get('vg_base',.60); v1=c.get('vg_topo',.50); vig=pol(ch,T([(rv(0,.028),0),(rv(v0*.6,.028),v0*.6),(rv(v0,.032),v0)],40),T([(rv(v0,.032),v0),((rv(v0,.032)+rv(v1,0)+vt-vb)/2,(v0+v1)/2),(rv(v1,-.02)+vt-vb,v1)],40),T([(rv(v1,-.035)+vt-vb,v1-.02),(rv(.28,-.022)+vt-vb,.28),(rv(0,-.022)+vt-vb,0)],40)); fundo_teto=T([(vt+vcv*.24-.0,.48),(vt+.012+vcv*.08,.28),(vt+.012,0)],40)
    topo_pt=R(c['pt_topo'],80); em_t=L(c['pt_emenda'],12); xt_=c['pt_emenda'][-1]
    tpa=Polygon(C.volta('t',lant3)).buffer(0); sobe=[(a,z+.022*(1 if a<c['tampa_base'][0][0]-1 else 0)) for a,z in c['pt_topo']]; pct=big(pol('t',R(sobe,80),em_t,L([xt_,(e-c['ra']*.8,.40),(e-c['ra']*.8,.195)],20),R([(76,.195),(40,.188),(0,.186)],50)).difference(arco('t',e)).intersection(meia_t).difference(tampa).difference(tpa)); pctl=Polygon(np.vstack([V_(topo_pt),V_(em_t),V_(LR([xt_,(xt_[0]+.005,.10)])),[[-3.45,-1.0],[-3.45,cen]]])).buffer(0)
    # teto, para-lama, churrasqueira, lateral
    yt=c.get('teto_lado',.50); xr=float(fundo_teto[0][0]); teto=pol(ch,T([(bx(0,.03)-(xb-xt)+.03-.004,0),(xt-cv*.09-.012,.30),(xt-cv*yt**2-.012,yt-.018)],40),T([(xt-cv*yt**2-.012,yt-.018),(xt-.5,yt+.018),(xr+.55,yt+.012),(xr,float(fundo_teto[0][1]))],70),fundo_teto)
    frente_porta=pol(ch,L(pfr,50),LR([(pfr[-1][0],soleira),(pfr[-1][0],.10)]),np.array([[nx+.6,.3,-.3],[nx+.9,.05,.5],[nx+.6,.05,.95]]),T([(xb+.6,.02),(x0+cv*.36+.004,.02)],20),T([(x0+cv*.36+.004,.02),(x0+cv*.17+.004,y0*.64),(x0+.004,y0-.004)],30),T([(x0,y0),(xa+.065,y0+.015)],8))
    vigl=vig if c.get('tipo','hatch')!='hatch' else Polygon()
    cort=unary_union([capo,nariz,ad,at,farl,pcl,tampal,pctl,lanl,pb,teto,vigl]); para=frente_porta.intersection(base).difference(cort); corpo=base.difference(unary_union([cort,pd,ptr,dlo,frente_porta]))
    yk=min(w0,y0)-.004; churr=big(pol(ch,T([(x0+cv*.36+.004,0),(x0+cv*.17+.004,y0*.64),(x0+.004+cv*(y0**2-yk**2)*.5,yk)],40),T([(bx(yk,.030),yk),(bx(w0*.88,.03),w0*.88),(bx(w0*.46,.03),w0*.46),(bx(0,.03),0)],50)).difference(unary_union([capo,pb]))); yy=np.linspace(0,yk,40)
    fxa=dict(A=C.de_cima(np.stack([x0+cv*(.36-.74*yy**2/max(y0**2,.01)*y0**2)*1.0+.012,yy],-1)),B=C.de_cima(np.stack([xb-cv*yy**2-.040,yy],-1)))
    corpo=corpo.difference(churr.buffer(.002)); para=para.difference(churr.buffer(.0005)); tem=lambda g,p:min(g.geoms,key=lambda a:a.distance(Point(p))) if hasattr(g,'geoms') else g
    p_=para; para=big(para); corpo=corpo.union(p_.difference(para.buffer(-.002).buffer(.002)).buffer(.0004)); teto=big(teto); corpo=unary_union([g for g in getattr(corpo,'geoms',[corpo]) if g.area>.0025 and g.centroid.y<cen-.20 and g.centroid.x<xa+.05 and g.centroid.x>C.volta(ch,np.array(lant3))[:,0].min()-.02]); limpo=lambda g:big(g.buffer(-.002).buffer(.002))
    return C,dict(teto=teto,para=limpo(para),corpo=corpo.buffer(-.002).buffer(.002),churr=churr,lanl=lanl,base=base,ad=ad,at=at,capo=capo,pb=pb,pd=pd,ptr=ptr,dlo=dlo,vidros=vidros,farol3=farol3,farl=farl,pcf=pcf,pcl=pcl,tampa=tampa,tampal=tampal,lant3=lant3,vig=vig,pct=pct,pctl=pctl,colB=colB,fxa=fxa,boca=(np.vstack([np.abs(tampa3),np.abs(base_t)*[1,1,1]]) if c.get('tipo','hatch')=='hatch' else None),boca3=tampa3,base3=base_t)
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
        if tipo.startswith('q_'):
            copo_quadrado(M,o,eixo,R,R*.62,larg=cfg.get('copo_larg',1.)); m={'q_baixo':'bulbo','q_seta':'ambar','q_freio':'bulbo','q_re':'bulbo'}[tipo]; revolve(M,[[(.0085,-R*.60),(.0085,-R*.60+.024)],[(.0085*np.cos(t),-R*.60+.024+.010*np.sin(t)) for t in np.linspace(0,1.57,6)]],o,eixo,m,n=16)
            continue
        revolve(M,[[(r,k*r*r*.9-k*R*R*.9) for r in rr[::-1]]],o,eixo,'refletor',n=40)
        revolve(M,[[(R+.007,-.004),(R+.0065,-.0008),(R+.004,.0006),(R+.001,.0002),(R,-.002)]],o,eixo,'cromado' if ch=='f' else 'refletor',n=40)
        if tipo=='proj':
            revolve(M,[[(R*.72*np.cos(t),-R*.45+R*.55*np.sin(t)) for t in np.linspace(0,1.5707,10)]],o,eixo,'lente_grossa',n=36); revolve(M,[[(R*.86,-R*.5),(R*.86,-R*.12),(R*.80,-R*.06),(R*.73,-R*.10),(R*.72,-R*.5)]],o,eixo,'cromado',n=36)
        else:
            m={'baixo':'bulbo','seta':'ambar','freio':'bulbo','re':'bulbo'}[tipo]; h0=-k*R*R*.9
            revolve(M,[[(.0075,h0),(.0075,h0+.030)],[(.0075*np.cos(t),h0+.030+.009*np.sin(t)) for t in np.linspace(0,1.57,6)]],o,eixo,m,n=16)
            if tipo=='baixo': revolve(M,[[(.0125*np.cos(t),h0+.040+.008*np.sin(t)) for t in np.linspace(0,1.57,6)]],o,eixo,'cromado',n=20)
def roda(M,c,xe,tras=False):
    r=c['roda']; R,ar,lg=c['rz'],r['aro'],r['larg']/2; o=np.array([xe,c.get('bit_t' if tras else 'bit_f',c['bit']),c['rz']]); ex=(0,1,0); M.peca='roda_'+('t' if tras else 'f'); s=(R-ar)/.1137
    H=lambda q:[(ar+(a-.178)*s,b/.0875*lg) for a,b in q]
    lat=H([(.178,.064),(.184,.073),(.196,.0795),(.212,.0850),(.230,.0875),(.248,.0866),(.264,.0815),(.276,.0745),(.2835,.0670),(.2875,.0590),(.2895,.0500)])
    b=[-.05,-.034,-.026,-.0125,-.0045,.0045,.0125,.026,.034,.05]; top=[]; q=lambda h:R-.6*(h/.05)**2*.0016
    for i in range(len(b)-1):
        h0,h1=b[i]/.0875*lg,b[i+1]/.0875*lg
        if i%2==0: top+=[[(q(b[i]),h0),(q(0.5*(b[i]+b[i+1])),(h0+h1)/2),(q(b[i+1]),h1)]]
        else: top+=[[(q(b[i]),h0),(q(b[i])-.0075,h0+.0012)],[(q(b[i])-.0075,h0+.0012),(q(b[i])-.0075,h1-.0012)],[(q(b[i])-.0075,h1-.0012),(q(b[i+1]),h1)]]
    revolve(M,[[(a,-h) for a,h in lat]],o,ex,'pneu',n=96); revolve(M,top,o,ex,'banda',n=96,uvs=(1,1),vh=(-lg,lg)); revolve(M,[lat[::-1]],o,ex,'pneu_lado',n=96)
    # aro: talão, tambor
    revolve(M,[[(ar+.007,lg-.022),(ar+.0085,lg-.017),(ar+.006,lg-.0125),(ar,lg-.0118),(ar-.004,lg-.014),(ar-.006,lg-.020)],[(ar-.006,lg-.020),(ar-.012,lg-.045),(ar-.020,lg-.07),(ar-.020,-lg+.03),(ar-.006,-lg+.012)]][::1],o,(0,-1,0) if 0 else ex,'aro',n=96)
    revolve(M,[[(ar-.0265,-lg+.02),(ar-.0265,lg-.07)]],o,ex,'preto',n=48)
    # freio
    revolve(M,[[(.118,.012),(.118,.022)],[(.118,.022),(.062,.022)],[(.062,.022),(.060,.040),(.02,.042)]],o-np.array([0,.0,0]),ex,'disco' if not tras else 'tambor',n=64)
    if not tras: esculpe(M,lambda p:rmax(rmax(np.hypot(p[:,0]-o[0],p[:,2]-o[2])-.128,.066-np.hypot(p[:,0]-o[0],p[:,2]-o[2]),.008),np.maximum(np.abs(np.arctan2(p[:,2]-o[2],p[:,0]-o[0]-0)-2.6)*.1-.055,np.abs(p[:,1]-o[1]-c.get('pinca_y',.022))-.026),.006),o+[-.15,-.03,-.03],o+[.02,.06,.15],.007,'pinca')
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
    elif tipo=='aco':
        for k in range(n//2):
            for d_ in (-.17,.17): a=2*np.pi*k/(n//2)+np.pi/2+d_; J.append(Point(rf*.735*np.cos(a),rf*.735*np.sin(a)).buffer(rf*.092,14))
        def hh(x,y): q=rad(x,y)/rf; return hf-.030*(1-degrau((q-.80)/.16))+.020*np.exp(-((q-.55)/.16)**2)+.016*np.exp(-(q/.30)**6)
        relevo(M,Point(0,0).buffer(rf,64).difference(unary_union(J)),hh,o,B,r.get('mat','aco'),passo=.007,lado=.006,bisel=.002,borda=.005)
        for k in range(4): a=2*np.pi*(k+.5)/4; u=.050; q=o+np.array([u*np.cos(a),0,u*np.sin(a)]); h0=float(hh(np.array([u]),np.array([0.]))[0])-.004; revolve(M,[[(.0095,h0),(.0095,h0+.012)],[(.0095,h0+.012),(.001,h0+.0135)]],q,ex,'aco',n=6)
        h0=float(np.atleast_1d(hh(np.array([.0]),np.array([0.0])))[0]); revolve(M,[[(.036,h0-.012),(.035,h0+.010),(.032,h0+.015)],[(.032,h0+.015),(.001,h0+.0165)]],o,ex,'plastico',n=40)
    else:
        for k in range(n):                      # liga leve: raio duplo, janelas grandes
            a=2*np.pi*k/n+np.pi/2; w=np.pi/n; 
            for (e0,e1,ri,rs) in r['janelas']:
                pp=[]; pts=[(rf*rs,a+w*e0),(rf*rs,a+w*e1),(rf*ri,a+w*(e1*.93+e0*.07 if ri>.3 else (e0+e1)/2+.02)),(rf*ri,a+w*(e0*.93+e1*.07 if ri>.3 else (e0+e1)/2-.02))]
                for (ra,aa),(rb,ab) in zip(pts,pts[1:]+pts[:1]): pp+= [((ra+(rb-ra)*t)*np.cos(aa+(ab-aa)*t),(ra+(rb-ra)*t)*np.sin(aa+(ab-aa)*t)) for t in np.linspace(0,1,9)[:-1]]
                J.append(Polygon(pp).buffer(0).buffer(-.006).buffer(.006))
        J=unary_union(J); bo=J.boundary
        def hh(x,y): q=rad(x,y)/rf; d=np.minimum(shapely.distance(shapely.points(x,y),bo),.03); return hf-.030*(1-degrau((q-.10)/.9))+.012*np.exp(-(q/.22)**6)
        relevo(M,Point(0,0).buffer(rf,64).difference(J),hh,o,B,'aro',passo=.0045,lado=.032,bisel=.0025,mat_lado='aro_escuro',borda=.006)
        for k in range(r.get('paraf',4)):
            a=2*np.pi*(k+.5)/r.get('paraf',4); u=.050; q=o+np.array([u*np.cos(a),0,u*np.sin(a)]); h0=float(hh(np.array([u]),np.array([0.]))[0])-.006; revolve(M,[[(.0095,h0),(.0095,h0+.012)],[(.0095,h0+.012),(.001,h0+.0135)]],q,ex,'cromado',n=6)
    h0=float(np.atleast_1d(hh(np.array([.0]),np.array([0.0])))[0]); revolve(M,[[(.031,h0-.010),(.031,h0+.001)],[(.031*np.cos(t),h0+.001+.0035*np.sin(t)) for t in np.linspace(0,1.57,7)]],o,ex,'miolo',n=40)
def local(C,x,z,inc=0.):
    s=C.da_lateral([[x,z]])[0]; w=C.n(s[None])[0]; u=norm(np.array([np.cos(inc),0,np.sin(inc)])-w*np.dot([np.cos(inc),0,np.sin(inc)],w)); return s,np.stack([u,np.cross(w,u),w],0)
def macaneta(M,C,x,z,peca):
    M.peca=peca; s,B=local(C,x,z,-.02)
    def f(p):
        q=(p-s)@B.T; u,v,w=q[:,0],q[:,1],q[:,2]; ar=.0245-.55*u*u*1.6; e=np.stack([u,v,(w-ar)*1.0],-1); bar=caixa(e,(0,.001,0),(.088,.0125,.0062),.0058); p1=caixa(q,(.074,0,.004),(.014,.012,.014),.006); p2=caixa(q,(-.076,0,.004),(.012,.012,.014),.006); return suave_min(bar,np.minimum(p1,p2),.008)
    m=s; esculpe(M,f,m-[.11,.06,.05],m+[.11,.06,.05],.0052,C.c.get('mac_mat','pintura'))
def retrovisor(M,C):
    M.peca='retrovisor'; xr=C.c['parabrisa'][0][0]-.385+C.c.get('retro_dx',0); zr=float(C.k['capo'](xr))+.052; s=C.da_lateral([[xr+.05,zr-.030]])[0]; c0=np.array([xr,s[1]+.165,zr])
    def f(p):
        q=p-c0; u=q[:,0]+.18*q[:,1]; v=q[:,1]; w=q[:,2]+.06*v; g=(np.abs(u/.105)**2.4+np.abs(v/.103)**2.7+np.abs(w/.074)**2.7+1e-12)**(1/2.5)-1; g=g*.075; g=rmax(g,-(u+.012),.007)
        br=caixa((p-np.array([xr+.05,s[1]+.055,zr-.050])),(0,0,0),(.040,.075,.017),.014); return suave_min(g,br,.02)
    rc=C.c.get('retro',{}); mt0=rc.get('mat','pintura')
    if rc.get('caixa'):
        def f(p,_f=None):
            q=p-c0; b=caixa(np.stack([q[:,0]+.25*q[:,1],q[:,1],q[:,2]],-1),(-.004,-.004,0),(.036,.086,.055),.016); br=caixa(p-np.array([xr+.045,s[1]+.050,zr-.040]),(0,0,0),(.026,.060,.013),.010); return suave_min(rmax(b,-(q[:,0]+.25*q[:,1]+.026),.003),br,.014)
    ct=lambda p:np.maximum(c0[1]-.093-p[:,1],c0[2]-.057-p[:,2]); lo_,hi_=c0+[-.14,-.205,-.135],c0+[.16,.125,.105]
    if mt0=='plastico': esculpe(M,f,lo_,hi_,.0065,mt0)
    else: esculpe(M,lambda p:rmax(f(p),ct(p),.0015),lo_,hi_,.0055,mt0); esculpe(M,lambda p:rmax(f(p)+.0012,-ct(p)+.0006,.0015),lo_,hi_,.0065,'plastico')
    # espelho
    n=[-1,.18*-1*0-.18,0]; B=base(norm(np.array([-1.,-.18,0]))); o=c0+np.array([-.0125,.002,0]); pol=Polygon(oval(.088,.060,48,2.7)) if not C.c.get('retro',{}).get('caixa') else Polygon(oval(.072,.043,48,6)); o=o if not C.c.get('retro',{}).get('caixa') else c0+np.array([-.0225,.002,0]); relevo(M,pol,lambda x,y:0*x,o,B,'espelho',passo=.03,lado=.004,bisel=.001)
def _ate(pts,a):
    # corta a linha no ângulo a, com o ponto calculado: sem isso o painel fecha na diagonal
    z=float(np.interp(a,[p[0] for p in pts],[p[1] for p in pts])); return [p for p in pts if p[0]<a-.3]+[(a,z)]
def frente(M,C,c,r):
    F=lambda p,n=50:C.volta_em('f',curva(p,n)); E=lambda q:Polygon(C.volta('f',C.volta_em('f',q))).buffer(0); K=dict(M=M,passo=c.get('passo',.03))
    fr=c['frente_']; M.peca='parachoque_f'; tom=[E(densa(p,.6,True)) for p in fr['bocas']]; tom=[t.buffer(-.012).buffer(.012) for t in tom]; meias=[t if i else Polygon([(-0.0,-1),(2,-1),(2,1),(0,1)]).intersection(E(densa(fr['bocas'][0]+[(-a,z) for a,z in fr['bocas'][0][::-1]] if 0 else fr['bocas'][0],.6,True)).union(E(densa([(0,fr['bocas'][0][0][1]),(8,fr['bocas'][0][0][1]),(8,fr['bocas'][0][-1][1]),(0,fr['bocas'][0][-1][1])],.6,True)))) for i,t in enumerate(tom)]
    faixa=E(densa([(-1,.05),(89,.05),(89,fr['saia']),(-1,fr['saia'])],.8,True)); gp0=E(np.vstack([curva(fr['g_cima'],30),curva(fr['g_baixo'][::-1],30)])).intersection(Polygon([(0,-1),(2,-1),(2,1),(0,1)])); pc=r['pcf'].difference(unary_union(meias)).difference(gp0); painel(C,'f',pc.difference(faixa),mat='pintura',meio=True,linhas=[],**K); painel(C,'f',pc.intersection(faixa),mat='plastico',meio=True,vao=.0006,**K)
    bo_=[p for p in c['capo_frente']]; mk=Polygon(np.vstack([C.volta('f',F(bo_,50)),C.volta('f',F(_ate(c['pc_topo'],c['capo_frente'][-1][0]),50))[::-1]])).buffer(0); fa_=Polygon(C.volta('f',r['farol3'])).buffer(0); mk=mk.difference(unary_union([fa_,gp0,r['pcf'].buffer(.0005)])); mk=mk.union(Polygon([(-.03,mk.bounds[1]-1),(1e-5,mk.bounds[1]-1),(1e-5,mk.bounds[3]+1),(-.03,mk.bounds[3]+1)]).intersection(__import__('shapely.affinity',fromlist=['x']).scale(mk,-1,1,origin=(0,0)).buffer(1e-5))).buffer(-.006).buffer(.006).intersection(Polygon([(0,-2),(2.5,-2),(2.5,2),(0,2)]))
    painel(C,'f',mk,mat='pintura',meio=True,vao=.0009,**K)
    for i,t in enumerate(meias): painel(C,'f',t.buffer(.034) if i else t.buffer(.034).intersection(Polygon([(0,-1),(2,-1),(2,1),(0,1)])),mat='preto',fundo=.055,meio=(i==0),aba=.004,**K)
    for (ch_,z0_,z1_,am_,ex_,mt_) in c.get('laminas',[]):
        M.peca='parachoque_'+ch_; G=lambda q:Polygon(C.volta(ch_,C.volta_em(ch_,q))).buffer(0); painel(C,ch_,G(densa([(-1,z0_),(am_,z0_),(am_,z1_),(-1,z1_)],.6,True)).buffer(-.012).buffer(.012).intersection(Polygon([(0,-1),(2,-1),(2,1),(0,1)])).difference(Polygon(C.volta(ch_,C.da_lateral(np.stack([(c['ed'] if ch_=='f' else c['et'])+(c['ra']+.035)*np.cos(np.radians(np.linspace(-20,200,60))),np.maximum(c['rz']+(c['ra']+.035)*np.sin(np.radians(np.linspace(-20,200,60))),.12)],-1)))).buffer(0)),M,mt_,passo=.03,meio=True,vao=0,dobra=.014,aba=ex_,fundo=-ex_)
    M.peca='parachoque_f'
    # colmeia da entrada de baixo
    z0,z1=min(z for _,z in fr['bocas'][0]),max(z for _,z in fr['bocas'][0]); am=max(a for a,_ in fr['bocas'][0])
    for z in np.linspace(z0,z1,fr.get('filetes',4)+2)[1:-1]: q=F([(0,z),(am*.5,z),(am*.97,z)],24); q=q-C.n(q)*.020; varre(M,q,oval(.011,.0035,10,3),'plastico',tampas=False)
    for i,t in enumerate(meias[1:]):
        a,z=np.mean([p[0] for p in fr['bocas'][i+1]]),np.mean([p[1] for p in fr['bocas'][i+1]]); s=C.volta_em('f',[[a,z]])[0]; o=s+np.array([-.028,-.012,0]); revolve(M,[[(.040*np.cos(t),.010*np.sin(t)) for t in np.linspace(0,1.57,8)]],o,(1,.12,0),'lente',n=36); revolve(M,[[(.047,-.03),(.047,.004),(.044,.008),(.040,.006),(.040,-.004)]],o,(1,.12,0),'plastico',n=36); revolve(M,[[(q_,14*q_*q_-.026) for q_ in np.linspace(.038,.006,8)]],o,(1,.12,0),'refletor',n=32)
    # grade
    M.peca='grade'; gp=gp0.buffer(fr.get('g_folga',.010)).intersection(Polygon([(0,-1),(2,-1),(2,1),(0,1)])); painel(C,'f',gp,mat='preto',meio=True,fundo=.036,aba=.030,vao=0,**K)
    for z in fr['barras']: q=F([(0,z),(10,z-.0005),(fr['ga']+.4,z+fr.get('b_inc',-.004))],30); q=q-C.n(q)*.007; varre(M,q,oval(.010,fr.get('esp',.0055),12,2.6),fr['mat_barra'],tampas=False)
    M.peca='emblema_f'; s=C.volta_em('f',[[0,fr['emb'][0]]])[0]; emb_pend=(s,)
def emblema(M,c,o,eixo,R):
    """emblema próprio da montadora: anel com desenho em relevo"""
    B=base(eixo); o=np.array(o,float); nm=c.get('moldura',0)
    if nm:
        from shapely.geometry import Polygon as Pg; pg=lambda r:Pg([(r*np.cos(2*np.pi*(i+.5)/nm),r*np.sin(2*np.pi*(i+.5)/nm)) for i in range(nm)]); relevo(M,pg(R*1.05).difference(pg(R*.90)),lambda x,y:.0036+0*x,o,B,'cromado',passo=.02,lado=.012,bisel=.0012,borda=.004); relevo(M,pg(R*.92),lambda x,y:.0008+0*x,o,B,'preto_liso',passo=.03,lado=.008,bisel=.0003,borda=.01)
    else: revolve(M,[[(R,-.012),(R,.001),(R*.985,.0032),(R*.94,.0042),(R*.89,.0032),(R*.875,.0005)]],o,eixo,'cromado',n=56); revolve(M,[[(R*.88,.0002),(.0005,.0012)]],o,eixo,'preto_liso',n=48)
    for p in c['emblema']: relevo(M,Polygon(np.array(p)*R).buffer(-.0004),lambda x,y:.0042+0*x,o,B,'cromado',passo=.01,lado=.004,bisel=.0009,borda=.004)
def placa(M,o,eixo,tex='placa'):
    B=base(eixo); x=Polygon([(-.2,-.065),(.2,-.065),(.2,.065),(-.2,.065)]).buffer(-.012).buffer(.012); o=np.array(o,float); q=np.array([[-.2,-.065],[.2,-.065],[.2,.065],[-.2,.065]]); relevo(M,x,lambda a,b:0*a+.0015,o,B,'placa',passo=.05,lado=.002,bisel=.0008)
def limpador(M,C,a,b,sg=1):
    A=C.de_cima(curva([a,((a[0]+b[0])/2,(a[1]+b[1])/2),b],24)); n=C.n(A); A=A+n*.014; varre(M,A,oval(.0045,.0025,8,3),'plastico',cima=n); varre(M,A-n*.009,oval(.0016,.006,8,3),'borracha',cima=n)
cen_=.8*np.pi/2
def letreiro(M,C,txt,ch,ang,z,alt,mat='cromado',inv=False):
    from matplotlib.textpath import TextPath; from matplotlib.font_manager import FontProperties
    tp=TextPath((0,0),txt,size=alt*1.38,prop=FontProperties(fname=FONTE)); an=[Polygon(p) for p in tp.to_polygons() if len(p)>3]; an.sort(key=lambda a:-a.area); g=[]
    for a in an:
        a=a.buffer(0)
        for k,b in enumerate(g):
            if b.contains(a.representative_point()): g[k]=b.difference(a); break
        else: g.append(a)
    g=unary_union(g); x0,_,x1,_=g.bounds; s=C.volta_em(ch,[[abs(ang),z]])[0]*[1,np.sign(ang) if ang else 1,1]; n=C.n(s[None])[0]; B=base(n); 
    if B[0]@np.array([0,(-1 if ch=='t' else 1),0])<0: B=np.stack([-B[0],-B[1],B[2]])
    from shapely.affinity import translate; relevo(M,translate(g,-(x0+x1)/2,-alt/2).buffer(alt*.012),lambda a,b:0*a+.0032,s,B,mat,passo=.02,lado=.004,bisel=.0005,borda=.0011)
import os
FONTE=os.environ.get('FONTE_CARRO','/home/claude/atelie/fonte.ttf')
def acabamento(M,C,c,r):
    a=c.get('extra',{})
    for (a0,a1) in c.get('lant_tira',[]):
        M.peca='tampa' if a.get('tira_na_tampa') else 'carroceria'; g=Polygon(C.volta('t',r['lant3'])).buffer(.001).intersection(Polygon(C.volta('t',C.volta_em('t',densa([(a0,.3),(a1,.3),(a1,1.3),(a0,1.3)],2.,True)))).buffer(0)); painel(C,'t',g,M,'pintura',passo=.02,vao=0,dobra=.004,fundo=-.0025,aba=.006)
    for l_ in c.get('rasgos',[]):
        M.peca='carroceria'; g=Polygon(C.volta('l',C.da_lateral(np.array(l_)))).buffer(0); painel(C,'l',g,M,'preto',passo=.02,vao=0,dobra=.0012,fundo=-.0006,aba=.002)
    K=dict(M=M,passo=c.get('passo',.03)); ex_=c['et']
    if a.get('tanque'):                          # portinhola do tanque
        x,z,q=a['tanque']; M.peca='carroceria'; g=Polygon(C.volta('l',C.da_lateral(np.array(Point(x,z).buffer(q,32).exterior.coords)[:-1]))).buffer(0); an=g.buffer(.0016).difference(g.buffer(-.0016)); painel(C,'l',an,mat='preto',vao=0,dobra=.0003,fundo=-.0004,aba=.0005,**K)
    if a.get('escape') and c.get('escape_duplo'):
        y,z=a['escape']; M.peca='escapamento'; revolve(M,[[(.024,-.16),(.024,.0),(.0235,.002),(.0215,.002),(.021,0),(.021,-.10)]],(c['tras_x']+.035,y,z),(-1,0,-.06),'cromado',n=32)
    if a.get('refletor_t'):
        an_,z,w_,h_=a['refletor_t']; M.peca='parachoque_t'; g=Polygon(C.volta('t',C.volta_em('t',densa([(an_-w_,z-h_),(an_+w_,z-h_),(an_+w_,z+h_),(an_-w_,z+h_)],.4,True)))).buffer(-.004).buffer(.004); painel(C,'t',g,mat='lanterna',vao=0,dobra=.0015,fundo=-.0012,aba=.003,**K)
    if a.get('difusor'):
        z0,z1,am=a['difusor']; M.peca='parachoque_t'; g=Polygon(C.volta('t',C.volta_em('t',densa([(-1,z0),(am+3,z0),(am-2,z1),(-1,z1)],.5,True)))).buffer(-.012).buffer(.012).intersection(Polygon([(0,-2),(2,-2),(2,2),(0,2)])); painel(C,'t',g,mat='plastico',vao=0,dobra=.004,fundo=-.004,aba=.006,meio=True,**K)
    if a.get('barra_luz'):
        z0,z1,am=a['barra_luz']; M.peca='lanterna'; g=Polygon(C.volta('t',C.volta_em('t',densa([(-1,z0),(am,z0),(am,z1),(-1,z1)],.5,True)))).buffer(0).intersection(Polygon([(0,-2),(2,-2),(2,2),(0,2)])); painel(C,'t',g,mat='lanterna',vao=0,dobra=.002,fundo=-.0022,aba=.004,meio=True,**K)
    if a.get('brake3'):
        z,w_=a['brake3']; M.peca='tampa'; g=Polygon(C.volta('t',C.volta_em('t',densa([(-1,z-.007),(w_,z-.007),(w_,z+.007),(-1,z+.007)],.5,True)))).buffer(0).intersection(Polygon([(0,-2),(2,-2),(2,2),(0,2)])); painel(C,'t',g,mat='lanterna',vao=0,dobra=.0012,fundo=-.001,aba=.003,meio=True,**K)
    if a.get('pisca'):
        x,z=a['pisca']; M.peca='paralama'; g=Polygon(C.volta('l',C.da_lateral(oval(.022,.0095,28,2.6)+[x,z]))).buffer(0); painel(C,'l',g,mat='ambar',vao=0,dobra=.0015,fundo=-.002,aba=.003,**K)
    if a.get('antena'):
        x=a['antena']; M.peca='teto'; s=C.de_cima([[x,0.0]])[0]; revolve(M,[[(.014,0),(.012,.012),(.006,.018)]],s,(0,0,1),'plastico',n=20); d=norm(np.array([-.75,0,1.])); varre(M,np.array([s+d*.01,s+d*.2,s+d*.36]),oval(.0021,.0021,8),'plastico',cima=(0,1,0))
def aventura(M,C,c,r):
    """peças de SUV e picape, tudo desligado por padrão. Cada peça é cortada nas emendas e leva o nome da chapa em que está presa.
    c['abas']=dict(larg,soleira,sai,forma): moldura preta em volta da roda e faixa de baixo até a altura `soleira`; forma 'redonda' ou 'trapezio'
    c['chapas']=[dict(ch,pts,sai,mat,peca,centro,furos)]: chapa rente de qualquer contorno na ponta ('f','t', pts em ângulo e altura) ou no lado ('l', pts em x e z); furos: contornos vazados; centro=True quando encosta no meio do carro
    c['moldura_pb']=largura da moldura parafusada do para-brisa
    c['rack']=dict(x0,x1,y0,y1,alt,mat,dupla): barra do teto"""
    K=dict(M=M,passo=c.get('passo',.03)); a=c.get('abas'); meio_=Polygon([(0,-2),(2.5,-2),(2.5,2),(0,2)])
    if a:
        w,h,sai=a.get('larg',.055),a.get('soleira',.36),a.get('sai',.007); ra,rz=c['ra'],c['rz']; L=lambda q:Polygon(C.volta('l',C.da_lateral(np.array(q)))).buffer(0); g=[]
        for xe in (c['ed'],c['et']):
            t=np.radians(np.linspace(-20,200,90))
            if a.get('forma')=='trapezio': R=ra+w; q=densa([(xe+R*1.03,.17),(xe+R*1.03,rz+R*.18),(xe+R*.66,rz+R*.93),(xe+R*.52,rz+R),(xe-R*.52,rz+R),(xe-R*.66,rz+R*.93),(xe-R*1.03,rz+R*.18),(xe-R*1.03,.17)],.02,True,.035)
            else: q=np.stack([xe+(ra+w)*np.cos(t),np.maximum(rz+(ra+w)*np.sin(t),.17)],-1)
            g.append(L(q))
        x0,x1=c['et']+ra*.8,c['ed']-ra*.8; g.append(L(densa([(x0,.17),(x1,.17),(x1,h),(x0,h)],.02,True)))
        g=unary_union(g).buffer(-.012).buffer(.024).buffer(-.012).difference(unary_union([Polygon(C.volta('l',C.da_lateral(np.stack([xe+(ra-.002)*np.cos(t),np.maximum(rz+(ra-.002)*np.sin(t),.10)],-1)))).buffer(0) for xe in (c['ed'],c['et']) for t in (np.radians(np.linspace(-40,220,110)),)])).intersection(r['base'])
        for nome,p in (('porta_f',r['pd']),('porta_t',r['ptr']),('paralama',r['para']),('parachoque_f',r['pcl']),('parachoque_t',r['pctl'].difference(r['corpo'])),('carroceria',r['corpo'])):
            if p.is_empty: continue
            M.peca=nome; painel(C,'l',g.intersection(p.buffer(-.0005)).buffer(-.004).buffer(.004),mat=a.get('mat','plastico'),fundo=-sai,vao=0,dobra=.003,aba=sai+.015,**K)
    for p in c.get('chapas',[]):
        s=p.get('sai',.004); ch=p['ch']; M.peca=p.get('peca','carroceria' if ch=='l' else 'parachoque_'+ch)
        V=lambda q:Polygon(C.volta(ch,C.da_lateral(densa(q,.01,True)) if ch=='l' else C.volta_em(ch,densa([(-3. if p.get('centro') and x_==0 else x_,z_) for x_,z_ in q],.5,True)))).buffer(0)
        k=p.get('canto',.004); red=lambda g,k:g.buffer(-k).buffer(k) if k else g; g=red(V(p['pts']),k)
        for h in p.get('furos',[]): g=g.difference(red(V(h),p.get('canto_furo',k)))
        if p.get('centro'): g=g.intersection(meio_)
        painel(C,p['ch'],g,mat=p.get('mat','plastico'),vao=0,dobra=min(.002,abs(s)*.6),fundo=-s,aba=p.get('aba',abs(s)+.004),meio=bool(p.get('centro')),**K)
    if c.get('moldura_pb'):                      # moldura parafusada em volta do para-brisa
        w=c['moldura_pb']; M.peca='carroceria'; cen=.8*np.pi/2; pb=r['pb']; todo=pb.union(Polygon([(x,2*cen-y+(1e-4 if y<cen-1e-6 else 0)) for x,y in pb.exterior.coords]).buffer(1e-4)).buffer(.002).buffer(-.002); an=todo.buffer(w,join_style=1).difference(todo.buffer(.001)).intersection(Polygon([(-3,-2),(3,-2),(3,cen),(-3,cen)])); painel(C,'l',an,mat='plastico',vao=0,dobra=.002,fundo=-.004,aba=.009,meio=True,**K)
        li=np.array(todo.buffer(w*.5).exterior.coords); i0=int(np.argmax(li[:,1]*1.)); li=np.roll(li[:-1],-i0,0); li=li[li[:,1]<cen-.03]; dd=np.r_[0,np.cumsum(np.hypot(*np.diff(li,axis=0).T))]
        for u in np.linspace(.04,dd[-1]-.04,8):
            q=C.vai('l',np.array([[np.interp(u,dd,li[:,0]),np.interp(u,dd,li[:,1])]]))[0]
            if q[1]>.05: nn=C.n(q[None])[0]; revolve(M,[[(.0085*np.cos(t),.0035+.0035*np.sin(t)) for t in np.linspace(0,1.57,6)]],q,nn,'aro',n=14)
    k=c.get('rack')
    if k:
        M.peca='teto'; n=60; t=np.linspace(0,1,n); x=k['x0']+(k['x1']-k['x0'])*t; al=k.get('alt',.030); yy=np.interp(t,[0,.5,1],[k['y0'],k.get('ym',(k['y0']+k['y1'])/2+.006),k['y1']]); yy=np.poly1d(np.polyfit(t,yy,2))(t)
        sobe=degrau(np.minimum(t,1-t)/.045); mat=k.get('mat','plastico')
        for d in ((-.017,.017) if k.get('dupla') else (0.,)):
            q=C.de_cima(np.stack([x,yy+d*np.minimum(1,sobe+.25)],-1)); nn=C.n(q); varre(M,q+nn*(-.004+(al-.004)*sobe)[:,None],oval(.0085,.0070,12,2.6),mat,cima=nn)
        for u in k.get('pes',(.33,.67)):
            i=int(u*(n-1)); q=C.de_cima([[x[i],yy[i]]])[0]; nn=C.n(q[None])[0]; B=np.array([[1.,0,0],np.cross(nn,[1.,0,0]),nn]); from shapely.geometry import box; relevo(M,box(-.034,-.024 if k.get('dupla') else -.008,.034,.024 if k.get('dupla') else .008).buffer(.004),lambda a_,b_:0*a_+al-.015,q,B,mat,passo=.02,lado=al,bisel=.002)
def constroi(c=CFG,passo=.03):
    C,r=monta(c); M=Malha(); K=dict(M=M,passo=passo); ln=[]
    for v in c['vincos']: x=np.linspace(v['ini']-v['some']*.0,v['fim'],90); ln.append(C.volta('l',C.da_lateral(np.stack([x,sp(v['linha'])(x)],-1))))
    cap=[]
    for v in c['vincos_capo']: x=np.linspace(v['ini'],v['fim'],50); cap.append(C.volta('l',C.de_cima(np.stack([x,sp(v['linha'])(x)],-1))))
    for (a,b,ra,rb,_) in c['conchas']:
        for e in (.35,.60,.76,.88,.98,1.08,1.20,1.42): t=np.linspace(0,2*np.pi,72); ln.append(C.volta('l',C.da_lateral(np.stack([a+ra*e*np.cos(t),b+rb*e*np.sin(t)],-1))))
    M.peca='capo'; painel(C,'l',r['capo'],mat='pintura',meio=True,linhas=cap,**K); M.peca='teto'; painel(C,'l',r['teto'],mat='pintura',meio=True,**K); M.peca='paralama'; painel(C,'l',r['para'],mat='pintura',linhas=ln,**K); M.peca='carroceria'; painel(C,'l',r['corpo'],mat='pintura',linhas=ln,M=M,passo=c.get('passo_lat',.024))
    moldura=r['dlo'].buffer(.011); vb=unary_union(r['vidros'])
    fx=[Polygon(C.volta('l',C.da_lateral(densa([(x0,z-c.get('friso_larg',.021)),(x1,z-c.get('friso_larg',.021)),(x1,z+c.get('friso_larg',.021)),(x0,z+c.get('friso_larg',.021))],.012,True,.010)))).buffer(0) for x0,x1,z in c['friso']]
    for nome,g,i in (('porta_f',r['pd'],0),('porta_t',r['ptr'],1)):
        if g.is_empty: continue
        M.peca=nome; painel(C,'l',g.difference(moldura),mat='pintura',linhas=ln,**K); painel(C,'l',moldura.difference(vb.buffer(-.001)).intersection(g.buffer(-.0018)),mat='borracha',vao=0,dobra=.003,fundo=-.0006,aba=.004,**K)
        if i<len(fx): painel(C,'l',fx[i],mat='plastico',fundo=-.0085,vao=0,dobra=.004,aba=.010,**K)
    for k_,cc in enumerate(c['conchas']): macaneta(M,C,cc[0],cc[1],('porta_f','porta_t')[k_])
    M.peca='vidro'
    for i,v in enumerate(r['vidros']): M.peca='vidro_l%d'%i; painel(C,'l',v,mat='vidro',fundo=.004,aba=.001,**K)
    M.peca='parabrisa'; painel(C,'l',r['pb'],mat='vidro',meio=True,fundo=.0005,aba=.001,**K); painel(C,'l',r['pb'].difference(r['pb'].union(Polygon([(-3,cen_),(3,cen_),(3,cen_+.2),(-3,cen_+.2)]).buffer(.002)).buffer(-.030)),mat='serigrafia',vao=.002,fundo=.0025,aba=.001,meio=True,**K)
    M.peca='churrasqueira'; A,B_=r['fxa']['A'],r['fxa']['B']; ts=np.linspace(0,1,9); X=np.stack([A*(1-t)+B_*t-np.array([0,0,.006+.010*np.sin(np.pi*t)+.0012*np.cos(t*50)]) for t in ts]); m_,n_=X.shape[:2]; F_=grade(m_,n_,False); X=X.reshape(-1,3); N_=normais(X,F_); N_*=np.sign(N_[:,2:3]+1e-9); poe_ori(M,X,N_,F_,'plastico')
    xp=c['parabrisa'][0][0];  limpador(M,C,(xp-.075,-.52),(xp-.40,-.06)) if 0 else None; 
    frente(M,C,c,r); farol(M,C,'f',r['farol3'],c['farol']); farol(M,C,'t',r['lant3'],c['lanterna'])
    t=Polygon(C.volta('t',r['lant3'])).buffer(0); M.peca='tampa'; ht=c.get('tipo','hatch')=='hatch'; cv_='t' if ht else 'l'; borda_=Polygon([(.002,-3),(.002,3),(-.2,3),(-.2,-3)]) if ht else Polygon([(-4,cen_-.002),(4,cen_-.002),(4,cen_+.2),(-4,cen_+.2)]); vg=r['vig']
    painel(C,'t',(r['tampa'].difference(vg.buffer(.004)) if ht else r['tampa']).difference(t.buffer(.0005)),mat='pintura',meio=True,**dict(K,passo=c.get('passo_tampa',passo))); 
    M.peca='tampa' if ht else 'carroceria'; painel(C,cv_,vg.buffer(.004).difference(vg.union(borda_).buffer(-.002)),mat='borracha',meio=True,vao=.0,dobra=.0008,fundo=.0005,aba=.002,**K); M.peca='vidro_t'; painel(C,cv_,vg,mat='vidro',meio=True,fundo=.001,aba=.001,**K); painel(C,cv_,vg.difference(vg.union(borda_).buffer(-.022)),mat='serigrafia',vao=.002,meio=True,fundo=.003,aba=.001,**K)
    M.peca='parachoque_t'; fa=Polygon(C.volta('t',C.volta_em('t',densa([(-1,.05),(89,.05),(89,c.get('saia_t',.275)),(-1,c.get('saia_t',.275))],.8,True)))).buffer(0); painel(C,'t',r['pct'].difference(fa),mat='pintura',meio=True,**K); painel(C,'t',r['pct'].intersection(fa),mat='plastico',vao=.0006,meio=True,**K)
    # cascas de dentro: caixa de roda, assoalho, forro
    M.peca='chassi'
    for xe in (c['ed'],c['et']):
        R=c['ra']-.004; a=np.linspace(-.25,np.pi+.25,30); V=np.vstack([np.stack([xe+R*np.cos(a),0*a+y,c['rz']+R*np.sin(a)],-1) for y in (1.2,.70,.56,.50)]); V[:30,1]=np.minimum(C.da_lateral(np.stack([xe+(R)*np.cos(a),np.maximum(c['rz']+R*np.sin(a),.2)],-1))[:,1]-.012,1.2); N=np.vstack([np.stack([-np.cos(a),0*a,-np.sin(a)],-1)]*4); poe_ori(M,V,N,grade(4,30,False),'preto'); fa=np.vstack([[[xe,.50,c['rz']]],V[-30:]]); poe_ori(M,fa,np.tile([0,1.,0],(31,1)),np.stack([np.zeros(29,int),np.arange(1,30),np.arange(2,31)],-1),'preto')
    n_,t_,a_,b_,w_=c['nariz_x'],c['tras_x'],c['ed'],c['et'],float(c.k['planta'](0)) if hasattr(c,'k') else float(C.k['planta'](0)); e=[(n_-.16,.0),(n_-.16,.50),(a_+.40,w_-.13),(a_+.33,.50),(a_-.345,.50),(a_-.365,w_-.065),(b_+.355,w_-.065),(b_+.335,.50),(b_-.315,.50),(b_-.345,w_-.11),(t_+.15,.50),(t_+.13,0)]; relevo(M,Polygon(e),lambda x,y:0*x,(0,0,.205),np.array([[1.,0,0],[0,-1.,0],[0,0,-1.]])*[1,1,1] if 0 else np.array([[1.,0,0],[0,1.,0],[0,0,1.]]),'preto',passo=.3,lado=.02)
    retrovisor(M,C); roda(M,c,c['ed']); roda(M,c,c['et'],True)
    if c.get('interior',True):
        import interior; interior.monta(M,C,c,r)
    acabamento(M,C,c,r); aventura(M,C,c,r)
    if r.get('boca') is not None:
        import malas; malas.abre_boca(M,C,c,r)
        if c.get('interior',True): malas.monta(M,C,c,r)
    if r.get('boca') is None and c.get('tipo')=='sedan' and c.get('interior',True):
        import malas; malas.monta_sedan(M,C,c,r)
    M.espelha()
    if c.get('interior',True): interior.centro(M,C,c)
    if c.get('cofre',True):
        import cofre; cofre.monta(M,C,c)
    M.peca='limpador'; xp,cv_=c['parabrisa'][0][0],c['parabrisa'][2]; k_=c['pb_base'] if 'pb_base' in c else .655; [limpador(M,C,(xp-.050-cv_*a_*a_,a_),(xp-.105-cv_*b_*b_-abs(b_-a_)*.05,b_)) for a_,b_ in ((.02,k_*.86),(-k_*.92,-.10))]
    if c.get('extra',{}).get('escape') and not c.get('escape_duplo'): y,z=c['extra']['escape']; M.peca='escapamento'; revolve(M,[[(.024,-.16),(.024,.0),(.0235,.002),(.0215,.002),(.021,0),(.021,-.10)]],(c['tras_x']+.035,-y,z),(-1,0,-.06),'cromado',n=32)
    tr3=C.volta_em('t',[[0,c['placa_t']]])[0]; M.peca='placa_t'; placa(M,tr3+np.array([-.004-c.get('placa_t_dx',0),0,0]),C.n(tr3[None])[0]); f3=C.volta_em('f',[[0,c['placa_f']]])[0]; M.peca='placa_f'; placa(M,f3+np.array([.006+c.get('placa_f_dx',0),0,0]),(1,0,0))
    if c.get('placas_svg'):
        import plaquinha
        for i_ in plaquinha.do_svg(c['placas_svg']): M.peca='emblema_t'; plaquinha.poe_svg(M,C,i_,c.get('adesivo_x'))
    elif c.get('placas'):
        import plaquinha
        for i_ in c['placas']: M.peca='emblema_t'; plaquinha.poe(M,C,i_)
    else:
        for (txt,chn,an_,z,alt) in c.get('letras',[]): M.peca='emblema_'+chn; letreiro(M,C,txt,chn,an_,z,alt)
    if c['frente_'].get('emb_y'): M.peca='emblema_f'; s=C.da_ponta([[c['frente_']['emb_y'],c['frente_']['emb'][0]]],1)[0]; emblema(M,c,s+np.array([.002,0,0]),(1,0,.04),c['frente_']['emb'][1])
    if not c['frente_'].get('emb_y'): M.peca='emblema_f'; s=C.volta_em('f',[[0,c['frente_']['emb'][0]]])[0]; emblema(M,c,s+np.array([.013,0,0]),(1,0,.10),c['frente_']['emb'][1])
    M.peca='emblema_t'; e3=C.volta_em('t',[[0,c['emb_t'][0]]])[0]; emblema(M,c,e3-np.array([.002,0,0]),C.n(e3[None])[0],c['emb_t'][1])
    return C,r,M
def _mapa(r,arq):
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as pl
    fg,ax=pl.subplots(figsize=(16,8))
    for n,cor in [(n,k) for n,k in zip(['teto','para','corpo','churr','lanl','capo','pb','pd','ptr','farl','pcl','tampal','pctl'],pl.cm.tab20.colors) if not r[n].is_empty]:
        for q in (r[n].geoms if hasattr(r[n],'geoms') else [r[n]]): ax.fill(*q.exterior.xy,color=cor,alpha=.5); ax.text(q.centroid.x,q.centroid.y,n)
    ax.set_xlim(-3,3); ax.set_ylim(-.6,1.3); pl.savefig(arq,dpi=60,bbox_inches='tight')
if __name__=='__main__':
    import time; t=time.time(); C,r,M=constroi(); _mapa(r,'/tmp/reg.png'); v,n,uv,f,m=M.junta(); u=sorted(set(m)); np.savez('/tmp/carro.npz',v=v,n=n,uv=uv,f=f,m=np.array([u.index(a) for a in m]),nomes=np.array(u),p=np.array(M.p)); print('tri',len(f),'t',round(time.time()-t,1),v.min(0),v.max(0))
