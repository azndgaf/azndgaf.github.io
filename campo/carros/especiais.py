import os
# Acabamento à mão de cada carro, seguindo a ficha do catálogo
import numpy as np
def tor_caixote(c,q,g):
    A=g['ang']; Z=g['Z']; ed,et=c['ed'],c['et']; wb=g['wb']
    # vinco duplo com borrachão entre eles
    c['vincos']=[dict(linha=[(c['nariz_x']-.05,.736),(c['tras_x']+.05,.746)],ini=c['tras_x']+.02,fim=c['nariz_x']-.04,some=.06,forca=.20,raio=.004,alcance=.45),dict(linha=[(c['nariz_x']-.05,.688),(c['tras_x']+.05,.698)],ini=c['tras_x']+.02,fim=c['nariz_x']-.04,some=.06,forca=.10,raio=.004,lado=-1,alcance=.30)]
    c['friso']=[(c['colb']-.020,c['parabrisa'][0][0]-.215,.7165)]; c['friso_larg']=.0205
    c['conchas']=[(c['colb']+.085,.800,.080,.024,.013)]; c['mac_mat']='plastico'; c['retro']=dict(caixa=True,mat='plastico'); c['apoio_t']=False
    # farol de dois copos quadrados + filete âmbar na quina
    c['farol']=dict(lente='lente',fundo='farol_fundo',copos=[(A('f',.500,.63),.630,.0545,.046,'q_baixo'),(A('f',.622,.63),.630,.0545,.040,'q_baixo'),(A('f',.710,.63),.630,.021,.022,'seta')],prof=.085,enc=.96)
    f=c['frente_']; f['barras']=[.652,.674]; f['esp']=.0045; f['mat_barra']='plastico'; f['emb']=(.622,.036); f['emb_y']=.09; f['saia']=.232; f['bocas']=[[(0,.330),(16,.330),(21,.329),(21,.292),(0,.291)]]
    # para-choque: barra com ponteira e friso cinza
    c['laminas']=[('f',.398,.513,64,.050,'plastico'),('t',.405,.520,64,.046,'plastico'),('f',.446,.464,64.4,.0525,'cinza'),('t',.453,.471,64.4,.0485,'cinza')]
    c['pc_topo']=[(a,.538) for a,_ in c['pc_topo']]; c['pt_topo']=[(a,.545) for a,_ in c['pt_topo']]; c['placa_f']=.452; c['placa_f_dx']=.050; c['placa_t']=.4625; c['placa_t_dx']=.048
    c['pc_emenda']=[(ed+.40,.538),(ed+.40,.53),(ed+.398,.52)]; c['pt_emenda']=[(et-.40,.545),(et-.398,.525)]; c['moldura']=8; c['placa_f_dx']=.056; c['placa_t_dx']=.054
    # lanterna: dois quadrados separados por lataria
    y0,y1=.500,.758; a=lambda y:A('t',y,.74); zb,za=.632,.748
    c['lant_pts']=[[(a(y0),zb),(a(y1),zb)],[(a(y1)+.4,zb+.004),(a(y1)+.4,za-.004)],[(a(y1),za),(a(y0),za)],[(a(y0)-.4,za-.004),(a(y0)-.4,zb+.004)]]
    c['lant_tira']=[(a(.617),a(.641))]; c['lanterna']=dict(lente='lanterna',fundo='refletor',prof=.040,enc=.97,faixas=None,copo_larg=1.,copos=[(a(.5585),.690,.049,.024,'q_re'),(a(.6995),.690,.049,.024,'q_freio')])
    # vidro traseiro de cantos chanfrados
    yb,yt,z1,z2,k=.585,.470,.968,1.262,.040
    c['vig_yz']=[[(0,z2),(yt-k,z2)],[(yt-k,z2),(yt,z2-k)],[(yt+.002,z2-k),(yb,z1+k)],[(yb,z1+k),(yb-k,z1)],[(yb-k,z1),(0,z1)]]
    c['tampa_yz']=[(0,1.292),(.25,1.289),(.43,1.276),(.512,1.225),(.592,1.06),(.626,.94),(.622,.835),(.600,.790),(.520,.768),(.488,.745),(.484,.70),(.484,.585)]; b=a(.484); c['tampa_base']=[(b,.585),(b-2,.575),(20,.574),(0,.574)]
    # coluna traseira: dois rasgos gêmeos
    o=[]
    for d in (0,.030):
        x,z=et-.062-d,1.075; i=np.radians(12); u=np.array([np.sin(i)*1.0,np.cos(i)]); v=np.array([u[1],-u[0]]); p=np.array([x,z]); o.append([p+u*.030+v*.0045,p+u*.030-v*.0045,p-u*.030-v*.0045,p-u*.030+v*.0045])
    c['rasgos']=o
    c['roda']=dict(tipo='aco',raios=16,aro=.1651,larg=.155,face=.040); c['extra']=dict(c['extra'],escape=(.48,.232),tanque=(et-.315,.685,.055),pisca=(ed+.40,.612))
    # plaquinhas de 1991: tarja preta com letra cromada, entre as lanternas, rente à linha de baixo delas
    c['placas']=[dict(txt='TOR CAIXOTE',y=.455,z=.652,alt=.020,tarja=True,junto='e',larg=1.12),dict(txt='1.6 S',y=-.455,z=.652,alt=.020,tarja=True,junto='d',larg=1.12)]
    if os.environ.get('ESPORTIVO'): c['placas']=[dict(txt='TOR',y=.455,z=.652,alt=.020,tarja=True,junto='e',larg=1.12),dict(txt='GT',y=-.335,z=.655,alt=.030,mat='vermelho',junto='d',larg=1.25,inclina=.22,esp=.05),dict(txt='TURBO',y=-.455,z=.655,alt=.017,junto='d',larg=1.15,inclina=.22)]
    return c
