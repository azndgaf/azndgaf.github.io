"""python mede-noite.py foto.jpg  -> compara com a foto real de referência. Precisa de pillow, numpy, scipy."""
import sys, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as G
a=np.asarray(Image.open(sys.argv[1]).convert('RGB'))/255.; s=a.mean(2)
l=np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4); Y=l@[.2126,.7152,.0722]
q=np.percentile(Y,[50,95,99]); e=s<.25
def p(n,v,r): print(f'{n:34s}{v:8.3f}   real {r}')
p('mediana',q[0],'0.006 a 0.015'); p('95%',q[1],'0.08 a 0.27'); p('99%',q[2],'0.3 a 0.7')
p('tela abaixo de 10%',(s<.1).mean(),'0.45 a 0.65'); p('estourado',(s>.9).mean(),'ate 0.01')
p('vermelho/azul no escuro',a[e][:,0].mean()/a[e][:,2].mean(),'0.8 a 1.3 (1.6 com semaforo vermelho perto)')
H,W=Y.shape; c=Y[int(H*.6):]; m=G(Y,12)[int(H*.6):]; k=m>np.percentile(m,90)
p('quebra do brilho no chao',(c[k]/(m[k]+1e-4)).std(),'perto de 1.0 (mancha escolhida a mao na tabela: 0.87)')
