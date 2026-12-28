"""Ficha de acabamento em código, um carro por função. Mesmo contrato de especiais.py: f(c,q,g) -> c, reunidas em ESP.
Só entra em ESP o carro que foi olhado de frente, de trás, de lado e de três quartos."""
import sys,numpy as np
from casca import Casca,sp
import picape; picape.liga()          # só age em quem tem c['cacamba']
import asa; asa.liga()                # só age em quem tem c['asa']

# ---------- ferramentas ----------
def refaz(q):
    """projeta duas vezes, com marcos separados: embaixo mandam os eixos e os para-choques; em cima, os vidros e o teto.
    Com um marco só em x, vidro traseiro inclinado entorta o para-lama e o teto."""
    P=sys.modules['projeto']; i=q['id']; W0=P.warp; e=P.ESP.pop(i,None)
    def usa(idx):
        def w(a,b,passo=.02): return W0([a[k] for k in idx],[b[k] for k in idx],passo) if len(a)==9 else W0(a,b,passo)
        P.warp=w
        try: return P.projeta(i)
        finally: P.warp=W0
    try: baixo,cima=usa([0,2,7,8]),usa([0,1,3,4,5,6,8])
    finally:
        if e: P.ESP[i]=e
    c=baixo
    for k in ('teto','cabine','capo'): c['curvas'][k]=cima['curvas'][k]
    for k in ('dlo','piso','queda','capo_lado','vincos_capo','calhas'): c[k]=cima[k]
    return c
def ang(c,ch):
    """(y,z) em metros na ponta do carro -> (ângulo, altura) do desenho enrolado"""
    C=Casca(c); s=1 if ch=='f' else -1; x0=c['centro'][ch][0]
    def f(y,z): p=C.da_ponta([[abs(y),z]],s)[0]; a=float(np.degrees(np.arctan2(p[1],abs(p[0]-x0)))); return a if y>=0 else -a
    return f
def enrola(c,ch,l):
    """pontos (y,z) em metros; com três valores (0,graus,z) o ângulo vai direto (quina, onde a vista de ponta não enxerga)"""
    A=ang(c,ch); return [(p[1],p[2]) if len(p)==3 else (A(*p),p[1]) for p in l]
def lat(c,ch,x,z):
    """ângulo do ponto (x,z) da lateral, para o contorno enrolado terminar exatamente ali"""
    p=Casca(c).da_lateral([[x,z]])[0]; return float(np.degrees(np.arctan2(p[1],abs(p[0]-c['centro'][ch][0]))))
def cinta(c,x0,x1,lados=(-.010,0,.010,.0195)):
    """linha onde a cabine encontra a carroceria, só como aresta da malha (força zero): sem ela o reflexo quebra em degraus"""
    C=Casca(c); L=[]
    for x in np.linspace(x0,x1,34):
        z=np.linspace(.80,1.16,361); P=lambda f:C.raio(np.stack([0*z+x,0*z,z],-1),np.tile([0,1.,0],(len(z),1)),f=f)[:,1]; d=P(C.baixo)-P(C.cima); i=np.where((d[:-1]>0)&(d[1:]<=0))[0]
        if len(i): L.append((float(x),float(z[i[0]])))
    return [dict(linha=[(x,z+d) for x,z in L],ini=L[0][0]+.004,fim=L[-1][0]-.004,some=.05,forca=0.,raio=.006) for d in lados] if len(L)>4 else []
def trilho(v,d=.009):
    """duas arestas sem força, uma de cada lado do vinco, para o reflexo não serrilhar nele"""
    return [dict(linha=[(x,z+e) for x,z in v['linha']],ini=v['ini']+.004,fim=v['fim']-.004,some=.05,forca=0.,raio=.006) for e in (-d,d)]
def tampa_vidro(c,baixo,zv,x_top=.040,abre=.095,borda=.048,canto=.035,topo_v=.046):
    """contorno da tampa (tampa_yz) e do vidro (vig_yz) tirado da própria superfície: em cima, a linha da dobradiça segue x constante;
    dos lados, o recorte para onde a chapa começa a virar. baixo: pontos (y,z) abaixo da cintura. zv: altura da base do vidro"""
    C=Casca(c); (xb,_),(xt,_),_=c['vigia']; zv=max(zv,float(C.k['capo'](xb))+.012)          # abaixo disso o vidro cai no degrau da chapa e quebra no meio
    Z=np.arange(.86,1.60,.005)
    X=lambda y:C.da_ponta(np.stack([0*Z+y,Z],-1),-1)[:,0]; Y=np.arange(0,.80,.02); G=np.stack([X(y) for y in Y])      # G[y,z]
    zt=lambda y,xl:float(Z[np.where(G[int(round(y/.02))]<=xl)[0].max()]); 
    def y1(z,d): a=G[:,int(round((z-Z[0])/.005))]; a=a-a[0]; k=int(np.where(a>d)[0].min()); return float(Y[k-1]+(Y[k]-Y[k-1])*(d-a[k-1])/(a[k]-a[k-1]))
    ys=y1
    z0=zt(0,xt+x_top); ym=round(ys(z0-.075,abre)*.86/.02)*.02; L=[(0,z0),(round(ym*.55/.02)*.02,0),(ym,0)]; L=[(y,zt(y,xt+x_top)-(.004 if y==ym else 0)) for y,_ in L]
    zs=np.linspace(z0-.085,zv+.02,9); fq=np.poly1d(np.polyfit(zs,[y1(z,abre) for z in zs],2)); ys=lambda z,d:float(fq(z)); zs=np.linspace(z0-.085,zv+.02,4); c['tampa_yz']=L+[(ys(z,abre),float(z)) for z in zs]+list(baixo)
    v=[(ys(z,abre)-borda,float(z)) for z in zs]; b=v[-1][0]-canto; zc=L[2][1]-topo_v
    c['vig_yz']=[[(0,z0-topo_v),(L[1][0],L[1][1]-topo_v),(ym-canto*.6,zc)],[(v[0][0]-.012,min(v[0][1]+.018,zc-.018)),v[1],(v[3][0],zv+canto)],[(b,zv+.012),(b*.5,zv+.002),(0,zv)]]
def contorno(g,k=.0139,n=170):
    """Forma do shapely em metros (x = graus*k) vira contorno de farol ou lanterna em trechos retos curtos, sem passar pela curva suave, que estoura quando o desenho ondula."""
    P=[g.exterior.interpolate(i/n,normalized=True).coords[0] for i in range(n)]; P=[(x/k,z) for x,z in P]
    return [[P[i],P[i+1]] for i in range(0,n,2)]
def denso_f(pts,passo=.75):
    """o mesmo desenho em pontos juntos e sem estouro, para quando a linha tem quina"""
    from scipy.interpolate import PchipInterpolator as Pc
    x=np.array(pts,float); f=Pc(*x.T); a=np.unique(np.round(np.r_[np.arange(0,x[-1,0],passo),x[:,0]],3)); return [(float(v),float(f(v))) for v in a]
def denso(c,pts):
    """topo do para-choque de trás em pontos juntos: o degrau de 22 mm que `monta` soma antes da tampa fica preso em 0,1 grau, sem abrir a emenda"""
    from scipy.interpolate import PchipInterpolator as Pc
    f=Pc(*np.array(pts,float).T); u=c['tampa_base'][0][0]-1; a=np.unique(np.round(np.r_[np.arange(0,pts[-1][0],.75),u-.05,u+.05,pts[-1][0]],3)); return [(float(x),float(f(x))) for x in a]
def rasgos_gemeos(x,z,alt=.060,larg=.009,graus=12,vao=.030):
    i=np.radians(graus); u=np.array([np.sin(i),np.cos(i)])*alt/2; v=np.array([np.cos(i),-np.sin(i)])*larg/2
    return [[p+u+v,p+u-v,p-u-v,p-u+v] for p in (np.array([x,z]),np.array([x-vao,z]))]

def malas_sedan(c,pts,yt,zb,zp=.655):
    """recorte da tampa do sedã sem dente na quina: a linha de cima termina onde a de trás começa.
    pts: (x,y) no alto, do canto do vidro até antes da quina; yt: (y em cima, y embaixo) atrás; zb: altura da base"""
    C=Casca(c); y0,y1=yt; zq=float(C.k['capo'](c['tras_x']+.10)); z=np.linspace(zq-.055,zb+.030,14); A=ang(c,'t'); y=lambda v:y0+(y1-y0)*(z[0]-v)/(z[0]-z[-1])
    c['tampa']=[(A(float(y(v)),float(v)),float(v)) for v in z]; xe=float(C.da_ponta([[y0,z[0]]],-1)[0][0]); c['mala_lado']=list(pts)+[(xe+.005,y0-.002)]
    k=c['tampa'][-1][0]; c['tampa_base']=[(k,zb+.004),(k-.2,zb+.001),(k-.6,zb),(k*.45,zb),(4,zb),(0,zb)]

# ---------- carros ----------
def tor_quintal(_,q,g):
    c=refaz(q); c['moldura']=8; F=lambda l:enrola(c,'f',l); T=lambda l:enrola(c,'t',l); et=c['et']
    # vidros: linha que sobe para trás, janelinha com gancho
    c['dlo'].update(fim=-1.00,ponta=[(-1.075,1.215),(-1.125,1.095)],quebras=[(.52,.497,0),(-.885,-.908,-.012)])
    c['tampa_yz']=[(0,1.372),(.25,1.369),(.43,1.352),(.525,1.295),(.580,1.15),(.604,1.03),(.606,.86),(.600,.72),(.585,.612)]
    c['vig_yz']=[[(0,1.322),(.25,1.318),(.405,1.303)],[(.475,1.272),(.535,1.13),(.556,1.065)],[(.530,1.034),(.28,1.022),(0,1.019)]]
    c['tampa_base']=T([(.585,.612),(.550,.584),(.30,.572),(0,.570)])
    # vinco duplo: dois riscos a 22 mm que sobem 140 mm
    ln=lambda d:[(1.80,.650+d),(.60,.700+d),(-.60,.750+d),(-1.75,.790+d)]
    c['vincos']=[dict(linha=ln(.022),ini=-1.60,fim=1.55,some=.30,forca=.24,raio=.0035,alcance=.14),dict(linha=ln(0),ini=-1.60,fim=1.55,some=.30,forca=.17,raio=.0035,lado=-1,alcance=.10)]; c['vincos']+=cinta(c,-1.30,.92)
    c['friso']=[(c['colb']-.020,.745,.455),(et+.46,c['colb']-.115,.459)]; c['friso_larg']=.021
    c['conchas']=[(-.088,.832,.085,.030,.013),(-.905,.866,.085,.030,.013)]
    # frente: folha larga de base ondulada, dois copos e pisca em cunha
    c['farol_pts']=[[(22.7,.590),(30,.578),(41.5,.588),(53.5,.612),(62.7,.660),(69.5,.722)],[(69.5,.722),(66,.742),(56.5,.748),(43.6,.740),(32.2,.721),(24.2,.706)]]
    c['farol']=dict(c['farol'],prof=.130,copos=[(36.5,.655,.056,.080,'baixo'),(50.5,.672,.044,.074,'baixo'),(28.6,.650,.030,.070,'seta')])
    c['capo_frente']=[(0,.702),(8,.7035),(16,.707),(24,.714),(31.4,.724)]
    c['pc_topo']=[(0,.590),(10,.589),(19,.586),(22.7,.584),(30,.574),(41.5,.584),(53.5,.608),(61.9,.650)]; c['pc_emenda']=[(1.590,.648),(1.582,.600),(1.566,.540)]
    f=c['frente_']; ga=21.6; f.update(g_cima=[(0,.700),(11,.703),(ga,.710)],g_baixo=[(0,.592),(11,.591),(ga,.586)],ga=ga,barras=[.632,.660],b_inc=-.001,esp=.0050,emb=(.646,.040),saia=.262)
    f['bocas']=[F([(0,.398),(.20,.397),(.350,.385),(.310,.312),(0,.306)]),[(40,.402),(50,.406),(51,.336),(41,.326)]]; c['placa_f']=.492
    # traseira: bloco em pé cortado reto pela faixa de ré de 83 mm
    c['lant_pts']=[T([(.560,.950),(.572,.85),(.576,.716)]),[(47.2,.702),(56,.697),(65,.708),(68.5,.800),(67.2,.900),(62,.958),(54,.976),(48,.966)]]
    c['lanterna']=dict(c['lanterna'],prof=.060,enc=.90,faixas=[(.60,.790,'lanterna'),(.790,.873,'lente_re'),(.873,1.2,'lanterna')],copos=[(55,.746,.030,.046,'freio'),(55,.920,.028,.046,'freio'),(55,.832,.028,.046,'seta')])
    c['pt_topo']=[(0,.564),(22,.566),(38,.576),(44.5,.612),(49,.684),(57,.690),(62,.692),(65.8,.694)]; c['pt_emenda']=[(-1.505,.694),(-1.512,.60),(-1.520,.518)]
    c['placa_t']=.720; c['emb_t']=(.905,.036); c['rasgos']=rasgos_gemeos(-1.330,1.150)
    c['extra'].update(tanque=(-1.375,.800,.066),refletor_t=(50,.400,4,.012),pisca=(.93,.665),antena=-.95,brake3=None)
    c['letras']=[('TOR','t',T([(.42,.665)])[0][0],.640,.026),('1.0','t',-T([(.42,.665)])[0][0],.640,.022)]
    return c

