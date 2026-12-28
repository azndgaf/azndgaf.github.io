"""Uma superfície só para a altura do chão. python3 relevo.py ../dados/ARQ.json
Ajusta uma chapa lisa (B-spline cúbica, malha de 2 m) às alturas medidas nas ruas e grava em `relevo`. Nada de altura nova: nos cruzamentos e nas dobras ela só liga o que foi medido."""
import json,sys,subprocess,numpy as np,scipy.sparse as S,scipy.sparse.linalg as SL
from pathlib import Path
def bs(t): return np.stack([(1-t)**3,3*t**3-6*t*t+4,-3*t**3+3*t*t+3*t+1,t**3],-1)/6
def ajusta(arq,lam=.15,h=2.,mais=None):   # mais: [x,z,y,peso] a respeitar (emenda com rua já pronta)
    aq=Path(__file__).resolve().parent; p=np.array(json.loads(subprocess.run(['node',str(aq/'../remendos/amostra.mjs'),str(arq)],capture_output=True,text=True,check=True).stdout))
    if mais: p=np.vstack([p,mais])
    x0,z0=np.floor(p[:,:2].min(0)-12); nx,nz=(np.ceil((p[:,:2].max(0)+12-[x0,z0])/h)+3).astype(int); y0=round(float(np.average(p[:,2])),2)
    u=(p[:,0]-x0)/h; v=(p[:,1]-z0)/h; iu,iv=u.astype(int),v.astype(int); a,b=bs(u-iu),bs(v-iv); n=len(p); r=np.repeat(np.arange(n),16); c=((iv[:,None,None]+np.arange(4)[None,:,None])*nx+iu[:,None,None]+np.arange(4)[None,None,:]).reshape(-1); A=S.csr_matrix(((b[:,:,None]*a[:,None,:]).reshape(-1),(r,c)),(n,nx*nz))
    d2=lambda k:S.diags([1.,-2.,1.],[0,1,2],(k-2,k)); d1=lambda k:S.diags([-1.,1.],[0,1],(k-1,k)); I=S.identity
    R=S.vstack([S.kron(I(nz),d2(nx)),S.kron(d2(nz),I(nx)),1.414*S.kron(d1(nz),d1(nx))]); W=S.diags(p[:,3]); M=(A.T@W@A+lam*R.T@R+1e-9*I(nx*nz)).tocsc(); C=SL.spsolve(M,A.T@(p[:,3]*(p[:,2]-y0)))
    return dict(tipo='bspline3',x0=float(x0),z0=float(z0),passo=h,nx=int(nx),nz=int(nz),y0=y0,mm=[int(round(q*1000)) for q in C],nota='altura do asfalto no eixo (campo base da Obra). Coeficientes em milímetros, x anda primeiro. Liga as alturas medidas; não é medida nova.')
if __name__=='__main__':
    for f in sys.argv[1:]:
        J=json.load(open(f)); J.pop('relevo',None); json.dump(J,open(f,'w'),ensure_ascii=False,separators=(',',':')); J['relevo']=ajusta(Path(f).resolve()); json.dump(J,open(f,'w'),ensure_ascii=False,separators=(',',':')); print(f,J['relevo']['nx'],J['relevo']['nz'])
