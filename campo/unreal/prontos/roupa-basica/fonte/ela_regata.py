from veste import *;import sys,pickle,time
from calca import salva
def faz(c,h):
    k=dict(peito=.224,cint=.212,barra=.224,comp=.455,cava=.180,ox=.122,odx=.088,gf=.118,gt=.085,desce=.0);z0=c.topo(.105)+.006;P=Peca(h)
    def lado(gd,cx):
        cav=bez((k['peito'],-k['cava']),(cx,-k['cava']+.004),(cx-.006,-k['cava']*.55),(k['ox'],0));om=reta((k['ox'],0),(k['odx']-.012,0.004));g=bez((k['odx']-.012,.004),(k['odx']-.016,-gd*.7),(k['odx']*.62,-gd),(0,-gd))
        lat=np.r_[bez((k['barra'],-k['comp']),(k['barra'],-k['comp']*.95),(k['cint'],-k['comp']*.9),(k['cint'],-k['comp']*.84)),bez((k['cint'],-k['comp']*.84),(k['cint'],-k['comp']*.7),(k['peito'],-k['cava']-.06),(k['peito'],-k['cava']))[1:]];return lat,cav,om,g
    larg=lambda y:np.interp(-y,[0,k['cava'],k['comp']*.84,k['comp']],[k['peito'],k['peito'],k['cint'],k['barra']]);m=lambda q:q[::-1]*[-1,1]
    for nome,gd,cx,fr in(('frente',k['gf'],.118,True),('costas',k['gt'],.128,False)):
        lat,cav,om,g=lado(gd,cx);a,b=('+','-') if fr else('-','+');gg=np.r_[g,m(g)[1:]]
        P.painel(nome,[('barra',reta((-k['barra'],-k['comp']),(k['barra'],-k['comp']))),('lat'+a,lat),('cava'+a,cav),('ombro'+a,om),('gola',gg),('ombro'+b,m(om)),('cava'+b,m(cav)),('lat'+b,m(lat))],tronco(c,z0,fr,larg))
    for s in '+-':P.cose('frente','lat'+s,'costas','lat'+s);P.cose('frente','ombro'+s,'costas','ombro'+s)
    P.malha();print('vertices',len(P.x));return P
if __name__=='__main__':
    c=Corpo('ela');cc_=pickle.load(open('ela_calca_f_88.pkl','rb'));K=Campo(c.v,c.f,c=.003,extra=[(cc_['X'],cc_['F'])]);P=faz(c,float(sys.argv[1]));P.molas(estica=1.5e-6,dobra=6e-4,comprime=1e-5)
    # vies: beirada mais curta e firme que a malha
    bd=np.zeros(len(P.x),bool)
    for q in('frente','costas'):
        for a in('gola','cava+','cava-'):bd[P.idx[q,a]]=1
    m=bd[P.e[:,0]]&bd[P.e[:,1]]&(P.L<P.h*1.5);P.L[m]*=.93;P.C[m]=1e-7
    P.sim(K,70,sub=12,grav=0,amort=6,rampa=45,atr=.1,vmax=1.5,auto=False,marg=.0022);P.sim(K,200,sub=16,amort=2,atr=.9,marg=.0030);P.sim(K,80,sub=16,amort=9,atr=1.2,marg=.0030)
    l=np.linalg.norm(P.x[P.e[:,0]]-P.x[P.e[:,1]],axis=1)/P.L;print('estica',np.percentile(l,[1,50,99,100]));salva(P,'ela_regata')
