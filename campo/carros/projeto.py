# Do catálogo (silhueta em mm) para um projeto de carro: deforma o molde da época pelas linhas mestras
import json, copy, re, numpy as np
from scipy.interpolate import PchipInterpolator
from casca import Casca, sp
from carros import CARROS, de, LIGA
CAT={a['id']:a for a in (lambda c:c if isinstance(c,list) else c['carros'])(json.load(open('/home/claude/campo-repo/campo/carros/catalogo/carros.json')))}
MONT={(''.join(ch for ch in __import__('unicodedata').normalize('NFD',a.get('id',a['nome'])).lower() if ch.isalnum() or ch=='-')):a for a in (lambda m:m if isinstance(m,list) else (m.get('montadoras') if isinstance(m.get('montadoras'),list) else list(m.values())))(json.load(open('/home/claude/campo-repo/campo/carros/catalogo/montadoras.json')))}
MOLDE={'tor-caixote':'quadrado','fiasco-um':'quadrado','171':'quadrado','recruta':'quadrado','chaveco':'quadsedan','taruma':'quadsedan','turmalina':'quadsedan','bate-volta':'quadsedan','vice-rei':'quadsedan','santinho':'quadsedan','minuano':'quadsedan','turmalina-seis-bocas':'quadsedan',
 'grisalho':'sedan','cidadao':'sedan','espigao':'sedan','48x':'sedan'}
def warp(a,b,passo=.02):
    """função monótona que leva os marcos a -> b"""
    p=sorted(zip(a,b)); A=[p[0][0]];B=[p[0][1]]
    for x,y in p[1:]:
        if x-A[-1]>passo and y-B[-1]>passo*.6: A.append(x);B.append(y)
    f=PchipInterpolator(A,B); s0=(B[1]-B[0])/(A[1]-A[0]); s1=(B[-1]-B[-2])/(A[-1]-A[-2]); a0,a1,b0,b1=A[0],A[-1],B[0],B[-1]
    return lambda t:np.where(t<a0,b0+(t-a0)*s0,np.where(t>a1,b1+(t-a1)*s1,f(np.clip(t,a0,a1))))
import os
from especiais import ESP
BIT=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'bitolas.json'))); SVG='/home/claude/campo-repo/campo/marca/placas'
# silhueta própria: deslocamentos em metros da linha do vidro (coluna A, coluna B, fim) e do capô (100, 400 e 700 mm do bico), medidos pelo Catálogo em pedidos/quatro-iguais.md
SIL={'tor-terceirao':dict(cinta=(0,-.028,-.042),capo=(.005,-.024,-.022),dlo=dict(fim=-1.050,ponta=[(-1.135,1.180),(-1.195,1.035)],quebras=[(.41,.387,0),(-.850,-.873,-.012)])),
 'druida':dict(cinta=(-.007,-.031,-.018),capo=(-.028,-.015,.010),dlo=dict(fim=-.850,ponta=[(-.915,1.165),(-.945,1.055)],quebras=[(.50,.477,0)])),
 '421':dict(cinta=(-.010,-.002,.034),capo=(.004,.010,.011))}
def _silhueta(c,id_):
    k=SIL.get(id_)
    if not k: return
    n=c['nariz_x']; xa=c['parabrisa'][0][0]-.12; f=k.get('dlo',{}).get('fim',-1.0); X=np.array([c['tras_x']-.05,c['tras_x']+.10,f-.10,f,c['colb'],xa,n-.70,n-.40,n-.10,n+.05]); D=np.array([0,0,k['cinta'][2],k['cinta'][2],k['cinta'][1],k['cinta'][0],k['capo'][2],k['capo'][1],k['capo'][0],k['capo'][0]*.5]); g=PchipInterpolator(X,D)
    xs=np.linspace(min(x for x,_ in c['curvas']['capo']),max(x for x,_ in c['curvas']['capo']),31); a=np.array(sorted(c['curvas']['capo'])); z=PchipInterpolator(a[:,0],a[:,1])(xs); c['curvas']['capo']=[(float(x),float(v+g(np.clip(x,X[0],X[-1])))) for x,v in zip(xs,z)]