def tor_terceirao(_,q,g):
    c=refaz(q); c['moldura']=8; T=lambda l:enrola(c,'t',l); F=lambda l:enrola(c,'f',l); et=c['et']
    c['dlo'].update(fim=-.965,ponta=[(-1.045,1.180),(-1.100,1.050)],quebras=[(.41,.387,0),(-.850,-.873,-.012)])
    tampa_vidro(c,[(.600,.86),(.595,.70),(.580,.606)],.985)
    c['tampa_base']=T([(.580,.606),(.545,.578),(.30,.567),(0,.565)])
    ln=lambda d:[(1.80,.640+d),(.60,.668+d),(-.60,.690+d),(-1.75,.704+d)]      # dois riscos a 22 mm, na altura do topo da roda
    c['vincos']=[dict(linha=ln(.022),ini=-1.68,fim=1.66,some=.25,forca=.20,raio=.0035,alcance=.16),dict(linha=ln(0),ini=-1.68,fim=1.66,some=.25,forca=.13,raio=.0035,lado=-1,alcance=.12)]; c['vincos']+=cinta(c,-1.25,.80)
    c['friso']=[]; c['conchas']=[(c['colb']+.070,.812,.085,.030,.013),(et+.330,.838,.085,.030,.013)]
    # trapézio com a ponta de fora 35 mm mais alta, dois copos cromados e pisca por dentro
    c['farol_pts']=[[(22.9,.590),(35,.584),(50,.594),(62,.622)],[(62,.622),(70.5,.744)],[(70.5,.744),(58,.744),(44,.735),(32,.720),(24.2,.706)]]
    c['farol']=dict(c['farol'],fundo='farol_fundo',prof=.120,copos=[(38,.660,.055,.076,'baixo'),(52.5,.676,.045,.070,'baixo'),(28.6,.652,.030,.070,'seta')])
    c['capo_frente']=[(0,.702),(8,.7035),(16,.707),(24,.714),(31.4,.724)]
    c['pc_topo']=[(0,.590),(10,.589),(19,.587),(22.9,.586),(35,.580),(50,.590),(61.9,.618)]; c['pc_emenda']=[(1.610,.622),(1.604,.580),(1.590,.525)]
    f=c['frente_']; ga=21.8; f.update(g_cima=[(0,.700),(11,.703),(ga,.710)],g_baixo=[(0,.592),(11,.591),(ga,.588)],ga=ga,barras=[.634,.656],b_inc=-.001,esp=.0038,emb=(.645,.031),saia=.240)
    f['bocas']=[F([(0,.372),(.24,.371),(.310,.362),(.285,.296),(0,.291)]),[(39.5,.372),(48,.374),(48,.302),(39.5,.300)]]
    c['laminas']=[('f',.418,.458,63,.006,'plastico'),('t',.440,.480,63,.006,'plastico')]; c['placa_f']=.520
    # prisma em pé com dois círculos de 85 mm
    c['lant_pts']=[T([(.556,.900),(.572,.82),(.576,.712)]),[(47.4,.698),(56,.693),(65,.704),(68,.790),(66.5,.870),(60,.930),(53,.942),(47.8,.928)]]
    c['lanterna']=dict(c['lanterna'],prof=.055,enc=.92,faixas=None,copos=[(55.5,.764,.0425,.042,'freio'),(55.5,.868,.0425,.042,'freio')])
    c['pt_topo']=denso(c,[(0,.558),(22,.560),(38,.570),(44.5,.606),(49,.678),(57,.686),(62,.688),(65.8,.690)]); c['pt_emenda']=[(-1.515,.690),(-1.522,.60),(-1.530,.518)]
    c['placa_t']=.735; c['emb_t']=(.885,.031); c['rasgos']=rasgos_gemeos(-1.300,1.120)
    c['extra'].update(tanque=(-1.375,.790,.066),refletor_t=None,pisca=(.86,.640),antena=-.95,brake3=None)
    c['roda']=dict(tipo='liga',raios=5,aro=.178,larg=.180,face=.079,janelas=((-.15,.15,.32,.92),(.33,1.67,.32,.93)),paraf=4)
    k=T([(.42,.650)])[0][0]; c['letras']=[('TOR','t',k,.632,.026),('1.0 16V','t',-k,.632,.022)]
    return c

def fiasco_um(_,q,g):
    c=refaz(q); c['moldura']=4; T=lambda l:enrola(c,'t',l); F=lambda l:enrola(c,'f',l); et=c['et']
    # porta e janelinha: vidro de porta reto e um vidro pequeno na coluna
    c['dlo'].update(fim=-1.435,ponta=[(-1.500,1.030)],quebras=[(-1.080,-1.153,-.095)])
    tampa_vidro(c,[(.640,.90),(.640,.75),(.632,.582)],.985,abre=.060,borda=.060,canto=.030,topo_v=.055)
    c['tampa_base']=T([(.632,.582),(.620,.5765),(.30,.576),(0,.576)])
    # um vinco que desce 18 mm no encontro das portas
    c['vincos']=[dict(linha=[(1.85,.662),(1.2,.661),(.6,.660),(.05,.659),(-.10,.655),(-.22,.645),(-.32,.6412),(-.40,.640),(-.50,.640),(-.7,.640),(-.9,.640),(-1.2,.640),(-1.5,.640),(-1.75,.640)],ini=-1.70,fim=1.74,some=.10,forca=.17,raio=.004,alcance=.40)]; c['vincos']+=trilho(c['vincos'][0])+cinta(c,-1.40,.85)
    c['friso']=[(c['colb']-.020,.715,.470),(et+.44,c['colb']-.115,.470)]; c['friso_larg']=.030
    c['conchas']=[(c['colb']+.080,.775,.080,.026,.012),(et+.325,.790,.080,.026,.012)]; c['mac_mat']='plastico'; c['retro']=dict(caixa=True,mat='plastico'); c['apoio_t']=False
    # farol de um copo só, pisca âmbar por fora, canto de baixo cortado em 14 mm (com 30 mm sobrava fresta entre farol, grade e para-choque)
    zb,za=.558,.692
    c['farol_pts']=[F([(.414,zb),(.560,zb)])+[(46.6,zb)],[(47.0,zb+.004),(47.2,za-.004)],[(46.8,za)]+F([(.402,za)]),F([(.400,za-.002),(.400,zb+.014)])]
    A=ang(c,'f'); c['farol']=dict(lente='lente',fundo='refletor',prof=.085,enc=.96,copos=[(A(.530,.63),.627,.056,.060,'q_baixo'),(A(.660,.63),.627,.027,.040,'q_seta')],copo_larg=1.35)
    u=c['capo_frente'][-1][0]; c['capo_frente']=[(a*47.35/u,.6945) for a,_ in c['capo_frente']]          # o capô fecha 2 mm acima do farol e da grade
    k=lat(c,'f',1.474,.5562)/c['pc_topo'][-1][0]; c['pc_topo']=[(a*k,.5562) for a,_ in c['pc_topo']]; c['pc_emenda']=[(1.474,.5562),(1.472,.53),(1.466,.49)]
    # grade: quatro fendas; para-choque inteiro de plástico, com degrau
    f=c['frente_']; ga=27.4; f.update(g_cima=[(0,.692),(16,.692),(ga,.692)],g_baixo=[(0,.558),(16,.558),(ga,.558)],ga=ga,barras=[.5915,.625,.6585],mat_barra='plastico',esp=.0085,b_inc=0,emb=(.625,.038),saia=.560,g_folga=.004)
    f['bocas']=[[(0,.312),(20,.312),(26,.311),(26,.272),(0,.271)]]
    c['laminas']=[('f',.352,.452,64,.018,'plastico'),('t',.352,.452,64,.018,'plastico')]; c['placa_f']=.402; c['placa_f_dx']=.022
    # lanterna em escada: três blocos, cada um 12 mm mais estreito
    B=ang(c,'t'); y=lambda v,z:B(v,z); e_=49.8
    c['lant_pts']=[[(y(.606,.612),.612),(e_-1.0,.612)],[(e_,.616),(e_+.6,.916)],[(e_,.920),(y(.582,.918),.920)],[(y(.582,.90),.916),(y(.582,.82),.818)],[(y(.594,.81),.816),(y(.594,.72),.716)],[(y(.606,.71),.714),(y(.606,.62),.616)]]
    c['lanterna']=dict(lente='lanterna',fundo='refletor',prof=.045,enc=.95,faixas=[(.55,.714,'lente_re'),(.714,1.2,'lanterna')],copos=[(45.8,.868,.030,.030,'freio'),(45.8,.766,.030,.030,'freio'),(46.2,.663,.026,.030,'seta')])
    u=c['tampa_base'][0][0]-1; fim=lat(c,'t',-1.478,.576)
    # o para-choque encosta na tampa; o degrau de 22 mm que `monta` soma antes de u fica todo atrás dela
    c['pt_topo']=[(v,.576) for v in (0,8,16,24,32,u-6,u-4,u-2,u-1,u-.4,u-.1,u+.1,u+.4,u+1,u+2,u+4,u+7,(u+fim)/2+4,fim)]; c['pt_emenda']=[(-1.478,.576),(-1.474,.500)]; c['saia_t']=.600
    c['placa_t']=.690; c['emb_t']=(.880,.030)
    c['extra'].update(tanque=(-1.375,.760,.060),escape=(.46,.205),pisca=(1.20,.625),antena=.30)
    c['roda']=dict(tipo='aco',raios=16,aro=.1651,larg=.165,face=.0775)
    k=B(.46,.80); c['letras']=[('UM','t',k,.800,.034),('1.0','t',-k,.800,.026)]
    return c

