import re,json,base64,numpy as np,os; from scipy.spatial import cKDTree
S='/home/claude/pov/src/'; h=open('/home/claude/campo-repo/campo/unreal/prontos/pele-viva/ver.html').read()
D=dict(re.findall(r'["\']?([a-z0-9_]+)["\']?:"((?:data:image/[a-z]+;base64,)?[A-Za-z0-9+/=]{200,})"',h)); D={k:v for k,v in D.items() if not k.startswith('f_')}
mt=re.search(r'\{min:\[[^\]]+\],max:\[[^\]]+\],partes:.*?tom:\{.*?\}\}\}',h).group(0); import subprocess; J=json.loads(subprocess.check_output(['node','-e','process.stdout.write(JSON.stringify('+mt[:mt.index('escuro:{')+mt[mt.index('escuro:{'):].index('}}')+2]+'}))']))
B=base64.b64decode(D['bin']); a0=np.array(J['min']); da=np.array(J['max'])-a0; u2=lambda o,n:np.frombuffer(B,'<u2',n,o)
z=np.load('/home/claude/pov/osso.npz'); X,W,N,H,T,P=z['X'],z['W'],[str(a) for a in z['N']],z['H'],z['T'],z['P']; kt=cKDTree(X)
import sys; sys.path.insert(0,'/home/claude/pov/py'); import punhos as PU   # pulso achatado, caroço da ulna, carpo em dois ossos
B=bytearray(B); lim16=lambda f:np.clip(np.round((f-a0)/da*65535),0,65535).astype('<u2')
def grava(o,a): b=a.tobytes(); B[o:o+len(b)]=b
def pesos(p):
    d,i=kt.query(p,k=3); w=1/(d+1e-3)**2; w/=w.sum(1,keepdims=True); q=PU.peso(p,(W[i]*w[...,None]).sum(1)); o=np.argsort(-q,1)[:,:4]; v=np.take_along_axis(q,o,1); v/=v.sum(1,keepdims=True); q=np.floor(v*65535).astype(int); q[:,0]+=65535-q.sum(1); return o.astype('u1'),q.astype('<u2')
# sangria: o preto em volta de cada pedaço da folha vazava para dentro e virava fio claro no pulso
import cv2
def sangria(n):
    f=lambda k:cv2.imdecode(np.frombuffer(base64.b64decode(D[k].split(',')[1]),'u1'),1); m=None
    p=[q for q in J['partes'] if q['n']==n][0]; uv=np.frombuffer(bytes(B),'<u2',p['v']*2,p['o'][2]).reshape(-1,2)/65535; ix=np.frombuffer(bytes(B),'<u4',p['i'],p['o'][4]).reshape(-1,3)
    for s_ in('mse','opp','vul','ccl','n'):
        a=f(n+'_'+s_); h,w=a.shape[:2]; k=np.zeros((h,w),'u1'); P=np.round(uv*[w,h]-.5).astype('i4')
        if s_=='mse': soma=a.astype(int).sum(2); dentro=[soma[np.clip((P[:,1] if v else h-1-P[:,1]),0,h-1),np.clip(P[:,0],0,w-1)].mean() for v in(1,0)]; VIRA=dentro[1]>dentro[0]; print(n,'folha virada' if VIRA else 'folha direta',np.round(dentro,1))
        if VIRA: P[:,1]=h-1-P[:,1]
        for t in P[ix]: cv2.fillConvexPoly(k,t,255)
        k=cv2.erode(k,np.ones((3,3),'u1'),iterations=3 if w>=2048 else 2); d,l=cv2.distanceTransformWithLabels(255-k,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); t=np.zeros((l.max()+1,3),'u1'); t[l[k>0]]=a[k>0]; b=t[l]; b[d>48]=a[k>0].mean(0)
        png='png' in D[n+'_'+s_][:24]; ok,e=cv2.imencode('.png' if png else '.jpg' if 'jp' in D[n+'_'+s_][:24] else '.webp',b,[] if png else [cv2.IMWRITE_JPEG_QUALITY,90] if 'jp' in D[n+'_'+s_][:24] else [cv2.IMWRITE_WEBP_QUALITY,90]); D[n+'_'+s_]=D[n+'_'+s_].split(',')[0]+','+base64.b64encode(e.tobytes()).decode()
