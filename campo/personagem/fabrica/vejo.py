from lab import *
import subprocess
def solta(L,full=False):
    json.dump(L,open('/home/claude/tmp/f.json','w')); r=subprocess.run(['node','solta.mjs','/home/claude/tmp/f.json','/home/claude/tmp/f.bin']+(['x'] if full else []),capture_output=True,text=True,cwd=os.path.dirname(os.path.abspath(__file__)))
    if r.returncode: raise SystemExit(r.stderr[-1500:])
    a=np.fromfile('/home/claude/tmp/f.bin','f4').reshape(len(L),-1); return [(x[:-8].reshape(-1,3).astype(float),x[-8:]) for x in a],r.stdout
def base(**k):
    S=dict(sexo=1,idade=35,altura=1.63,peso=0,musc=0,af=.33,eu=.5,**{'as':.17},id=[],f={},asm=.4,cabelo={},pele={}); S.update(k); return S
z=np.load('/home/claude/tmp/monta.npz'); T=np.concatenate([z['T_cab'],z['T_cor']])
def esfera(c,r):
    u,v=np.meshgrid(np.linspace(0,2*np.pi,33),np.linspace(0,np.pi,17)); q=np.stack([np.sin(v)*np.cos(u),np.sin(v)*np.sin(u),np.cos(v)],-1).reshape(-1,3)*r+c; a=np.array([[i*33+j,(i+1)*33+j,i*33+j+1,(i+1)*33+j+1] for i in range(16) for j in range(32)]); return q,np.concatenate([a[:,[0,1,2]],a[:,[2,1,3]]])
def mostra(p,az=0,**k):
    P,o=p; a,t=esfera(o[:3],o[3]); b,t2=esfera(o[4:7],o[7]); Q=np.concatenate([P,a,b]); return foto(Q,np.concatenate([T,t+len(P),t2+len(P)+len(a),z['T_dentes'],z['T_lingua'],z['T_boca']]),az,**k)