def projeta(id_,molde=None,**mais):
    q=CAT[id_]; t=copy.deepcopy(CARROS[molde or MOLDE.get(id_,'hatch')]); m=q['medidas_mm']; s=q['silhueta']; wb=m['entre_eixos']/1000; X=lambda k:s[k]['x']/1000+wb/2; Z=lambda k:s[k]['z']/1000
    W=m['largura']/1000; H=m['altura']/1000; Ct=Casca(t); kt=Ct.k; (xb,zb),(xt,zt),cv=t['parabrisa']; (vb,vz),(vt,vzt),vcv=t['vigia']; teto_t=max(z for _,z in t['curvas']['teto']); xp=[x for x,z in t['curvas']['teto'] if z==teto_t][0]
    nx=wb/2+m['balanco_diant']/1000; tx=-wb/2-m['balanco_tras']/1000; ky=(W/2)/float(kt['planta'](0)); hz=H-.004
    wx=warp([t['tras_x'],vb,t['et'],vt,xp,xt,xb,t['ed'],t['nariz_x']],[tx,X('base_vidro_tras'),-wb/2,X('topo_vidro_tras'),X('teto_mais_alto'),X('topo_parabrisa'),X('base_parabrisa'),wb/2,nx]); wx_=lambda v:float(wx(v))
    r=(q.get('raio_roda_mm') or 295)/1000; sol=max(.15,m.get('altura_solo',150)/1000+.035); nzt=float(kt['capo'](t['nariz_x']-.06)); nz=Z('ponta_capo')
    zf=warp([0,.195,t['pc_topo'][0][1],nzt,zb,teto_t],[0,sol,min(Z('topo_parachoque_diant'),nz-.05) if t['pc_topo'][0][1]<nzt-.05 else nz-.012,nz,Z('base_parabrisa'),hz],.012)
    zr=warp([0,.195,t['pt_topo'][0][1],vz,teto_t],[0,sol,Z('topo_parachoque_tras'),Z('base_vidro_tras'),hz],.012)
    mist=lambda x:float(np.clip((x/ (t['ed'])+.6)/1.2,0,1)); wz=lambda x,z:float(zf(z))*mist(x)+float(zr(z))*(1-mist(x))
    P=lambda l:[(wx_(x),wz(x,z)) for x,z in l]; L=lambda l:[(wx_(x),y*ky) for x,y in l]; c=copy.deepcopy(t)
    c.update(ed=wb/2,et=-wb/2,rz=r,ra=r+(t['ra']-t['rz']),nariz_x=nx,tras_x=tx,bit=W/2-(float(kt['planta'](0))-t['bit']),colb=X('coluna_b')+.03)
    ce=dict(f=(wx_(t['centro']['f'][0]),0,.5),t=(wx_(t['centro']['t'][0]),0,min(.6,Z('base_vidro_tras')-.3))); c['centro']=ce; kz=hz/teto_t
    c['parabrisa']=((X('base_parabrisa'),Z('base_parabrisa')),(X('topo_parabrisa'),float(zf(zt)) if abs(Z('topo_parabrisa')-float(zf(zt)))>.05 else Z('topo_parabrisa')),cv/ky)
    c['vigia']=((X('base_vidro_tras'),Z('base_vidro_tras')),(X('topo_vidro_tras'),Z('topo_vidro_tras')),vcv/ky); c['piso']=min(Z('base_parabrisa'),Z('base_vidro_tras'))-(min(zb,vz)-t.get('piso',.93))
    c['meia_cab']=t.get('meia_cab',.62)*ky; c['pb_base']=t.get('pb_base',.655)*ky; c['pb_topo']=t.get('pb_topo',.53)*ky; c['teto_lado']=t.get('teto_lado',.5)*ky; c['teto_tras']=t.get('teto_tras',.465)*ky; c['vg_base']=t.get('vg_base',.6)*ky; c['vg_topo']=t.get('vg_topo',.5)*ky
    k=t['curvas']; dt=lambda x:hz-teto_t
    c['curvas']=dict(planta=[(wx_(x),y*ky) for x,y in k['planta']],perfil=[(wz(0,z),y) for z,y in k['perfil']],frente=[(float(zf(z)),wx_(x)) for z,x in k['frente']],tras=[(float(zr(z)),wx_(x)) for z,x in k['tras']],
      capo=[(wx_(x),wz(x,z)) for x,z in k['capo']],cabine=[(wx_(x),y*ky) for x,y in k['cabine']],teto=[(wx_(x),z*kz) for x,z in k['teto']])
    from scipy.interpolate import UnivariateSpline
    for a_,tol in (('capo',.0016),('teto',.0014),('cabine',.0016),('planta',.0012)):      # alisa: reflexo sem ondinha
        q_=np.array(sorted(c['curvas'][a_])); w_=np.ones(len(q_)); u_=UnivariateSpline(q_[:,0],q_[:,1],w=w_,k=min(4,len(q_)-1),s=len(q_)*tol**2); g_=np.linspace(q_[0,0],q_[-1,0],15); c['curvas'][a_]=[(float(x),float(u_(x))) for x in g_]
    if t.get('tipo','hatch')=='hatch':              # traseira do hatch: a chapa sobe até a base do vidro
        vz_=Z('base_vidro_tras'); c['curvas']['capo']=[(x,max(z,z+(vz_+.016-z)*min(1,max(0,(-wb/2-.06-x)/.22)))) for x,z in c['curvas']['capo']]
    # cabine alta demais ou baixa demais: recalcula a queda para manter a largura do teto
    ht,hc=teto_t-.95,hz-.95; f_=ht/max(hc,.2); c['queda']=(t['queda'][0]*f_,t['queda'][1]*f_*f_)
    c['curvas']['cabine']=[(x,y+.0) for x,y in c['curvas']['cabine']]; _silhueta(c,id_)
    Lx=lambda v:dict(v,linha=[(wx_(x),wz(x,z)) for x,z in v['linha']],ini=wx_(v['ini']),fim=wx_(v['fim'])); c['vincos']=[Lx(v) for v in t['vincos']]; c['calhas']=[Lx(v) for v in t['calhas']]; c['vincos_capo']=[dict(v,linha=L(v['linha']),ini=wx_(v['ini']),fim=wx_(v['fim'])) for v in t['vincos_capo']]
    p5=q['portas'] in (4,5); c['portas']=5 if p5 else 3; lb=.03
    zm=lambda x:float(wz(0,.80)); c['conchas']=[(c['colb']+.075,wz(0,t['conchas'][0][1]))+tuple(t['conchas'][0][2:])]
    if p5: c['conchas'].append((c['et']+(.32 if t.get('tipo')!='sedan' else .29),wz(-.9,t['conchas'][-1][1]))+tuple(t['conchas'][0][2:]))
    if t['friso']: zfr=wz(0,t['friso'][0][2]); xa=c['parabrisa'][0][0]-.25; c['friso']=[(c['colb']-.02,xa+.02,zfr)]+([(c['et']+.45,c['colb']-.115,zfr+.004)] if p5 else [])
    d=t['dlo']; c['dlo']=dict(d,fim=wx_(d['fim']),ponta=P(d['ponta']),quebras=[(wx_(a),wx_(a)-(a-b),i) for a,b,i in d['quebras']] if p5 and t.get('portas',5)>=4 else [])
    if p5 and t.get('portas',5)<4: c['dlo']['quebras']=[(c['et']+.24,c['et']+.215,-.01)]
    c['capo_lado']=L(t['capo_lado']); c['saia_t']=float(zr(t.get('saia_t',.275))); c['pc_emenda']=P(t['pc_emenda']); c['pt_emenda']=P(t['pt_emenda'])
    if 'mala_lado' in t: c['mala_lado']=L(t['mala_lado'])
    for a in ('tampa_yz',): 
        if a in t: c[a]=[(y*ky,float(zr(z))) for y,z in t[a]]
    if 'vig_yz' in t: c['vig_yz']=[[(y*ky,float(zr(z))) for y,z in l] for l in t['vig_yz']]
    # desenhos enrolados nas pontas: passa pelo 3D do molde
    def A(ch,l,lim=None,cx=None):
        l=[tuple(map(float,p)) for p in l]; p3=Ct.volta_em(ch,l); o=[]
        for (a,z),p in zip(l,p3):
            y=p[1]*ky; z2=float((zf if ch=='f' else zr)(z)); 
            if lim: (y0,y1,u0,u1),(v0,v1,w0,w1)=lim; y=v0+(p[1]-y0)/(y1-y0)*(v1-v0); z2=w0+(z-u0)/(u1-u0)*(w1-w0)
            x=wx_(p[0]); an=np.degrees(np.arctan2(y,abs(x-ce[ch][0]))); o.append((an if a>=0 else -an,z2))
        return o
    def limites(ch,pts,li):
        if not li: return None
        l=[p for g in pts for p in g]; p3=Ct.volta_em(ch,l); y0,y1=p3[:,1].min(),p3[:,1].max(); u0,u1=min(z for _,z in l),max(z for _,z in l); teto_y=W/2*(.955 if ch=='f' else .975); v0,v1,w0,w1=li['y_dentro']/1000,min(li['y_fora']/1000,teto_y),li['z_baixo']/1000,li['z_alto']/1000
        if ch=='f': w1=min(w1,nz+.035); w0=max(w0,min(Z('topo_parachoque_diant')-.02,w1-.09)) if t['pc_topo'][0][1]<nzt-.05 else w0
        return (y0,y1,u0,u1),(v0,v1,w0,w1)
    lf=limites('f',t['farol_pts'],q['frente']['farol'].get('limites_mm') if mais.get('usa_farol',True) else None); lt=limites('t',t['lant_pts'],q['traseira']['lanterna'].get('limites_mm') if mais.get('usa_lant',True) else None)
    c['farol_pts']=[A('f',g,lf) for g in t['farol_pts']]; c['lant_pts']=[A('t',g,lt) for g in t['lant_pts']]
    for a in ('capo_frente','pc_topo'): c[a]=A('f',t[a])
    for a in ('tampa','tampa_base','pt_topo'): c[a]=A('t',t[a])
    if 'vig_pts' in t: c['vig_pts']=[A('t',g) for g in t['vig_pts']]
    if str(molde or MOLDE.get(id_,'')).startswith('quad') and lf: am=max(p[0] for g in c['farol_pts'] for p in g)+.05; k0=am/c['capo_frente'][-1][0]; c['capo_frente']=[(a*k0,z) for a,z in c['capo_frente']]
    esc=lambda lim,z:(lim[1][3]-lim[1][2])/(lim[0][3]-lim[0][2]) if lim else 1.
    def copos(ch,co,lim): 
        o=[]
        for a,z,R,rec,tp in co: (a2,z2),=A(ch,[(a,z)],lim); k_=min(1.25,max(.55,esc(lim,z))); o.append((a2,z2,R*k_,rec*k_,tp))
        return o
    c['farol']=dict(t['farol'],copos=copos('f',t['farol']['copos'],lf)); L2=t['lanterna']; zz=lambda z:(lt[1][2]+(z-lt[0][2])/(lt[0][3]-lt[0][2])*(lt[1][3]-lt[1][2])) if lt else float(zr(z)); c['lanterna']=dict(L2,copos=copos('t',L2['copos'],lt),faixas=[(zz(a),zz(b),mt) for a,b,mt in L2['faixas']])
    f=t['frente_']; f2=dict(f); f2['bocas']=[A('f',b) for b in f['bocas']]; f2['saia']=float(zf(f['saia'])); ga=min(p[0] for g in c['farol_pts'] for p in g)-1.2 if lf else A('f',[(f['ga'],.65)])[0][0]
    g_=q['frente'].get('grade',{}).get('limites_mm') if mais.get('usa_grade',True) else None; zg=lambda z:float(zf(z))
    if g_ and g_.get('z_alto',0)-g_.get('z_baixo',0)>40:
        z0,z1=g_['z_baixo']/1000,min(g_['z_alto']/1000,nz-.012); u0=min(z for _,z in f['g_baixo']); u1=max(z for _,z in f['g_cima']); zg=lambda z:z0+(z-u0)/(u1-u0)*(z1-z0)
    ka=ga/f['ga']; f2['g_cima']=[(a*ka,zg(z)) for a,z in f['g_cima']]; f2['g_baixo']=[(a*ka,zg(z)) for a,z in f['g_baixo']]; f2['ga']=ga; f2['barras']=[zg(z) for z in f['barras']]; f2['emb']=(zg(f['emb'][0]),f['emb'][1]); c['frente_']=f2
    c['laminas']=[(ch,float((zf if ch=='f' else zr)(a)),float((zf if ch=='f' else zr)(b)),am,ex,mt) for ch,a,b,am,ex,mt in t.get('laminas',[])]
    c['placa_t']=float(zr(t['placa_t'])); c['placa_f']=float(zf(t['placa_f'])); c['emb_t']=(float(zr(t['emb_t'][0])),t['emb_t'][1])
    e=t.get('extra',{}); e2=dict(e)
    if 'tanque' in e: x,z,R=e['tanque']; e2['tanque']=(wx_(x),wz(x,z),R)
    if 'escape' in e: e2['escape']=(e['escape'][0]*ky,max(.2,float(zr(e['escape'][1]))))
    if 'pisca' in e: e2['pisca']=(wx_(e['pisca'][0]),wz(1.,e['pisca'][1]))
    if 'antena' in e: e2['antena']=wx_(e['antena'])
    for a in ('difusor','barra_luz'):
        if a in e: z0,z1,am=e[a]; e2[a]=(float(zr(z0)),float(zr(z1)),A('t',[(am,(z0+z1)/2)])[0][0])
    if 'brake3' in e: e2['brake3']=(float(zr(e['brake3'][0])),e['brake3'][1])
    if 'refletor_t' in e: a_,z,w_,h_=e['refletor_t']; (a2,z2),=A('t',[(a_,z)]); e2['refletor_t']=(a2,z2,w_,h_)
    c['extra']=e2
    nome=q['nome'].upper(); c['letras']=[(nome if len(nome)<13 else nome.split()[-1],'t',(A('t',[(30,.8)])[0][0] if t.get('letras') and t['letras'][-1][2] else 0),float(zr(t['letras'][-1][3])) if t.get('letras') else Z('base_vidro_tras')-.08,.017)]
    # interior: acompanha para-brisa, cintura e largura
    pn=t['painel'] if 'painel' in t else {}; b0=dict(x=.60,z=.965,y=.665,yv=.345); b0.update(pn); c['painel']=dict(b0,x=c['parabrisa'][0][0]-(xb-b0['x']),z=Z('base_parabrisa')-(zb-b0['z']),y=b0['y']*ky,yv=b0['yv']*ky)
    c['xbanco']=c['painel']['x']-(b0['x']-t.get('xbanco',-.13)); c['xbanco_t']=max(c['xbanco']-.80,min(wx_(t.get('xbanco_t',-.94)),c['xbanco']-.72)); c['piso_int']=sol+.02
    # rodas
    ar=q.get('aro',14)*.0127; mp=re.match(r'(\d+)/(\d+)',str(q.get('pneu',''))); lg=(int(mp[1]) if mp else 175)/1000; c['roda']=dict(t['roda'],aro=ar,larg=lg)
    em=MONT.get(q['montadora'],{}).get('emblema',{}); 
    if isinstance(em,dict) and em.get('poligonos'): c['emblema']=[[(x*.9,y*.9) for x,y in p] for p in em['poligonos']]
    if not str(molde or MOLDE.get(id_,'hatch')).startswith('quad') and (molde or MOLDE.get(id_,'hatch'))=='hatch':      # para-choque sobe até a base do farol e da grade
        lo=c['farol_pts'][0]; gb=c['frente_']['g_baixo']; fim=c['pc_topo'][-1]; c['pc_topo']=[(0.,gb[0][1]+.004),(gb[-1][0]*.55,gb[1][1]+.004),(gb[-1][0]+.5,gb[-1][1]+.005)]+[(a,z+.012) for a,z in lo[1:] if gb[-1][0]+3<a<fim[0]-3]+[(fim[0],max(fim[1],[z for a,z in lo if a<fim[0]+4][-1]+.006))]; c['pc_emenda']=[(c['pc_emenda'][0][0],c['pc_topo'][-1][1])]+c['pc_emenda'][1:]
    c['pt_emenda']=[(c['pt_emenda'][0][0],c['pt_topo'][-1][1]),(c['pt_emenda'][-1][0],c['pt_topo'][-1][1]-.03)]
    if q['montadora']=='doppelganger': c['moldura']=8
    esp_=ESP.get(id_); 
    if esp_: c=esp_(c,q,dict(X=X,Z=Z,wb=wb,W=W,ang=lambda ch,y,z:float(np.degrees(np.arctan2(y,abs(Casca(c).da_ponta([[y,z]],1 if ch=='f' else -1)[0][0]-c['centro'][ch][0]))))))
    if SIL.get(id_,{}).get('dlo'): c['dlo'].update(SIL[id_]['dlo'])
    c.setdefault('placa_f_dx',.012)      # suporte da placa: sem ele a chapa curva engole a borda de baixo
    b_=BIT.get(id_); 
    if b_: c['bit_f'],c['bit_t']=b_[0]/2000,b_[1]/2000        # bitola da ficha, no limite do que cabe na caixa de roda
    if 'placas_svg' not in c and os.path.exists(f'{SVG}/{id_}.svg'): c['placas_svg']=id_
    if id_=='racha': c['placas_dy']=-.055
    c['cor']=q['cores'][0]['hex']; c['nome']=q['nome']; c['id']=c['id_']=id_; return de(c,**{a:v for a,v in mais.items() if not a.startswith('usa_')})