def druida(_,q,g):
    c=refaz(q); c['raios']=dict(c['raios'],ombro=.125,quina_f=.30,teto=.15); T=lambda l:enrola(c,'t',l); F=lambda l:enrola(c,'f',l); et=c['et']
    c['dlo'].update(fim=-1.020,ponta=[(-1.100,1.170),(-1.145,1.060)],quebras=[(.50,.477,0),(-.895,-.918,-.012)])
    tampa_vidro(c,[(.604,.87),(.598,.72),(.582,.612)],1.000)
    c['tampa_base']=T([(.582,.612),(.548,.584),(.30,.572),(0,.570)])
    # vinco alto que nasce na lanterna e some na porta da frente
    c['vincos']=[dict(linha=[(.60,.760),(0,.790),(-.60,.822),(-1.20,.850),(-1.75,.868)],ini=-1.70,fim=.35,some=.55,forca=.26,raio=.004,alcance=.14)]; c['vincos']+=cinta(c,-1.30,.88)
    c['friso']=[]; c['mac_mat']='plastico'; c['conchas']=[(c['colb']+.072,.822,.085,.032,.014),(et+.330,.862,.085,.032,.014)]
    # escudo: topo reto, base em ponta; copo de 125 mm e luz de posição pequena
    c['farol_pts']=[[(25.5,.640),(33,.592),(43,.558),(54,.584),(66,.664)],[(66,.664),(67.5,.742)],[(67.5,.742),(57,.741),(45,.735),(34,.724),(25.9,.712)]]
    c['farol']=dict(c['farol'],prof=.130,copos=[(43.5,.655,.0625,.082,'baixo'),(31.5,.668,.027,.055,'seta'),(57,.688,.034,.060,'baixo')])
    c['capo_frente']=[(0,.700),(8,.7015),(16,.705),(24,.712),(31.6,.722)]
    c['pc_topo']=[(0,.612),(10,.613),(18,.622),(25.3,.636),(33,.588),(43,.554),(53,.576),(61.5,.626)]; c['pc_emenda']=[(1.572,.626),(1.566,.580),(1.552,.515)]
    f=c['frente_']; ga=15.0; f.update(g_folga=.004,g_cima=[(0,.681),(8,.681),(ga-.6,.677)],g_baixo=[(0,.632),(8,.634),(ga,.648)],ga=ga-1.2,barras=[.644,.656,.668],b_inc=.002,mat_barra='plastico',esp=.0032,emb=(.656,.030),saia=.255)
    f['bocas']=[F([(0,.402),(.22,.401),(.300,.392),(.250,.312),(0,.307)]),[(38.5,.318),(39.4,.352),(42,.378),(45.5,.388),(49,.378),(51.6,.352),(52.5,.318)]]; c['placa_f']=.492
    # trevo: três círculos de 80 mm fundidos
    from shapely.geometry import Point; from shapely.ops import unary_union; from shapely.affinity import scale
    g=unary_union([scale(Point(56.2*.0139,z).buffer(1,64),w,.0475) for z,w in ((.734,.112),(.816,.124),(.898,.112))])
    c['lant_pts']=contorno(g.buffer(.012).buffer(-.022).buffer(.010))                    # trevo: três lóbulos de 82 mm
    c['lanterna']=dict(c['lanterna'],prof=.055,enc=.92,faixas=[(.60,.776,'lanterna'),(.776,.856,'lente_re'),(.856,1.2,'lanterna')],copos=[(55.2,.896,.031,.040,'freio'),(55.8,.816,.031,.040,'seta'),(55.2,.736,.031,.040,'freio')])
    c['pt_topo']=[(0,.564),(22,.566),(38,.576),(44.5,.612),(49,.672),(57,.680),(62,.682),(65.8,.684)]; c['pt_emenda']=[(-1.503,.684),(-1.510,.60),(-1.518,.518)]
    c['placa_t']=.735; c['emb_t']=(.898,.028)
    c['extra'].update(tanque=(-1.350,.795,.064),refletor_t=None,pisca=(.90,.650),antena=.12,brake3=None)
    c['roda']=dict(tipo='calota',raios=3,aro=.1651,larg=.165,face=.068)
    k=T([(.43,.655)])[0][0]; c['letras']=[('PIRITA','t',k,.640,.024),('KN 1.0','t',-k,.640,.022)]
    return c

def racha(_,q,g):
    c=refaz(q); c['raios']=dict(c['raios'],ombro=.150,quina_f=.36,teto=.17,coluna_c=.12); T=lambda l:enrola(c,'t',l); F=lambda l:enrola(c,'f',l); et=c['et']
    c['bit']=.6945                                                                       # bitola da ficha: 1.389 mm
    # janela de trás com o canto em semicírculo; sem vinco, só ombro estufado
    c['dlo'].update(fim=-1.000,ponta=[(-1.072,1.185),(-1.108,1.115),(-1.100,1.045)],quebras=[(.50,.477,0),(-.880,-.903,-.012)])
    tampa_vidro(c,[(.590,.87),(.585,.74),(.570,.640)],1.000)
    c['tampa_base']=T([(.570,.640),(.530,.606),(.30,.592),(0,.590)])
    c['vincos']=cinta(c,-1.30,.88); c['friso']=[(c['colb']-.030,.700,.500),(et+.440,c['colb']-.120,.500)]; c['friso_larg']=.035
    c['conchas']=[(c['colb']+.075,.812,.060,.046,.015),(et+.335,.835,.060,.046,.015)]
    # meio ovo: lado de dentro reto, um copo só
    c['farol_pts']=[[(26.0,.569),(26.0,.690)],[(26.4,.695),(36,.702),(46,.700),(56,.684),(63,.652),(65.5,.624)],[(65.3,.619),(60,.594),(50,.572),(38,.562),(26.6,.564)]]
    c['farol']=dict(c['farol'],prof=.125,copos=[(40.0,.632,.0600,.080,'baixo'),(55.5,.632,.030,.050,'seta')])
    c['capo_frente']=[(0,.686),(8,.688),(16,.692),(24,.6975),(31.4,.7045)]
    c['pc_topo']=[(0,.610),(12,.608),(20,.598),(25.6,.561),(32,.5575),(40,.5597),(50,.5700),(60,.5922),(65,.6155)]; c['pc_emenda']=[(1.545,.614),(1.540,.570),(1.528,.505)]
    # sem grade: fenda curta atrás do emblema; boca em meia-lua virada para baixo
    f=c['frente_']; ga=10.5; f.update(g_folga=.004,g_cima=[(0,.660),(6,.6595),(ga-.4,.652)],g_baixo=[(0,.632),(6,.6325),(ga,.640)],ga=ga-1.0,barras=[.646],b_inc=0,mat_barra='plastico',esp=.0030,emb=(.646,.033),saia=.262,filetes=3)
    f['bocas']=[F([(0,.440),(.10,.436),(.18,.420),(.235,.390),(.268,.350),(.262,.336),(0,.332)])]; c['placa_f']=.522; c['placa_f_dx']=.010
    # meia-lua em pé, reta para fora, três gomos
    c['lant_pts']=[[(64.0,.716),(64.6,.958)],[(64.2,.963),(58,.955),(52,.925),(48.6,.880),(47.6,.838),(48.6,.795),(52,.752),(58,.719),(63.6,.711)]]
    c['lanterna']=dict(c['lanterna'],prof=.055,enc=.92,faixas=[(.60,.790,'lanterna'),(.790,.872,'lente_re'),(.872,1.2,'lanterna')],copos=[(58.6,.912,.029,.038,'freio'),(57.0,.831,.030,.038,'seta'),(58.4,.752,.028,.038,'freio')])
    c['pt_topo']=[(0,.582),(22,.584),(38,.598),(45,.640),(49.5,.690),(57,.702),(62,.704),(65.8,.706)]; c['pt_emenda']=[(-1.440,.706),(-1.450,.62),(-1.462,.530)]
    c['placa_t']=.720; c['emb_t']=(.900,.030)
    c['extra'].update(tanque=(-1.330,.790,.062),refletor_t=None,pisca=(.90,.640),antena=.28,brake3=None,escape=(.47,.225))
    c['roda']=dict(tipo='calota',raios=7,aro=.1651,larg=.165,face=.068)
    k=T([(.43,.675)])[0][0]; c['letras']=[('SEIXO','t',k,.655,.026),('KN 1.0','t',-k,.655,.020)]
    return c

def _421(_,q,g):
    c=refaz(q); T=lambda l:enrola(c,'t',l); F=lambda l:enrola(c,'f',l); et=c['et']; c['bit']=.7175
    # vidro sem janelinha: a folha de trás acaba em bico
    c['dlo'].update(fim=-.930,ponta=[(-1.000,1.205),(-1.070,1.125)],quebras=[(.50,.477,0)])
    tampa_vidro(c,[(.620,.92),(.612,.78),(.600,.665)],1.060)
    c['tampa_base']=T([(.600,.665),(.560,.630),(.30,.616),(0,.614)])
    # um vinco só, em S, da roda da frente até a lanterna
    c['vincos']=[dict(linha=[(1.45,.668),(.95,.700),(.40,.700),(-.10,.705),(-.55,.748),(-1.00,.825),(-1.50,.892)],ini=-1.50,fim=1.20,some=.40,forca=.27,raio=.004,alcance=.15)]; c['vincos']+=trilho(c['vincos'][0])+cinta(c,-1.30,.88)
    c['friso']=[]; c['mac_mat']='cromado'; c['conchas']=[(c['colb']+.075,.862,.085,.032,.014),(et+.345,.905,.085,.032,.014)]
    # folha comprida que sobe para fora
    c['farol_pts']=[[(26.0,.659),(35,.632),(46,.628),(57,.665),(66,.735),(70,.788)],[(70,.788),(61,.783),(48,.760),(36,.733),(26.4,.7105)]]
    c['farol']=dict(c['farol'],prof=.125,copos=[(41.0,.690,.050,.075,'baixo'),(52.5,.718,.040,.062,'baixo'),(31.8,.684,.030,.068,'seta')])
    c['capo_frente']=[(0,.702),(8,.7035),(16,.707),(24,.7125),(31.4,.7235)]
    c['pc_topo']=[(0,.650),(10,.651),(18,.6545),(25.3,.6565),(34,.629),(45,.624),(55,.6535),(62.5,.703)]; c['pc_emenda']=[(1.560,.703),(1.553,.630),(1.540,.530)]
    # rasgo de 40 mm entre os faróis; boca grande embaixo, em trapézio, três filetes
    f=c['frente_']; ga=22.5; f.update(g_folga=.004,g_cima=[(0,.6985),(12,.7018),(ga-.5,.7075)],g_baixo=[(0,.6545),(12,.6570),(ga,.664)],ga=ga-1.0,barras=[.6765],b_inc=.004,mat_barra='cromado',esp=.0030,emb=(.6765,.030),saia=.262,filetes=3)
    f['bocas']=[F([(0,.500),(.25,.499),(.340,.490),(.300,.330),(0,.322)]),[(44.5,.330),(44.0,.430),(47.5,.462),(51.5,.430),(52.0,.330)]]; c['placa_f']=.555; c['placa_f_dx']=.006
    # duas luas de costas, coladas
    from shapely.geometry import Point; from shapely.ops import unary_union
    g=unary_union([Point(a*.0139,.918).buffer(.103,64) for a in (50.6,60.6)]); c['lant_pts']=contorno(g.buffer(.012).buffer(-.020).buffer(.008))
    c['lanterna']=dict(c['lanterna'],prof=.060,enc=.92,faixas=[(.60,.880,'lanterna'),(.880,.952,'lente_re'),(.952,1.2,'lanterna')],copos=[(50.6,.918,.036,.040,'seta'),(60.0,.918,.036,.042,'freio')])
    c['pt_topo']=denso(c,[(0,.606),(22,.608),(38,.622),(43.5,.665),(47,.770),(53,.800),(60,.806),(65.8,.807)]); c['pt_emenda']=[(-1.545,.807),(-1.553,.70),(-1.562,.535)]
    c['placa_t']=.760; c['emb_t']=(.945,.034)
    c['extra'].update(tanque=(-1.330,.850,.066),pisca=(.95,.735),antena=-1.10,brake3=None)
    c['roda']=dict(tipo='calota',raios=5,aro=.178,larg=.175,face=.073)
    k=T([(.45,.70)])[0][0]; c['letras']=[('421','t',k,.690,.032),('SERENO 1.0','t',-k,.690,.018)]
    return c

