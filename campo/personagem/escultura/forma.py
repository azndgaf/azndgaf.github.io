"""Ela, etapa 1: a forma. Parte da cabeça de hoje, mede contra a média publicada (Farkas, mulher, via PMC3485457) e deforma por marcos.
Saída: /home/claude/tmp/ela_base.npz (pontos em cm, no quadro do rosto) — python3 forma.py"""
import sys,os;A=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[A+'/../fabrica'];os.chdir(A+'/../fabrica')
from vejo import *
import random
from scipy.spatial.distance import cdist
def idn(s,a): r=random.Random(s);return [round(r.gauss(0,a),3) for _ in range(32)]
ELA=base(sexo=1,idade=29,altura=1.68,af=.40,eu=.46,**{'as':.14},musc=.35,peso=-.25,asm=.35,id=idn(107,.42),semente=501)
nI=int(z['nI']);R=z['refV'];Tc=z['T_cab'];usa=np.unique(Tc);usa=usa[usa<nI]
def perto(p,sim=True): d=((R[usa]-np.array(p,float))**2).sum(1);return int(usa[d.argmin()])
def par(p): return perto(p),perto([-p[0],p[1],p[2]])
def extremo(m): i=usa[m];a=int(i[R[i,0].argmax()]);return a,perto([-R[a,0],R[a,1],R[a,2]])
X=R[usa]
# asa do nariz: maior |x| na caixa do nariz
M=dict(zy=extremo((X[:,1]>.6)&(X[:,1]<2.2)&(X[:,2]>2.6)&(X[:,2]<5.0)&(X[:,0]>4)),cab=extremo((X[:,1]>7.0)&(X[:,1]<9.0)&(X[:,2]>-3)&(X[:,2]<3)),go=extremo((X[:,1]>-5.6)&(X[:,1]<-4.6)&(X[:,2]>1.2)&(X[:,2]<3.2)),
 al=extremo((X[:,1]>-.7)&(X[:,1]<.7)&(X[:,2]>10.75)&(X[:,0]<2.2)),en=par([1.72,3.2,9.6]),ex=par([4.68,3.62,8.5]),ch=par([2.55,-3.25,9.7]),pal=par([3.2,4.05,9.75]),palb=par([3.2,2.90,9.6]))
C=dict(n=perto([0,4.2,10.65]),prn=perto([0,.2,13]),sn=perto([0,-1.2,11.57]),ls=perto([0,-2.05,11.6]),sto=perto([0,-2.95,10.9]),li=perto([0,-4.15,10.9]),pg=perto([0,-6.5,11.04]),gn=perto([0,-7.6,10.43]),gl=perto([0,5.97,10.75]),v=perto([0,14.5,0]),tr=perto([0,9.79,9.49]))
def mede(P):
    w=lambda k:abs(P[M[k][0],0]-P[M[k][1],0])*10;h=lambda a,b:abs(P[C[a],1]-P[C[b],1])*10
    return dict(cabeca=w('cab'),face_zy=w('zy'),mandibula_go=w('go'),entre_olhos=w('en'),olho_a_olho=w('ex'),nariz=w('al'),boca=w('ch'),nariz_alt=h('n','sn'),face_alt=h('n','gn'),terco_baixo=h('sn','gn'),filtro=h('sn','ls'),labio_cima=h('ls','sto'),labio_baixo=h('sto','li'),olho_abre=abs(P[M['pal'][0],1]-P[M['palb'][0],1])*10,altura=h('v','gn'))
def quadro(P,o):
    c=(o[:3]+o[4:7])/2;return c
