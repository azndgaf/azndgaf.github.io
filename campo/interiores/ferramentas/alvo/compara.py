# Mede a diferença do jogo para o alvo e monta a folha. Uso: python3 compara.py PASTA saida.jpg
import os
import cv2,sys,json,numpy as np
O=sys.argv[1];F=[]
for k in json.load(open(os.path.dirname(os.path.abspath(__file__))+'/cameras.json')):
    e=np.load(f'{O}/{k}.npy');a=np.clip(e,0,1);a=np.where(a<=.0031308,a*12.92,1.055*a**(1/2.4)-.055);j=cv2.imread(f'{O}/{k}-jogo.png')[...,:3]/255.;m=(e.max(2)<1)&(e.max(2)>.004)
    d=np.abs(a-j)[m].mean()*100;l=lambda x:np.where(x<=.04045,x/12.92,((x+.055)/1.055)**2.4);r=np.median(l(j)[m].sum(1)/(e[m].sum(1)+1e-4));print(k.ljust(9),'diferença %.1f%%'%d,' brilho jogo/alvo %.2f'%r);F.append(np.hstack([a,j]))
cv2.imwrite(sys.argv[2],(np.vstack(F)*255).astype(np.uint8),[1,88])
