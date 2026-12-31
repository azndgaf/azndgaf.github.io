# grava as folhas para a Unreal: vista frente, 2048x4096, sem sRGB
from ferida import *; C,Bx,I,S=pinta(); D='..'; F=np.zeros((4096,2048,4),'f4')
def poe(a): z=np.zeros((4096,2048),'f4'); z[V0:V0+H,U0:U0+W]=a; return z
parte=lambda d:poe(np.max([d[k] for k in d],0))
def grava(n,*c): cv2.imwrite(f'{D}/{n}.png',(np.dstack(c[::-1]).clip(0,1)*255+.5).astype('u1'),[cv2.IMWRITE_PNG_COMPRESSION,9])
grava('T_ferida_corte_roxo_inchaco',parte(C),parte(Bx),poe(sum(I.values())/8))
for k in S: grava('T_ferida_sangue_'+k,poe(S[k].e/.8),poe(np.where(S[k].e>.012,S[k].t,1)),poe(np.clip(C[k],0,1) if k in C else 0*XX))
