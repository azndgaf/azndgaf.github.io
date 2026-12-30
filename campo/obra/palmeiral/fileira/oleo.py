# Tinta a óleo em madeira: poro que a tinta não fechou, pincelada, escorrido grosso, lasca com degrau. Neutra: a cor vem do vértice. python3 oleo.py
import sys,os; AQ=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,AQ+'/../../../interiores/blender/rua'); from pinta import *; import pinta
S='/tmp/pf/fi/'; pinta.TMP=S; n=2048; T=Tela(n,n,1.,1.); X,Y=T.X,T.Y
def rp(tx,ty,k):   # ruído que emenda nos dois lados
    a=np.random.default_rng(k).standard_normal((n,n)).astype(f4); f=np.fft.fft2(a); q=np.fft.fftfreq(n)*n*2*np.pi; o=np.real(np.fft.ifft2(f*np.exp(-((q[:,None]*ty)**2+(q[None]*tx)**2)/2))).astype(f4); return np.clip(.5+(o-o.mean())/(o.std()*5),0,1)
v1,v2,v3=rp(.05,.05,1),rp(.012,.012,2),rp(.003,.003,3); pinc=.6*rp(.0009,.05,4)+.4*rp(.0022,.09,5); por=ss(.66,.80,rp(.0005,.007,6)); veio=rp(.004,.12,7)
H=(pinc-.5)*.00016+(veio-.5)*.00055-por*.00012+(rp(.02,.03,14)-.5)*.0004+(v2-.5)*.0002; cor=np.full((n,n,3),.80,f4)*(.84+.26*v1[...,None])*(.95+.10*pinc[...,None]); cor*=(1-.13*por)[...,None]; rug=.30+.16*(v2-.4)+.10*(pinc-.5)
g=np.random.default_rng(8)
for _ in range(9): x,y,l,w=g.uniform(.05,.95),g.uniform(.05,.8),g.uniform(.03,.10),g.uniform(.0018,.0032); go=np.exp(-((X-x-.0012*np.sin(Y*70))/w)**2)*ss(y,y+.02,Y)*ss(y+l+.004,y+l-.002,Y)*(1+.9*np.exp(-((Y-y-l+.004)/.004)**2)); H+=go*.0006; cor*=(1+.08*go)[...,None]
e=.36*v1+.30*v2+.16*v3+.18*rp(.006,.03,9); lim=.672; base0=cor.copy(); fibra=.6*rp(.0007,.03,11)+.4*veio; mad=(np.array([.40,.27,.16],f4)*(.45+1.1*fibra[...,None]))
la=ss(lim,lim+.003,e); la2=ss(lim+.010,lim+.013,e); bo=np.exp(-((e-lim)/.004)**2)*(1-la); H-=la*.00025+la2*(.00025+(fibra-.5)*.0005); H+=bo*.00016; rug=rug*(1-la)+.88*la; so=np.clip(np.roll(1-la,5,0)-(1-la),0,1)*la; so=np.maximum(so,np.clip(np.roll(1-la2,4,0)-(1-la2),0,1)*la2)
def fecha_(tinta,velha): c=cor*np.array(tinta,f4); c=mx(c,np.array(velha,f4)*(.85+.3*v2[...,None]),la); c=mx(c,mad,la2); c=mx(c,np.clip(c*1.25,0,1),bo*.5); c*=(1-.55*so)[...,None]; return mx(c,np.array([.42,.36,.28],f4)*(.6 if tinta[0]<.5 else 1),ss(.55,.8,v1)*.13)
azul=fecha_(lin('5c80a6')*1.25,lin('b9b7a0')); cor=fecha_((1,1,1),(.66,.64,.56))
rug+=ss(.55,.8,v1)*.16
salva_n(T.normal(H,1.),'T_pf_oleo_normal.jpg',None,92); salva(l2s(cor),'T_pf_oleo_cor.jpg',None,91); salva(np.stack([1-.4*so,np.clip(rug,.16,.95),0*H],-1),'T_pf_oleo_orm.jpg',(1024,1024),90); 

import shutil; salva(l2s(azul),'T_pf_oleo_azul_cor.jpg',None,92); [shutil.copy(S+f'T_pf_oleo_{k}.jpg',S+f'T_pf_oleo_azul_{k}.jpg') for k in('normal','orm')]; print('ok oleo')