def bijuteria(_,q,g):
    c=refaz(q); T=lambda l:enrola(c,'t',l); F=lambda l:enrola(c,'f',l); et=c['et']; c['bit']=.745
    c['dlo'].update(fim=-1.010,ponta=[(-1.085,1.215),(-1.140,1.110)],quebras=[(.50,.477,0),(-.900,-.923,-.012)])
    tampa_vidro(c,[(.632,.92),(.624,.78),(.610,.660)],1.050)
    c['tampa_base']=T([(.610,.660),(.570,.626),(.30,.612),(0,.610)])
    # dois vincos que se cruzam na porta de trás em 7 graus
    c['vincos']=[dict(linha=[(1.45,.735),(.60,.785),(0,.812),(-.60,.838),(-1.55,.880)],ini=-1.52,fim=1.10,some=.40,forca=.20,raio=.004,alcance=.13),dict(linha=[(.75,.560),(.20,.610),(-.30,.690),(-.75,.800),(-1.10,.885)],ini=-1.02,fim=.55,some=.35,forca=.15,raio=.005,lado=-1,alcance=.11)]
    c['vincos']+=trilho(c['vincos'][0])+cinta(c,-1.30,.88); c['friso']=[]; c['conchas']=[(c['colb']+.075,.868,.085,.032,.014),(et+.345,.893,.085,.032,.014)]
    # pedra lapidada: hexágono irregular de lados retos
    c['farol_pts']=[[(27.0,.640),(34.0,.600)],[(34.0,.600),(53.0,.606)],[(53.0,.606),(66.5,.700)],[(66.5,.700),(66.0,.768)],[(66.0,.768),(44.0,.752)],[(44.0,.752),(27.6,.7125)],[(27.6,.7125),(27.0,.640)]]
    c['farol']=dict(c['farol'],prof=.125,copos=[(45.0,.676,.0600,.080,'baixo'),(58.0,.700,.034,.062,'baixo'),(34.0,.660,.030,.066,'seta')])
    c['capo_frente']=[(0,.702),(8,.7035),(16,.707),(24,.7125),(31.4,.7235)]
    c['pc_topo']=denso_f([(0,.574),(10,.576),(18,.590),(23.5,.624),(27.0,.632),(34,.5955),(43,.598),(53,.6015),(60,.6475),(63.5,.6715)]); c['pc_emenda']=[(1.552,.6715),(1.546,.600),(1.532,.520)]
    # grade em meia-lua deitada, peça única
    f=c['frente_']; ga=25.4; f.update(g_folga=.004,g_cima=[(0,.6985),(10,.7008),(18,.7043),(ga-.6,.7085)],g_baixo=[(0,.588),(9,.590),(17,.602),(22.0,.632),(ga,.676)],ga=21.8,barras=[.636,.652,.668,.684],b_inc=.004,mat_barra='plastico',esp=.0030,emb=(.648,.029),saia=.262,filetes=3)
    f['bocas']=[F([(0,.420),(.24,.419),(.330,.408),(.290,.330),(0,.324)]),[(41.5,.345),(42.5,.385),(45.5,.410),(49,.414),(52,.398),(53.5,.362),(53.0,.345)]]; c['placa_f']=.500; c['placa_f_dx']=.008
    # brinco: meia-lua deitada e a gota pendurada para fora
    from shapely.geometry import Point,box; from shapely.ops import unary_union; from shapely.affinity import scale
    k=.0139; lua=scale(Point(55.6*k,.905).buffer(1,64),.150,.098).intersection(box(0,.905,2,1.1)); gota=unary_union([scale(Point(60.0*k,.812).buffer(1,64),.062,.070),box(60.0*k-.040,.812,60.0*k+.040,.93)]); alto=box(55.6*k-.150,.872,55.6*k+.150,.906)
    c['lant_pts']=contorno(unary_union([lua,alto,gota]).buffer(-.012).buffer(.024).buffer(-.012))
    c['lanterna']=dict(c['lanterna'],prof=.060,enc=.92,faixas=[(.60,.866,'lanterna'),(.866,.906,'lente_re'),(.906,1.2,'lanterna')],copos=[(50.0,.938,.030,.040,'freio'),(60.0,.942,.030,.042,'freio'),(60.0,.800,.034,.042,'seta')])
    c['pt_topo']=denso(c,[(0,.602),(22,.604),(38,.616),(44,.660),(47,.704),(53,.718),(60,.722),(65.8,.723)]); c['pt_emenda']=[(-1.560,.723),(-1.567,.65),(-1.575,.535)]
    c['placa_t']=.765; c['emb_t']=(.935,.031)
    c['extra'].update(tanque=(-1.365,.850,.066),refletor_t=None,pisca=(.95,.735),antena=-1.10,brake3=None)
    c['roda']=dict(tipo='calota',raios=6,aro=.178,larg=.185,face=.078)
    k=T([(.45,.70)])[0][0]; c['letras']=[('BIJUTERIA','t',k,.690,.026),('KN 1.0','t',-k,.690,.021)]
    return c

def chaveco(_,q,g):
    c=refaz(q); T=lambda l:enrola(c,'t',l); F=lambda l:enrola(c,'f',l); et=c['et']; ed=c['ed']; c['bit']=.650
    # vinco no ombro e friso fino a meia altura
    n,t=c['nariz_x'],c['tras_x']; c['vincos']=[dict(linha=[(n-.05,.668),(ed,.690),(0,.700),(et,.706),(t+.05,.708)],ini=t+.03,fim=n-.05,some=.08,forca=.20,raio=.008,alcance=.40)]; c['vincos']+=trilho(c['vincos'][0],.012)+cinta(c,-1.32,.55)
    c['friso']=[(c['colb']-.030,c['parabrisa'][0][0]-.230,.430),(et+.345,c['colb']-.115,.430)]; c['friso_larg']=.0125
    c['conchas']=[(c['colb']+.080,.760,.065,.024,.011)]; c['mac_mat']='cromado'; c['retro']=dict(caixa=True,mat='plastico'); c['apoio_t']=False
    # recorte da tampa: desce quase reto; pontos juntos, porque com poucos a curva estoura e corta a tampa em duas
    m0=c['mala_lado']; c['mala_lado']=m0[:-1]+[(-2.185+(-.018),m0[-1][1]-.002)]; zz=np.linspace(.832,.590,14); c['tampa']=[(float(T([(.634-.010*(.832-z)/.242,z)])[0][0]),float(z)) for z in zz]
    k=c['tampa'][-1][0]; c['tampa_base']=[(k,.5635),(k-.2,.5595),(k-.6,.5585),(17,.558),(0,.558)]; c['pt_topo']=denso(c,[(0,.5585),(20,.5585),(lat(c,'t',et-.300,.5585),.5585)]); c['pt_emenda']=[(et-.300,.5585),(et-.296,.50)]
    # farol: retângulo com o lado de dentro em meia-lua, pisca âmbar na quina
    zb,za=.556,.690; a=lambda y:F([(y,.62)])[0][0]; m=np.radians(np.linspace(90,270,13)); meia=[(a(.442+.067*np.cos(w)),.623+.067*np.sin(w)) for w in m]
    c['farol_pts']=[[(a(.443),zb),(a(.705),zb)],[(a(.710),zb+.004),(a(.712),za-.004)],[(a(.705),za),(a(.443),za)]]+[[meia[k],meia[k+1]] for k in range(0,12,2)]+[[meia[12],(meia[12][0]+.05,meia[12][1])]]
    c['farol']=dict(lente='lente',fundo='refletor',prof=.080,enc=.96,copos=[(a(.485),.623,.058,.055,'baixo'),(a(.655),.623,.034,.060,'seta')])
    c['capo_frente']=[(k,.6935) for k,_ in c['capo_frente']]
    # grade: cinco barras finas, da ponta de um farol à do outro
    f=c['frente_']; ga=a(.340); f.update(g_folga=.004,g_cima=[(0,.690),(ga*.6,.690),(ga,.690)],g_baixo=[(0,.558),(ga*.6,.558),(ga,.558)],ga=ga-.4,barras=[.580,.602,.624,.646,.668],b_inc=0,mat_barra='cromado',esp=.0030,emb=(.624,.032),saia=.225)
    # para-choque de plástico com friso cromado
    c['laminas']=[('f',.392,.522,66,.050,'plastico'),('t',.400,.530,66,.048,'plastico'),('f',.444,.470,66.4,.0530,'cromado'),('t',.452,.478,66.4,.0510,'cromado')]
    k=lat(c,'f',ed+.296,.5555)/c['pc_topo'][-1][0]; c['pc_topo']=[(x*k,.5555) for x,_ in c['pc_topo']]; c['pc_emenda']=[(ed+.296,.5555),(ed+.294,.53),(ed+.288,.49)]; c['placa_f']=.352; c['placa_f_dx']=.030
    # lanterna: meia-lua deitada, reta embaixo, dois gomos
    b=lambda y:T([(y,.68)])[0][0]; w=np.linspace(0,np.pi,25); arco=[(b(.577+.150*np.cos(v)),.616+.143*np.sin(v)**.8) for v in w]
    c['lant_pts']=[[(b(.430),.612),(b(.724),.612)]]+[[arco[k],arco[k+1]] for k in range(0,24,2)]+[[arco[24],(arco[24][0]-.03,.613)]]
    c['lanterna']=dict(lente='lanterna',fundo='refletor',prof=.045,enc=.95,faixas=[(.55,.668,'lente_re'),(.668,.85,'lanterna')],copos=[(b(.530),.706,.030,.030,'freio'),(b(.625),.706,.030,.030,'freio'),(b(.480),.640,.020,.040,'seta')])
    c['placa_t']=.690; c['emb_t']=(.815,.024)
    # coluna C: respiro em meia-lua de 110 mm, em cinco lâminas
    o=[]
    for d,h in ((-.036,.024),(-.018,.038),(0,.043),(.018,.038),(.036,.024)):
        x,z=et-.052+d,.968; o.append([np.array(p) for p in ((x-.0035,z),(x+.0035,z),(x+.0035,z+h),(x-.0035,z+h))])
    c['rasgos']=o
    c['xbanco_t']=-.585; c['xbanco']=-.02
    c['extra'].update(escape=(.46,.215),pisca=(ed+.42,.600),antena=.35)
    c['roda']=dict(tipo='aco',raios=8,aro=.1651,larg=.165,face=.0775)
    k=b(.40); c['letras']=[('CHAVECO','t',k,.800,.020),('KN 1.6','t',-k,.800,.020)]
    return c





def grisalho(_,q,g):
    c=refaz(q); T=lambda l:enrola(c,'t',l); F=lambda l:enrola(c,'f',l); et=c['et']; ed=c['ed']; c['bit']=.769
    # tampa do porta-malas nasce abaixo da base do vidro e sobe até a aba
    k=[p for p in c['curvas']['capo'] if p[0]>-1.45]; c['curvas']['capo']=[(-2.42,1.060),(-2.28,1.066),(-2.10,1.063),(-1.84,1.052),(-1.62,1.049)]+k
    malas_sedan(c,[(-1.764,.600),(-1.86,.632),(-1.98,.646),(-2.14,.650)],(.648,.625),.655); c['mala_rente']=.020; c['passo_lat']=.017
    c['dlo'].update(fim=-1.500,ponta=[(-1.572,1.072)],quebras=[(-1.322,-1.358,.30)])
    # ombro seco e diagonal de 38 graus na porta de trás
    n,t=c['nariz_x'],c['tras_x']; c['calhas']=[]; c['vincos']=[dict(linha=[(n-.12,.765),(ed,.800),(.30,.842),(-.80,.888),(et-.30,.905),(t+.10,.905)],ini=-1.95,fim=n-.25,some=.35,forca=.24,raio=.005,alcance=.11)]
    d=dict(linha=[(-.30,.420),(-.95,.420+.65*.781)],ini=-.93,fim=-.33,some=.14,forca=.42,raio=.005,alcance=.050); c['vincos']+=trilho(c['vincos'][0])+[d]+trilho(d)+cinta(c,-1.55,.95)
    c['raios']=dict(c['raios'],coluna_a=.080)
    # farol: triângulo comprido, ponta para dentro e ponta para o para-lama
    P=[(.385,.703),(.535,.620),(.850,.752)]; a,b,e=F(P); c['farol_pts']=[[a,b],[b,e],[e,a]]
    m=lambda y:F([(y,.68)])[0][0]; c['farol']=dict(lente='lente',fundo='farol_fundo',prof=.110,enc=.92,copos=[(m(.520),.668,.030,.055,'proj'),(m(.615),.686,.028,.055,'proj'),(m(.700),.712,.020,.045,'seta')])
    # capô desce até a dobra fina que liga os faróis
    c['capo_frente']=F([(0,.7135),(.15,.7135),(.30,.7125),(.392,.710)]); la=lat(c,'f',ed+.330,.700)
    c['pc_topo']=denso_f([(0,.6975),(a[0]*.6,.6975)]+F([(.396,.6975),(.520,.640),(.560,.640),(.790,.729)])+[(la,.729)]); c['pc_emenda']=[(ed+.330,.729),(ed+.340,.66),(ed+.352,.58)]
    f=c['frente_']; ga=a[0]-.8; f.update(g_folga=.003,g_cima=[(0,.7105),(ga*.6,.7105),(ga,.7085)],g_baixo=[(0,.7000),(ga*.6,.7000),(ga,.7010)],ga=ga-.5,barras=[.7053],b_inc=0,mat_barra='cromado',esp=.0030,emb=(.660,.037),filetes=6,saia=.195)
    f['bocas']=[F([(0,.500),(.30,.497),(.420,.480),(.560,.262),(.50,.246),(0,.240)]),F([(.660,.290),(.800,.300),(.790,.410)])]; c['placa_f']=.405; c['placa_f_dx']=.012
    # lanterna: dois triângulos encostados pela base
    s=lat(c,'t',-1.880,.955); L=T([(.420,.930),(.655,1.000),(.655,.860)]); c['lant_pts']=[[L[0],L[1]],[L[1],(s,.965)],[(s,.965),L[2]],[L[2],L[0]]]
    u=lambda y:T([(y,.93)])[0][0]; c['lanterna']=dict(lente='lanterna',fundo='refletor',prof=.060,enc=.92,copos=[(u(.600),.930,.032,.040,'freio'),(u(.720),.930,.032,.040,'freio'),(u(.520),.930,.020,.034,'re')])
    zp=.655; xa=et-float(np.sqrt(c['ra']**2-(zp-c['rz'])**2))-.008; c['pt_topo']=denso(c,[(0,zp),(20,zp),(lat(c,'t',xa,zp),zp)]); c['pt_emenda']=[(xa,zp),(xa-.004,.60)]
    c['placa_t']=.760; c['emb_t']=(.905,.037); x=c['extra']; x.pop('barra_luz',None); x.update(tanque=(-1.555,.800,.072),pisca=None,refletor_t=(T([(.62,.42)])[0][0],.420,4.5,.012))
    k=T([(.44,.70)])[0][0]; c['letras']=[('JACANA','t',k,.700,.022),('OX 1.8','t',-k,.700,.022)]
    return c

