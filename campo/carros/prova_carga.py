"""põe no vão uma escopeta e bolsas de prova, para conferir se cabe de verdade. uso: prova_carga.py entrada.npz saida.npz x0 xf piso"""
import sys,numpy as np; from casca import *; from pecas import *; from shapely.geometry import Polygon
D=np.load(sys.argv[1]); x0,xf,z=map(float,sys.argv[3:6]); M=Malha(); M.peca='carga'
def bolsa(cx,cy,cz,a,s=0):
    f=np.random.default_rng(3+s); ph=f.random(6)*6; ca,sa=np.cos(a),np.sin(a); q0=np.array([cx,cy,cz+.142])
    L=lambda q:np.stack([(q[:,0]-q0[0])*ca+(q[:,1]-q0[1])*sa,-(q[:,0]-q0[0])*sa+(q[:,1]-q0[1])*ca,q[:,2]-q0[2]],-1)
    def corpo(q):
        p=L(q); m=np.abs(p[:,1])/.285; r=1-.10*m**4; d=((np.abs(p[:,0])/(.145*r))**2.6+(np.abs(p[:,2]+.004)/(.138*r-.012*np.exp(-(p[:,1]/.16)**2)*(p[:,2]>0)))**2.8+(np.abs(p[:,1])/.292)**7)**(1/2.8)-1
        return d*.135+.0032*np.sin(p[:,1]*47+ph[0]+3*p[:,2]/.14)*np.sin(p[:,2]*31+ph[1])+.0020*np.sin(p[:,1]*88+ph[2]+p[:,0]*40)
    lo=q0-[.33,.33,.16]; hi=q0+[.33,.33,.16]; esculpe(M,corpo,lo,hi,.006,'tecido')
    W=lambda P:np.stack([q0[0]+P[:,0]*ca-P[:,1]*sa,q0[1]+P[:,0]*sa+P[:,1]*ca,q0[2]+P[:,2]],-1)
    t=np.linspace(-.255,.255,26); varre(M,W(np.c_[0*t,t,.126-.010*np.exp(-(t/.16)**2)+0*t]),oval(.0045,.0022,8),'aco',cima=(0,0,1))
    for sy in (-.12,.12):
        u=np.linspace(-1.05,1.05,40)*np.pi*.62; varre(M,W(np.c_[.151*np.sin(u),0*u+sy,.146*np.cos(u)]),oval(.0165,.0016,10,4),'preto_liso' if 0 else 'borracha',cima=(0,1,0))
    for sx in (-.045,.045):
        u=np.linspace(0,np.pi,26); varre(M,W(np.c_[sx+.03*np.sign(sx)*np.sin(u),-.12*np.cos(u),.138+.040*np.sin(u)]),oval(.0055,.0055,10),'borracha',cima=(1,0,0))
def escopeta(cx,cy,cz,ang=0.,tomba=1.45):
    """bomba, 1,00 m, genérica: não copia modelo nenhum. eixo do cano = y"""
    n0=len(M.v); ca=lambda q,c,h,r:caixa(q,c,h,r)
    revolve(M,[[(.0098,-.02),(.0118,0),(.0118,.50),(.0112,.506),(.0095,.506),(.0092,.40)]],(0,0,0),(0,1,0),'motor_tampa',n=28); revolve(M,[[(.0128,0),(.0128,.42),(.0118,.428),(.004,.430),(0,.430)]],(0,0,-.027),(0,1,0),'motor_tampa',n=28)
    esculpe(M,lambda q:np.minimum(ca(q,(0,-.095,-.012),(.0155,.110,.031),.008),ca(q,(0,-.105,-.052),(.0045,.036,.0022),.002)),(-.03,-.23,-.07),(.03,.03,.035),.0024,'aco')
    esculpe(M,lambda q:np.minimum(ca(q,(0,.19,-.027),(.0215,.085,.0205),.013),1.)+.0009*np.sin(q[:,1]*560)*(np.abs(q[:,1]-.19)<.072),(-.03,.09,-.06),(.03,.29,.01),.0022,'plastico')
    def cor(q): t=np.clip((-q[:,1]-.19)/.31,0,1); zc=-.020-.052*t; h=.0165+.045*np.clip((t-.12)/.88,0,1)**.8; w=.0135+.006*t; d=np.maximum(np.abs(q[:,2]-zc)-h,np.abs(q[:,0])-w); a=np.stack([np.abs(q[:,2]-zc)-h+.010,np.abs(q[:,0])-w+.010],-1); d=np.linalg.norm(np.maximum(a,0),axis=1)+np.minimum(a.max(1),0)-.010; return np.maximum(d*.8,np.abs(q[:,1]+.345)-.155)
    esculpe(M,cor,(-.03,-.51,-.15),(.03,-.18,.02),.0028,'plastico'); esculpe(M,lambda q:caixa(q,(0,-.508,-.072),(.0185,.009,.058),.006),(-.03,-.53,-.145),(.03,-.49,.0),.0028,'borracha')
    g=lambda t:np.array([0,-.112-.024*np.cos(t),-.063-.020*np.sin(t)]); varre(M,np.array([g(t) for t in np.linspace(-.35,np.pi+.35,22)]),oval(.0045,.0018,8),'aco',cima=(1,0,0)); varre(M,np.array([[0,-.106,-.044],[0,-.109,-.055],[0,-.104,-.066]]),oval(.0030,.0020,8),'aco',cima=(1,0,0))
    c,s=np.cos(tomba),np.sin(tomba); Rt=np.array([[c,0,s],[0,1,0],[-s,0,c]]); c,s=np.cos(ang),np.sin(ang); R=np.array([[c,-s,0],[s,c,0],[0,0,1]])@Rt
    b=np.vstack(M.v[n0:])@R.T; d=np.array([cx,cy,cz-b[:,2].min()]); M.v[n0:]=[v@R.T+d for v in M.v[n0:]]; M.n[n0:]=[v@R.T for v in M.n[n0:]]; return np.vstack(M.v[n0:])
xc=(x0+xf)/2; bolsa(xc+.005,.305,z,0.,0); bolsa(xc+.005,-.300,z,.0,1); e=escopeta(xc-.01,.02,z+.300,.05); print('escopeta',(e.max(0)-e.min(0)).round(3))
v,n,uv,f,m=M.junta(); nomes=[str(a) for a in D['nomes']]+[]; 
for a in sorted(set(m)):
    if a not in nomes: nomes.append(a)
k=len(D['v']); np.savez(sys.argv[2],v=np.vstack([D['v'],v]),n=np.vstack([D['n'],n]),uv=np.vstack([D['uv'],uv]),f=np.vstack([D['f'],f+k]),m=np.r_[D['m'],[nomes.index(a) for a in m]],nomes=np.array(nomes),p=np.r_[D['p'].astype(str),np.array(M.p,str)],cor=D['cor'])