sangria('mao'); sangria('ante')
blob=b''; o={}
tz=np.load('/home/claude/pov/tendao.npz')   # tendões: relevo (passo 3,4 mm) e inclinação (passo 0,5)
def tend(p): d,i=kt.query(p,k=3); w=1/(d+1e-3)**2; w/=w.sum(1,keepdims=True); r=(tz['R'][i]*w[...,None]).sum(1); g=(tz['G'][i]*w[...,None,None]).sum(1); return np.clip(np.round(r/3.4*255),0,255).astype('u1'),np.concatenate([np.clip(np.round(g/.5*127),-127,127),np.zeros((len(p),4,1))],2).astype('i1')
def poe(n,a): global blob; b=a.tobytes(); b+=b'\0'*(-len(b)%4); o[n]=[len(blob),a.size]; blob+=b
# a malha trazia uma veia em relevo que virava cabo na dobra: aliso o pulso e o começo do antebraço
def alisado(q,ix,s0=-2.2,s1=5.8,n=60):
    from scipy.sparse import coo_matrix; from collections import defaultdict
    k=np.round(q*2000).astype(np.int64); _,a,inv=np.unique(k,axis=0,return_index=True,return_inverse=True); inv=inv.ravel(); Y=q[a].copy(); t=inv[ix]; e=np.r_[t[:,[0,1]],t[:,[1,2]],t[:,[2,0]]]; e=e[e[:,0]!=e[:,1]]; m=len(Y); A=coo_matrix((np.ones(2*len(e)),(np.r_[e[:,0],e[:,1]],np.r_[e[:,1],e[:,0]])),shape=(m,m)).tocsr(); A.data[:]=1; g=np.asarray(A.sum(1)).ravel(); s=(Y-PU.pul)@PU.ea; w=(PU.sm(s0,s0+1.6,s)*PU.sm(s1,s1-2.6,s))[:,None]; borda=np.bincount(np.sort(e,1)@np.array([1,0]),minlength=m)*0
    for _ in range(n): L=(A@Y)/np.maximum(g,1)[:,None]-Y; Y=Y+w*.5*L; L=(A@Y)/np.maximum(g,1)[:,None]-Y; Y=Y-w*.51*L
    N_=np.zeros_like(Y); f=np.cross(Y[t[:,1]]-Y[t[:,0]],Y[t[:,2]]-Y[t[:,0]]); [np.add.at(N_,t[:,c],f) for c in range(3)]; return Y[inv],PU.nor(N_)[inv],w[inv]
for p in J['partes']:
    q=u2(p['o'][0],p['v']*3).reshape(-1,3)/65535*da+a0
    if p['n']=='mao': ix=np.frombuffer(bytes(B),'<u4',p['i'],p['o'][4]).reshape(-1,3); q,nl,wl=alisado(q,ix)
    else: nl=None
    s,w=pesos(q); n8=np.frombuffer(bytes(B),'i1',p['v']*4,p['o'][1]).reshape(-1,4).copy(); m=PU.nor(n8[:,:3].astype(float)); m=m if nl is None else PU.nor(m*(1-wl)+wl*nl*np.sign((nl*m).sum(1))[:,None]); nn=PU.normal(q,m); mex=abs(PU.forma(q)-q).max(1)>1e-4; mex|=(wl[:,0]>.001 if nl is not None else False); n8[mex,:3]=np.round(nn[mex]*127); print(p['n'],'mexidos',mex.sum(),'limites',a0,a0+da); poe(p['n']+'_s',s); poe(p['n']+'_w',w); r,gg=tend(q); poe(p['n']+'_r',r); poe(p['n']+'_g',gg); grava(p['o'][1],n8); grava(p['o'][0],lim16(PU.forma(q)))
n=J['pelo']['n']; q=u2(J['pelo']['o'][0],n*12).reshape(n,4,3)/65535*da+a0; s,w=pesos(q[:,0]); raiz=q[:,0]; grava(J['pelo']['o'][0],lim16(q+(PU.forma(raiz)-raiz)[:,None])); poe('pelo_s',s); poe('pelo_w',w)
m=J['manga']; q=u2(m['o'][0],m['v']*3).reshape(-1,3)/65535*da+a0; e=N.index('braco'); f=N.index('ante'); s=np.zeros((len(q),4),'u1'); w=np.zeros((len(q),4),'<u2'); s[:,0]=e; w[:,0]=65535; poe('manga_s',s); poe('manga_w',w)
import sys; sys.argv=['x']; sys.path.insert(0,'/home/claude/pov/py'); from mao import AX,K,LEQUE
d=np.load('/home/claude/pov/direita.npz'); g=np.load('/home/claude/pov/esquerda.npz'); r=lambda a:np.round(np.asarray(a,float),5).tolist()
D['bin']=base64.b64encode(bytes(B)).decode(); eixo=dict(rad=r(PU.rad),dp=r(PU.dp)); pm=H[N.index('mao')]*10
E=dict(eixo=eixo,nomes=N+['carpo1','carpo2'],pai=z['P'].tolist()+[2,2],H=r(H*10)+[r(pm)]*2,T=r(T*10)+[r(pm)]*2,AX={str(i):[r(v) for v in a] for i,a in AX.items()},dedos=K,leque={k:float(v) for k,v in LEQUE.items()},dir={k:r(d[k]) for k in d.files},esq={k:r(g[k]) for k in g.files})
open(S+'dados_braco.js','w').write('window.POV='+json.dumps(dict(J=J,D=D,E=E,o=o,extra=base64.b64encode(blob).decode()))); print(len(blob),os.path.getsize(S+'dados_braco.js')//1024,'KB',sorted(D)); print([ (k,q.shape) for k,q in(('manga',q),)], q.min(0),q.max(0))