def cidadao(_,q,g):
    c=refaz(q); T=lambda l:enrola(c,'t',l); F=lambda l:enrola(c,'f',l); et=c['et']; ed=c['ed']; c['bit']=.777; c['raios']=dict(c['raios'],coluna_a=.080)
    # tampa curta: o vidro de trás quase chega à quina
    k=[p for p in c['curvas']['capo'] if p[0]>-1.50]; c['curvas']['capo']=[(-2.46,1.036),(-2.32,1.050),(-2.16,1.045),(-2.00,1.037),(-1.74,1.034)]+k
    zb=.640; malas_sedan(c,[(-1.927,.600),(-2.03,.628),(-2.15,.638)],(.636,.600),zb); c['mala_rente']=.020; c['passo_lat']=.017
    c['dlo'].update(fim=-1.600,ponta=[(-1.690,1.058)],quebras=[(-1.322,-1.358,.30)])
    # dois vincos que sobem 6 graus para trás; no capô, dois vincos que se fecham no bico
    c['calhas']=[]; c['vincos']=[dict(linha=[(1.95,.580),(1.20,.660),(-1.70,.945),(-2.30,1.000)],ini=-1.85,fim=1.25,some=.40,forca=.26,raio=.005,alcance=.10),dict(linha=[(.95,.480),(-1.00,.685)],ini=-.95,fim=.88,some=.30,forca=.34,raio=.005,alcance=.06)]
    c['vincos']+=trilho(c['vincos'][0])+trilho(c['vincos'][1])+cinta(c,-1.65,.93)
    c['vincos_capo']=[dict(linha=[(1.02,.47),(1.60,.31),(2.16,.05)],ini=1.02,fim=2.20,some=.18,forca=.20,raio=.010,lado=1,alcance=.09)]
    c['mac_mat']='cromado'
    # farol: faixa com três dentes na base, sobe para o para-lama
    B=[(.385,.636),(.455,.632),(.472,.650),(.548,.640),(.565,.658),(.640,.652),(.657,.672),(.862,.744)]; a=F(B+[(.720,.750),(.550,.735),(.385,.7185)]); c['farol_pts']=[[a[i],a[(i+1)%len(a)]] for i in range(len(a))]
    m=lambda y:F([(y,.69)])[0][0]; c['farol']=dict(lente='lente',fundo='farol_fundo',prof=.105,enc=.93,copos=[(m(.440),.684,.028,.055,'proj'),(m(.520),.692,.028,.055,'proj'),(m(.600),.702,.028,.055,'proj'),(m(.690),.716,.018,.042,'seta')])
    c['capo_frente']=F([(0,.7230),(.15,.7230),(.30,.7225),(.384,.7215)]); la=lat(c,'f',ed+.335,.722)
    c['pc_topo']=denso_f([(0,.5975)]+F([(.10,.5975),(.340,.6000),(.392,.655),(.640,.668),(.800,.728)])+[(la,.728)]); c['pc_emenda']=[(ed+.335,.728),(ed+.345,.66),(ed+.357,.58)]
    # cratera prata entre os faróis
    f=c['frente_']; ga=a[0][0]-1.0; f.update(g_folga=.003,g_cima=[(0,.7200),(ga*.6,.7200),(ga,.7190)],g_baixo=[(0,.6005),(ga*.55,.6005),(ga,.6350)],ga=ga-.8,barras=[.624,.648,.672,.696],b_inc=.004,mat_barra='aro',esp=.0075,emb=(.660,.039),filetes=5,saia=.195)
    f['bocas']=[F([(0,.500),(.33,.497),(.425,.455),(.480,.300),(.43,.268),(0,.260)]),F([(.600,.300),(.815,.310),(.800,.440)])]; c['placa_f']=.385; c['placa_f_dx']=.012
    # lanterna: rampa de 30 graus, da tampa para o para-lama
    s1=(lat(c,'t',-2.080,.815),.815); s2=(lat(c,'t',-1.930,.962),.962); L=T([(.490,.800),(.725,.978),(.490,.858)]); c['lant_pts']=[[L[0],s1],[s1,s2],[s2,L[1]],[L[1],L[2]],[L[2],L[0]]]
    u=lambda y:T([(y,.86)])[0][0]; c['lanterna']=dict(lente='lanterna',fundo='refletor',prof=.060,enc=.92,copos=[(u(.690),.895,.032,.040,'freio'),(u(.620),.850,.030,.038,'freio'),(u(.545),.832,.020,.034,'re')])
    xa=et-float(np.sqrt(c['ra']**2-(zb-c['rz'])**2))-.008; c['pt_topo']=denso(c,[(0,zb),(20,zb),(lat(c,'t',xa,zb),zb)]); c['pt_emenda']=[(xa,zb),(xa-.004,.58)]
    c['placa_t']=.735; c['emb_t']=(.905,.039); x=c['extra']; x.pop('barra_luz',None); x.update(tanque=(-1.590,.800,.072),pisca=(ed+.43,.640),refletor_t=(T([(.66,.42)])[0][0],.420,5,.010))
    c['roda']=dict(c['roda'],raios=5,paraf=5,janelas=[(.36,1.64,.32,.93),(-.17,.17,.60,.93)])
    k=T([(.40,.68)])[0][0]; c['letras']=[('CIDADAO','t',k,.675,.022),('ZL 2.0','t',-k,.675,.022)]
    return c



def _48x(_,q,g):
    c=refaz(q); T=lambda l:enrola(c,'t',l); F=lambda l:enrola(c,'f',l); et=c['et']; ed=c['ed']; c['bit']=.7385; c['raios']=dict(c['raios'],coluna_a=.075,quina_f=.25,ombro=.075)
    # cupê: tampa comprida e reta, abaixo da base do vidro
    k=[p for p in c['curvas']['capo'] if -1.15<p[0]<1.0]+[(1.22,.873),(1.55,.830),(1.85,.779),(2.03,.733),(2.18,.655)]; c['curvas']['capo']=[(-2.46,.946),(-2.30,.963),(-2.05,.963),(-1.80,.960),(-1.60,.956),(-1.36,.954)]+k
    zb=.612; malas_sedan(c,[(-1.523,.600),(-1.70,.628),(-1.95,.640),(-2.15,.640)],(.636,.606),zb); c['mala_rente']=.020; c['passo_lat']=.017
    # coluna de trás em ângulo reto; coluna do meio fina
    c['dlo'].update(fim=-1.120,ponta=[],quebras=[],raio=.006); c['larg_b']=.080
    # vinco fino na altura da maçaneta e dois cortes a 60 graus atrás da roda
    c['calhas']=[]; c['vincos']=[dict(linha=[(2.00,.690),(ed,.742),(.50,.782),(-.60,.800),(et,.808),(-2.30,.806)],ini=-2.26,fim=1.98,some=.10,forca=.24,raio=.004,alcance=.12)]; c['vincos']+=trilho(c['vincos'][0])+cinta(c,-1.45,.62)
    c['vincos_capo']=[dict(linha=[(.74,.52),(1.45,.37),(2.05,.150),(2.40,.08)],ini=.72,fim=2.45,some=.15,forca=.20,raio=.010,lado=1,alcance=.09)]
    c['conchas']=[(c['colb']+.115,.752,.085,.028,.011)]; c['mac_mat']='pintura'; c['rasgos']=rasgos_gemeos(.880,.600,alt=.090,larg=.008,graus=30,vao=.034)
    # farol: pálpebra reta em cima, dois dentes embaixo, dois copos redondos
    a=F([(.400,.610),(.462,.610),(.476,.587),(.548,.587),(.562,.610),(.618,.610),(.632,.587),(.780,.598),(.787,.684),(.600,.692),(.400,.694)]); c['farol_pts']=[[a[i],a[(i+1)%len(a)]] for i in range(len(a))]
    m=lambda y:F([(y,.65)])[0][0]; c['farol']=dict(lente='lente',fundo='farol_fundo',prof=.110,enc=.95,copos=[(m(.476),.643,.042,.070,'proj'),(m(.592),.643,.042,.070,'baixo'),(m(.705),.640,.030,.060,'seta')])
    # etiqueta: pentágono de ponta para cima, o bico do capô acompanha
    c['capo_frente']=F([(0,.7160),(.065,.7070),(.133,.6975),(.250,.6970),(.398,.6970)])
    f=c['frente_']; ga=F([(.124,.64)])[0][0]; f.update(g_folga=.003,g_cima=F([(0,.7130),(.065,.7040),(.126,.6945)]),g_baixo=F([(0,.562),(.06,.562),(.118,.566)]),ga=ga-.6,barras=[.584,.606,.628,.650,.672,.692],b_inc=0,mat_barra='cromado',esp=.0045,emb=(.632,.034),filetes=4,saia=.205)
    zp=.5555; xf=ed+float(np.sqrt(c['ra']**2-(zp-c['rz'])**2))+.008; la=lat(c,'f',xf,zp); c['pc_topo']=[(la*t,zp) for t in np.linspace(0,1,9)]; c['pc_emenda']=[(xf,zp),(xf+.004,.50),(xf+.014,.42)]
    f['bocas']=[F([(0,.388),(.31,.386),(.350,.365),(.325,.288),(0,.280)]),F([(.450,.300),(.590,.300),(.620,.350),(.535,.392),(.450,.365)])]; c['placa_f']=.468; c['placa_f_dx']=.014
    # lanterna: L deitado, ré clara em cima
    s1=(lat(c,'t',-2.010,.742),.742); s2=(lat(c,'t',-1.975,.872),.872); L=T([(.480,.742),(.655,.884),(.655,.814),(.480,.810)]); c['lant_pts']=[[L[0],s1],[s1,s2],[s2,L[1]],[L[1],L[2]],[L[2],L[3]],[L[3],L[0]]]
    u=lambda y:T([(y,.80)])[0][0]; c['lanterna']=dict(lente='lanterna',fundo='refletor',prof=.055,enc=.93,faixas=[(.60,.832,'lanterna'),(.832,1.0,'lente_re')],copos=[(u(.715),.784,.034,.040,'freio'),(u(.585),.776,.024,.034,'freio'),(u(.720),.856,.018,.034,'seta')])
    xa=et-float(np.sqrt(c['ra']**2-(zb-c['rz'])**2))-.008; c['pt_topo']=denso(c,[(0,zb),(20,zb),(lat(c,'t',xa,zb),zb)]); c['pt_emenda']=[(xa,zb),(xa-.004,.55)]
    c['placa_t']=.700; c['emb_t']=(.862,.036); x=c['extra']; x.pop('barra_luz',None); x.update(tanque=(-1.700,.720,.070),pisca=(ed-.47,.700),refletor_t=(T([(.62,.40)])[0][0],.400,4.5,.010))
    c['roda']=dict(c['roda'],raios=5,paraf=5,janelas=[(.36,1.64,.30,.93),(-.13,.13,.36,.93)])
    c['apoio_t']=False; c['xbanco']+=.05; c['xbanco_t']=c['xbanco']-.68
    k=T([(.40,.66)])[0][0]; c['letras']=[('48X','t',k,.655,.024),('S 3.0','t',-k,.655,.024)]
    return c

