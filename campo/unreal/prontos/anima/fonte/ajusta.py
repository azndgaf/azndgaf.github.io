import sys; from andar import *; from scipy.optimize import minimize
q=sys.argv[1]; C=Corpo(q); j0=dict(JEITO[q,'andar']); alvo=lambda f:np.interp(f,[0,.12,.25,.38,.48,.62,.72,.85,.96,1],[6,19,14,6,11,39,60,34,4,6]); nm=['p45','p72','sai','dz','sobe','b45','apoio']; x0=np.array([4,17,60,.02,.018,20,.61]); es=np.array([3,6,6,.03,.005,10,.01]); lo=[0,6,45,-.05,.008,0,.585];hi=[12,34,72,.08,.03,45,.64]
C.braco=lambda *a:0   # só pernas
def f(u):
    x=np.clip(x0+u*es,lo,hi); j=dict(j0,**dict(zip(nm,x))); P=Passo(C,j).pronto(); k=np.array([P.quadro(i)[2]['r'] for i in range(0,P.N,3)]); return ((k[:,1]-alvo(k[:,2]))**2).mean()**.5+30*max(0,.93*0-P.y0)
r=minimize(f,np.zeros(7),method='Nelder-Mead',options=dict(maxfev=int(sys.argv[2]),initial_simplex=np.vstack([np.zeros(7),np.eye(7)])))
x=np.clip(x0+r.x*es,lo,hi); print(q,round(r.fun,2),dict(zip(nm,x.round(4).tolist())))