ALVO=dict(cab=145.,zy=132.,go=95.,en=31.5,ex=94.,al=34.5,ch=49.5)
def deforma(Q):
    """marcos -> posições de gente adulta; o resto acompanha por função radial com muitas âncoras"""
    p=[];d=[]
    def poe(i,v): p.append(Q[i]);d.append(np.array(v,float)-Q[i])
    m=mede(Q);chv=dict(cab='cabeca',zy='face_zy',go='mandibula_go',en='entre_olhos',ex='olho_a_olho',al='nariz',ch='boca')
    y={k:Q[v][1] for k,v in C.items()};Y=dict(y)
    # alturas na linha do meio (cm)
    Y['sn']=y['n']-4.80;Y['prn']=Y['sn']+1.42;Y['ls']=Y['sn']-1.02;Y['sto']=Y['ls']-.88;Y['li']=Y['sto']-1.08;Y['gn']=Y['sn']-6.20;Y['pg']=Y['gn']+1.15;Y['v']=y['v']+.35
    dz=dict(prn=-.22,sn=.08,ls=.16,li=.16,pg=.14,gn=.05,n=-.02,gl=-.10,tr=.12)
    for k,i in C.items(): v=Q[i].copy();v[0]*=.35;v[1]=Y[k];v[2]+=dz.get(k,0);poe(i,v)
    cy=dict(ch=Y['sto']-y['sto']+.10,al=Y['sn']-y['sn'],go=(Y['gn']-y['gn'])*.55,zy=.15,cab=.1,en=0,ex=.10)
    for k,a in ALVO.items():
        for i in M[k]: v=Q[i].copy();v[0]*=a/m[chv[k]];v[1]+=cy[k];poe(i,v)
    for r in ([0,3,-8.6],[0,9,-7.8],[4,6,-7],[-4,6,-7],[5,11,-2],[-5,11,-2],[0,13.4,-4],[0,-3,-6.6],[3.6,-7,0],[-3.6,-7,0]): i=perto(r);v=Q[i].copy();v[0]*=.955;poe(i,v)
    for r in ([8.9,3.2,-1.4],[8.6,-.6,-.2],[8.9,1.5,-1.6]):
        for sx in(1,-1): i=perto([r[0]*sx,r[1],r[2]]);v=Q[i].copy();v[0]*=.925;poe(i,v)
    p=np.array(p);d=np.array(d);K=cdist(p,p)+np.eye(len(p))*.12;P1=np.c_[np.ones(len(p)),p]
    S=np.block([[K,P1],[P1.T,np.zeros((4,4))]]);w=np.linalg.solve(S,np.r_[d,np.zeros((4,3))]);return lambda X:cdist(X,p)@w[:len(p)]+np.c_[np.ones(len(X)),X]@w[len(p):]
def gomo(X,c,r,v,sim=True):
    """pincel: empurra v (cm) em volta de c com raio r (x,y,z)"""
    o=np.zeros_like(X)
    for sx in((1,-1) if sim else (1,)):
        q=((X-np.array([c[0]*sx,c[1],c[2]]))/np.array(r))**2;o+=np.exp(-q.sum(1)*1.4)[:,None]*np.array([v[0]*sx,v[1],v[2]])
    return o
def vizinhos(T,n):
    import scipy.sparse as sp
    e=np.concatenate([T[:,[0,1]],T[:,[1,2]],T[:,[2,0]]]);A=sp.coo_matrix((np.ones(len(e)*2),(np.r_[e[:,0],e[:,1]],np.r_[e[:,1],e[:,0]])),(n,n)).tocsr();A.data[:]=1;g=np.maximum(np.asarray(A.sum(1)).ravel(),1);return sp.diags(1/g)@A
def sm(a,b,x): t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def pessoa():
    P,o=solta([dict(S=ELA)])[0][0];c=quadro(P,o);Q=(P-c)*100;f=deforma(Q[:nI]);TT=np.concatenate([z['T_cab'],z['T_cor']]);n=len(Q)
    D=f(Q)*sm(-19,-10.5,Q[:,1])[:,None];Q2=Q+D
    ol=[(o[k:k+3]-c)*100 for k in(0,4)];ol=[x+f(x[None])[0] for x in ol];ro=(o[3]+o[7])*50
    A_=vizinhos(TT,n);ch=Q2[C['gn'],1];yy=Q2[:,1];rfy=np.full(n,-99.);rfy[:nI]=R[:,1]
    k=sm(ch-.6,ch-2.6,yy)*sm(-24,-17,yy)*(np.abs(Q2[:,0])<9.5)
    k=np.maximum(k,sm(ch+4.5,ch+.5,yy)*np.clip((3.5-Q2[:,2])/6,0,1)*(yy>-20)*(np.hypot(Q2[:,0],Q2[:,2])<8.3)*(rfy<-4)*.9)[:,None]
    V=Q2.copy()
    for i in range(90):
        V=V+k*.62*(A_@V-V)
        if i%3: V=V-k*.60*(A_@V-V)
    return dict(Q=V,ol=ol,ro=ro,T=TT,c=c)