def travessa(_,q,g):
    c=refaz(q); c['moldura']=8; T=lambda l:enrola(c,'t',l); F=lambda l:enrola(c,'f',l); et=c['et']; ed=c['ed']
    # corpo de SUV: ombro seco, cabine larga atrás, capô plano que cai só no fim
    c['raios']=dict(c['raios'],ombro=.070,teto=.090,coluna_c=.060,coluna_a=.080); c['queda']=(.235,.085)
    c['curvas']['cabine']=[(x,y+.030*min(1,max(0,(-.9-x)/.8))) for x,y in c['curvas']['cabine']]
    c['curvas']['capo']=[p for p in c['curvas']['capo'] if p[0]<1.60]+[(1.80,1.012),(1.95,.975),(2.06,.930),(2.14,.870),(2.21,.790)]
    c['dlo'].update(fim=-1.250,ponta=[(-1.335,1.350),(-1.405,1.190)],quebras=[(.56,.535,0),(-1.085,-1.110,-.012)])
    tampa_vidro(c,[(.545,1.060),(.545,.900),(.560,.780),(.545,.640)],1.120)
    c['tampa_base']=T([(.545,.640),(.505,.606),(.28,.592),(0,.590)])
    # dois vincos que se cruzam a 30 graus atrás: a travessa
    c['passo_tampa']=.013; c['calhas']=[]; c['vincos']=[dict(linha=[(1.95,.930),(1.2,.965),(.30,.985),(-.70,1.000),(-1.90,1.010)],ini=-1.86,fim=1.72,some=.40,forca=.22,raio=.005,alcance=.10)]
    d=dict(linha=[(-.40,.470),(-1.25,.470+.85*.5774)],ini=-1.20,fim=-.45,some=.16,forca=.34,raio=.005,alcance=.060); c['vincos']+=trilho(c['vincos'][0])+[d]+trilho(d)+cinta(c,-1.80,.95)
    c['friso']=[]; c['conchas']=[(c['colb']+.080,.905,.085,.032,.014),(et+.360,.925,.085,.032,.014)]
    c['abas']=dict(larg=.058,soleira=.385,sai=.007); c['rack']=dict(x0=-1.42,x1=.22,y0=.530,y1=.545,alt=.030,dupla=True)
    # farol retangular de 430 x 140 com dois módulos
    s=lat(c,'f',1.865,.80); P=F([(.412,.742),(.720,.748)]); R=F([(.720,.888),(.412,.884)])
    c['farol_pts']=[P,[P[1],(s,.768)],[(s,.768),(s+1.0,.868)],[(s+1.0,.868),R[0]],R,[R[1],P[0]]]
    m=lambda y:F([(y,.81)])[0][0]; c['farol']=dict(lente='lente',fundo='farol_fundo',prof=.110,enc=.93,copo_larg=1.,copos=[(m(.480),.815,.045,.055,'proj'),(m(.605),.817,.045,.055,'proj'),(m(.715),.820,.022,.045,'seta')])
    c['capo_frente']=[(0,.8875),(10,.8875),(20,.8872),(27,.8870),(33,.8905)]
    c['pc_topo']=denso_f([(0,.722),(P[0][0]-.8,.722),(P[0][0],.7455),(P[1][0],.7515),(s-1,.770),(s+.3,.772)]); c['pc_emenda']=[(1.858,.772),(1.800,.695),(1.735,.590),(1.690,.490)]
    f=c['frente_']; ga=P[0][0]-.7; f.update(g_folga=.003,g_cima=[(0,.8835),(ga*.6,.8835),(ga,.8830)],g_baixo=[(0,.7260),(ga*.6,.7260),(ga,.7260)],ga=ga-.5,barras=[.768,.838],b_inc=0,mat_barra='cromado',esp=.0045,emb=(.803,.046),filetes=3,saia=.392)
    f['bocas']=[F([(0,.545),(.30,.545),(.400,.535),(.385,.458),(.33,.452),(0,.452)])]; c['placa_f']=.632; c['placa_f_dx']=.010
    b=lambda y0,y1,z0,z1:F([(y0,z0),(y1,z0),(y1,z1),(y0,z1)])
    c['chapas']=[dict(ch='f',pts=[P[0],P[1],(s-3,.766),(s-3,.757),(P[1][0],.7385),(P[0][0],.7325)],sai=.004,mat='cromado',canto=0),
      dict(ch='f',pts=[(0,.250),(F([(.44,.25)])[0][0],.250),(F([(.50,.345)])[0][0],.345),(0,.345)],sai=.009,mat='aro',canto=.012,centro=True),
      dict(ch='f',pts=b(.545,.655,.425,.560),sai=.004,canto=.010),dict(ch='f',pts=b(.572,.590,.438,.548),sai=.008,mat='lente_re',canto=.003),dict(ch='f',pts=b(.612,.630,.438,.548),sai=.008,mat='lente_re',canto=.003)]
    # dois quadrados de 130 mm por lado, régua preta apagada entre eles
    s=lat(c,'t',-1.835,.98); L=T([(.560,.905),(.700,.905)]); U=T([(.700,1.050),(.560,1.050)]); c['lant_pts']=[L,[L[1],(s,.905)],[(s,.905),(s,1.045)],[(s,1.045),U[0]],U,[U[1],L[0]]]
    n=lambda y:T([(y,.98)])[0][0]; a0=n(.560); w=(s-a0); c['lant_tira']=[(a0+w*.47,a0+w*.53)]; c['lanterna']=dict(lente='lanterna',fundo='refletor',prof=.050,enc=.95,copo_larg=1.,copos=[(a0+w*.235,.977,.044,.034,'q_freio'),(a0+w*.715,.977,.044,.046,'q_freio')])
    r=n(.538); c['chapas']+=[dict(ch='t',pts=[(0,.932),(r,.932),(r,1.022),(0,1.022)],sai=.004,mat='preto_liso',canto=0,centro=True,peca='tampa'),dict(ch='t',pts=[(0,.285),(n(.40),.285),(n(.46),.360),(0,.360)],sai=.008,mat='aro',canto=.012,centro=True)]
    e=lat(c,'t',-1.735,.735); c['pt_topo']=denso(c,[(0,.582),(18,.584),(30,.600),(36,.640),(40,.705),(46,.728),(e,.735)]); c['pt_emenda']=[(-1.735,.735),(-1.712,.66),(-1.675,.56)]; c['saia_t']=.430
    c['placa_t']=.800; c['placa_t_dx']=.010; c['emb_t']=(.977,.034)
    c['extra'].update(tanque=(-1.590,.880,.070),pisca=None,antena=-1.30,escape=(.47,.235),refletor_t=(T([(.68,.47)])[0][0],.470,4.,.011))
    c['roda']=dict(tipo='liga',raios=5,aro=.2159,larg=.205,face=.088,janelas=((-.15,.15,.34,.93),(.33,1.67,.32,.94)),paraf=5)
    k=T([(.40,.690)])[0][0]; c['letras']=[('NEBLINA','t',k,.680,.024),('DK TURBO','t',-k,.680,.018)]
    return c

def renegociado(_,q,g):
    from shapely.geometry import Polygon
    c=refaz(q); T=lambda l:enrola(c,'t',l); F=lambda l:enrola(c,'f',l); et=c['et']; ed=c['ed']; k_=.0139
    # caixa: cantos curtos, lados em pé, capô plano com os cantos rebaixados 20 mm
    c['raios']=dict(c['raios'],quina_f=.170,quina_t=.120,ombro=.070,teto=.085,coluna_c=.060,coluna_a=.080); c['queda']=(.170,.060); c['teto_lado']=.590
    c['curvas']['cabine']=[(x,y+.028*min(1,max(0,(-.9-x)/.8))) for x,y in c['curvas']['cabine']]
    c['curvas']['capo']=[p for p in c['curvas']['capo'] if p[0]<1.50]+[(1.70,1.082),(1.88,1.062),(2.00,1.034),(2.08,.985),(2.14,.910),(2.20,.800)]
    c['vincos_capo']=[dict(linha=[(.95,.560),(1.5,.520),(2.05,.470)],ini=.95,fim=2.10,some=.14,forca=.42,raio=.010,lado=1,alcance=.110)]
    c['dlo'].update(fim=-1.080,ponta=[(-1.150,1.450),(-1.190,1.230)],quebras=[(.47,.445,0)])
    tampa_vidro(c,[(.592,1.080),(.592,.860),(.594,.780),(.580,.660)],1.160)
    c['tampa_base']=T([(.580,.660),(.540,.626),(.28,.612),(0,.610)])
    c['calhas']=[]; c['passo_tampa']=.013; c['passo_lat']=.015; c['vincos']=[dict(linha=[(1.9,.975),(.8,.980),(-.6,.980),(-1.9,.980)],ini=-1.86,fim=1.70,some=.35,forca=.26,raio=.005,alcance=.10)]; c['vincos']+=trilho(c['vincos'][0])+cinta(c,-1.80,.90)
    c['friso']=[]; c['conchas']=[(c['colb']+.080,.895,.088,.034,.015),(et+.360,.900,.088,.034,.015)]; c['mac_mat']='plastico'
    c['abas']=dict(larg=.050,soleira=.400,sai=.010,forma='trapezio'); c['rack']=dict(x0=-1.48,x1=.30,y0=.585,y1=.590,alt=.045,mat='plastico'); c['moldura_pb']=.040
    # farol: triângulo arredondado, ponta para baixo, um copo só
    P=F([(.462,.966),(.752,.966),(.607,.752)]); c['farol_pts']=contorno(Polygon([(a*k_,z) for a,z in P]).buffer(-.036).buffer(.036))
    m=F([(.607,.895)])[0][0]; c['farol']=dict(lente='lente',fundo='farol_fundo',prof=.115,enc=.94,copos=[(m,.898,.058,.060,'baixo')])
    c['capo_frente']=[(0,.9695),(10,.9695),(20,.9695),(30,.9695),(m,.9700)]; c['capo_lado']=[p for p in c['capo_lado'] if p[0]<1.75]+[(1.85,.660),(1.985,.602)]
    s=lat(c,'f',1.735,.750); c['pc_topo']=denso_f([(0,.742),(20,.742),(P[2][0]-7,.742),(P[2][0],.7415),(P[2][0]+7,.742),(s,.750)]); c['pc_emenda']=[(1.735,.750),(1.700,.680),(1.655,.580),(1.625,.500)]
    # chapa parafusada na cor do carro com quatro janelas
    f=c['frente_']; ga=F([(.398,.86)])[0][0]; f.update(g_folga=.003,g_cima=[(0,.930),(ga*.6,.930),(ga,.930)],g_baixo=[(0,.800),(ga*.6,.800),(ga,.800)],ga=ga-.5,barras=[],b_inc=0,emb=(.865,.036),filetes=2,saia=.560)
    b=lambda y0,y1,z0,z1,d=0:F([(y0+d,z0),(y1-d,z0),(y1,z1),(y0,z1)]); ha=F([(.415,.86)])[0][0]
    f['bocas']=[F([(0,.430),(.26,.430),(.350,.424),(.320,.318),(0,.312)]),F([(.585,.385),(.685,.385),(.685,.485),(.585,.485)])]; c['placa_f']=.655; c['placa_f_dx']=.012
    c['chapas']=[dict(ch='f',pts=[(0,.788),(ha,.788),(ha,.942),(0,.942)],sai=.004,aba=.022,mat='pintura',peca='grade',canto=.010,canto_furo=.010,centro=True,furos=[b(.052,.212,.815,.915,.012),b(.236,.390,.815,.915,.012)])]
    c['chapas']+=[dict(ch='f',pts=b(.405,.475,.465,.535),sai=.022,mat='aro',canto=.012,furos=[b(.422,.458,.482,.518)],canto_furo=.008)]
    # lanterna quadrada: máscara preta com o triângulo e a barra vazados
    e=lat(c,'t',-1.965,.96); a0=T([(.622,.96)])[0][0]; w=e-a0; c['lant_pts']=[[(a0,.852),(e,.852)],[(e,.852),(e,1.076)],[(e,1.076),(a0,1.076)],[(a0,1.076),(a0,.852)]]
    A=lambda u:a0+w*u; c['lanterna']=dict(lente='lanterna',fundo='refletor',prof=.050,enc=.95,copos=[(A(.5),1.000,.034,.034,'freio')])
    c['chapas']+=[dict(ch='t',pts=[(A(.008),.8535),(A(.992),.8535),(A(.992),1.0745),(A(.008),1.0745)],sai=.003,mat='preto_liso',peca='lanterna',canto=.003,canto_furo=.006,furos=[[(A(.14),1.048),(A(.86),1.048),(A(.5),.918)],[(A(.16),.878),(A(.84),.878),(A(.84),.898),(A(.16),.898)]])]
    n=lambda y,z=.9:T([(y,z)])[0][0]; c['chapas']+=[dict(ch='t',pts=[(0,.888),(n(.080),.888),(n(.080),.922),(0,.922)],sai=.016,mat='plastico',peca='tampa',canto=.008,centro=True)]
    c['chapas']+=[dict(ch='l',pts=[(-1.300,1.440),(-1.500,1.440),(-1.400,1.262)],sai=.0015,mat='preto_liso',canto=.020)]
    s=lat(c,'t',-1.735,.750); c['pt_topo']=denso(c,[(0,.602),(18,.604),(30,.622),(36,.664),(40,.722),(46,.744),(s,.750)]); c['pt_emenda']=[(-1.735,.750),(-1.700,.680),(-1.655,.580)]; c['saia_t']=.560
    c['placa_t']=.785; c['placa_t_dx']=.010; c['emb_t']=(1.020,.036)
    c['extra'].update(tanque=(-1.600,.880,.075),pisca=None,antena=-1.45,escape=(.47,.235),refletor_t=(T([(.68,.47)])[0][0],.470,4.,.012),brake3=None)
    c['roda']=dict(tipo='liga',raios=5,aro=.2032,larg=.215,face=.090,janelas=((.42,1.58,.30,.84),),paraf=5)
    k=T([(.43,.690)])[0][0]; c['letras']=[('LAMPIAO','t',k,.690,.030),('PICADA 1.8','t',-k,.690,.020)]
    return c

