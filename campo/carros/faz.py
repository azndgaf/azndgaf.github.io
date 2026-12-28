import sys,time,numpy as np; from carros import CARROS; from hatch import constroi,_mapa
n=sys.argv[1]; t=time.time(); C,r,M=constroi(CARROS[n]); 
try: _mapa(r,f'/tmp/reg-{n}.png')
except Exception as e: print('mapa',e)
v,nn,uv,f,m=M.junta(); u=sorted(set(m)); ix={a:i for i,a in enumerate(u)}; np.savez(f'/tmp/{n}.npz',v=v,n=nn,uv=uv,f=f,m=np.array([ix[a] for a in m]),nomes=np.array(u),p=np.array(M.p)); print(n,'tri',len(f),round(time.time()-t,1),'s',v.min(0).round(2),v.max(0).round(2))
