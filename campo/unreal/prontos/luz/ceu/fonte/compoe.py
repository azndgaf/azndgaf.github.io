"""A MESMA conta do material da Unreal (MATERIAL.md), em numpy. Serve de prova e de gabarito.
   pinta(d, tipo, sol=(phi,alt), ...) -> cor em candela relativa (radiancia por 1 lux de sol fora do ar vezes 128000 = nits)"""
import numpy as np, os, sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import atmosfera as AR
TIPOS=['limpo','algodao','nublado','chumbo','fogo','noite']; LADO=[22,24,24,14,3.5,24]
E0=128000.; CID=np.array([1.,.93,.87])                      # luz da cidade: sodio velho com LED
# por tipo: ganho do sol, ganho do ceu, contraste do relevo, km de ar ate sumir, altura (km)
P=dict(limpo=(1.5,1.,1.,60,1.8),algodao=(1.9,.85,1.2,55,1.6),nublado=(.50,1.,2.0,26,1.),chumbo=(.06,.75,2.2,30,.8),fogo=(1.35,.8,1.15,75,3.5),noite=(1.,1.,5.,30,.9))
FRESTA=.42
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def le(A,d,giro=0.):
    """leitura bilinear na casca; u da a volta, v = 1-(altura/90)^0.7"""
    H,W=A.shape[:2]; el=np.degrees(np.arcsin(np.clip(d[...,2],0,1))); u=(np.degrees(np.arctan2(d[...,1],d[...,0]))-giro)/360%1*W-.5; v=(1-(el/90)**.7)*H-.5
    v=np.clip(v,0,H-1.001); i=np.floor(v).astype(int); j=np.floor(u).astype(int); a=(v-i)[...,None]; b=(u-j)[...,None]; j0=j%W; j1=(j+1)%W
    return (A[i,j0]*(1-b)+A[i,j1]*b)*(1-a)+(A[i+1,j0]*(1-b)+A[i+1,j1]*b)*a
def cinza(c,k): l=(c@[.2126,.7152,.0722])[...,None]; return l+(c-l)*k
def hazul(alt): t=sm(3.,-4.,alt); q=sm(14.,4.,alt)*(1-t); return (1-t+t*np.array([.42,.95,1.55]))*(1+q*np.array([.05,-.08,.0]))     # a conta de fabrica sai roxa na hora azul
def cores(tipo,phi,alt,cidade=0.):
    """as tres cores que o material recebe prontas (nits): S = sol na nuvem, B = ceu na nuvem, G = luz que vem de baixo (chao claro de dia, cidade de noite)"""
    gs,gc,ct,km,hn=P[tipo]; S=AR.sol(max(alt,-3),hn+.6)*(1 if alt>-1.5 else max(0,(alt+3)/1.5)); S=cinza(S,.15 if tipo=='chumbo' else .95 if tipo=='fogo' else .74); q=0 if tipo=='chumbo' else sm(24. if tipo=='fogo' else 6.,-1.,alt); S=S*(1-q)+q*S.max()*1.25*np.array([1.,.42,.27])     # sol rasante: laranja, nao magenta
    med=np.array([[0,0,1.],[.8,0,.6],[-.8,0,.6],[0,.8,.6],[0,-.8,.6]]); S=S*np.array([.93,1.,1.07]) if tipo=='chumbo' else S; amb=cinza(AR.ceu(alt,med,16).mean(0)*hazul(alt),.25 if tipo in('nublado','chumbo','noite') else .62+.38*(1-sm(-3.5,0.,alt)))
    chao=S*E0*max(np.sin(np.radians(alt)),0)*{'nublado':.0,'chumbo':.0,'noite':.0}.get(tipo,.058)
    return S*E0*gs/np.pi,amb*E0*1.15*gc,chao+cidade*CID