def vicinal(_,q,g):
    c=refaz(q); T=lambda l:enrola(c,'t',l); F=lambda l:enrola(c,'f',l); et=c['et']; ed=c['ed']
    # cabine de hatch até a coluna de trás; dali para trás, borda reta de caçamba
    c['tipo']='sedan'; c['centro']=dict(f=c['centro']['f'],t=(-1.60,0,.62)); c['coroa']=.045; c['cf']=(.12,.13); c['ct']=(.045,.030)
    c['raios']=dict(c['raios'],quina_f=.200,quina_t=.085,ombro=.070,ombro_t=.030,teto=.090,coluna_c=.070,coluna_a=.080,cinta=.008); c['queda']=(.235,.085)
    c['curvas']['cabine']=[(1.30,.760),(.90,.800),(.40,.822),(-.10,.826),(-.60,.818),(-1.0,.806)]
    c['curvas']['capo']=[(-2.45,1.108),(-2.0,1.112),(-1.5,1.114),(-.95,1.114),(-.5,1.108),(.2,1.100),(.80,1.108),(1.18,1.108),(1.45,1.075),(1.75,1.030),(1.95,.985),(2.08,.930),(2.18,.855),(2.26,.760)]
    c['curvas']['tras']=[(.14,-2.12),(.24,-2.20),(.34,-2.250),(.44,-2.280),(.56,-2.281),(.66,-2.276),(.71,-2.262),(.85,-2.262),(1.0,-2.262),(1.12,-2.258),(1.3,-2.24)]
    c['passo_lat']=.016; c['passo_tampa']=.011; c['calhas']=[]; c['mala_lado']=[(-1.0,.655),(-1.6,.660),(-2.10,.662),(-2.20,.660)]
    n=lambda y,z:T([(y,z)])[0][0]; c['tampa_base']=T([(.676,.700),(.45,.700),(.2,.700),(0,.700)]); c['tampa']=[(n(.676,z),z) for z in (1.0,.92,.84,.76,.700)]
    c['cacamba']=dict(x_vao=-.945,vao=.007,x0=-1.000,x1=-2.196,piso=.523,borda=1.075,larg=1.363,y_boca=.655,caixa_y=.5295,caixa_alt=.245,caixa_c=.71,capa_y=.742,labio=-2.206,tampa_y=.676,tampa_z=(.700,1.078),vidro=[(.50,1.160),(.575,1.185),(.520,1.440),(.44,1.462)],arco=dict(x0=-1.045,x1=-1.42,y=.698,y_topo=.575,z=1.500,recuo=.055))
    c['porta_t_fim']=[(.545,1.20),(.520,1.06),(.500,.92),(.497,.78),(.520,.62),(.570,.47),(.640,.34),(.690,.243)]; c['porta_t_topo']=.060
    c['dlo'].update(fim=-.665,ponta=[(-.715,1.340),(-.762,1.165)],quebras=[(.60,.575,0)])
    c['vincos']=[dict(linha=[(2.0,.930),(1.3,.965),(.3,.985),(-.90,.995),(-2.25,.995)],ini=-2.25,fim=1.80,some=.35,forca=.24,raio=.005,alcance=.10)]; c['vincos']+=trilho(c['vincos'][0])+cinta(c,-.90,1.0)
    c['conchas']=[(c['colb']+.080,.900,.088,.034,.014),(-.655,.915,.088,.034,.014)]; c['friso']=[(.010,.880,.425),(-.60,-.055,.425)]; c['friso_larg']=.036
    c['abas']=dict(larg=.055,soleira=.300,sai=.010,forma='trapezio')
    # farol com degrau de 18 mm, três módulos em escada
    s=lat(c,'f',1.905,.82); P=F([(.420,.745),(.598,.745),(.602,.763),(.740,.766)]); R=F([(.740,.889),(.617,.889),(.613,.871),(.420,.868)])
    c['farol_pts']=[[P[0],P[1]],[P[1],P[2]],[P[2],P[3]],[P[3],(s,.778)],[(s,.778),(s+.6,.882)],[(s+.6,.882),R[0]],[R[0],R[1]],[R[1],R[2]],[R[2],R[3]],[R[3],P[0]]]
    m=lambda y:F([(y,.81)])[0][0]; c['farol']=dict(lente='lente',fundo='farol_fundo',prof=.100,enc=.93,copo_larg=1.,copos=[(m(.475),.806,.034,.045,'q_baixo'),(m(.572),.809,.034,.045,'q_baixo'),(m(.676),.826,.034,.050,'q_baixo')])
    c['capo_frente']=denso_f([(0,.8715),(10,.8715),(20,.8715),(R[2][0]-.4,.8720),(R[1][0]+.4,.8915),(R[1][0]+4,.8925)],.4)
    c['pc_topo']=denso_f([(0,.655),(P[0][0]-1.2,.655),(P[0][0]-.2,.7480),(P[1][0],.7480),(P[2][0]+.2,.7660),(P[3][0],.7695),(s-1,.780),(s+.4,.782)]); c['pc_emenda']=[(1.898,.782),(1.850,.700),(1.790,.590),(1.745,.490)]
    f=c['frente_']; ga=P[0][0]-.03; f.update(g_folga=.003,g_cima=[(0,.868),(ga*.6,.868),(ga,.868)],g_baixo=[(0,.660),(ga*.6,.660),(ga,.660)],ga=ga-.5,barras=[],b_inc=0,emb=(.755,.037),emb_y=.330,filetes=3,saia=.640)
    f['bocas']=[F([(0,.385),(.36,.385),(.440,.378),(.415,.300),(.36,.294),(0,.294)])]; c['placa_f']=.500; c['placa_f_dx']=.012
    c['rasgos_mat']='aro'; c['rasgos_f']=[(-.385,-.205,.755,.075),(-.160,-.020,.755,.075),(.025,.125,.755,.075),(.170,.230,.755,.075)]
    b=lambda y0,y1,z0,z1:F([(y0,z0),(y1,z0),(y1,z1),(y0,z1)])
    c['chapas']=[dict(ch='f',pts=[(0,.236),(F([(.42,.25)])[0][0],.236),(F([(.48,.30)])[0][0],.284),(0,.284)],sai=.010,mat='aro',canto=.012,centro=True),
      dict(ch='f',pts=b(.590,.720,.400,.485),sai=.004,mat='preto_liso',canto=.012),dict(ch='f',pts=b(.612,.698,.422,.463),sai=.008,mat='lente_re',canto=.006)]
    # lanterna: máscara preta com três blocos em escada
    s=lat(c,'t',-2.120,.90); a0=n(.694,.90); w=s-a0; A=lambda u:a0+w*u; bl=lambda u,z0,z1:[(A(u),z0),(A(.95),z0),(A(.95),z1),(A(u),z1)]
    c['lant_pts']=[[(a0,.746),(s,.746)],[(s,.746),(s,1.040)],[(s,1.040),(a0,1.040)],[(a0,1.040),(a0,.746)]]
    c['lanterna']=dict(lente='lanterna',fundo='refletor',prof=.045,enc=.95,copo_larg=1.,copos=[(A(.42),.990,.034,.034,'q_freio'),(A(.48),.893,.034,.034,'q_freio'),(A(.54),.796,.030,.034,'q_freio')])
    c['chapas']+=[dict(ch='t',pts=[(A(.006),.7475),(A(.994),.7475),(A(.994),1.0385),(A(.006),1.0385)],sai=.003,mat='preto_liso',peca='lanterna',canto=.003,canto_furo=.007,furos=[bl(.06,.950,1.028),bl(.17,.853,.934),bl(.28,.758,.837)])]
    c['chapas']+=[dict(ch='t',pts=[(0,.300),(n(.44,.31),.300),(n(.50,.37),.372),(0,.372)],sai=.008,mat='aro',canto=.012,centro=True),dict(ch='t',pts=[(0,.655),(n(.52,.66),.655),(n(.52,.66),.676),(0,.676)],sai=.003,mat='preto_liso',canto=.004,centro=True)]
    c['chapas']+=[dict(ch='t',pts=[(0,1.041),(n(.075,1.04),1.041),(n(.075,1.04),1.061),(0,1.061)],sai=.012,mat='plastico',peca='tampa',canto=.006,centro=True)]
    e=lat(c,'t',-1.800,.690); c['pt_topo']=denso_f([(0,.693),(n(.60,.69),.693),(n(.72,.69),.693),(e,.690)]); c['pt_emenda']=[(-1.800,.690),(-1.775,.620),(-1.735,.520)]; c['saia_t']=.720
    c['placa_t']=.800; c['placa_t_dx']=.006; c['emb_t']=(.905,.025)
    c['extra'].update(tanque=(-1.120,.900,.072),pisca=None,antena=-.60,escape=(.50,.240),refletor_t=(n(.70,.60),.600,3.,.012),brake3=None,difusor=None,barra_luz=None)
    c['roda']=dict(tipo='liga',raios=5,aro=.1905,larg=.205,face=.084,janelas=((.36,1.64,.34,.90),),paraf=5)
    c['xbanco_t']=max(c['xbanco_t'],-.440)
    return c



