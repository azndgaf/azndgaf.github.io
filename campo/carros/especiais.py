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
    c['tampa_yz']=[(0,1.292),(.25,1.289),(.43,1.276),(.512,1.225),(.592,1.06),(.632,.94),(.636,.80),(.634,.585)]; b=a(.634); c['tampa_base']=[(b,.585),(b-2,.575),(20,.574),(0,.574)]
    # coluna traseira: dois rasgos gêmeos
    o=[]
    for d in (0,.030):
        x,z=et-.062-d,1.075; i=np.radians(12); u=np.array([np.sin(i)*1.0,np.cos(i)]); v=np.array([u[1],-u[0]]); p=np.array([x,z]); o.append([p+u*.030+v*.0045,p+u*.030-v*.0045,p-u*.030-v*.0045,p-u*.030+v*.0045])
    c['rasgos']=o
    c['roda']=dict(tipo='aco',raios=16,aro=.1651,larg=.155,face=.040); c['extra']=dict(c['extra'],escape=(.48,.232),tanque=(et-.315,.685,.055),pisca=(ed+.40,.612))
    c['letras']=[('TOR',"t",A('t',.44,.90),.905,.030),('1.6 CL',"t",-A('t',.44,.90),.905,.024)]
    return c
ESP={'tor-caixote':tor_caixote}