if __name__=='__main__':
    p=pessoa();Q=p['Q'];print({k:round(float(v),1) for k,v in mede(Q).items()})
    y={k:Q[v] for k,v in C.items()};b=lambda c,r,v,s=True:gomo(Q,c,r,v,s);ch=Q[M['ch'][0]];go=Q[M['go'][0]];zy=Q[M['zy'][0]]
    D=b([zy[0]-1.0,zy[1]-.2,zy[2]+1.9],[1.9,1.0,2.2],[.16,.05,.20])            # maçã alta
    D+=b([zy[0]-1.4,ch[1]+1.6,zy[2]+1.6],[1.8,1.6,2.4],[-.26,0,-.12])          # cavado suave abaixo dela
    D+=b([0,y['li'][1]+.45,y['li'][2]],[1.7,.50,1.6],[0,-.03,.13],False)       # lábio de baixo cheio
    D+=b([.62,y['ls'][1]-.38,y['ls'][2]],[.95,.36,1.4],[0,.02,.10])            # lábio de cima
    D+=b([0,y['li'][1]-.55,y['li'][2]-.3],[1.5,.42,1.4],[0,0,-.12],False)      # sulco abaixo do lábio
    D+=b([0,y['pg'][1],y['pg'][2]],[1.35,.95,1.6],[0,0,.12],False)             # queixo
    D+=b([1.9,y['gn'][1]+.5,y['gn'][2]-.9],[1.5,.8,1.8],[-.10,.05,0])
    D+=b([go[0]-.2,go[1]+.6,go[2]],[1.2,1.5,2.0],[.10,0,0])                    # ângulo da mandíbula
    D+=b([0,y['n'][1]-1.6,y['n'][2]+.8],[.55,1.4,.9],[0,0,.07],False)          # dorso do nariz
    D+=b([1.05,y['n'][1]-1.9,y['n'][2]-.1],[.5,1.4,.8],[-.10,0,-.05])
    D+=b([0,y['prn'][1],y['prn'][2]],[.75,.55,.6],[0,.05,.05],False)
    D+=b([3.3,p['ol'][0][1]+1.75,Q[M['pal'][0],2]+.4],[1.9,.55,1.2],[0,.10,.08]) # arco da sobrancelha
    D+=b([4.9,p['ol'][0][1]+.45,Q[M['ex'][0],2]],[.8,.5,.9],[0,.09,0])          # canto de fora sobe
    D+=b([6.2,y['gl'][1]+1.5,3.6],[1.5,2.2,2.6],[-.12,0,0])
    # suaviza o canto da boca, afina o queixo e a ponta do nariz
    D+=b([ch[0]+.35,ch[1]-.35,ch[2]-.3],[.8,.7,1.2],[0,.06,.12])
    D+=b([3.6,y['li'][1]-.9,y['li'][2]-2.2],[1.7,1.5,2.4],[-.28,0,0])
    D+=b([.75,y['prn'][1]-.25,y['prn'][2]-.45],[.5,.6,.7],[-.07,.02,0])
    D+=b([.25,y['ls'][1]+.5,y['ls'][2]+.05],[.16,.65,.7],[0,0,.05])            # colunas do filtro
    D+=b([0,y['ls'][1]+.55,y['ls'][2]],[.16,.60,.7],[0,0,-.06],False)
    D+=b([3.2,p['ol'][0][1]-1.55,Q[M['palb'][0],2]],[1.6,.6,1.3],[0,0,.10])      # pálpebra de baixo cheia
    # orelha menor e mais colada
    for sx in(1,-1):
        e0=np.array([7.0*sx,-1.0,-2.2]);m=np.zeros(len(Q));m[:nI]=sm(7.6,8.4,R[:,0]*sx)*sm(-3.4,-2.2,R[:,1])*sm(6.6,5.6,R[:,1]);q=Q-e0;D+=m[:,None]*(q*np.array([.72,.86,.90])-q)
    Q=Q+D;n=normais(Q,p['T']);gn=Q[C['gn']]
    def corda(a,b_,r,h,dois=True):
        o=np.zeros(len(Q))
        for sx in((1,-1) if dois else (1,)):
            a_=np.array([a[0]*sx,a[1],a[2]]);bb=np.array([b_[0]*sx,b_[1],b_[2]]);d=bb-a_;t=np.clip(((Q-a_)@d)/(d@d),0,1);dd=np.linalg.norm(Q-(a_+t[:,None]*d),axis=1);o+=h*np.exp(-(dd/r)**2)*np.sqrt(np.sin(np.pi*np.clip(t*.92+.05,0,1)))
        return o
    sel=(np.abs(Q[:,0])<.7)&(Q[:,2]>0)
    def ym(v): s=sel&(np.abs(Q[:,1]-v)<.9);return Q[s][:,2].max() if s.any() else 4.
    yf=gn[1]-8.2;zf=ym(yf)
    h=corda([6.0,go[1]+1.2,-1.4],[1.05,yf+.3,zf-.2],1.05,.30)+corda([0,gn[1]-2.6,ym(gn[1]-2.6)],[0,yf+1.4,ym(yf+1.4)],.85,.14,False)
    h-=.30*np.exp(-((Q[:,0]/.85)**2+((Q[:,1]-yf)/.75)**2+((Q[:,2]-zf)/1.8)**2)); Q=Q+n*h[:,None]
    np.savez('/home/claude/tmp/ela_base.npz',Q=Q,ol=np.array(p['ol']),ro=p['ro'],T=p['T'],c=p['c'])
    print({k:round(float(v),1) for k,v in mede(Q).items()},'fossa',yf,zf)
    E=[esfera(e,p['ro']) for e in p['ol']];V=np.concatenate([Q]+[e[0] for e in E]);TT=np.concatenate([p['T'],E[0][1]+len(Q),E[1][1]+len(Q)+len(E[0][0])])
    lado(*[foto(V,TT,az,W=560,H=820,centro=[0,-3.5,0],escala=24) for az in(0,38,90)]).save('/home/claude/tmp/a.png')