def espigao(_,q,g):
    c=refaz(q); c['centro']['t']=(-1.395,0,.60); T=lambda l:enrola(c,'t',l); F=lambda l:enrola(c,'f',l); et=c['et']; ed=c['ed']; c['raios']=dict(c['raios'],coluna_a=.075,quina_f=.20,quina_t=.16,ombro=.080,teto=.105)
    # capô chato, tampa comprida e reta
    k=[p for p in c['curvas']['capo'] if -1.25<p[0]<.95]+[(1.20,.872),(1.55,.826),(1.85,.775),(2.02,.735),(2.17,.665)]; c['curvas']['capo']=[(-2.45,.938),(-2.32,.958),(-2.10,.968),(-1.85,.970),(-1.65,.968),(-1.48,.966)]+k
    zb=.640; malas_sedan(c,[(-1.560,.600),(-1.72,.626),(-1.95,.636),(-2.18,.636)],(.632,.610),zb); c['mala_rente']=.020; c['passo_lat']=.014
    c['dlo'].update(fim=-1.080,ponta=[(-1.165,1.020)],quebras=[]); c['larg_b']=.080
    # ombro de trás largo; vinco fino na altura da maçaneta
    c['calhas']=[]; c['vincos']=[dict(linha=[(2.05,.690),(ed,.752),(.50,.780),(-.60,.796),(et,.812),(-2.38,.806)],ini=-2.30,fim=1.98,some=.12,forca=.26,raio=.005,alcance=.13)]; c['vincos']+=trilho(c['vincos'][0])+cinta(c,-1.50,.75)
    c['vincos_capo']=[dict(linha=[(.80,.56),(1.45,.47),(2.05,.36),(2.40,.33)],ini=.78,fim=2.45,some=.15,forca=.24,raio=.012,lado=1,alcance=.10)]
    c['conchas']=[(c['colb']+.110,.745,.085,.026,.010)]; c['mac_mat']='pintura'
    # três fendas em pé no alto do para-lama
    fendas=[[(x+.022,.755),(x+.008,.755),(x-.014,.640),(x,.640)] for x in (.905,.868,.831)]
    # farol: trapézio, máscara escura com três barras a 10 graus
    P=F([(.415,.602),(.640,.594),(.800,.628),(.838,.716),(.600,.708),(.415,.694)]); c['farol_pts']=[[P[i],P[(i+1)%6]] for i in range(6)]
    m=lambda y:F([(y,.65)])[0][0]; c['farol']=dict(lente='lente',fundo='farol_fundo',prof=.110,enc=.95,copo_larg=1.3,copos=[(m(.490),.648,.036,.060,'q_baixo'),(m(.600),.652,.036,.060,'q_baixo'),(m(.705),.664,.032,.050,'q_seta')])
    b=lambda y0,z0:F([(y0,z0),(y0+.092,z0+.016),(y0+.098,z0+.056),(y0+.006,z0+.040)])
    c['chapas']=[dict(ch='f',pts=[(P[0][0]+.5,.6055),(P[1][0],.5985),(P[2][0]-.4,.6310),(P[3][0]-.8,.7125),(P[4][0],.7040),(P[5][0]+.5,.6905)],sai=.0036,mat='preto_liso',peca='farol',canto=.004,canto_furo=.006,furos=[b(.440,.618),b(.552,.622),b(.664,.630)])]
    c['capo_frente']=F([(0,.6990),(.20,.6990),(.33,.6980),(.412,.6965),(.60,.7110),(.70,.7140)])
    f=c['frente_']; ga=P[0][0]-.6; g_=lambda y:F([(y,.64)])[0][0]; f.update(g_folga=.003,g_cima=[(0,.6965),(ga*.6,.6960),(ga,.6935)],g_baixo=[(0,.603),(ga*.6,.603),(ga,.6035)],ga=ga-.5,barras=[],b_inc=0,emb=(.650,.034),filetes=3,saia=.165)
    c['chapas']+=[dict(ch='f',pts=[(g_(y)-.35,.606),(g_(y)+.35,.606),(g_(y)+.35,.693),(g_(y)-.35,.693)],sai=.006,mat='aro_escuro',peca='grade',canto=.001) for y in (.165,)]
    xf=ed+float(np.sqrt(c['ra']**2-(.600-c['rz'])**2))+.010; la=lat(c,'f',xf,.600); c['pc_topo']=denso_f([(0,.5995),(P[0][0]-1,.5995),(P[0][0]+.5,.5980),(P[1][0],.5925),(P[2][0]-1,.6215),(la,.6245)]); c['pc_emenda']=[(xf,.6245),(xf+.004,.55),(xf+.014,.44)]
    f['bocas']=[F([(0,.445),(.40,.442),(.452,.420),(.425,.285),(.39,.272),(0,.268)]),F([(.560,.300),(.690,.312),(.715,.400),(.640,.440),(.540,.436)])]; c['placa_f']=.520; c['placa_f_dx']=.012
    # lanterna: tigela, reta em cima e redonda embaixo, com aro
    from shapely.geometry import Polygon; k_=.0139; a0,a1=T([(.430,.80)])[0][0]*k_,lat(c,'t',-2.300,.80)*k_
    v=np.linspace(0,np.pi,40); L=Polygon([(a0+(a1-a0)/2*(1-np.cos(t)*1.),.800-.082*np.sin(t)**.80) for t in v]+[(a1,.862),(a0,.862)]).buffer(-.010).buffer(.010); c['lant_pts']=contorno(L)
    pt=lambda g:[(x/k_,z) for x,z in g.exterior.coords[:-1]]; am=(a0+a1)/2/k_; dl=(a1-a0)/k_
    c['lanterna']=dict(lente='lanterna',fundo='refletor',prof=.055,enc=.94,copos=[(am-dl*.20,.800,.030,.038,'freio'),(am+dl*.20,.800,.030,.038,'freio')])
    c['chapas']+=[dict(ch='t',pts=pt(L.buffer(-.016)),sai=.002,mat='preto_liso',peca='lanterna',canto=0,furos=[pt(L.buffer(-.026))])]
    c['chapas']+=[dict(ch='l',pts=p,sai=.0022,mat='preto',peca='paralama',canto=.002) for p in fendas]
    # para-choque de trás, extrator e placa embaixo
    xa=et-float(np.sqrt(c['ra']**2-(zb-c['rz'])**2))-.008; c['pt_topo']=denso(c,[(0,zb),(20,zb),(lat(c,'t',xa,zb),zb)]); c['pt_emenda']=[(xa,zb),(xa-.004,.55)]
    c['chapas']+=[dict(ch='t',pts=T([(0,.250),(.53,.250),(.585,.296),(.555,.340),(0,.340)]),sai=.003,mat='plastico',canto=.012,centro=True),dict(ch='f',pts=F([(0,.172),(.62,.176),(.66,.205),(0,.200)]),sai=.016,mat='plastico',canto=.004,centro=True)]
    c['chapas']+=[dict(ch='l',pts=[(et+.420,.170),(ed-.420,.170),(ed-.420,.236),(et+.420,.236)],sai=.012,mat='pintura',canto=.010)]
    for x in (-.50,-.43,-.36): c['chapas'].append(dict(ch='l',pts=[(x,.190),(x+.045,.190),(x+.055,.216),(x+.010,.216)],sai=.0135,mat='preto',canto=.002))
    c['placa_t']=.480; c['placa_t_dx']=.012; c['emb_t']=(.900,.032); x=c['extra']; x.pop('barra_luz',None); x.pop('difusor',None); x.update(tanque=(-1.700,.760,.070),pisca=(ed-.52,.600),refletor_t=(T([(.66,.40)])[0][0],.400,4.5,.012),escape=(.46,.235)); c['escape_duplo']=False
    c['asa']=dict(meia=.675,x=-2.270,z=1.145,corda=.185,degrau=.040,y0=.40,y1=.50,pe_y=.455,pe_corda=.055,pe_esp=.012)
    c['roda']=dict(c['roda'],tipo='liga',raios=6,paraf=5,janelas=[(.20,1.80,.36,.90)])
    c['apoio_t']=False; c['xbanco']+=.05; c['xbanco_t']=c['xbanco']-.68; c['encosto_baixa']=.115; c['placas_dy']=-.095
    u=T([(.33,.90)])[0][0]; c['letras']=[('ESPIGAO','t',u,.890,.020),('BT6','t',-u,.890,.022)]
    return c

def bocha(_,q,g):
    c=refaz(q); c['moldura']=8; T=lambda l:enrola(c,'t',l); F=lambda l:enrola(c,'f',l); et=c['et']; ed=c['ed']; k_=.0139
    c['dlo'].update(fim=-1.035,ponta=[(-1.115,1.225),(-1.170,1.120)],quebras=[(.50,.477,0),(-.905,-.928,-.012)])
    tampa_vidro(c,[(.612,.93),(.606,.79),(.590,.668)],1.055)
    c['tampa_base']=T([(.590,.668),(.552,.636),(.30,.624),(0,.622)])
    # vinco duplo de 22 mm, alto, que corre pelas maçanetas; a tampa repete os dois riscos na altura das lanternas
    ln=lambda d:[(1.80,.770+d),(.60,.806+d),(-.60,.822+d),(-1.80,.828+d)]
    c['vincos']=[dict(linha=ln(.022),ini=-1.70,fim=1.58,some=.28,forca=.25,raio=.006,alcance=.13),dict(linha=ln(0),ini=-1.70,fim=1.58,some=.28,forca=.17,raio=.006,lado=-1,alcance=.10)]; c['vincos']+=cinta(c,-1.35,.95)
    c['friso']=[]; c['conchas']=[(c['colb']+.080,.868,.085,.030,.013),(et+.330,.880,.085,.030,.013)]
    # farol em cunha: duas bolas e o pisca na ponta de fora
    P=F([(.372,.660),(.520,.622),(.700,.644),(.812,.712),(.800,.766),(.600,.752),(.385,.725)]); c['farol_pts']=[[P[i],P[(i+1)%7]] for i in range(7)]
    m=lambda y:F([(y,.69)])[0][0]; c['farol']=dict(lente='lente',fundo='farol_fundo',prof=.115,enc=.93,copos=[(m(.500),.684,.038,.065,'proj'),(m(.612),.694,.038,.065,'proj'),(m(.712),.708,.026,.050,'seta')])
    c['capo_frente']=F([(0,.7385),(.18,.7380),(.300,.7350),(.383,.7290),(.600,.7560),(.700,.7630)])
    la=lat(c,'f',ed+.335,.698); c['pc_topo']=denso_f([(0,.6365),(P[0][0]-2,.6365),(P[0][0],.6525),(P[1][0],.6175),(P[2][0],.6395),(la,.6950)]); c['pc_emenda']=[(ed+.335,.6950),(ed+.328,.630),(ed+.312,.555)]
    f=c['frente_']; ga=P[0][0]-.9; f.update(g_folga=.004,g_cima=[(0,.7350),(ga*.6,.7340),(ga,.7265)],g_baixo=[(0,.6410),(ga*.6,.6410),(ga,.6460)],ga=ga-1.2,barras=[.6710,.6960],b_inc=0,mat_barra='pintura',esp=.0055,emb=(.6850,.040),saia=.235,filetes=4)
    f['bocas']=[F([(0,.420),(.33,.419),(.385,.400),(.362,.304),(.33,.292),(0,.290)])]; c['placa_f']=.530; c['placa_f_dx']=.010
    v=lambda y:F([(y,.300),(y+.034,.303),(y+.040,.418),(y+.004,.424)]); c['chapas']=[dict(ch='f',pts=v(y),sai=.002,mat='preto_liso',canto=.008) for y in (.545,.612)]
    # lanterna: dois quadrados vazados, com lataria no meio
    from shapely.geometry import box; a=lambda y:T([(y,.86)])[0][0]*k_
    z0,z1=.800,.918; A,B,D,G=a(.505),a(.625),a(.648),T([(.700,.86)])[0][0]*k_; w=B-A; E_=D+w*1.25; c['lant_pts']=contorno(box(A,z0,E_,z1).buffer(-.012).buffer(.012)); c['lant_tira']=[(B/k_,D/k_)]
    cx=[((A+B)/2/k_),((D+E_)/2/k_)]; c['lanterna']=dict(lente='lanterna',fundo='refletor',prof=.045,enc=.95,copos=[(x,.859,.034,.034,'freio') for x in cx]); pt=lambda g:[(x/k_,z) for x,z in g.exterior.coords[:-1]]
    c['chapas']+=[dict(ch='t',pts=pt(box(u0+(u1-u0)*.27,z0+.031,u1-(u1-u0)*.27,z1-.031).buffer(-.008).buffer(.008)),sai=.003,mat='preto_liso',peca='lanterna',canto=0) for u0,u1 in ((A,B),(D,E_))]
    c['pt_topo']=denso(c,[(0,.614),(22,.616),(38,.628),(44.5,.660),(49,.716),(57,.728),(62,.730),(65.8,.732)]); c['pt_emenda']=[(et-.255,.732),(et-.262,.650),(et-.272,.530)]
    c['placa_t']=.735; c['emb_t']=(.905,.034); c['chapas']+=[dict(ch='l',pts=[tuple(v_) for v_ in p],sai=.002,mat='preto_liso',canto=.002) for p in rasgos_gemeos(-1.335,1.215)]; c['placa_t_dx']=.030; c['placas_dy']=-.050
    c['extra'].update(tanque=(-1.400,.905,.066),refletor_t=(T([(.62,.40)])[0][0],.400,4.5,.011),pisca=None,antena=-1.05,brake3=None)
    c['roda']=dict(tipo='liga',raios=5,aro=.1905,larg=.185,face=.082,janelas=((-.17,.17,.34,.92),(.34,1.66,.32,.93)),paraf=5)
    u=T([(.42,.66)])[0][0]; c['letras']=[('MORMACO','t',u,.690,.022),('DGi','t',-u,.690,.022)]
    return c

ESP={'tor-quintal':tor_quintal,'tor-terceirao':tor_terceirao,'fiasco-um':fiasco_um,'druida':druida,'racha':racha,'421':_421,'bijuteria':bijuteria,'chaveco':chaveco,'grisalho':grisalho,'cidadao':cidadao,'48x':_48x,'travessa':travessa,'renegociado':renegociado,'vicinal':vicinal,'espigao':espigao,'bocha':bocha}