def nuvem(A,d,tipo,phi,alt,ceu,giro=0.,cidade=0.):
    """devolve cor e cobertura da casca. ceu: cor do ar limpo naquela direcao"""
    k=TIPOS.index(tipo); ct,km,hn=P[tipo][2:]; o=le(A,d,giro); f=np.radians(phi-giro); c,s=np.cos(f),np.sin(f); S,B,G=cores(tipo,phi,alt,cidade)
    w=np.array([max(c,0)**2,max(s,0)**2,max(-c,0)**2,max(-s,0)**2]); lado=o[...,:4]@w; alto=sm(LADO[k],72,alt); luz=lado*(1-alto)+o[...,4]*alto
    a=np.radians(alt); ds=np.array([np.cos(a)*np.cos(np.radians(phi)),np.cos(a)*np.sin(np.radians(phi)),np.sin(a)]); co=np.clip(d@ds,0,1); borda=(1-o[...,7])**.7; fase=.80+.55*co**3+borda*(1.6*co**8+5*co**90)
    rel=lambda x,m:np.maximum(0,m+(x-m)*ct)
    C=S*(rel(luz,.30)*fase)[...,None]+B*rel(o[...,5],.62)[...,None]+G*rel(o[...,6],.78)[...,None]
    z=np.maximum(d[...,2],0); km_=np.minimum(hn/(z+.018),90); ar=np.exp(-km_/km)[...,None]
    return C*ar+ceu*(1-ar),o[...,7]*sm(-.002,.02,z)
def limpo(d,phi,alt,cidade=0.):
    p=np.radians(phi); q=np.stack([d[...,0]*np.cos(p)+d[...,1]*np.sin(p),-d[...,0]*np.sin(p)+d[...,1]*np.cos(p),np.maximum(d[...,2],.002)],-1); c=AR.ceu(alt,q)*E0
    z=np.maximum(d[...,2],0); c=cinza(c*hazul(alt),.70+.30*(1-sm(-3.5,0.,alt))); l=(c@[.2126,.7152,.0722])[...,None]; c=c+l*.30*np.array([.9,1.,1.12])*(alt>0)     # cor contida (REALISMO) e poeira de cidade
    return c+cidade*CID*(.10+.90*np.exp(-z*5.))[...,None]
_e=np.arcsin((np.arange(6)+.5)/6); _z=np.arange(12)/12*2*np.pi; ROD=np.stack([np.cos(_e)[:,None]*np.cos(_z),np.cos(_e)[:,None]*np.sin(_z),np.repeat(np.sin(_e)[:,None],12,1)],-1)
def fundo_medio(tipo,phi,alt,cidade=0.):
    """a cor de tras da camada cheia (coluna fundo_*): o brilho medio do ceu, quase sem cor"""
    k={'nublado':.55,'chumbo':1.5*FRESTA,'noite':.6}.get(tipo,0); return k*(limpo(ROD,phi,alt,cidade).mean((0,1))@[.2126,.7152,.0722])*np.array([.97,1.,1.03])
def pinta(A,d,tipo,phi,alt,giro=0.,cidade=0.):
    """nublado, chumbo e noite: o ar limpo quase nao aparece; o horizonte e o claro debaixo da camada"""
    c=limpo(d,phi,alt,cidade)
    if tipo=='chumbo': c=cinza(c,.45)*FRESTA      # a fresta clara e vista atraves da chuva
    fundo=c*.25+.75*fundo_medio(tipo,phi,alt,cidade) if tipo in('nublado','chumbo','noite') else c
    n,a=nuvem(A,d,tipo,phi,alt,fundo,giro,cidade); return c*(1-a[...,None])+n*a[...,None]
# ---- so para olhar
def agx(c):
    M=np.array([[.842479062253094,.0784335999999992,.0792237451477643],[.0423282422610123,.878468636469772,.0791661274605434],[.0423756549057051,.0784336,.879142973793104]]); I=np.linalg.inv(M)
    x=np.clip((np.log2(np.maximum(c@M.T,1e-10))+12.47393)/16.5,0,1); x2=x*x; x4=x2*x2; y=15.5*x4*x2-40.14*x4*x+31.96*x4-6.868*x2*x+.4298*x2+.1191*x-.00232
    y=y**1.18; l=(y@[.2126,.7152,.0722])[...,None]; y=l+(y-l)*1.12; return np.clip(y@I.T,0,1)     # contraste medio-alto
def cam(phi,el,fov,W,H):
    x,y=np.meshgrid((np.arange(W)+.5)/W*2-1,1-(np.arange(H)+.5)/H*2); t=np.tan(np.radians(fov/2)); p,e=np.radians([phi,el]); f=np.array([np.cos(e)*np.cos(p),np.cos(e)*np.sin(p),np.sin(e)]); r=np.array([-np.sin(p),np.cos(p),0]); u=np.cross(r,f)*-1
    u=np.array([-np.sin(e)*np.cos(p),-np.sin(e)*np.sin(p),np.cos(e)]); d=f+x[...,None]*t*r+y[...,None]*t*H/W*u; return d/np.linalg.norm(d,axis=-1,keepdims=True)