def rasgos_gemeos(x,z,alt=.030,meia=.0045,passo=.030,graus=12):
    o=[]
    for d in (0,passo):
        i=np.radians(graus); u=np.array([np.sin(i),np.cos(i)]); v=np.array([u[1],-u[0]]); p=np.array([x-d,z]); o.append([p+u*alt+v*meia,p+u*alt-v*meia,p-u*alt-v*meia,p-u*alt+v*meia])
    return o
def tor_quintal(c,q,g):
    A=g['ang']; ed,et=c['ed'],c['et']; w=c['W2']=g['W']/2
    n,t=c['nariz_x'],c['tras_x']
    c['vincos']=[dict(linha=[(n-.15,.655),(ed,.690),(.3,.735),(-.8,.768),(t+.08,.795)],ini=t+.10,fim=n-.24,some=.35,forca=.13,raio=.007,alcance=.17),dict(linha=[(n-.15,.633),(ed,.668),(.3,.713),(-.8,.746),(t+.08,.773)],ini=t+.10,fim=n-.24,some=.35,forca=.05,raio=.005,lado=-1,alcance=.10)]
    c['friso']=[(a,b,.455) for a,b,_ in c['friso']]
    L=c['lanterna']; z0,z1=.857,.940; L['faixas']=[(.60,z0,'lanterna'),(z0,z1,'lente_re'),(z1,1.2,'lanterna')]; L['copos']=[(A('t',.672,.79),.790,.034,.040,'freio'),(A('t',.672,.90),.899,.030,.036,'re'),(A('t',.660,1.0),1.002,.032,.036,'seta')]
    c['farol']['copos']=[(A('f',.500,.655),.652,.056,.082,'baixo'),(A('f',.632,.67),.668,.044,.072,'baixo'),(A('f',.398,.645),.645,.027,.052,'seta')]
    c['rasgos']=rasgos_gemeos(et-.095,1.150); c['letras']=[('TOR QUINTAL','t',A('t',.40,.925),.925,.019),('1.0','t',-A('t',.42,.925),.925,.022)]; c['emb_t']=(.905,.036)
    c['extra']['tanque']=(et-.175,.778,.058); c['extra']['refletor_t']=(A('t',.62,.40),.400,3.2,.013); c['cor_ix']=0
    return c
ESP={'tor-quintal':tor_quintal,'tor-caixote':tor_caixote}

try:
    from acabamentos import ESP as _E2; ESP.update(_E2)      # fichas do pesquisador
except Exception as e: print('acabamentos',e)
