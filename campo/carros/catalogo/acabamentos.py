"""Ficha de acabamento em código, um carro por função. Mesmo contrato de especiais.py: f(c,q,g) -> c, reunidas em ESP.
Só entra em ESP o carro que foi olhado de frente, de trás, de lado e de três quartos."""
import sys,numpy as np
from casca import Casca,sp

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
def cinta(c,x0,x1,lados=(-.010,0,.010)):
    """linha onde a cabine encontra a carroceria, só como aresta da malha (força zero): sem ela o reflexo quebra em degraus"""
    C=Casca(c); L=[]
    for x in np.linspace(x0,x1,14):
        z=np.linspace(.80,1.16,361); P=lambda f:C.raio(np.stack([0*z+x,0*z,z],-1),np.tile([0,1.,0],(len(z),1)),f=f)[:,1]; d=P(C.baixo)-P(C.cima); i=np.where((d[:-1]>0)&(d[1:]<=0))[0]
        if len(i): L.append((float(x),float(z[i[0]])))
    return [dict(linha=[(x,z+d) for x,z in L],ini=L[0][0]+.004,fim=L[-1][0]-.004,some=.05,forca=0.,raio=.006) for d in lados] if len(L)>4 else []
def rasgos_gemeos(x,z,alt=.060,larg=.009,graus=12,vao=.030):
    i=np.radians(graus); u=np.array([np.sin(i),np.cos(i)])*alt/2; v=np.array([np.cos(i),-np.sin(i)])*larg/2
    return [[p+u+v,p+u-v,p-u-v,p-u+v] for p in (np.array([x,z]),np.array([x-vao,z]))]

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
    c['farol']=dict(c['farol'],prof=.130,copos=[(36.5,.655,.056,.080,'baixo'),(50.5,.672,.044,.074,'baixo'),(28.2,.648,.028,.055,'seta')])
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

ESP={'tor-quintal':tor_quintal}
