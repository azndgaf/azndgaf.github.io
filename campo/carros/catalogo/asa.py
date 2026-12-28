"""Aerofólio de lâmina em dois níveis, preso na tampa por dois pés. A ficha liga com c['asa']=dict(...); quem não tem a chave não muda nada.
c['asa']=dict(meia, x, z, corda, degrau, y0, y1, pe_y, pe_corda, pe_esp, mat)   metros, eixos do ateliê: x e z do meio da lâmina na ponta; entre y0 e y1 ela sobe `degrau` até o nível do meio"""
import numpy as np, hatch
from casca import *
from pecas import *
_constroi=hatch.constroi
def perfil(c,e=.020,n=15):
    """perfil de asa ao contrário, com a cauda levantada; frente do carro = +x"""
    t=(1-np.cos(np.linspace(0,np.pi,n)))/2; h=e/2*(2.969*np.sqrt(t)-1.26*t-3.516*t**2+2.843*t**3-1.015*t**4)/.60; h[-1]=.0011; cam=.030*np.clip((t-.45)/.55,0,1)**2-.006*np.sin(np.pi*t)
    x=c/2-c*t; return np.vstack([np.c_[x,cam+h],np.c_[x,cam-h][::-1]])
def constroi(c=hatch.CFG,passo=.03):
    C,r,T=_constroi(c,passo); a=c.get('asa')
    if not a: return C,r,T
    M=Malha()                                               # o carro já veio espelhado: a asa se espelha à parte
    M.peca='tampa'; m=a['meia']; mat=a.get('mat','pintura'); y=np.r_[0,np.linspace(.05,a['y0']-.02,8),np.linspace(a['y0'],a['y1'],14),np.linspace(a['y1']+.02,m-.020,9),m-.010,m-.004,m-.001,m]
    sobe=1-degrau((y-a['y0'])/(a['y1']-a['y0'])); zc=a['z']+a['degrau']*sobe; fim=np.clip((m-y)/.020,0,1); k=np.sqrt(1-(1-fim)**2)*.30+.70; S=perfil(a['corda'],a.get('esp',.022)); esp=np.sqrt(1-(1-fim)**2)
    P=np.zeros((len(y),len(S),3)); mz=(S[:,1]+S[::-1,1])/2
    for i in range(len(y)): P[i,:,0]=a['x']+S[:,0]*k[i]+(1-k[i])*a['corda']*-.10; P[i,:,1]=y[i]; P[i,:,2]=zc[i]+mz+(S[:,1]-mz)*max(esp[i],.03)
    N=np.cross(np.gradient(P,axis=1),np.gradient(P,axis=0)); N/=np.linalg.norm(N,axis=2,keepdims=True)+1e-12; cen=P.mean(1,keepdims=True)
    if ((P-cen)*N).sum()<0: N=-N
    n,q=P.shape[:2]; h=q//2; N[0,:,1]=0; N[0]/=np.linalg.norm(N[0],axis=1,keepdims=True)
    for ini,fim_ in ((0,h),(h,q)):                          # face de cima e de baixo em separado: a cauda fica seca
        V=P[:,ini:fim_]; W=N[:,ini:fim_]; b=fim_-ini; I=np.arange(n*b).reshape(n,b); F=np.vstack([np.stack([I[:-1,:-1],I[1:,:-1],I[1:,1:]],-1).reshape(-1,3),np.stack([I[:-1,:-1],I[1:,1:],I[:-1,1:]],-1).reshape(-1,3)]); v=V.reshape(-1,3); w=W.reshape(-1,3); g=np.cross(v[F[:,1]]-v[F[:,0]],v[F[:,2]]-v[F[:,0]]); s=(g*w[F].sum(1)).sum(1)<0; F[s]=F[s][:,::-1]; M.poe(v,w,F,mat)
    # pés: chapa em pé, inclinada para trás, com base larga na tampa
    yp=a['pe_y']; xp=a['x']+.012; zt=float(np.interp(yp,y,zc))-.004; b0=C.de_cima([[xp+.045,yp]])[0]; e_,co=a.get('pe_esp',.013),a.get('pe_corda',.060); t=np.linspace(0,1,12); L=np.stack([b0[0]+(xp-b0[0])*t,0*t+yp,b0[2]-.010+(zt-b0[2]+.010)*t],-1)
    varre(M,L,oval(co,e_,28,2.6),mat,cima=(0,1,0),tampas=False)
    nn=C.n(b0[None])[0]; B=np.array([norm(np.array([1.,0,0])-nn*nn[0]),norm(np.cross(nn,[1.,0,0])),nn]); relevo(M,Polygon(oval(co+.016,e_+.012,40,2.8)),lambda u,v:0*u+.006,b0,B,a.get('mat_base','plastico'),passo=.02,lado=.012,bisel=.002)
    M.espelha(); v,n_,uv,f,mt=M.junta(); T.poe(v,n_,f,mt[0],uv); T.m[-len(f):]=list(mt); T.p[-len(f):]=list(M.p)
    return C,r,T
def liga(): hatch.constroi=constroi
