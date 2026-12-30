"""tom.py claro|dele|escuro -> cor (linear, 16 bits) de cada pedaço, a partir dos mesmos mapas"""
import numpy as np,cv2,sys; import cor as c
O='/tmp/pv/m/'; T=c.lut()
def pele(mse,vul,ccl,n):
    Mt=c.acha(c.TONS[n][0],c.TONS[n][1]); me,sa=mse[...,0],mse[...,1]; M=Mt*(me/.78)**.85; B=.0094*(np.maximum(sa,.02)/.135)**1.45; C=c.le(T,M,B)
    v=vul[...,0:1]; C=C*(1-v*np.array([.24,.115,.035]))      # veia: tira vermelho, quase não tira azul (Kienle 1996)
    C=C*(1-ccl[...,0:1]*np.array([.17,.24,.27])); C=C*(1-ccl[...,1:2]*.40)+ccl[...,1:2]*.40*np.array([.58,.47,.38])*(.55+.45*c.TONS[n][0]/65)
    l=np.where(vul[...,2:3]<=.501,vul[...,2:3]*2,0); f=ccl[...,2:3]; C=C*(1-.42*l)+.42*l*np.array([.66,.53,.46]); C=C*(1-.86*f)+.86*f*np.array([.66,.60,.49]); return C
if __name__=='__main__':
    n=sys.argv[1]
    for p in('mao','ante','bra0','bra1'):
        a=[cv2.imread(f'{O}{p}_{s}.png')[...,::-1].astype('f4')/255 for s in('mse','vul','ccl')]; h=a[0].shape[0]; R=np.zeros((h,h,3),'u2')
        for i in range(0,h,512): C=pele(*[x[i:i+512] for x in a],n); s=np.where(C<=.0031308,C*12.92,1.055*np.maximum(C,1e-6)**(1/2.4)-.055); R[i:i+512]=(s.clip(0,1)*65535).astype('u2')
        cv2.imwrite(f'{O}{p}_cor_{n}.png',R[...,::-1])
