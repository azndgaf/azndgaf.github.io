import re,json,base64,numpy as np,os; from scipy.spatial import cKDTree
S='/home/claude/pov/src/'; h=open('/home/claude/campo-repo/campo/unreal/prontos/pele-viva/ver.html').read()
D=dict(re.findall(r'["\']?([a-z0-9_]+)["\']?:"((?:data:image/[a-z]+;base64,)?[A-Za-z0-9+/=]{200,})"',h)); D={k:v for k,v in D.items() if not k.startswith('f_')}
mt=re.search(r'\{min:\[[^\]]+\],max:\[[^\]]+\],partes:.*?tom:\{.*?\}\}\}',h).group(0); import subprocess; J=json.loads(subprocess.check_output(['node','-e','process.stdout.write(JSON.stringify('+mt[:mt.index('escuro:{')+mt[mt.index('escuro:{'):].index('}}')+2]+'}))']))
B=base64.b64decode(D['bin']); a0=np.array(J['min']); da=np.array(J['max'])-a0; u2=lambda o,n:np.frombuffer(B,'<u2',n,o)
z=np.load('/home/claude/pov/osso.npz'); X,W,N,H,T,P=z['X'],z['W'],[str(a) for a in z['N']],z['H'],z['T'],z['P']; kt=cKDTree(X)
def pesos(p):
    d,i=kt.query(p,k=3); w=1/(d+1e-3)**2; w/=w.sum(1,keepdims=True); q=(W[i]*w[...,None]).sum(1); o=np.argsort(-q,1)[:,:4]; v=np.take_along_axis(q,o,1); v/=v.sum(1,keepdims=True); q=np.floor(v*65535).astype(int); q[:,0]+=65535-q.sum(1); return o.astype('u1'),q.astype('<u2')
blob=b''; o={}
tz=np.load('/home/claude/pov/tendao.npz')   # tendões: relevo (passo 3,4 mm) e inclinação (passo 0,5)
def tend(p): d,i=kt.query(p,k=3); w=1/(d+1e-3)**2; w/=w.sum(1,keepdims=True); r=(tz['R'][i]*w[...,None]).sum(1); g=(tz['G'][i]*w[...,None,None]).sum(1); return np.clip(np.round(r/3.4*255),0,255).astype('u1'),np.concatenate([np.clip(np.round(g/.5*127),-127,127),np.zeros((len(p),4,1))],2).astype('i1')
def poe(n,a): global blob; b=a.tobytes(); b+=b'\0'*(-len(b)%4); o[n]=[len(blob),a.size]; blob+=b
for p in J['partes']:
    q=u2(p['o'][0],p['v']*3).reshape(-1,3)/65535*da+a0; s,w=pesos(q); poe(p['n']+'_s',s); poe(p['n']+'_w',w); r,gg=tend(q); poe(p['n']+'_r',r); poe(p['n']+'_g',gg)
n=J['pelo']['n']; q=u2(J['pelo']['o'][0],n*12).reshape(n,4,3)/65535*da+a0; s,w=pesos(q[:,0]); poe('pelo_s',s); poe('pelo_w',w)
m=J['manga']; q=u2(m['o'][0],m['v']*3).reshape(-1,3)/65535*da+a0; e=N.index('braco'); f=N.index('ante'); s=np.zeros((len(q),4),'u1'); w=np.zeros((len(q),4),'<u2'); s[:,0]=e; w[:,0]=65535; poe('manga_s',s); poe('manga_w',w)
import sys; sys.argv=['x']; sys.path.insert(0,'/home/claude/pov/py'); from mao import AX,K,LEQUE
d=np.load('/home/claude/pov/direita.npz'); g=np.load('/home/claude/pov/esquerda.npz'); r=lambda a:np.round(np.asarray(a,float),5).tolist()
E=dict(nomes=N,pai=z['P'].tolist(),H=r(H*10),T=r(T*10),AX={str(i):[r(v) for v in a] for i,a in AX.items()},dedos=K,leque={k:float(v) for k,v in LEQUE.items()},dir={k:r(d[k]) for k in d.files},esq={k:r(g[k]) for k in g.files})
open(S+'dados_braco.js','w').write('window.POV='+json.dumps(dict(J=J,D=D,E=E,o=o,extra=base64.b64encode(blob).decode()))); print(len(blob),os.path.getsize(S+'dados_braco.js')//1024,'KB',sorted(D)); print([ (k,q.shape) for k,q in(('manga',q),)], q.min(0),q.max(0))
