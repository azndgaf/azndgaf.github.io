import sys,numpy as np
c,a,x,s=sys.argv[1],sys.argv[2],float(sys.argv[3]),sys.argv[4]; C=np.load(f'/tmp/{c}.npz'); A=np.load(f'/tmp/{a}.npz'); p=C['p'].astype(str); t=C['v'][np.unique(C['f'][np.char.startswith(p,'teto_') & ~np.char.startswith(p,'teto_int')])]; k=(np.abs(t[:,0]-x)<.05)&(np.abs(t[:,1])<.08); z=t[k,2].max(); print('teto z',z)
nm=[str(n) for n in C['nomes']]; an=[str(n) for n in A['nomes']]; todos=nm+[n for n in an if n not in nm]; mp=np.array([todos.index(n) for n in an]); n0=len(C['v'])
np.savez(f'/tmp/{s}.npz',v=np.vstack([C['v'],A['v']+[x,0,z-.001]]),n=np.vstack([C['n'],A['n']]),uv=np.vstack([C['uv'],A['uv']]),f=np.vstack([C['f'],A['f']+n0]),m=np.r_[C['m'],mp[A['m']]],nomes=np.array(todos),p=np.r_[C['p'].astype(str),A['p'].astype(str)],cor=C['cor'])
